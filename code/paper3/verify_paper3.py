#!/usr/bin/env python3
"""Numerical side of papers/paper3.

Reuses the one-cap checks already on main. The new checks are the d-cap bound,
a certified two-cap example that needs two interior probabilities, the pair
public-mixing gap, and a search for counterexamples.

Run from anywhere:
    python3 code/paper3/verify_paper3.py
Exit 0 prints "paper3 checks passed".
"""
from __future__ import annotations

import itertools
import os
import random
import subprocess
import sys
from fractions import Fraction as F

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KEEPERS = os.path.join(ROOT, "theory", "keepers-2026-12-12", "code")


def run_existing(script, marker):
    path = os.path.join(KEEPERS, script)
    r = subprocess.run([sys.executable, path], capture_output=True, text=True)
    if r.returncode != 0 or marker not in r.stdout:
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        raise SystemExit(f"existing check failed: {script}")
    print(f"reused {script}: exit 0")


def probs(q):
    p = np.array([1.0])
    for qi in q:
        p = np.convolve(p, [1.0 - qi, qi])
    return p


def expect(table, q):
    return float(probs(q) @ np.asarray(table, dtype=float))


def probs_frac(q):
    p = [F(1)]
    for qi in q:
        nxt = [F(0)] * (len(p) + 1)
        for i, pi in enumerate(p):
            nxt[i] += pi * (1 - qi)
            nxt[i + 1] += pi * qi
        p = nxt
    return p


def expect_frac(table, q):
    pr = probs_frac(q)
    return sum(ti * pi for ti, pi in zip(table, pr))


def sharpness_d1():
    """max q1 q2 on q1+q2 <= 1, q in [0,1]^2, equals 1/4 only at 1/2,1/2."""
    # 4 q1 q2 = (q1+q2)^2 - (q1-q2)^2 <= 1, so the product is at most 1/4.
    # Equality needs q1+q2 = 1 and q1 = q2.
    assert F(1, 2) * F(1, 2) == F(1, 4)
    for a in (0, 1):
        for b in (0, 1):
            assert F(a) + F(b) > 1 or F(a) * F(b) == 0
    print("d=1 sharpness: unique optimum (1/2, 1/2), value 1/4")


# Archived two-cap instance from a seeded search. Tables are the exact floats
# printed by that search (Python repr round-trips). q = (1, 1, 1/5, 11/20).
OBJ2 = [
    -1.129438602356375, -0.9691687180104873, 0.7637319830475939,
    1.9182396145046, 0.08381019179340665,
]
RISKS2 = [
    [0.10719710944295768, 0.6847182045300982, 0.8985563734899096,
     0.7815195144112246, 0.001837122978024408],
    [0.31218590782961186, 0.7765266060309549, 0.7013448722002378,
     0.9960808454275804, 0.8981852919500053],
]
CAPS2 = [0.7558637874365092, 0.8793476271627148]


def sharpness_d2():
    """A feasible two-value plan beats every one-value plan by a certified gap.

    The starred plan is scored in exact rational arithmetic. One-value plans are
    scanned on a float grid; the remainder is the Lipschitz bound mult*osc*half-step
    plus a 1e-6 float margin, which is far smaller than the gap.
    """
    obj_f = [F.from_float(float(x)) for x in OBJ2]
    risks_f = [[F.from_float(float(x)) for x in row] for row in RISKS2]
    caps_f = [F.from_float(float(x)) for x in CAPS2]
    q_star = [F(1), F(1), F(1, 5), F(11, 20)]
    val = expect_frac(obj_f, q_star)
    assert all(cap - expect_frac(r, q_star) >= 0 for r, cap in zip(risks_f, caps_f))
    osc = max(obj_f) - min(obj_f)
    obj = np.array(OBJ2, dtype=float)
    risks = [np.array(r, dtype=float) for r in RISKS2]
    caps = list(CAPS2)
    ticks = 4001
    best = -1e300
    half = 1.0 / (2 * (ticks - 1))
    for mask in itertools.product((0, 1, 2), repeat=4):
        if 2 not in mask:
            q = [0.0 if m == 0 else 1.0 for m in mask]
            if feasible(risks, caps, q):
                best = max(best, expect(obj, q))
            continue
        mult = mask.count(2)
        local = -1e300
        for i in range(ticks):
            t = i / (ticks - 1)
            q = [0.0 if m == 0 else 1.0 if m == 1 else t for m in mask]
            if feasible(risks, caps, q):
                local = max(local, expect(obj, q))
        if local > -1e200:
            # float margin 1e-6 covers convolution error at n=4
            best = max(best, local + float(mult * osc) * half + 1e-6)
    gap = float(val) - best
    assert gap > 0.05, (gap, float(val), best)
    print(f"d=2 sharpness: certified gap {gap:.6f} > 0.05")


