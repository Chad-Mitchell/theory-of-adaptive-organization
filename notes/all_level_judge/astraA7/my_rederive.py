"""Independent re-derivation of the A7 findings (my own code; does not import Astra's).
Exact fractions except block T (transcendental band functions, float, labeled)."""
from fractions import Fraction as F
from itertools import product
import math
ok_n = bad_n = 0
def check(c, name):
    global ok_n, bad_n
    if c: ok_n += 1
    else: bad_n += 1; print("FAIL", name)

def lp_value(rows, eps):
    """min over lotteries of J s.t. r<=eps, finite rows (J,r): one row or two straddling."""
    best = None
    for J, r in rows:
        if r <= eps: best = J if best is None else min(best, J)
    for (J1, r1), (J2, r2) in product(rows, rows):
        if r1 < eps < r2:
            t = (r2 - eps) / (r2 - r1); v = t * J1 + (1 - t) * J2
            best = v if best is None else min(best, v)
    return best
def dual_value(rows, eps, lams):
    return max(min(J + l * r for J, r in rows) - l * eps for l in lams)

# CE1: original has C+spike risk 3/2 (not a probability); repaired spike=(1,0)
A_ = {"S": (F(4), F(0)), "M": (F(3), F(1, 2)), "C": (F(0), F(1))}
check(A_["C"][1] + F(1, 2) == F(3, 2) > 1, "CE1 original: C+spike risk 3/2 > 1")
B_ = {"hold": (F(0), F(0)), "spike": (F(1), F(0))}
rows = [(a[0] + b[0], a[1] + b[1]) for a in A_.values() for b in B_.values()]
pure = min(J for J, r in rows if r <= F(1, 2))
check(pure == 3 and lp_value(rows, F(1, 2)) == 2, "CE1 repaired: pure 3, lottery 2")
check(all(r <= 1 for J, r in rows), "CE1 repaired risks are probabilities")
# CE1b: deterministic asymmetric assignment works
check((F(1) + 0, F(0) + F(1, 2)) == (F(1), F(1, 2)), "CE1b: one safe one cheap, cost 1 risk 1/2, no coin")

# Theorem A test, counterexample to 'only when singleton': lambda=0, equal costs, risks 0 and 1/4, cap 1/2
rowsA = [(F(0), F(0)), (F(0), F(1, 4))]
check(lp_value(rowsA, F(1, 2)) == 0 and max(r for J, r in rowsA) <= F(1, 2), "tie with U<=eps: every selection optimal")

# CE2a private bound: u+v >= sqrt2 > 1 on uv>=1/2 (check on grid)
grid = [F(i, 40) for i in range(41)]
check(min(u + v for u in grid for v in grid if u * v >= F(1, 2)) > 1, "CE2a private cost > 1")
# CE2b averaged bound
p_plus_q = F(32, 21)
check((1 - p_plus_q / 8) ** 2 == F(17, 21) ** 2 == F(289, 441) < F(2, 3), "CE2b AM-GM bound")
for p in [F(i, 21) for i in range(22)]:
    q = p_plus_q - p
    if 0 <= q <= 1: check((1 - p / 4) * (1 - q / 4) <= (1 - p_plus_q / 8) ** 2, "AM-GM pointwise")
check((1 - F(1, 4)) * (1 - F(1, 4)) == F(9, 16) and lp_value([(F(2), F(0)), (F(1), F(1, 4)), (F(0), F(7, 16))], F(1, 3)) == F(10, 21), "CE2b public 10/21")
# Shared-bit claim false: A cheap fails 1/2, B cheap fails surely, union cap 1/2
def union_rows(costA_safe):
    out = {}
    for a, b in product("SC", "SC"):
        J = (costA_safe if a == "S" else 0) + (1 if b == "S" else 0)
        fa = F(1, 2) if a == "C" else 0; fb = 1 if b == "C" else 0
        out[a + b] = (F(J), 1 - (1 - fa) * (1 - fb))
    return out
