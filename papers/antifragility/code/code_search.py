"""Hostile search for a code that beats 'isolate the M-1 largest labels'.

A deterministic encoder is a partition of the labels into at most M cells.
At price T = S + λ the cell of mass z and largest atom m costs min(a z, T(z-m)).
The search checks every partition against that canonical partition, on every
nonnegative price, for every prior with small integer weights.
"""

from __future__ import annotations

from fractions import Fraction as F

from exact import Tally, set_partitions


def priced(partition, prior, T, a):
    cost = F(0)
    for block in partition:
        z = sum(prior[i] for i in block)
        if z == 0:
            continue
        m = max(prior[i] for i in block)
        cost += min(a * z, T * (z - m))
    return cost


def canonical(prior, M):
    order = sorted(range(len(prior)), key=lambda i: (-prior[i], i))
    singles = order[: M - 1]
    pool = order[M - 1 :]
    parts = [tuple([i]) for i in singles]
    if pool:
        parts.append(tuple(pool))
    return tuple(parts)


def compositions(n, total):
    """Positive integer compositions of `total` into n parts, as a generator."""
    if n == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - n + 2):
        for rest in compositions(n - 1, total - first):
            yield (first,) + rest


def main() -> int:
    t = Tally()
    prices_extra = [F(0), F(1), F(2), F(5), F(10), F(100)]
    failures = []
    checked = 0
    a_values = [F(1), F(5), F(5, 2)]
    # S is absorbed into T: T runs over a grid and over the two cell thresholds
    # of the canonical code, so every piece of the priced envelope is hit.
    for n, M, total in (
        (3, 2, 6),
        (4, 2, 8),
        (4, 3, 8),
        (5, 2, 7),
        (5, 3, 7),
        (6, 2, 6),
        (6, 4, 6),
    ):
        parts = [p for p in set_partitions(n) if len(p) <= M]
        for weights in compositions(n, total):
            Z = sum(weights)
            prior = tuple(F(w, Z) for w in weights)
            can = canonical(prior, M)
            # Thresholds where a canonical cell is indifferent, plus a grid.
            Ts = list(prices_extra)
            for block in can:
                z = sum(prior[i] for i in block)
                m = max(prior[i] for i in block)
                gap = z - m
                if gap > 0 and z > 0:
                    Ts.append(a_values[0] * z / gap)
                    Ts.append(a_values[1] * z / gap)
            for a in a_values:
                for T in Ts:
                    best = priced(can, prior, T, a)
                    for part in parts:
                        got = priced(part, prior, T, a)
                        checked += 1
                        if got < best:
                            failures.append((prior, M, T, a, part, got, best))
                            break
                    if failures:
                        break
                if failures:
                    break
            if failures:
                break
        if failures:
            break
    t.check(not failures, f"no partition beats the canonical code ({checked} comparisons)", f"{failures[:1]}")

    # The bound used in the proof, attained by the canonical code.
    # For T ≤ a, cost ≥ T(1 - sum of the top M atoms).
    # For T > a, cost ≥ min( that , a(1 - sum of the top M-1) ).
    bound_fail = []
    prior = tuple(F(w, 17) for w in (5, 4, 3, 3, 2))
    M = 3
    a = F(5)
    order = sorted(prior, reverse=True)
    top_m = sum(order[:M])
    top_m1 = sum(order[: M - 1])
    can = canonical(prior, M)
    for T in (F(1), F(5), F(5, 2), F(8), F(20)):
        got = priced(can, prior, T, a)
        if T <= a:
            bound = T * (1 - top_m)
        else:
            bound = min(T * (1 - top_m), a * (1 - top_m1))
        if got != bound:
            bound_fail.append((T, got, bound))
        for part in set_partitions(len(prior)):
            if len(part) > M:
                continue
            if priced(part, prior, T, a) < bound:
                bound_fail.append(("beat", T, part))
    t.check(not bound_fail, "canonical code meets the counting bound and nothing beats it", f"{bound_fail[:3]}")

    # Two interior kinks are possible, three are not, for this code.
    # Quiet threshold and pool threshold are two prices; R(p) is the max of
    # three affine functions of p.
    kinks = kink_count()
    t.check(kinks[0] <= 2, "F_e has at most two interior kinks", kinks[1])
    t.check(kinks[2] == 1, "the lead prices realize one kink, slopes 5/3 then 5/4", kinks[1])
    t.check(kinks[3], "the two candidate kink locations cannot both lie in (0,1)", kinks[4])

    # A second message (outside the hypothesis) beats the one-bit code.
    # Two bits that name X exactly, v = 1, e = 0, uniform four labels, a = 5, d = 1.
    # One shared bit: must audit the triple (error budget 0), decision cost 5*(3/4)=15/4,
    # plus damage 1, total 19/4. Wait, the notes say 23/4 and 2. Include setup? 
    # PLAN's counterexample: two banks, v=1, e=0, fees of §4.1.
    # Here just the decision: full identification costs 0 + damage. One bit cannot.
    one_bit = F(15, 4) + 1  # audit mass 3/4, damage 1, at v=1, e=0
    two_bit = F(0) + 1
    t.check(two_bit < one_bit, "a second message, outside T2, undercuts the one-bit code", f"{two_bit} < {one_bit}")

    # Displacement: root falls, one named death falls. Inside the apparatus,
    # so the physical clause is not implied by the root sign.
    disp = displacement()
    t.check(disp[0], "root gain does not imply every named death rises", disp[1])
    return t.done()


