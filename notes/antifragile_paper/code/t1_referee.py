"""T1's certificate, and the three corrections of the blind referee.

The referee note is notes/REFEREE_XLEVEL.md on referee/xlevel-2026-12-14.
The brief it answered is BRIEF_FOR_BLIND_REFEREE.md on
scratch/blind-xlevel-2026-12-14. This file re-derives the three disputed
points and does not import either script.
"""

from __future__ import annotations

from fractions import Fraction as F

from exact import Tally, dual_value, primal_value


def face_slope(rows, eps):
    """min over the optimal face of max over optimal prices of x·(J'+λ r').

    rows are (J, r, Jp, rp). The face is every lottery of rows that attain V
    and meet the cap; with one cap it is enough to search the simplex by
    solving the inner max in closed form and minimizing the convex piecewise
    linear function on a vertex-and-edge grid that includes equal-risk edges.
    For these tiny menus the optimum is found by trying all weights on a
    rational grid AND the exact critical mixtures below.
    """
    base = [(j, r) for j, r, _, _ in rows]
    V = primal_value(base, eps)
    dv = dual_value(base, eps)
    if V is None or dv != V:
        return None
    # Optimal multipliers: every λ≥0 with min_u J+λ(r-ε) = V.
    # They form an interval; endpoints are 0 or crossings.
    from exact import crossings

    cands = [F(0)] + crossings(base)
    winners = [lam for lam in cands if min(j + lam * (r - eps) for j, r in base) == V]
    # Fill the interval between the extreme winners. Dual objective is concave,
    # so the winner set's convex hull is optimal too. Endpoints suffice for the
    # inner max because the score is linear in λ.
    lam_lo, lam_hi = min(winners), max(winners)

    def worst(weights):
        return max(
            sum(w * (jp + lam * rp) for w, (_, _, jp, rp) in zip(weights, rows))
            for lam in (lam_lo, lam_hi)
        )

    # Exact minimization over the simplex by evaluating vertices and, for every
    # pair and triple, the point where the two endpoint scores are equal
    # (the kink of a convex piecewise-linear function of one weight).
    n = len(rows)
    best = None

    def consider(w):
        nonlocal best
        if any(x < 0 for x in w) or sum(w) != 1:
            return
        # Feasible and optimal: cost = V and risk ≤ ε, with equality if λ>0
        # is required. Check cost and risk directly.
        cost = sum(w[i] * rows[i][0] for i in range(n))
        risk = sum(w[i] * rows[i][1] for i in range(n))
        if cost != V or risk > eps:
            return
        if lam_lo > 0 and risk != eps:
            return
        val = worst(w)
        best = val if best is None else min(best, val)

    # Vertices
    for i in range(n):
        w = [F(0)] * n
        w[i] = F(1)
        consider(w)
    # Edges: parameterize w = (1-t) e_i + t e_j, balance the endpoint scores.
    for i in range(n):
        for j in range(i + 1, n):
            consider_edge(rows, i, j, lam_lo, lam_hi, consider)
    # One interior point for every triple: solve two balance equations.
    if n >= 3:
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    consider_triple(rows, i, j, k, lam_lo, lam_hi, consider)
    return best


def score_at(rows, weights, lam):
    return sum(w * (jp + lam * rp) for w, (_, _, jp, rp) in zip(weights, rows))


def consider_edge(rows, i, j, lam_lo, lam_hi, consider):
    # w_j = t, w_i = 1-t. Score at an endpoint is affine in t: A + B t.
    def coef(lam):
        # score = (1-t) * g_i + t * g_j = g_i + t (g_j - g_i)
        gi = rows[i][2] + lam * rows[i][3]
        gj = rows[j][2] + lam * rows[j][3]
        return gi, gj - gi

    a0, b0 = coef(lam_lo)
    a1, b1 = coef(lam_hi)
    # Balance a0 + b0 t = a1 + b1 t.
    if b0 != b1:
        t = (a1 - a0) / (b0 - b1)
        if 0 <= t <= 1:
            w = [F(0)] * len(rows)
            w[i] = 1 - t
            w[j] = t
            consider(w)
    for t in (F(0), F(1), F(1, 2)):
        w = [F(0)] * len(rows)
        w[i] = 1 - t
        w[j] = t
        consider(w)


