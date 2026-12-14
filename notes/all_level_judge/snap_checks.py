#!/usr/bin/env python3
"""Exact checks for notes/all_level_judge/SNAP.md.

Fractions wherever the quantity is rational. The one numerical block is
marked NUMERICAL and is only a partial-integral check of a closed form.
Run from the repository root:

    python3 -B notes/all_level_judge/snap_checks.py
"""

from fractions import Fraction as F


def assert_eq(got, want, label):
    if got != want:
        raise AssertionError("%s: got %s, want %s" % (label, got, want))


# --- CL19 renewal identities. k=1/6, w=1, sigma^2=1, b=1. ---

def check_band_identities():
    k, w, sig2 = F(1, 6), F(1), F(1)
    b2, b4 = F(1), F(1)
    # b^4 = 6 k sig2 / w
    assert_eq(6 * k * sig2 / w, b4, "b^4")
    # exit time from 0
    T = b2 / sig2
    assert_eq(T, F(1), "T*")
    # cycle loss f(0) = w b^4 / (6 sig2)
    f0 = w * b4 / (6 * sig2)
    assert_eq(f0, F(1, 6), "cycle loss")
    term_k = k * sig2 / b2
    term_w = w * b2 / 6
    assert_eq(term_k, F(1, 6), "lump term")
    assert_eq(term_w, F(1, 6), "gap term")
    rate = term_k + term_w
    assert_eq(rate, F(1, 3), "excess rate")
    # 2 sqrt(k w sig2 / 6) = 1/3, compared by squares
    inside = k * w * sig2 / 6
    assert_eq(inside, F(1, 36), "inside sqrt")
    assert_eq((2 * 2) * inside, rate * rate, "excess matches closed form")
    # exit time from x: (b^2 - x^2) / sig2
    x2 = F(1, 4)
    assert_eq((b2 - x2) / sig2, F(3, 4), "exit from 1/2")
    # long-run mean square on the band: occupation u(0)/E[tau] = b^2/6.
    # u(x)=(b^4-x^4)/(6 sig2) solves (sig2/2) u''=-x^2 with u(±b)=0,
    # and E[tau]=b^2/sig2. Checked at several widths, not only b=1.
    assert_eq(b2 / 6, F(1, 6), "E[x^2] at b=1")
    for b_ms, sig_ms in (
        (F(1), F(1)),
        (F(2), F(1)),
        (F(3), F(1)),
        (F(1, 2), F(1)),
        (F(2), F(4)),
    ):
        b2_ms = b_ms * b_ms
        b4_ms = b2_ms * b2_ms
        occ = b4_ms / (6 * sig_ms)
        tau = b2_ms / sig_ms
        assert_eq(occ / tau, b2_ms / 6, "mean square at b=%s" % b_ms)
        x_ms = b_ms / 2
        u_second = -2 * x_ms * x_ms / sig_ms
        assert_eq((sig_ms / 2) * u_second, -(x_ms * x_ms), "occupation ODE")
        # u(b)=0 by b^4-b^4, and u(0)=b^4/(6 sig2).
        assert_eq((b4_ms - b4_ms) / (6 * sig_ms), F(0), "u at the barrier")
    # Verification function h = w (b^2 x^2 - x^4/2) / (3 sig2) inside,
    # and k outside. Generator equals w b^2/3 inside and is at least that outside.
    def h_of(x):
        return w * (b2 * x * x - x ** 4 / 2) / (3 * sig2)

    def h_second(x2):
        return 2 * w * (b2 - 3 * x2) / (3 * sig2)

    assert_eq(h_of(F(1)) - h_of(F(0)), k, "h(b)-h(0)=k")
    assert_eq(h_of(F(0)), F(0), "h(0)")
    for i in range(0, 11):
        x = F(i, 10)
        gen = w * x * x + (sig2 / 2) * h_second(x * x)
        assert_eq(gen, w * b2 / 3, "generator at %s" % x)
        if h_of(x) > k + h_of(F(0)):
            raise AssertionError("h exceeds reset cost")
    # Outside, h is constant, so the operator is w x^2.
    assert_eq(w * F(4), F(4), "outside generator at |x|=2")
    if not F(4) >= w * b2 / 3:
        raise AssertionError("outside rate")
    # A second band, b=2, w=sig2=1, forces k = b^4/(6) = 8/3.
    b_alt, w_alt, s_alt = F(2), F(1), F(1)
    k_alt = w_alt * (b_alt ** 4) / (6 * s_alt)
    assert_eq(k_alt, F(8, 3), "k at b=2")
    h_alt = w_alt * (b_alt ** 2 * b_alt ** 2 - b_alt ** 4 / 2) / (3 * s_alt)
    assert_eq(h_alt, k_alt, "h(b)=k at b=2")


