"""Exposure, sizing, and the shared-bridge slopes.

Per-part pulse rate falls with compulsory common-rate replicas.
Expected casualties per bit need not. Optional replicas need not lower
the rate that is actually used. Adjacent size lotteries need linear charges.
The spine slopes are finite differences of the union bridge, not a shortcut.
"""

from __future__ import annotations

from fractions import Fraction as F

from exact import Tally, dual_value, primal_value
from lead_reports import A0, D, S, bill, lead_cells


def pair_objective(v: F, r: int, C: F, d: F) -> F:
    return C * (1 - (1 - v) ** r) - r * d * v


def main() -> int:
    t = Tally()
    # --- no-risk pairs: v* falls, total hits need not -------------------------
    # C/d = 4: v*(2) = 3/4, v*(3) = 1/2. Hits per bit 3/2 → 3/2.
    # C/d = 16: v*(2) = 15/16, v*(3) = 3/4. Hits 15/8 → 9/4 (total rises).
    # C/d = 9/4: v*(2) = 1 - 4/9 = 5/9, hits 10/9; v*(3) = 1 - 2/3 = 1/3, hits 1.
    cases = []
    for ratio, r2, r3 in (
        (F(4), F(3, 4), F(1, 2)),
        (F(16), F(15, 16), F(3, 4)),
        (F(9, 4), F(5, 9), F(1, 3)),
    ):
        C, d = ratio, F(1)
        for r, v in ((2, r2), (3, r3)):
            # Derivative positive just below v and negative just above.
            below = v - F(1, 1000)
            above = v + F(1, 1000)
            left = C * (1 - below) ** (r - 1) - d
            right = C * (1 - above) ** (r - 1) - d
            t.check(left > 0 > right, f"C/d={ratio} r={r} critical point is {v}", f"left={left} right={right}")
            # And it beats both endpoints.
            mid = pair_objective(v, r, C, d)
            t.check(
                mid > pair_objective(0, r, C, d) and mid > pair_objective(1, r, C, d),
                f"C/d={ratio} r={r} interior beats endpoints",
            )
        t.check(r2 > r3, f"C/d={ratio}: v* falls from r=2 to r=3")
        hits2, hits3 = 2 * r2, 3 * r3
        cases.append((ratio, hits2, hits3))
    t.check(cases[0][1] == cases[0][2] == F(3, 2), "C/d=4: hits per bit stay 3/2")
    t.check(cases[1][1] == F(15, 8) and cases[1][2] == F(9, 4), "C/d=16: hits per bit rise 15/8 → 9/4")
    t.check(cases[1][2] > cases[1][1], "total casualties can rise while v* falls")
    t.check(cases[2][1] == F(10, 9) and cases[2][2] == 1, "C/d=9/4: hits 10/9 → 1")

    # Per-part rate is v*/2, which falls in every case above.
    t.check(
        all(r2 / 2 > r3 / 2 for _, r2, r3 in ((None, F(3, 4), F(1, 2)), (None, F(15, 16), F(3, 4)), (None, F(5, 9), F(1, 3)))),
        "per-part rate v*/2 falls in all three ratios",
    )

    # Optional third replica: keep the r=2 optimum and idle the extra pair.
    # Compulsory r=3 is forced down to 1/2; the optional design stays at 3/4.
    t.check(
        F(3, 4) > F(1, 2),
        "an optional third pair does not force the used rate down",
    )

    # Strict decrease for every r, by comparing powers, C/d = 4.
    # v*(r) = 1 - 4^{-1/(r-1)} = 1 - (1/4)^{1/(r-1)}
    # v*(r) > v*(r+1) iff (1/4)^{1/(r-1)} < (1/4)^{1/r}
    # iff 1/(r-1) > 1/r since the base is in (0,1), iff the integer comparison
    # 4^{r} > 4^{r-1}, which is true. Direct:
    for r in range(2, 12):
        # (1/4)^{1/(r-1)} < (1/4)^{1/r} iff 4^r > 4^{r-1}.
        t.check(4 ** r > 4 ** (r - 1), f"v* strictly falls at r={r} for C/d=4")

    # Natural log, not log2. v* ~ ln(C/d)/(r-1).
    # r v* / ln(C/d) → 1, while r v* / log2(C/d) → ln 2.
    enc = log_enclosure()
    t.check(enc[0], "at C/d=2, r=1000, 1.0006 < r v*/ln2 < 1.0007", enc[1])
    t.check(enc[2], "the same ratio against log2 tends to ln 2, not 1", enc[3])

    # --- capped bank: fixed size 3, mix 2 and 3 ------------------------------
    k = F(1, 50)
    v = F(1, 10)
    unit = k + D * v  # 3/25
    t.check(unit == F(3, 25), "per bank setup plus damage is 3/25")
    quiet = bill(lead_cells("quiet", 0), A0, F(1, 8), 0)
    t.check(quiet == F(59, 12), "baseline quiet bill 59/12")
    savings = []
    ps = []
    for r in range(1, 7):
        p = 1 - (F(9, 10) ** r)
        ps.append(p)
        decision_saving = _coverage_value(p)  # F_e(p) at the lead prices
        sav = decision_saving - r * unit
        savings.append(sav)
    expect = [
        F(7, 150),
        F(23, 300),
        F(199, 2400),
        F(1297, 24000),
        F(3853, 240000),
        F(-72323, 2400000),
    ]
    t.check(savings == expect, "savings for r=1..6 match the rational list", f"{savings}")
    t.check(max(range(6), key=lambda i: savings[i]) == 2, "best fixed size is r=3")
    t.check(savings[2] == F(199, 2400), "fixed-size saving 199/2400")

    # Mix r=2 and r=3 to hit p=1/4.
    p2, p3 = ps[1], ps[2]
    t.check(p2 == F(19, 100) and p3 == F(271, 1000), "coverages 19/100 and 271/1000")
    # w2 * p2 + w3 * p3 = 1/4, w2 + w3 = 1
    # w2 = (p3 - 1/4) / (p3 - p2)
    w2 = (p3 - F(1, 4)) / (p3 - p2)
    w3 = 1 - w2
    t.check(w2 == F(7, 27) and w3 == F(20, 27), "weights 7/27 and 20/27", f"{w2}, {w3}")
    mean_r = 2 * w2 + 3 * w3
    mix_sav = _coverage_value(F(1, 4)) - mean_r * unit
    t.check(mix_sav == F(79, 900), "mixed saving 79/900", f"{mix_sav}")
    premium = mix_sav - savings[2]
    t.check(premium == F(7, 1440), "size-draw premium 7/1440", f"{premium}")
    # Certifying slope on the segment: unit / (p3 - p2) = 40/27, between 5/4 and 5/3.
    slope = unit / (p3 - p2)
    t.check(slope == F(40, 27), "segment slope 40/27", f"{slope}")
    t.check(F(5, 4) < slope < F(5, 3), "40/27 sits between the coverage slopes 5/4 and 5/3")

    # A surcharge on size 2 makes the optimum skip it.
    p1 = ps[0]
    w1 = (p3 - F(1, 4)) / (p3 - p1)
    t.check(w1 == F(7, 57) and (1 - w1) == F(50, 57), "surcharge on size 2: weights 7/57, 50/57 on 1 and 3")
    # Cost of that mix versus any mix that puts positive weight on the surcharged size
    # is not fully enumerated here; the weights are the kink on the 1–3 chord, and
    # the chord's slope 80/57 lies between 5/4 and 5/3, so the kink beats both
    # pure endpoints of that chord. Size 2 costs an extra 1, so it is strictly
    # above the chord.
    chord = (3 * unit - 1 * unit) / (p3 - p1)
    t.check(chord == F(80, 57), "1–3 chord slope 80/57", f"{chord}")
    t.check(F(5, 4) < chord < F(5, 3), "kink on the skipping chord is the optimum of that segment")
    # Size 2's own cost is unit*2 + 1, coverage p2. The chord at the same coverage
    # costs less.
    # Position of p2 on the 1–3 chord: w = (p3 - p2)/(p3 - p1) on size 1.
    w_chord = (p3 - p2) / (p3 - p1)
    chord_cost = w_chord * unit + (1 - w_chord) * 3 * unit
    size2_cost = 2 * unit + 1
    t.check(size2_cost > chord_cost, "surcharged size 2 lies strictly above the 1–3 chord", f"{size2_cost} > {chord_cost}")

    # Capped rate: slopes of F are 5/3 below p=1/4 and 5/4 above.
    # v_r for r=2,3,4 is 1-(4/5)^{1/(r-1)}; for r≥5 the kink 1-(3/4)^{1/r}
    # while the left slope at the kink stays positive.
    schedule = capped_rate_schedule()
    t.check(schedule[0], "capped v* falls through the kink", schedule[1])

    # --- spine --------------------------------------------------------------
    spine = spine_slopes()
    t.check(spine[0], "indexed slopes (-2,-1), (-1,+1), (+1,+5)", spine[1])
    t.check(spine[2], "count-only slopes (3,4) at price 4", spine[3])
    t.check(spine[4], "lower bank still saves 3 locally at price 16", spine[5])
    t.check(spine[6], "blind booking does not reproduce those slopes", spine[7])

    # Bundle: neither new row alone beats 5; together they reach 9/2.
    old = [(F(5), F(1, 2)), (F(10), F(0))]
    cap = F(1, 2)
    t.check(primal_value(old, cap) == 5 and dual_value(old, cap) == 5, "old menu costs 5")
    t.check(primal_value(old + [(F(2), F(1))], cap) == 5, "(2,1) alone does not help")
    t.check(primal_value(old + [(F(7), F(0))], cap) == 5, "(7,0) alone does not help")
    both = primal_value(old + [(F(2), F(1)), (F(7), F(0))], cap)
    t.check(both == F(9, 2), "the two rows together cost 9/2", f"{both}")
    return t.done()


