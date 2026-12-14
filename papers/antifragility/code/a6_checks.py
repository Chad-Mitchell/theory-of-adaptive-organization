"""Checks for the additions made after the verify-and-fill pass (A6).
Run: python3 -B a6_checks.py   (exact fractions only)
lead_whole_face() is copied from the verifier's code_new_verify.py (A6) and re-run here.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

passed = failed = 0
def check(ok, name):
    global passed, failed
    if ok: passed += 1
    else:
        failed += 1; print("FAIL", name)

# 1. Stress as a mean-preserving spread of a signed hit count (Lemma spread).
def law_Z(r, v):
    out = {}
    for k in range(r + 1):
        pk = comb(r, k) * v**k * (1 - v)**(r - k)
        if k == 0: out[0] = out.get(0, 0) + pk
        else:
            for s in (1, -1): out[s*k] = out.get(s*k, 0) + pk / 2
    return out
def coupling(r, v0, v1):
    # per bank: hit in both (v0), only high (v1-v0), none (1-v1); K0<=K1
    joint = {}
    for k0 in range(r + 1):
        for extra in range(r - k0 + 1):
            p = F(comb(r, k0) * comb(r - k0, extra)) * v0**k0 * (v1 - v0)**extra * (1 - v1)**(r - k0 - extra)
            k1 = k0 + extra
            for s0 in (1, -1):
                z0 = s0 * k0
                if k1 == 0:
                    joint[(0, 0)] = joint.get((0, 0), 0) + p / 2; continue
                same = (1 + F(k0, k1)) / 2
                for s1, q in ((s0, same), (-s0, 1 - same)):
                    key = (z0, s1 * k1)
                    joint[key] = joint.get(key, 0) + p / 2 * q
    return joint
for r in (1, 2, 3):
    for v0, v1 in ((F(0), F(1, 2)), (F(1, 4), F(1, 2)), (F(1, 3), F(2, 3)), (F(1, 10), F(1))):
        J = coupling(r, v0, v1)
        m0, m1 = {}, {}
        for (a, b), p in J.items():
            m0[a] = m0.get(a, 0) + p; m1[b] = m1.get(b, 0) + p
        L0, L1 = law_Z(r, v0), law_Z(r, v1)
        ok = all(m0.get(z, 0) == L0.get(z, 0) for z in set(m0) | set(L0)) and \
             all(m1.get(z, 0) == L1.get(z, 0) for z in set(m1) | set(L1))
        cond = all(sum(p * b for (a, b), p in J.items() if a == z) == z * m0[z] for z in m0)
        sec = sum(p * b * b for (a, b), p in J.items()) > sum(p * a * a for (a, b), p in J.items())
        check(ok and cond and sec, f"spread coupling r={r} v=({v0},{v1})")

# 2. Lead coverage value and the screen F'(0+) > d.
S, a, e, d = F(6), F(5), F(1, 8), F(1)
Q = lambda l: min(a, (S + l) * F(3, 4))
Pc = lambda l: min(a * F(3, 4), (S + l) * F(1, 2))
cands = [F(0), F(2, 3), F(3, 2)]          # 0, lambda_Q, lambda_P
R = lambda p: max((1 - p) * Q(l) + p * Pc(l) - l * e for l in cands)
Fe = lambda p: R(0) - R(p)
check(R(0) == F(59, 12), "quiet bill 59/12")
check(Fe(F(1, 4)) == F(5, 12) and Fe(F(1, 2)) == F(35, 48) and Fe(F(1)) == F(65, 48), "F values")
quiet_opt = [l for l in cands if Q(l) - l * e == R(0)]
check(quiet_opt == [F(2, 3)], "unique quiet price 2/3")
screen = min(Q(l) - Pc(l) for l in quiet_opt)
check(screen == F(5, 3) and screen > d, "F'(0+) = 5/3 > d")
check(Fe(F(1, 2)) - d * F(1, 2) == F(11, 48), "G = F(p1)-F(p0)-rd(v1-v0) = 11/48")
# right derivative of F at 0 by exact secant on the first affine piece
check((Fe(F(1, 100)) - Fe(0)) / F(1, 100) == F(5, 3), "slope 5/3 near 0")

# 3. One bank at free rate weakly dominates r banks (sizing example of Prop 15(d)).
v, k = F(1, 10), F(1, 50)
def saving_r(r):
    p = 1 - (1 - v)**r
    return Fe(p) - r * (k + d * v)
def saving_one(p):
    return Fe(p) - (k + d * p)
check(saving_r(3) == F(199, 2400), "size 3 saving 199/2400")
for r in range(1, 7):
    p = 1 - (1 - v)**r
    if r == 1: check(saving_one(p) == saving_r(1), "r=1 equal")
    else: check(saving_one(p) > saving_r(r), f"one bank beats {r}")
check(max(saving_one(F(j, 100)) for j in range(101)) == saving_one(F(1)) == F(65, 48) - 1 - k, "free-rate optimum v=1")
for vv in (F(1, 7), F(1, 2), F(9, 10)):
    for r in range(1, 9):
        check(1 - (1 - vv)**r <= r * vv, "coverage <= r v")

# 4. Size zero has no live original to delete.
def cost_pos(r): return F(3, 4) * r + F(1, 2**r)   # a=1, e=0, M=2, fair pair, k=1/4, v=1/2
check(min(cost_pos(r) for r in range(1, 12)) == cost_pos(1) == F(5, 4), "positive sizes min 5/4 at r=1")
check(F(1) < F(5, 4) < F(5), "zero bank: 1 if deletion assumed, 5 audit-only")

# 5. Blind booking: derivatives versus secants.
rho, eps, b = F(1, 2), F(1, 8), F(4)
W = lambda v1, v2: rho * v2 + rho * (1 - rho) * v1
blind = lambda v1, v2: (5 - 3 * v1) + (5 - 3 * v2) + (b * (1 - eps / W(v1, v2)) if W(v1, v2) > eps else 0)
v1, v2, h = F(1, 4), F(1, 2), F(1, 64)
w = W(v1, v2)
check(w == F(5, 16), "W=5/16")
der = (-3 + b * eps * rho * (1 - rho) / w**2, -3 + b * eps * rho / w**2)
check(der == (F(-43, 25), F(-11, 25)), "blind derivatives -43/25, -11/25")
sec = ((blind(v1 + h, v2) - blind(v1, v2)) / h, (blind(v1, v2 + h) - blind(v1, v2)) / h)
check(sec == (F(-703, 405), F(-103, 205)), "blind secants match paper")

# 6. Deterministic decoding: count 11/2, visible random label 87/16.
count = a * 1 + d * F(1, 2)
label = count - (a * F(1, 8) - S * F(1, 8) * F(3, 4))
check(count == F(11, 2) and label == F(87, 16) and F(1, 8) * F(3, 4) <= e, "count vs random label")

# 7. Prop 11: 1/8 is interior to an affine piece of the savings in e.
def bills(ee):
    def fill(cells):   # cells: (mass, rate); guess lowest rate first while a > S*rate
        cost, left = F(0), ee
        for m, rt in sorted(cells, key=lambda c: c[1]):
            if rt == 0: continue
            if a > S * rt and left > 0:
                g = min(m, left / rt); left -= g * rt
                cost += S * g * rt + a * (m - g)
            else: cost += a * m
        return cost
    quiet = fill([(F(1), F(3, 4))])
    single = fill([(F(1, 8), F(0)), (F(3, 8), F(2, 3)), (F(1, 2), F(3, 4))]) + F(1, 2)
    bal = fill([(F(1, 4), F(1, 2)), (F(1, 4), F(1, 2)), (F(1, 2), F(3, 4))]) + F(1, 2)
    return quiet - single, quiet - bal
g0, g8, g4 = bills(F(0)), bills(F(1, 8)), bills(F(1, 4))
check(g8 == (F(11, 48), F(-1, 12)), "e=1/8 savings")
check(all(2 * g8[i] == g0[i] + g4[i] for i in (0, 1)), "1/8 not a breakpoint")


# 8. Whole-face check of the deletion window (copied from the verifier, A6).
def vertices(rows, cap):
    """First coordinate is risk; return feasible pure rows and cut edges."""
    rows = set(rows)
    yield from (x for x in rows if x[0] <= cap)
    for x in rows:
        for y in rows:
            if x[0] < cap < y[0]:
                t = (y[0] - cap) / (y[0] - x[0])
                yield tuple(t * u + (1 - t) * v for u, v in zip(x, y))


labels = frozenset(range(4))
half, cap = F(1, 2), F(1, 8)


def plans(p):
    """All lead partitions (up to two messages), with uniform live deletion.
    Rows: error, exact-service mass, then individual death probabilities.
    With deletion strictly cheaper than audit, exact service always deletes.
    """
    for mask in range(1, 16, 2):  # block containing label 0, including all labels
        first = frozenset(i for i in labels if mask & (1 << i))
        cells = [(False, labels, 1 - p)] + [
            (True, block, p) for block in (first, labels - first) if block
        ]
        for delete in product((False, True), repeat=len(cells)):
            err = exact = F(0)
            death = [p / 4] * 4
            for (hit, block, prob), use in zip(cells, delete):
                if not use:
                    err += prob * (len(block) - 1) / 4
                    continue
                exact += prob * len(block) / 4
                for x in block:
                    live = labels - {x} if hit else labels
                    for i in live:
                        death[i] += prob / 4 / len(live)
            assert sum(death) == p + exact
            yield err, exact, *death


def lead():
    # Every vertex's bill is affine in a. A nonnegative gap at both ends
    # vanishes in the open segment iff it vanishes at both ends.
    for p in (F(0), half):
        vs = list(vertices(plans(p), cap))

        def bill(row, a):
            return p + 6 * row[0] + a * row[1]

        def face(a):
            best = min(bill(row, a) for row in vs)
            return {row for row in vs if bill(row, a) == best}

        def bounds(rows):
            return [(min(r[i] for r in rows), max(r[i] for r in rows))
                    for i in range(2, 6)]

        ends = [F(4), F(9, 2), F(5)]
        for a in ends:
            want = (F(5, 4) + 11*a/16 if p else min(a, F(3, 4) + 5*a/6))
            assert min(bill(r, a) for r in vs) == want
        for left, right in zip(ends, ends[1:]):
            active = face(left) & face(right)
            assert active and active == face((left + right) / 2)
            if p:
                assert bounds(active) == [(F(7, 24), F(5, 16))] * 4
            else:
                assert all(hi <= F(1, 4) for lo, hi in bounds(active))
        if p:
            assert bounds(face(F(9, 2))) == [(F(7, 24), F(5, 16))] * 4
            assert p / 4 == F(1, 8)  # replace every deletion by audit at a=5
        else:
            assert bounds(face(F(9, 2))) == [(F(5, 24), F(1, 4))] * 4
            assert bounds(face(F(5))) == [(F(5, 24), F(5, 24))] * 4
    # At the triple's supporting T: no hit exact, pairs guessed, triple tied.
    for a in (F(4), F(5)):  # homogeneous inequalities
        T = 3*a/2
        assert T*F(3, 4) > a > T/2 and T*F(2, 3) == a
        assert T/2 == 3*a/4 < a
    required = (half/2 - cap) / F(2, 3)
    assert required == F(3, 16)
    assert half/4 + half/4 + required * F(2, 3)/3 == F(7, 24)
    print("Lead: all optimal vertex bounds on both open pieces and at the join verified.")


try:
    lead()
    check(True, "whole-face deletion window")
except AssertionError:
    check(False, "whole-face deletion window")

print(f"--- {passed}/{passed+failed} passed, {failed} failed ---")
raise SystemExit(1 if failed else 0)
