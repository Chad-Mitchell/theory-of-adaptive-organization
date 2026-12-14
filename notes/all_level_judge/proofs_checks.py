#!/usr/bin/env python3
"""Exact checks for notes/all_level_judge/PROOFS.md.

Fractions for every rational identity. The block marked NUMERICAL uses
floats for the transcendental band and is not a proof.
Run from the repository root:

    python3 -B notes/all_level_judge/proofs_checks.py
"""

from fractions import Fraction as F
import math


def assert_eq(got, want, label):
    if got != want:
        raise AssertionError("%s: got %s, want %s" % (label, got, want))


def risk(s, p):
    return s * p / (1 - s * (1 - p))


def check_theorem_a():
    # Price 0. Two minimizers, risks 0 and 1/4, cap 1/2. Both attain cost 0.
    eps = F(1, 2)
    rows = [(F(0), F(0)), (F(0), F(1, 4))]
    U = max(r for _, r in rows)
    assert_eq(U, F(1, 4), "U at price 0")
    assert U <= eps
    assert all(J == 0 and r <= eps for J, r in rows)

    # One block, price 1, safe (1,0), cheap (0,1), cap 1/2.
    # Least risk costs 1. Weight 1/2 costs 1/2 = C - λ ε.
    C, lam = F(1), F(1)
    assert_eq(C - lam * eps, F(1, 2), "value at the mix")
    assert_eq(F(1, 2) * F(1) + F(1, 2) * F(0), F(1, 2), "mix cost")
    assert_eq(F(1, 2) * F(0) + F(1, 2) * F(1), eps, "mix risk")
    assert F(1) > F(1, 2)

    # Two blocks. safe (1,0), cheap (0, 1/2), price 2. Target risk 3/4.
    # One block at risk 1/2, the other mixed halfway from 0 to 1/2.
    C2, lam2 = F(2), F(2)
    target = F(3, 4)
    r = F(1, 2) + F(1, 2) * F(1, 2)
    J = F(0) + (F(1, 2) * F(1) + F(1, 2) * F(0))
    assert_eq(r, target, "one-block mix risk")
    assert_eq(J, F(1, 2), "one-block mix cost")
    assert_eq(C2 - lam2 * target, J, "dual matches the one-block mix")


def check_shared_coin():
    # CE2a. Private coins with uv >= 1/2 have charge squared at least 2.
    u = v = F(3, 4)
    assert u * v >= F(1, 2)
    assert (u + v) ** 2 >= 4 * u * v >= 2
    assert F(1) < 2
    # Public coin, weight 1/2, charge 1, risk 1/2.
    assert_eq(F(1, 2) * F(2) + F(1, 2) * F(0), F(1), "public charge")
    assert_eq(F(1, 2) * F(0) + F(1, 2) * F(1), F(1, 2), "public risk")

    # CE2c. CS is a product at (1, 1/2). Crossed pairing risk 3/4.
    # Failures: A cheap 1/2, B cheap sure.
    def union(fail_a, fail_b):
        return 1 - (1 - fail_a) * (1 - fail_b)

    r_ss = union(F(0), F(0))
    r_cs = union(F(1, 2), F(0))
    r_sc = union(F(0), F(1))
    r_cc = union(F(1, 2), F(1))
    assert_eq(r_cs, F(1, 2), "CS risk")
    assert_eq((r_ss + r_cc) / 2, F(1, 2), "matched pairing")
    assert_eq((r_sc + r_cs) / 2, F(3, 4), "crossed pairing")
    # Raised safe cost. Own-failure price 3 selects cheap A and safe B.
    lam = F(3)
    assert F(0) + lam * F(1, 2) < F(2) + lam * F(0)
    assert F(1) + lam * F(0) < F(0) + lam * F(1)

    # Two-row weight. Rows (2, 0) and (0, 1), cap 1/2.
    w = (F(1, 2) - F(0)) / (F(1) - F(0))
    assert_eq(w, F(1, 2), "edge weight")
    assert_eq((1 - w) * F(2) + w * F(0), F(1), "edge charge")