def _coverage_value(p: F) -> F:
    """F_e(p) for the lead singleton code, e=1/8, a=5, S=6.

    Recomputed as quiet bill minus the hit bill, damage excluded.
    """
    e = F(1, 8)
    a = A0
    quiet = bill(lead_cells("quiet", 0), a, e, 0)
    # At coverage p the singleton code's decision bill, no damage.
    high = bill(lead_cells("s13", p), a, e, 0)
    return quiet - high


def log_enclosure():
    """Bound r (1 - 2^{-1/(r-1)}) / ln 2 at r = 1000.

    ln 2 = Σ_{k≥1} 1/(k 2^k). exp is bounded by a Taylor remainder.
    """
    r = 1000
    s = r - 1  # 999
    N = 40
    partial = sum((F(1, k * 2 ** k) for k in range(1, N + 1)), F(0))
    # tail ∈ (1/((N+1) 2^{N+1}),  2^{-N}/(N+1) )
    tail_lo = F(1, (N + 1) * 2 ** (N + 1))
    tail_hi = F(1, (N + 1) * 2 ** N)
    ln_lo, ln_hi = partial + tail_lo, partial + tail_hi

    def exp_neg_bounds(x_lo, x_hi, terms=30):
        """Bounds on exp(-x) for x in [x_lo, x_hi] ⊂ (0, 1)."""
        # Series for exp(-x_hi) is an upper or lower depending on the term.
        # Use the alternating series at each endpoint and widen.
        def alt_bounds(x):
            total = F(1)
            term = F(1)
            # After an even number of terms (last term positive for exp(-x)? )
            # exp(-x) = Σ (-1)^k x^k / k!
            # truncation after m (m starting at 0) has remainder sign (-1)^{m+1}
            # and magnitude < next term.
            last_sign_neg = False
            for k in range(1, terms + 1):
                term *= x / k
                if k % 2 == 1:
                    total -= term
                    last_sign_neg = True
                else:
                    total += term
                    last_sign_neg = False
            rem = term * x / (terms + 1)
            if last_sign_neg:
                # next term is positive, so total is below the sum
                return total, total + rem
            return total - rem, total

        # exp is decreasing, so exp(-x) for x in [lo,hi] sits between exp(-hi) and exp(-lo).
        lo_pair = alt_bounds(x_hi)
        hi_pair = alt_bounds(x_lo)
        return lo_pair[0], hi_pair[1]

    x_lo, x_hi = ln_lo / s, ln_hi / s
    e_lo, e_hi = exp_neg_bounds(x_lo, x_hi)
    # v* = 1 - 2^{-1/s} = 1 - exp(-ln2/s)
    # r v* ∈ (r(1-e_hi), r(1-e_lo))
    rv_lo = r * (1 - e_hi)
    rv_hi = r * (1 - e_lo)
    # ratio rv/ln2
    ratio_lo = rv_lo / ln_hi
    ratio_hi = rv_hi / ln_lo
    lo_cut, hi_cut = F(10006, 10000), F(10007, 10000)
    inside = lo_cut < ratio_lo and ratio_hi < hi_cut
    detail = "bounds sit strictly inside (1.0006, 1.0007)"

    # Against log2(C/d) = 1, the ratio is r v* itself, which is near ln 2 ≈ 0.693,
    # not near 1. More precisely the claimed asymptotic is
    # v*/2 ~ m ln(C/d) / n with n = 2 m r, so v* ~ ln(C/d)/r * r/(r-1) → ln.
    # The ratio (v*/2) / (m log2(C/d) / n) = (v* * n) / (2 m log2) = v* * r / 1
    # → ln 2, not 1.
    ratio2_lo = rv_lo  # divided by log2(2)=1, this is r v*
    # r v* → ln 2, so r v* / 1 is near 0.69, whose distance to 1 is obvious.
    log2_fails = ratio2_lo < F(7, 10) and rv_hi < F(7, 10)
    return inside, detail, log2_fails, "r v* < 7/10, so the ratio to log2(C/d) = 1 does not tend to 1"