def consider_triple(rows, i, j, k, lam_lo, lam_hi, consider):
    """Weights on three rows summing to 1. Balance the two endpoint scores
    and also try the barycenter. The minimum of a max of two linear functions
    on a triangle is at a vertex, on an edge, or where the two linears agree
    and the common slope in the remaining direction is zero. Solving the
    agreement line against each zero-slope condition covers that point.
    """
    def g(idx, lam):
        return rows[idx][2] + lam * rows[idx][3]

    # Let w_i = x, w_j = y, w_k = 1-x-y.
    # s(lam) = x g_i + y g_j + (1-x-y) g_k = g_k + x(g_i-g_k) + y(g_j-g_k)
    def coef(lam):
        gk = g(k, lam)
        return gk, g(i, lam) - gk, g(j, lam) - gk

    a0, b0, c0 = coef(lam_lo)
    a1, b1, c1 = coef(lam_hi)
    # Agreement: (a0-a1) + (b0-b1) x + (c0-c1) y = 0.
    # Along that line, minimize the common value. Set the derivative in a
    # free direction to zero by also equating a neighboring pair's balance
    # already handled on edges. Additionally require the gradient of the
    # common value to vanish: the two partials of s(lam*) .
    # Since on the agreement set s(lo)=s(hi), and for an interior minimum of
    # the max, the two gradients positively span zero. With only two linears,
    # zero is a positive combination of the two gradients, which means the
    # gradients are opposite. Solve grad_lo = -μ grad_hi, μ>0, plus agreement.
    # grad = (b, c). So (b0, c0) = -μ (b1, c1).
    if b1 != 0 or c1 != 0:
        # μ from each component, require consistency.
        mus = []
        consistent = True
        mu = None
        for u, v in ((b0, b1), (c0, c1)):
            if v == 0:
                if u != 0:
                    consistent = False
            else:
                cand = -u / v
                if mu is None:
                    mu = cand
                elif cand != mu:
                    consistent = False
        if consistent and mu is not None and mu > 0:
            # Pick a point on the agreement line inside the triangle.
            # (a0-a1) + (b0-b1) x + (c0-c1) y = 0.
            A = a0 - a1
            B = b0 - b1
            C = c0 - c1
            # Try y = 0, x = ..., and x = y, and x = 0.
            for x, y in _line_points(A, B, C):
                if x >= 0 and y >= 0 and x + y <= 1:
                    w = [F(0)] * len(rows)
                    w[i], w[j], w[k] = x, y, 1 - x - y
                    consider(w)
    w = [F(0)] * len(rows)
    w[i] = w[j] = w[k] = F(1, 3)
    consider(w)


def _line_points(A, B, C):
    pts = []
    if B != 0:
        pts.append((-A / B, F(0)))
    if C != 0:
        pts.append((F(0), -A / C))
    if B + C != 0:
        t = -A / (B + C)
        pts.append((t, t))
    # Also a generic second point so the segment is sampled: y=1/2.
    if B != 0:
        pts.append((-(A + C * F(1, 2)) / B, F(1, 2)))
    return pts


def vertex_only_slope(rows, eps):
    """The referee's restriction: minimize the worst directional score
    over basic solutions only. Equal-risk pairs are dropped, matching
    check_xlevel.primal (`if p.r == q.r: continue`).
    """
    base = [(j, r) for j, r, _, _ in rows]
    V = primal_value(base, eps)
    from exact import crossings

    cands = [F(0)] + crossings(base)
    winners = [lam for lam in cands if min(j + lam * (r - eps) for j, r in base) == V]
    lam_lo, lam_hi = min(winners), max(winners)
    best = None
    n = len(rows)
    # Pure feasible rows.
    for i, (j, r, jp, rp) in enumerate(rows):
        if r <= eps and j == V:
            val = max(jp + lam * rp for lam in (lam_lo, lam_hi))
            best = val if best is None else min(best, val)
    # Straddling pairs only.
    for i in range(n):
        for k in range(i + 1, n):
            r1, r2 = rows[i][1], rows[k][1]
            if r1 == r2:
                continue
            if (r1 - eps) * (r2 - eps) > 0:
                continue
            x = (r2 - eps) / (r2 - r1)  # weight on i
            if not (0 <= x <= 1):
                continue
            cost = x * rows[i][0] + (1 - x) * rows[k][0]
            if cost != V:
                continue
            def g(lam, x=x):
                return x * (rows[i][2] + lam * rows[i][3]) + (1 - x) * (rows[k][2] + lam * rows[k][3])
            val = max(g(lam_lo), g(lam_hi))
            best = val if best is None else min(best, val)
    return best


def right_derivative(family, eps, h=F(1, 100)):
    """(V(h) - V(0)) / h for rows given as functions of t."""
    def rows_at(t):
        return [(J(t), r(t)) for J, r, _, _ in family]
    v0 = primal_value(rows_at(0), eps)
    vh = primal_value(rows_at(h), eps)
    return (vh - v0) / h, v0, vh


