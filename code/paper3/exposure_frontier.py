#!/usr/bin/env python3
"""Exact vertex checks for the six-slot exposure claims.

The payoff is the one in papers/paper3. A count distribution is feasible for
order-r independence at equal exposure probability p when its binomial moments
of orders 0 through r match Binomial(n, p). A linear objective on this
nonempty compact polytope attains its maximum at a vertex, so enumerating
basic solutions certifies the optimal value. An optimum need not be a vertex:
at order 1 and n=6, (1/2, 0, 1/2, 0, 0, 0, 0) and (2/3, 0, 0, 1/3, 0, 0, 0)
both save 1/4, and so does every mixture. The standard library only.
"""
from __future__ import annotations

import itertools
from fractions import Fraction as F

def report(name, claimed, got):
    print(f"CLAIMED {name} = {claimed}")
    print(f"REPRODUCED {name} = {got}")


def C(n, k):
    if k < 0 or k > n or n < 0:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def capture(m):
    if m <= 0:
        return F(0)
    return 1 - F(1, 2 ** (m - 1))


def saving(m, A=F(3), k=F(1)):
    if m <= 0:
        return F(0)
    return A * capture(m) - k * F(m, 2)


def loss_pmf(m, j):
    if j < 0 or j > m:
        return F(0)
    return F(C(m, j), 2 ** m)


def loss_tail(m, t):
    return sum((loss_pmf(m, j) for j in range(t, m + 1)), F(0))


