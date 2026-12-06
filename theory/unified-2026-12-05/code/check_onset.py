"""Reproduce the strict-gain examples in NOTE §7; standard library only."""
from fractions import Fraction as F
from math import expm1, isclose, log, log1p


def beats_blind(menu, w):
    return any(cost < w*gain for cost, gain in menu)


parity = [(0, 0), (1, 0), (2, F(1, 2))]
ws = [F(39, 10), F(4), F(41, 10)]
assert [beats_blind(parity, w) for w in ws] == [False, False, True]
print("Parity, strict gain at stakes 3.9/4/4.1: no/no/yes")

def mixed_read(b):
    # The independent tag reports which variable was read; each nonempty
    # branch delivers one fair world bit. Only a target read removes error.
    target, distraction, silence = b*b, b-b*b, 1-b
    assert min(target, distraction, silence) >= 0 and target+distraction+silence == 1
    return target+distraction, (distraction+silence)/2


for b in (F(0), F(1, 1000), F(1, 2), F(1)):
    bits, loss = mixed_read(b)
    assert bits == b and F(1, 2)-loss == b*b/2
assert 3*(F(1, 2)-mixed_read(F(1, 1000))[1]) < F(1, 1000)
assert 3*(F(1, 2)-mixed_read(F(1))[1]) > 1
print("Nonconvex example, stake 3: a small experiment loses; the full one wins")

var, a, h = 2., .5, 1.e-7
slope = var*a*a*(-expm1(-2*log(2)*h))/h
assert isclose(slope, 2*log(2)*var*a*a, rel_tol=1.e-7)
print(f"CT4 (a=.5, variance=2, unit stake), first-bit value: {slope:.7f}")

for w in (1.e-4, .01, .1):
    x = w/16  # a witness, not a claim about a finite-rate optimizer
    heat = 2*x*(log1p(2*x)-log1p(-2*x))  # kBT*gamma = 1
    assert 0 < heat < w*x and isclose(heat/x**2, 8, rel_tol=1.e-4)
    print(f"Telegraph w={w:g}: heat/gain={heat/x:.9g} < stake; strict improvement")

assert [1+F(2, 5)*w < min(w, 4) for w in (1, 2, 8)] == [False, True, False]
print("Competing blind baselines at stakes 1/2/8: no/yes/no")