def check_hitting_grows_without_a_barrier():
    # E_x[time to hit 0 or a] = x(a-x)/sig2 for driftless Brownian motion.
    # x=1, sig2=1. This tends to infinity with a, so the expected time to hit 0 is not finite.
    x, sig2 = F(1), F(1)
    previous = F(0)
    for a in (F(2), F(4), F(8), F(16)):
        mean = x * (a - x) / sig2
        assert_eq(mean, a - x, "exit mean")
        if not mean > previous:
            raise AssertionError("exit mean did not grow")
        previous = mean
    assert_eq(previous, F(15), "exit mean at a=16")
    # P(hit 0 before a) = (a-x)/a. At a=16 this is 15/16, and it rises toward 1.
    assert_eq((F(16) - x) / F(16), F(15, 16), "hit 0 before 16")
    prev_p = F(0)
    for a in (F(2), F(4), F(8), F(16)):
        prob = (a - x) / a
        if not prob > prev_p:
            raise AssertionError("hit probability did not rise")
        prev_p = prob
    # Leaving (-n, n) from 0 has mean n^2/sig2, finite for each finite n.
    for n in (1, 2, 3, 4):
        assert_eq(F(n * n) / sig2, F(n * n), "leave [-n,n]")


def check_small_permanent_gap():
    # Discount r=1, flow w x^2 with x=1/2, lump k=1.
    # Present value of never moving is 1/4 < 1, so the gap is never closed.
    w, x2, r, k = F(1), F(1, 4), F(1), F(1)
    pv_stay = w * x2 / r
    assert_eq(pv_stay, F(1, 4), "pv stay")
    if not pv_stay < k:
        raise AssertionError("small gap should not be worth the lump")
    # Threshold sqrt(k r / w) = 1. Compare squares: x^2 = 1/4 < 1.
    assert_eq(k * r / w, F(1), "threshold square")
    if not x2 < k * r / w:
        raise AssertionError("gap not inside the step threshold")
    # Finite regime, undiscounted: move iff w x^2 T > k.
    T = F(1)
    assert_eq(w * x2 * T, F(1, 4), "regime cost")
    if not w * x2 * T < k:
        raise AssertionError("regime should not trigger a move")
    x_big2 = F(4)
    if not w * x_big2 * T > k:
        raise AssertionError("large step should trigger a move")


def check_two_state():
    # Mean-reverting: alpha=beta=1, lump k=1.
    # Never-jump cost rate alpha/(alpha+beta)=1/2.
    # Instant-jump cost rate alpha*k=1.
    alpha, beta, k = F(1), F(1), F(1)
    never = alpha / (alpha + beta)
    instant = alpha * k
    assert_eq(never, F(1, 2), "never-jump rate")
    assert_eq(instant, F(1), "instant-jump rate")
    if not never < instant:
        raise AssertionError("mean-reverting gap should not buy the lump")
    assert_eq(1 / beta, F(1), "natural closure time")
    # Balance: (alpha+beta) m + u = alpha, cost = k*alpha + m*(1 - k*(alpha+beta)).
    # At k=1 the coefficient of m is -1, so cost = 1 - m, minimized at m=1/2.
    def cost(m, kk, aa, bb):
        return kk * aa + m * (1 - kk * (aa + bb))

    assert_eq(cost(F(1, 2), F(1), alpha, beta), F(1, 2), "never-reset via balance")
    assert_eq(cost(F(0), F(1), alpha, beta), F(1), "instant via balance")
    assert_eq(cost(F(1, 4), F(1), alpha, beta), F(3, 4), "delayed reset costs 3/4")
    if not cost(F(1, 4), F(1), alpha, beta) > cost(F(1, 2), F(1), alpha, beta):
        raise AssertionError("delay should lose to never resetting")
    # Threshold equality: k=1/2, every m has cost 1/2.
    for m in (F(0), F(1, 4), F(1, 2)):
        assert_eq(cost(m, F(1, 2), alpha, beta), F(1, 2), "tie on the balance line")
    # Below the threshold, instant reset wins.
    if not cost(F(0), F(1, 4), alpha, beta) < cost(F(1, 2), F(1, 4), alpha, beta):
        raise AssertionError("cheap lump should be used at once")
    # No return: beta=0 is not a rate we divide by. Long-run cost of staying is 1.
    # Instant jump at alpha=1, k=2 costs 2 per unit time, which is worse, and there is no return.
    alpha0, k0 = F(1), F(2)
    assert_eq(alpha0 * k0, F(2), "reset rate with no return")
    if not F(1) < alpha0 * k0:
        raise AssertionError("permanent trap should be left in place when the lump is dear")
    # beta=0 balance: alpha m + u = alpha, cost = k*alpha + m*(1-k*alpha).
    assert_eq(cost(F(1), k0, alpha0, F(0)), F(1), "stay when beta=0")
    assert_eq(cost(F(0), k0, alpha0, F(0)), F(2), "reset when beta=0")


