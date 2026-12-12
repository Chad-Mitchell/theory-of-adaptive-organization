"""Checks for CROSS_SCALE_ANTIFRAGILITY.md: the parallel-trial comparison, the large-platform constant and the
exposure-plan structure theorem (sections 3-5). Run from anywhere: python3 exposure_plan_checks.py
Numerical checks support the proofs in the note; they are not the proofs."""

from itertools import product
from math import comb, exp, expm1, isclose, log, log1p, sqrt
from random import Random

import numpy as np
from numpy.polynomial import Polynomial
from scipy.optimize import brentq, minimize_scalar


def mixed(n, z):
    # z=np; all evaluations here have 0 < z < n/2.
    return expm1(n * log1p(-2 * z / n)) - 2 * expm1(n * log1p(-z / n))


def maximum(f):
    result = minimize_scalar(lambda x: -f(x), bounds=(0.01, 5), method="bounded",
                             options={"xatol": 1e-11})
    assert result.success
    return result.x, -result.fun


def toy():
    for time_price, expected in [(0, 2), (1, 3)]:
        def cost(n):
            return 10 * (n - 1) + 60 + 50 * .6**n + time_price * (40 + 30 * .6**n)
        assert min(range(1, 21), key=cost) == expected

    for n in range(2, 16):
        for p in [.1, .25, .49]:
            hit = sum(comb(n, m) * (2*p)**m * (1-2*p)**(n-m) * (1-2.**(1-m))
                      for m in range(1, n+1))
            assert isclose(hit, mixed(n, n*p), abs_tol=1e-13)

    z0 = brentq(lambda z: expm1(z) - 2*z, 1, 2)
    c = expm1(-z0)**2 / z0
    print("load, cutoff, 1/(3 cutoff):", z0, c, 1/(3*c))
    assert abs(z0 - 1.25643121) < 1e-8 and abs(c - 0.40726438) < 1e-8
    assert abs(1/(3*c) - 0.81846916) < 1e-8  # random 3-uniform hypergraph 2-core threshold (Molloy 2005)
    k = .25  # B = 1
    peak = -log((1-sqrt(1-2*k))/2)
    first_order = z0**2 * (exp(-z0) - 2*exp(-2*z0))
    print("predicted optimal load and first-order equality gain:", peak, first_order)
    for n in (20, 200, 2000, 20000, 200000):
        ratio = maximum(lambda z: mixed(n, z)/z)[1]
        opt = maximum(lambda z: mixed(n, z)-k*z)[0]
        correction = n * (mixed(n, z0) - c*z0)
        print("n, cutoff, optimal load, scaled gain at cutoff:", n, ratio, opt, correction)
        assert ratio > c and correction > 0
    assert abs(ratio-c) < 2e-6 and abs(opt-peak) < 1e-5
    assert abs(correction-first_order) < 1e-5


def binomial_curve(table, a, j):
    t = Polynomial([0, 1])
    return sum(float(table[a+i])*comb(j, i)*t**i*(1-t)**(j-i) for i in range(j+1))


def reduced(b, r, cap):
    """Check endpoints, stationary points and risk crossings of every slice."""
    best = (-float("inf"), None)
    for a in range(len(b)):
        for j in range(len(b)-a):
            g = binomial_curve(b, a, j)
            slack = cap - binomial_curve(r, a, j)
            ts = [0., 1.]
            for poly in (g.deriv(), slack):
                ts.extend(z.real for z in poly.roots() if abs(z.imag) < 1e-9)
            for t in ts:
                if 0 <= t <= 1 and slack(t) >= -1e-9 and g(t) > best[0]:
                    best = (g(t), (a, j, t))
    return best


def activation():
    b = [0, -4, -.25, -1, 1]
    gates = []
    for j in range(1, 5):
        odds = brentq(lambda x: sum(comb(j, i) * b[4-i] * x**i for i in range(j+1)),
                      0, 1)
        gates.append((1+odds)**(-j))
    print("critical all-active probabilities:", gates)
    r = [0, 0, 0, 0, 1/16]
    for u in [.45, min(gates), .47]:
        val, design = reduced(b, r, u/16)
        print("u, saving, (a,j,t):", u, val, design)
        assert (val > 1e-9) == (u > min(gates))
    assert design[:2] == (2, 2) and isclose(design[2], sqrt(.47))

    # Independent direct enumeration of unequal activations vs the reduction.
    rng = Random(896)
    grid = np.array(list(product(np.linspace(0, 1, 11), repeat=4)))
    mass = np.zeros((len(grid), 5))
    for bits in product([0, 1], repeat=4):
        mass[:, sum(bits)] += np.where(bits, grid, 1-grid).prod(axis=1)
    assert np.allclose(mass.sum(axis=1), 1)
    for _ in range(40):
        b = [0] + [rng.uniform(-1, 1) for _ in range(4)]
        r = [0] + [rng.random() for _ in range(4)]
        cap = rng.uniform(.05, .95)
        val, (a, j, t) = reduced(b, r, cap)
        q = [1]*a + [t]*j + [0]*(4-a-j)
        pm = np.array([1.])
        for x in q:
            pm = np.convolve(pm, [1-x, x])
        assert pm @ r <= cap + 1e-8 and abs(pm @ b - val) < 1e-8
        assert (mass @ b)[mass @ r <= cap].max() <= val + 1e-8
    print("40 arbitrary cost/risk tables checked against", len(grid), "vectors each")


if __name__ == "__main__":
    toy()
    activation()
    print("exposure plan checks passed")
