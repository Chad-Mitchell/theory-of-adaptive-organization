#!/usr/bin/env python3
"""CONSISTENCY_CHECK (process/PREREG_GATE.md, G2): does memory pay at every positive stake on the telegraph?

Class: exogenous symmetric two-state telegraph, switching rate gamma (= r in CORE.md:74), Hamming loss, a memory that
does not move the signal. Blind error is 1/2 (guess). Heat floor at Hamming error eps is kT*gamma*L(eps),
L(eps) = (1-2eps) ln((1-eps)/eps)  (CORE.md:74; theory/GENERAL_FORM_PHYSICS_2026-11-22.md section 4, IP3).
Cost frontier: J(eps; w) = kT*gamma*L(eps) + w*eps, eps in (0, 1/2]. Blind cost: w/2.

Claim checked: for every w > 0, min_eps J < w/2 (memory pays at any positive stake), unlike one OU signal
(CORE.md:91) where the minimizer is blind for w <= kT*a/v. Reason: L(1/2 - d) = 8 d^2 + O(d^4), so the heat is
quadratic in the gain d while the saved loss w*d is linear. Small-w closed form: d* = w/(16 kT gamma),
gain = w^2/(32 kT gamma).

Run: python3 theory/telegraph-threshold-2026-12-02/telegraph_threshold_check.py   (exit 0 = all checks pass)
"""
import math
import sys

KT = 1.0


def L(e):
    return (1 - 2 * e) * math.log((1 - e) / e)


def best(w, gamma=1.0, kt=KT):
    """Minimize kt*gamma*L(e) + w*e on (0, 1/2]; J is convex there, so ternary search is exact to tolerance."""
    lo, hi = 1e-15, 0.5
    f = lambda e: kt * gamma * L(e) + w * e
    for _ in range(300):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    e = (lo + hi) / 2
    return e, f(e)


def ou_best(w, a=1.0, v=1.0, kt=KT):
    """One OU signal (CORE.md:91): blind iff w <= kt*a/v, else 2 sqrt(kt a v w) - kt a at error sqrt(kt a v / w)."""
    if w <= kt * a / v:
        return v, w * v
    return math.sqrt(kt * a * v / w), 2 * math.sqrt(kt * a * v * w) - kt * a


def main():
    ok = True
    print("telegraph (gamma=1, kT=1): blind cost = w/2")
    print("  w          eps*         J*            blind w/2     gain        small-w gain w^2/32   pays?")
    for w in [1e-6, 1e-4, 1e-2, 0.1, 0.5, 1, 2, 8, 20, 50]:
        e, j = best(w)
        gain = w / 2 - j
        approx = w * w / 32
        pays = gain > 0
        ok &= pays
        print(f"  {w:<9g}  {e:.9f}  {j:.9e}  {w/2:.9e}  {gain:.3e}  {approx:.3e}  {pays}")
    # small-w closed form agrees to leading order
    for w in (1e-4, 1e-3):
        e, j = best(w)
        rel = abs((w / 2 - j) - w * w / 32) / (w * w / 32)
        ok &= rel < 5e-3
        print(f"  small-w check w={w:g}: relative error of w^2/(32 kT gamma) = {rel:.2e}")
    # scaling in gamma and kT: gain = w^2/(32 kT gamma) so it pays for any w > 0 at any gamma, kT
    for gamma, kt in [(0.1, 1.0), (10.0, 1.0), (1.0, 5.0)]:
        w = 1e-3
        e, j = best(w, gamma, kt)
        gain = w / 2 - j
        ok &= gain > 0
        print(f"  gamma={gamma:g} kT={kt:g} w={w:g}: gain {gain:.3e} (pred {w*w/(32*kt*gamma):.3e})")
    print("one OU signal (a=v=kT=1): blind for w <= 1, J* = w there; pays only above")
    for w in [1e-3, 0.5, 1.0, 1.0001, 2.0, 8.0]:
        e, j = ou_best(w)
        pays = (w * 1.0 - j) > 1e-12
        expect = w > 1.0
        ok &= (pays == expect)
        print(f"  w={w:<7g} eps*={e:.6f} J*={j:.6f} blind={w:.6f} pays={pays}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
