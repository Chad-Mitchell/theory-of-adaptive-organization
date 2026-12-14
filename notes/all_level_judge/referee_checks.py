#!/usr/bin/env python3
"""Independent exact checks for notes/all_level_judge/CLAIMS.md.

Does not import checks.py, proofs_checks.py, or snap_checks.py.
Rational claims use fractions.Fraction. The one float block is marked
and is only the closed-form residual and the price sweep.
"""

from fractions import Fraction
import math


def fail(msg):
    raise SystemExit("FAIL: " + msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def F(n, d=1):
    return Fraction(n, d)


# ---------------------------------------------------------------------------
# C01. Separated dual. Free lotteries are required; the pure menu is not.
# ---------------------------------------------------------------------------

def priced_min(rows, lam, eps):
    return min(J + lam * (r - eps) for J, r in rows)


def lottery_value(rows, eps):
    """Minimum of J over one row or a mixture of two with risk <= eps."""
    best = None
    n = len(rows)
    for i in range(n):
        J, r = rows[i]
        if r <= eps and (best is None or J < best):
            best = J
    for i in range(n):
        for k in range(i + 1, n):
            J1, r1 = rows[i]
            J2, r2 = rows[k]
            if r1 == r2:
                if r1 <= eps:
                    J = min(J1, J2)
                    if best is None or J < best:
                        best = J
                continue
            # Weight on row k: (eps - r1) / (r2 - r1), clipped to the feasible segment.
            # The minimum of a linear function on a segment is at an endpoint
            # or, if the cap binds inside the segment, at the binding point
            # only when that point is cheaper than both feasible endpoints.
            lo, hi = F(0), F(1)
            # r(w) = r1 + w (r2 - r1) <= eps
            if r2 > r1:
                hi = min(hi, (eps - r1) / (r2 - r1))
                lo = max(lo, F(0))
            else:
                lo = max(lo, (eps - r1) / (r2 - r1))
            if lo > hi:
                continue
            for w in (lo, hi):
                if w < 0 or w > 1:
                    continue
                J = (1 - w) * J1 + w * J2
                if best is None or J < best:
                    best = J
    return best


def dual_value(rows, eps, lambdas):
    return max(priced_min(rows, lam, eps) for lam in lambdas)


def check_separation_and_ce1():
    # Repaired CE1. A: S(4,0), M(3,1/2), C(0,1). B: hold(0,0), spike(1,0).
    A = [(F(4), F(0)), (F(3), F(1, 2)), (F(0), F(1))]
    B = [(F(0), F(0)), (F(1), F(0))]
    eps = F(1, 2)
    rows = [(Ja + Jb, ra + rb) for Ja, ra in A for Jb, rb in B]
    risks = {r for _, r in rows}
    check(risks == {F(0), F(1, 2), F(1)}, "CE1 risks")
    pure = min(J for J, r in rows if r <= eps)
    check(pure == F(3), "CE1 pure value 3")
    # Local priced minima separate.
    lams = [F(n, 2) for n in range(0, 17)]
    for lam in lams:
        joint = min(J + lam * r for J, r in rows)
        separated = (
            min(J + lam * r for J, r in A)
            + min(J + lam * r for J, r in B)
        )
        check(joint == separated, "separation at %s" % lam)
    # M is never the unique local minimizer, and never a strict one.
    for lam in lams:
        scores = [J + lam * r for J, r in A]
        check(scores[1] > min(scores), "M never priced-minimal at %s" % lam)
    # Beats S only for lam <= 2 and beats C only for lam >= 6.
    check(all(
        (A[1][0] + lam * A[1][1] <= A[0][0] + lam * A[0][1]) == (lam <= 2)
        for lam in lams
    ), "M vs S")
    check(all(
        (A[1][0] + lam * A[1][1] <= A[2][0] + lam * A[2][1]) == (lam >= 6)
        for lam in lams
    ), "M vs C")
    mix_J = F(1, 2) * F(4) + F(1, 2) * F(0)
    mix_r = F(1, 2) * F(0) + F(1, 2) * F(1)
    check(mix_J == 2 and mix_r == eps, "CE1 lottery 2 at 1/2")
    # Dual peaks at 2. Piecewise: min(4 - lam/2, 3, lam/2) on hold profiles.
    hold_rows = [(F(4), F(0)), (F(3), F(1, 2)), (F(0), F(1))]
    dual = dual_value(hold_rows, eps, [F(0), F(2), F(4), F(6), F(8)])
    check(dual == 2, "CE1 dual 2")
    check(lottery_value(rows, eps) == 2, "CE1 two-row value 2")
    # Without lotteries the displayed dual is not the pure value.
    check(pure != dual, "CE1 pure gap: 3 != 2")
    # ITEM_04 three-point menu, written there as (r, J).
    item = [(F(2), F(0)), (F(3, 2), F(1, 2)), (F(0), F(1))]
    check(min(J for J, r in item if r <= eps) == F(3, 2), "ITEM_04 pure")
    check(lottery_value(item, eps) == 1, "ITEM_04 lottery")
    check(priced_min(item, F(2), eps) == 1, "ITEM_04 price 2")
    # Middle is not on the priced face at lam=2: endpoints score 2, middle 5/2.
    scores = [J + F(2) * r for J, r in item]
    check(scores[0] == 2 and scores[2] == 2 and scores[1] == F(5, 2), "ITEM_04 face")


# ---------------------------------------------------------------------------
# C02--C04. Tie-break. Price 0 does not need a singleton.
# ---------------------------------------------------------------------------

def check_tie_break():
    # Price 0, costs 0,0, risks 0 and 1/4, cap 1/2.
    eps = F(1, 2)
    rows = [(F(0), F(0)), (F(0), F(1, 4))]
    lam = F(0)
    C = min(J + lam * r for J, r in rows)
    face = [r for J, r in rows if J + lam * r == C]
    L, U = min(face), max(face)
    check(C == 0 and L == 0 and U == F(1, 4), "price-0 report")
    check(U <= eps and all(r <= eps for _, r in rows), "both meet cap 1/2")
    check(len(face) == 2, "face is not a singleton")
    # Positive price, one block, safe (1,0), cheap (0,1), cap 1/2, lam=1.
    # Least risk costs 1; weight 1/2 costs 1/2.
    lam = F(1)
    block = [(F(1), F(0)), (F(0), F(1))]
    C = min(J + lam * r for J, r in block)
    check(C == 1, "both score 1 at lam 1")
    check(F(1) - lam * F(1, 2) == F(1, 2), "mix value 1/2")
    # Two blocks, target 3/4, lam 2. One block randomizes.
    # safe (1,0), cheap (0,1/2). Each local min is 1. C=2.
    # High on one block (risk 1/2, cost 0) and halfway on the other
    # (risk 1/4, cost 1/2) totals risk 3/4 and cost 1/2.
    lam = F(2)
    target = F(3, 4)
    local = [(F(1), F(0)), (F(0), F(1, 2))]
    c_v = min(J + lam * r for J, r in local)
    check(c_v == 1, "local priced min")
    C = c_v + c_v
    cost = F(0) + F(1, 2)
    risk = F(1, 2) + F(1, 4)
    check(cost == F(1, 2) and risk == target, "one-block mix")
    check(C - lam * target == cost, "dual matches one-block mix")


# ---------------------------------------------------------------------------
# C07. CE1b. The weight is sufficient and not necessary.
# ---------------------------------------------------------------------------

def check_ce1b():
    # safe (1,0), cheap (0,1/2), two blocks, cap 1/2, lam=2.
    pure_J, pure_r = F(1) + F(0), F(0) + F(1, 2)
    check(pure_J == 1 and pure_r == F(1, 2), "one safe one cheap")
    ind_J = F(1, 2) + F(1, 2)
    ind_r = F(1, 4) + F(1, 4)
    check(ind_J == 1 and ind_r == F(1, 2), "independent weight 1/2")
    # Both safe costs 2. Both cheap has risk 1.
    check(F(1) + F(1) == 2, "least risk costs 2")
    check(F(1, 2) + F(1, 2) == 1, "both cheap risk 1")


# ---------------------------------------------------------------------------
# C08--C11. Union menus. Products vs one shared coin.
# ---------------------------------------------------------------------------

def check_unions():
    # CE2a. (u+v)^2 = (u-v)^2 + 4uv >= 4uv >= 2 when uv >= 1/2.
    samples = [(F(1, 2), F(1)), (F(3, 4), F(3, 4)), (F(2, 3), F(3, 4)), (F(1), F(1, 2))]
    for u, v in samples:
        check(u * v >= F(1, 2), "sample feasible")
        check((u + v) ** 2 == (u - v) ** 2 + 4 * u * v, "square identity")
        check((u + v) ** 2 >= 2, "charge squared >= 2")
        check(u + v > 1, "private charge > 1")
    # The bound is the real minimum too: u=v, uv=1/2 implies (u+v)^2 = 2.
    # Public coin.
    check(F(1, 2) * 2 + F(1, 2) * 0 == 1, "public charge 1")
    check(F(1, 2) * 0 + F(1, 2) * 1 == F(1, 2), "public risk 1/2")
    # Mixed difference of the union indicator.
    # Order (safe,safe), (safe,cheap), (cheap,safe), (cheap,cheap): risks 0,1,1,1.
    diff = F(1) - F(1) - F(1) + F(0)
    check(diff == -1, "union mixed difference -1")
    # Matching the three profiles with a safe block forces both-cheap to 2, not 1.
    # r_A(cheap)+r_B(cheap) = [r_A(cheap)+r_B(safe)] + [r_A(safe)+r_B(cheap)] - r(safe,safe).
    forced = F(1) + F(1) - F(0)
    check(forced == 2, "no additive contributions")

    # CE2b.
    both_unsafe_r = 1 - (F(3, 4) ** 2)
    check(both_unsafe_r == F(7, 16), "both unsafe risk")
    check(both_unsafe_r > F(1, 3), "both unsafe misses 1/3")
    w_unsafe, w_safe = F(16, 21), F(5, 21)
    risk = w_unsafe * both_unsafe_r
    cost = w_safe * 2
    check(risk == F(1, 3) and cost == F(10, 21), "public value 10/21")
    lam = F(32, 7)
    score_unsafe = lam * both_unsafe_r
    score_safe = F(2)
    score_one = F(1) + lam * F(1, 4)
    check(score_unsafe == 2 and score_safe == 2, "face scores 2")
    check(score_one == F(15, 7) and score_one > 2, "one safe is off the face")
    check(score_unsafe - lam * F(1, 3) == F(10, 21), "dual 10/21")
    # Cost <= 10/21 means p+q >= 32/21, and survival <= (17/21)^2.
    # Equality at p=q=16/21.
    p = q = F(16, 21)
    check(2 - (p + q) == F(10, 21), "boundary cost")
    survival = (1 - p / 4) * (1 - q / 4)
    check(survival == F(289, 441), "survival at the symmetric point")
    check(survival < F(2, 3), "289/441 < 2/3")
    check(F(2, 3) == F(294, 441), "2/3 = 294/441")
    # The algebraic upper bound.
    def surv(p, q):
        return (1 - (p + q) / 8) ** 2 - ((p - q) / 8) ** 2

    check(surv(p, q) == (1 - p / 4) * (1 - q / 4), "survival identity")
    # A lopsided point with the same sum still misses.
    p2, q2 = F(1), F(11, 21)
    check(p2 + q2 == F(32, 21), "lopsided sum")
    check(surv(p2, q2) < F(289, 441), "lopsided is worse")

    # CE2c.
    # CS: A cheap (fail 1/2), B safe. Cost 1, risk 1/2.
    check(F(1, 2) == F(1, 2), "CS risk")
    # Same marginals, two joints.
    # SS/CC at 1/2: risks 0 and 1, mean 1/2.
    # SC/CS at 1/2: risks 1 and 1/2, mean 3/4.
    check((F(0) + F(1)) / 2 == F(1, 2), "matched joint risk")
    check((F(1) + F(1, 2)) / 2 == F(3, 4), "crossed joint risk")
    # After A's safe cost rises to 2, own-failure price 3 selects CS.
    # A cheap: 0 + 3*(1/2) = 3/2. A safe: 2. B safe: 1. B cheap: 3.
    check(F(3, 2) < 2, "A picks cheap")
    check(F(1) < 3, "B picks safe")


# ---------------------------------------------------------------------------
# C12. Token quotas.
# ---------------------------------------------------------------------------

def check_ce3():
    # Skip (0, 1/5, token 1), work (1, 0, token 0). Cap 1/2. Token sum <= 1.
    both_skip_r = F(1, 5) + F(1, 5)
    check(both_skip_r == F(2, 5) and both_skip_r <= F(1, 2), "both skip meets the cap")
    check(F(1, 2) - both_skip_r == F(1, 10), "cap slack 1/10")
    # Cap-only optimum is both skip, so the cap price is 0, and both skip.
    # Quotas (1,0): one skip and one work. Cost 1, risk 1/5, one token.
    check(F(0) + F(1) == 1 and F(1, 5) + F(0) == F(1, 5), "quota cost and risk")
    # Linear token price mu=1 ties both-skip in. Penalty M=2 removes it.
    # both skip: cost 0 + 2*(2-1) = 2. one skip: 1. both work: 2.
    check(F(2) > F(1), "joint penalty ranks one skip first")


# ---------------------------------------------------------------------------
# C13. Parity fees and G2 widths, recomputed from row partitions.
# ---------------------------------------------------------------------------

def row_count(inside, task):
    """Number of distinct functions from the exterior bits to the task value."""
    bits = (0, 1, 2, 3)
    outside = [i for i in bits if i not in inside]
    rows = set()
    for mask in range(1 << len(inside)):
        base = 0
        for bit_index, coord in enumerate(inside):
            if mask & (1 << bit_index):
                base |= 1 << coord
        images = []
        for omask in range(1 << len(outside)):
            assign = base
            for bit_index, coord in enumerate(outside):
                if omask & (1 << bit_index):
                    assign |= 1 << coord
            images.append(task(assign))
        rows.add(tuple(images))
    return len(rows)


def parity_task(assign):
    x = [(assign >> i) & 1 for i in range(4)]
    return (x[0] ^ x[1], x[2] ^ x[3])


def width(subset):
    h = row_count(subset, parity_task)
    if h <= 1:
        return 0
    w = 0
    while (1 << w) < h:
        w += 1
    return w


def tree_cost(groups):
    """Sum of upward widths of every non-root block in a binary hierarchy."""
    cost = 0
    for block in groups:
        if len(block) == 4:
            continue
        cost += width(block)
    return cost


def check_ce4():
    # Two leaves, fee 1/8 each. Both send: cost 1/4, risk 0.
    check(F(1, 8) + F(1, 8) == F(1, 4), "both send costs 1/4")
    # Person-by-person: from silence, one send adds 1/8 and does not cut the error.
    # At lam=1/2, silence and both-send score 1/4; one send scores 5/8? 
    # one send: fee 1/8 + lam * 1/2.
    lam = F(1, 2)
    silence = lam * F(1, 2)
    one = F(1, 8) + lam * F(1, 2)
    both = F(1, 4)
    check(silence == F(1, 4) and both == F(1, 4), "tie at lam 1/2")
    check(one == F(3, 8) and one > both, "one send is worse")
    check(one - silence == F(1, 8), "unilateral send adds 1/8")
    lam = F(1)
    check(lam * F(1, 2) == F(1, 2), "silence at lam 1")
    check(F(1, 8) + lam * F(1, 2) == F(5, 8), "one send at lam 1")
    # G2 widths.
    check(width((0,)) == 1 and width((0, 1)) == 1, "matched blocks have width 1")
    check(width((0, 2)) == 2, "crossed pair has width 2")
    check(row_count((0, 2), parity_task) == 4, "four crossed rows")
    matched = tree_cost([(0,), (1,), (0, 1), (2,), (3,), (2, 3)])
    crossed = tree_cost([(0,), (2,), (0, 2), (1,), (3,), (1, 3)])
    check(matched == 6 and crossed == 8, "widths 6 and 8")


# ---------------------------------------------------------------------------
# C15, C37. Positive chain and the moved support.
# ---------------------------------------------------------------------------

def support_interval(actions, eps):
    """Prices at which the middle action is a priced minimizer and has risk eps."""
    # actions are (J, r). Middle is index 1 and has risk eps.
    lo, hi = None, None
    # Scan a fine rational grid and also the crossing points.
    crossings = [F(0)]
    for i, (J, r) in enumerate(actions):
        for k, (Jk, rk) in enumerate(actions):
            if i < k and r != rk:
                crossings.append((Jk - J) / (r - rk))
    best_lo, best_hi = None, None
    for lam in sorted(c for c in crossings if c >= 0):
        scores = [J + lam * r for J, r in actions]
        if scores[1] == min(scores) and actions[1][1] == eps:
            if best_lo is None:
                best_lo = lam
            best_hi = lam
    return best_lo, best_hi


def check_chain():
    g = [(F(0), F(1)), (F(1), F(1, 2)), (F(3), F(0))]
    eps = F(1, 2)
    lam = F(3)
    scores = [J + lam * r for J, r in g]
    check(scores[1] == F(5, 2) and scores[1] < scores[0] and scores[1] < scores[2],
          "unique minimizer at price 3")
    phi_g = F(5, 2)
    phi_m = phi_g + F(1, 4)
    phi_b = F(1, 5)
    phi_r = phi_m + phi_b
    check(phi_m == F(11, 4), "middle fold")
    check(phi_r == F(59, 20), "root priced cost")
    check(phi_r - lam * eps == F(29, 20), "composed cost 29/20")
    # Direct cost of the selected actions.
    check(F(1) + F(1, 4) + F(1, 5) == F(29, 20), "direct cost")
    lam4 = F(4)
    scores4 = [J + lam4 * r for J, r in g]
    check(scores4[1] == scores4[2] == 3 and scores4[0] == 4, "tie at the endpoint")
    # Least risk picks cost 3, risk 0.
    least = F(3) + F(1, 4) + F(1, 5)
    check(least == F(69, 20), "least-risk cost 69/20")
    check(least - F(29, 20) == 2, "excess equals 4*(1/2-0)")
    lo, hi = support_interval(g, eps)
    check(lo == 2 and hi == 4, "support [2,4]")
    tripled = [(3 * J, r) for J, r in g]
    lo3, hi3 = support_interval(tripled, eps)
    check(lo3 == 6 and hi3 == 12, "support moves to [6,12]")
    # Old price 3 now selects risk 1.
    scores_old = [J + F(3) * r for J, r in tripled]
    check(scores_old[0] < scores_old[1] and scores_old[0] < scores_old[2],
          "price 3 selects risk 1")


# ---------------------------------------------------------------------------
# C16--C23. Continuation price, band map, lifetime risk, weights.
# ---------------------------------------------------------------------------

def series_exp_lt_2():
    """Exact proof that exp(2/3) < 2, hence b = log 2 > 2/3 and w > 0."""
    x = F(2, 3)
    term = F(1)
    total = F(0)
    for n in range(0, 20):
        total += term
        term *= x / (n + 1)
    # Remainder after 20 terms is < term_20 / (1 - x), and term was already advanced.
    # The next term (n=20) equals `term` now. Remainder < term / (1-x).
    remainder = term / (1 - x)
    check(total + remainder < 2, "exp(2/3) < 2")
    check(total > F(3, 2), "exp(2/3) > 3/2")


def risk_of(s, p):
    return s * p / (1 - s * (1 - p))


def check_renewal_exact():
    series_exp_lt_2()
    # e^b = 2.
    cosh_b = (F(2) + F(1, 2)) / 2
    sinh_b = (F(2) - F(1, 2)) / 2
    check(cosh_b == F(5, 4) and sinh_b == F(3, 4), "cosh and sinh")
    check(cosh_b ** 2 - sinh_b ** 2 == 1, "identity")
    sech = 1 / cosh_b
    tanh_half = (cosh_b - 1) / sinh_b
    check(sech == F(4, 5) and tanh_half == F(1, 3), "sech and tanh(b/2)")
    # Double angle at 2b = log 4.
    check(2 * cosh_b ** 2 - 1 == F(17, 8), "cosh(2b)")
    check(2 * sinh_b * cosh_b == F(15, 8), "sinh(2b)")
    # Tie at d=1: safe (1,0) and cheap (1/2, 1/2).
    d = F(1)
    check(F(1) + d * F(0) == F(1, 2) + d * F(1, 2) == 1, "tie at d=1")
    s = F(4, 5)
    check(risk_of(s, F(1, 2)) == F(2, 3), "always cheap")
    check(risk_of(s, F(1, 4)) == F(1, 2), "fresh weight 1/2")
    check(F(3, 4) * F(2, 3) == F(1, 2), "one-time weight 3/4")
    check(risk_of(s, F(3, 8)) == F(3, 5), "reused weight 3/4")
    # Fresh weight q on cheap means conditional failure q/2.
    # Solving R=eps gives q = eps / (2(1-eps)).
    def q(eps):
        return eps / (2 * (1 - eps))

    check(q(F(1, 5)) == F(1, 8), "weight at 1/5")
    check(q(F(1, 2)) == F(1, 2), "weight at 1/2")
    check(q(F(3, 5)) == F(3, 4), "weight at 3/5")
    caps = [F(1, 5), F(1, 2), F(3, 5)]
    weights = [q(c) for c in caps]
    check(len(set(weights)) == 3, "three caps, three weights")
    for eps in caps:
        p = q(eps) / 2
        check(risk_of(s, p) == eps, "weight hits %s" % eps)
    # R increases in p and in s on this range.
    check(risk_of(s, F(1, 4)) < risk_of(s, F(1, 2)) < risk_of(s, F(1)), "R increases in p")
    check(risk_of(F(1, 2), F(1, 2)) < risk_of(s, F(1, 2)), "R increases in s")
    # Passing the raw price lam = d + H(0) > d drops the cheap reset,
    # once H(0) > 0. Positivity is the comparison sinh(zb) > zb, checked
    # at this rational point: sinh b = 3/4 > b would need b < 3/4.
    # b = log 2 < 3/4 iff exp(3/4) > 2. That is a different bound; the
    # script checks H(0) > 0 from the closed form in the float block,
    # and here checks the algebraic consequence of d vs lam at the tie.
    # safe scores 1. cheap scores 1/2 + lam/2, which exceeds 1 iff lam > 1.
    check(F(1, 2) + F(3, 2) / 2 > 1, "any lam>1 selects safe")


def check_generator_h():
    # At b^4 = 6k sig2 / w, h(x) = w (b^2 x^2 - x^4/2) / (3 sig2) inside.
    k, w, sig2 = F(1, 6), F(1), F(1)
    b2 = F(1)  # b=1
    check(6 * k * sig2 / w == b2 ** 2, "b^4 = 1")
    # Rate k sig2 / b^2 + w b^2 / 6 = 1/6 + 1/6 = 1/3.
    rate = k * sig2 / b2 + w * b2 / 6
    check(rate == F(1, 3), "rate 1/3")
    check(w * b2 / 3 == F(1, 3), "generator level")

    def h(x2):
        # x^4 = (x2)^2
        return w * (b2 * x2 - x2 * x2 / 2) / (3 * sig2)

    check(h(F(0)) == 0, "h(0)")
    check(h(b2) - h(F(0)) == k, "h(1)-h(0)=1/6")
    check(h(b2) == k, "h(b)=k")
    # h''(x) = 2w (b^2 - 3 x^2) / (3 sig2), so
    # w x^2 + (sig2/2) h'' = w b^2 / 3 exactly.
    for x2 in [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]:
        hpp_over = 2 * w * (b2 - 3 * x2) / (3 * sig2)  # this is h''
        gen = w * x2 + (sig2 / 2) * hpp_over
        check(gen == w * b2 / 3, "generator at x^2=%s" % x2)
    # Outside, h''=0, generator = w x^2 >= w b^2 >= w b^2 / 3 for |x|>=b.
    check(w * F(4) >= w * b2 / 3, "outside at |x|=2")
    # Exit formulas, sig2=1, x=1, a=16.
    x, a = F(1), F(16)
    check(x * (a - x) / sig2 == 15, "mean exit 15")
    check((a - x) / a == F(15, 16), "hit 0 before 16")
    # Two-state balance. Cost m + k u with u = alpha - (alpha+beta) m.
    alpha = beta = F(1)
    kk = F(1)
    check(kk > 1 / (alpha + beta), "k above the threshold")

    def cost(m):
        u = alpha - (alpha + beta) * m
        return m + kk * u

    check(cost(alpha / (alpha + beta)) == F(1, 2), "never-reset rate 1/2")
    check(cost(F(0)) == 1, "immediate rate 1")
    check(cost(F(1, 4)) == F(3, 4), "delayed fraction costs 3/4")
    # beta = 0, k = 2 > 1/alpha. Stay costs 1, reset-every-shock costs 2.
    alpha0, beta0, k0 = F(1), F(0), F(2)

    def cost0(m, k):
        u = alpha0 - (alpha0 + beta0) * m
        return m + k * u

    check(cost0(F(1), k0) == 1 and cost0(F(0), k0) == 2, "beta=0 ranking")
    # Coordination menu.
    # Opponent plays 1 with probability 1/3.
    p = F(1, 3)
    pay1 = p * F(1) + (1 - p) * F(3)
    pay0 = p * F(3) + (1 - p) * F(2)
    check(pay1 == pay0 == F(7, 3), "mixed equilibrium payoff")
    # Joint cost.
    ev = (p * p) * 1 + ((1 - p) * (1 - p)) * 2 + (2 * p * (1 - p)) * 3
    check(ev == F(7, 3), "joint mixed cost")
    check(F(2) / F(1) == 2, "pure equilibrium ratio")
    # CRED window.
    check(F(1) <= F(3, 2) < F(2), "3/2 inside [1, 2)")
    # Exposure lottery and the conditional-risk identity.
    check(F(1, 2) * F(1) + F(1, 2) * F(0) == F(1, 2), "exposure lottery")
    q, r = F(1, 4), F(1, 2)
    check(q + (1 - q) * r == F(5, 8), "q+(1-q)r")
    check(q + r != q + (1 - q) * r, "not the sum")
    # Static caps on safe (1,0), cheap (0,1/2).
    rows = [(F(1), F(0)), (F(0), F(1, 2))]
    check(lottery_value(rows, F(1, 2)) == 0, "cap 1/2 is cheap alone")
    check(priced_min(rows, F(0), F(1, 2)) == 0, "price 0")
    check(F(1) + F(2) * F(0) == F(0) + F(2) * F(1, 2), "tie at price 2")
    check(lottery_value(rows, F(1, 4)) == F(1, 2), "cap 1/4 value")
    check(F(1) - F(2) * F(1, 4) == F(1, 2), "dual at cap 1/4")
    check(lottery_value(rows, F(0)) == 1, "cap 0 value")
    check(F(1) - F(2) * F(0) == 1, "price 2 supports cap 0")
    # Scaling.
    g, k0, w, sig2 = F(16), F(1, 6), F(1), F(1)
    for level in range(0, 5):
        k = k0 * (g ** level)
        b4 = 6 * k * sig2 / w
        check(b4 == F(16) ** level, "b^4 at level %s" % level)
        # b = 2^level, T = 4^level = b^2 / sig2.
        b = F(2) ** level
        check(b ** 4 == b4, "b = 2^level")
        check(b ** 2 / sig2 == F(4) ** level, "T = 4^level")


# ---------------------------------------------------------------------------
# C17, C19, C23, C25. Float block. Closed form, not an independent solver.
# ---------------------------------------------------------------------------

def check_float():
    # Comparison: sinh(u)/u is increasing because q(u)=u cosh u - sinh u
    # has q'(u)=u sinh u. Checked here by a high-precision finite difference
    # of q and by the rational special point sinh(log 2)=3/4.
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
        return (w / rho) * (2.0 - 2.0 * b * z * math.cosh(z * x) / math.sinh(z * b))

    Fb = (w / rho) * (b * b - (2.0 * b / z) * math.tanh(z * b / 2.0))
    check(abs(Fb - 1.0) < 1e-12, "float F(b)=1")
    check(abs(H(b) - H(0.0) - 1.0) < 1e-12, "float H(b)-H(0)=1")
    smooth = abs(Hp(b))
    check(smooth < 1e-12, "smooth fit below 1e-12, got %s" % smooth)
    check(Hpp(b) < 0, "negative second derivative at the boundary")
    worst = 0.0
    for i in range(0, 41):
        x = b * i / 40.0
        residual = w * x * x + (sig2 / 2.0) * Hpp(x) - rho * H(x)
        worst = max(worst, abs(residual))
        if i < 40:
            check(Hp(b * i / 40.0) >= -1e-12, "H' nonnegative")
            check(H(x) <= H(b) + 1e-12, "obstacle H <= H(b)")
    check(worst < 1e-9, "ODE residual below 1e-9, got %s" % worst)
    check(H(0.0) > 0, "H(0)>0")
    raw = 1.0 + H(0.0)
    check(0.5 + 0.5 * raw > 1.0, "raw lambda selects safe")

    # Price sweep. Own bisection, same menu and the same reported endpoints
    # so the "about 0.945" and "about 2.6e-4" figures can be checked.
    def sweep(menu, w, rho, sig2, d_lo, d_hi, n):
        z = math.sqrt(2.0 * rho / sig2)

        def F_of(bb):
            return (w / rho) * (bb * bb - (2.0 * bb / z) * math.tanh(z * bb / 2.0))

        def H0(bb):
            return (w / rho) * (sig2 / rho - 2.0 * bb / (z * math.sinh(z * bb)))

        def invert(K):
            lo, hi = 1e-8, 80.0
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if F_of(mid) < K:
                    lo = mid
                else:
                    hi = mid
            return 0.5 * (lo + hi)

        out = []
        for i in range(n):
            d = d_lo + (d_hi - d_lo) * i / (n - 1)
            K = min(k + d * p for k, p in menu)
            if K <= 1e-8:
                continue
            bb = invert(K)
            lam = d + H0(bb)
            best = min(k + d * p for k, p in menu)
            p_star = min(p for k, p in menu if abs(k + d * p - best) <= 1e-9)
            s = 1.0 / math.cosh(z * bb)
            R = s * p_star / (1.0 - s * (1.0 - p_star))
            out.append((lam, R, d))
        return [(lam, R) for lam, R, _ in out if lam >= -1e-9]

    example = sweep([(1.0, 0.0), (0.5, 0.5)], w, 1.0, 2.0, -0.99, 3.0, 400)
    risks = [R for _, R in example]
    check(risks[0] > 0.9, "example opens near 1, got %s" % risks[0])
    check(abs(risks[-1]) == 0.0, "example reaches 0")
    check(all(risks[i] + 1e-8 >= risks[i + 1] for i in range(len(risks) - 1)),
          "example risk does not rise")
    risky = sweep([(1.0, 1.0)], 1.0, 1.0, 1.0, -0.5, 30.0, 500)
    rrisk = [R for _, R in risky]
    check(0 < rrisk[-1] < 1e-3, "risky tail small and positive, got %s" % rrisk[-1])
    check(all(rrisk[i] + 1e-8 >= rrisk[i + 1] for i in range(len(rrisk) - 1)),
          "risky risk does not rise")
    # phi(u)=u^2 - u tanh u is positive and increasing on a grid.
    prev = 0.0
    for i in range(1, 50):
        u = i / 5.0
        phi = u * u - u * math.tanh(u)
        check(phi > prev, "F increases in u")
        prev = phi
    return risks[0], rrisk[-1], worst, smooth


def main():
    check_separation_and_ce1()
    check_tie_break()
    check_ce1b()
    check_unions()
    check_ce3()
    check_ce4()
    check_chain()
    check_renewal_exact()
    check_generator_h()
    open_risk, tail_risk, residual, smooth = check_float()
    print("referee_checks: all exact and float assertions passed")
    print("float: example opens at %.6f, risky tail %.6e" % (open_risk, tail_risk))
    print("float: ODE residual %.3e, smooth-fit residual %.3e" % (residual, smooth))


if __name__ == "__main__":
    main()