def check_hyperbolic_point():
    # e^b = 2. Exact values of cosh, sinh, sech, tanh(b/2).
    cosh_b, sinh_b = F(5, 4), F(3, 4)
    assert_eq(cosh_b ** 2 - sinh_b ** 2, F(1), "cosh^2 - sinh^2")
    assert_eq(1 / cosh_b, F(4, 5), "sech b")
    assert_eq((cosh_b - 1) / sinh_b, F(1, 3), "tanh(b/2)")
    # Double angle at 2b = log 4.
    cosh_2 = F(17, 8)
    sinh_2 = F(15, 8)
    assert_eq(2 * cosh_b ** 2 - 1, cosh_2, "cosh double angle")
    assert_eq(2 * sinh_b * cosh_b, sinh_2, "sinh double angle")
    # e^{2b} = 4, so cosh(2b) = (4 + 1/4)/2 = 17/8.
    assert_eq((F(4) + F(1, 4)) / 2, cosh_2, "cosh(log 4)")
    assert_eq((F(4) - F(1, 4)) / 2, sinh_2, "sinh(log 4)")


def exp_upper(x, n_terms):
    """Upper bound on exp(x) for x>0: partial sum plus a geometric tail."""
    total = F(0)
    term = F(1)
    for n in range(n_terms):
        total += term
        term *= x / (n + 1)
    # Remainder after n_terms terms (the next term is `term`) is
    # < term / (1 - x/(n_terms+1)), once n_terms+1 > x.
    # `term` at this point is the leading omitted summand.
    assert n_terms + 1 > x
    tail = term / (1 - x / (n_terms + 1))
    return total + tail


def check_positive_width():
    # b = log 2 > 2/3 iff exp(2/3) < 2. Exact series bound.
    upper = exp_upper(F(2, 3), 12)
    assert upper < 2
    # Then b(b - 2/3) > 0, so the normalizing w is positive.
    # Also exp(3/5) < 2, used only as a stricter nearby bound.
    assert exp_upper(F(3, 5), 12) < 2


def check_renewal_risks():
    s = F(4, 5)
    assert_eq(risk(s, F(1, 2)), F(2, 3), "always cheap")
    assert_eq(risk(s, F(1, 4)), F(1, 2), "fresh weight 1/2")
    assert_eq(F(3, 4) * F(2, 3), F(1, 2), "one-time weight 3/4")
    assert_eq(risk(s, F(3, 8)), F(3, 5), "reused weight 3/4")
    # Tie at d=1. Safe scores 1. Cheap scores 1/2 + d/2.
    d = F(1)
    assert_eq(F(1) + d * F(0), F(1, 2) + d * F(1, 2), "tie at d=1")
    # Any raw price strictly above 1 selects safe.
    raw = F(1) + F(1, 100)
    assert F(1) + raw * F(0) < F(1, 2) + raw * F(1, 2)

    def q(eps):
        return eps / (2 * (1 - eps))

    assert_eq(q(F(1, 5)), F(1, 8), "weight at 1/5")
    assert_eq(q(F(1, 2)), F(1, 2), "weight at 1/2")
    assert_eq(q(F(3, 5)), F(3, 4), "weight at 3/5")
    caps = (F(1, 5), F(1, 2), F(3, 5))
    weights = [q(eps) for eps in caps]
    assert len(set(weights)) == 3
    # The general fresh-weight formula at this s reduces to ε/(2(1-ε)).
    for eps in caps:
        p = eps * (1 - s) / (s * (1 - eps))
        assert_eq(2 * p, q(eps), "general weight at %s" % eps)
        assert_eq(risk(s, p), eps, "weight hits the cap")
    # Three singleton acceptable sets need a hitting set of size 3.
    assert len(set(weights)) == len(caps)


def check_generator_algebra():
    # At the checked CL19 point the verification identity is rational.
    # PROOFS cites the same generator for the discounted band; the
    # undiscounted relative cost is the companion check.
    w, sig2, b2, k = F(1), F(1), F(1), F(1, 6)
    for i in range(0, 11):
        x = F(i, 10)
        h2 = 2 * w * (b2 - 3 * x * x) / (3 * sig2)
        gen = w * x * x + (sig2 / 2) * h2
        assert_eq(gen, w * b2 / 3, "undiscounted generator")
    assert_eq(w * (b2 * b2 - b2 * b2 / 2) / (3 * sig2), k, "h(b)=k")