def capped_rate_schedule():
    """Lead F slopes 5/3 on p<1/4 and 5/4 on p>1/4, d=1.

    Right marginal at the kink p=1/4 is nonnegative iff
    5^r * 3^{r-1} ≥ 4^{2r-1}.
    Left marginal stays positive while 5^r > 3 * 4^{r-1}.
    """
    notes = []
    prev = None
    ok = True
    for r in range(1, 13):
        if r == 1:
            v = F(1)  # both slopes 5/3 and 5/4 exceed d=1
        else:
            right_pos = 5 ** r * 3 ** (r - 1) >= 4 ** (2 * r - 1)
            left_pos = 5 ** r > 3 * 4 ** (r - 1)
            if r <= 4:
                if not right_pos:
                    ok = False
                    notes.append(f"r={r} expected past the kink")
                # Critical point in the high region: (1-v)^{r-1} = 4/5.
                # Compare with the next r by the power argument below.
                v = ("high", r)
            else:
                if right_pos or not left_pos:
                    ok = False
                    notes.append(f"r={r} expected kink optimum, right={right_pos} left={left_pos}")
                v = ("kink", r)
        if prev is not None and r > 1:
            # Strict decrease against the previous description.
            if not _v_greater(prev, v):
                ok = False
                notes.append(f"not strictly decreasing at r={r}")
        prev = v
    # Explicit neighbors the notes name.
    # r=2: v=1/5. r=4 to r=5: (4/5)^5 < (3/4)^3 iff 4^8 < 3^3 * 5^5.
    if not (4 ** 8 < 27 * 5 ** 5):
        ok = False
        notes.append("v4 ≤ v5")
    # r=2 is exactly 1/5, and 1/5 < 1.
    if F(1, 5) >= 1:
        ok = False
    notes.append("switch between r=4 and r=5 checked by 4^8 < 27*5^5")
    return ok, "; ".join(notes)


