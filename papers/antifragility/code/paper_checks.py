"""Checks added for the paper text, in exact arithmetic (fractions only).

Covers statements the independent scripts do not state directly:
  A. the two single-judge examples (neither sign is forced by feedback);
  B. the piecewise gain of the singleton code as a function of the price a of
     an exact answer (the deletion window), and its sign;
  C. the closed forms for the balanced and singleton gains at e <= 1/4, the
     piecewise-linear structure in e, and the sign pattern in the parent's risk q;
  D. the gain as a function of the exposure v at e = 1/8;
  E. the T1 certificate: G = min over {0} and the crossing prices, on random
     finite menus, with LP duality and the one-price upper bound;
  F. the canonical-code cost as a closed form against every partition;
  G. the lead numbers with and without the public lottery, as one table.
"""

from __future__ import annotations

import itertools
import random
from fractions import Fraction as F

from exact import Tally, crossings, dual_value, primal_value, set_partitions
from lead_reports import (
    A0,
    D,
    S,
    bill,
    deterministic_bill,
    error_allowance,
    lead_cells,
)


def gain(kind, p, a, e, d=D):
    quiet = bill(lead_cells("quiet", 0), a, e, 0)
    high = bill(lead_cells(kind, p), a, e, d * p)
    return quiet - high


# ---------------------------------------------------------------- A
def single_judge(t: Tally) -> None:
    # Z = 0, +-1 with probabilities 1-v, v/2, v/2.
    for v in (F(1, 4), F(1, 2), F(3, 4)):
        for gam in (F(1, 2), F(1), F(3)):
            total = F(0)
            for z, pz in ((0, 1 - v), (1, v / 2), (-1, v / 2)):
                astar = F(z) / (1 + gam)

                def cost(a, z=z):
                    return gam * a * a + (z - a) ** 2

                # Exact minimizer of a convex quadratic: check the neighbors.
                eps = F(1, 1000)
                assert cost(astar) < cost(astar + eps) and cost(astar) < cost(astar - eps)
                assert cost(astar) == gam * z * z / (1 + gam)
                total += pz * cost(astar)
            t.check(total == gam * v / (1 + gam), f"optimized cost is gamma v/(1+gamma) at v={v}, gamma={gam}")
    vs = [F(1, 4), F(1, 2), F(3, 4)]
    costs = [F(1, 1) * v / 2 for v in vs]  # gamma = 1
    t.check(costs[0] < costs[1] < costs[2], "gamma v/(1+gamma) rises with v: the judge is fragile")
    # Second judge: minimize 1 - a Z over a in {-1,0,1}.
    for v in (F(1, 4), F(1, 2), F(3, 4)):
        total = F(0)
        for z, pz in ((0, 1 - v), (1, v / 2), (-1, v / 2)):
            total += pz * min(1 - a * z for a in (-1, 0, 1))
        t.check(total == 1 - v, f"optimized cost is 1 - v at v={v}")
    t.check(F(1) - F(1, 2) < F(1) - F(1, 4), "1 - v falls with v: the judge gains from spread")


# ---------------------------------------------------------------- B
def deletion_window(t: Tally) -> None:
    p, e = F(1, 2), F(1, 8)

    def closed(a):
        if a <= 4:
            return a / 8 - F(1, 2)
        if a <= F(9, 2):
            return F(5, 16) * a - F(5, 4)
        return F(7, 48) * a - F(1, 2)

    bad = []
    for k in range(8, 81):  # a = k/16 from 1/2 to 5
        a = F(k, 16)
        g = gain("s13", p, a, e)
        if g != closed(a):
            bad.append((a, g, closed(a)))
    t.check(not bad, "singleton gain equals the three-piece formula for a in [1/2, 5] step 1/16", str(bad[:3]))
    t.check(closed(F(4)) == 0 and closed(F(9, 2)) == F(5, 32) and closed(F(5)) == F(11, 48),
            "formula values: 0 at a=4, 5/32 at a=9/2, 11/48 at a=5")
    # Sign: positive iff s > 3; zero at s = 3; negative below.
    ok = True
    for k in range(0, 161):
        s = F(k, 32)
        g = gain("s13", p, min(A0, 1 + s), e)
        ok &= (g > 0) == (s > 3) and (g == 0) == (s == 3) and (g < 0) == (s < 3)
    t.check(ok, "gain is >0, =0, <0 exactly as s >3, =3, <3 on s = k/32, 0 <= s <= 5")
    t.check(gain("s13", p, min(A0, 1 + F(3)), e) == 0, "gain is exactly 0 at s = 3")
    # Death probabilities at s>4 (audit strictly cheaper than deletion): forced only.
    t.check(p * F(1, 4) == F(1, 8), "forced death probability per named original: v/4 = 1/8")


