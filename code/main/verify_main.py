#!/usr/bin/env python3
"""Recompute every number in papers/main/main.tex.

Exact claims use rational arithmetic. The three heat rows are quadrature of the
curves defined in Papers 1 and 2, compared with the digits printed in the table.
The script imports only the standard library.

Run from the repository root:

    python3 code/main/verify_main.py

Exit 0 and the line MAIN CHECKS PASS mean every check held.
"""
from __future__ import annotations

import math
import os
import re
import sys
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX = os.path.join(ROOT, "papers", "main", "main.tex")

# Words the paper is not allowed to use. Checked on the source, comments included,
# after stripping math-mode control words that are not these words.
BANNED = re.compile(r"\b(first|novel|laws?)\b", re.I)


def pc(mask: int) -> int:
    return mask.bit_count()


def submasks(mask: int):
    s = mask
    while True:
        yield s
        if s == 0:
            break
        s = (s - 1) & mask


def minimal_blocks(Fv, S: int, n: int, r: int):
    rest = ((1 << n) - 1) ^ S
    improving = []
    for t in submasks(rest):
        if t and pc(t) <= r and Fv[S | t] > Fv[S]:
            improving.append(t)
    improving.sort(key=lambda m: (pc(m), m))
    minimal = []
    for B in improving:
        if any((Bp & B) == Bp for Bp in minimal):
            continue
        minimal.append(B)
    return minimal


def r_star(Fv, O: int) -> int:
    if O == 0:
        return 0
    out = 0
    for S in submasks(O):
        if S == O:
            continue
        best = None
        for B in submasks(O ^ S):
            if B and Fv[S | B] > Fv[S]:
                k = pc(B)
                if best is None or k < best:
                    best = k
        if best is None:
            raise AssertionError("proper subset of a maximizer has no improving block")
        out = max(out, best)
    return out


def smallest_maximizer(Fv):
    mx = max(Fv)
    O = None
    for s, val in enumerate(Fv):
        if val == mx:
            O = s if O is None else (O & s)
    return O, mx


def technology(rows, W: F) -> F:
    return min(c + W * d for c, d in rows)


def savings_table(n, w, h, rows, L):
    b = [technology(rows, w[i]) for i in range(n)]
    Fv = [F(0)] * (1 << n)
    for mask in range(1, 1 << n):
        stake = sum((w[i] for i in range(n) if mask & (1 << i)), F(0))
        credit = sum((b[i] - h[i] for i in range(n) if mask & (1 << i)), F(0))
        Fv[mask] = credit - technology(rows, stake) - L(mask)
    return Fv, b


def walk(Fv, n, r):
    """Every legal path. Returns the set of terminal masks and the imputations seen."""
    ends = set()
    imputations = []

    def rec(S, y):
        blocks = minimal_blocks(Fv, S, n, r)
        if not blocks:
            ends.add(S)
            imputations.append((S, y[:]))
            return
        for B in blocks:
            delta = Fv[S | B] - Fv[S]
            share = delta / pc(B)
            y2 = y[:]
            for i in range(n):
                if B & (1 << i):
                    y2[i] = share
            rec(S | B, y2)

    rec(0, [F(0)] * n)
    return ends, imputations


def core_holds(y, S, Fv) -> bool:
    total = sum(y[i] for i in range(S.bit_length()) if S & (1 << i))
    # n may exceed bit_length of S; use len(y)
    total = sum(y[i] for i in range(len(y)) if S & (1 << i))
    if total != Fv[S]:
        return False
    for T in submasks(S):
        part = sum(y[i] for i in range(len(y)) if T & (1 << i))
        if part < Fv[T]:
            return False
    return True


