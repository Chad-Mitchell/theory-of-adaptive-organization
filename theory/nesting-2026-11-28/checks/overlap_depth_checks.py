#!/usr/bin/env python3
"""Checks for NESTING.md §13 (overlapping teams) and §14 (depth), 10 Dec 2026.

Overlap: binary actions on a finite graph, one pair factor phi_e(x_i, x_j) per edge with a nonzero mixed
difference, endpoint charges a_ie, a_je > 0, own unary costs, J_i = u_i + sum_e a_ie phi_e. Claimed: positive
weights s_i with J_i / s_i an exact potential game exist iff the ratios a_ie / a_je multiply to one around every
loop. The check does not use the formula: it computes every mixed difference of every J_i from the game table,
solves the linear conditions u_i M_i = u_j M_j for positive u_i = 1/s_i by linear programming, and compares with the
loop test on random graphs. Then it builds the potential and checks every unilateral difference.
Depth: J_h = (1 + 2^-h)/4 for the prefix-of-levels example; the OU tower sum 28.138394800 kT a0 and its
convergence iff bt < 1; shared versus independent fair hit bits (1/2 versus 3/4).
"""
import itertools
import math
import random
import sys
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("OK    " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    fails += 0 if ok else 1


def random_game(R, n, edges, equal_loops):
    phi = {e: [[R.uniform(-1, 1) for _ in range(2)] for _ in range(2)] for e in edges}
    unary = [[R.uniform(-1, 1) for _ in range(2)] for _ in range(n)]
    if equal_loops:  # charges from hidden weights: a_ie = t_e * s_i, so every loop product is one
        s = [R.uniform(0.5, 2) for _ in range(n)]
        a = {}
        for e in edges:
            t = R.uniform(0.5, 2)
            a[(e, e[0])], a[(e, e[1])] = t * s[e[0]], t * s[e[1]]
    else:
        a = {(e, i): R.uniform(0.5, 2) for e in edges for i in e}
    return phi, unary, a


def J(i, x, phi, unary, a):
    tot = unary[i][x[i]]
    for e, f in phi.items():
        if i in e:
            tot += a[(e, i)] * f[x[e[0]]][x[e[1]]]
    return tot


def loop_test(n, edges, a):
    # propagate log-ratios on a spanning forest; every other edge must agree
    adj = {i: [] for i in range(n)}
    for e in edges:
        adj[e[0]].append(e)
        adj[e[1]].append(e)
    pot = {}
    for root in range(n):
        if root in pot:
            continue
        pot[root] = 0.0
        stack = [root]
        while stack:
            i = stack.pop()
            for e in adj[i]:
                j = e[1] if e[0] == i else e[0]
                val = pot[i] + math.log(a[(e, j)]) - math.log(a[(e, i)])
                if j not in pot:
                    pot[j] = val
                    stack.append(j)
    return all(abs(pot[e[1]] - pot[e[0]] - (math.log(a[(e, e[1])]) - math.log(a[(e, e[0])]))) < 1e-9 for e in edges), pot


def lp_test(n, phi, unary, a):
    rows = []
    for x in itertools.product((0, 1), repeat=n):
        for i, j in itertools.combinations(range(n), 2):
            if x[i] or x[j]:
                continue

            def val(k, xi, xj):
                y = list(x)
                y[i], y[j] = xi, xj
                return J(k, y, phi, unary, a)

            Mi = val(i, 1, 1) - val(i, 0, 1) - val(i, 1, 0) + val(i, 0, 0)
            Mj = val(j, 1, 1) - val(j, 0, 1) - val(j, 1, 0) + val(j, 0, 0)
            row = [0.0] * n
            row[i], row[j] = Mi, -Mj
            rows.append(row)
    r = linprog(np.zeros(n), A_eq=np.array(rows), b_eq=np.zeros(len(rows)), bounds=[(1, None)] * n, method="highs")
    return r.status == 0


def potential_ok(n, phi, unary, a, pot):
    s = [math.exp(pot[i]) for i in range(n)]

    def Phi(x):
        tot = sum(unary[i][x[i]] / s[i] for i in range(n))
        for e, f in phi.items():
            tot += a[(e, e[0])] / s[e[0]] * f[x[e[0]]][x[e[1]]]
        return tot

    for x in itertools.product((0, 1), repeat=n):
        for i in range(n):
            y = list(x)
            y[i] = 1 - y[i]
            if abs((J(i, y, phi, unary, a) - J(i, x, phi, unary, a)) / s[i] - (Phi(y) - Phi(x))) > 1e-9:
                return False
    return True


def main():
    R = random.Random(11)
    agree = built = trials = 0
    seen = {True: 0, False: 0}
    for _ in range(100):
        n = R.randint(3, 6)
        edges = sorted({tuple(sorted(R.sample(range(n), 2))) for _ in range(R.randint(n, 2 * n))})
        eq = R.random() < 0.5
        phi, unary, a = random_game(R, n, edges, eq)
        lt, pot = loop_test(n, edges, a)
        lp = lp_test(n, phi, unary, a)
        seen[lt] += 1
        trials += 1
        agree += lt == lp
        if lt:
            built += potential_ok(n, phi, unary, a, pot)
    check("loop test = LP on the game's own mixed differences, %d random graphs" % trials, agree == trials,
          "%d/%d (loop product one in %d)" % (agree, trials, seen[True]))
    check("constructed potential matches every unilateral difference", built == seen[True])
    ring = [(0, 1), (1, 2), (2, 3), (0, 3)]
    phi = {e: [[0, 0], [0, 1]] for e in ring}
    unary = [[0, 0] for _ in range(4)]
    a_bad = {}
    for (u, v) in [(0, 1), (1, 2), (2, 3), (3, 0)]:
        e = tuple(sorted((u, v)))
        a_bad[(e, u)], a_bad[(e, v)] = 2.0, 1.0
    check("ring of four, tail charge 2, head charge 1: no weighted potential",
          (not loop_test(4, ring, a_bad)[0]) and not lp_test(4, phi, unary, a_bad))
    # depth: level j >= 1 asked with probability 2^-j, fair bit, installation 2^-(j+2); guess loses 1 half the time
    Jh = [sum(F(1, 2 ** (j + 2)) for j in range(1, h + 1)) + sum(F(1, 2 ** j) * F(1, 2) for j in range(1, 60))
          - sum(F(1, 2 ** j) * F(1, 2) for j in range(1, h + 1)) for h in range(0, 12)]
    closed = [F(1, 4) * (1 + F(1, 2 ** h)) for h in range(0, 12)]
    tail = F(1, 2 ** 60)  # truncation of the guess sum at j < 60
    check("depth example J_h = (1+2^-h)/4 (to 2^-60) and strictly decreasing",
          all(abs(x - y) <= tail for x, y in zip(Jh, closed)) and all(closed[h + 1] < closed[h] for h in range(11)))
    t, b, ratio = 0.1, 1.0, 100.0
    tower = 2 * math.sqrt(ratio) / (1 - math.sqrt(b * t)) - 1 / (1 - t)
    partial = sum(2 * math.sqrt(ratio) * (b * t) ** (l / 2) - t ** l for l in range(400))
    check("OU tower sum 28.138394800 (units kT a0)", abs(tower - 28.138394800) < 1e-9 and abs(partial - tower) < 1e-9,
          "%.9f" % tower)
    div = sum(2 * math.sqrt(ratio) * (2.0 * 0.6) ** (l / 2) - 0.6 ** l for l in range(200))
    check("tower with bt > 1 has growing partial sums", div > 1e6)
    shared = F(1, 2)
    indep = 1 - F(1, 2) * F(1, 2)
    check("same marginal interfaces, different joint risk: 1/2 vs 3/4", shared == F(1, 2) and indep == F(3, 4))
    print("REQUIRED FAILS %d" % fails)
    if fails == 0:
        print("ALL OVERLAP AND DEPTH CHECKS PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