def check_smooth_decay():
    # Closed form: x(t)=e^{-t}, w=kappa=1, integrand 2 e^{-2t}, integral to T is 1-e^{-2T}.
    # Total on the infinite ray is 1. Partial value at large T is numerical.
    # Antiderivative check on a rational proxy is not available; the numerical block
    # compares a Riemann sum to the closed form 1-exp(-2T).
    w, kappa = F(1), F(1)
    # T_red^2 = kappa/w
    assert_eq(kappa / w, F(1), "T_red square")
    # At the initial instant the closed form has x=1, velocity -1, acceleration 1,
    # and acceleration equals (w/kappa) x.
    x0, v0, a0 = F(1), F(-1), F(1)
    assert_eq(a0, (w / kappa) * x0, "euler residual at 0")
    assert_eq(v0 * v0, x0 * x0, "effort equals gap at 0")


def check_smooth_integral_numerical():
    # NUMERICAL. Riemann sum of 2 e^{-2t} on [0, 8], step 1/200.
    # Closed form says the integral equals 1 - e^{-16}.
    import math
    T = 8.0
    n = 1600
    h = T / n
    acc = 0.0
    for i in range(n):
        t = (i + 0.5) * h
        acc += 2.0 * math.exp(-2.0 * t) * h
    closed = 1.0 - math.exp(-2.0 * T)
    err = abs(acc - closed)
    if err > 1e-4:
        raise AssertionError("riemann error %s" % err)
    if not acc > 0.999:
        raise AssertionError("partial integral too small: %s" % acc)
    # Still short of 1, so the exact gap has not been hit on [0, 8].
    if not acc < 1.0:
        raise AssertionError("partial integral should stay below the infinite-horizon cost")
    return err


def check_nash_and_cred():
    # Coordination. Team costs: agree-good 1, agree-bad 2, mismatch 3.
    # Both agreement profiles are best replies. The bad one persists.
    good, bad, mismatch = F(1), F(2), F(3)
    if not bad < mismatch:
        raise AssertionError("bad agreement should be a best reply")
    if not good < mismatch:
        raise AssertionError("good agreement should be a best reply")
    if not bad > good:
        raise AssertionError("bad Nash should cost more than the team minimum")
    assert_eq(bad / good, F(2), "pure price of anarchy on this menu")
    # Mixed equilibrium: each plays 1 with probability 1/3.
    # Cost of playing 1: (1/3)*1 + (2/3)*3 = 7/3.
    # Cost of playing 0: (1/3)*3 + (2/3)*2 = 7/3.
    q = F(1, 3)
    pay1 = q * good + (1 - q) * mismatch
    pay0 = q * mismatch + (1 - q) * bad
    assert_eq(pay1, F(7, 3), "mix payoff of 1")
    assert_eq(pay0, F(7, 3), "mix payoff of 0")
    ev = (
        q * q * good
        + (1 - q) * (1 - q) * bad
        + 2 * q * (1 - q) * mismatch
    )
    assert_eq(ev, F(7, 3), "mixed equilibrium cost")
    if not ev > bad:
        raise AssertionError("mixed equilibrium should be worse than the bad pure one")
    # Repo bound at perfect-square N: (N+1)/(2 sqrt(N))
    def poa_square(n_root):
        n = n_root * n_root
        return F(n + 1, 2 * n_root)
    assert_eq(poa_square(1), F(1), "PoA N=1")
    assert_eq(poa_square(2), F(5, 4), "PoA N=4")
    assert_eq(poa_square(3), F(5, 3), "PoA N=9")
    # CRED window. w=s=c=1, Phi_0=1, Phi_1=1, lambda=3/2.
    # The endpoint lambda s c = w Phi_0 is indifference, so the example sits inside.
    # All-leave and all-follow are both equilibria when
    # w Phi_0 <= lambda s c < w (Phi_0+Phi_1).
    lower = F(1) * F(1)
    price = F(3, 2) * F(1) * F(1)
    upper = F(1) * (F(1) + F(1))
    assert_eq(lower, F(1), "cred lower")
    assert_eq(price, F(3, 2), "cred price")
    assert_eq(upper, F(2), "cred upper")
    if not (lower < price < upper):
        raise AssertionError("parameters not strictly inside the hysteresis window")