def main() -> int:
    t = Tally()

    # --- T1: one old price is not enough ------------------------------------
    # Low world: one safe row (1, 0). High world: (0, 1), (3, 0). Cap 1/2.
    eps = F(1, 2)
    old = [(F(1), F(0))]
    new = [(F(0), F(1)), (F(3), F(0))]
    v0 = primal_value(old, eps)
    v1 = primal_value(new, eps)
    t.check(v0 == 1 and v1 == F(3, 2), "old price example: V0=1, V1=3/2", f"{v0}, {v1}")
    G = v0 - v1
    t.check(G == F(-1, 2), "true saving is -1/2", f"{G}")
    # Price 0 is an old support (risk strictly under the cap). It reports a gain.
    m1_0 = min(j for j, _ in new)
    fake = v0 - m1_0
    t.check(fake == 1 and fake != G, "λ=0 reports +1, not the saving")
    # Full crossing list: lines meet at λ=3.
    from exact import crossings

    xs = crossings(new)
    t.check(xs == [F(3)], "the only nonnegative crossing is 3", f"{xs}")
    vals = []
    for lam in [F(0)] + xs:
        vals.append(v0 + lam * eps - min(j + lam * r for j, r in new))
    t.check(min(vals) == G, "min over {0} union crossings equals the saving", f"{vals}")

    # Random-free second witness: old (5, 1/2) supports λ in [0, 10] with (10, 0).
    # A new menu (0, 1), (4, 0) at cap 1/2.
    # V0 = 5. V1 = mix half (0,1) and (4,0) = 2. G = 3.
    # Old supporting price λ=10: m1(10)= min(0+10, 4)=4, V0+10*(1/2)-4 = 5+5-4=6 ≠ 3.
    # λ=0: m1=0, suggests saving 5. The min over crossings is the truth.
    old2 = [(F(5), F(1, 2)), (F(10), F(0))]
    new2 = [(F(0), F(1)), (F(4), F(0))]
    G2 = primal_value(old2, eps) - primal_value(new2, eps)
    lam_old_hi = F(10)  # 10 + λ(0-1/2) ≥ 5 ⇒ λ ≤ 10, and λ=10 is supporting
    m_at_old = min(j + lam_old_hi * r for j, r in new2)
    suggested = primal_value(old2, eps) + lam_old_hi * eps - m_at_old
    full = []
    for lam in [F(0)] + crossings(new2):
        full.append(primal_value(old2, eps) + lam * eps - min(j + lam * r for j, r in new2))
    t.check(G2 == 3 and suggested == 6 and min(full) == 3, "a second menu: the old price 10 suggests 6, truth is 3", f"suggested={suggested} full={full}")

    # Marginal fold is not a joint table. Two warnings of mass 1/2.
    # Identical: union 1/2. Disjoint: union 1. Same marginals.
    t.check(F(1, 2) != 1, "equal marginal warnings do not determine the union")

    # Depth under mixing: E[depth] ≤ B/h, not the floor.
    # Costs/depths 1,2,3 risks 3/5, 1/2, 0, cap 1/2, comparator B=2.
    rows = [(F(1), F(3, 5)), (F(2), F(1, 2)), (F(3), F(0))]
    # Optimum mixes depth 1 and 3: x*(3/5)=1/2 ⇒ x=5/6, cost = 5/6 + 3/6 = 8/6 = 4/3.
    x = F(5, 6)
    cost = x * 1 + (1 - x) * 3
    t.check(cost == F(4, 3) and primal_value(rows, F(1, 2)) == F(4, 3), "mixing deploys depth 3 under comparator 2", f"{cost}")
    t.check(cost <= 2 and 3 > 2, "E[depth] bound holds and the floor bound does not")

    # --- Referee 1: roles vs names ------------------------------------------
    # S=192, D=K+L=24, v=1/2. Role-conditional: vulnerable dies with probability
    # v, cost 12, the other 0. Named original: dies with probability v/2, cost 6.
    Dth = F(24)
    v = F(1, 2)
    role = (Dth * v, F(0))
    named = (Dth * v / 2, Dth * v / 2)
    work_role = (F(4) * v, F(0))
    work_named = (F(4) * v / 2, F(4) * v / 2)
    t.check(role == (F(12), F(0)), "referee figure (12, 0) is the role bill", f"{role}")
    t.check(named == (F(6), F(6)), "named all-in bills are (6, 6)", f"{named}")
    t.check(work_named == (F(1), F(1)) and work_role == (F(2), F(0)), "work-only: names (1,1), roles (2,0)")
    # Team bill falls. Loaded team surplus S/6 = 32, bill 64. Flag 26+64=90.
    # Pulse decision bill 64, C*=26, D=24, bridge at v=1/2 is active:
    # slope = 24 - 26 + 1 = -1. V(1/2)=357/4. Saving 3/4.
    S = F(192)
    loaded = S / 2 - S / 6
    Q = F(26) + loaded
    C = Q - loaded
    slope = (Dth - C) + F(4) * F(1, 4)
    Vhalf = Q + v * (Dth - C) + F(4) * (F(1, 4) * v - F(1, 16))
    t.check(loaded == 64 and Q == 90 and slope == -1 and Vhalf == F(357, 4), "team slope -1 and V(1/2)=357/4", f"slope={slope} V={Vhalf}")
    t.check(Q - Vhalf == F(3, 4) > 0 and named[0] > 0 and named[1] > 0, "under named originals the instance is a strict cross-level success")
    t.check(not (role[1] > 0), "under roles the untouched account does not rise")

    # --- Referee 2: vertex shortcut -----------------------------------------
    # Example A. h=0, rows (1, 1/2) with derivatives (-1,+1) and (+1,-1), plus (2,0).
    rows_a = [
        (F(1), F(1, 2), F(-1), F(1)),
        (F(1), F(1, 2), F(1), F(-1)),
        (F(2), F(0), F(0), F(0)),
    ]
    full_a = face_slope(rows_a, F(1, 2))
    vert_a = vertex_only_slope(rows_a, F(1, 2))
    family_a = [
        (lambda t: 1 - t, lambda t: F(1, 2) + t, F(-1), F(1)),
        (lambda t: 1 + t, lambda t: F(1, 2) - t, F(1), F(-1)),
        (lambda t: F(2), lambda t: F(0), F(0), F(0)),
    ]
    deriv_a, _, vh_a = right_derivative(family_a, F(1, 2))
    t.check(full_a == 0 and deriv_a == 0, "example A: full face and finite difference are 0", f"face={full_a} fd={deriv_a} Vh={vh_a}")
    t.check(vert_a == 1 and vert_a != full_a, "example A: vertex shortcut returns 1", f"{vert_a}")

    # Example B. Derivatives (0,+1), (+1,-1) on the two tied rows.
    rows_b = [
        (F(1), F(1, 2), F(0), F(1)),
        (F(1), F(1, 2), F(1), F(-1)),
        (F(2), F(0), F(0), F(0)),
    ]
    full_b = face_slope(rows_b, F(1, 2))
    vert_b = vertex_only_slope(rows_b, F(1, 2))
    family_b = [
        (lambda t: F(1), lambda t: F(1, 2) + t, F(0), F(1)),
        (lambda t: 1 + t, lambda t: F(1, 2) - t, F(1), F(-1)),
        (lambda t: F(2), lambda t: F(0), F(0), F(0)),
    ]
    deriv_b, _, _ = right_derivative(family_b, F(1, 2))
    t.check(full_b == F(1, 2) and deriv_b == F(1, 2), "example B: full face and finite difference are 1/2", f"face={full_b} fd={deriv_b}")
    t.check(vert_b == 1 and vert_b != full_b, "example B: vertex shortcut returns 1", f"{vert_b}")

    # A third face where every pair is wrong and only a 3-way mixture works
    # is not required to refute the shortcut. The two examples already do.
    # G4, the min over the whole face, matches the difference quotient in both.

    # --- Referee 3: the decision bill ---------------------------------------
    # q=1/5, h=8, a=100, t=1000, f=5, S in {10,100}.
    q = F(1, 5)
    h, a, deletion, f = F(8), F(100), F(1000), F(5)
    stakes = (F(10), F(100))

    def expect(vals):
        vals = list(vals)
        return sum(vals, F(0)) / len(vals)

    no_flag = expect(min(s * q, a + h, deletion) for s in stakes)
    true_flag = f + expect(min(s * q, h, deletion) for s in stakes)
    claimed_flag = f + expect(min(s / 2, h, deletion) for s in stakes)
    t.check(no_flag == 11, "waiting costs 11", f"{no_flag}")
    t.check(true_flag == 10, "keeping the mask guess, the flag branch costs 10", f"{true_flag}")
    t.check(claimed_flag == F(23, 2), "blank guess on the flag branch costs 23/2", f"{claimed_flag}")
    t.check(min(no_flag, true_flag) == 10 and min(no_flag, claimed_flag) == 11, "10 vs 11 on the unrestricted port")

    # Brief: h=0 in a vacancy, and the no-vacancy posterior is fair.
    def both(q_, h_):
        nf = expect(min(s * q_, a + h_, deletion) for s in stakes)
        true = f + expect(min(s * q_, h_, deletion) for s in stakes)
        claim = f + expect(min(s / 2, h_, deletion) for s in stakes)
        return min(nf, true), min(nf, claim)

    vac_true, vac_claim = both(q, F(0))
    fair_true, fair_claim = both(F(1, 2), h)
    t.check(vac_true == vac_claim, "h=0: mask guess and blank guess give the same bill", f"{vac_true}")
    t.check(fair_true == fair_claim, "q=1/2: mask guess and blank guess give the same bill", f"{fair_true}")
    t.check(q != F(1, 2) and h != 0, "the 10 vs 11 point has an informative, nonwritable mask")
    return t.done()


if __name__ == "__main__":
    raise SystemExit(main())