U = union_rows(1)
check(U["CS"] == (1, F(1, 2)) and lp_value(list(U.values()), F(1, 2)) == 1, "product (pure CS) optimal at 1")
check((U["SS"][1] + U["CC"][1]) / 2 == F(1, 2) and (U["SC"][1] + U["CS"][1]) / 2 == F(3, 4), "same marginals, risks 1/2 vs 3/4")
U2 = union_rows(2)
lam = F(3)
pickA = "C" if 0 + lam * F(1, 2) < 2 else "S"; pickB = "C" if 0 + lam * 1 < 1 else "S"
check(pickA + pickB == "CS" and lp_value(list(U2.values()), F(1, 2)) == U2["CS"][0] == 1, "own-failure price 3 selects optimal CS despite union")

# SNAP pass-down: at cap 1/2 cheap alone is optimal (lambda 0); repaired at cap 1/4
blk = [(F(1), F(0)), (F(0), F(1, 2))]
check(lp_value(blk, F(1, 2)) == 0, "SNAP old cap 1/2: cheap alone costs 0, the half mix is not optimal")
check(lp_value(blk, F(1, 4)) == F(1, 2) and dual_value(blk, F(1, 4), [F(2)]) == F(1, 2), "cap 1/4: price 2, weight 1/2")
check(lp_value(blk, F(0)) == 1 and dual_value(blk, F(0), [F(2)]) == 1, "cap 0: price 2 still supports, weight 0")
# lambda unchanged false: tripled grandchild costs move the support interval
def support(rowsg, mid):
    Jm, rm = mid
    lo = max((J - Jm) / (rm - r) for J, r in rowsg if r > rm)   # beat riskier rows
    hi = min((J - Jm) / (rm - r) for J, r in rowsg if r < rm)   # beat safer rows
    return lo, hi
g1 = [(F(0), F(1)), (F(1), F(1, 2)), (F(3), F(0))]
g3 = [(3 * J, r) for J, r in g1]
check(support(g1, g1[1]) == (2, 4) and support(g3, g3[1]) == (6, 12), "support [2,4] -> [6,12]")
# NOTE positive numbers
check(F(1) + 3 * F(1, 2) + F(1, 4) + F(1, 5) - 3 * F(1, 2) == F(29, 20) and F(3) + F(1, 4) + F(1, 5) == F(69, 20), "29/20 and 69/20")

# CL19 verification function at b=1,k=1/6,w=sigma2=1
k, w, s2, b = F(1, 6), F(1), F(1), F(1)
h = lambda x: w * (b * b * x * x - x ** 4 / 2) / (3 * s2)
h2 = lambda x: w * (2 * b * b - 6 * x * x) / (3 * s2)
check(b ** 4 == 6 * k * s2 / w and h(b) - h(F(0)) == k, "value matching h(b)-h(0)=k")
for x in [F(i, 10) for i in range(-10, 11)]:
    check(w * x * x + s2 / 2 * h2(x) == w * b * b / 3, "generator constant inside")
    check(h(x) <= k + h(F(0)), "h <= k + h(0) inside")
check(w * b * b / 3 == F(1, 3), "optimal rate 1/3")
# mixed equilibrium of the coordination menu
cost = {("1", "1"): F(1), ("0", "0"): F(2), ("1", "0"): F(3), ("0", "1"): F(3)}
q = F(1, 3)
pay1 = q * cost[("1", "1")] + (1 - q) * cost[("1", "0")]; pay0 = q * cost[("0", "1")] + (1 - q) * cost[("0", "0")]
ev = sum(cost[(a, c)] * (q if a == "1" else 1 - q) * (q if c == "1" else 1 - q) for a in "01" for c in "01")
check(pay1 == pay0 and ev == F(7, 3), "mixed eq q=1/3 cost 7/3")
# two-state balance: cost m + k u with (a+b) m + u = a
aa, bb = F(1), F(1)
for kk in (F(1, 4), F(1), F(2)):
    m_max = aa / (aa + bb)
    c_none = m_max; c_all = kk * aa          # u = a at m = 0
    check((c_none < c_all) == (kk > 1 / (aa + bb)) or kk == 1 / (aa + bb), "two-state threshold 1/(a+b)")