def check_four_user(bad):
    n = 4
    w = [F(6)] * n
    h = [F(1, 2)] * n
    # Blind row (0, 1/2). Ex ante cap 1/8 admits the accurate service, charge 5
    # and loss 0 with ruin flag 1/4, on at most half the draws: row (5/2, 1/4).
    rows = [(F(0), F(1, 2)), (F(5, 2), F(1, 4))]
    if technology(rows, F(6)) != 3:
        bad.append("singleton technology cost")
    Fv, b = savings_table(n, w, h, rows, lambda S: F(0))
    by_size = {}
    for m in range(1, 5):
        mask = (1 << m) - 1
        by_size[m] = Fv[mask]
    expect = {1: F(-1, 2), 2: F(-1, 2), 3: F(1, 2), 4: F(3, 2)}
    if by_size != expect:
        bad.append(("four-user savings", by_size))
    # Closed form in the paper: (1/2)(3m-5)_+ - m/2.
    for m, val in expect.items():
        closed = F(1, 2) * max(3 * m - 5, 0) - F(m, 2)
        if closed != val:
            bad.append(("closed form", m, closed, val))
    O, mx = smallest_maximizer(Fv)
    if O != (1 << n) - 1 or mx != F(3, 2) or r_star(Fv, O) != 3:
        bad.append(("no-toll width", O, mx, r_star(Fv, O) if O else None))
    ends2, _ = walk(Fv, n, 2)
    ends3, imps = walk(Fv, n, 3)
    if ends2 != {0} or ends3 != {(1 << n) - 1}:
        bad.append(("no-toll terminals", ends2, ends3))
    # One documented imputation: a triple at 1/6 each, then the last user at 1.
    found = False
    for S, y in imps:
        if S != (1 << n) - 1:
            bad.append(("path left the grand club", S))
            break
        if not core_holds(y, S, Fv):
            bad.append(("core", y))
            break
        if any(b[i] - y[i] < 0 for i in range(n)):
            bad.append(("negative price", y))
            break
        if sorted(y) == [F(1, 6), F(1, 6), F(1, 6), F(1)]:
            found = True
            if b[0] - F(1, 6) != F(17, 6):
                bad.append("payment 17/6")
    if not found:
        bad.append(("missing 1/6 imputation", [y for _, y in imps]))

    # Toll 2/5 on each of two branches that cover disjoint pairs.
    def L_toll(S, left=0b0011, right=0b1100):
        return F(2, 5) * ((1 if S & left else 0) + (1 if S & right else 0))

    Ft, bt = savings_table(n, w, h, rows, L_toll)
    inside = 0b0011
    cross = 0b0101  # one user from each branch
    if Ft[inside] != F(-9, 10) or Ft[cross] != F(-13, 10):
        bad.append(("pair tolls", Ft[inside], Ft[cross]))
    if Ft[0b0111] != F(-3, 10) or Ft[(1 << n) - 1] != F(7, 10):
        bad.append(("toll savings", Ft[0b0111], Ft[(1 << n) - 1]))
    if Ft[0] != 0:
        bad.append("empty toll saving")
    # Cash once the club of four uses (5/2, 1/4): staked loss 6/4 = 3/2.
    # All-in 17/6 and 2; cash 4/3 and 1/2; total cash 9/2.
    if F(17, 6) - F(3, 2) != F(4, 3) or F(2) - F(3, 2) != F(1, 2):
        bad.append("cash shares")
    if 3 * F(4, 3) + F(1, 2) != F(9, 2):
        bad.append("cash total")
    Ot, _ = smallest_maximizer(Ft)
    if Ot != (1 << n) - 1 or r_star(Ft, Ot) != 4:
        bad.append(("toll width", Ot, r_star(Ft, Ot)))
    ends_t, _ = walk(Ft, n, 3)
    ends_t4, _ = walk(Ft, n, 4)
    if ends_t != {0} or ends_t4 != {(1 << n) - 1}:
        bad.append(("toll terminals", ends_t, ends_t4))

    # Per-draw cap: the accurate row is absent.
    rows_draw = [(F(0), F(1, 2))]
    Fd, _ = savings_table(n, w, h, rows_draw, lambda S: F(0))
    if any(Fd[m] != -F(pc(m), 2) for m in range(1 << n)):
        bad.append(("per-draw", Fd))
    Od, md = smallest_maximizer(Fd)
    if Od != 0 or md != 0 or r_star(Fd, Od) != 0:
        bad.append(("per-draw width", Od, md))