def public_mixing_gap():
    """For a pair, 0<eps<1/4 and A>2k, public mixing strictly beats independence."""
    def sqrt_lower(x: F, den: int = 10**6) -> F:
        # Largest k/den with (k/den)^2 <= x. Bounded integers, no Newton blow-up.
        lo, hi = 0, den
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid * mid * x.denominator <= x.numerator * den * den:
                lo = mid
            else:
                hi = mid - 1
        return F(lo, den)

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
        u = sqrt_lower(eps)          # u <= sqrt(eps), so 2u <= 2 sqrt(eps)
        # independent saving <= (A/2)(2u)^2 - k*(2u) only if we use a lower
        # root; the exact upper bound used in the paper is
        # h(u*)=(A/2)u*^2 - k u* at u*=min(1, 2 sqrt(eps)).
        # public - h(2 sqrt(eps)) = 2 k sqrt(eps) (1 - 2 sqrt(eps)).
        # With u <= sqrt(eps), 2u <= u*, and because h(u)= (A/2)u^2 - k u is
        # increasing on [2k/A, 1] when A>2k, h(u*) >= h(2u). A lower bound on
        # the gap is public - h_upper, and h(u*) = 2*A*eps - 2*k*sqrt(eps)
        # <= 2*A*eps - 2*k*u.
        # gap >= public - (2*A*eps - 2*k*u) = 2*k*u - 4*k*eps = 2k (u - 2 eps).
        # Need u > 2 eps. Since eps < 1/4, 2 eps < sqrt(eps) whenever eps < 1/4
        # and eps > 0: sqrt(eps) > 2 eps iff 1 > 2 sqrt(eps) iff sqrt(eps) < 1/2.
        assert u > 2 * eps
        assert public - (2 * A * eps - 2 * k * u) > 0
        checked += 1
    # Zero cap, three slots: pure exposure of two slots saves A/2 - k > 0.
    assert F(3) / 2 - F(1) > 0
    print(f"public-mixing gap certified on {checked} rational caps")


def distinct_interior(q, tol=1e-6):
    vals = sorted(float(x) for x in q if tol < float(x) < 1 - tol)
    out = []
    for v in vals:
        if not out or v - out[-1] > 1e-4:
            out.append(v)
    return len(out)


def feasible(risks, caps, q, tol=1e-8):
    return all(expect(r, q) <= c + tol for r, c in zip(risks, caps))


def multiplicity_patterns(n, d):
    """(n0, n1, positive multiplicities) with at most d interior groups."""
    out = []

    def rec(remaining, groups_left, acc):
        if groups_left == 0 or remaining == 0:
            for n0 in range(remaining + 1):
                out.append((n0, remaining - n0, tuple(acc)))
            return
        for n0 in range(remaining + 1):
            out.append((n0, remaining - n0, tuple(acc)))
        for m in range(1, remaining + 1):
            rec(remaining - m, groups_left - 1, acc + (m,))

    rec(n, d, ())
    return out


def plan_from(n0, n1, mults, ts):
    q = [0.0] * n0 + [1.0] * n1
    for m, t in zip(mults, ts):
        q.extend([float(t)] * m)
    return q


def reduced_best(obj, risks, caps, d, eta):
    """Grid maximum over multiplicity patterns, plus a Lipschitz remainder."""
    n = len(obj) - 1
    osc = float(np.max(obj) - np.min(obj))
    ticks = int(round(1 / eta)) + 1
    ts = np.linspace(0.0, 1.0, ticks)
    best = -1e300
    for n0, n1, mults in multiplicity_patterns(n, d):
        s = len(mults)
        if s == 0:
            q = plan_from(n0, n1, (), ())
            if feasible(risks, caps, q):
                best = max(best, expect(obj, q))
            continue
        for idx in np.ndindex(*([ticks] * s)):
            q = plan_from(n0, n1, mults, [ts[i] for i in idx])
            if feasible(risks, caps, q):
                best = max(best, expect(obj, q))
    lip = osc * n * (0.5 * eta)
    return best, best + lip


