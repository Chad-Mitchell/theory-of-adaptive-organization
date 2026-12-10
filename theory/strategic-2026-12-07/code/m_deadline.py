#!/usr/bin/env python3
"""Checks for ITEM_01_transfer.md, open membership by a deadline (10 Dec 2026). Exact rationals.

1. Order decides: two members who each strictly prefer to be in iff the other is in. From state 01 a strict
   one-at-a-time reply by the member who is out gives 11, by the member who is in gives 00; both are absorbing.
2. One open role, entry chance a when empty, exit chance b when occupied: occupancy at H equals
   a(1-(1-a-b)^H)/(a+b) and ever-filled equals 1-(1-a)^H; at a=1/3, b=1/6, H=8 these are 85/128 and 6305/6561.
   Checked against exact path enumeration.
3. A posted unanimous revocable contract with signing chances a_i per tick activates by H with probability
   prod_i (1-(1-a_i)^H); checked by exact enumeration for two and three members.
"""
import itertools
import sys
from fractions import Fraction as F

fails = 0


def check(name, ok, detail=""):
    global fails
    print(("OK    " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    fails += 0 if ok else 1


def cost(me, other):  # cost of my state given the other's: both in 0, both out 1, mismatch 2
    return 0 if (me and other) else (1 if (not me and not other) else 2)


def reply(state, who):
    s = list(state)
    o = s[1 - who]
    s[who] = min((0, 1), key=lambda m: cost(m, o))
    return tuple(s)


def main():
    a1 = reply((0, 1), 0)  # member 0 (out) replies first
    a2 = reply((0, 1), 1)  # member 1 (in) replies first
    absorbing = all(reply(s, i) == s for s in [(1, 1), (0, 0)] for i in (0, 1))
    check("order decides: 01 -> 11 or 00, both absorbing", a1 == (1, 1) and a2 == (0, 0) and absorbing)
    a, b, H = F(1, 3), F(1, 6), 8
    occ = a * (1 - (1 - a - b) ** H) / (a + b)
    ever = 1 - (1 - a) ** H
    # exact enumeration over entry/exit draws
    po, pe = F(0), F(0)
    for draws in itertools.product((0, 1), repeat=H):
        prob, s, filled = F(1), 0, False
        for x in draws:  # x=1 means the transition fires
            p = a if s == 0 else b
            prob *= p if x else 1 - p
            if x:
                s = 1 - s
            filled = filled or s == 1
        po += prob * s
        pe += prob * filled
    check("open role occupancy 85/128, ever filled 6305/6561", occ == po == F(85, 128) and ever == pe == F(6305, 6561),
          "%s %s" % (po, pe))
    for chances, Hc in [((F(1, 2), F(1, 3)), 3), ((F(1, 4), F(2, 5), F(1, 2)), 2)]:
        n = len(chances)
        tot = F(0)
        for draws in itertools.product((0, 1), repeat=n * Hc):
            prob, signed = F(1), [False] * n
            for t in range(Hc):
                for i in range(n):
                    x = draws[t * n + i]
                    prob *= chances[i] if x else 1 - chances[i]
                    signed[i] = signed[i] or bool(x)
            tot += prob * all(signed)
        prod = F(1)
        for ai in chances:
            prod *= 1 - (1 - ai) ** Hc
        check("contract activation = product, n=%d H=%d" % (n, Hc), tot == prod, str(prod))
    print("REQUIRED FAILS %d" % fails)
    if fails == 0:
        print("ALL DEADLINE CHECKS PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