def check_breaks(bad):
    # Weak gain adds a neutral member. Strict gain stops at the smallest maximizer.
    Fv = [F(0), F(1), F(0), F(1)]  # empty, {1}, {2}, {1,2} with bit 0 = user 1
    O, _ = smallest_maximizer(Fv)
    if O != 0b01 or r_star(Fv, O) != 1:
        bad.append(("weak-gain strict width", O))
    # A non-strict step would accept {2} from {1}, since F stays 1.
    if not (Fv[0b11] >= Fv[0b01] and Fv[0b11] == Fv[0b01]):
        bad.append("weak-gain tie")

    # Network counterexample, outside supermodularity. Two terminal pairs.
    # Users 1,2,3 as bits 0,1,2.
    n = 3
    G = [F(0)] * 8
    G[0b001] = F(0)  # {1}
    G[0b010] = F(0)  # {2}
    G[0b100] = F(0)  # {3}
    G[0b011] = F(1)  # {1,2}
    G[0b110] = F(1)  # {2,3}
    G[0b101] = F(-2)  # {1,3}
    G[0b111] = F(-1)
    ends, _ = walk(G, n, 2)
    if ends != {0b011, 0b110}:
        bad.append(("network terminals", ends))

    # Core extension. Dues 0, 0, 10. C(W)=min(W,1). O is the unpaid pair.
    w = [F(1)] * 3
    h = [F(0), F(0), F(10)]
    rows = [(F(0), F(1)), (F(1), F(0))]
    Fv, b = savings_table(3, w, h, rows, lambda S: F(0))
    O, mx = smallest_maximizer(Fv)
    if O != 0b011 or mx != 1 or Fv[0b111] != -8:
        bad.append(("core gap", O, mx, Fv[0b111], Fv))
    ends, imps = walk(Fv, 3, 3)
    if ends != {O}:
        bad.append(("core gap terminal", ends))
    for S, y in imps:
        if y != [F(1, 2), F(1, 2), F(0)]:
            bad.append(("core gap imputation", y))
        if sum(y) != Fv[O] or sum(y) == Fv[0b111]:
            bad.append("zero extension is not a core vector of the whole set")

    # Five users. C(W)=min(W, 3/2). Toll 5/2 on one triple. Opening width 2, r_*=3.
    n = 5
    w = [F(1)] * n
    h = [F(0)] * n
    rows = [(F(0), F(1)), (F(3, 2), F(0))]
    triple = 0b11100
    outside = 0b00011

    def L_of(S, triple=triple):
        return F(5, 2) if S & triple else F(0)

    Fv, _ = savings_table(n, w, h, rows, L_of)
    O, _ = smallest_maximizer(Fv)
    opening = minimal_blocks(Fv, 0, n, n)
    if O != (1 << n) - 1 or opening != [outside] or r_star(Fv, O) != 3:
        bad.append(("later wider", O, opening, r_star(Fv, O)))
    if Fv[outside] != F(1, 2) or Fv[(1 << n) - 1] != 1:
        bad.append(("later wider values", Fv[outside], Fv[-1]))
    # From the outside pair the only improving block inside the complement has size 3.
    rest = ((1 << n) - 1) ^ outside
    sizes = [pc(B) for B in submasks(rest) if B and Fv[outside | B] > Fv[outside]]
    if not sizes or min(sizes) != 3:
        bad.append(("later cut", sizes))

    # Unanimity: 1 on every set containing user 1, plus 2 on the full set.
    n = 3
    U = [F(0)] * 8
    for mask in range(8):
        if mask & 1:
            U[mask] = F(1)
    U[0b111] = F(3)
    opening = minimal_blocks(U, 0, n, n)
    O, _ = smallest_maximizer(U)
    if opening != [0b001] or O != 0b111 or r_star(U, O) != 2:
        bad.append(("unanimity", opening, O, r_star(U, O)))


def check_not_necessary(bad):
    """Supermodularity is not necessary for a single terminal club."""
    n = 3
    G = [F(0)] * 8
    G[0b011] = F(1)       # {1,2}
    G[0b111] = F(-1)      # {1,2,3}
    if G[0b011] + G[0b100] <= G[0b111] + G[0]:
        bad.append("counterexample unexpectedly supermodular")
    for r in range(0, n + 1):
        ends, _ = walk(G, n, r)
        if len(ends) != 1:
            bad.append(("necessity counterexample", r, ends))
    if walk(G, n, 2)[0] != {0b011}:
        bad.append(("width-2 terminal", walk(G, n, 2)[0]))


def check_dual(bad):
    """Rows (2, 0) and (0, 1), cap 1/2. Primal value is 1, not 2."""
    rows = [(F(2), F(0)), (F(0), F(1))]
    eps = F(1, 2)
    # Weight p on the risky row. Cost 2(1-p), risk p <= 1/2. Minimum cost is 1.
    primal = min(F(2) * (1 - p) for p in (F(0), eps))
    if primal != 1:
        bad.append(("primal", primal))

    def dual_at(lam):
        return min(J + lam * r for J, r in rows) - lam * eps

    # The maximum of the correct dual is 1, attained at lambda = 2.
    best = max(dual_at(lam) for lam in (F(0), F(1), F(2), F(4)))
    if best != 1 or dual_at(F(2)) != 1:
        bad.append(("correct dual", best, dual_at(F(2))))

    def wrong_at(lam):
        return max(J + lam * (eps - r) for J, r in rows)

    # Minimizing the maximization dual does not recover the primal.
    wrong = min(wrong_at(lam) for lam in (F(0), F(2), F(4)))
    if wrong == primal:
        bad.append(("wrong dual accidentally agrees", wrong))


