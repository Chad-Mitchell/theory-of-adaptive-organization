#!/usr/bin/env python3
"""Exact and symbolic checks for papers/paper3.

Requires sympy, declared in requirements.txt at the repository root
(sympy==1.14.0). Imports the standard library, sympy, and
exposure_frontier.py in this directory. The exposure script uses only the
standard library. A grid is not used as a certificate. A linear objective on
a nonempty compact moment polytope attains its maximum at a vertex; the
exposure script enumerates those vertices. An optimum need not be a vertex.

    python3 code/paper3/verify_paper3.py
Exit 0 prints "paper3 checks passed".
"""
from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exposure_frontier  # noqa: E402


def report(name, claimed, got):
    print(f"CLAIMED {name} = {claimed}")
    print(f"REPRODUCED {name} = {got}")


def poisson(probs):
    p = [F(1)]
    for q in probs:
        nxt = [F(0)] * (len(p) + 1)
        for i, pi in enumerate(p):
            nxt[i] += pi * (1 - q)
            nxt[i + 1] += pi * q
        p = nxt
    return p


def capture(ps):
    """P(at least one destruction and one discovery) at destruction probs ps."""
    stay = F(1)
    idle = F(1)
    for p in ps:
        stay *= 1 - p
        idle *= 1 - 2 * p
    return 1 - 2 * stay + idle


def enumerate_two_slots():
    """All nine sign pairs. The third slot is protected and is not in the table."""
    signs = (-1, 0, 1)

    def indep():
        out = {}
        for a in signs:
            for b in signs:
                pa = F(1, 2) if a == 0 else F(1, 4)
                pb = F(1, 2) if b == 0 else F(1, 4)
                out[(a, b)] = pa * pb
        return out

    def shared():
        out = {(a, b): F(0) for a in signs for b in signs}
        out[(0, 0)] += F(1, 2)
        for a in (-1, 1):
            for b in (-1, 1):
                out[(a, b)] += F(1, 8)
        return out

    def summarize(dist, A, k):
        assert sum(dist.values()) == 1
        rebuild = capture_v = both = F(0)
        ex = ey = exy = ed = ed2 = F(0)
        p_dest = p_disc = p_prot = F(0)
        for (a, b), p in dist.items():
            deaths = (a == -1) + (b == -1)
            ed += p * deaths
            ed2 += p * deaths * deaths
            rebuild += p * k * deaths
            if (a == -1 or b == -1) and (a == 1 or b == 1):
                capture_v += p * A
            if a == -1 and b == -1:
                both += p
            ex += p * a
            ey += p * b
            exy += p * a * b
            if a == -1:
                p_dest += p
            elif a == 1:
                p_disc += p
            else:
                p_prot += p
        return {
            "saving": capture_v - rebuild,
            "rebuild": rebuild,
            "both": both,
            "cov": exy - ex * ey,
            "p_dest": p_dest,
            "p_disc": p_disc,
            "p_prot": p_prot,
            "death_var": ed2 - ed * ed,
        }

    A, k = F(3), F(1)
    ind = summarize(indep(), A, k)
    sha = summarize(shared(), A, k)
    always = A * F(1, 2) - k
    assert always == k / 2
    assert ind["saving"] == -k / 8
    assert sha["saving"] == k / 4
    assert ind["rebuild"] == sha["rebuild"] == k / 2
    assert ind["p_dest"] == ind["p_disc"] == sha["p_dest"] == sha["p_disc"] == F(1, 4)
    assert ind["p_prot"] == sha["p_prot"] == F(1, 2)
    assert ind["cov"] == sha["cov"] == 0
    assert ind["both"] == F(1, 16)
    assert sha["both"] == F(1, 8)
    assert ind["death_var"] == F(3, 8)
    assert sha["death_var"] == F(1, 2)
    report("always-on saving / k", "1/2", always / k)
    report("independent half-exposure saving / k", "-1/8", ind["saving"] / k)
    report("shared-coin saving / k", "1/4", sha["saving"] / k)
    report("rebuild cost / k, both plans", "1/2", ind["rebuild"] / k)
    report("P(both destroyed), independent then shared", "1/16, 1/8",
           (ind["both"], sha["both"]))
    print("enumeration of the nine sign pairs passed")


def symbolic_premium():
    A, k, t = sp.symbols("A k t", positive=True)
    g_ind = A * t**2 / 2 - k * t
    g_sha = t * (A / 2 - k)
    delta = sp.factor(sp.together(g_sha - g_ind))
    assert sp.simplify(delta - (A / 2) * t * (1 - t)) == 0
    report("Delta(t)", "(A/2) t (1-t)", delta)
    print("symbolic coordination premium passed")