# ---------------------------------------------------------------- C
def parent_forms(t: Tally) -> None:
    p, a = F(1, 2), A0
    bad = []
    for k in range(0, 13):  # e = k/48 up to 1/4
        e = F(k, 48)
        gb = gain("bal", p, a, e)
        gs = gain("s13", p, a, e)
        if gb != F(10, 3) * e - F(1, 2) or gs != F(1, 8) + F(5, 6) * e:
            bad.append((e, gb, gs))
    t.check(not bad, "balanced = (10/3)e - 1/2 and singleton = 1/8 + (5/6)e for e = k/48 <= 1/4", str(bad[:2]))
    t.check(F(10, 3) * F(3, 20) - F(1, 2) == 0, "balanced root at e = 3/20")
    # Piecewise linear in e, breakpoints {0,1/8,1/4,5/8,3/4}: values and midpoints.
    bps = [F(0), F(1, 8), F(1, 4), F(5, 8), F(3, 4)]
    vals = [gain("bal", p, a, e) for e in bps]
    lin = True
    for (e0, g0), (e1, g1) in zip(zip(bps, vals), zip(bps[1:], vals[1:])):
        mid = (e0 + e1) / 2
        lin &= gain("bal", p, a, mid) == (g0 + g1) / 2
        q1, q3 = e0 + (e1 - e0) / 4, e0 + 3 * (e1 - e0) / 4
        lin &= gain("bal", p, a, q1) == g0 + (g1 - g0) / 4
        lin &= gain("bal", p, a, q3) == g0 + 3 * (g1 - g0) / 4
    t.check(lin, "balanced gain is linear between the breakpoints 0, 1/8, 1/4, 5/8, 3/4", str(vals))
    t.check(vals[0] < 0 and vals[1] < 0 and vals[2] > 0 and vals[3] > 0 and vals[4] > 0,
            "signs at the breakpoints: -, -, +, +, +", str(vals))
    # e as a function of q is strictly decreasing from 3/4 at q=0 to 0 at q=3/8.
    def e_of_q(q):
        return error_allowance(q)

    qs = [F(k, 1000) for k in range(0, 375)]
    t.check(all(e_of_q(x) > e_of_q(y) for x, y in zip(qs, qs[1:])), "e(q) strictly decreases on [0, 3/8)")
    t.check(e_of_q(F(12, 37)) == F(3, 20), "e(12/37) = 3/20")
    # Singleton gain is positive at every breakpoint, hence on all of [0, 3/4].
    sv = [gain("s13", p, a, e) for e in bps]
    t.check(all(x > 0 for x in sv), "singleton gain positive at every breakpoint", str(sv))
    lin = True
    for (e0, g0), (e1, g1) in zip(zip(bps, sv), zip(bps[1:], sv[1:])):
        lin &= gain("s13", p, a, (e0 + e1) / 2) == (g0 + g1) / 2
    t.check(lin, "singleton gain is linear between the same breakpoints")


# ---------------------------------------------------------------- D
def exposure_curve(t: Tally) -> None:
    e, a = F(1, 8), A0
    ok = True
    for k in range(0, 25):  # v = k/48 <= 1/2... extend to 1
        v = F(k, 48)
        gb = gain("bal", v, a, e)
        want = 2 * v / 3 if v <= F(1, 4) else F(5, 12) - v
        ok &= gb == want
    t.check(ok, "balanced gain = 2v/3 on [0,1/4] and 5/12 - v after, on v = k/48 <= 1/2")
    ok = True
    prev = None
    for k in range(0, 49):
        v = F(k, 48)
        gs = gain("s13", v, a, e)
        ok &= prev is None or gs > prev
        prev = gs
    t.check(ok, "singleton gain strictly increases on v = k/48, 0 <= v <= 1")
    t.check(gain("s13", F(1), a, e) == F(17, 48), "singleton gain at v = 1 is 17/48")
    t.check(gain("bal", F(1), a, e) == F(5, 12) - 1, "balanced gain at v = 1 is -7/12")