def check_interface(bad):
    # Stake mismatch.
    def cost(plans, slope):
        return min(c + slope * q for q, c in plans)

    noisy = [(F(1, 2), F(0)), (F(0), F(3))]
    only = [(F(1, 2), F(0))]
    if cost(noisy, 2) != 1 or cost(only, 2) != 1:
        bad.append("slope 2")
    if cost(noisy, 10) != 3 or cost(only, 10) != 5:
        bad.append("slope 10")
    # Passing the slope-2 winner (the noisy plan) into slope 10.
    if F(0) + 10 * F(1, 2) != 5:
        bad.append("exported winner")

    # Common versus exclusive. Cap 1/4 on joint blackout.
    # Common blackout 1/2 is infeasible. Exclusive blackout 0 is feasible at charge 2.
    if not (F(1, 2) > F(1, 4) and F(0) <= F(1, 4)):
        bad.append("blackout cap")

    # Nonrectangular menu. Legal minimum is 10. The product prices (1, 0) at 1.
    legal = {(1, 1): F(1), (0, 0): F(0)}
    parent = {(1, 1): F(10), (0, 0): F(10), (1, 0): F(0), (0, 1): F(10)}
    legal_min = min(c + parent[p] for p, c in legal.items())
    if legal_min != 10 or (1, 0) in legal:
        bad.append("nonrectangular")
    if F(1) + parent[(1, 0)] != 1:
        bad.append("product price")

    # Charge counted once.
    if F(1) + F(0) != 1 or F(1) + F(1) != 2:
        bad.append("double count")

    # Quiet (1/2, 0) or copy (0, 1).
    plans = [(F(1, 2), F(0)), (F(0), F(1))]
    if cost(plans, 4) != 1 or cost(plans, 1) != F(1, 2):
        bad.append(("tiny", cost(plans, 4), cost(plans, 1)))
    if F(0) + 4 * F(1, 2) != 2:
        bad.append("exported quiet plan")


def check_antifragility(bad):
    # Informed quadratic tracker. a = X/(1+gamma), cost = gamma X^2 / (1+gamma).
    gamma = F(3)
    # Realized cost, then the general expectation gamma E[X^2] / (1+gamma).
    X = F(5)
    a = X / (1 + gamma)
    cost = gamma * a * a + (X - a) * (X - a)
    if cost != gamma * X * X / (1 + gamma):
        bad.append(("quadratic identity", cost))
    # X constant at 1, gamma 1: variance 0, but the cost is 1/2, not 0.
    a1 = F(1) / (1 + 1)
    cost1 = F(1) * a1 * a1 + (F(1) - a1) * (F(1) - a1)
    if cost1 != F(1, 2):
        bad.append(("uncentered", cost1))
    # Saving against the blind action a = EX/(1+gamma) is Var/(1+gamma).
    # Centered case: blind cost X^2, informed cost gamma X^2/(1+gamma).
    if X * X - cost != X * X / (1 + gamma):
        bad.append("saving versus blind")
    mean = F(2)
    var = F(3)
    second = var + mean * mean
    informed = gamma * second / (1 + gamma)
    blind_a = mean / (1 + gamma)
    blind = gamma * blind_a * blind_a + var + (mean - blind_a) * (mean - blind_a)
    if blind - informed != var / (1 + gamma):
        bad.append(("general saving", blind, informed))

    # Variance is not convex order.
    # Fair ±1: Var 1, E|X| 1.
    # 0 with probability 9/10, ±4 with probability 1/20: Var 8/5, E|X| 2/5.
    var_wide = F(16) * F(1, 10)
    abs_wide = F(4) * F(1, 10)
    if var_wide != F(8, 5) or abs_wide != F(2, 5):
        bad.append((var_wide, abs_wide))
    if not (var_wide > 1 and abs_wide < 1):
        bad.append("variance order")

    # Cap reversal on {-1, 0, 1}.
    # Certain 0: risky prize 1, risk 0, value 1.
    # Fair ±1: risky prize 2, risk 1/2. Cap 1/8 forces weight ≤ 1/4, value 1/2.
    if F(1, 8) / F(1, 2) != F(1, 4):
        bad.append("mixing weight")
    if F(2) * F(1, 4) != F(1, 2):
        bad.append("capped value")
    # Supporting price λ=4. Priced prizes on (-1, 0, 1): -2, 1, 2. Slopes 3 then 1.
    priced = (F(2) - F(4) * F(1), F(1) - F(4) * F(0), F(2) - F(4) * F(0))
    if priced != (F(-2), F(1), F(2)):
        bad.append(("priced", priced))
    slope_left = (priced[1] - priced[0]) / (0 - (-1))
    slope_right = (priced[2] - priced[1]) / (1 - 0)
    if slope_left != 3 or slope_right != 1 or not (slope_left > slope_right):
        bad.append((slope_left, slope_right))