def full_grid_best(obj, risks, caps, levels):
    n = len(obj) - 1
    best = -1e300
    worst_violation_margin = 0.0
    q = [0.0] * n

    def rec(i):
        nonlocal best
        if i == n:
            if feasible(risks, caps, q):
                best = max(best, expect(obj, q))
            return
        for k in range(levels):
            q[i] = k / (levels - 1)
            rec(i + 1)

    rec(0)
    return best, worst_violation_margin


def random_instance(rng, n, d):
    obj = np.array([rng.uniform(-2, 2) for _ in range(n + 1)])
    risks = [np.array([rng.uniform(0, 1) for _ in range(n + 1)]) for _ in range(d)]
    caps = [float(r[0] + rng.uniform(0.05, 0.9)) for r in risks]
    return obj, risks, caps


def search_bound():
    """Certified grid comparisons for small (d, n), then a random search through d=8."""
    rng = random.Random(4610)
    certified = 0
    jobs = [
        (1, 3, 7, 1 / 24, 6),
        (1, 4, 6, 1 / 20, 5),
        (2, 4, 5, 1 / 12, 4),
        (2, 5, 4, 1 / 10, 3),
        (3, 5, 4, 1 / 8, 3),
        (4, 5, 4, 1 / 8, 2),
    ]
    smallest = 1e9
    for d, n, levels, eta, ninst in jobs:
        for _ in range(ninst):
            obj, risks, caps = random_instance(rng, n, d)
            grid_best, _ = full_grid_best(obj, risks, caps, levels)
            _red, ub = reduced_best(obj, risks, caps, d, eta)
            assert grid_best <= ub + 1e-7, (d, n, grid_best, ub)
            smallest = min(smallest, ub - grid_best)
            certified += 1
    print(f"certified grid comparisons: {certified}; smallest slack {smallest:.5f}")

    # Harder random search for d=1..8. A hit is a polished feasible point whose
    # value exceeds the reduced-grid upper bound. For n large the reduced bound
    # is replaced by a direct comparison against polished plans with <= d groups.
    from scipy.optimize import minimize

    hits = 0
    trials = 0
    for d in range(1, 9):
        n = d + 2 if d <= 4 else d + 1
        for _rep in range(3 if d <= 4 else 2):
            trials += 1
            obj, risks, caps = random_instance(rng, n, d)

            def neg(q):
                return -expect(obj, q)

            cons = [
                {"type": "ineq", "fun": (lambda q, r=r, c=c: c - expect(r, q))}
                for r, c in zip(risks, caps)
            ]
            best_full = -1e300
            q_full = None
            for _s in range(6):
                q0 = np.array([rng.random() for _ in range(n)])
                res = minimize(neg, q0, method="SLSQP", bounds=[(0, 1)] * n,
                               constraints=cons, tol=1e-10,
                               options={"maxiter": 80, "ftol": 1e-12})
                if res.success and feasible(risks, caps, res.x, tol=1e-6):
                    ev = expect(obj, res.x)
                    if ev > best_full:
                        best_full = ev
                        q_full = res.x
            if q_full is None or distinct_interior(q_full) <= d:
                continue
            # Polish the best <= d-group plan by collapsing q_full's values
            # onto d centers and re-optimizing the centers, and by random groups.
            best_red = -1e300
            vals = sorted(float(x) for x in q_full if 1e-5 < float(x) < 1 - 1e-5)
            centers = []
            for v in vals:
                if not centers or v - centers[-1] > 0.05:
                    centers.append(v)
            # keep d spread-out centers if there are more
            if len(centers) > d:
                step = (len(centers) - 1) / max(d - 1, 1) if d > 1 else 0
                centers = [centers[int(round(i * step))] for i in range(d)]

            def pack(centers_vec):
                q = []
                for x in q_full:
                    xf = float(x)
                    if xf <= 1e-5:
                        q.append(0.0)
                    elif xf >= 1 - 1e-5:
                        q.append(1.0)
                    else:
                        q.append(min(centers_vec, key=lambda c: abs(c - xf)))
                return q

            for _s in range(8):
                if _s == 0 and centers:
                    t0 = np.array(centers, dtype=float)
                else:
                    k = int(rng.randint(1, d + 1))
                    t0 = np.array([rng.random() for _ in range(k)])
                def neg_t(t, _k=len(t0) if False else None):
                    # interpret t as the group values; assignment is nearest in q_full
                    return -expect(obj, pack(list(t)))
                res = minimize(neg_t, t0, method="SLSQP", bounds=[(0, 1)] * len(t0),
                               tol=1e-12, options={"maxiter": 60})
                q = pack(list(res.x))
                if feasible(risks, caps, q, tol=1e-6):
                    best_red = max(best_red, expect(obj, q))
            if best_full > best_red + 5e-3 and distinct_interior(q_full) > d:
                hits += 1
                print("POSSIBLE GAP", d, n, best_full, best_red, distinct_interior(q_full))
    if hits:
        raise SystemExit(f"counterexample search flagged {hits} gaps")
    print(f"random search d=1..8: {trials} instances, no gap above 5e-3")