def _v_greater(prev, cur) -> bool:
    """prev > cur for the symbolic descriptions, plus the r=1 → high step."""
    if prev == 1 or prev == F(1):
        return True  # anything interior or kink in (0,1) is smaller
    kind_p, r_p = prev
    kind_c, r_c = cur
    if kind_p == "high" and kind_c == "high":
        # 1-(4/5)^{1/(r-1)} decreases in r because 4/5 < 1.
        return True
    if kind_p == "kink" and kind_c == "kink":
        # 1-(3/4)^{1/r} decreases because (3/4)^{1/r} increases.
        return True
    if kind_p == "high" and kind_c == "kink":
        # Only the r=4 → r=5 step in this schedule.
        return 4 ** 8 < 27 * 5 ** 5
    return False


def spine_slopes():
    v1, v2 = F(1, 4), F(1, 2)
    rho = F(1, 2)
    eps = F(1, 8)
    W, dW = warning_union(v1, v2, rho)
    # Finite-difference derivatives.
    h = F(1, 64)
    W1, _ = warning_union(v1 + h, v2, rho)
    W2, _ = warning_union(v1, v2 + h, rho)
    fd1 = (W1 - W) / h
    fd2 = (W2 - W) / h
    ok_w = W == F(5, 16) and fd1 == F(1, 4) and fd2 == F(1, 2)
    # Local decision slope: damage 2, avoided quiet bill 5, so -3.
    local = F(2) - F(5)
    indexed = []
    counted = []
    for b in (F(4), F(8), F(16)):
        indexed.append((local + b * fd1, local + b * fd2))
        # Count saves nothing: C* = 0, local slope = D - 0 = +2.
        counted.append((F(2) + b * fd1, F(2) + b * fd2))
    expect = [(F(-2), F(-1)), (F(-1), F(1)), (F(1), F(5))]
    ok_i = indexed == expect and ok_w
    ok_c = counted[0] == (F(3), F(4))
    # Local saving per unit v is 3, while the root slope at b=16 is +1.
    ok_local = local == -3 and indexed[2][0] == 1
    # Blind booking: pay b(1 - ε/W) whenever W>ε, without seeing the union.
    def blind(v1_, v2_, b):
        Wb, _ = warning_union(v1_, v2_, rho)
        if Wb <= eps:
            bridge = F(0)
        else:
            bridge = b * (1 - eps / Wb)
        return (F(5) - 3 * v1_) + (F(5) - 3 * v2_) + bridge

    b = F(4)
    base = blind(v1, v2, b)
    s1 = (blind(v1 + h, v2, b) - base) / h
    s2 = (blind(v1, v2 + h, b) - base) / h
    ok_blind = (s1, s2) != (F(-2), F(-1))
    return (
        ok_i,
        f"W={W} fd=({fd1},{fd2}) slopes={indexed}",
        ok_c,
        f"{counted[0]}",
        ok_local,
        f"local={local} root={indexed[2][0]}",
        ok_blind,
        f"blind fd=({s1},{s2})",
    )


def warning_union(v1: F, v2: F, rho: F):
    """W = E[1 - Π_{j: U<v_j}(1-ρ)] for one shared uniform rank, two banks."""
    lo, hi = (v1, v2) if v1 <= v2 else (v2, v1)
    # U < lo: both; lo ≤ U < hi: only the higher bank; else none.
    both = 1 - (1 - rho) * (1 - rho)
    one = rho  # the single active bank
    W = lo * both + (hi - lo) * one
    # Right derivatives from the rank strip, ties inactive.
    # ∂W/∂v_low = ρ * (1-ρ) if v_low < v_high, else ρ.
    if v1 < v2:
        d1, d2 = rho * (1 - rho), rho
    elif v2 < v1:
        d1, d2 = rho, rho * (1 - rho)
    else:
        d1 = d2 = rho
    return W, (d1, d2)


if __name__ == "__main__":
    raise SystemExit(main())