def _simpson(f, a, b, fa, fb, fm, eps, depth):
    m = (a + b) / 2
    lm = (a + m) / 2
    rm = (m + b) / 2
    fl = f(lm)
    fr = f(rm)
    left = (m - a) / 6 * (fa + 4 * fl + fm)
    right = (b - m) / 6 * (fm + 4 * fr + fb)
    whole = (b - a) / 6 * (fa + 4 * fm + fb)
    if depth <= 0 or abs(left + right - whole) <= 15 * eps:
        return left + right + (left + right - whole) / 15
    return _simpson(f, a, m, fa, fm, fl, eps / 2, depth - 1) + _simpson(
        f, m, b, fm, fb, fr, eps / 2, depth - 1
    )


def heat(C, D, eps=1e-11):
    """Paper 2's H curve at coefficient C. M = 1-2D."""
    M = 1 - 2 * D
    if M <= 1e-15:
        return 0.0
    M = min(M, 1 - 1e-12)
    upper = 2 * math.atanh(M)
    sC = math.sqrt(C)

    def beta(z):
        u = sC * math.cosh(z / 2)
        return math.exp(2 * math.asinh(u))

    fa, fb, fm = beta(0.0), beta(upper), beta(upper / 2)
    return M * _simpson(beta, 0.0, upper, fa, fb, fm, eps, 48)


def technology_cost(C, W):
    """inf over D in [0.02, 1/2] of heat(C, D) + W*D. The minimizer is interior."""
    grid = 600
    lo, hi = 0.02, 0.5 - 1e-9
    best, where = None, None
    for i in range(grid + 1):
        D = lo + (hi - lo) * i / grid
        val = heat(C, D) + W * D
        if best is None or val < best:
            best, where = val, D
    gr = (math.sqrt(5) - 1) / 2
    span = (hi - lo) / grid
    a, b = max(lo, where - span), min(hi, where + span)
    c = b - gr * (b - a)
    d = a + gr * (b - a)
    fc = heat(C, c) + W * c
    fd = heat(C, d) + W * d
    for _ in range(70):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = heat(C, c) + W * c
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = heat(C, d) + W * d
    return min(best, fc, fd)


def closed_form_jump(D=0.35):
    """Paper 1, Theorem 1, binary symmetric channel, e=1/5, r=1."""
    e = 0.2
    b = 1 - 2 * e
    rho = 1 - b * b
    M = 1 - 2 * D
    lam = math.log((1 - D) / D)
    v_star = math.asinh(M * math.sqrt(rho) / math.sqrt(1 - M * M))
    bracket = lam + 2 * v_star + (2 * rho * M + 2 * M * math.sqrt(rho) * math.sqrt(1 - b * b * M * M)) / (1 - M * M)
    return (M / (b * b)) * bracket