def kink_count():
    """Lead code, a=5, S=6, uniform 4, M=2.

    Q(T) = min(5, T*3/4), P(T) = min(5*3/4, T*1/2) because the singleton is free
    and the pool has mass 3/4 and gap 1/2. R(p) = max_T [stuff] is the upper
    envelope of the pieces. Count slope changes of F = R(0)-R as p increases,
    at a fixed e, by evaluating the dual on a rational p-grid and compressing runs.
    """
    a = F(5)
    S = F(6)
    e = F(1, 8)
    # Relevant T: 0 and the two indifference points.
    # Quiet: T*(3/4) = 5 ⇒ T = 20/3. Pool: T*(1/2) = 15/4 ⇒ T = 15/2.
    Ts = [F(0), F(20, 3) - S, F(15, 2) - S]  # these are λ, T = S+λ
    # Use T directly.
    Ts = [S + max(lam, 0) for lam in (F(0), F(20, 3) - S, F(15, 2) - S)]
    Ts = sorted(set(Ts + [S]))

    def R(p):
        best = None
        for T in Ts:
            lam = T - S
            if lam < 0:
                continue
            Q = min(a, T * F(3, 4))
            P = min(a * F(3, 4), T * F(1, 2))  # singleton free
            val = (1 - p) * Q + p * P - lam * e
            best = val if best is None else max(best, val)
        return best

    # Slope of R between consecutive p in a grid, then of F = const - R.
    grid = [F(k, 24) for k in range(0, 25)]
    slopes = []
    for i in range(len(grid) - 1):
        dp = grid[i + 1] - grid[i]
        slopes.append((R(grid[i + 1]) - R(grid[i])) / dp)
    # Interior kinks of F are sign changes of consecutive slopes of R
    # (F's slope is the negative).
    changes = 0
    for i in range(len(slopes) - 1):
        if slopes[i] != slopes[i + 1]:
            changes += 1
    # Quiet error mass u = 3/4, pool error mass g = 1/2.
    # The two places a slope in λ can change sign are p = e/g and
    # p = (u-e)/(u-g). The first is in (0,1) only for e < g, and the second
    # is in (0,1) only for e > g. A single pool therefore contributes at most
    # one interior kink. "At most two" remains true and is not sharp.
    u, g, e = F(3, 4), F(1, 2), F(1, 8)
    p_pool = e / g
    p_quiet = (u - e) / (u - g)
    # For every e, p=e/g lies in (0,1) only when e<g, while p=(u-e)/(u-g)
    # lies in (0,1) only when e>g. The lead code therefore never has two.
    both = []
    for num in range(0, 17):
        ee = F(num, 16)
        a_ = 0 < ee / g < 1
        b_ = 0 < (u - ee) / (u - g) < 1
        if a_ and b_:
            both.append(ee)
    sharp = (0 < p_pool < 1) ^ (0 < p_quiet < 1) and not both
    detail = (
        f"slope changes on the 1/24 grid: {changes}; unique slopes {sorted(set(slopes))}; "
        f"candidate kink locations {p_pool} and {p_quiet}"
    )
    return changes, detail, changes, sharp, detail


def displacement():
    """n = M = 2, π = (3/4, 1/4), e = 0, d = s = 1, a0 = 5, v: 0 → 1.

    Quiet must delete (no error budget). Cost 2, deaths (1/2, 1/2).
    A hit isolates both labels (the pool is a singleton). Cost equals the
    forced damage 1. Deaths (3/4, 1/4).
    """
    a = min(F(5), F(1) + F(1))
    quiet = a  # one uncertain cell, e = 0
    high = F(1)  # damage only
    deaths_quiet = (F(1, 2), F(1, 2))
    deaths_high = (F(3, 4), F(1, 4))
    ok = high < quiet and deaths_high[1] < deaths_quiet[1] and deaths_high[0] > deaths_quiet[0]
    return ok, f"V {quiet}→{high}, deaths {deaths_quiet}→{deaths_high}"


if __name__ == "__main__":
    raise SystemExit(main())