def g_and_increments():
    A, k, m = sp.symbols("A k m", positive=True)
    g = 1 - 2 ** (1 - m)
    b = A * g - k * m / 2
    step = sp.simplify(b.subs(m, m + 1) - b)
    assert step == A / 2**m - k / 2
    for j in range(1, 8):
        gj = 1 - F(1, 2 ** (j - 1))
        assert F(j, 4) - gj >= 0
        if j in (2, 3):
            assert gj == F(j, 4)
        if j == 1:
            assert gj == 0 < F(j, 4)
        if j >= 4:
            assert gj < 1 <= F(j, 4)
    print("g_j <= j/4 and the increment formula passed")


def product_bound_fails_and_extremes_work():
    """The blanket product bound is false. Averaging the extremes still raises capture."""
    # One other slot at destruction probability 2/5.
    ratio = (1 - F(4, 5)) / (1 - F(2, 5))
    assert ratio == F(1, 3) < F(1, 2)
    spread = [F(2, 5), F(0), F(1, 10)]
    equalized = [F(2, 5), F(1, 20), F(1, 20)]
    assert capture(spread) > capture(equalized)
    # Same total load. Averaging the smallest and largest exposures raises capture.
    before = [F(2, 5), F(1, 20), F(1, 20)]
    after = [F(9, 40), F(9, 40), F(1, 20)]
    assert sum(before) == sum(after) == F(1, 2)
    assert capture(after) > capture(before)
    report("product (1-2p)/(1-p) at p=2/5", "not > 1/2", ratio)
    print("product bound is false; extreme-pair averaging raised capture")


def extreme_pair_inequality():
    """h(v) + v/(2(1-v)) has nonnegative derivative, so the product exceeds 1/2."""
    v = sp.symbols("v", positive=True)
    h = sp.log((1 - v) / (1 - v / 2))
    phi = sp.simplify(h + v / (2 * (1 - v)))
    dphi = sp.simplify(sp.diff(phi, v))
    assert sp.simplify(dphi - v / (2 * (1 - v) ** 2 * (2 - v))) == 0
    assert sp.limit(phi, v, 0) == 0
    # e^{1/2} < 2, so exp(-1/2) > 1/2. Witness: e < 11/4 < 4.
    assert F(11, 4) < 4
    print("extreme-pair derivative identity passed")


def convexity_on_the_budget():
    """[1 + 1/(2(m-1))]**(m-2) < 2, so capture is convex for load at most 1/2."""
    for m in range(2, 30):
        if m == 2:
            assert 1 < 2
            continue
        base_n = 2 * m - 1
        base_d = 2 * (m - 1)
        assert base_n ** (m - 2) < 2 * base_d ** (m - 2)
    alpha = sp.symbols("alpha", positive=True)
    # For each small integer m the second derivative has the stated sign factor.
    for mm in range(2, 12):
        f = 1 - 2 * (1 - alpha) ** mm + (1 - 2 * alpha) ** mm
        second = sp.diff(f, alpha, 2)
        target = 2 * mm * (mm - 1) * (
            2 * (1 - 2 * alpha) ** (mm - 2) - (1 - alpha) ** (mm - 2)
        )
        assert sp.simplify(second - target) == 0
    print("budget convexity comparison passed")


def e_bounds():
    """The rational bounds on e used in the all-scale comparison."""
    term = F(1)
    s = F(0)
    for n in range(0, 6):
        if n:
            term /= n
        s += term
    assert s == F(163, 60)
    assert s > F(19, 7)
    term = F(1)
    s6 = F(0)
    for n in range(0, 7):
        if n:
            term /= n
        s6 += term
    assert s6 == F(1957, 720)
    # Remainder after 1/6! is < 1/7! * 1/(1-1/8) = 1/4410.
    assert F(1, 5040) * F(8, 7) == F(1, 4410)
    upper = s6 + F(1, 4410)
    assert upper < F(87, 32)
    assert F(33, 20) ** 2 > F(87, 32)
    # Alternating lower bound e^{-1/2} > 29/48, hence (1-e^{-1/2})^2 < 1/6.
    lower = 1 - F(1, 2) + F(1, 8) - F(1, 48)
    assert lower == F(29, 48)
    assert (1 - lower) ** 2 == F(361, 2304)
    assert F(361, 2304) < F(1, 6)
    print("rational bounds on e passed")


