#!/usr/bin/env python3
"""Checks for MERGE.md M6 (which partitions are stable in class MG) and M7 (the fractional-cover test).

M6: with excludable reads, a club S of two or more costs k*sqrt(W_S) + d|S| and a singleton k*sqrt(w_i). Claimed:
(a) the cheapest-partition cost v(S) is submodular; (b) a cheapest partition is all singletons or one club of the
m largest stakes; (c) a partition admits bills that balance on its blocks with x(S) <= c(S) for every coalition S
iff it is a cheapest partition. Brute force over every partition and every coalition, LP by scipy (HiGHS), on
random instances with n = 3..6, plus the M4 stakes. M7: exact certificate for the three-person example.
Run: python3 theory/swarm-2026-11-27/checks/partition_checks.py
"""
import itertools
import math
import random
import sys
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

TOL = 1e-9
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("OK    " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    if not ok:
        fails += 1


def partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first = s[0]
    for p in partitions(s[1:]):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def instance(w, k, d):
    n = len(w)

    def c(S):
        S = tuple(sorted(S))
        return k * math.sqrt(w[S[0]]) if len(S) == 1 else k * math.sqrt(sum(w[i] for i in S)) + d * len(S)

    subs = [S for r in range(1, n + 1) for S in itertools.combinations(range(n), r)]
    cost = {S: c(S) for S in subs}
    v = {(): 0.0}
    for S in subs:
        v[S] = min(sum(cost[tuple(sorted(B))] for B in p) for p in partitions(S))
    return subs, cost, v


def run_instance(w, k, d):
    n = len(w)
    subs, cost, v = instance(w, k, d)
    bad_sub = 0
    for S in subs:
        for T in subs:
            U = tuple(sorted(set(S) | set(T)))
            I = tuple(sorted(set(S) & set(T)))
            if v[S] + v[T] < v[U] + v[I] - TOL:
                bad_sub += 1
    allp = list(partitions(range(n)))
    pc = [sum(cost[tuple(sorted(B))] for B in p) for p in allp]
    best = min(pc)
    order = sorted(range(n), key=lambda i: -w[i])
    rows = [sum(cost[(i,)] for i in range(n))]
    for m in range(2, n + 1):
        club = tuple(sorted(order[:m]))
        rows.append(cost[club] + sum(cost[(i,)] for i in range(n) if i not in club))
    bad_struct = int(abs(min(rows) - best) > TOL)
    A = [[1.0 if i in S else 0.0 for i in range(n)] for S in subs]
    b = [cost[S] for S in subs]
    bad_core = 0
    for p, val in zip(allp, pc):
        Aeq = [[1.0 if i in B else 0.0 for i in range(n)] for B in p]
        beq = [cost[tuple(sorted(B))] for B in p]
        r = linprog(np.zeros(n), A_ub=A, b_ub=b, A_eq=Aeq, b_eq=beq, bounds=[(None, None)] * n, method="highs")
        if (r.status == 0) != (val <= best + TOL):
            bad_core += 1
    # incremental bills in stake order fund the cheapest partition (the constructive half of the proof)
    x, pre = [0.0] * n, ()
    for i in order:
        nxt = tuple(sorted(pre + (i,)))
        x[i] = v[nxt] - v[pre]
        pre = nxt
    bad_bills = sum(1 for S in subs if sum(x[i] for i in S) > cost[S] + 1e-7) + int(abs(sum(x) - best) > 1e-7)
    bad_bills += sum(1 for xi in x if xi < -1e-12)
    return bad_sub, bad_struct, bad_core, bad_bills


def main():
    # M4 stakes: the grand club is not stable, the pair plus the small party is, and it is the cheapest partition.
    w4 = [1.0, 1.0, 1e-4]
    subs, cost, v = instance(w4, 1.0, 0.05)
    grand, pair = cost[(0, 1, 2)], cost[(0, 1)] + cost[(2,)]
    check("M4 numbers: pair+single < grand", abs(pair - 1.524213562) < 1e-8 and abs(grand - 1.564248917) < 1e-8 and pair < grand,
          "%.9f < %.9f" % (pair, grand))
    check("M4 cheapest partition is the pair plus the singleton", abs(v[(0, 1, 2)] - pair) < TOL)
    tot = [0, 0, 0, 0]
    R = random.Random(20261210)
    trials = 150
    for _ in range(trials):
        n = R.randint(3, 6)
        w = [R.choice([R.uniform(1e-4, 1.0), R.uniform(0.0, 10.0), R.expovariate(1.0)]) for _ in range(n)]
        d = R.uniform(0.0, 0.6)
        for j, x in enumerate(run_instance(w, 1.0, d)):
            tot[j] += x
    check("M6(a) cheapest-partition cost submodular, %d instances" % trials, tot[0] == 0, "violations %d" % tot[0])
    check("M6(b) cheapest partition = singletons or one top-m club", tot[1] == 0, "misses %d" % tot[1])
    check("M6(c) partition supportable (LP) iff cheapest, every partition", tot[2] == 0, "mismatches %d" % tot[2])
    check("M6 incremental bills: nonnegative, balanced, no coalition pays more than its cost", tot[3] == 0)
    # M7: singles and pairs cost 1, the triple costs 2. Cheapest real partition costs 2; half weight on each pair
    # covers everyone once at 3/2; bills 1/2 each satisfy x(S) <= c(S) and sum to 3/2 (dual certificate).
    c3 = {1: F(1), 2: F(1), 3: F(2)}
    real = min(sum(c3[len(B)] for B in p) for p in partitions(range(3)))
    cover = 3 * F(1, 2) * c3[2]
    bills = [F(1, 2)] * 3
    dual_ok = all(sum(bills[i] for i in S) <= c3[len(S)] for r in (1, 2, 3) for S in itertools.combinations(range(3), r))
    check("M7 example: real 2, fractional 3/2, certified by bills 1/2", real == 2 and cover == F(3, 2) and dual_ok and sum(bills) == cover)
    print("REQUIRED FAILS %d" % fails)
    if fails == 0:
        print("ALL PARTITION CHECKS PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