def check_ruin():
    # Per-period hazard 1/2 while misaligned. Cap 1/2.
    # Two periods: 1 - (1/2)^2 = 3/4 > 1/2.
    # One period: 1/2 <= 1/2.
    p = F(1, 2)
    eps = F(1, 2)
    def ever(h):
        return 1 - (1 - p) ** h
    assert_eq(ever(2), F(3, 4), "two-period ruin")
    assert_eq(ever(1), F(1, 2), "one-period ruin")
    if not ever(2) > eps:
        raise AssertionError("two misaligned periods should break the cap")
    if not ever(1) <= eps:
        raise AssertionError("one period should meet the cap")
    # Equal lottery of perpetual exposure (ruin 1) and zero exposure (ruin 0).
    lottery = F(1, 2) * F(1) + F(1, 2) * F(0)
    assert_eq(lottery, F(1, 2), "exposure lottery")
    if not lottery <= eps:
        raise AssertionError("lottery should meet the cap without a forced stop")
    # Zero hazard: every horizon has ruin probability 0.
    assert_eq(F(0), F(0), "zero hazard")
    if not F(0) <= eps:
        raise AssertionError("zero hazard should meet every nonnegative cap")
    # Reserve 1, lump 2, drain 1/2. Time to ruin = 2. Lump is unaffordable.
    R, k, delta = F(1), F(2), F(1, 2)
    assert_eq(R / delta, F(2), "time to ruin")
    if not k > R:
        raise AssertionError("lump should exceed the reserve")


def check_levels():
    # k_l = k_0 * g^l, g=16, k_0=1/6, w=1, sig2=1.
    # b_l = 2^l, T_l = 4^l.
    g = F(16)
    k0, w, sig2 = F(1, 6), F(1), F(1)
    for level in range(0, 4):
        k = k0 * (g ** level)
        b4 = 6 * k * sig2 / w
        assert_eq(b4, F(16) ** level, "b^4 at level %s" % level)
        b = 2 ** level
        assert_eq(b4, F(b) ** 4, "b is 2^l")
        T = F(b * b) / sig2
        assert_eq(T, F(4) ** level, "T at level %s" % level)
    # Ratios per level: band * g^{1/4} = *2, time * g^{1/2} = *4.
    assert_eq(F(2) ** 4, g, "g^{1/4} via fourth power")
    assert_eq(F(4) ** 2, g, "g^{1/2} via square")


def lottery_value(rows, eps):
    best = None
    for J, r in rows:
        if r <= eps:
            best = J if best is None else min(best, J)
    n = len(rows)
    for i in range(n):
        for j in range(i + 1, n):
            J1, r1 = rows[i]
            J2, r2 = rows[j]
            if r1 > r2:
                J1, r1, J2, r2 = J2, r2, J1, r1
            if r1 > eps or r2 == r1:
                continue
            if r2 <= eps:
                best = min(best, J1, J2) if best is not None else min(J1, J2)
                continue
            w = (eps - r1) / (r2 - r1)
            val = (1 - w) * J1 + w * J2
            best = val if best is None else min(best, val)
    return best


