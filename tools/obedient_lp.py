#!/usr/bin/env python3
"""Exact optimal obedient design: V_eps (CORE.md:11) when some parts best-respond.

The designer draws one joint recommendation a ~ x(a) before play (the free common draw of the solver's
public-lottery program, CORE.md:29) and tells each part only its own component. Instruction followers
carry it out. Strategic parts carry it out only if obeying is a best reply given what the recommendation
tells them (obedience; Aumann 1974/1987, Myerson 1982/1986, Forges 1986 - KNOWN). The program is

    min_x  sum_a x(a) J(a)                      J = c + w d, the designer's staked cost (CORE.md:9-11)
    s.t.   sum_a x(a) r(a) <= eps               ex ante ruin cap
           for every strategic part i and actions s, s' in its menu R_i:
           sum_{a_-i} x(s, a_-i) [K_i(s, a_-i) + p_i(s, a_-i) - K_i(s', a_-i) - p_i(s', a_-i)] <= 0
           optional participation: sum_a x(a) [K_i(a) + p_i(a)] <= O_i  for every part i given an outside
                                   option O_i (followers included: a follower may still leave)
           optional interim cap:   sum_{a_-i} x(s, a_-i) [r(s, a_-i) - eps] <= 0   for every part i, action s
           optional per-branch cap: x(a) = 0 whenever r(a) > eps
           x >= 0, sum x = 1, x(a) = 0 off the enforced menus R = prod_i R_i.

K_i is part i's own cost (its own charge plus its own staked loss), p_i a per-profile transfer it pays,
charged on the ACTUAL profile on both sides. With no strategic parts this is exactly the solver's
lottery program over the same rows; with every part strategic and no cap it is the correlated-
equilibrium program. Everything is exact rational arithmetic (the solver's two-phase simplex,
tools/design_solver.py lp_min). brute_force() enumerates every vertex of the same polytope as an
independent check.

Spec (Python dict or JSON):
  {"players": ["A","B"], "actions": {"A": [...], "B": [...]},
   "profiles": [{"a": {"A": .., "B": ..}, "J": "..", "r": 0, "K": {"A": "..", "B": ".."},
                 "p": {"A": ".."}}],                # p optional
   "strategic": ["A","B"],  "menus": {"A": [...]},  # menus optional (default: all actions)
   "cap": "1/4", "cap_kind": "ex_ante" | "interim" | "per_branch", "outside": {"A": ".."}}
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction as F
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_solver import fr, lp_min  # noqa: E402


def _rows(spec):
    """The program as a list of (coefficient row over profiles, sense, rhs); sense '<=' or '='."""
    P = spec["players"]
    menus = {i: set(spec.get("menus", {}).get(i, spec["actions"][i])) for i in P}
    prof = [q for q in spec["profiles"] if all(q["a"][i] in menus[i] for i in P)]
    cap_kind = spec.get("cap_kind", "ex_ante")
    if cap_kind not in ("ex_ante", "interim", "per_branch"):
        raise ValueError(f"unknown cap_kind {cap_kind!r}")
    eps = fr(spec["cap"]) if spec.get("cap") is not None else None
    if eps is not None and cap_kind == "per_branch":
        prof = [q for q in prof if fr(q["r"]) <= eps]
    idx = {tuple(q["a"][i] for i in P): k for k, q in enumerate(prof)}
    n = len(prof)

    def cost(q, i):
        return fr(q["K"][i]) + fr(q.get("p", {}).get(i, 0))

    rows = [([F(1)] * n, "=", F(1))]
    if eps is not None and cap_kind == "ex_ante":
        rows.append(([fr(q["r"]) for q in prof], "<=", eps))
    for i in P:                      # interim cap and participation bind followers too
        for s in menus[i]:
            if eps is not None and cap_kind == "interim":
                rows.append(([fr(q["r"]) - eps if q["a"][i] == s else F(0) for q in prof], "<=", F(0)))
        if "outside" in spec and i in spec["outside"]:
            rows.append(([cost(q, i) for q in prof], "<=", fr(spec["outside"][i])))
    for i in spec.get("strategic", []):
        pos = P.index(i)
        for s in menus[i]:
            for s2 in menus[i]:
                if s2 == s:
                    continue
                row = [F(0)] * n
                for k, q in enumerate(prof):
                    if q["a"][i] != s:
                        continue
                    alt = list(tuple(q["a"][j] for j in P)); alt[pos] = s2
                    full = next(z for z in spec["profiles"] if tuple(z["a"][j] for j in P) == tuple(alt))
                    row[k] = cost(q, i) - cost(full, i)
                rows.append((row, "<=", F(0)))
    return prof, rows


def solve(spec):
    """Exact optimum. Returns {"value", "x": {profile: prob}, "slack": per-row} or {"infeasible": True}."""
    prof, rows = _rows(spec)
    n = len(prof)
    if n == 0:
        return {"infeasible": True}
    ineq = [k for k, r in enumerate(rows) if r[1] == "<="]
    A, b = [], []
    for k, (row, sense, rhs) in enumerate(rows):
        slack = [F(0)] * len(ineq)
        if sense == "<=":
            slack[ineq.index(k)] = F(1)
        A.append(list(row) + slack); b.append(rhs)
    c = [fr(q["J"]) for q in prof] + [F(0)] * len(ineq)
    out = lp_min(c, A, b)
    if out is None:
        return {"infeasible": True}
    val, x = out
    P = spec["players"]
    sol = {tuple(q["a"][i] for i in P): x[k] for k, q in enumerate(prof) if x[k] != 0}
    check(spec, sol)
    return {"value": val, "x": sol}


def check(spec, sol):
    """Re-verify every constraint of a returned distribution exactly (raises on any violation)."""
    prof, rows = _rows(spec)
    P = spec["players"]
    keys = {tuple(q["a"][i] for i in P) for q in prof}
    off = [a for a, v in sol.items() if v != 0 and a not in keys]   # keys must be exact profile tuples
    assert not off, ("mass off the feasible profiles (menus / per-branch cap)", off)
    vec = [sol.get(tuple(q["a"][i] for i in P), F(0)) for q in prof]
    assert all(v >= 0 for v in vec)
    for row, sense, rhs in rows:
        lhs = sum(a * v for a, v in zip(row, vec))
        assert (lhs == rhs) if sense == "=" else (lhs <= rhs), (row, sense, rhs, lhs)
    return True


def _solve_square(M, v):
    """Exact Gaussian elimination; None if singular."""
    n = len(M)
    A = [list(r) + [v[i]] for i, r in enumerate(M)]
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col] / A[col][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    return [A[i][n] / A[i][i] for i in range(n)]


def brute_force(spec):
    """Independent check: enumerate every vertex of {x >= 0, rows} by choosing n tight constraints
    among the rows and the bounds x_k >= 0, solving exactly, and keeping feasible points."""
    prof, rows = _rows(spec)
    n = len(prof)
    if n == 0:
        return None
    J = [fr(q["J"]) for q in prof]
    cons = [(row, sense, rhs) for row, sense, rhs in rows]
    cons += [([F(1) if j == k else F(0) for j in range(n)], ">=", F(0)) for k in range(n)]
    eqs = [k for k, c in enumerate(cons) if c[1] == "="]
    others = [k for k, c in enumerate(cons) if c[1] != "="]
    best = None
    for pick in combinations(others, n - len(eqs)):
        tight = eqs + list(pick)
        x = _solve_square([cons[k][0] for k in tight], [cons[k][2] for k in tight])
        if x is None:
            continue
        ok = True
        for row, sense, rhs in cons:
            lhs = sum(a * v for a, v in zip(row, x))
            if (sense == "=" and lhs != rhs) or (sense == "<=" and lhs > rhs) or (sense == ">=" and lhs < rhs):
                ok = False; break
        if ok:
            val = sum(a * b for a, b in zip(J, x))
            best = val if best is None or val < best else best
    return best


def game(players, actions, J, K, r=None, **kw):
    """Builder: J(a) -> designer cost; K(a) -> {player: own cost}; r(a) -> ruin flag/prob."""
    from itertools import product
    prof = []
    for a in product(*[actions[i] for i in players]):
        d = dict(zip(players, a))
        prof.append({"a": d, "J": fr(J(d)), "r": fr(r(d) if r else 0), "K": {i: fr(v) for i, v in K(d).items()}})
    spec = {"players": players, "actions": actions, "profiles": prof}
    spec.update(kw)
    return spec


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = solve(spec)
    print(json.dumps({k: (str(v) if not isinstance(v, dict) else {",".join(map(str, a)): str(p) for a, p in v.items()})
                      for k, v in out.items()}, indent=1))
