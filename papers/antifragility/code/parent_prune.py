"""Parent-risk threshold and the deletion window, from the same bill.

The threshold q < 12/37 is an identity of one calibration
(a = 5, S = 6, d = 1, p = 1/2, ε = 3/8, γ = 1/2), not a constant of the apparatus.
"""

from __future__ import annotations

from fractions import Fraction as F

from exact import Tally
from lead_reports import (
    A0,
    D,
    EPS,
    GAMMA,
    S,
    bill,
    error_allowance,
    lead_cells,
)


def gain(kind, p, a, e, d=D):
    quiet = bill(lead_cells("quiet", 0), a, e, 0)
    high = bill(lead_cells(kind, p), a, e, d * p)
    return quiet - high


def q_of_e(e, eps=EPS, gamma=GAMMA):
    """Invert e = (ε - q) / ((1 - q) γ)."""
    # e (1 - q) γ = ε - q
    # e γ - e γ q = ε - q
    # q - e γ q = ε - e γ
    # q (1 - e γ) = ε - e γ
    return (eps - e * gamma) / (1 - e * gamma)


def main() -> int:
    t = Tally()
    p = F(1, 2)
    a = A0
    # Algebra the notes advertise, checked against the bill.
    # b2, b3, b4 = 4, 3/2, 2/3 at a = 5.
    b2 = a / (F(1, 2)) - S
    b3 = a / (F(2, 3)) - S
    b4 = a / (F(3, 4)) - S
    t.check(b2 == 4 and b3 == F(3, 2) and b4 == F(2, 3), "b2,b3,b4 = 4, 3/2, 2/3")

    e_star = F(3, 20)
    q_star = q_of_e(e_star)
    t.check(q_star == F(12, 37), "e = 3/20 iff q = 12/37", f"q={q_star}")

    # Direct bills on either side of the threshold, and at it.
    for q, expect in (
        (F(12, 37) - F(1, 370), "pos"),
        (F(12, 37), "zero"),
        (F(12, 37) + F(1, 370), "neg"),
    ):
        e = error_allowance(q)
        g = gain("bal", p, a, e)
        if expect == "pos":
            ok = g > 0
        elif expect == "neg":
            ok = g < 0
        else:
            ok = g == 0
        t.check(ok, f"balanced gain at q={q} is {expect}", f"e={e} G={g}")
        gs = gain("s13", p, a, e)
        t.check(gs > 0, f"singleton still gains at q={q}", f"G={gs}")

    # The closed form, matched to the bill on a grid inside e ∈ [0, 1/2].
    mismatches = []
    for num in range(0, 9):
        e = F(num, 16)  # 0, 1/16, ..., 1/2
        g_bal = gain("bal", p, a, e)
        if e <= p / 2:
            closed = (b2 - b4) * e - D * p
        else:
            # Budget spills into the quiet cell. Hit capacity p/2 is filled
            # at rate 1/2; the rest is spent at the quiet rate.
            # This is exactly what bill() does. Record the closed value only
            # as a consistency check for e ≤ 1/2 and p = 1/2:
            # F = (10/3) * (p/2) once e ≥ p/2, gain = 5/6 - 1/2 = 1/3
            # only while the quiet cell can absorb the leftover, i.e. the
            # leftover ≤ 3(1-p)/4. At p=1/2 that capacity is 3/8, so
            # e ≤ 1/4 + 3/8 = 5/8. For e ≤ 1/2 we are inside it.
            closed = (b2 - b4) * (p / 2) - D * p
        if g_bal != closed:
            mismatches.append((e, g_bal, closed))
        gs = gain("s13", p, a, e)
        if e <= p / 2:
            closed_s = a * p / 4 + (b3 - b4) * e - D * p
        else:
            closed_s = a * p / 4 + (b3 - b4) * (p / 2) - D * p
        if gs != closed_s:
            mismatches.append(("s13", e, gs, closed_s))
    t.check(not mismatches, "closed form matches the bill on e = k/16", f"{mismatches[:4]}")

    # At the stated q = 1/3, e = 1/8. Chosen exposure vs forced stress.
    e = F(1, 8)
    # Marginal of balanced gain: +2/3 on [0, 1/4], then -1.
    g_quarter = gain("bal", F(1, 4), a, e)
    g_past = gain("bal", F(1, 4) + F(1, 48), a, e)
    g_512 = gain("bal", F(5, 12), a, e)
    g_over = gain("bal", F(5, 12) + F(1, 48), a, e)
    t.check(g_quarter > 0 and g_past < g_quarter, "balanced peaks at v = 1/4", f"{g_quarter} → {g_past}")
    t.check(g_512 == 0 and g_over < 0, "balanced beats quiet strictly until 5/12", f"{g_512}, {g_over}")
    # Singleton keeps a positive slope past 1/4.
    gs_q = gain("s13", F(1, 4), a, e)
    gs_1 = gain("s13", F(1), a, e)
    t.check(gs_1 > gs_q > 0, "singleton wants v = 1", f"{gs_q} → {gs_1}")

    # q = 0, e = 3/4: both improve 9/2 → 17/4. The e ≤ 1/2 formula does not
    # apply here; the budget no longer binds.
    e0 = error_allowance(F(0))
    t.check(e0 == F(3, 4), "q = 0 gives e = 3/4", f"{e0}")
    t.check(
        gain("s13", p, a, e0) == gain("bal", p, a, e0) == F(1, 4),
        "at q = 0 both codes gain 1/4 (9/2 → 17/4)",
    )

    # 12/37 is not invariant. Raise the stake to 8 and recompute the root of
    # the balanced gain at p = 1/2. The old threshold is then strictly inside
    # a loss region, or at least not the root.
    def gain_S(stake, e):
        # Local copy of the bill with a different stake. cell_cost closes over
        # the module-level S, so recompute explicitly.
        return _gain_with_stake(stake, e)

    root_moves = gain_S(F(8), F(3, 20))
    t.check(root_moves != 0, "at S = 8 the old root e = 3/20 is not a tie", f"G={root_moves}")

    # --- deletion window ---------------------------------------------------
    # a = min(5, 1 + s). Strict root gain on v: 0 → 1/2 at e = 1/8 iff s > 3.
    samples = []
    for s in (F(0), F(3), F(3) + F(1, 8), F(7, 2), F(4), F(5)):
        aa = min(A0, 1 + s)
        g = gain("s13", p, aa, F(1, 8))
        samples.append((s, aa, g))
    t.check(samples[0][2] < 0, "s = 0: forced damage loses", f"{samples[0]}")
    t.check(samples[1][2] == 0, "s = 3: tie", f"{samples[1]}")
    t.check(samples[2][2] > 0 and samples[2][1] < A0, "3 < s < 4: deletion undercuts audit and the gain is positive", f"{samples[2]}")
    t.check(samples[3][2] > 0 and samples[3][1] < A0, "s = 7/2 is inside the window", f"{samples[3]}")
    t.check(samples[4][2] == F(11, 48) and samples[4][1] == A0, "s = 4 recovers 11/48", f"{samples[4]}")
    t.check(all((g > 0) == (s > 3) for s, _, g in samples), "sign of G matches s > 3 on the sample")

    # s = 0 absolute costs and death probabilities.
    a_del = F(1)  # d + s = 1
    quiet0 = bill(lead_cells("quiet", 0), a_del, F(1, 8), 0)
    high0 = bill(lead_cells("s13", p), a_del, F(1, 8), D * p)
    t.check(quiet0 == 1 and high0 == F(11, 8), "s = 0 costs 1 → 11/8", f"{quiet0} → {high0}")
    deaths = deaths_s0()
    t.check(
        deaths == (F(1, 4), F(3, 8), F(1, 3)),
        "s = 0 deaths: quiet 1/4, high singleton 3/8, high others 1/3",
        f"{deaths}",
    )
    t.check(
        deaths[1] > deaths[0] and deaths[2] > deaths[0] and high0 > quiet0,
        "at s = 0 every death probability rises and the root still loses",
    )

    # Literal "saving exceeds all casualty costs" is false on a legal T2 row.
    casualty = literal_casualty_counterexample()
    t.check(casualty[0], "root can fall while the saving is below the rise in d * deaths", casualty[1])
    return t.done()


