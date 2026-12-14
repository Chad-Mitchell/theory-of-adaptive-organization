"""Checks for the first referee round (REF1). Exact fractions only.
Run: python3 -B ref1_checks.py
"""
from fractions import Fraction as F
from itertools import combinations

passed = failed = 0
def check(ok, name):
    global passed, failed
    if ok: passed += 1
    else:
        failed += 1; print("FAIL", name)

S, a, d, e, p = F(6), F(5), F(1), F(1, 8), F(1, 2)   # lead calibration, e is UNCONDITIONAL error mass

def best_deterministic(cells):
    """cells: (unconditional mass, error rate). The receiver guesses a whole cell or audits it (no coin).
    Total cost = audit a*mass or guess S*mass*rate, plus forced damage d*p; guessed error mass <= e."""
    best = None
    for k in range(len(cells) + 1):
        for G in combinations(range(len(cells)), k):
            err = sum(cells[i][0] * cells[i][1] for i in G)
            if err > e: continue
            cost = sum(S * cells[i][0] * cells[i][1] if i in G else a * cells[i][0] * (1 if cells[i][1] > 0 else 0) for i in range(len(cells))) + d * p
            best = cost if best is None else min(best, cost)
    return best

nohit = (1 - p, F(3, 4))
# Same convention reproduces the paper's deterministic column for the other designs:
quiet = best_deterministic([(F(1), F(3, 4))]) - d * p     # no damage when quiet
check(quiet == F(5), "quiet deterministic 5")
check(best_deterministic([(F(1, 8), F(0)), (F(3, 8), F(2, 3)), nohit]) == F(39, 8), "singleton deterministic 39/8")
check(best_deterministic([(F(1, 4), F(1, 2)), (F(1, 4), F(1, 2)), nohit]) == F(5), "balanced deterministic 5")
check(best_deterministic([(p, F(3, 4)), nohit]) == F(11, 2), "count deterministic 11/2")
# Scrambled label: four equiprobable symbols independent of X, each of UNCONDITIONAL mass p/4 = 1/8, error rate 3/4.
scr = [(p / 4, F(3, 4))] * 4 + [nohit]
check(F(1, 8) * F(3, 4) == F(3, 32) <= e, "one scrambled symbol: error mass 3/32 <= 1/8")
check(2 * F(1, 8) * F(3, 4) == F(3, 16) > e, "two scrambled symbols exceed the allowance")
check(best_deterministic(scr) == F(87, 16), "scrambled label, receiver without a coin: 87/16")
# The referee's 3/16 is the CONDITIONAL error mass of one symbol (1/4 * 3/4); the allowance counts unconditional mass.
check(F(1, 4) * F(3, 4) == F(3, 16) and p * F(3, 16) == F(3, 32), "conditional 3/16 vs unconditional 3/32")
# With a public coin the scrambled label equals the count: guess mass g with (3/4) g = 1/8.
g = e / F(3, 4)
check(S * e + a * (1 - g) + d * p == F(65, 12), "scrambled label with public coin: 65/12")
check(F(87, 16) > F(65, 12) and F(87, 16) < F(11, 2) and F(87, 16) > F(39, 8), "87/16 between singleton 39/8 and count 11/2, above 65/12")

# Size zero versus positive sizes when the install fee is large (n=M=2, fair prior, e=0, v=1/2, d=1, s=0, a0=5, a=1 for r>=1).
def cost_pos(r, k):
    return F(1, 2) * r + r * k + F(1, 2**r)       # forced damage + fee + audit/delete the no-hit mass 2^-r at price a=1
a0, a_del = F(5), F(1)
check(a_del < a0, "deletion strictly cheaper than audit")
for k, zero_beats in ((F(1, 4), False), (F(10), True)):
    pos = min(cost_pos(r, k) for r in range(1, 40))
    zero = a0                                   # size 0: no original to delete, audit only, no damage, no fee
    check((zero < pos) == zero_beats, f"size 0 vs positive at k={k}")
check(cost_pos(1, F(10)) == F(11) and min(cost_pos(r, F(10)) for r in range(1, 40)) == F(11), "k=10: positive sizes cost 11")
check(a0 == F(5) < F(11), "k=10: size 0 costs 5")

print(f"--- {passed}/{passed+failed} passed, {failed} failed ---")
raise SystemExit(1 if failed else 0)
