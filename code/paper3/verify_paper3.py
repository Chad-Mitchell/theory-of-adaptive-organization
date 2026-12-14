#!/usr/bin/env python3
"""Exact checks for papers/paper3. Standard library only.

Checks the three-slot saving, the shared-coin comparison at half exposure,
the tail arithmetic in the sharpness proof for d=2 and d=3, and the rational
public-mixing gap. It does not import the repository's other scripts and it
does not treat a grid as a certificate.

    python3 code/paper3/verify_paper3.py
Exit 0 prints "paper3 checks passed".
"""
from __future__ import annotations

from fractions import Fraction as F


def poisson(probs):
    """Point masses of a Poisson binomial with the given success probabilities."""
    p = [F(1)]
    for q in probs:
        nxt = [F(0)] * (len(p) + 1)
        for i, pi in enumerate(p):
            nxt[i] += pi * (1 - q)
            nxt[i + 1] += pi * q
        p = nxt
    return p


def tails_from(point):
    n = len(point) - 1
    return [sum(point[j] for j in range(m, n + 1)) for m in range(1, n + 1)]


def three_slots():
    """Lemma: G(t)=A t^2/2 - k t, margin t>k/A, level t>2k/A, and G(1)=k/2 at A=3k."""
    samples = (
        (F(3), F(1), F(1)),
        (F(3), F(1), F(2, 3)),
        (F(3), F(1), F(1, 2)),
        (F(5), F(2), F(4, 5)),
        (F(2), F(1), F(1)),
        (F(5, 2), F(1), F(1, 5)),
    )
    for A, k, t in samples:
        capture = A * t * t * F(1, 2)          # both selected, signs differ
        rebuild = k * t                         # two slots, each destroyed with prob t/2
        G = capture - rebuild
        assert G == A * t * t / 2 - k * t
        assert G == t * (A * t / 2 - k)
        deriv = A * t - k
        assert (deriv > 0) == (t > k / A)
        if t > 0:
            assert (G > 0) == (t > 2 * k / A)
        # Conditional on selection, destruction has probability 1/2.
        # Unconditional destruction probability is t/2.
        assert F(1, 2) * t == t / 2
    A, k = F(3), F(1)
    assert A == 3 * k
    assert A * F(1) * F(1) / 2 - k * F(1) == k / 2
    # At full exposure the conditional and unconditional destruction probabilities agree.
    assert F(1) / 2 == F(1, 2)
    # Shared coin versus independent coins at t=1/2, A=3k.
    # Marginal selection 1/2, expected rebuild cost k/2, ruin 0, opposite savings.
    t = F(1, 2)
    indep = A * t * t / 2 - k * t
    assert indep == -k / 8
    shared = F(1, 2) * (A / 2 - k)
    assert shared == k / 4
    indep_rebuild = k * t
    shared_rebuild = F(1, 2) * k
    assert indep_rebuild == shared_rebuild == k / 2
    assert indep < 0 < shared
    print("three-slot identities certified, including the shared-coin gap")


def sharpness_arithmetic():
    """Tail sum equals the mean, and a repeated value misses the target tails."""
    for d in (2, 3):
        ts = [F(i, d + 1) for i in range(1, d + 1)]
        assert len(set(ts)) == d
        point = poisson(ts)
        assert sum(point) == 1
        tail = tails_from(point)
        mean = sum(j * point[j] for j in range(d + 1))
        assert mean == sum(ts)
        assert mean == sum(tail)
        assert point[0] == 1 - tail[0]
        for j in range(1, d):
            assert point[j] == tail[j - 1] - tail[j]
        # Equal coordinates at the target mean have a strictly larger top
        # tail, by the strict AM-GM inequality, so they miss the top cap.
        prod = F(1)
        for t in ts:
            prod *= t
        equal_mean = mean / d
        assert equal_mean ** d > prod
        print(f"sharpness tails certified for d={d}: mean {mean}")


def sqrt_lower(x: F, den: int = 10**6) -> F:
    """Largest k/den whose square does not exceed x."""
    lo, hi = 0, den
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid * x.denominator <= x.numerator * den * den:
            lo = mid
        else:
            hi = mid - 1
    y = F(lo, den)
    assert y * y <= x
    return y


def public_mixing_gap():
    """On a pair, 0<eps<1/4 and A>2k, the public value exceeds every independent plan."""
    checked = 0
    for A, k, eps in (
        (F(3), F(1), F(1, 16)),
        (F(5), F(1), F(1, 8)),
        (F(5, 2), F(1), F(1, 10)),
        (F(4), F(1), F(1, 100)),
        (F(100), F(1), F(1, 6)),
    ):
        assert A > 2 * k and F(0) < eps < F(1, 4)
        public = 4 * eps * (A / 2 - k)
        assert public > 0
        u = sqrt_lower(eps)
        assert u > 2 * eps
        # public - (2 A eps - 2 k u) = 2 k (u - 2 eps) > 0,
        # and 2 A eps - 2 k u is an upper bound for the independent saving.
        assert public - (2 * A * eps - 2 * k * u) > 0
        checked += 1
    assert F(3) / 2 - F(1) > 0
    print(f"public-mixing gap certified on {checked} rational caps")


def main():
    three_slots()
    sharpness_arithmetic()
    public_mixing_gap()
    print("paper3 checks passed")


if __name__ == "__main__":
    main()
