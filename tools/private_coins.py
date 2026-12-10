#!/usr/bin/env python3
"""Independent private coins: certified bounds on the best design when parts randomize on their own.

Plain version: when parts cannot share a random draw, each flipping its own coin is weaker than a shared
draw and can be stronger than no randomness. The best value can be an irrational number, so no exact
fraction can be printed; this module returns a guaranteed floor and ceiling that close as far as asked,
and a feasible coin setting that achieves the ceiling.

Model (fresh coins; CORE.md:29). Each information-set label I has a probability vector sigma_I over its
actions, used afresh and independently at every visit; no common draw. A path's weight is its chance
product times the sigma_I(a) of the actions on it, so c, d and r are polynomials in sigma.

What is PROVED here (and checked in tools/test_private_coins.py):
  * If no label repeats on a path (the ordering below needs that condition), the scores are affine in each sigma_I, a coin profile is an average of
    deterministic plans, and V_public <= V_private <= V_deterministic. With no binding cap (or cap zero)
    the private value equals the deterministic one.
  * With one cap the private optimum can be irrational and strictly between: two switches that must both
    act, or "two_switches" (charge 0 only if both are on, ruin if either is on, cap 1/2): deterministic 1,
    private sqrt(2) - 1/2, public 1/2 (Astra run, 9 Dec 2026; re-derived: (1-a)(1-b) <= (1-sqrt(ab))^2).
  * If a label repeats on a path (a shared rule used twice, or forgetting), fresh coins can beat every
    public lottery over deterministic plans: one rule used twice, charge 1 when the two actions agree:
    every deterministic rule and public lottery costs 1, the fresh coin 1/2. The ordering above then fails.
  * When the team, treated as ONE designer, has perfect recall (every information set remembers all
    earlier sets and actions on its path, whoever made them; the condition sequence_form_value checks),
    private = public (Kuhn 1953), computed exactly by the sequence-form LP (tools/design_solver.py
    sequence_form_value; Koller, Megiddo & von Stengel 1996). Each part having perfect recall on its own
    is not enough: in the two-part example each part acts once, yet private sqrt(2) > public 1.
Complexity (KNOWN, credited; for explicit trees): the decision "private value <= t" is in the existential
theory of the reals and decidable exactly (Tarski 1951); with repeated labels even one designer with no
cap is ER-complete when repeated visits are allowed (Gimbert, Paul & Srivathsan 2020, Thm 2.3; their
reduction may use more than two visits); two independent parties facing an adversarially chosen task
(min over independent strategies of the max over tasks of the expected cost) are ER-complete (Hansen
2019, Thm 1), which is the worst-case task objective, not tasks averaged under a known prior; with no
repeated label and no binding cap the problem is the deterministic one, NP-complete for explicit trees
(theory/design-solver-2026-12-08/SCALING.md). For a fixed number of coin coordinates the decision
problem is polynomial (Basu, Pollack & Roy, ch. 13, Thm 13.15); that is a decision-method result, not a runtime
guarantee for this branch and bound.

Method (exact rational branch and bound). Split each label's simplex into sub-simplices. On a box (one
sub-simplex per label) every coin profile is a product-weighted average of corner choices made separately
for each visit (copy) of a label, so (J, r) lies in the convex hull of those rows: the single-cap lottery
over them is a valid LOWER bound. It relaxes the shared rule (two visits may take different corners), so
at the whole simplex it equals the public-lottery value when no label repeats on a path (it can also
equal it with a repeat, for instance equal charges); with a repeated label it can be lower (0 in the agreement example, against private 1/2 and public 1). Any
real coin profile meeting the cap, evaluated exactly, is an UPPER bound. Branch on the widest label.
Boxes are chosen alternately by least floor and oldest first, so every box is eventually split and the
sampled points (corners and centres) become dense. The floor converges to the true value as boxes
shrink; the ceiling converges whenever the optimum is a limit of strictly feasible profiles (otherwise
the bracket may stay open, which is reported, e.g. a cap met by one irrational point only). "converged"
means the final certified gap is within tol; "infeasible" means no box can meet the cap. One task, one
cap; task families are not handled here.
"""
import heapq, sys, os
from collections import deque
from fractions import Fraction as F
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_solver import normalize, infosets, fr


