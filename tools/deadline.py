#!/usr/bin/env python3
"""What self-interested parts do by a deadline, from where they start, with nobody coordinating them.

Plain version: a table of private costs does not say where adaptive parties end up. The same game can
settle in one step under one update clock and cycle forever under another. So this module asks the
question that can be answered exactly: given the parts' update rule and where they start, what is the
chance of each outcome at each step up to the deadline, what does the organization pay on the way, and
what is the chance of ruin by then? Two further answers are exact when their inputs are given:
  * long run, for a finite, time-homogeneous update rule: which closed classes the parts can end in, with
    what probability from the start, and, inside each class, the long-run share of rounds spent in each
    outcome (finite Markov chains: Norris 1997, Thm 1.10.2 for the time share inside a closed class, ch. 1 for the class structure and absorption; for every finite kernel, not only potential
    games). These are time shares: in a periodic class the round-by-round distribution need not converge (it does from the class's own stationary start; the
    synchronous agreement game alternates forever between 01 and 10 with shares 1/2, 1/2);
  * no rule given, only a no-regret guarantee: every limit point of the empirical distribution of play lies
    in the coarse correlated (external regret) or correlated (internal regret) equilibrium set (Hannan
    1957; Hart & Mas-Colell 2000), so every limit point of the organization's average cost lies between
    the min and max of E[J] over that set, two linear programs. These are envelopes, not a forecast of
    which point is reached, and the average need not converge.
There is no universal answer without an update rule: in Hart & Mas-Colell's (2003) deterministic
continuous-time model, no uncoupled dynamic meets their Nash-convergence requirements in every game of
their domain (stated with its scope at theory/strategic-2026-12-07/ITEM_01_transfer.md:99); that is not
a theorem about all stochastic or history-dependent rules. The table input is obedient_lp.game's format
(the format of obedient_lp.game): profiles with designer cost J, per-round ruin
probability r and private costs K; numbers are read exactly (strings, ints and Fractions).
Ruin model in by_deadline: in each round, ruin happens with probability r(current profile), independently
of earlier rounds AND of the next move given the profile played (a hazard; survivors move by the same kernel
row as everyone). A ruin event shared across rounds, or one that also selects the next state, is a different
model and is not covered.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_solver import fr, lp_min  # noqa: E402


def _norm(game):
    """A copy with exact numbers: J, r and every K_i as Fractions."""
    prof = [{"a": q["a"], "J": fr(q["J"]), "r": fr(q.get("r", 0)), "K": {i: fr(v) for i, v in q["K"].items()}}
            for q in game["profiles"]]
    if any(not (0 <= q["r"] <= 1) for q in prof):
        raise ValueError("ruin probabilities must lie in [0, 1]")
    return dict(game, profiles=prof)


def _index(game):
    P = game["players"]
    key = lambda q: tuple(q["a"][i] for i in P)  # noqa: E731
    return P, {key(q): q for q in game["profiles"]}, key


def _replies(game, idx, a, i):
    P = game["players"]; pos = P.index(i)
    out = []
    for s in game["actions"][i]:
        b = list(a); b[pos] = s; out.append((idx[tuple(b)]["K"][i], tuple(b)))
    return out


def improvement_edges(game):
    """Strict unilateral improvements: {profile: [profiles one party strictly prefers to move to]}."""
    game = _norm(game)
    P, idx, _ = _index(game)
    E = {}
    for a, q in idx.items():
        E[a] = [b for i in P for k, b in _replies(game, idx, a, i) if k < q["K"][i]]
    return E


def has_improvement_cycle(game):
    """True iff some sequence of strict unilateral improvements cycles (no finite improvement property,
    Monderer & Shapley 1996). If False, every improvement path ends at a pure Nash point."""
    E = improvement_edges(game)
    color = {}
    for root in E:                                   # iterative DFS: long acyclic chains must not overflow the stack
        if root in color:
            continue
        color[root] = 1
        stack = [(root, iter(E[root]))]
        while stack:
            u, it = stack[-1]
            for v in it:
                if color.get(v) == 1:
                    return True
                if v not in color:
                    color[v] = 1
                    stack.append((v, iter(E[v])))
                    break
            else:
                color[u] = 2
                stack.pop()
    return False


def kernel(game, rule):
    """Exact transition probabilities {a: {b: p}} for a named update rule.
      'async_best'  : one party, chosen uniformly, moves to a best reply (stays if already one; ties
                      among strictly better replies split uniformly).
      'sync_best'   : every party simultaneously moves to its best reply to the current profile (stays if
                      already best; ties to the first listed action).
      'async_better': one party chosen uniformly moves to a uniformly chosen strictly better reply, if any."""
    game = _norm(game)
    P, idx, _ = _index(game)
    n = len(P)
    T = {}
    for a, q in idx.items():
        row = {}
        if rule == "sync_best":
            b = list(a)
            for pos, i in enumerate(P):
                rep = _replies(game, idx, a, i)
                m = min(k for k, _ in rep)
                if q["K"][i] > m:
                    b[pos] = next(c for k, c in rep if k == m)[pos]
            row[tuple(b)] = F(1)
        else:
            for i in P:
                rep = _replies(game, idx, a, i)
                if rule == "async_best":
                    m = min(k for k, _ in rep)
                    targets = [a] if q["K"][i] == m else [c for k, c in rep if k == m]
                elif rule == "async_better":
                    targets = [c for k, c in rep if k < q["K"][i]] or [a]
                else:
                    raise ValueError(rule)
                for c in targets:
                    row[c] = row.get(c, F(0)) + F(1, n * len(targets))
        T[a] = row
    return T


def by_deadline(game, T, start, H):
    """Exact path statistics up to H >= 1 rounds of play (play in rounds 0..H-1, update between rounds).
    start: {profile: prob}, a distribution over profiles of the table. Returns per-round distributions,
    expected total designer cost E[sum J] counting every round (ruined or not), the same total counting
    only rounds that start unruined, the probability of no ruin through round H-1 (hazard model above),
    and the distribution of the profile in the last round."""
    game = _norm(game)
    _, idx, _ = _index(game)
    T = _check_chain(T, start)
    if H < 1:
        raise ValueError("H must be at least 1")
    alive = {a: fr(p) for a, p in start.items()}       # mass alive (no ruin yet) at profile a, round t
    plain = {a: fr(p) for a, p in start.items()}       # mass regardless of ruin
    cost = F(0); cost_alive = F(0); dists = []
    for t in range(H):
        dists.append(dict(plain))
        cost += sum(p * idx[a]["J"] for a, p in plain.items())
        cost_alive += sum(p * idx[a]["J"] for a, p in alive.items())
        alive = {a: p * (1 - idx[a]["r"]) for a, p in alive.items()}
        if t == H - 1:
            break
        nxt_a, nxt_p = {}, {}
        for a, p in alive.items():
            for b, x in T[a].items():
                nxt_a[b] = nxt_a.get(b, F(0)) + p * x
        for a, p in plain.items():
            for b, x in T[a].items():
                nxt_p[b] = nxt_p.get(b, F(0)) + p * x
        alive, plain = nxt_a, nxt_p
    return {"rounds": dists, "expected_total_J": cost, "expected_J_before_ruin": cost_alive,
            "survival": sum(alive.values()), "last": dists[-1]}


def _check_chain(T, start):
    T = {a: {b: fr(x) for b, x in row.items()} for a, row in T.items()}
    for a, row in T.items():
        if any(x < 0 for x in row.values()) or sum(row.values()) != 1 or any(b not in T for b in row):
            raise ValueError(f"row {a!r} of the kernel is not a distribution over its states")
    if any(a not in T for a in start) or any(fr(p) < 0 for p in start.values()) or \
            sum(fr(p) for p in start.values()) != 1:
        raise ValueError("start must be a distribution over the kernel's states")
    return T


def _solve_linear(A, b):
    n = len(A)
    M = [[fr(x) for x in r] + [fr(b[i])] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def long_run(T, start):
    """Closed classes of the finite chain, each with its exact stationary distribution and the
    probability of ending in it from `start`. "stationary" is the long-run share of rounds spent in each
    state once in the class (it is the limit of the round distribution from every start in the class iff the class is aperiodic)."""
    T = _check_chain(T, start)
    states = list(T)
    reach = {s: {s} for s in states}
    changed = True
    while changed:
        changed = False
        for s in states:
            new = set(reach[s])
            for u in list(reach[s]):
                new |= {v for v, p in T[u].items() if p > 0}
            if new != reach[s]:
                reach[s] = new; changed = True
    closed = []
    for s in states:
        cls = frozenset(u for u in reach[s] if s in reach[u])
        if all(reach[u] <= cls for u in cls) and cls not in closed:
            closed.append(cls)
    out = []
    trans = [s for s in states if not any(s in c for c in closed)]
    for cls in closed:
        cl = sorted(cls, key=str)
        k = len(cl)
        A = [[(T[cl[j]].get(cl[i], F(0)) - (1 if i == j else 0)) for j in range(k)] for i in range(k - 1)]
        A.append([F(1)] * k)
        pi = _solve_linear(A, [F(0)] * (k - 1) + [F(1)])
        if trans:
            M = [[(1 if u == v else 0) - T[u].get(v, F(0)) for v in trans] for u in trans]
            h = _solve_linear(M, [sum(T[u].get(c, F(0)) for c in cls) for u in trans])
            hit = dict(zip(trans, h))
        else:
            hit = {}
        prob = sum(fr(p) * (1 if a in cls else hit.get(a, F(0))) for a, p in start.items())
        out.append({"class": cl, "stationary": dict(zip(cl, pi)), "prob_from_start": prob})
    return out


def regret_envelope(game, kind="CE", cap=None):
    """(min, max) of E[J] over the coarse correlated ('CCE') or correlated ('CE') equilibrium set of the
    whole table, optionally with E[r] <= cap. None if the set is empty under the cap."""
    game = _norm(game)
    P, idx, key = _index(game)
    prof = game["profiles"]; n = len(prof)
    rows = []
    for i in P:
        pos = P.index(i)
        acts = game["actions"][i]
        if kind == "CCE":
            for b in acts:
                row = []
                for q in prof:
                    a = list(key(q)); a[pos] = b
                    row.append(q["K"][i] - idx[tuple(a)]["K"][i])
                rows.append(row)
        elif kind == "CE":
            for s in acts:
                for b in acts:
                    if b == s:
                        continue
                    row = []
                    for q in prof:
                        if q["a"][i] != s:
                            row.append(F(0)); continue
                        a = list(key(q)); a[pos] = b
                        row.append(q["K"][i] - idx[tuple(a)]["K"][i])
                    rows.append(row)
        else:
            raise ValueError(kind)
    if cap is not None:
        rows.append([q["r"] - fr(cap) for q in prof])
    m = len(rows)
    A = [[F(1)] * n + [F(0)] * m] + [r + [F(1) if j == k else F(0) for j in range(m)] for k, r in enumerate(rows)]
    b = [F(1)] + [F(0)] * m
    lo = lp_min([q["J"] for q in prof] + [F(0)] * m, A, b)
    hi = lp_min([-q["J"] for q in prof] + [F(0)] * m, A, b)
    if lo is None:
        return None
    return lo[0], -hi[0]