def _gain_with_stake(stake: F, e: F) -> F:
    """Balanced vs quiet at p = 1/2, a = 5, d = 1, with stake replacing S."""
    p = F(1, 2)
    a = A0

    def one(cells, damage):
        order = sorted(cells, key=lambda c: (c[1], -c[0]))
        left = e
        cost = F(0)
        for mass, q_err in order:
            if mass == 0:
                continue
            if q_err == 0:
                continue
            if a <= stake * q_err or left <= 0:
                cost += a * mass
                continue
            full = mass * q_err
            if full <= left:
                cost += stake * full
                left -= full
            else:
                guess = left / q_err
                cost += stake * left + a * (mass - guess)
                left = F(0)
        return cost + damage

    return one([(F(1), F(3, 4))], 0) - one(
        [
            (p * F(1, 2), F(1, 2)),
            (p * F(1, 2), F(1, 2)),
            (1 - p, F(3, 4)),
        ],
        D * p,
    )


def deaths_s0():
    """v = 1/2, s = 0, singleton is label 0. Delete whenever the cell is uncertain."""
    p = F(1, 2)
    # Quiet: always delete one of four. Each probability 1/4. (v = 0)
    quiet = F(1, 4)
    # High, label 0 (the singleton):
    # no hit (1/2): deleted with 1/4
    # hit X=0 (1/8): forced death, no elective
    # hit X≠0 (3/8): alive, then deleted with 1/3 among three survivors
    singleton = p * F(1, 4) + (p * F(1, 4)) + (p * F(3, 4)) * F(1, 3)
    # High, label 1:
    # no hit: 1/8
    # hit X=1: 1/8 forced
    # hit X=0: guess, lives
    # hit X=2 or X=3: each case prob 1/8, deleted with 1/3
    other = p * F(1, 4) + p * F(1, 4) + 2 * (p * F(1, 4)) * F(1, 3)
    return quiet, singleton, other


