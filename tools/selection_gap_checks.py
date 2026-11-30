#!/usr/bin/env python3
"""Checks of the algebra in theory/selection-gap-2026-11-29/RESULTS.md. Standard library only.

Every number here checks a formula that RESULTS.md proves by hand; nothing here is a test of the hypothesis.
Prints PASS/FAIL lines and exits 1 on a failure. Light; run it under nice -n 19 anyway.
"""
from __future__ import annotations

import math
import random
import sys


def check(name, ok, detail=""):
    check.fails += int(not ok)
    print(("  PASS  " if ok else "  FAIL  ") + name + (f"  {detail}" if detail else ""))
    return bool(ok)


check.fails = 0


def argmin_grid(f, lo, hi, n=200001):
    best_x, best_v = lo, f(lo)
    for i in range(1, n):
        x = lo + (hi - lo) * i / (n - 1)
        v = f(x)
        if v < best_v:
            best_x, best_v = x, v
    return best_x, best_v


def golden(f, lo, hi, it=200):
    g = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(it):
        if f(c) < f(d):
            b = d
        else:
            a = c
        c, d = b - g * (b - a), a + g * (b - a)
    return (a + b) / 2


def bisect_root(f, lo, hi, it=200):
    """Root of an increasing function on [lo, hi]."""
    for _ in range(it):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main():
    # --- 1. Multiplicative-noise class: growth per generation from a small-step discrete factor ---
    # dN/N = (r - alpha J) dt - alpha eta dB  ->  lambda = r - alpha J - alpha^2 eta^2 / 2.
    r, alpha, J, eta2 = 1.5, 1.0, 1.0, 0.1
    for dt in (1e-3, 1e-4, 1e-5):
        a = alpha * math.sqrt(eta2 * dt)
        mu = (r - alpha * J) * dt
        lam = 0.5 * (math.log(1 + mu + a) + math.log(1 + mu - a)) / dt
        target = r - alpha * J - alpha ** 2 * eta2 / 2
        last = abs(lam - target)
    check("diffusion growth -> r - aJ - a^2 eta^2/2", last < 1e-4, f"|err| at dt=1e-5: {last:.2e}")

    # --- 2. Two-design menu (Section 3): sigma = 1, N_e = 1000, J* = 1 ---
    sigma, Ne, Jstar = 1.0, 1000.0, 1.0
    alpha = sigma / Jstar
    eps = 10.0 / (sigma * Ne)
    CE_B = 1.0 + alpha / 2 * 0.1          # mean 1, eta^2 = 0.1
    CE_A = 1.03                            # mean 1.03, no noise
    check("menu: growth picks the costlier sure design A", CE_A < CE_B, f"CE_A={CE_A} CE_B={CE_B}")
    gap = 1.03 - Jstar
    check("menu: gap 0.03 exceeds band 0.01", gap > eps * Jstar, f"band={eps}")
    ratio = sigma ** 2 * Ne * 0.1 / (20 * Jstar ** 2)
    check("menu: premium/band = sigma^2 Ne CV^2/20 = 5", abs(ratio - 5.0) < 1e-12 and abs((alpha / 2 * 0.1) / (eps * Jstar) - ratio) < 1e-12)
    check("menu: fractional premium = sigma CV^2 / 2", abs((CE_B - 1.0) / Jstar - sigma * 0.1 / 2) < 1e-15)
    # sharpness: every Delta in (eps J*, pi_B) gives a growth optimum outside the band
    piB = alpha / 2 * 0.1
    ok = all((Jstar + d) < Jstar + piB and d > eps * Jstar for d in [0.0101, 0.02, 0.0499])
    check("menu: every Delta in (eps J*, pi_B) puts x_G outside the band", ok)

    # --- 3. Smooth example (Section 3): J = 1 + m x^2/2, eta^2 = 0.1 - g x, alpha = 1 ---
    m, g = 1.0, 0.4
    Jf = lambda x: 1 + m * x * x / 2
    CE = lambda x: Jf(x) + alpha / 2 * (0.1 - g * x)
    dCE = lambda x: m * x - alpha / 2 * g
    xG = bisect_root(dCE, -1, 1)
    check("smooth: x_G = alpha g / (2 m) = 0.2", abs(xG - 0.2) < 1e-9, f"x_G={xG:.12f}")
    gapS = Jf(xG) - 1
    check("smooth: gap = alpha^2 g^2/(8 m) = 0.02", abs(gapS - 0.02) < 1e-12, f"gap={gapS:.12f}")
    check("smooth: eta^2(x_G) = 0.02 >= 0", 0.1 - g * xG > 0)
    check("smooth: gap equals |grad pi|^2/(2m) (equality case)", abs(gapS - (alpha * g / 2) ** 2 / (2 * m)) < 1e-12)
    check("smooth: kinked bound pi(x_J)-pi(x_G) = 0.04 >= gap", alpha / 2 * (0.1 - (0.1 - g * xG)) >= gapS)
    check("smooth: fractional gap sigma^2 g^2/(8 m J*^3) = 0.02 > band 0.01", abs(sigma ** 2 * g * g / (8 * m) - 0.02) < 1e-12 and 0.02 > eps)
    gsmall = 0.1
    xg2 = bisect_root(lambda x: m * x - alpha / 2 * gsmall, -1, 1)
    check("smooth: g = 0.1 gives gap 0.00125, inside the band", abs(Jf(xg2) - 1 - 0.00125) < 1e-10 and Jf(xg2) - 1 < eps)

    # --- 4. Theorem SG2 bound on random 1-D and 2-D instances (strongly convex J, smooth nonlinear pi) ---
    rng = random.Random(20261129)
    worst = -math.inf
    used = 0
    for _ in range(300):
        mm = rng.uniform(0.2, 3.0)
        c3 = rng.uniform(-0.3, 0.3)      # cubic term kept convex on [-1,1]: J'' = mm + 6 c3 x + 12 c4 x^2 >= mm - 1.8
        c4 = rng.uniform(0.0, 0.5)
        mstrong = mm - 6 * abs(c3)
        if mstrong <= 0.05:
            continue
        p1, p2 = rng.uniform(-1, 1), rng.uniform(0.0, 2.0)
        Jr = lambda x: mm * x * x / 2 + c3 * x ** 3 + c4 * x ** 4
        pr = lambda x: p1 * math.sin(p2 * x)
        dpr = lambda x: p1 * p2 * math.cos(p2 * x)
        xg = golden(lambda x: Jr(x) + pr(x), -1, 1)
        if abs(abs(xg) - 1) < 1e-6:
            continue
        xj = golden(Jr, -1, 1)
        lhs = Jr(xg) - Jr(xj)
        rhs = dpr(xg) ** 2 / (2 * mstrong)
        worst = max(worst, lhs - rhs)
        used += 1
    check("SG2: J(x_G)-J* <= |pi'(x_G)|^2/(2m) on random interior instances", used >= 50 and worst <= 1e-9,
          f"{used} instances, max(lhs-rhs)={worst:.2e}")

    # --- 5. Pratt check, per-generation discrete Wrightian factor W = 1 + s(b - c), c = J +/- eta ---
    s, b, Jm = 0.05, 3.0, 1.0
    for e in (0.05, 0.1, 0.2):
        lam = 0.5 * (math.log(1 + s * (b - Jm - e)) + math.log(1 + s * (b - Jm + e)))
        CEx = b - (math.exp(lam) - 1) / s
        prem = CEx - Jm
        A = s / (1 + s * (b - Jm))
        approx = A / 2 * e * e
        rel = abs(prem - approx) / approx
    check("Pratt: premium = (A/2) Var + O(eta^4), A = s/phi", rel < 0.02, f"rel err at eta=0.2: {rel:.2e}")

    # --- 6. Idiosyncratic noise, affine Wrightian factor, infinite population: log E W = log(1 + s(b - J)) ---
    vals = [0.3, 1.0, 1.7]
    EW = sum(1 + s * (b - c) for c in vals) / 3
    check("idiosyncratic: log E[W] depends on the mean cost only", abs(math.log(EW) - math.log(1 + s * (b - sum(vals) / 3))) < 1e-15)
    # log-affine map with independent noise: log E[e^{-c}] favours variance (premium < 0)
    sure = -1.0
    noisy = -1.03 + math.log(math.cosh(math.sqrt(0.1)))
    check("idiosyncratic, log-affine: noisy mean 1.03 beats sure 1 (gap 0.03)", noisy > sure and abs(noisy + 0.98081) < 1e-5,
          f"sure={sure} noisy={noisy:.5f}")

    # --- 7. Laplace limit (Section 5): beta (E[J] - J*) -> d/2, and the homogeneous counterexamples ---
    def gibbs_excess_1d(f, lo, hi, beta, n=400001):
        h = (hi - lo) / (n - 1)
        Z = N = 0.0
        for i in range(n):
            x = lo + i * h
            w = math.exp(-beta * f(x))
            Z += w
            N += f(x) * w
        return N / Z
    fq = lambda x: 0.5 * x * x + 0.4 * x ** 3 + x ** 4      # C^2, H = 1 > 0, cubic asymmetry
    vals = [1e3 * gibbs_excess_1d(fq, -0.5, 1.0, 1e3), 1e4 * gibbs_excess_1d(fq, -0.2, 0.2, 1e4)]
    check("Laplace d=1: beta E[J-J*] -> 1/2", abs(vals[-1] - 0.5) < 2e-3 and abs(vals[-1] - 0.5) < abs(vals[0] - 0.5), f"{vals[0]:.5f}, {vals[1]:.5f}")
    v4 = 100 * gibbs_excess_1d(lambda x: x ** 4, -2, 2, 100)
    check("quartic minimum: beta E[J-J*] = 1/4 (not 1/2)", abs(v4 - 0.25) < 1e-4, f"{v4:.6f}")
    v1 = 100 * gibbs_excess_1d(lambda x: x, 0, 2, 100)
    check("boundary minimum, slope 1: beta E[J-J*] = 1 (not 1/2)", abs(v1 - 1.0) < 1e-3, f"{v1:.6f}")

    def gibbs_excess_2d(f, lo, hi, beta, n=801):
        h = (hi - lo) / (n - 1)
        Z = N = 0.0
        for i in range(n):
            x = lo + i * h
            for j in range(n):
                y = lo + j * h
                v = f(x, y)
                w = math.exp(-beta * v)
                Z += w
                N += v * w
        return N / Z
    f2 = lambda x, y: 0.5 * (2 * x * x + 2 * 0.5 * x * y + y * y) + 0.3 * x ** 3 + y ** 4
    v2 = 400 * gibbs_excess_2d(f2, -0.4, 0.4, 400)
    check("Laplace d=2: beta E[J-J*] near 1 at beta=400", abs(v2 - 1.0) < 0.02, f"{v2:.5f}")

    print(f"FAILS {check.fails}")
    if check.fails:
        sys.exit(1)
    print("ALL SELECTION-GAP CHECKS PASS")


if __name__ == "__main__":
    main()