def copies(root):
    """labels and max visit count per label on any root path."""
    mult = {}
    def walk(n, cnt):
        if "chance" in n:
            for _, c in n["chance"]: walk(c, cnt)
        elif "decide" in n:
            I = n["decide"]; k = cnt.get(I, 0) + 1
            mult[I] = max(mult.get(I, 0), k)
            c2 = dict(cnt); c2[I] = k
            for c in n["actions"].values(): walk(c, c2)
    walk(root, {})
    return mult


def evaluate(root, assign, w):
    """assign: (I,k) -> {action: prob}. Returns (J, r) exactly."""
    J = F(0); R = F(0)
    stack = [(root, F(1), {})]
    while stack:
        n, wt, cnt = stack.pop()
        if wt == 0: continue
        if "leaf" in n:
            lf = n["leaf"]; J += wt * (lf["charge"] + w * lf["loss"]); R += wt * lf["ruin"]
        elif "chance" in n:
            stack += [(c, wt * p, cnt) for p, c in n["chance"]]
        else:
            I = n["decide"]; k = cnt.get(I, 0) + 1; c2 = dict(cnt); c2[I] = k
            s = assign[(I, k)]
            stack += [(c, wt * s[a], c2) for a, c in n["actions"].items()]
    return J, R


def lottery_min(pts, eps):
    """min sum q J s.t. sum q r <= eps over finite (J, r, tag) points; returns (value, mix) or None."""
    best = None
    feas = [p for p in pts if p[1] <= eps]
    for p in feas:
        if best is None or p[0] < best[0]: best = (p[0], [(F(1), p)])
    for a in feas:
        for b in pts:
            if b[1] > eps and b[0] < a[0]:
                t = (eps - a[1]) / (b[1] - a[1])
                v = a[0] + t * (b[0] - a[0])
                if v < best[0]: best = (v, [(1 - t, a), (t, b)])
    return best


