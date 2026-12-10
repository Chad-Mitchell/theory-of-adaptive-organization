#!/usr/bin/env python3
"""What a solver answer is worth when the model is only approximately right (V_eps, CORE.md:9-11).

Plain version: give the solver an honest error bar on every plan's cost and risk, and it returns two
numbers, a guaranteed floor and a guaranteed ceiling on the true best cost, plus a plan that achieves the
ceiling. If the two worlds you cannot tell apart need different plans, it says so instead of guessing.
Two different things are separated: noise (errors that more of the same trials would shrink) and
questions the available trials can never settle (no common safe plan across the candidate worlds).

1. cap_shift(spec, dJ, dr): if EVERY legal plan's true cost is within dJ of the model and its true
   ruin probability within dr, then
        Vhat(eps + dr) - dJ  <=  V(eps)  <=  Vhat(eps - dr) + dJ ,
   and any model witness at eps - dr is truly safe at eps and truly costs at most its modeled cost + dJ.
   Proof: {rhat <= eps - dr} is inside {r <= eps}, which is inside {rhat <= eps + dr}; costs move by at
   most dJ (Lean: formal/lean/GTAO/FinalForm/ModelError.lean, model_error_lower/upper; lotteries keep
   the same error, model_error_mixture). If the outer problem is infeasible, true infeasibility is
   certified; if only the inner one is, whether a truly safe plan exists is UNKNOWN (not "no").
   The errors must hold for every plan that could be better, not only for the plan that was run: a
   calibrated deployed plan says nothing about an untried cheaper one (test_model_error.py).
2. clipped(spec, dJ, dr): the sharper box on deterministic rows: clip each row's risk interval to
   [0,1] before optimizing (Astra run of 9 Dec 2026). Its two ends are attained by some table inside the
   stated intervals (rectangular uncertainty); with a shared kernel they need not be.
3. tv_radii(spec, eta, bC, bl): from errors in the world itself. If at every chance node the true
   next-outcome distribution is within total variation eta of the model (and leaf charges within bC,
   losses within bl, the ruin event unchanged), then for every complete plan the path distributions are
   within rho = 1 - (1 - eta)^k (k = most chance nodes on a path; coupling), so
   dJ = bC + w*bl + B*rho with B the span of the modeled leaf scores c + w l, and dr = rho.
   (Lean: tv_expectation gives the step from path distance to expectation.)
4. cant_tell(specs, eta): several candidate worlds on the same plan menu, which no allowed observation
   separates. A single plan (or public lottery) that is safe in every world and within eta of each world's
   own best exists iff the returned least excess is <= eta. Least excess = the worst-regret program with
   one task per world (design_solver task families, CORE.md:31). If it is positive, that excess is the
   price of not knowing which world you are in; more trials of the same kind cannot remove it. If no
   common safe plan exists at all, the answer is "no safe decision without new information".
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import design_solver as ds  # noqa: E402


def _complete(root, wit):
    """A deployable witness must name an action everywhere: off-path entries can get true mass."""
    pol = dict(wit)
    for I, nodes in ds.infosets(root).items():
        pol.setdefault(I, sorted(nodes[0]["actions"])[0])
    return pol


def _solve(spec, cap):
    if cap < 0:
        return None
    out = ds.solve(dict(spec, cap=min(cap, F(1))))
    return out if out.get("value") is not None else None


def cap_shift(spec, dJ, dr):
    """{'lower', 'upper', 'witness', 'status'}; witness = [(weight, complete policy)]."""
    root = ds.normalize(spec["tree"])
    eps, dJ, dr = ds.fr(spec.get("cap", 1)), ds.fr(dJ), ds.fr(dr)
    if dJ < 0 or dr < 0:
        raise ValueError("error radii are nonnegative")
    outer, inner = _solve(spec, eps + dr), _solve(spec, eps - dr)
    res = {"lower": None if outer is None else outer["value"] - dJ,
           "upper": None if inner is None else inner["value"] + dJ, "witness": []}
    if inner is not None:
        if inner.get("mix"):
            res["witness"] = [(q, _complete(root, wit)) for q, (_, wit) in inner["mix"]]
        else:
            res["witness"] = [(F(1), _complete(root, inner["deterministic"][2]))]
    res["status"] = ("true problem infeasible" if outer is None else
                     "bracket" if inner is not None else "lower bound only; true feasibility unknown")
    return res


def _pure_rows(spec):
    root = ds.normalize(spec["tree"])
    w = ds.fr(spec.get("stake", 1))
    return [(v[0] + w * v[1], v[2]) for v, _ in ds.all_rows(root)[0]]   # pruning survives uniform shifts


def _best(rows, eps, lottery):
    feas = [j for j, r in rows if r <= eps]
    best = min(feas) if feas else None
    if lottery:
        for (j1, r1), (j2, r2) in product(rows, rows):
            if r1 <= eps < r2 and j2 < j1:
                v = j1 + (j2 - j1) * (eps - r1) / (r2 - r1)
                best = v if best is None or v < best else best
    return best


def clipped(spec, dJ, dr):
    """Sharper bracket on deterministic rows with risk intervals clipped to [0, 1]."""
    eps, dJ, dr = ds.fr(spec.get("cap", 1)), ds.fr(dJ), ds.fr(dr)
    lottery = bool(spec.get("lottery", True))
    rows = _pure_rows(spec)
    lo = _best([(j - dJ, max(F(0), r - dr)) for j, r in rows], eps, lottery)
    up = _best([(j + dJ, min(F(1), r + dr)) for j, r in rows], eps, lottery)
    return {"lower": lo, "upper": up}


def tv_radii(spec, eta, bC=0, bl=0):
    """(dJ, dr) from a per-chance-node total-variation error eta and leaf errors bC, bl."""
    root = ds.normalize(spec["tree"])
    w, eta = ds.fr(spec.get("stake", 1)), ds.fr(eta)
    scores, depth = [], [0]

    def walk(n, k):
        if "leaf" in n:
            scores.append(n["leaf"]["charge"] + w * n["leaf"]["loss"]); depth[0] = max(depth[0], k)
        elif "chance" in n:
            for _, c in n["chance"]:
                walk(c, k + 1)
        else:
            for c in n["actions"].values():
                walk(c, k)
    walk(root, 0)
    rho = 1 - (1 - eta) ** depth[0]
    return ds.fr(bC) + w * ds.fr(bl) + (max(scores) - min(scores)) * rho, rho


def cant_tell(specs, eta=0, lottery=True, stake=1):
    """specs: list of (name, tree, cap) worlds with the same information sets and actions."""
    fam = {"stake": stake, "lottery": lottery, "objective": "worst_regret",
           "cap": {n: c for n, _, c in specs}, "tree": {"tasks": [[n, t] for n, t, _ in specs]}}
    try:
        out = ds.solve(fam)
    except ValueError as e:         # some world has no safe plan at all
        return {"status": "a world has no safe plan", "detail": str(e)}
    if out.get("value") is None:
        return {"status": "no plan is safe in every world: no safe decision without new information",
                "least_excess": None}
    v = out["value"]
    return {"least_excess": v, "status": "common decision within eta" if v <= ds.fr(eta) else
            "worlds need different plans: least excess over each world's best is %s" % v}