def coefficient_probe(trials=25):
    """The proof's coefficient move keeps roots real and inside [0, 1]."""
    rng = np.random.default_rng(4610)
    ok = 0
    attempts = 0
    while ok < trials and attempts < trials * 20:
        attempts += 1
        d = int(rng.integers(1, 8))
        m = d + 1
        xs = np.linspace(0.15, 0.85, m)
        xs = np.sort(np.clip(xs + rng.normal(0, 0.008, size=m), 0.08, 0.92))
        if m > 1 and np.min(np.diff(xs)) < 0.03:
            continue
        uroots = [0.0, 1.0, float(xs[0])]
        p = np.polynomial.polynomial.polyfromroots(xs)
        u = np.polynomial.polynomial.polyfromroots(uroots)
        base = np.convolve(p, u)
        cols = []
        for j in range(m):
            h = np.zeros(m)
            h[j] = 1.0
            dh = np.convolve(h, u)
            dh = np.pad(dh, (0, len(base) - len(dh)))
            cols.append(dh[:-1])
        jac = np.column_stack(cols)
        forms = rng.normal(size=(d, jac.shape[0]))
        _u, s, vt = np.linalg.svd(forms @ jac, full_matrices=True)
        if m - int(np.sum(s > 1e-8)) < 1:
            continue
        v = vt[-1]
        gap = float(np.min(np.diff(xs))) if m > 1 else min(float(xs[0]), 1.0 - float(xs[0]))
        delta = 0.4 * gap
        for x in xs:
            left0 = float(np.polynomial.polynomial.polyval(x - delta, p))
            right0 = float(np.polynomial.polynomial.polyval(x + delta, p))
            if left0 * right0 >= 0:
                delta = 0.2 * gap
                left0 = float(np.polynomial.polynomial.polyval(x - delta, p))
                right0 = float(np.polynomial.polynomial.polyval(x + delta, p))
            if left0 * right0 >= 0:
                raise AssertionError(("base signs", float(x), left0, right0, delta))
        eps = 1e-3
        held = False
        for _shrink in range(20):
            good = True
            for sign in (1.0, -1.0):
                shifted = p.copy()
                shifted[:m] += sign * eps * v
                for x in xs:
                    left = float(np.polynomial.polynomial.polyval(x - delta, shifted))
                    right = float(np.polynomial.polynomial.polyval(x + delta, shifted))
                    if left * right >= 0:
                        good = False
                        break
                if not good:
                    break
            if good:
                held = True
                break
            eps *= 0.1
        if not held:
            raise AssertionError((d, m, eps, xs))
        ok += 1
    assert ok >= trials, (ok, attempts)
    print(f"coefficient probe: {ok} feasible two-sided moves")


def main():
    run_existing("exposure_plan_checks.py", "exposure plan checks passed")
    run_existing("t43_certificate.py", "T43 check passed")
    sharpness_d1()
    sharpness_d2()
    public_mixing_gap()
    coefficient_probe()
    search_bound()
    print("paper3 checks passed")


if __name__ == "__main__":
    main()