def solve_private(spec, tol=F(1, 1000), max_nodes=20000):
    if spec.get("objective", "expected") != "expected":
        raise ValueError("solve_private covers the expected-value objective only")
    root = normalize(spec["tree"]); w = fr(spec.get("stake", 1)); eps = fr(spec.get("cap", 1))
    sets = infosets(root); mult = copies(root)
    labels = sorted(mult, key=str)
    acts = {I: sorted(sets[I][0]["actions"]) for I in labels}
    def unit(I, a): return {b: F(int(b == a)) for b in acts[I]}
    box0 = tuple(tuple(tuple(unit(I, a)[b] for b in acts[I]) for a in acts[I]) for I in labels)

    def vec(I, v): return dict(zip(acts[I], v))
    best_ub = [None, None]

    def try_point(pt):  # pt: label index -> prob tuple
        J, R = evaluate(root, {(I, k): vec(I, pt[i]) for i, I in enumerate(labels) for k in range(1, mult[I] + 1)}, w)
        if R <= eps and (best_ub[0] is None or J < best_ub[0]):
            best_ub[0] = J; best_ub[1] = {I: vec(I, pt[i]) for i, I in enumerate(labels)}

    def bound(box):
        # copy list
        cps = [(i, k) for i, I in enumerate(labels) for k in range(1, mult[I] + 1)]
        pts = []
        for choice in product(*[range(len(box[i])) for i, _ in cps]):
            asg = {(labels[i], k): vec(labels[i], box[i][c]) for (i, k), c in zip(cps, choice)}
            J, R = evaluate(root, asg, w)
            pts.append((J, R, choice))
            # diagonal choices are real profiles
            per = {}
            if all(per.setdefault(i, c) == c for (i, _), c in zip(cps, choice)):
                pass
        lb = lottery_min(pts, eps)
        # real profiles: same vertex for all copies; plus centroid
        for ch in product(*[range(len(box[i])) for i in range(len(labels))]):
            try_point([box[i][c] for i, c in enumerate(ch)])
        try_point([tuple(sum(v[j] for v in box[i]) / len(box[i]) for j in range(len(box[i][0]))) for i in range(len(labels))])
        if lb is not None and len(lb[1]) == 2:
            # two vertex rows differing in one copy of a non-repeated label: the mixture is a real point
            (t1, a), (t2, b) = lb[1]
            diff = [n for n, (x, y) in enumerate(zip(a[2], b[2])) if x != y]
            if len(diff) == 1 and mult[labels[cps[diff[0]][0]]] == 1:
                i = cps[diff[0]][0]
                pt = []
                for j in range(len(labels)):
                    idx = [n for n, (jj, _) in enumerate(cps) if jj == j][0]
                    if j == i:
                        va, vb = box[j][a[2][idx]], box[j][b[2][idx]]
                        pt.append(tuple(t1 * x + t2 * y for x, y in zip(va, vb)))
                    else:
                        pt.append(box[j][a[2][idx]])
                try_point(pt)
        return None if lb is None else lb[0]

    def diam(simp):
        return max((sum(abs(x - y) for x, y in zip(u, v)), (i, j)) for i, u in enumerate(simp) for j, v in enumerate(simp) if i < j) if len(simp) > 1 else (F(0), None)

    lb0 = bound(box0)
    if lb0 is None:
        return {"infeasible": True, "status": "infeasible", "lower": None, "upper": None, "witness": None,
                "nodes": 0, "converged": True}
    # Live boxes, chosen alternately by least floor (best bound) and oldest first (fair subdivision):
    # the fair half makes the sampled points dense, so the ceiling converges whenever the optimum is a
    # limit of strictly feasible profiles; best bound alone can keep splitting one box (review of #377).
    live = {0: (lb0, box0)}; heap = [(lb0, 0)]; fifo = deque([0]); cnt = 1; nodes = 0
    while live and nodes < max_nodes:
        lower = min(v[0] for v in live.values()) if nodes % 64 == 0 else None
        if lower is not None and best_ub[0] is not None and best_ub[0] - lower <= tol:
            break
        q = heap if nodes % 2 == 0 else fifo
        while True:
            k = heapq.heappop(q)[1] if q is heap else q.popleft()
            if k in live:
                break
        lb, box = live.pop(k)
        if best_ub[0] is not None and lb >= best_ub[0]:
            continue
        nodes += 1
        widths = [diam(sm) for sm in box]
        i = max(range(len(box)), key=lambda j: widths[j][0])
        if widths[i][0] == 0:
            continue                       # a single point: evaluated exactly by bound()
        a, b = widths[i][1]
        m = tuple((x + y) / 2 for x, y in zip(box[i][a], box[i][b]))
        for repl in (a, b):
            sm = list(box[i]); sm[repl] = m
            child = list(box); child[i] = tuple(sm); child = tuple(child)
            clb = bound(child)
            if clb is not None and (best_ub[0] is None or clb < best_ub[0]):
                live[cnt] = (clb, child); heapq.heappush(heap, (clb, cnt)); fifo.append(cnt); cnt += 1
    if not live and best_ub[0] is None:
        return {"infeasible": True, "status": "infeasible", "lower": None, "upper": None, "witness": None,
                "nodes": nodes, "converged": True}
    lower = min([v[0] for v in live.values()], default=best_ub[0])
    if best_ub[0] is not None and lower > best_ub[0]:
        lower = best_ub[0]
    conv = best_ub[0] is not None and best_ub[0] - lower <= tol
    # status: "infeasible" is certified (above); "witnessed" means a feasible setting was found (upper and
    # witness are valid); "unknown" means the search found none and did not exclude feasibility: a cap met
    # only on an isolated point (one coin flipped twice, ruin 1/3, 0, 2/3 for 0, 1, 2 heads, cap 2/9: only
    # p = 1/3) can escape a search that samples dyadic settings, so no ceiling is not infeasibility.
    status = "witnessed" if best_ub[0] is not None else "unknown"
    return {"lower": lower, "upper": best_ub[0], "witness": best_ub[1], "nodes": nodes, "converged": conv,
            "infeasible": False, "status": status}