# ---------------------------------------------------------------- E
def t1_random(t: Tally) -> None:
    rng = random.Random(20261214)
    trials, strict, over = 0, 0, 0
    bad = []
    for _ in range(3000):
        eps = F(rng.randint(1, 9), 10)

        def menu():
            rows = [(F(rng.randint(0, 12)), F(rng.randint(0, 10), 10)) for _ in range(rng.randint(2, 5))]
            return rows

        r0, r1 = menu(), menu()
        v0, v1 = primal_value(r0, eps), primal_value(r1, eps)
        d0, d1 = dual_value(r0, eps), dual_value(r1, eps)
        if v0 is None or v1 is None:
            continue
        trials += 1
        if v0 != d0 or v1 != d1:
            bad.append(("duality", r0, r1))
            continue
        G = v0 - v1
        p1 = [F(0)] + crossings(r1)

        def m1(lam):
            return min(j + lam * r for j, r in r1)

        formula = min(v0 + lam * eps - m1(lam) for lam in p1)
        if formula != G:
            bad.append(("G", r0, r1, G, formula))
        # Any single price gives an upper bound on G.
        for lam in [F(0), F(1), F(3), F(10)]:
            if v0 + lam * eps - m1(lam) < G:
                bad.append(("bound", lam))
        # Over-statement by the old supporting price lam0 (smallest optimal old price).
        cands = [F(0)] + crossings(r0)
        sup = [lam for lam in cands if min(j + lam * (r - eps) for j, r in r0) == v0]
        if sup:
            est = v0 + sup[0] * eps - m1(sup[0])
            if est > G:
                over += 1
        if G > 0:
            strict += 1
    t.check(not bad, f"T1 formula, LP duality and the one-price upper bound on {trials} random menus", str(bad[:2]))
    t.check(over > 0, f"an old supporting price overstated the saving in {over} of {trials} menus")
    t.check(strict > 0, f"G > 0 occurred in {strict} of {trials} menus")


# ---------------------------------------------------------------- F
def canonical_cost(t: Tally) -> None:
    rng = random.Random(7)
    bad = []
    count = 0
    for _ in range(400):
        n = rng.randint(2, 6)
        M = rng.randint(2, min(n, 4))
        w = [rng.randint(1, 9) for _ in range(n)]
        tot = sum(w)
        pi = sorted((F(x, tot) for x in w), reverse=True)
        a = F(rng.randint(1, 20), 4)
        T = F(rng.randint(0, 60), 4)
        best = None
        for part in set_partitions(n):
            if len(part) > M:
                continue
            cost = F(0)
            for block in part:
                z = sum(pi[i] for i in block)
                m = max(pi[i] for i in block)
                cost += min(a * z, T * (z - m))
            best = cost if best is None else min(best, cost)
        closed = min(a * (1 - sum(pi[: M - 1])), T * (1 - sum(pi[:M])))
        count += 1
        if best != closed:
            bad.append((pi, M, a, T, best, closed))
    t.check(not bad, f"min over partitions equals min(a(1-top M-1), T(1-top M)) on {count} random priors", str(bad[:1]))


# ---------------------------------------------------------------- G
def lottery_table(t: Tally) -> None:
    p, a, e = F(1, 2), A0, error_allowance()
    kinds = ("quiet", "s13", "bal", "count")
    lot = {k: bill(lead_cells(k, 0 if k == "quiet" else p), a, e, 0 if k == "quiet" else D * p) for k in kinds}
    det = {k: deterministic_bill(lead_cells(k, 0 if k == "quiet" else p), a, e, 0 if k == "quiet" else D * p) for k in kinds}
    t.check(lot == {"quiet": F(59, 12), "s13": F(75, 16), "bal": F(5), "count": F(65, 12)}, "lottery totals", str(lot))
    t.check(det == {"quiet": F(5), "s13": F(39, 8), "bal": F(5), "count": F(11, 2)}, "deterministic totals", str(det))
    t.check(det["count"] == 5 + F(1, 2), "deterministic count total 11/2 (audit everything plus damage)")


def main() -> int:
    t = Tally()
    for fn in (single_judge, deletion_window, parent_forms, exposure_curve, t1_random, canonical_cost, lottery_table):
        print(f"\n-- {fn.__name__}")
        fn(t)
    return t.done()


if __name__ == "__main__":
    raise SystemExit(main())