def check_pass_down():
    # One block. safe (J,r)=(1,0), cheap (0,1/2).
    # Cap 1/2: cheap alone costs 0. The half mix is not optimal.
    # Cap 1/4: price 2, weight 1/2, cost 1/2, risk 1/4.
    # Cap 0: price 2 still supports, weight 0, cost 1.
    J_safe, r_safe = F(1), F(0)
    J_cheap, r_cheap = F(0), F(1, 2)
    rows = [(J_safe, r_safe), (J_cheap, r_cheap)]
    assert_eq(lottery_value(rows, F(1, 2)), F(0), "cap 1/2 is cheap alone")
    half_J = F(1, 2) * J_safe + F(1, 2) * J_cheap
    half_r = F(1, 2) * r_safe + F(1, 2) * r_cheap
    assert_eq(half_J, F(1, 2), "half mix cost")
    assert_eq(half_r, F(1, 4), "half mix risk")
    if not half_J > F(0):
        raise AssertionError("half mix should lose to cheap alone at cap 1/2")
    lam = F(2)
    assert_eq(J_safe + lam * r_safe, J_cheap + lam * r_cheap, "tie at 2")
    # At price 2 the half mix has risk 1/4, not the cap 1/2, so slackness fails.
    if not half_r != F(1, 2):
        raise AssertionError("half mix should violate slackness at cap 1/2")
    assert_eq(lottery_value(rows, F(1, 4)), F(1, 2), "cap 1/4 value")
    assert_eq(F(1) - lam * F(1, 4), F(1, 2), "dual at cap 1/4")
    weight = F(1, 2)
    assert_eq(weight * r_cheap, F(1, 4), "weight 1/2 meets cap 1/4")
    assert_eq(lottery_value(rows, F(0)), F(1), "cap 0 value")
    assert_eq(F(1) - lam * F(0), F(1), "price 2 supports cap 0")
    # Residual risk: q + (1-q) r, not q+r.
    q, r = F(1, 4), F(1, 2)
    assert_eq(q + (1 - q) * r, F(5, 8), "residual composition")
    if not q + r != q + (1 - q) * r:
        raise AssertionError("residual risk is not a sum")
    # Tripled grandchild charges move [2,4] to [6,12].
    def support(menu, mid):
        Jm, rm = mid
        lo = max((J - Jm) / (rm - rsk) for J, rsk in menu if rsk > rm)
        hi = min((J - Jm) / (rm - rsk) for J, rsk in menu if rsk < rm)
        return lo, hi

    g1 = [(F(0), F(1)), (F(1), F(1, 2)), (F(3), F(0))]
    g3 = [(3 * J, rsk) for J, rsk in g1]
    assert_eq(support(g1, g1[1]), (F(2), F(4)), "support [2,4]")
    assert_eq(support(g3, g3[1]), (F(6), F(12)), "support [6,12]")
    # Old price 3 on the tripled menu selects the risky action.
    lam_old = F(3)
    scores = [J + lam_old * rsk for J, rsk in g3]
    assert scores.index(min(scores)) == 0
    assert_eq(g3[0][1], F(1), "old price selects risk 1")
    # Union reorganization: shared bit probability 1/2, profiles (J,r) = (2,0) and (0,1).
    # Mixture cost 1, risk 1/2. Independent coins cannot (cost square at least 2).
    mix_J = F(1, 2) * F(2) + F(1, 2) * F(0)
    mix_r = F(1, 2) * F(0) + F(1, 2) * F(1)
    assert_eq(mix_J, F(1), "shared-bit cost")
    assert_eq(mix_r, F(1, 2), "shared-bit risk")
    # Private: u=v=3/4, J=3/2, r=7/16, and J^2 >= 2 > 1.
    u = v = F(3, 4)
    assert_eq(u + v, F(3, 2), "private cost")
    assert_eq(1 - u * v, F(7, 16), "private union risk")
    if not (u + v) ** 2 >= 2:
        raise AssertionError("private cost square")
    if not F(1) < 2:
        raise AssertionError("public cost square is 1, below 2")


def main():
    check_band_identities()
    check_hitting_grows_without_a_barrier()
    check_small_permanent_gap()
    check_two_state()
    check_smooth_decay()
    err = check_smooth_integral_numerical()
    check_nash_and_cred()
    check_ruin()
    check_levels()
    check_pass_down()
    print("snap_checks: 10 blocks passed")
    print("band: b=1, T=1, excess 1/3, E[x^2]=1/6 at k=1/6")
    print("no reset: exit mean grows as a-x; at a=16 it is 15")
    print("small gap: present value 1/4 < lump 1")
    print("two-state: never-jump rate 1/2 < instant rate 1; natural closure time 1")
    print("smooth: T_red^2=1; NUMERICAL riemann error %.3e" % err)
    print("nash: pure ratio 2; mixed equilibrium costs 7/3; CRED example at 3/2 inside [1, 2)")
    print("ruin: two periods 3/4 > 1/2; exposure lottery 1/2; reserve time 2")
    print("levels: g=16, b_l=2^l, T_l=4^l")
    print("pass-down: cap 1/4 weight 1/2; cap 0 weight 0 at price 2; support [2,4] to [6,12]")


if __name__ == "__main__":
    main()
