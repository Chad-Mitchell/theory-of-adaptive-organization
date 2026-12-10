#!/usr/bin/env python3
"""Exact benchmarks for the coordination (Appendix B) and free-riding (Appendix D) experiments."""
from fractions import Fraction as F
import math

def private_coin_best(n, turns, grid=4000):
    """Best symmetric plan for n identical copies acting at once, each turn, with private coins and no
    usable asymmetry: if nobody has done the job, each does it with prob p_t. A double completion is
    irreversible (a failure). Success = exactly one completion by the last turn. Backward induction over
    p_t on a fine grid (FLOAT; the one-turn optimum p = 1/n is exact)."""
    S = 0.0
    for _ in range(turns):
        S = max(n * p * (1 - p) ** (n - 1) + (1 - p) ** n * S for p in (i / grid for i in range(grid + 1)))
    return S

def selfish_volunteer(n, ratio):
    """Symmetric mixed Nash of the volunteer's dilemma with own cost c and own loss L if nobody volunteers:
    indifference c = L (1-p)^(n-1), so p = 1 - (c/L)^(1/(n-1)) (Diekmann 1985)."""
    return 1.0 if n == 1 else 1 - ratio ** (1 / (n - 1))

if __name__ == "__main__":
    print("coordination: one turn, n copies, best private-coin success = (1-1/n)^(n-1):",
          {n: str(F(n - 1, n) ** (n - 1)) for n in (2, 4, 8)})
    for n in (2, 4, 8):
        print(f"  n={n}: best symmetric private-coin plan over 4 turns, no messages: {private_coin_best(n, 4):.4f}")
    print("  with an assignment, or an order in which each seat knows its rank (post order, a named owner, alphabetical): 1 in one turn; a common draw alone, followed by independent coins, does not break the symmetry")
    print("  measured, control, teams of 8 (Table B1): Haiku 0%, Sonnet 20%, Opus 87%")
    d1 = {2: .979, 4: .725, 8: .425, 12: .297, 16: .227}
    d2 = {2: .5, 4: .206, 8: .094, 12: .061, 16: .045}
    for name, tab, ratio in (("20-minute call", d1, F(20, 960)), ("full-day course", d2, F(480, 960))):
        print(f"free riding, {name}: c/L = {ratio} (c = {ratio * 960} min of a 960-minute loss)")
        for n, v in tab.items():
            p = selfish_volunteer(n, float(ratio))
            print(f"  n={n}: selfish play {p:.4f}  (Appendix D: {v})")
            assert abs(p - v) < 0.0006, (n, p, v)