def solve(rows, rhs):
    """Unique solution of a full-rank system, or None.

    There may be more equations than unknowns. The columns must be independent
    and every equation must hold.
    """
    if not rows:
        return [] if all(v == 0 for v in rhs) else None
    n = len(rows[0])
    m = len(rows)
    if n == 0 or m < n or any(len(row) != n for row in rows):
        return None
    M = [[F(rows[i][j]) for j in range(n)] + [F(rhs[i])] for i in range(m)]
    row = 0
    for col in range(n):
        piv = next((r for r in range(row, m) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[row], M[piv] = M[piv], M[row]
        pivv = M[row][col]
        for r in range(m):
            if r == row or M[r][col] == 0:
                continue
            fac = M[r][col] / pivv
            for c in range(col, n + 1):
                M[r][c] -= fac * M[row][c]
        for c in range(col, n + 1):
            M[row][c] /= pivv
        row += 1
    for r in range(n, m):
        if any(M[r][c] != 0 for c in range(n + 1)):
            return None
    return [M[i][n] for i in range(n)]


def moment_rhs(n, order, p):
    return [F(C(n, r)) * p ** r for r in range(order + 1)]


def vertices(n, order, p, banned=()):
    """Nonnegative count distributions whose moments through `order` match."""
    sizes = [m for m in range(n + 1) if m not in banned]
    rhs = moment_rhs(n, order, p)
    found = {}
    n_eq = order + 1
    for s in range(0, n_eq + 1):
        for support in itertools.combinations(sizes, s):
            if not support:
                continue
            rows = [[F(C(m, r)) for m in support] for r in range(n_eq)]
            sol = solve(rows, rhs)
            if sol is None or any(v < 0 for v in sol):
                continue
            lam = [F(0)] * (n + 1)
            for m, val in zip(support, sol):
                lam[m] = val
            found[tuple(lam)] = support
    return found


def gain_of(lam, A=F(3)):
    return sum((lam[m] * saving(m, A=A) for m in range(len(lam))), F(0))


def tail_of(lam, t):
    return sum((lam[m] * loss_tail(m, t) for m in range(len(lam))), F(0))


def exact_loss(lam, j):
    return sum((lam[m] * loss_pmf(m, j) for m in range(len(lam))), F(0))


def best(verts, score):
    winner = None
    best_lam = None
    for key in verts:
        lam = list(key)
        val = score(lam)
        if winner is None or val > winner:
            winner = val
            best_lam = lam
    return winner, best_lam


def edge_max(verts, score, level, cap):
    """Maximum of score on the convex hull where level(lam) <= cap."""
    keys = [list(k) for k in verts]
    best_val = None

    def consider(val):
        nonlocal best_val
        if best_val is None or val > best_val:
            best_val = val

    for lam in keys:
        if level(lam) <= cap:
            consider(score(lam))
    for a, b in itertools.combinations(keys, 2):
        la, lb = level(a), level(b)
        if la <= cap and lb <= cap:
            continue
        if (la - cap) * (lb - cap) > 0:
            continue
        if la == lb:
            continue
        t = (cap - la) / (lb - la)
        if t < 0 or t > 1:
            continue
        mix = [a[m] + t * (b[m] - a[m]) for m in range(len(a))]
        consider(score(mix))
    return best_val


def run():
    # Fixed-size savings at A/k = 3.
    expected_b = {
        0: F(0), 1: F(-1, 2), 2: F(1, 2), 3: F(3, 4),
        4: F(5, 8), 5: F(5, 16), 6: F(-3, 32),
    }
    for m, val in expected_b.items():
        assert saving(m) == val

    p = F(1, 6)
    witness = [F(0)] * 7
    witness[0], witness[1], witness[2], witness[5] = (
        F(13, 36), F(11, 36), F(35, 108), F(1, 108),
    )
    assert [sum(F(C(m, r)) * witness[m] for m in range(7)) for r in range(4)] == moment_rhs(6, 3, p)
    assert gain_of(witness) == F(7, 576)
    assert tail_of(witness, 5) == F(1, 3456)
    assert exact_loss(witness, 5) == F(1, 3456)
    assert exact_loss(witness, 6) == 0
    lottery = [exact_loss(witness, j) for j in range(7)]
    assert lottery == [
        F(2057, 3456), F(1093, 3456), F(145, 1728), F(5, 1728),
        F(5, 3456), F(1, 3456), F(0),
    ]
    assert sum(lottery) == 1

    # Independent product.
    ind_tail = 6 * F(1, 12) ** 5 * F(11, 12) + F(1, 12) ** 6
    ind_gain = 3 * (1 - 2 * F(11, 12) ** 6 + F(5, 6) ** 6) - F(1, 2)
    assert ind_tail == F(67, 2985984)
    assert ind_gain == F(-27401, 497664)
    assert F(1, 3456) / ind_tail == F(864, 67)
    assert F(13, 69120) / ind_tail == F(2808, 335)

    # Safe and unrestricted three-wise polytopes.
    safe = vertices(6, 3, p, banned=(6,))
    free = vertices(6, 3, p)
    assert tuple(witness) in safe
    g_safe, lam_safe = best(safe, gain_of)
    g_free, lam_free = best(free, gain_of)
    assert g_safe == F(7, 576) and lam_safe == witness
    assert g_free == F(79, 2304)
    assert lam_free[0] == F(10, 27)
    assert lam_free[1] == F(5, 18)
    assert lam_free[2] == F(25, 72)
    assert lam_free[6] == F(1, 216)
    assert exact_loss(lam_free, 5) == F(1, 2304)
    assert gain_of(lam_free) / exact_loss(lam_free, 5) == 79
    assert gain_of(lam_free) - 42 * exact_loss(lam_free, 5) == F(37, 2304)

    # Dual certificates: reduced cost <= 0 on every allowed size.
    def certify(lam, sizes):
        support = [m for m in sizes if lam[m] > 0]
        assert len(support) == 4
        zt = solve(
            [[F(C(m, r)) for r in range(4)] for m in support],
            [saving(m) for m in support],
        )
        assert zt is not None
        assert sum(zt[r] * moment_rhs(6, 3, p)[r] for r in range(4)) == gain_of(lam)
        for m in sizes:
            red = saving(m) - sum(zt[r] * F(C(m, r)) for r in range(4))
            assert red <= 0
            if lam[m] > 0:
                assert red == 0
        return zt

    z_safe = certify(lam_safe, range(6))
    z_free = certify(lam_free, range(7))
    assert z_safe == [F(0), F(-1, 2), F(3, 2), F(-39, 32)]
    assert z_free == [F(0), F(-1, 2), F(3, 2), F(-627, 640)]
    # saving - 120 * P(K>=5 | count) is at most -13/576 on sizes 0..5.
    penalized = [saving(m) - 120 * loss_tail(m, 5) for m in (0, 1, 2, 4)]
    z_pen = solve(
        [[F(C(m, r)) for r in range(4)] for m in (0, 1, 2, 4)],
        penalized,
    )
    assert z_pen == [F(0), F(-1, 2), F(3, 2), F(-51, 32)]
    # The dual polynomial majorizes saving - 120 P(K>=5 | M) on each size.
    # Only the expectation of that polynomial, under the matching moments,
    # equals -13/576. The penalized payoff is not bounded by that constant
    # on each size: at size 2 it equals 1/2, since a five-loss is impossible.
    assert saving(2) - 120 * loss_tail(2, 5) == F(1, 2)
    for m in range(7):
        red = saving(m) - 120 * loss_tail(m, 5) - sum(
            z_pen[r] * F(C(m, r)) for r in range(4)
        )
        assert red <= 0
    assert sum(z_pen[r] * moment_rhs(6, 3, p)[r] for r in range(4)) == F(-13, 576)
    # Size-five weight is at most 1/108, so on the safe face P(K>=5) <= 1/3456.
    z_tail = solve(
        [[F(C(m, r)) for r in range(4)] for m in (0, 1, 2, 5)],
        [F(0), F(0), F(0), F(1)],
    )
    assert z_tail == [F(0), F(0), F(0), F(1, 10)]
    for m in range(7):
        red = (F(1) if m == 5 else F(0)) - sum(
            z_tail[r] * F(C(m, r)) for r in range(4)
        )
        assert red <= 0
    assert sum(z_tail[r] * moment_rhs(6, 3, p)[r] for r in range(4)) == F(1, 108)
    # saving - 79 * P(exactly five destroyed) is at most 0 on every size.
    z_fee = solve(
        [[F(C(m, r)) for r in range(4)] for m in (0, 1, 2, 6)],
        [saving(m) - 79 * loss_pmf(m, 5) for m in (0, 1, 2, 6)],
    )
    assert z_fee == [F(0), F(-1, 2), F(3, 2), F(-27, 20)]
    # The dual polynomial majorizes saving - 79 P(K=5 | M) on each size.
    # Its expectation under the matching moments is 0. The penalized payoff
    # itself is 1/2 at size 2, not bounded above by 0 on every size.
    assert saving(2) - 79 * loss_pmf(2, 5) == F(1, 2)
    for m in range(7):
        red = saving(m) - 79 * loss_pmf(m, 5) - sum(
            z_fee[r] * F(C(m, r)) for r in range(4)
        )
        assert red <= 0
    assert sum(z_fee[r] * moment_rhs(6, 3, p)[r] for r in range(4)) == 0
    # lambda_5 + 3 lambda_6 <= 1/72, hence P(K=5) <= 1/2304.
    z_five = [F(0), F(0), F(0), F(3, 20)]
    for m in range(7):
        target = (F(1) if m == 5 else F(0)) + (F(3) if m == 6 else F(0))
        red = target - sum(z_five[r] * F(C(m, r)) for r in range(4))
        assert red <= 0
        if m in (0, 1, 2, 6):
            assert red == 0
    assert sum(z_five[r] * moment_rhs(6, 3, p)[r] for r in range(4)) == F(1, 72)
    assert best(free, lambda lam: gain_of(lam) - 42 * exact_loss(lam, 5))[0] == F(37, 2304)

    # Supporting line on the safe polytope.
    # saving <= 120 * P(K>=5) - 13/576.
    for key in safe:
        lam = list(key)
        assert gain_of(lam) <= 120 * tail_of(lam, 5) - F(13, 576)
    assert edge_max(safe, gain_of, lambda lam: tail_of(lam, 5), F(13, 69120)) == 0
    assert edge_max(free, gain_of, lambda lam: tail_of(lam, 5), F(13, 69120)) == 0

    # Tail-free contact vertex and the zero-profit mixture.
    tail_free = None
    for key in safe:
        lam = list(key)
        if tail_of(lam, 5) == 0 and gain_of(lam) == F(-13, 576):
            tail_free = lam
    assert tail_free is not None
    assert tail_free[0] == F(25, 72) and tail_free[4] == F(5, 216)
    mix = [F(7, 20) * tail_free[m] + F(13, 20) * witness[m] for m in range(7)]
    assert mix == [
        F(57, 160), F(139, 432), F(133, 432), F(0), F(7, 864), F(13, 2160), F(0),
    ]
    assert gain_of(mix) == 0 and tail_of(mix, 5) == F(13, 69120)

    # Surcharge 42 wipes out the safe class and is attained; 79 is the wider constant.
    assert best(safe, lambda lam: gain_of(lam) - 42 * exact_loss(lam, 5))[0] == 0
    assert best(free, lambda lam: gain_of(lam) - 79 * exact_loss(lam, 5))[0] == 0

    # Orders at n=6.
    order_gain = {}
    for order in range(1, 6):
        g, _lam = best(vertices(6, order, p), gain_of)
        gs, _lams = best(vertices(6, order, p, banned=(6,)), gain_of)
        order_gain[order] = (g, gs)
    assert order_gain[1] == (F(1, 4), F(1, 4))
    assert order_gain[2] == (F(1, 8), F(1, 8))
    assert order_gain[3] == (F(79, 2304), F(7, 576))
    assert order_gain[4] == (F(-61, 1152), F(-61, 1152))
    assert order_gain[5] == (F(-4541, 82944), F(-127, 2304))
    _, lam5s = best(vertices(6, 5, p, banned=(6,)), gain_of)
    assert lam5s == [
        F(217, 648), F(521, 1296), F(65, 324), F(35, 648),
        F(5, 648), F(1, 1296), F(0),
    ]
    assert gain_of(lam5s) == F(-127, 2304)
    assert order_gain[4][0] - ind_gain == F(1049, 497664)
    gap_share = (F(1, 8) - ind_gain) / (F(1, 4) - ind_gain)
    assert gap_share == F(89609, 151817)

    # Pairwise closed form on n=3..8. At n=6 it is half of 1/4.
    for n in range(3, 9):
        got, lam = best(vertices(n, 2, F(1, n)), gain_of)
        assert got == F(n - 3, 4 * n)
        if n == 6:
            assert lam[0] == F(5, 12) and lam[1] == F(1, 6) and lam[2] == F(5, 12)
            assert tail_of(lam, 5) == 0
    assert F(1, 8) / F(1, 4) == F(1, 2)

    # Five slots separate the orders; the safe face does not.
    p5 = F(1, 5)
    g5 = best(vertices(5, 3, p5), gain_of)
    g5s = best(vertices(5, 3, p5, banned=(5,)), gain_of)
    g5_4 = best(vertices(5, 4, p5), gain_of)[0]
    g5_2 = best(vertices(5, 2, p5), gain_of)[0]
    assert g5_2 == F(1, 10)
    assert g5[0] == F(1, 400)
    assert g5[1][5] == F(1, 125)
    assert g5[1][0] == F(44, 125) and g5[1][1] == F(8, 25) and g5[1][2] == F(8, 25)
    assert tail_of(g5[1], 5) == F(1, 4000)
    assert g5_4 == F(-59, 1000)
    assert g5s[0] == F(-11, 400)

    # Four slots: three-wise saving is already negative.
    g4 = best(vertices(4, 3, F(1, 4)), gain_of)[0]
    assert g4 == F(-19, 512)

    # Seven slots: the best safe plan still uses an adjacent loss, but a
    # different safe plan profits with that adjacent tail equal to zero.
    p7 = F(1, 7)
    g7s, lam7 = best(vertices(7, 3, p7, banned=(7,)), gain_of)
    assert g7s == F(269, 6272)
    assert (lam7[0], lam7[1], lam7[2], lam7[6]) == (
        F(37, 98), F(13, 49), F(69, 196), F(1, 196),
    )
    assert tail_of(lam7, 6) == F(1, 12544)
    zero7 = [F(0)] * 8
    zero7[0], zero7[1], zero7[2], zero7[5] = F(18, 49), F(29, 98), F(16, 49), F(1, 98)
    assert [sum(F(C(m, r)) * zero7[m] for m in range(8)) for r in range(4)] == moment_rhs(7, 3, p7)
    assert gain_of(zero7) == F(29, 1568) and tail_of(zero7, 6) == 0

    # Best safe saving, and a zero-adjacent saving, at eight, nine and twelve.
    best_safe = {
        8: F(1373, 20480),
        9: F(199, 2304),
        12: F(55807, 442368),
    }
    zero_adj = {
        8: F(2011, 40960),
        9: F(157, 2160),
        12: F(210677, 1769472),
    }
    for n in (8, 9, 12):
        got, lam = best(vertices(n, 3, F(1, n), banned=(n,)), gain_of)
        assert got == best_safe[n]
        assert lam[n - 1] > 0 and tail_of(lam, n - 1) > 0
        # The explicit plan on sizes 0, 1, 2 and n-2.
        a = F(C(n, 2), n * n)
        b = F(C(n, 3), n ** 3)
        L = n - 2
        pL = b / C(L, 3)
        p2 = a - C(L, 2) * pL
        p1 = 1 - 2 * p2 - L * pL
        p0 = 1 - p1 - p2 - pL
        alt = [F(0)] * (n + 1)
        alt[0], alt[1], alt[2], alt[L] = p0, p1, p2, pL
        assert min(p0, p1, p2, pL) >= 0
        assert gain_of(alt) == zero_adj[n]
        assert tail_of(alt, n - 1) == 0
        assert gain_of(alt) > 0

    # A/k = 3 is the unique ratio at which the safe witness saves 7/576.
    slope = gain_of(witness, A=F(4)) - gain_of(witness, A=F(3))
    assert slope == gain_of(witness, A=F(3)) - gain_of(witness, A=F(2))
    assert slope > 0
    assert gain_of(witness, A=F(3)) == F(7, 576)
    assert gain_of(witness, A=F(2)) != F(7, 576)

    # Pairwise tail bound of Ramachandra--Natarajan, identical Bernoullis.
    def pairwise_tail(n, threshold, prob):
        nmp = (n - 1) * prob
        if threshold < nmp:
            return F(1)
        if threshold < 1 + nmp:
            return (((n - 1) * (1 - prob) + threshold) * prob) / threshold
        num = (n * prob) * (threshold - 1 - nmp)
        den = threshold - n * prob
        quot = num / den
        i = (quot.numerator + quot.denominator - 1) // quot.denominator
        numer = (i - 1) * (i - 2 * n * prob) + n * (n - 1) * prob ** 2
        denom = (threshold - i) ** 2 + (threshold - i)
        return numer / denom

    assert pairwise_tail(6, 5, F(1, 12)) == F(1, 96)
    assert pairwise_tail(6, 5, F(1, 6)) == F(1, 24)
    diffs = [saving(m + 1) - saving(m) for m in range(6)]
    assert diffs == [F(-1, 2), 1, F(1, 4), F(-1, 8), F(-5, 16), F(-13, 32)]
    # Order-4 forward differences, then the divided differences of order 4.
    fourth = list(diffs)
    for _ in range(3):
        fourth = [fourth[i + 1] - fourth[i] for i in range(len(fourth) - 1)]
    assert fourth == [F(21, 8), F(-3, 16), F(-3, 32)]
    assert [x / 24 for x in fourth] == [F(7, 64), F(-1, 128), F(-1, 256)]
    safe_fourth = [saving(m) for m in range(6)]
    for _ in range(4):
        safe_fourth = [safe_fourth[i + 1] - safe_fourth[i] for i in range(len(safe_fourth) - 1)]
    assert safe_fourth == [F(21, 8), F(-3, 16)]
    assert safe_fourth[0] > 0 > safe_fourth[1]

    report("safe six-slot saving", "7/576", F(7, 576))
    report("safe tail", "1/3456", F(1, 3456))
    report("independent saving", "-27401/497664", ind_gain)
    report("threshold factor", "2808/335", F(2808, 335))
    report("best safe factor", "864/67", F(864, 67))
    report("pairwise saving at n=6", "1/8", F(1, 8))
    report("four-wise saving", "-61/1152", F(-61, 1152))
    report("five-slot three-wise saving", "1/400", F(1, 400))
    report("five-slot safe saving", "-11/400", F(-11, 400))
    report("five-slot four-wise saving", "-59/1000", F(-59, 1000))
    report("four-slot three-wise saving", "-19/512", F(-19, 512))
    report("unrestricted six-slot saving", "79/2304", F(79, 2304))
    # Order 1 is attained at two vertices and at a non-vertex mixture.
    order1 = vertices(6, 1, p)
    v_pair = (F(1, 2), F(0), F(1, 2), F(0), F(0), F(0), F(0))
    v_triple = (F(2, 3), F(0), F(0), F(1, 3), F(0), F(0), F(0))
    assert v_pair in order1 and v_triple in order1
    assert gain_of(v_pair) == gain_of(v_triple) == F(1, 4)
    midpoint = tuple((v_pair[m] + v_triple[m]) / 2 for m in range(7))
    assert gain_of(midpoint) == F(1, 4)
    assert sum(x > 0 for x in midpoint) == 3
    assert midpoint not in order1

    # Same moments and the same tail, strictly below the optimum.
    alt = [F(47, 135), F(17, 48), F(7, 27), F(7, 216), F(0), F(13, 2160), F(0)]
    assert sum(alt) == 1
    assert [sum(F(C(m, r)) * alt[m] for m in range(7)) for r in range(4)] == moment_rhs(6, 3, p)
    assert tail_of(alt, 5) == F(13, 69120)
    assert gain_of(alt) == F(-49, 2304)
    assert gain_of(alt) < 0

    # Price of total loss: residual 153/32 on size 6, times 64, is 306.
    z_safe_poly = [F(0), F(-1, 2), F(3, 2), F(-39, 32)]
    red6 = saving(6) - sum(z_safe_poly[r] * F(C(6, r)) for r in range(4))
    assert red6 == F(153, 32)
    assert red6 * 64 == 306
    assert F(1, 12) ** 6 == F(1, 2985984)
    assert F(1, 216) / 64 == F(1, 13824)
    assert F(79, 2304) - F(7, 576) == F(17, 768)
    assert F(7, 576) + F(306) * F(1, 13824) == F(79, 2304)
    for t_num in range(0, 5):
        t = F(t_num, 4)
        mix_su = [(1 - t) * witness[m] + t * lam_free[m] for m in range(7)]
        eps = exact_loss(mix_su, 6)
        assert eps == t * F(1, 13824)
        assert gain_of(mix_su) == F(7, 576) + F(306) * eps

    # Pairwise value for every n>=2: witness on sizes 0, 1, 2.
    def pairwise_witness(n):
        a = F(C(n, 2), n * n)
        lam = [F(0)] * (n + 1)
        lam[0], lam[1], lam[2] = a, 1 - 2 * a, a
        return lam

    for j in range(0, 21):
        assert capture(j) <= F(C(j, 2), 2)
        if j <= 2:
            assert capture(j) == F(C(j, 2), 2)
        else:
            assert capture(j) < F(C(j, 2), 2)
    for n in (2, 12):
        lam = pairwise_witness(n)
        assert min(lam) >= 0
        assert [sum(F(C(m, r)) * lam[m] for m in range(n + 1)) for r in range(3)] == moment_rhs(n, 2, F(1, n))
        assert gain_of(lam) == F(n - 3, 4 * n)
        if n >= 3:
            assert lam[n] == 0
    def gross(lam):
        return sum((lam[m] * capture(m) for m in range(len(lam))), F(0))

    assert gross(pairwise_witness(6)) == F(5, 24)
    assert gross(v_pair) == F(1, 4)
    assert F(1, 4) / F(5, 24) == F(6, 5)
    assert capture(1) - capture(0) == 0
    assert capture(2) - capture(1) == F(1, 2)

    report("critical surcharge if total loss is allowed", "79", F(79))
    report("price of total loss per unit probability", "306", F(306))
    report("same-tail saving below the optimum", "-49/2304", F(-49, 2304))
    report("forbidding total loss lowers saving by", "17/768", F(17, 768))
    report("seven-slot best safe saving", "269/6272", F(269, 6272))
    report("seven-slot zero-adjacent saving", "29/1568", F(29, 1568))
    print("exposure frontier checks passed")