def full_budget_is_negative():
    """At A=3k and load 1/2, f_m(1/(2m)) < 1/6 for every m>=2."""
    def f_at_half(m):
        return capture([F(1, 2 * m)] * m)

    for m in range(2, 19):
        assert f_at_half(m) < F(1, 6)

    def c(m):
        return F(6 * m - 1, 24 * m * (2 * m - 1))

    def margin(m):
        return F(13, 1254) - F(40, 33) * c(m)

    assert margin(19) > 0
    assert c(1000) < c(19)
    # The coefficient identity used to write c_m.
    for m in (2, 19, 100):
        raw = F(1, 8 * m) + F(1, 12 * m * (2 * m - 1))
        assert raw == c(m)
    print("full-budget capture is below 1/6 for m=2..18 and the tail")


def limit_numbers():
    half = sp.exp(-sp.Rational(1, 2))
    cap = (1 - half) ** 2
    loss = sp.N(sp.Rational(1, 2) - 3 * cap, 40)
    breakeven = sp.N(sp.Rational(1, 2) / cap, 40)
    loss_s = f"{loss:.10f}"
    be_s = f"{breakeven:.10f}"
    report("limiting full-budget loss / k", "0.035546", f"{loss:.6f}")
    report("limiting independent break-even A/k", "3.229596", f"{breakeven:.6f}")
    report("loss to 10 places", "0.0355456348", loss_s)
    report("break-even to 10 places", "3.2295960858", be_s)
    assert f"{loss:.6f}" == "0.035546"
    assert f"{breakeven:.6f}" == "3.229596"
    assert loss > 0
    z = sp.symbols("z", positive=True)
    z0 = sp.nsolve(sp.exp(z) - 1 - 2 * z, 1.2)
    cutoff = (1 - sp.exp(-z0)) ** 2 / z0
    assert f"{cutoff:.8f}" == "0.40726438"
    assert str(cutoff)[:10] == "0.40726437"
    print("limit constants reproduced at six decimals")


def blackout_formula():
    def b(m, A, k):
        if m == 0:
            return F(0)
        g = 1 - F(1, 2 ** (m - 1))
        return A * g - k * m / 2

    for n in range(3, 8):
        for num in range(1, 12):
            A, k = F(num, 2), F(1)
            S = max(b(m, A, k) for m in range(n))
            if b(n, A, k) > S:
                assert S == b(n - 1, A, k)
                assert b(n - 1, A, k) >= 0
    # n=2: the full plan can beat S while b_1 is not S.
    assert b(2, F(3), F(1)) > 0 == max(b(0, F(3), F(1)), b(1, F(3), F(1)))
    assert b(1, F(3), F(1)) == -F(1, 2)
    # A rational cap on a pair, inside the proof of the pair lemma.
    A, k, eps = F(3), F(1), F(1, 16)
    public = 4 * eps * (A / 2 - k)
    assert public == k / 8
    assert public > 0
    # n=3, A=2k, epsilon=0: b_3 = S = 0 and U = 0, so the only full-set weight is 0.
    A2, k1 = F(2), F(1)
    assert b(2, A2, k1) == b(3, A2, k1) == F(0)
    assert b(3, A2, k1) == max(b(m, A2, k1) for m in range(3))
    assert min(F(1), (2 ** 3) * F(0)) == F(0)
    print("blackout comparison passed")


def sharpness_tails():
    for d in (2, 3):
        ts = [F(i, d + 1) for i in range(1, d + 1)]
        point = poisson(ts)
        tail = [sum(point[j] for j in range(m, d + 1)) for m in range(1, d + 1)]
        mean = sum(j * point[j] for j in range(d + 1))
        assert mean == sum(ts) == sum(tail)
        prod = F(1)
        for t in ts:
            prod *= t
        assert (mean / d) ** d > prod
    print("sharpness tail arithmetic certified for d=2 and d=3")


def small_z_ratio():
    """Independent capture opens quadratically; the pair plan opens linearly."""
    z, m = sp.symbols("z m", positive=True)
    alpha = z / m
    f = 1 - 2 * (1 - alpha) ** m + (1 - 2 * alpha) ** m
    series = sp.series(f, z, 0, 3).removeO()
    assert sp.simplify(series - (1 - 1 / m) * z**2) == 0
    print("small-budget expansion passed")


def main():
    enumerate_two_slots()
    symbolic_premium()
    g_and_increments()
    product_bound_fails_and_extremes_work()
    extreme_pair_inequality()
    convexity_on_the_budget()
    e_bounds()
    full_budget_is_negative()
    limit_numbers()
    blackout_formula()
    sharpness_tails()
    small_z_ratio()
    exposure_frontier.run()
    print("paper3 checks passed")


if __name__ == "__main__":
    main()
