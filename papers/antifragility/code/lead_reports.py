"""Lead numerical claims, re-derived from the decision problem.

Calibration stated in PLAN.md §4, not taken from the Astra oracles:

    n = 4 uniform labels, one bank, one payload bit on a hit,
    S = 6, audit a0 = 5, forced damage d = 1 per hit,
    background breach q = 1/3, error breach γ = 1/2, root cap ε = 3/8,
    move v: 0 → 1/2.

Error allowance e = (ε - q) / ((1 - q) γ). A cell of mass z and MAP error
rate q may be guessed on a fraction of its mass. Guessing costs S per unit
of error and exact service costs a per unit mass. The public lottery is the
fractional guess. Deterministic decoding is the same program with the
fraction forced to 0 or 1.
"""

from __future__ import annotations

from fractions import Fraction as F

from exact import Tally


S = F(6)
A0 = F(5)
D = F(1)
V_LO = F(0)
V_HI = F(1, 2)
Q_BG = F(1, 3)
GAMMA = F(1, 2)
EPS = F(3, 8)


def error_allowance(q=Q_BG, eps=EPS, gamma=GAMMA) -> F:
    return (eps - q) / ((1 - q) * gamma)


def cell_cost(mass, q_err, a, e_budget):
    """Spend the error budget on this cell. Return (cost, error_used, guess_mass).

    Exact service is weakly preferred on a cost tie (q_err >= a/S), which is
    the death-minimizing side when exact service is deletion. The caller can
    flip ties.
    """
    if mass == 0:
        return F(0), F(0), F(0)
    if q_err == 0:
        return F(0), F(0), mass  # certain guess, free
    # Saving per unit error versus exact service: a/q - S. Nonpositive ⇒ exact.
    if a <= S * q_err or e_budget <= 0:
        return a * mass, F(0), F(0)
    full_err = mass * q_err
    if full_err <= e_budget:
        return S * full_err, full_err, mass
    guess = e_budget / q_err
    return S * e_budget + a * (mass - guess), e_budget, guess


def bill(cells, a, e, damage):
    """cells: list of (mass, error_rate), best first (lowest error rate)."""
    order = sorted(cells, key=lambda c: (c[1], -c[0]))
    left = e
    cost = F(0)
    for mass, q_err in order:
        c, used, _ = cell_cost(mass, q_err, a, left)
        cost += c
        left -= used
    return cost + damage


def lead_cells(kind, p):
    """Unconditional masses at coverage p. kind in {quiet, s13, bal, count}."""
    if kind == "quiet":
        return [(F(1), F(3, 4))]
    if kind == "count":
        # Hit indicator only: posterior stays uniform on a hit and off it.
        return [(p, F(3, 4)), (1 - p, F(3, 4))]
    if kind == "s13":
        return [
            (p * F(1, 4), F(0)),
            (p * F(3, 4), F(2, 3)),
            (1 - p, F(3, 4)),
        ]
    if kind == "bal":
        # Two cells, not one. A fractional guess can merge them; a deterministic
        # decoder cannot, because it may guess one pair and audit the other.
        return [
            (p * F(1, 2), F(1, 2)),
            (p * F(1, 2), F(1, 2)),
            (1 - p, F(3, 4)),
        ]
    raise KeyError(kind)


def unaudited_accuracy(kind) -> F:
    """MAP accuracy on a hit, before any audit."""
    if kind == "s13":
        return F(1, 4) * 1 + F(3, 4) * F(1, 3)
    if kind == "bal":
        return F(1, 2)
    raise KeyError(kind)


def deterministic_bill(cells, a, e, damage):
    """Each cell is fully guessed or fully exact. Feasible iff error ≤ e.

    Prefer the feasible assignment of minimum cost. 2^{n} is tiny.
    """
    n = len(cells)
    best = None
    for mask in range(1 << n):
        err = F(0)
        cost = F(0)
        ok = True
        for i, (mass, q_err) in enumerate(cells):
            if mask >> i & 1:
                if q_err == 0:
                    continue
                err += mass * q_err
                cost += S * mass * q_err
            else:
                cost += a * mass
        if err <= e:
            best = cost if best is None else min(best, cost)
    if best is None:
        return None
    return best + damage


def entropy_gap():
    """H2(1/4) < 1 iff (4/3)^3 < 4, since 4 H < 4 follows from 4*(4/3)^3 < 16."""
    return F(4) * (F(4, 3) ** 3) < 16