# Brownian exit from (0,a) at x: P(hit a)=x/a, E time=x(a-x)/s2
check(F(1) * (16 - 1) == 15, "exit mean 15 at a=16")

# Theorem B exact example: e^b = 2, rho=1, sigma2=2 -> z=1
cosh_b, sinh_b = (F(2) + F(1, 2)) / 2, (F(2) - F(1, 2)) / 2
tanh_half = sinh_b / (1 + cosh_b)
check(tanh_half == F(1, 3) and 1 / cosh_b == F(4, 5), "tanh(b/2)=1/3, sech b=4/5")
s = F(4, 5)
R = lambda p: s * p / (1 - s * (1 - p))
check(R(F(1, 2)) == F(2, 3), "always cheap risk 2/3")
check(R(F(1, 4)) == F(1, 2), "fresh cheap weight 1/2 per reset (p=1/4) meets cap 1/2")
check(F(3, 4) * R(F(1, 2)) == F(1, 2), "one-time weight 3/4 meets cap")
check(R(F(3, 8)) == F(3, 5), "reusing 3/4 afresh gives 3/5")
d = F(1)
check(min(F(1) + d * 0, F(1, 2) + d * F(1, 2)) == 1 and F(1) == F(1, 2) + d * F(1, 2), "safe and cheap tie at d=1, K=1")
for eps in (F(1, 5), F(1, 2), F(3, 5)):
    qq = 2 * eps * (1 - s) / (s * (1 - eps))
    check(R(qq / 2) == eps, "weight formula 2eps(1-s)/(s(1-eps))")

# Block T (float, transcendental): F(b)=1, H'(b)=0, H''(b-)<=0, H increasing, H(0)>0 so raw lambda>1 picks safe
bb_ = math.log(2); wf = 1 / (bb_ * (bb_ - 2 / 3)); z = 1.0; rho = 1.0; sig2 = 2.0
Ff = (wf / rho) * (bb_ ** 2 - 2 * bb_ / z * math.tanh(z * bb_ / 2))
H = lambda x: (wf / rho) * (x * x + sig2 / rho - 2 * bb_ * math.cosh(z * x) / (z * math.sinh(z * bb_)))
Hp = lambda x: (wf / rho) * (2 * x - 2 * bb_ * math.sinh(z * x) / math.sinh(z * bb_))
Hpp = (wf / rho) * (2 - 2 * bb_ * z * math.cosh(z * bb_) / math.sinh(z * bb_))
check(abs(Ff - 1) < 1e-12 and abs(H(bb_) - H(0) - 1) < 1e-12, "F(b)=1=H(b)-H(0) [float]")
check(abs(Hp(bb_)) < 1e-12 and Hpp <= 0, "smooth fit, concave at b [float]")
check(all(H(bb_ * i / 50) <= H(bb_ * (i + 1) / 50) for i in range(50)), "H increasing on [0,b] [float]")
check(H(0) > 0 and 1 + H(0) > 1, "raw lambda = 1 + H(0) > 1 selects safe strictly [float]")
check(all(abs(wf * x * x + sig2 / 2 * (wf / rho) * (2 - 2 * bb_ * z * z * math.cosh(z * x) / (z * math.sinh(z * bb_))) - rho * H(x)) < 1e-12 for x in [i / 20 for i in range(14)]), "HJB inside band [float]")
print(f"--- {ok_n}/{ok_n + bad_n} passed, {bad_n} failed ---")
raise SystemExit(1 if bad_n else 0)
