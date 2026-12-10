#!/usr/bin/env python3
"""What self-interested parts do by a deadline, from where they start, with nobody coordinating them.

Plain version: a table of private costs does not say where adaptive parties end up. The same game can
settle in one step under one update clock and cycle forever under another. So this module asks the
question that can be answered exactly: given the parts' update rule and where they start, what is the
chance of each outcome at each step up to the deadline, what does the organization pay on the way, and
what is the chance of ruin by then? Two further answers are exact when their inputs are given:
  * long run, for a finite update rule: which closed classes the parts can end in, with what probability
    from the start, and the long-run share of time in each outcome (finite Markov chains: Norris 1997,
    Thm 1.10.2; for every finite kernel, not only potential games);
  * no rule given, only a no-regret guarantee: the long-run empirical play lies in the coarse correlated
    (external regret) or correlated (internal regret) equilibrium set (Hannan 1957; Hart & Mas-Colell
    2000), so the organization's long-run average cost lies between the min and max of E[J] over that
    set, two linear programs. These are envelopes, not a forecast of which point is reached.
There is no universal answer without an update rule: no smooth deterministic uncoupled dynamic reaches
Nash equilibrium in every game (Hart & Mas-Colell 2003), and with unbounded memory even "does play ever
stop changing" is undecidable. The table input is tools/strategic_design.compile_game's: profiles with
designer cost J, per-round ruin probability r and private costs K.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_solver import fr, lp_min  # noqa: E402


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

    def dfs(u):
        color[u] = 1
        for v in E[u]:
            if color.get(v) == 1 or (v not in color and dfs(v)):
                return True
        color[u] = 2
        return False
    return any(u not in color and dfs(u) for u in E)


def kernel(game, rule):
    """Exact transition probabilities {a: {b: p}} for a named update rule.
      'async_best'  : one party, chosen uniformly, moves to a best reply (stays if already one; ties
                      among strictly better replies split uniformly).
      'sync_best'   : every party simultaneously moves to its best reply to the current profile (stays if
                      already best; ties to the first listed action).
      'async_better': one party chosen uniformly moves to a uniformly chosen strictly better reply, if any."""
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
    """Exact path statistics up to H rounds of play (play in rounds 0..H-1, update between rounds).
    start: {profile: prob}. Returns per-round distributions, expected total designer cost E[sum J],
    probability of no ruin through round H-1 (per-round ruin r independent given play), and the
    distribution of the profile in the last round."""
    _, idx, _ = _index(game)
    alive = {a: fr(p) for a, p in start.items()}       # mass alive (no ruin yet) at profile a, round t
    plain = {a: fr(p) for a, p in start.items()}       # mass regardless of ruin
    cost = F(0); dists = []
    for t in range(H):
        dists.append(dict(plain))
        cost += sum(p * idx[a]["J"] for a, p in plain.items())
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
    return {"rounds": dists, "expected_total_J": cost, "survival": sum(alive.values()), "last": dists[-1]}


def _solve_linear(A, b):
    n = len(A)
    M = [list(r) + [b[i]] for i, r in enumerate(A)]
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
    probability of ending in it from `start`."""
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