def check_band_numerical():
    # NUMERICAL. Float residual of the discounted ODE at the renewal example.
    # Not a proof. The rational risk identities are check_renewal_risks.
    b = math.log(2.0)
    w = 1.0 / (b * (b - 2.0 / 3.0))
    rho, sig2, z = 1.0, 2.0, 1.0

    def H(x):
        return (w / rho) * (
            x * x + sig2 / rho - 2.0 * b * math.cosh(z * x) / (z * math.sinh(z * b))
        )

    def Hp(x):
        return (w / rho) * (2.0 * x - 2.0 * b * math.sinh(z * x) / math.sinh(z * b))

    def Hpp(x):
        return (w / rho) * (
            2.0 - 2.0 * b * z * math.cosh(z * x) / math.sinh(z * b)
        )

    Fb = (w / rho) * (b * b - (2.0 * b / z) * math.tanh(z * b / 2.0))
    if abs(Fb - 1.0) > 1e-12:
        raise AssertionError("float F(b) residual %s" % (Fb - 1.0))
    if abs(H(b) - H(0.0) - 1.0) > 1e-12:
        raise AssertionError("float H(b)-H(0)")
    if abs(Hp(b)) > 1e-12:
        raise AssertionError("float smooth fit")
    if not Hpp(b) < 0:
        raise AssertionError("float H''(b) should be negative")
    if not all(H(b * i / 40) <= H(b * (i + 1) / 40) + 1e-12 for i in range(40)):
        raise AssertionError("float H should increase")
    for i in range(0, 30):
        x = b * i / 40.0
        residual = w * x * x + (sig2 / 2.0) * Hpp(x) - rho * H(x)
        if abs(residual) > 1e-9:
            raise AssertionError("float ODE residual %s" % residual)
    if not H(0.0) > 0:
        raise AssertionError("float H(0)")
    # Raw λ = 1+H(0) scores safe strictly below cheap.
    raw = 1.0 + H(0.0)
    if not (1.0 < 0.5 + 0.5 * raw):
        raise AssertionError("float raw price should select safe")


def check_coverage_numerical():
    # NUMERICAL. Float sweep. Confirms the monotone picture; the proof is analytic.
    def sweep(menu, w, rho, sig2, d_lo, d_hi, n):
        z = math.sqrt(2.0 * rho / sig2)

        def Fb(bb):
            return (w / rho) * (bb * bb - (2.0 * bb / z) * math.tanh(z * bb / 2.0))

        def H0(bb):
            return (w / rho) * (sig2 / rho - 2.0 * bb / (z * math.sinh(z * bb)))

        def invert(K):
            lo, hi = 1e-8, 80.0
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if Fb(mid) < K:
                    lo = mid
                else:
                    hi = mid
            return 0.5 * (lo + hi)

        rows = []
        for i in range(n):
            d = d_lo + (d_hi - d_lo) * i / (n - 1)
            K = min(k + d * p for k, p in menu)
            if K <= 1e-8:
                continue
            bb = invert(K)
            lam = d + H0(bb)
            # Lowest minimizing conditional failure at this d.
            best = min(k + d * p for k, p in menu)
            p_star = min(p for k, p in menu if abs(k + d * p - best) <= 1e-9)
            s = 1.0 / math.cosh(z * bb)
            denom = 1.0 - s * (1.0 - p_star)
            R = s * p_star / denom
            rows.append((lam, R))
        feas = [(lam, R) for lam, R in rows if lam >= -1e-8]
        return feas

    b = math.log(2.0)
    w = 1.0 / (b * (b - 2.0 / 3.0))
    example = sweep([(1.0, 0.0), (0.5, 0.5)], w, 1.0, 2.0, -0.99, 3.0, 400)
    risks = [R for _, R in example]
    if not risks[0] > 0.9:
        raise AssertionError("float example should open near risk 1, got %s" % risks[0])
    if not risks[-1] == 0.0:
        raise AssertionError("float safe reset should reach risk 0")
    if not all(risks[i] + 1e-8 >= risks[i + 1] for i in range(len(risks) - 1)):
        raise AssertionError("float example risk should not rise")

    risky = sweep([(1.0, 1.0)], 1.0, 1.0, 1.0, -0.5, 30.0, 500)
    rrisk = [R for _, R in risky]
    if not rrisk[-1] < 0.01:
        raise AssertionError("float risky menu should drive risk near 0, got %s" % rrisk[-1])
    if not rrisk[-1] > 0.0:
        raise AssertionError("float risky menu should stay positive at finite price")
    if not all(rrisk[i] + 1e-8 >= rrisk[i + 1] for i in range(len(rrisk) - 1)):
        raise AssertionError("float risky risk should not rise")
    return risks[0], rrisk[-1]


