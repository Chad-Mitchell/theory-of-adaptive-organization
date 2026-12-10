#!/usr/bin/env python3
"""Checks for ITEM_05_learning.md X (10 Dec 2026): the finite criterion for a guaranteed safe improvement.

Worlds S (finite, known), pure tests with deterministic symbols and a safety flag per world, deployments with
known (cost, risk) per world, cap eps, tolerance eta. W0(S): one deployment is safe and within eta of the informed
optimum in every world of S. W_{h+1}(S): W0(S), or some test is safe in every world of S and W_h holds on each
nonempty symbol class. The recursion is compared with brute force over every adaptive test-then-deploy tree of
depth <= 2 on random instances, and evaluated on item W (no guarantee at any depth). Exact rationals.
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


def informed(inst, s):
    J, R, eps = inst["J"], inst["R"], inst["eps"]
    safe = [J[a][s] for a in range(len(J)) if R[a][s] <= eps]
    return min(safe) if safe else None


def good(inst, a, s):
    opt = informed(inst, s)
    return opt is not None and inst["R"][a][s] <= inst["eps"] and inst["J"][a][s] <= opt + inst["eta"]


def W(inst, S, h):
    S = frozenset(S)
    if any(all(good(inst, a, s) for s in S) for a in range(len(inst["J"]))):
        return True
    if h == 0:
        return False
    for t in range(len(inst["Y"])):
        if all(inst["safe"][t][s] for s in S):
            classes = {}
            for s in S:
                classes.setdefault(inst["Y"][t][s], set()).add(s)
            if all(W(inst, c, h - 1) for c in classes.values()):
                return True
    return False


def trees(inst, h, symbols):
    for a in range(len(inst["J"])):
        yield ("deploy", a)
    if h == 0:
        return
    subs = list(trees(inst, h - 1, symbols))
    for t in range(len(inst["Y"])):
        for choice in itertools.product(subs, repeat=len(symbols)):
            yield ("test", t, dict(zip(symbols, choice)))


def succeeds(inst, tree, s):
    while tree[0] == "test":
        t = tree[1]
        if not inst["safe"][t][s]:
            return False
        tree = tree[2][inst["Y"][t][s]]
    return good(inst, tree[1], s)


def main():
    eps = F(1, 4)
    # item W: baseline, left, right, and a revealing read that is unsafe in both worlds
    w_inst = {"eps": eps, "eta": F(1, 4),
              "J": [[F(1, 2), F(1, 2)], [F(0), F(1)], [F(1), F(0)]],
              "R": [[eps, eps], [eps, F(1)], [F(1), eps]],
              "Y": [[0, 1]], "safe": [[False, False]]}
    check("item W: no guaranteed eta-optimal safe plan at depth 0..5", not any(W(w_inst, {0, 1}, h) for h in range(6)))
    w2 = dict(w_inst, safe=[[True, True]])
    check("item W with a common-safe revealing test: guaranteed at depth 1, not 0",
          (not W(w2, {0, 1}, 0)) and W(w2, {0, 1}, 1))
    R = random.Random(7)
    agree, n = 0, 120
    first = {0: 0, 1: 0, 2: 0, None: 0}
    symbols = (0, 1)
    for _ in range(n):
        nw, nt, na = 3, 2, 3
        inst = {"eps": F(1, 2), "eta": F(R.choice([0, 1]), 4),
                "J": [[F(R.randint(0, 4), 4) for _ in range(nw)] for _ in range(na)],
                "R": [[F(R.randint(0, 3), 4) for _ in range(nw)] for _ in range(na)],
                "Y": [[R.choice(symbols) for _ in range(nw)] for _ in range(nt)],
                "safe": [[R.random() < 0.7 for _ in range(nw)] for _ in range(nt)]}
        ok = True
        for h in (0, 1, 2):
            brute = any(all(succeeds(inst, tr, s) for s in range(nw)) for tr in trees(inst, h, symbols))
            ok = ok and (brute == W(inst, range(nw), h))
        agree += ok
        ws = [W(inst, range(nw), h) for h in (0, 1, 2)]
        first[ws.index(True) if True in ws else None] += 1
    check("instances exercise every first depth (0, 1, 2, never)", all(first.values()), str(first))
    check("recursion = brute force over adaptive trees, depth 0..2, %d instances" % n, agree == n, "%d/%d" % (agree, n))
    print("REQUIRED FAILS %d" % fails)
    if fails == 0:
        print("ALL IDENTIFICATION CHECKS PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
