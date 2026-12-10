#!/usr/bin/env python3
"""Checks for NOTE.md G6 (10 Dec 2026): when a stored item must be able to start a message itself.

A fresh bit at the item is 1 with probability p (0 < p <= 1/2). The decision must equal the bit before the deadline
(cap zero: any error is ruin). Passive menu: an outside reader may poll the item once in time at fee q, or not.
Active menu adds: enable the item's own trigger at fee h, after which the item may pulse (fee m per pulse) on any
subset of bit values; silence is observed free. Brute force over every deterministic plan; a public lottery only
mixes these rows, and every row must be exact, so the least cost is attained by a pure plan. Claimed:
V_passive = q, V_active = min(q, h + p m), so the trigger is necessary at the optimum iff h + p m < q.
"""
import itertools
import random
import sys
from fractions import Fraction as F

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("OK    " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    fails += 0 if ok else 1


def best(p, q, h, m, allow_active):
    vals = []
    for enable in ((False, True) if allow_active else (False,)):
        for pulse_on in (itertools.product((0, 1), repeat=2) if enable else [(0, 0)]):
            # observation without polling: whether a pulse arrived
            for poll_on in itertools.product((0, 1), repeat=2):  # poll decision as a function of the pulse seen
                cost, exact = (h if enable else 0), True
                for bit, pr in ((1, p), (0, 1 - p)):
                    seen = pulse_on[bit]
                    cost += pr * (m * seen)
                    if poll_on[seen]:
                        cost += pr * q
                        continue
                    # decide from the pulse alone: exact only if the two bits give different observations
                    if pulse_on[0] == pulse_on[1]:
                        exact = False
                if exact:
                    vals.append(cost)
    return min(vals)


def main():
    p, q, h, m = F(1, 4), F(1), F(1, 4), F(1, 2)
    vp, va = best(p, q, h, m, False), best(p, q, h, m, True)
    check("worked example: passive 1, with trigger 3/8", vp == 1 and va == F(3, 8), "%s %s" % (vp, va))
    R = random.Random(3)
    ok = 0
    n = 300
    for _ in range(n):
        p = F(R.randint(1, 50), 100)
        q, h, m = (F(R.randint(1, 40), 20) for _ in range(3))
        vp, va = best(p, q, h, m, False), best(p, q, h, m, True)
        ok += vp == q and va == min(q, h + p * m) and ((va < vp) == (h + p * m < q))
    check("V_passive = q, V_active = min(q, h + p m), trigger necessary iff h + p m < q, %d random cases" % n,
          ok == n, "%d/%d" % (ok, n))
    print("REQUIRED FAILS %d" % fails)
    if fails == 0:
        print("ALL ACTIVE-ITEM CHECKS PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
