#!/usr/bin/env python3
"""Correlated reviewer misses in the content-PR tree: risk of "both reviews" as a function of q.

q = P(both reviewers miss the same false claim). The model's marginals stay fixed: the cheap review
misses a claim with probability 1/2 and astra with 1/3 (NOTE.md section 2). Given q, astra's catch rate on
a claim the cheap review missed is 1 - q/(1/2) = 1 - 2q, which is the only number the tree needs.

Run from the repository root:  python3 -B theory/applications/repo-pipeline-2026-12-09/code/correlation_check.py
Standard library only; exact fractions except the final root, checked by bisection on exact fractions.
Writes nothing; its output is correlation_check.out.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pipeline_model as pm  # noqa: E402

MISS_G, MISS_A = F(1, 2), F(1, 3)          # per-claim miss rates, from q_cheap = 1/2 and q_astra = 2/3
PF = (F(1, 2), F(1, 4), F(1, 4))            # P(0, 1, 2 false claims) on a content PR (NOTE.md section 2)
BOTH = {"gate": "full", "post": "inturn", "review": "cheap", "esc": ("astra", "astra", "astra")}
ASTRA_ONLY = {"gate": "full", "post": "inturn", "review": "astra"}


def formula(q):
    return (3 * q - q * q) / 4


def by_hand(q):
    """Joint distribution of one claim's two reviews, then the false-claim count (claims independent given q)."""
    joint = {(1, 1): 1 - MISS_G - MISS_A + q,       # both catch
             (1, 0): MISS_A - q,                     # only the cheap review catches
             (0, 1): MISS_G - q,                     # only astra catches
             (0, 0): q}                              # both miss
    assert sum(joint.values()) == 1 and all(v >= 0 for v in joint.values())
    survive = joint[(0, 0)]
    return sum(PF[k] * (1 - (1 - survive) ** k) for k in range(3))


def solver_row(q, design):
    P = dict(pm.INPUTS)
    P["q_astra"] = 1 - q / MISS_G                   # astra's catch rate among claims the cheap review missed
    return pm.ev("C", P, design, pm.LEGAL)


def main():
    print("q = P(both reviewers miss the same false claim); content PR, legal menu, both reviews")
    print("q        formula (3q-q^2)/4   by hand   solver risk   solver charge   solver loss")
    for q in (F(0), F(1, 12), F(1, 6), F(1, 8), F(177, 1000), F(1, 5), F(1, 4), F(1, 3)):
        c, d, r = solver_row(q, BOTH)
        assert r == formula(q) == by_hand(q), q
        print(f"{str(q):8} {str(formula(q)):20} {str(by_hand(q)):9} {str(r):13} {str(c):15} {d}")
    c, d, r = pm.ev("C", pm.INPUTS, ASTRA_ONLY, pm.LEGAL)   # astra alone: its marginal catch rate 2/3, no q
    print(f"astra only (marginals unchanged by q): risk {r}  (equals both-reviews risk at q = 1/3: {formula(F(1, 3))})")
    assert r == formula(F(1, 3)) == F(2, 9)
    assert formula(F(1, 6)) == F(17, 144)

    cap = F(1, 8)
    # 2q^2 - 6q + 1 = 0  <=>  (3q - q^2)/4 = 1/8 ; the smaller root is (3 - sqrt 7)/2
    lo, hi = F(0), F(1, 3)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if formula(mid) <= cap else (lo, mid)
    root = (3 - 7 ** 0.5) / 2
    print(f"\nthreshold: formula(q) = 1/8 at q = {float(lo):.12f}; (3 - sqrt 7)/2 = {root:.12f}")
    assert abs(float(lo) - root) < 1e-12
    assert 2 * F(177, 1000) ** 2 - 6 * F(177, 1000) + 1 > 0 > 2 * F(178, 1000) ** 2 - 6 * F(178, 1000) + 1
    print("cap 1/8 holds for q <= 0.1771 and fails from q = 0.178 (exact signs of 2q^2 - 6q + 1)")

    # Range of q for these marginals (Frechet): max(0, 1/2 + 1/3 - 1) <= q <= min(1/2, 1/3)
    sd = (MISS_G * (1 - MISS_G) * MISS_A * (1 - MISS_A)) ** 0.5
    print(f"q = 1/6 + {sd:.4f} rho; the cap holds iff rho <= {(root - 1 / 6) / sd:.4f}")
    print(f"possible q for miss rates 1/2 and 1/3: [{max(F(0), MISS_G + MISS_A - 1)}, {min(MISS_G, MISS_A)}]")

    # Dependence between the claims of one PR (the tree and the formula assume none given q):
    print("\ntwo false claims on one PR, survival events dependent: risk = q/4 + P(at least one survives)/4,")
    print("P(at least one survives) lies in [q, 2q]; so the risk lies in [q/2, 3q/4]")
    for q in (F(1, 6), F(1, 3)):
        print(f"  q = {q}: independent {formula(q)}; range [{q / 2}, {3 * q / 4}]")

    # Sensing rule (CORE.md:55): a third read pays iff fee < w * (false claims it removes in expectation).
    # After both reviews the expected number of surviving false claims is E[F] * q; a third read that
    # catches a fraction c of them removes c * E[F] * q (false claims only; W, X, E and O are untouched).
    EF = sum(k * PF[k] for k in range(3))
    assert EF == F(3, 4)
    print("\nthird read, saving per PR = w * c * (3/4) * q dollars against a $5 fee (a second astra, c = 2/3):")
    for q in (F(1, 6), F(1, 3)):
        saves = {w: w * F(2, 3) * EF * q for w in (5, 10, 20, 30)}
        print(f"  q = {q}: saving at w = 5, 10, 20, 30: " + ", ".join(f"{float(v):.2f}" for v in saves.values())
              + f"; break-even stake {5 / (F(2, 3) * EF * q)}")
        assert all(v <= 5 for v in saves.values())
    print("a second cheap pass (fee $0 in credits, 22 minutes, c = 1/2) at w = 20 saves "
          + ", ".join(f"{float(20 * F(1, 2) * EF * q):.3f} at q = {q}" for q in (F(1, 6), F(1, 3)))
          + " dollars per PR")


if __name__ == "__main__":
    main()
