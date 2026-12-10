#!/usr/bin/env python3
"""General exact finite design solver (Theorem D, CORE.md:27; construction at
theory/final-form-2026-12-07/ITEM_02_design.md:25-45).

A specification is a finite tree (JSON or the Python builders below):

  {"chance": [[p, child], ...]}            world or task draw; p exact (Fraction, int or "a/b")
  {"decide": I, "actions": {a: child}}     a choice; I names the information set. Every node with the same
                                           I must offer the same action labels; the part choosing at I
                                           sees only I (so I must encode all it legally knows, including
                                           the installed build if it knows that)
  {"leaf": {"charge": c, "loss": l, "ruin": 0|1, "accounts": {agent: [c_i, l_i]}}}
                                           path charge C(h), task loss l(h), ever-ruin flag 1_R(h); the optional
                                           per-party accounts are used by deviation_check and tools/strategic_design.py
  {"tasks": [[name, child], ...]}          root only: a finite worst-case task family (ITEM_02:38-43)

Top level: {"stake": w, "cap": eps (or {task: eps}), "lottery": true|false,
            "objective": "expected" | "worst_cost" | "worst_regret", "tree": ...}.

What solve() returns, exactly:
  * rows: every nondominated (charge, loss, risk) row per task over ALL deterministic legal policies
    (one action per information set), each with a witness policy. Dominated rows cannot improve a
    nonnegative linear objective or an upper risk cap, also not in a lottery (ITEM_02:96).
  * deterministic: the least c + w d among rows meeting every cap, or an infeasibility certificate
    (the least achievable risk, which exceeds the cap).
  * lottery (a free public draw over complete builds before play): program (1) for one task and one
    cap, solved on the lower convex hull of (risk, j) with a supporting price lambda verified on every
    row (Theorem P-epsilon, CORE.md:124-128); program (2) for a task family, by an exact rational simplex.
Independent private randomization (a polynomial program, ITEM_02:45) is NOT solved here.

Algorithm (exact). Treat the team as one designer. If, for every information set, all its nodes carry
the same sequence of earlier (information set, action) pairs, the designer has perfect recall and a
backward pass over information sets is exact: information sets met at the same sequence lie in
disjoint subtrees, so their frontiers add (Minkowski sum) and each set's frontier is the union over
its actions. Otherwise (a team with nonclassical information) the solver fixes the information sets
at the first point where two sequences differ, enumerates all their action assignments, and runs the
backward pass on the rest; it repeats until the rest has perfect recall. This is Theorem D's
enumeration, restricted to the sets that break recall. Worst case it is exponential; see
theory/design-solver-2026-12-08/NOTE.md for the scaling results.

Run: python3 -B tools/design_solver.py SPEC.json      (prints the optimum and certificate)
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from itertools import product


# ---------------------------------------------------------------- builders
def fr(x):
    if isinstance(x, F):
        return x
    if isinstance(x, bool):
        return F(int(x))
    if isinstance(x, int):
        return F(x)
    if isinstance(x, str):
        return F(x)
    raise TypeError(f"exact number required, got {x!r} (floats are refused)")


def chance(branches):
    return {"chance": [[fr(p), c] for p, c in branches]}


def decide(infoset, actions):
    return {"decide": infoset, "actions": dict(actions)}


def leaf(charge=0, loss=0, ruin=0, accounts=None):
    d = {"leaf": {"charge": fr(charge), "loss": fr(loss), "ruin": int(ruin)}}
    if accounts:
        d["leaf"]["accounts"] = {k: [fr(a), fr(b)] for k, (a, b) in accounts.items()}
    return d


def tasks(branches):
    return {"tasks": [[n, c] for n, c in branches]}


def normalize(node, top=True):
    """Convert JSON strings to Fractions and validate the tree."""
    if "chance" in node:
        br = [[fr(p), normalize(c, False)] for p, c in node["chance"]]
        if any(p < 0 for p, _ in br) or sum(p for p, _ in br) != 1:
            raise ValueError("chance probabilities must be nonnegative and sum to exactly 1")
        return {"chance": br}
    if "decide" in node:
        if not node["actions"]:
            raise ValueError(f"empty menu at {node['decide']!r}")
        return {"decide": node["decide"], "actions": {a: normalize(c, False) for a, c in node["actions"].items()}}
    if "leaf" in node:
        lf = node["leaf"]
        raw = lf.get("ruin", 0)
        if isinstance(raw, str) or raw not in (0, 1):     # checked before conversion: 0.9 is refused, not read as 0
            raise ValueError("ruin is a 0/1 flag")
        out = {"charge": fr(lf.get("charge", 0)), "loss": fr(lf.get("loss", 0)), "ruin": int(raw)}
        if "accounts" in lf:
            out["accounts"] = {k: (fr(a), fr(b)) for k, (a, b) in lf["accounts"].items()}
        return {"leaf": out}
    if "tasks" in node:
        if not top:
            raise ValueError("a task family node must be the root")
        names = [n for n, _ in node["tasks"]]
        if len(set(names)) != len(names):
            raise ValueError("task names must be distinct (caps and certificates are keyed by name)")
        return {"tasks": [[n, normalize(c, False)] for n, c in node["tasks"]]}
    raise ValueError(f"unknown node {list(node)}")


# ---------------------------------------------------------------- pareto sets
def _dominates(a, b):
    return all(x <= y for x, y in zip(a, b))


def prune(rows):
    """rows: list of (vector, witness). Keep one row per nondominated vector."""
    rows = sorted(rows, key=lambda r: (sum(r[0]), r[0]))
    kept = []
    for v, w in rows:
        if any(_dominates(k, v) for k, _ in kept):
            continue
        kept.append((v, w))
    return kept


def minkowski(A, B):
    return prune([(tuple(x + y for x, y in zip(a, b)), wa + wb) for a, wa in A for b, wb in B])


# ---------------------------------------------------------------- information structure
def infosets(root):
    """Map infoset -> list of nodes; check action labels agree."""
    found = {}

    def walk(n):
        if "chance" in n:
            for _, c in n["chance"]:
                walk(c)
        elif "tasks" in n:
            for _, c in n["tasks"]:
                walk(c)
        elif "decide" in n:
            I = n["decide"]
            if I in found and set(found[I][0]["actions"]) != set(n["actions"]):
                raise ValueError(f"information set {I!r} offers different actions at different nodes")
            found.setdefault(I, []).append(n)
            for c in n["actions"].values():
                walk(c)
    walk(root)
    return found


def plan_enumeration(root):
    """Grow the set of enumerated information sets until the free remainder has perfect recall. The
    recall test keeps every branch of the fixed sets, a superset of the paths of any one assignment, so
    a pass holds for every assignment."""
    fixed_names = set()
    while True:
        br = _breakers_all(root, fixed_names)
        if not br:
            return sorted(fixed_names, key=str)
        fixed_names |= br


def _breakers_all(root, fixed_names):
    """Recall check with the fixed sets' branches ALL kept (a superset of any single assignment's paths)."""
    seqs = {}

    def walk(n, seq):
        if "chance" in n:
            for _, c in n["chance"]:
                walk(c, seq)
        elif "tasks" in n:
            for _, c in n["tasks"]:
                walk(c, seq)
        elif "decide" in n:
            I = n["decide"]
            if I in fixed_names:
                for c in n["actions"].values():
                    walk(c, seq)
                return
            seqs.setdefault(I, set()).add(seq)
            for a, c in n["actions"].items():
                walk(c, seq + ((I, a),))
    walk(root, ())
    out = set()
    for I, ss in seqs.items():
        if len(ss) < 2:
            continue
        ss = sorted(ss, key=len)
        base = ss[0]
        for s in ss[1:]:
            k = 0
            while k < min(len(base), len(s)) and base[k] == s[k]:
                k += 1
            for seq in (base, s):          # two different sequences differ at k inside at least one of them
                if k < len(seq):
                    out.add(seq[k][0])
    return out


# ---------------------------------------------------------------- the exact frontier
def _task_count(root):
    return len(root["tasks"]) if "tasks" in root else 1


def frontier(root, fixed, ntask):
    """Nondominated rows (vector of length 3*ntask, witness tuple) with `fixed` infosets pinned."""
    dim = 3 * ntask

    def solve_group(items):
        const = [F(0)] * dim
        groups = {}
        stack = list(items)
        while stack:
            n, wt, t = stack.pop()
            if wt == 0:
                continue
            if "leaf" in n:
                lf = n["leaf"]
                const[3*t] += wt * lf["charge"]
                const[3*t+1] += wt * lf["loss"]
                const[3*t+2] += wt * lf["ruin"]
            elif "chance" in n:
                for p, c in n["chance"]:
                    stack.append((c, wt * p, t))
            elif "tasks" in n:
                for k, (_, c) in enumerate(n["tasks"]):
                    stack.append((c, wt, k))
            else:
                I = n["decide"]
                if I in fixed:
                    stack.append((n["actions"][fixed[I]], wt, t))
                else:
                    groups.setdefault(I, []).append((n, wt, t))
        result = [(tuple(const), ())]
        for I, members in groups.items():
            opts = []
            for a in members[0][0]["actions"]:
                sub = solve_group([(n["actions"][a], wt, t) for n, wt, t in members])
                opts += [(v, ((I, a),) + w) for v, w in sub]
            result = minkowski(result, prune(opts))
        return result

    return solve_group([(root, F(1), 0)])


def all_rows(root):
    """Exact nondominated rows over every deterministic legal policy (Theorem D enumeration)."""
    sets = infosets(root)
    enum = plan_enumeration(root)
    ntask = _task_count(root)
    rows = []
    for combo in product(*[list(sets[I][0]["actions"]) for I in enum]):
        fixed = dict(zip(enum, combo))
        rows += [(v, tuple(fixed.items()) + w) for v, w in frontier(root, fixed, ntask)]
    return prune(rows), enum


def brute_rows(root):
    """Reference: evaluate every complete deterministic policy (for tests only)."""
    sets = infosets(root)
    names = sorted(sets, key=str)
    ntask = _task_count(root)
    rows = []
    for combo in product(*[list(sets[I][0]["actions"]) for I in names]):
        pol = dict(zip(names, combo))
        rows.append((evaluate(root, pol, ntask), tuple(pol.items())))
    return prune(rows)


def evaluate(root, policy, ntask=None):
    ntask = ntask or _task_count(root)
    v = [F(0)] * (3 * ntask)
    stack = [(root, F(1), 0)]
    while stack:
        n, wt, t = stack.pop()
        if wt == 0:
            continue
        if "leaf" in n:
            lf = n["leaf"]
            v[3*t] += wt * lf["charge"]; v[3*t+1] += wt * lf["loss"]; v[3*t+2] += wt * lf["ruin"]
        elif "chance" in n:
            stack += [(c, wt * p, t) for p, c in n["chance"]]
        elif "tasks" in n:
            stack += [(c, wt, k) for k, (_, c) in enumerate(n["tasks"])]
        else:
            stack.append((n["actions"][policy[n["decide"]]], wt, t))
    return tuple(v)


# ---------------------------------------------------------------- exact LP (rational simplex, Bland's rule)
def lp_min(c, A, b):
    """min c.x s.t. A x = b, x >= 0 (b >= 0 after sign fix). Returns (value, x) or None if infeasible.
    Two-phase simplex in exact Fractions with Bland's anti-cycling rule. Feasible region assumed bounded."""
    m, n = len(A), len(c)
    A = [[fr(x) for x in row] for row in A]; b = [fr(x) for x in b]; c = [fr(x) for x in c]
    for i in range(m):
        if b[i] < 0:
            A[i] = [-x for x in A[i]]; b[i] = -b[i]
    # phase 1 tableau with artificials n..n+m-1
    T = [A[i] + [F(1) if j == i else F(0) for j in range(m)] + [b[i]] for i in range(m)]
    basis = [n + i for i in range(m)]

    def pivot(r, col):
        pv = T[r][col]
        T[r] = [x / pv for x in T[r]]
        for i in range(m):
            if i != r and T[i][col] != 0:
                f = T[i][col]
                T[i] = [x - f * y for x, y in zip(T[i], T[r])]
        basis[r] = col

    def run(cost, allowed):
        while True:
            red = {j: cost[j] - sum(cost[basis[i]] * T[i][j] for i in range(m)) for j in allowed}
            enter = next((j for j in sorted(allowed) if red[j] < 0), None)
            if enter is None:
                return
            ratios = [(T[i][-1] / T[i][enter], basis[i], i) for i in range(m) if T[i][enter] > 0]
            if not ratios:
                raise ValueError("unbounded LP")
            _, _, r = min(ratios)
            pivot(r, enter)

    cost1 = [F(0)] * n + [F(1)] * m
    run(cost1, range(n + m))
    if sum(T[i][-1] for i in range(m) if basis[i] >= n) != 0:
        return None
    for i in range(m):  # drive artificials out of the basis
        if basis[i] >= n:
            col = next((j for j in range(n) if T[i][j] != 0), None)
            if col is not None:
                pivot(i, col)
    cost2 = c + [F(0)] * m
    run(cost2, [j for j in range(n)])
    x = [F(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][-1]
    return sum(ci * xi for ci, xi in zip(c, x)), x


# ---------------------------------------------------------------- infeasibility certificate for several caps
def _farkas_caps(risks, caps):
    """max over mu in the simplex of min_u sum_t mu_t (r_tu - eps_t). If positive, mu certifies that no
    lottery q has sum_u q_u r_tu <= eps_t for all t (multiply and sum: a contradiction). By the minimax
    theorem (LP duality) the value is positive exactly when the cap system is infeasible."""
    T, N = len(caps), len(risks)
    # variables: mu_1..mu_T, s+, s-, slack_1..slack_N ; rows: s - sum_t mu_t (r_tu - eps_t) + slack_u = 0
    A, b = [], []
    A.append([F(1)] * T + [F(0), F(0)] + [F(0)] * N); b.append(F(1))
    for u, row in enumerate(risks):
        line = [-(row[t] - caps[t]) for t in range(T)] + [F(1), F(-1)] + [F(0)] * N
        line[T + 2 + u] = F(1)
        A.append(line); b.append(F(0))
    # bound s- so the LP is bounded; the optimum s is at least -max|r_tu - eps_t| > -bound, so the cut never binds
    bound = 1 + max([abs(row[t] - caps[t]) for row in risks for t in range(T)] or [F(0)])
    A.append([F(0)] * T + [F(0), F(1)] + [F(0)] * N + [F(1)]); b.append(F(bound))
    for line in A[:-1]:
        line.append(F(0))
    c = [F(0)] * T + [F(-1), F(1)] + [F(0)] * (N + 1)
    val, x = lp_min(c, A, b)
    return x[:T], -val


# ---------------------------------------------------------------- objectives
def _hull_single_cap(pts, eps):
    """pts: (r, j, idx). Program (1) with one cap: the lower convex hull of (r, j) at r = eps gives the
    value, a single row or a straddling pair, and a supporting price lambda >= 0 (Theorem P-epsilon,
    CORE.md:124-128). Returns None if every row exceeds the cap."""
    best = {}
    for r, j, _ in pts:
        if r not in best or j < best[r]:
            best[r] = j
    P = sorted(best.items())
    if P[0][0] > eps:
        return None
    hull = []
    for p in P:
        while len(hull) >= 2 and ((hull[-1][0]-hull[-2][0])*(p[1]-hull[-2][1])
                                  - (hull[-1][1]-hull[-2][1])*(p[0]-hull[-2][0])) <= 0:
            hull.pop()
        hull.append(p)
    jmin = min(h[1] for h in hull)
    k = min(i for i, h in enumerate(hull) if h[1] == jmin)   # leftmost least-j vertex
    if hull[k][0] <= eps:
        return jmin, [(F(1), hull[k])], F(0)
    i = max(i for i in range(k) if hull[i][0] <= eps)        # hull[i].r <= eps < hull[i+1].r
    lo, hi = hull[i], hull[i+1]
    lam = (lo[1]-hi[1]) / (hi[0]-lo[0])
    if lo[0] == eps:
        return lo[1], [(F(1), lo)], lam
    q = (hi[0]-eps) / (hi[0]-lo[0])
    return q*lo[1] + (1-q)*hi[1], [(q, lo), (1-q, hi)], lam


def solve(spec):
    spec = dict(spec)
    root = normalize(spec["tree"])
    w = fr(spec.get("stake", 1))
    lottery = bool(spec.get("lottery", True))
    objective = spec.get("objective", "expected")
    if w < 0:
        raise ValueError("the stake must be nonnegative (dominance pruning and Theorem D assume it)")
    if objective not in ("expected", "worst_cost", "worst_regret"):
        raise ValueError(f"unknown objective {objective!r}")
    if objective != "expected" and "tasks" not in root:
        raise ValueError(f"objective {objective!r} needs a task-family root ({{'tasks': [...]}}); "
                         "for one known task use 'expected'")
    names = [n for n, _ in root["tasks"]] if "tasks" in root else ["task"]
    T = len(names)
    caps = spec.get("cap", 1)
    caps = [fr(caps.get(n)) for n in names] if isinstance(caps, dict) else [fr(caps)] * T
    rows, enum = all_rows(root)
    out = {"tasks": names, "stake": w, "caps": caps, "lottery": lottery, "enumerated_infosets": enum,
           "rows": rows, "n_infosets": len(infosets(root))}

    def j_of(v, t):
        return v[3*t] + w * v[3*t+1]

    def r_of(v, t):
        return v[3*t+2]

    least_risk = [min(r_of(v, t) for v, _ in rows) for t in range(T)]
    out["least_risk"] = least_risk
    if T == 1 and objective == "expected":
        feas = [(j_of(v, 0), v, wit) for v, wit in rows if r_of(v, 0) <= caps[0]]
        out["deterministic"] = min(feas, key=lambda x: x[0]) if feas else None
        if not lottery:
            out["value"] = out["deterministic"][0] if feas else None
        else:
            res = _hull_single_cap([(r_of(v, 0), j_of(v, 0), i) for i, (v, _) in enumerate(rows)], caps[0])
            if res is None:
                out["value"] = None
            else:
                val, mix, lam = res
                lookup = {}
                for v, wit in rows:
                    lookup.setdefault((r_of(v, 0), j_of(v, 0)), (v, wit))
                out["value"] = val
                out["mix"] = [(q, lookup[pt]) for q, pt in mix]
                out["lambda"] = lam
                # certificate: every row satisfies j + lam (r - eps) >= val (dominated rows follow by positivity)
                assert all(j_of(v, 0) + lam * (r_of(v, 0) - caps[0]) >= val for v, _ in rows)
                assert lam >= 0
        if out["value"] is None:
            out["infeasible"] = {"least_risk": least_risk[0], "cap": caps[0]}
        return out
    # task family (or several tasks): program (2) or deterministic minimax
    if objective == "expected":
        raise ValueError("a task family needs objective worst_cost or worst_regret")
    base = [F(0)] * T
    if objective == "worst_regret":
        for t, (n, sub) in enumerate(root["tasks"]):
            s = solve({"stake": w, "cap": caps[t], "lottery": lottery, "tree": sub})
            if s["value"] is None:
                raise ValueError(f"known-task baseline infeasible for {n}")
            base[t] = s["value"]
    out["baseline"] = base
    if not lottery:
        feas = [(max(j_of(v, t) - base[t] for t in range(T)), v, wit) for v, wit in rows
                if all(r_of(v, t) <= caps[t] for t in range(T))]
        out["value"] = min(feas, key=lambda x: x[0])[0] if feas else None
        out["deterministic"] = min(feas, key=lambda x: x[0]) if feas else None
        if out["value"] is None:
            # certificate: every nondominated row violates some cap (dominated rows have larger risks)
            viol = [next(t for t in range(T) if r_of(v, t) > caps[t]) for v, _ in rows]
            out["infeasible"] = {"kind": "every deterministic row violates a cap",
                                 "violated_task_per_row": [names[t] for t in viol],
                                 "least_risk_per_task": least_risk, "cap": caps}
        return out
    # variables: q_1..q_N, z+, z-, slacks s_t (cost), u_t (risk)
    N = len(rows)
    nv = N + 2 + 2 * T
    A, b = [], []
    A.append([F(1)] * N + [F(0)] * (2 + 2 * T)); b.append(F(1))
    for t in range(T):
        row = [j_of(v, t) for v, _ in rows] + [F(-1), F(1)] + [F(0)] * (2 * T)
        row[N + 2 + t] = F(1)
        A.append(row); b.append(base[t])
        row = [r_of(v, t) for v, _ in rows] + [F(0), F(0)] + [F(0)] * (2 * T)
        row[N + 2 + T + t] = F(1)
        A.append(row); b.append(caps[t])
    c = [F(0)] * N + [F(1), F(-1)] + [F(0)] * (2 * T)
    # bound z- to keep the LP bounded: z >= min entry, so z- <= max(0, -min)
    lo = min(min(j_of(v, t) - base[t] for v, _ in rows) for t in range(T))
    A.append([F(0)] * N + [F(0), F(1)] + [F(0)] * (2 * T) + [F(1)]); b.append(max(F(0), -lo))
    for row in A[:-1]:
        row.append(F(0))
    c.append(F(0))
    res = lp_min(c, A, b)
    if res is None:
        out["value"] = None
        mu, gap = _farkas_caps([[r_of(v, t) for t in range(T)] for v, _ in rows], caps)
        assert gap > 0 and all(sum(m * (row[t] - caps[t]) for t, m in enumerate(mu)) >= gap
                               for row in ([r_of(v, t) for t in range(T)] for v, _ in rows))
        out["infeasible"] = {"kind": "no public lottery meets every cap",
                             "farkas_multiplier": dict(zip(names, mu)), "margin": gap,
                             "least_risk_per_task": least_risk, "cap": caps}
        return out
    val, x = res
    out["value"] = val
    out["mix"] = [(x[i], rows[i]) for i in range(N) if x[i] > 0]
    return out


# ---------------------------------------------------------------- sequence form (perfect recall, polynomial size)
def sequence_form_value(spec):
    """Program (1) for a designer with perfect recall, as ONE linear program of size linear in the tree:
    variables are realization weights x_s of the designer's sequences s = ((I1,a1),...,(Ik,ak)), with
    x_() = 1 and sum_a x_(s,(I,a)) = x_s at every information set I reached after s (Koller & Megiddo
    1992; von Stengel 1996). Expected charge, loss and risk are linear in x; the cap is one row. By Kuhn's
    theorem (1953) realization plans are exactly the outcome distributions of lotteries over complete
    deterministic plans, so the value equals program (1). Refuses trees without perfect recall."""
    root = normalize(spec["tree"])
    if "tasks" in root:
        raise ValueError("sequence form here covers one task")
    if _breakers_all(root, set()):
        raise ValueError("no perfect recall: use solve() (enumerates the recall-breaking sets)")
    w = fr(spec.get("stake", 1)); eps = fr(spec.get("cap", 1))
    seq_index = {(): 0}
    parent_of_set = {}
    leaves = []                                   # (seq, weight, leaf)

    def walk(n, seq, wt):
        if wt == 0:
            return
        if "leaf" in n:
            leaves.append((seq, wt, n["leaf"]))
        elif "chance" in n:
            for p, c in n["chance"]:
                walk(c, seq, wt * p)
        else:
            I = n["decide"]
            parent_of_set[I] = seq
            for a, c in n["actions"].items():
                s2 = seq + ((I, a),)
                seq_index.setdefault(s2, len(seq_index))
                walk(c, s2, wt)
    walk(root, (), F(1))
    nseq = len(seq_index)
    obj = [F(0)] * nseq; risk = [F(0)] * nseq
    for seq, wt, lf in leaves:
        k = seq_index[seq]
        obj[k] += wt * (lf["charge"] + w * lf["loss"]); risk[k] += wt * lf["ruin"]
    A, b = [], []
    row = [F(0)] * (nseq + 1); row[0] = F(1); A.append(row); b.append(F(1))
    for I, ps in parent_of_set.items():
        row = [F(0)] * (nseq + 1)
        row[seq_index[ps]] -= 1
        for s2, k in seq_index.items():
            if s2 and s2[-1][0] == I:
                row[k] += 1
        A.append(row); b.append(F(0))
    A.append(risk + [F(1)]); b.append(eps)          # risk + slack = eps
    res = lp_min(obj + [F(0)], A, b)
    return None if res is None else res[0]


# ---------------------------------------------------------------- self-interest check
def deviation_check(spec, policy, agent_of, stakes=None):
    """For each party, its best unilateral deviation from `policy` on its own account (leaf accounts),
    every other party's rule held fixed; no cap. agent_of: infoset -> party, for EVERY information set.
    stakes: optional {party: w_i >= 0} for the party's own cost c_i + w_i l_i (default: the spec stake;
    use the same stakes as tools/strategic_design.py). Returns {party: gain}.

    A unilateral deviation is scored against the rivals' complete rules, including their responses at
    information sets the policy never reaches: an unreached rival entry decides what a deviation meets.
    A solver witness can omit such entries (they do not change the team's row), so a partial policy is
    refused: complete it, or use deviation_range() to see how the answer depends on the omitted entries.
    (Before 9 Dec 2026 an omitted rival entry was silently left free for the deviator to choose, so a
    stay/enter witness read gain 1, 0 or 1 depending on the completion; tools/test_strategic_design.py.)"""
    root = normalize(spec["tree"])
    sets = infosets(root)
    unassigned = sorted((I for I in sets if I not in agent_of), key=str)
    if unassigned:
        raise ValueError(f"agent_of must name the party of every information set; missing {unassigned}")
    missing = sorted((I for I in sets if I not in policy), key=str)
    if missing:
        raise ValueError(f"the policy is incomplete: no action at {missing}; complete it or call deviation_range()")
    parties = _check_deviation_inputs(root, sets, policy, agent_of, stakes)
    return {party: (_deviation_gain(root, spec, policy, agent_of, party, stakes) if party in
                    set(agent_of[I] for I in sets) else F(0)) for party in parties}


def _account_holders(n, out=None):
    out = set() if out is None else out
    if "leaf" in n:
        out.update(n["leaf"].get("accounts", {}).keys())
    elif "chance" in n:
        for _, c in n["chance"]:
            _account_holders(c, out)
    elif "decide" in n:
        for c in n["actions"].values():
            _account_holders(c, out)
    return out


def _check_deviation_inputs(root, sets, policy, agent_of, stakes):
    """Refuse entries for unknown information sets or actions that are not on the menu, and stakes for
    unknown parties; return every party (movers and passive account holders), sorted."""
    for I, a in policy.items():
        if I not in sets:
            raise ValueError(f"the policy names an unknown information set {I!r}")
        if a not in sets[I][0]["actions"]:
            raise ValueError(f"the policy action {a!r} at {I!r} is not on its menu {sorted(sets[I][0]['actions'], key=repr)}")
    parties = sorted(set(agent_of[I] for I in sets) | _account_holders(root), key=str)
    bad = [q for q in (stakes or {}) if q not in parties]
    if bad:
        raise ValueError(f"stakes name unknown parties {bad}")
    return parties


def _deviation_gain(root, spec, policy, agent_of, party, stakes=None):
    fixed = {I: a for I, a in policy.items() if agent_of.get(I) != party}

    def acct(n):
        if "leaf" in n:
            c, l = n["leaf"].get("accounts", {}).get(party, (F(0), F(0)))
            return {"leaf": {"charge": c, "loss": l, "ruin": 0}}
        if "chance" in n:
            return {"chance": [[p, acct(c)] for p, c in n["chance"]]}
        if "decide" in n:
            if n["decide"] in fixed:
                return acct(n["actions"][fixed[n["decide"]]])
            return {"decide": n["decide"], "actions": {a: acct(c) for a, c in n["actions"].items()}}
        raise ValueError("deviation_check supports single-task trees")
    sub = acct(root)
    w_i = fr((stakes or {}).get(party, spec.get("stake", 1)))
    if w_i < 0:
        raise ValueError("own stakes must be nonnegative (the row pruning assumes it)")
    own = {I: a for I, a in policy.items() if agent_of.get(I) == party}
    cur = evaluate(sub, own)
    best = min(v[0] + w_i * v[1] for v, _ in all_rows(sub)[0])
    return (cur[0] + w_i * cur[1]) - best


def deviation_range(spec, policy, agent_of, stakes=None):
    """{party: (least gain, greatest gain)} over every completion of the entries `policy` omits (the
    party's own and its rivals'). Equal ends mean the omitted entries do not matter for that party;
    otherwise the incentive question is not determined by the witness alone."""
    root = normalize(spec["tree"])
    sets = infosets(root)
    unassigned = sorted((I for I in sets if I not in agent_of), key=str)
    if unassigned:
        raise ValueError(f"agent_of must name the party of every information set; missing {unassigned}")
    parties = _check_deviation_inputs(root, sets, policy, agent_of, stakes)
    movers = set(agent_of[I] for I in sets)
    open_sets = sorted((I for I in sets if I not in policy), key=str)
    out = {}
    combos = list(product(*[sorted(sets[I][0]["actions"], key=repr) for I in open_sets]))
    for party in parties:
        if party not in movers:
            out[party] = (F(0), F(0))
            continue
        vals = []
        for combo in combos:
            full = dict(policy); full.update(zip(open_sets, combo))
            vals.append(_deviation_gain(root, spec, full, agent_of, party, stakes))
        out[party] = (min(vals), max(vals))
    return out


# ---------------------------------------------------------------- certified bounds for large trees
def relaxation_lower_bound(spec):
    """Lower bound on the deterministic capped optimum's Lagrangian dual: give every choice full
    information (each node its own information set). Enlarging the policy set cannot raise the
    infimum (CORE.md:13), so this is a valid lower bound on the lottery value V_eps for any
    lambda >= 0: min_u j + lambda (r - eps). Returns the best bound over a lambda grid supplied."""
    root = normalize(spec["tree"])
    w = fr(spec.get("stake", 1)); eps = fr(spec.get("cap", 1))
    lambdas = [fr(x) for x in spec.get("lambdas", [0])]

    def best(n, lam):
        if "leaf" in n:
            lf = n["leaf"]
            return lf["charge"] + w * lf["loss"] + lam * lf["ruin"]
        if "chance" in n:
            return sum(p * best(c, lam) for p, c in n["chance"] if p)
        return min(best(c, lam) for c in n["actions"].values())
    return max(best(root, lam) - lam * eps for lam in lambdas)


def coordinate_descent(spec, policy=None, sweeps=50):
    """Upper bound: one-information-set-at-a-time exact improvement of a deterministic policy
    (person-by-person optimization) for j + lambda*max(0, r - eps)-free form: minimize j subject to r <= eps
    lexicographically (first risk excess, then j). Stops at a person-by-person optimum. Returns
    (j, r, policy). Each step is exact; the end point need not be the team optimum."""
    root = normalize(spec["tree"])
    w = fr(spec.get("stake", 1)); eps = fr(spec.get("cap", 1))
    sets = infosets(root)
    pol = dict(policy or {I: sorted(nodes[0]["actions"], key=str)[0] for I, nodes in sets.items()})

    def score(p):
        v = evaluate(root, p, 1)
        return (max(F(0), v[2] - eps), v[0] + w * v[1]), v
    cur, v = score(pol)
    for _ in range(sweeps):
        moved = False
        for I in sorted(sets, key=str):
            for a in sorted(sets[I][0]["actions"], key=str):
                if a == pol[I]:
                    continue
                trial = dict(pol); trial[I] = a
                s, tv = score(trial)
                if s < cur:
                    pol, cur, v, moved = trial, s, tv, True
        if not moved:
            break
    return v[0] + w * v[1], v[2], pol


# ---------------------------------------------------------------- CLI
def report(out):
    print(f"information sets={out['n_infosets']}; enumerated (recall-breaking)={len(out['enumerated_infosets'])}; "
          f"nondominated rows={len(out['rows'])}")
    if out.get("value") is None:
        inf = out.get("infeasible", {})
        if "kind" in inf:
            print(f"INFEASIBLE ({inf['kind']}): " + (f"multiplier {inf['farkas_multiplier']}, margin {inf['margin']}"
                                                     if "farkas_multiplier" in inf else
                                                     f"violated tasks per row {inf['violated_task_per_row']}"))
        else:
            print(f"INFEASIBLE: least achievable risk {inf.get('least_risk')} exceeds cap {inf.get('cap')}")
        return
    if out.get("deterministic"):
        print(f"best deterministic J={out['deterministic'][0]}")
    print(f"optimal value={out['value']}" + (f"; supporting price lambda={out['lambda']}" if "lambda" in out else ""))
    for q, (v, wit) in out.get("mix", []):
        print(f"  q={q} row={tuple(str(x) for x in v)} policy={dict(wit)}")


def load(path):
    with open(path) as f:
        return json.load(f)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    report(solve(load(sys.argv[1])))