def solve_linear(rows):
    """rows are augmented [a_i0, ..., a_i,n-1, rhs]. Returns the solution."""
    n = len(rows)
    M = [row[:] for row in rows]
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if M[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            raise AssertionError("singular schedule system")
        M[col], M[pivot] = M[pivot], M[col]
        scale = M[col][col]
        for c in range(col, n + 1):
            M[col][c] /= scale
        for r in range(n):
            if r == col or M[r][col] == 0:
                continue
            factor = M[r][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    return [M[i][n] for i in range(n)]


def periodic_risk(seq, s):
    length = len(seq)
    rows = []
    for i, p in enumerate(seq):
        row = [F(0) for _ in range(length + 1)]
        row[i] = F(1)
        row[(i + 1) % length] -= s * (1 - p)
        row[length] = s * p
        rows.append(row)
    return solve_linear(rows)[0]


def check_tie_mixtures_and_bridge():
    s = F(4, 5)

    def lifetime(p):
        return s * p / (1 - s * (1 - p))

    # At the safe/cheap tie, fresh mixtures span p in [0, 1/2] and R rises to 2/3.
    previous = F(-1)
    for i in range(0, 17):
        p = F(i, 32)
        got = lifetime(p)
        if not got >= previous:
            raise AssertionError("mixture risk fell")
        previous = got
    assert_eq(lifetime(F(0)), F(0), "p=0 risk")
    assert_eq(lifetime(F(1, 2)), F(2, 3), "p=1/2 risk")
    # Every cap in (0, 2/3] is a mixture risk: the map is continuous on a grid
    # and the endpoints are 0 and 2/3, so a cap between two grid values is bracketed.
    for i in range(0, 16):
        lo = lifetime(F(i, 32))
        hi = lifetime(F(i + 1, 32))
        assert lo <= hi

    # Chain faces at supporting prices 2, 3, 4.
    actions = [(F(0), F(1)), (F(1), F(1, 2)), (F(3), F(0))]

    def face(lam):
        scores = [J + lam * r for J, r in actions]
        best = min(scores)
        return sorted(r for (J, r), sc in zip(actions, scores) if sc == best)

    assert face(F(2)) == [F(1, 2), F(1)]
    assert face(F(3)) == [F(1, 2)]
    assert face(F(4)) == [F(0), F(1, 2)]
    assert face(F(5, 2)) == [F(1, 2)]
    assert face(F(7, 2)) == [F(1, 2)]

    # Alternating both-safe (p=0) and both-cheap (p=1/2).
    r_alt = periodic_risk([F(0), F(1, 2)], s)
    assert_eq(r_alt, F(8, 17), "alternating risk")
    n_alt = s * (1 - r_alt) / (1 - s)
    assert_eq(n_alt, F(36, 17), "alternating attempt count")

    # One block safe, the other cheap with probability 8/9: p=(8/9)*(1/4)=2/9.
    p_fresh = F(8, 9) * F(1, 4)
    assert_eq(p_fresh, F(2, 9), "fresh conditional failure")
    assert_eq(lifetime(p_fresh), F(8, 17), "fresh risk")
    k_fresh = F(1, 2) + F(8, 9) * F(1, 4) + F(1, 9) * F(1, 2)
    assert_eq(k_fresh, F(7, 9), "fresh reset charge per attempt")
    charge = s * k_fresh / (1 - s * (1 - p_fresh))
    assert_eq(charge, F(28, 17), "expected reset charge")
    # Same charge from C n - d R with C=d=1.
    assert_eq(F(1) * n_alt - F(1) * r_alt, F(28, 17), "charge from risk")

    # All periodic schedules of length 1 through 5 on the four tied joint actions.
    opts = []
    for a in (F(0), F(1, 4)):
        for b in (F(0), F(1, 4)):
            opts.append(a + b)
    count = 0
    from itertools import product
    for length in range(1, 6):
        for seq in product(opts, repeat=length):
            got = periodic_risk(seq, s)
            if got < 0 or got > F(2, 3):
                raise AssertionError("schedule risk %s" % got)
            count += 1
    assert_eq(count, 1364, "schedule count")

    # Level-by-level chain. Price 3: grandchild minimum 5/2, parent adds 1/4,
    # root adds sibling 1/5, total 59/20, minus 3*(1/2) is 29/20.
    # Price 4, safest tie, cost 69/20.
    phi_g = F(1) + F(3) * F(1, 2)
    assert_eq(phi_g, F(5, 2), "grandchild minimum")
    phi_r = phi_g + F(1, 4) + F(1, 5)
    assert_eq(phi_r, F(59, 20), "root priced sum")
    assert_eq(phi_r - F(3) * F(1, 2), F(29, 20), "value at price 3")
    assert_eq(F(3) + F(1, 4) + F(1, 5), F(69, 20), "safest tie at price 4")


def check_between_ties_numerical():
    """NUMERICAL float. On the example menu the zero-price root sits below the
    tie, with p fixed at 1/2 and lifetime risk above 2/3. Widening the band
    brings that risk down to 2/3; mixtures at the tie fill [0, 2/3]."""
    b_star = math.log(2.0)
    w = 1.0 / (b_star * (b_star - 2.0 / 3.0))
    rho, sig2, z = 1.0, 2.0, 1.0

    def band_of(K):
        lo, hi = 1e-8, 20.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            Fb = (w / rho) * (mid * mid - (2.0 * mid / z) * math.tanh(z * mid / 2.0))
            if Fb < K:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    def H0(bb):
        return (w / rho) * (sig2 / rho - 2.0 * bb / (z * math.sinh(z * bb)))

    def life(bb, p):
        s = 1.0 / math.cosh(bb)
        return s * p / (1.0 - s * (1.0 - p))

    lo, hi = -0.99, 0.99
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lam = mid + H0(band_of(0.5 * (1.0 + mid)))
        if lam < 0.0:
            lo = mid
        else:
            hi = mid
    d0 = 0.5 * (lo + hi)
    if not d0 < 1.0:
        raise AssertionError("float d0 should sit below the tie, got %s" % d0)
    b0 = band_of(0.5 * (1.0 + d0))
    b_tie = band_of(1.0)
    if not b0 < b_tie - 1e-4:
        raise AssertionError("float band at d0 should be narrower than the tie")
    R0 = life(b0, 0.5)
    if not R0 > 2.0 / 3.0 + 1e-3:
        raise AssertionError("float R0 should exceed 2/3, got %s" % R0)
    previous = R0
    for i in range(1, 21):
        d = d0 + (1.0 - d0) * i / 20.0
        rr = life(band_of(0.5 * (1.0 + min(d, 1.0 - 1e-6))), 0.5)
        if rr > previous + 1e-7:
            raise AssertionError("float risk rose on the fixed-p path")
        previous = rr
    if abs(previous - 2.0 / 3.0) > 1e-3:
        raise AssertionError("float path should approach 2/3, got %s" % previous)
    return d0, R0


def main():
    check_theorem_a()
    check_shared_coin()
    check_hyperbolic_point()
    check_positive_width()
    check_renewal_risks()
    check_generator_algebra()
    check_tie_mixtures_and_bridge()
    check_band_numerical()
    open_risk, tail_risk = check_coverage_numerical()
    d0, R0 = check_between_ties_numerical()
    print("proofs_checks: 10 blocks passed")
    print("tie-break: price 0 allows both risks; one block mixes to 3/4")
    print("shared coin: private square >= 2; product CS optimal; crossed risk 3/4")
    print("renewal: sech=4/5; risks 2/3, 1/2, 1/2, 3/5; weights 1/8, 1/2, 3/4")
    print("exp(2/3) upper bound is below 2, so the example weight w is positive")
    print(
        "NUMERICAL float: example opens near risk %.4f and the risky-only tail is %.4e"
        % (open_risk, tail_risk)
    )
    print("NUMERICAL float: zero-price root d0=%.4f has risk %.4f above 2/3" % (d0, R0))


if __name__ == "__main__":
    main()