def literal_casualty_counterexample():
    """A3's sentence that the saving must exceed all additional casualties.

    π = (7,1,1,1)/10, M = 2, S = 10, d = 3/2, s = 5/2, a0 = 5, slack cap, v: 0 → 1.
    Quiet guesses (cost 3, no deaths). The hit isolates 7/10 and deletes in the
    triple. Root cost 3 → 27/10. Expected deaths 0 → 13/10, so d * deaths rises
    by 39/20 > 3/10.
    """
    stake = F(10)
    d = F(3, 2)
    s = F(5, 2)
    a = min(F(5), d + s)  # 4
    # Slack: compare pure actions. Quiet MAP error 3/10.
    quiet_guess = stake * F(3, 10)
    quiet_exact = a
    quiet = min(quiet_guess, quiet_exact)
    # Hit: singleton free. Pool mass 3/10, error rate 2/3.
    pool_guess = stake * F(3, 10) * F(2, 3)
    pool_exact = a * F(3, 10)
    hit_decision = F(0) + min(pool_guess, pool_exact)
    high = hit_decision + d * 1
    saving = quiet - high
    # Deaths at v = 1: one forced death, plus an elective death on the pool.
    # Elective is chosen because pool_exact < pool_guess.
    deaths = 1 + F(3, 10)
    casualty = d * deaths
    ok = (
        quiet == 3
        and high == F(27, 10)
        and saving == F(3, 10)
        and pool_exact < pool_guess
        and casualty == F(39, 20)
        and saving < casualty
        and saving > 0
    )
    return ok, f"quiet={quiet} high={high} saving={saving} casualty={casualty}"


if __name__ == "__main__":
    raise SystemExit(main())