def check_heat(bad):
    # Exact coefficients at sensor error 1/5.
    e = F(1, 5)
    b = 1 - 2 * e
    rho = 1 - b * b
    C0 = rho / (b * b)
    C1 = rho / (b * b * (1 + 1))
    Ccap = (rho / (b * b)) * F(2) / (F(4) + F(24) ** 2)
    if C0 != F(16, 9) or C1 != F(8, 9) or Ccap != F(16, 9) * F(2) / F(580):
        bad.append(("coefficients", C0, C1, Ccap))
    # Integrand, or beta, at z=0 for the jump coefficient is 9.
    # (sqrt(1+16/9) + 4/3)^2 = (5/3 + 4/3)^2 = 9.
    if (F(5, 3) + F(4, 3)) ** 2 != 9:
        bad.append("integrand algebra")
    got = heat(16 / 9, 0.35)
    closed = closed_form_jump()
    if abs(got - closed) > 1e-9 or abs(got - 1.714907135254740) > 1e-9:
        bad.append(("benchmark heat", got, closed))

    due = 0.13
    specs = [("Fast jump", 16 / 9), ("Nonmagnetic", 8 / 9), ("Capped field", (16 / 9) * 2 / 580)]
    rows = {}
    for name, C in specs:
        base = technology_cost(C, 4)
        gross = []
        for m in (2, 3, 4):
            gross.append(base - technology_cost(C, 4 * m) / m)
        if not (gross[0] <= gross[1] <= gross[2]):
            bad.append(("gross not rising", name, gross))
        least = next(m for m, g in zip((2, 3, 4), gross) if g > due)
        # Total saving m*(g-h) rises from the least profitable size through four.
        totals = [m * (g - due) for m, g in zip((2, 3, 4), gross)]
        for m in range(least, 4):
            if not (totals[m - 2] < totals[m - 1]):
                # index: size 2 is index 0
                bad.append(("total not rising", name, totals))
        rows[name] = (gross, least)
    # The due sits in the open interval that separates the three widths.
    jump, nonmag, capped = rows["Fast jump"][0], rows["Nonmagnetic"][0], rows["Capped field"][0]
    if not (jump[1] < due < jump[2] and nonmag[0] < due < nonmag[1] and due < capped[0]):
        bad.append(("due placement", jump, nonmag, capped))
    if [rows[k][1] for k in ("Fast jump", "Nonmagnetic", "Capped field")] != [4, 3, 2]:
        bad.append(("widths", rows))
    # Gaps to the due are larger than 0.02, far above the quadrature tolerance.
    gaps = [
        due - jump[1],
        jump[2] - due,
        due - nonmag[0],
        nonmag[1] - due,
        capped[0] - due,
    ]
    if min(gaps) <= 0.02:
        bad.append(("gaps", gaps))
    return rows


def check_source(tex, rows, bad):
    if BANNED.search(tex):
        hits = sorted(set(m.group(0).lower() for m in BANNED.finditer(tex)))
        bad.append(("banned wording", hits))
    required = [
        "r_*=3",
        "r_*=4",
        "r_*=0",
        "1/6",
        "17/6",
        "-3/10",
        "7/10",
        "-8",
        "1/2",
        "3/2",
        "-13/10",
        "-9/10",
        "4/3",
        "9/2",
        "nonempty proper subset",
        "0.13",
        "1.714907",
        "9",
        "1/4",
        "8/5",
        "2/5",
        "printed decimal places",
    ]
    forbidden = (
        "tighter than the last",
        "necessary for a single terminal",
        "a pair meets one",
        "Supermodular width",
        "unless every block has size",
    )
    for s in forbidden:
        if s in tex:
            bad.append(("forbidden sentence", s))
    for s in required:
        if s not in tex:
            bad.append(("missing from source", s))
    # Table digits must match a fresh rounding of the recomputed rows.
    for name, (gross, least) in rows.items():
        pattern = rf"{re.escape(name)}[^&\n]*& ([0-9.]+) & ([0-9.]+) & ([0-9.]+) & ([0-9]+)"
        m = re.search(pattern, tex)
        if not m:
            bad.append(("table row missing", name))
            continue
        printed = [float(m.group(i)) for i in range(1, 4)]
        width = int(m.group(4))
        if width != least:
            bad.append(("table width", name, width, least))
        for got, want in zip(printed, gross):
            if abs(got - want) > 5e-6:
                bad.append(("table digit", name, got, want))
            # Six printed places are the ordinary rounding of the recomputation.
            if f"{want:.6f}" != f"{got:.6f}":
                bad.append(("rounding", name, f"{want:.6f}", f"{got:.6f}"))


def main():
    bad = []
    if not os.path.isfile(TEX):
        print("missing", TEX)
        return 1
    tex = open(TEX, encoding="utf-8").read()
    check_four_user(bad)
    check_breaks(bad)
    check_not_necessary(bad)
    check_dual(bad)
    check_interface(bad)
    check_antifragility(bad)
    rows = check_heat(bad)
    check_source(tex, rows, bad)
    if bad:
        print("FAILURES", len(bad))
        for item in bad[:20]:
            print(" ", item)
        return 1
    print("four-user widths 3, 4, 0; breaks; interface; antifragility; heat table: ok")
    for name, (gross, least) in rows.items():
        print(name, [f"{g:.6f}" for g in gross], "width", least)
    print("MAIN CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