def main() -> int:
    t = Tally()
    e = error_allowance()
    t.check(e == F(1, 8), "error allowance e = 1/8", f"e={e}")
    bank = (EPS - Q_BG) / (1 - Q_BG)
    t.check(bank == F(1, 16), "bank breach allowance 1/16", f"{bank}")

    a = A0  # s ≥ 4, deletion does not undercut audit
    p = V_HI
    damage = D * p

    quiet = bill(lead_cells("quiet", 0), a, e, 0)
    s13 = bill(lead_cells("s13", p), a, e, damage)
    bal = bill(lead_cells("bal", p), a, e, damage)
    count = bill(lead_cells("count", p), a, e, damage)
    t.check(quiet == F(59, 12), "quiet total 59/12", f"{quiet}")
    t.check(s13 == F(75, 16), "singleton/triple total 75/16", f"{s13}")
    t.check(bal == 5, "balanced total 5", f"{bal}")
    t.check(count == F(65, 12), "count/scramble total 65/12", f"{count}")
    g13 = quiet - s13
    gbal = quiet - bal
    gcount = quiet - count
    t.check(g13 == F(11, 48), "singleton saving 11/48", f"{g13}")
    t.check(gbal == F(-1, 12), "balanced saving -1/12", f"{gbal}")
    t.check(gcount == F(-1, 2), "count saving -1/2", f"{gcount}")
    t.check(
        unaudited_accuracy("s13") == unaudited_accuracy("bal") == F(1, 2),
        "both codes have unaudited hit accuracy 1/2",
    )
    t.check(entropy_gap(), "H2(1/4) < 1 by (4/3)^3 < 4")

    # Fee per hit: saving / v, strict.
    t.check(g13 / p == F(11, 24), "link value 11/24 per hit", f"{g13 / p}")
    # At exactly 11/24 the move ties; one unit below it is a strict gain.
    fee = F(11, 24)
    t.check(quiet - (s13 + fee * p) == 0, "fee 11/24 ties the move")
    t.check(quiet - (s13 + (fee - F(1, 24)) * p) > 0, "fee 10/24 still gains")

    # No cap: guess every cell with q < a/S. Both binary codes cost 17/4.
    big = F(1)  # more error than a full guess can use
    q_free = bill(lead_cells("quiet", 0), a, big, 0)
    s13_free = bill(lead_cells("s13", p), a, big, damage)
    bal_free = bill(lead_cells("bal", p), a, big, damage)
    t.check(q_free == F(9, 2), "uncapped quiet 9/2", f"{q_free}")
    t.check(
        s13_free == bal_free == F(17, 4),
        "uncapped codes tie at 17/4",
        f"s13={s13_free} bal={bal_free}",
    )
    t.check(q_free - s13_free == F(1, 4), "uncapped each code gains 1/4")

    # Same accuracy, same sign, once the cap stops binding. Opposite signs
    # are not a property of accuracy alone.
    t.check(
        q_free - s13_free > 0 and q_free - bal_free > 0,
        "without the cap both codes gain (not opposite signs)",
    )

    # Deterministic decoder: the -1/12 loss becomes a tie, gain shrinks to 1/8.
    dq = deterministic_bill(lead_cells("quiet", 0), a, e, 0)
    ds = deterministic_bill(lead_cells("s13", p), a, e, damage)
    db = deterministic_bill(lead_cells("bal", p), a, e, damage)
    t.check(dq == 5 and ds == F(39, 8) and db == 5, "no-coin totals 5, 39/8, 5", f"{dq}, {ds}, {db}")
    t.check(dq - db == 0, "no-coin balanced ties quiet (the loss needs a coin)")
    t.check(dq - ds == F(1, 8), "no-coin singleton gain is 1/8, not 11/48")

    # Death probabilities with no elective deletion: each label +v/4 = +1/8.
    t.check(p * F(1, 4) == F(1, 8), "each named death probability rises by 1/8")

    # Tie-break counterexample. At s = 4, deletion costs 5 = audit.
    # An optimal quiet plan may delete the unaudited mass 5/6.
    # Guess mass at quiet: error 1/8 at rate 3/4 ⇒ mass (1/8)/(3/4) = 1/6.
    exact_mass = 1 - F(1, 6)
    t.check(exact_mass == F(5, 6), "quiet exact mass 5/6")
    per_quiet = exact_mass / 4
    per_high = p / 4  # forced only, if the tie selects audit
    t.check(per_quiet == F(5, 24) and per_high == F(1, 8), "5/24 vs 1/8")
    t.check(
        per_quiet > per_high and g13 > 0,
        "deleting on the quiet tie reverses every death sign; root still saves 11/48",
    )
    return t.done()


if __name__ == "__main__":
    raise SystemExit(main())
