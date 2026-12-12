"""Exact-arithmetic checks for CROSS_SCALE_ANTIFRAGILITY.md section 6: T43's frozen informative arm (A2) costs more
than 13.11 at every positive turnover rate, against 13 at zero. Inputs are the parameters of
theory/antifragility_checks/PREREG.md; nothing here changes a locked score. Run: python3 t43_certificate.py"""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt

n = 4
mut = F(1, 4)
def high(other):
    return mut/2 + (1-mut)*other/(n-1)

# Per-configuration weights, not count weights. Check local marked reversibility.
weights = [F(1)]
for i in range(n):
    weights.append(weights[-1]*4*high(i)/(1-high(i)))
states = list(product([0, 1], repeat=n))
Z = sum(weights[sum(x)] for x in states)
pi = {x: weights[sum(x)]/Z for x in states}
K = sum(sum(x)*p for x, p in pi.items())
flux = [F(0), F(0)]
for x, p in pi.items():
    for i, bit in enumerate(x):
        q = high(sum(x)-bit)
        rate = [4, 1]
        for new in (0, 1):
            y = x[:i]+(new,)+x[i+1:]
            f = p*rate[bit]*[1-q, q][new]
            assert f == pi[y]*rate[new]*[1-q, q][bit]
            flux[new] += f
assert flux == [4*(4-K), K]
H = 2*(K+(4-K)/4)
def log_lb(x):
    u = (x-1)/(x+1)
    return 2*(u+u**3/3)
B_lo = sum(f*(1+log_lb(x))/2 for f, x in zip(flux, [F(3,2),F(3)]))
B = sum(f*(1+log(x))/2 for f, x in zip(flux, [1.5,3]))
print("weights", *weights, "K", K, "H", H, "B lower", B_lo, "B", B)
h, b = F(192,25), F(9,2)
assert H > h and B_lo > b
baseline = 2*(2+F(2,4))+2+6
const = h+2+F(2,3)-b/9
rad = 4*b*F(16,27)
assert baseline == 13 and rad > (F(131,10)-const)**2
print("baseline", baseline, "bound", const, "+ sqrt", rad, "=", float(const)+sqrt(rad))
# Right derivative of the selected branch: only one slot fresh at first order.
loss_slope = -6*sum(f*log(x) for f, x in zip(flux,[1.5,3]))
print("selected J(0+)", float(H)+2+6, "selected J'(0+)", B+loss_slope)
assert B + loss_slope < 0
print("T43 check passed")
