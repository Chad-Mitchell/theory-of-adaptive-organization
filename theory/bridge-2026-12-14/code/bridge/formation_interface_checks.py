#!/usr/bin/env python3
"""Exact checks for the formation protocol and the one-shot interface.

Formation is checked in rational arithmetic on the cost model (concave technology,
per-member dues, coverage tolls) and on convex games built as nonnegative
combinations of unanimity games. The script also runs the three break attempts
inside the hypotheses (another terminal set, an insider block, a cheaper crossing
of a cut) and the same attempts on a savings table that is not supermodular.

The interface checks compare direct enumeration with the convex upper set, force
the common-versus-exclusive cap example, a nonrectangular menu, and a one-number
recursion whose parent optimum disagrees.

Physical gross savings are numerical quadrature, not a proof.

Run: python3 theory/bridge-2026-12-14/code/bridge/formation_interface_checks.py
"""
from __future__ import annotations

import math
import random
from fractions import Fraction as F

# ---------------------------------------------------------------------------
# Bit masks
# ---------------------------------------------------------------------------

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
    """Inclusion-minimal B disjoint from S, 1 <= |B| <= r, with F(S|B) > F(S)."""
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


def r_star(Fv, O: int, n: int) -> int:
    """Max, over proper subsets S of O, of the least |B| inside O\\S with a strict gain.
    Returns 0 when O is empty. Returns -1 if some proper subset of O has no improving B
    (that contradicts F(O) being a strict maximum over its proper subsets)."""
    if O == 0:
        return 0
    out = 0
    for S in submasks(O):
        if S == O:
            continue
        rest = O ^ S
        best = None
        for B in submasks(rest):
            if B and Fv[S | B] > Fv[S]:
                k = pc(B)
                if best is None or k < best:
                    best = k
        if best is None:
            return -1
        if best > out:
            out = best
    return out


def smallest_maximizer(Fv, n: int):
    mx = max(Fv)
    maximizers = [s for s in range(1 << n) if Fv[s] == mx]
    O = maximizers[0]
    for s in maximizers[1:]:
        O &= s
    return O, mx, maximizers


def supermodular(Fv, n: int) -> bool:
    N = 1 << n
    for A in range(N):
        for B in range(A + 1, N):
            if Fv[A | B] + Fv[A & B] < Fv[A] + Fv[B]:
                return False
    return True


def core_ok(y, S: int, Fv, n: int) -> bool:
    total = sum((y[i] for i in range(n) if S & (1 << i)), F(0))
    if total != Fv[S]:
        return False
    for T in submasks(S):
        part = sum((y[i] for i in range(n) if T & (1 << i)), F(0))
        if part < Fv[T]:
            return False
    return True


def split_block(y, B: int, delta: F, n: int):
    k = pc(B)
    share = delta / k
    y2 = y[:]
    for i in range(n):
        if B & (1 << i):
            y2[i] = share
    return y2, share


def audit(Fv, n: int, prices=None, full_paths=True, path_cap=20000):
    """Return a dict of break counts. Zero means the stated claims hold.

    prices, if given, is a list b_i. Then each member's payment b_i - y_i is
    checked nonnegative (needs the cost model, not an arbitrary convex game).
    """
    fails = {
        "not_supermodular_lattice": 0,
        "another_end": 0,
        "not_nested": 0,
        "escapes_O": 0,
        "rstar_mismatch": 0,
        "rstar_undefined": 0,
        "insider_block": 0,
        "entrant_not_strict": 0,
        "outsider_block": 0,
        "negative_price": 0,
        "cheaper_crossing": 0,
        "path_cap": 0,
    }
    if not supermodular(Fv, n):
        fails["not_supermodular_lattice"] += 1
        return fails
    O, _mx, maximizers = smallest_maximizer(Fv, n)
    if Fv[O] != max(Fv):
        fails["not_supermodular_lattice"] += 1
        return fails
    # Every maximizer contains O (lattice of maximizers).
    if any((s & O) != O for s in maximizers):
        fails["not_supermodular_lattice"] += 1

    rs = r_star(Fv, O, n)
    if rs < 0:
        fails["rstar_undefined"] += 1
        return fails

    # Precompute minimal blocks at width n; smaller widths are filters.
    blocks = [minimal_blocks(Fv, S, n, n) for S in range(1 << n)]

    def moves(S, r):
        return [B for B in blocks[S] if pc(B) <= r]

    ends = {}
    reachable = {}
    for r in range(0, n + 1):
        seen = set()
        stack = [0]
        term = set()
        while stack:
            S = stack.pop()
            if S in seen:
                continue
            seen.add(S)
            mv = moves(S, r)
            if not mv:
                term.add(S)
            else:
                for B in mv:
                    stack.append(S | B)
        reachable[r] = seen
        ends[r] = term
        if len(term) != 1:
            fails["another_end"] += 1
        else:
            R = next(iter(term))
            if (R & O) != R:
                fails["escapes_O"] += 1
            if r >= 1:
                prev = next(iter(ends[r - 1])) if len(ends[r - 1]) == 1 else None
                if prev is not None and (prev & R) != prev:
                    fails["not_nested"] += 1
            if (R == O) != (r >= rs):
                fails["rstar_mismatch"] += 1

    # Reachable sets grow with the width.
    for r in range(n):
        if not reachable[r] <= reachable[r + 1]:
            fails["not_nested"] += 1

    # One imputation per reached set, plus every legal transition.
    # Full path walk: every sequence of legal blocks, so a path-dependent
    # payment cannot hide.
    cut_width = {}
    for S in submasks(O):
        if S == O:
            continue
        rest = O ^ S
        best = None
        for B in submasks(rest):
            if B and Fv[S | B] > Fv[S]:
                k = pc(B)
                if best is None or k < best:
                    best = k
        cut_width[S] = best

    def outsider_ok(y, S, r):
        rest = ((1 << n) - 1) ^ S
        for D in submasks(rest):
            if pc(D) > r:
                continue
            for T in submasks(S):
                part = sum((y[i] for i in range(n) if T & (1 << i)), F(0))
                if part < Fv[T | D]:
                    return False
        return True

    def walk(r):
        count = [0]

        def rec(S, y):
            count[0] += 1
            if count[0] > path_cap:
                fails["path_cap"] += 1
                return
            if not core_ok(y, S, Fv, n):
                fails["insider_block"] += 1
                return
            if prices is not None:
                for i in range(n):
                    if S & (1 << i) and prices[i] - y[i] < 0:
                        fails["negative_price"] += 1
                        return
            mv = moves(S, r)
            if not mv:
                if not outsider_ok(y, S, r):
                    fails["outsider_block"] += 1
                return
            for B in mv:
                delta = Fv[S | B] - Fv[S]
                y2, share = split_block(y, B, delta, n)
                if share <= 0:
                    fails["entrant_not_strict"] += 1
                    return
                # Incumbent savings stay put.
                for i in range(n):
                    if S & (1 << i) and y2[i] != y[i]:
                        fails["insider_block"] += 1
                        return
                # Crossing a cut inside O with too small an outsider piece.
                if (S & O) == S:
                    for cut, need in cut_width.items():
                        if (S & cut) == S and (B & ~cut) and pc(B & ~cut) < need:
                            # Only a contradiction if the outsiders lie in O
                            # (the formula quantifies blocks inside O).
                            if ((B & ~cut) & O) == (B & ~cut):
                                fails["cheaper_crossing"] += 1
                                return
                if full_paths:
                    rec(S | B, y2)

        rec(0, [F(0)] * n)

    # Payments and crossings along every order, at every width.
    # Width n already includes every smaller-width move, but the outsider
    # test depends on r, so each width is walked.
    if full_paths:
        for r in range(0, n + 1):
            walk(r)
            if fails["path_cap"]:
                break
    return fails


# ---------------------------------------------------------------------------
# Cost model
# ---------------------------------------------------------------------------

class TNode:
    __slots__ = ("user", "toll", "children", "mask")

    def __init__(self, user, toll, children, mask):
        self.user = user
        self.toll = toll
        self.children = children
        self.mask = mask


def build_tree(n, rnd, toll_hi=10, toll_lo=0):
    pool = []
    for i in range(n):
        pool.append(TNode(i, F(rnd.randint(toll_lo, toll_hi), rnd.randint(1, 4)), [], 1 << i))
    while len(pool) > 1:
        i, j = rnd.sample(range(len(pool)), 2)
        if i > j:
            i, j = j, i
        b = pool.pop(j)
        a = pool.pop(i)
        pool.append(TNode(None, F(rnd.randint(toll_lo, toll_hi), rnd.randint(1, 4)), [a, b], a.mask | b.mask))
    return pool[0]


def tree_L(root, S: int) -> F:
    total = F(0)

    def walk(nd):
        nonlocal total
        if nd.mask & S:
            total += nd.toll
        for c in nd.children:
            walk(c)

    walk(root)
    return total


def savings_from_cost(n, w, h, rows, L_of):
    """F(S) = sum_{i in S}(C(w_i) - h_i) - C(sum w) - L(S), F(empty)=0.
    rows are (c, d) with the minimum taken over them. C(0) must be 0."""
    def C(W):
        return min(c + W * d for c, d in rows)

    if C(F(0)) != 0:
        raise ValueError("C(0) is not 0")
    b = [C(w[i]) for i in range(n)]
    Fv = [F(0)] * (1 << n)
    for S in range(1 << n):
        if S == 0:
            continue
        W = sum((w[i] for i in range(n) if S & (1 << i)), F(0))
        mod = sum((b[i] - h[i] for i in range(n) if S & (1 << i)), F(0))
        Fv[S] = mod - C(W) - L_of(S)
    return Fv, b


def dp_gain(node, S, alpha, r):
    """gain[k] = best sum of alpha minus newly used tolls for exactly k additions."""
    if node.user is not None:
        gain = [None] * (r + 1)
        i = node.user
        if S & (1 << i):
            gain[0] = F(0)
        else:
            gain[0] = F(0)
            if r >= 1:
                gain[1] = alpha[i] - node.toll
        return gain
    acc = [None] * (r + 1)
    acc[0] = F(0)
    for ch in node.children:
        cg = dp_gain(ch, S, alpha, r)
        nxt = [None] * (r + 1)
        for k in range(r + 1):
            if acc[k] is None:
                continue
            for j in range(r - k + 1):
                if cg[j] is None:
                    continue
                val = acc[k] + cg[j]
                if nxt[k + j] is None or val > nxt[k + j]:
                    nxt[k + j] = val
        acc = nxt
    if (node.mask & S) == 0:
        for k in range(1, r + 1):
            if acc[k] is not None:
                acc[k] -= node.toll
    return acc


def dp_min_width(root, n, w, h, rows, S, Fv):
    """Least k in 1..n such that some technology row makes F increase, or None."""
    WS = sum((w[i] for i in range(n) if S & (1 << i)), F(0))

    def C(W):
        return min(c + W * d for c, d in rows)

    b = [C(w[i]) for i in range(n)]
    modS = sum((b[i] - h[i] for i in range(n) if S & (1 << i)), F(0))
    LS = tree_L(root, S)
    best = None
    for c, d in rows:
        alpha = [b[i] - h[i] - d * w[i] for i in range(n)]
        FuS = modS - c - d * WS - LS
        gain = dp_gain(root, S, alpha, n)
        threshold = Fv[S] - FuS
        for k in range(1, n + 1):
            if gain[k] is not None and gain[k] > threshold:
                if best is None or k < best:
                    best = k
                break
    return best


def exhaustive_min_width(Fv, S, n):
    rest = ((1 << n) - 1) ^ S
    best = None
    for B in submasks(rest):
        if B and Fv[S | B] > Fv[S]:
            k = pc(B)
            if best is None or k < best:
                best = k
    return best


# ---------------------------------------------------------------------------
# Explicit formation examples
# ---------------------------------------------------------------------------

def four_agent_menu():
    """Cap 1/8, blind (0, 1/2), accurate service usable on at most half the draws.
    Effective rows (0, 1/2) and (5/2, 1/4). Stake 6, due 1/2."""
    rows = [(F(0), F(1, 2)), (F(5, 2), F(1, 4))]
    w = [F(6)] * 4
    h = [F(1, 2)] * 4
    return rows, w, h


def pair_tree(branch_toll: F):
    """Root toll 0, two branches with the given toll, four leaves with toll 0."""
    leaves = [TNode(i, F(0), [], 1 << i) for i in range(4)]
    left = TNode(None, branch_toll, [leaves[0], leaves[1]], leaves[0].mask | leaves[1].mask)
    right = TNode(None, branch_toll, [leaves[2], leaves[3]], leaves[2].mask | leaves[3].mask)
    return TNode(None, F(0), [left, right], (1 << 4) - 1)


def check_four_agent(bad):
    rows, w, h = four_agent_menu()

    def run(toll, expect_r, expect_by_size):
        root = pair_tree(toll)

        def L_of(S, root=root):
            return tree_L(root, S)

        Fv, b = savings_from_cost(4, w, h, rows, L_of)
        by_size = []
        for m in range(5):
            # one representative of each size that hits the cheapest toll pattern:
            # m=3 uses mask 0b0111 (both branches); m=2 uses 0b0011 (one branch).
            masks = {0: 0, 1: 0b0001, 2: 0b0011, 3: 0b0111, 4: 0b1111}
            by_size.append(Fv[masks[m]])
        if by_size != expect_by_size:
            bad.append(("four-agent values", toll, by_size, expect_by_size))
        O, _, _ = smallest_maximizer(Fv, 4)
        rs = r_star(Fv, O, 4)
        if rs != expect_r:
            bad.append(("four-agent width", toll, rs, expect_r, O))
        rep = audit(Fv, 4, prices=b, full_paths=True)
        if any(rep.values()):
            bad.append(("four-agent audit", toll, rep))
        # DP agrees with exhaustive search at the empty club and at a triple.
        for S in (0, 0b0111, 0b0011):
            got = dp_min_width(root, 4, w, h, rows, S, Fv)
            want = exhaustive_min_width(Fv, S, 4)
            if got != want:
                bad.append(("dp mismatch", toll, S, got, want))

    run(F(0), 3, [F(0), F(-1, 2), F(-1, 2), F(1, 2), F(3, 2)])
    run(F(2, 5), 4, [F(0), F(-1, 2) - F(2, 5), F(-1, 2) - F(2, 5), F(1, 2) - F(4, 5), F(3, 2) - F(4, 5)])
    # Under a per-draw cap the accurate row is absent. Only the blind line remains,
    # every club pays the due, and the smallest maximizer is empty.
    blind = [(F(0), F(1, 2))]
    root = pair_tree(F(0))
    Fv, b = savings_from_cost(4, w, h, blind, lambda S: tree_L(root, S))
    O, mx, _ = smallest_maximizer(Fv, 4)
    if O != 0 or mx != 0 or any(v > 0 for v in Fv):
        bad.append(("per-draw cap still pays", O, mx, Fv))
    if any(audit(Fv, 4, prices=b).values()):
        bad.append("per-draw cap audit")

    # Below width 3 with no toll, the empty imputation is terminal at width 2,
    # pairs do not block it, and the triple does.
    Fv, _b = savings_from_cost(4, w, h, rows, lambda S: F(0))
    triple = Fv[0b0111]
    pair = Fv[0b0011]
    if not (pair < 0 < triple):
        bad.append(("width gap signs", pair, triple))


def check_wider_later(bad):
    """Convex game: unanimity on {0} plus twice unanimity on {0,1,2}.
    Opening block has size 1; the cut {0} needs a block of size 2."""
    n = 3
    Fv = [F(0)] * 8
    # u_{0}: 1 on sets containing 0. 2 u_{012}: 2 on the full set.
    for S in range(8):
        if S & 1:
            Fv[S] += 1
        if S == 7:
            Fv[S] += 2
    if not supermodular(Fv, n):
        bad.append("wider-later not supermodular")
        return
    O, _, _ = smallest_maximizer(Fv, n)
    if O != 7:
        bad.append(("wider-later O", O))
    if r_star(Fv, O, n) != 2:
        bad.append(("wider-later r*", r_star(Fv, O, n)))
    # Opening cut: a singleton block already gains.
    if not (Fv[1] > Fv[0] and r_star(Fv, O, n) > 1):
        bad.append("wider-later did not separate opening width from r*")
    rep = audit(Fv, n, prices=None)
    if any(rep.values()):
        bad.append(("wider-later audit", rep))
    # Width 1 stops at {0}, short of O.
    ends = set()
    # manual: only {0} improves from empty at width 1; from {0} no singleton gains.
    if Fv[1] > 0 and Fv[2] == 0 and Fv[4] == 0 and Fv[1 | 2] == Fv[1] and Fv[1 | 4] == Fv[1]:
        pass
    else:
        bad.append(("wider-later margins", Fv))


def check_tie_and_weak_gain(bad):
    """Strict gains stop at the smallest maximizer. A weak gain can add a neutral member."""
    # F(empty)=0, F({0})=1, F({1})=0, F({0,1})=1.
    Fv = [F(0), F(1), F(0), F(1)]
    if not supermodular(Fv, 2):
        bad.append("tie example not supermodular")
        return
    O, _, maximizers = smallest_maximizer(Fv, 2)
    if O != 1 or set(maximizers) != {1, 3}:
        bad.append(("tie O", O, maximizers))
    rep = audit(Fv, 2)
    if any(rep.values()):
        bad.append(("tie audit", rep))
    # Weak rule: from {0}, adding {1} keeps F equal and leaves the smallest maximizer.
    if Fv[3] == Fv[1]:
        weak_end = 3
        if weak_end == O:
            bad.append("weak gain failed to leave O")
    else:
        bad.append("tie values moved")


def check_network_counterexample(bad):
    """Min of two delivery networks. Not supermodular. Two terminal sets."""
    # masks: bit i is user i.
    def Lmin(S):
        toll_A = F(3) if (S & 0b100) else F(0)  # user 2 omitted from the free pair
        toll_B = F(3) if (S & 0b001) else F(0)  # user 0 omitted from the free pair
        return min(toll_A, toll_B)

    Fv = [F(0)] * 8
    for S in range(1, 8):
        m = pc(S)
        Fv[S] = F(m) - min(F(m), F(1)) - Lmin(S)
    if supermodular(Fv, 3):
        bad.append("network example unexpectedly supermodular")
        return
    # Width 2: the two named pairs both improve, and each is terminal.
    blocks = [minimal_blocks(Fv, S, 3, 2) for S in range(8)]
    ends = set()
    stack = [0]
    seen = set()
    while stack:
        S = stack.pop()
        if S in seen:
            continue
        seen.add(S)
        if not blocks[S]:
            ends.add(S)
        else:
            for B in blocks[S]:
                stack.append(S | B)
    if ends != {0b011, 0b110}:
        bad.append(("network ends", ends, [Fv[s] for s in range(8)]))
    # The two maximizers are those pairs. Their intersection is not a maximizer.
    O, mx, maximizers = smallest_maximizer(Fv, 3)
    if Fv[O] == mx:
        bad.append(("network intersection still maximal", O, mx))
    if set(maximizers) != {0b011, 0b110}:
        bad.append(("network maximizers", maximizers))


def random_cost_instance(n, rnd, kind):
    w = [F(rnd.randint(0, 6)) for _ in range(n)]
    if kind == "positive":
        w = [F(rnd.randint(1, 8)) for _ in range(n)]
    rows = [(F(0), F(rnd.randint(1, 6), rnd.randint(1, 5)))]
    for _ in range(rnd.randint(0, 3)):
        rows.append((F(rnd.randint(0, 15)), F(rnd.randint(0, 5), rnd.randint(1, 5))))
    if kind == "flat":
        rows = [(F(0), F(1, 2))]
    if kind == "perfect":
        rows = [(F(0), F(1, 2)), (F(rnd.randint(1, 8)), F(0))]
    h = [F(rnd.randint(0, 3), rnd.randint(1, 4)) for _ in range(n)]
    if kind == "zero_due":
        h = [F(0)] * n
    if kind == "high_due":
        h = [F(20)] * n
    if kind == "equal":
        w = [F(4)] * n
        h = [F(1, 3)] * n
    root = build_tree(n, rnd, toll_hi=0 if kind == "zero_toll" else 8)
    if kind == "nonlaminar":
        # Arbitrary coverage tolls. Each indicator is submodular, so the sum is too.
        edges = []
        for _ in range(rnd.randint(0, n)):
            mask = rnd.randrange(1, 1 << n)
            edges.append((mask, F(rnd.randint(0, 6), rnd.randint(1, 3))))

        def L_of(S, edges=edges):
            return sum((toll for mask, toll in edges if S & mask), F(0))

        Fv, b = savings_from_cost(n, w, h, rows, L_of)
        return Fv, b, None, w, h, rows
    Fv, b = savings_from_cost(n, w, h, rows, lambda S, root=root: tree_L(root, S))
    return Fv, b, root, w, h, rows


def random_convex(n, rnd):
    a = [F(0)] * (1 << n)
    for mask in range(1, 1 << n):
        if pc(mask) == 1:
            a[mask] = F(rnd.randint(-3, 4), rnd.randint(1, 3))
        else:
            a[mask] = F(rnd.randint(0, 3), rnd.randint(1, 3))
    f = a[:]
    for i in range(n):
        bit = 1 << i
        for S in range(1 << n):
            if S & bit:
                f[S] += f[S ^ bit]
    return f


# ---------------------------------------------------------------------------
# Interface
# ---------------------------------------------------------------------------

def in_upper(points, q: F, c: F) -> bool:
    """(q, c) lies in conv(points) + upward cost ray. q is one probability."""
    for q1, c1 in points:
        if q1 == q and c1 <= c:
            return True
    for i in range(len(points)):
        q1, c1 = points[i]
        for j in range(i + 1, len(points)):
            q2, c2 = points[j]
            if q2 == q1:
                continue
            t = (q - q1) / (q2 - q1)
            if F(0) <= t <= 1 and (1 - t) * c1 + t * c2 <= c:
                return True
    return False


def same_upper(A, B) -> bool:
    return all(in_upper(B, q, c) for q, c in A) and all(in_upper(A, q, c) for q, c in B)


def support_min(points, slope: F) -> F:
    """min c + slope * q."""
    return min(c + slope * q for q, c in points)


def separating_slope(points, q: F, c: F):
    """A slope at which (q, c) undercuts every point in `points`, or None.

    The inequalities are strict, so a point already on the upper set yields None.
    """
    lo = None
    hi = None
    for q1, c1 in points:
        rhs = c1 - c
        dq = q - q1
        if dq == 0:
            if rhs <= 0:
                return None
            continue
        bound = rhs / dq
        if dq > 0:
            hi = bound if hi is None else min(hi, bound)
        else:
            lo = bound if lo is None else max(lo, bound)
    if hi is not None and lo is not None and lo >= hi:
        return None
    if lo is None and hi is None:
        return F(0)
    if lo is None:
        return hi - 1
    if hi is None:
        return lo + 1
    return (lo + hi) / 2


def check_interface(bad, rnd):
    # One-number recursion. Child menu priced by P(high).
    # At slope 2 the cheap noisy plan wins. At slope 10 the accurate plan wins.
    # A second component has only the noisy plan. Both report the same number at
    # slope 2. At slope 10 their parent optima differ.
    noisy = (F(1, 2), F(0))       # q, c
    accurate = (F(0), F(3))
    child = [noisy, accurate]
    only_noisy = [noisy]
    if support_min(child, F(2)) != support_min(only_noisy, F(2)):
        bad.append("one-number baselines already differ")
    if support_min(child, F(2)) != F(1):
        bad.append(("slope 2 value", support_min(child, F(2))))
    v_full = support_min(child, F(10))
    v_thin = support_min(only_noisy, F(10))
    if v_full != F(3) or v_thin != F(5) or v_full == v_thin:
        bad.append(("one-number parent optima", v_full, v_thin))
    if same_upper(child, only_noisy):
        bad.append("full upper sets unexpectedly agree")

    # Passing only the plan that wins at slope 2 makes the parent pay 5, not 3.
    chosen = min(child, key=lambda qc: qc[1] + F(2) * qc[0])
    if chosen[1] + F(10) * chosen[0] != F(5):
        bad.append(("passed plan", chosen))

    # Common versus exclusive failures. Joint blackout is the coordinate.
    # Marginal failure of each part is 1/2 and the charge is 2 in both designs.
    # Cap P(blackout) <= 1/4: only the exclusive design is feasible.
    common = [(F(1, 2), F(2))]
    exclusive = [(F(0), F(2))]
    cap = F(1, 4)

    def feasible_cost(points, cap):
        ok = [c for q, c in points if q <= cap]
        return None if not ok else min(ok)

    if feasible_cost(common, cap) is not None or feasible_cost(exclusive, cap) != F(2):
        bad.append("common-versus-exclusive cap")
    # Same one-number summary (each part fails with probability 1/2, total charge 2)
    # but different feasibility. The joint upper sets are not the same, and a
    # positive price on blackout separates their support values.
    if support_min(common, F(4)) == support_min(exclusive, F(4)):
        bad.append("joint blackout price failed to separate common from exclusive")

    # Nonrectangular menu. Outcomes are a pair of bits. Legal plans are the
    # diagonal. A product of the separate bit menus offers the off-diagonal.
    # Parent charge is 0 only at (1, 0) and 10 elsewhere.
    legal = {((1, 1), F(1)), ((0, 0), F(0))}

    def parent_cost(outcome, c):
        return c + (F(0) if outcome == (1, 0) else F(10))

    legal_opt = min(parent_cost(o, c) for o, c in legal)
    if legal_opt != F(10):
        bad.append(("legal optimum", legal_opt))
    # Rectangular relaxation: each coordinate keeps its marginal menu.
    # a=1 costs 1, a=0 costs 0, and the same for b. Summing those charges
    # prices (1, 0) at 1, which no legal plan attains.
    fake = parent_cost((1, 0), F(1) + F(0))
    if fake != F(1) or fake >= legal_opt:
        bad.append(("rectangular fake", fake, legal_opt))
    witness = min(legal, key=lambda oc: parent_cost(oc[0], oc[1]))
    if witness[0] not in ((1, 1), (0, 0)):
        bad.append(("forbidden witness", witness))

    # Tiny tree: direct plans versus the exported pairs.
    # Quiet message, charge 0, error probability 1/2.
    # Copy message, charge 1, error probability 0.
    # Stake 4: copy wins. Stake 1: quiet wins. Exporting the stake-1 winner
    # into the stake-4 parent is the failed fold. The exported pairs recover
    # the direct optimum, and the witness is one of the two legal plans.
    plans = [("quiet", F(1, 2), F(0)), ("copy", F(0), F(1))]

    def direct(stake):
        scored = [(name, c + stake * q) for name, q, c in plans]
        name, val = min(scored, key=lambda nv: nv[1])
        return name, val

    if direct(F(4)) != ("copy", F(1)):
        bad.append(("direct stake 4", direct(F(4))))
    if direct(F(1)) != ("quiet", F(1, 2)):
        bad.append(("direct stake 1", direct(F(1))))
    exported = [(q, c) for _name, q, c in plans]
    iface = min(c + F(4) * q for q, c in exported)
    if iface != direct(F(4))[1]:
        bad.append(("interface versus direct", iface))
    # Charge counted once: copy's internal charge is 1 and the decision loss is 0.
    posted_once = F(1) + F(4) * F(0)
    posted_twice = F(1) + F(1) + F(4) * F(0)
    if posted_once != iface or posted_twice == iface:
        bad.append("charge counted twice matched the interface")
    # Forbidden cue: a sibling bit the child is not allowed to read. The witness
    # is a menu name, not a rule that reads the sibling.
    sibling = 1
    witness_name = direct(F(4))[0]
    if witness_name not in ("quiet", "copy") or sibling == witness_name:
        bad.append("witness left the menu")

    # Same upper set, same support, including after a dominated point is added.
    extra = exported + [(F(1, 2), F(5))]  # noisy and expensive; above the hull
    if not same_upper(exported, extra):
        bad.append("dominated point changed the upper set")
    for slope in (F(-3), F(0), F(1, 2), F(4), F(20)):
        if support_min(exported, slope) != support_min(extra, slope):
            bad.append(("support drifted", slope))

    # A strictly cheaper copy of the accurate plan changes the upper set.
    # Slope 0 still selects the quiet plan, so the gap shows only at a slope
    # that prices accuracy.
    cheaper_pt = (F(0), F(1, 2))
    cheaper = exported + [cheaper_pt]
    slope = separating_slope(exported, cheaper_pt[0], cheaper_pt[1])
    if same_upper(exported, cheaper) or slope is None or support_min(cheaper, slope) >= support_min(exported, slope):
        bad.append(("cheaper point was invisible", slope))

    # Random menus: equal upper sets agree on a slope grid; a downward nudge does not.
    for t in range(300):
        m = rnd.randint(1, 5)
        A = [(F(rnd.randint(0, 8), 8), F(rnd.randint(0, 10), rnd.randint(1, 3))) for _ in range(m)]
        B = list(A)
        if not same_upper(A, B):
            bad.append(("clone upper", t))
            break
        slopes = [F(s) for s in range(-4, 9)]
        if any(support_min(A, s) != support_min(B, s) for s in slopes):
            bad.append(("clone support", t))
            break
        # Nudge one point's cost down by 1. Upper sets differ, and some slope
        # (the zero slope, if that point had minimal cost, or a large slope
        # matching its q) must separate them. Brute force: the new point itself
        # is outside the old upper set.
        i = t % len(A)
        q, c = A[i]
        if c == 0 and q == 0:
            continue
        nudged = list(A)
        nudged[i] = (q, c - 1)
        if in_upper(A, q, c - 1):
            # Already above a cheaper combination; the nudge did not exit.
            continue
        if same_upper(A, nudged):
            bad.append(("nudge stayed", t))
            break
        slope = separating_slope(A, q, c - 1)
        if slope is None or support_min(nudged, slope) >= support_min(A, slope):
            bad.append(("nudge not separated", t, A, nudged, slope))
            break

    # Cap constraint: equal upper sets, same minimum among plans with q <= 1/2.
    def capped(points, cap, slope):
        ok = [c + slope * q for q, c in points if q <= cap]
        return None if not ok else min(ok)

    A = [(F(0), F(4)), (F(1, 2), F(1)), (F(1), F(0))]
    # Same hull: the middle point is on the segment from (0,4) to (1,0)? 
    # segment c = 4 - 4q, at q=1/2 c=2, but our middle has c=1, so it is below.
    # Build B as A's points plus a dominated one.
    B = A + [(F(1, 2), F(9))]
    if capped(A, F(1, 2), F(3)) != capped(B, F(1, 2), F(3)):
        bad.append("cap minimum drifted on an equal upper set")

    # Ex ante cap on expected risk. Filtering pure rows with risk <= 1/2
    # keeps only (0, 2) and reports cost 2. The equal mixture of (0, 2) and
    # (1, 0) has risk 1/2 and cost 1. The pure filter is not that mixture.
    pure_cost = capped([(F(0), F(2)), (F(1), F(0))], F(1, 2), F(0))
    mix_risk = F(1, 2) * F(0) + F(1, 2) * F(1)
    mix_cost = F(1, 2) * F(2) + F(1, 2) * F(0)
    if pure_cost != F(2) or mix_risk != F(1, 2) or mix_cost != F(1) or not (mix_cost < pure_cost):
        bad.append(("binding mixture", pure_cost, mix_risk, mix_cost))


# ---------------------------------------------------------------------------
# Physical gross savings (numerical)
# ---------------------------------------------------------------------------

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


def adaptive_simpson(f, a, b, eps=1e-11):
    if b <= a:
        return 0.0
    fa, fb, fm = f(a), f(b), f((a + b) / 2)
    return _simpson(f, a, b, fa, fb, fm, eps, 48)


def heat(C, D):
    """H_C(D) for D in (0, 1/2). x = 1-2D."""
    x = 1 - 2 * D
    if x <= 1e-15:
        return 0.0
    x = min(x, 1 - 1e-15)
    up = 2 * math.atanh(x)
    sC = math.sqrt(C)

    def f(z):
        return math.exp(2 * math.asinh(sC * math.cosh(z / 2)))

    return x * adaptive_simpson(f, 0.0, up, 1e-11)


def technology_cost(C, W):
    """inf_{0<D<=1/2} heat(C,D) + W*D, by a grid plus a local golden search."""
    grid = 600
    best_v, best_d = None, None
    for i in range(1, grid + 1):
        D = 0.5 * i / grid
        val = heat(C, D) + W * D
        if best_v is None or val < best_v:
            best_v, best_d = val, D
    lo = max(1e-6, best_d - 0.5 / grid)
    hi = min(0.5 - 1e-9, best_d + 0.5 / grid)
    gr = (math.sqrt(5) - 1) / 2
    a, b = lo, hi
    c = b - gr * (b - a)
    d = a + gr * (b - a)
    fc = heat(C, c) + W * c
    fd = heat(C, d) + W * d
    for _ in range(60):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = heat(C, c) + W * c
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = heat(C, d) + W * d
    loc = min(fc, fd)
    return min(best_v, loc)


def gross_savings(C, w0=4.0):
    base = technology_cost(C, w0)
    out = []
    for m in (2, 3, 4):
        out.append(base - technology_cost(C, w0 * m) / m)
    return out


def check_physical(bad):
    # C = 16/9 fast jump; 8/9 nonmagnetic alpha=1; (16/9)*2/580 capped B=24, alpha=1.
    specs = [
        ("jump", 16 / 9, 4),
        ("nonmagnetic", 8 / 9, 3),
        ("capped", (16 / 9) * 2 / 580, 2),
    ]
    due = 0.13  # chosen to sit in the gap; not a measured charge
    table = {}
    for name, C, _expect in specs:
        g = gross_savings(C)
        table[name] = g
        if not (g[0] <= g[1] <= g[2]):
            bad.append(("savings not increasing", name, g))
    jump, nonmag, capped = table["jump"], table["nonmagnetic"], table["capped"]
    # The due was chosen for illustration: above the jump triple and the
    # nonmagnetic pair, below the jump quadruple, the nonmagnetic triple,
    # and the capped pair.
    if not (jump[1] < due < jump[2]):
        bad.append(("due not between jump triple and quadruple", jump, due))
    if not (nonmag[0] < due < nonmag[1]):
        bad.append(("due not between nonmagnetic pair and triple", nonmag, due))
    if not (due < capped[0]):
        bad.append(("due not below capped pair", capped, due))
    sizes = {}
    for name, C, expect in specs:
        g = table[name]
        least = next((m for m, v in zip((2, 3, 4), g) if v > due), None)
        sizes[name] = least
        if least != expect:
            bad.append(("entry size", name, least, expect, g))
    # Quoted six-decimal rows from the unverified scratch note. This is a
    # numerical comparison, with a tolerance wider than the last printed digit.
    quoted = {
        "jump": (0.054850, 0.108548, 0.160638),
        "nonmagnetic": (0.090106, 0.175615, 0.255293),
        "capped": (0.304537, 0.516026, 0.666045),
    }
    for name, row in quoted.items():
        for got, want in zip(table[name], row):
            if abs(got - want) > 5e-5:
                bad.append(("quoted savings", name, got, want))
    return table, sizes


# ---------------------------------------------------------------------------
# Drivers
# ---------------------------------------------------------------------------

def check_core_extension(bad):
    """Zero extension sums to F(O). It is a core vector of (N, F) only if F(N)=F(O).

    Three unit stakes, C(W)=min(W,1), dues 0, 0, 10, no tolls: O is the unpaid pair.
    """
    n = 3
    w = [F(1)] * n
    h = [F(0), F(0), F(10)]
    rows = [(F(0), F(1)), (F(1), F(0))]
    Fv, b = savings_from_cost(n, w, h, rows, lambda S: F(0))
    O, _, _ = smallest_maximizer(Fv, n)
    if O != 0b011 or Fv[O] != 1 or Fv[(1 << n) - 1] != -8:
        bad.append(("core extension values", O, Fv[O], Fv[(1 << n) - 1], Fv))
        return
    rep = audit(Fv, n, prices=b, full_paths=True)
    if any(rep.values()):
        bad.append(("core extension audit", rep))
    # Equal split of the opening pair is 1/2, 1/2, and the third user stays at 0.
    y = [F(0), F(0), F(0)]
    B = minimal_blocks(Fv, 0, n, n)
    if B != [0b011]:
        bad.append(("core extension opening", B))
        return
    y2, share = split_block(y, B[0], Fv[B[0]] - Fv[0], n)
    if share != F(1, 2) or y2 != [F(1, 2), F(1, 2), F(0)]:
        bad.append(("core extension payments", y2, share))
    if sum(y2, F(0)) != Fv[O] or sum(y2, F(0)) == Fv[(1 << n) - 1]:
        bad.append(("core extension sum", sum(y2, F(0)), Fv[O], Fv[(1 << n) - 1]))


def check_later_wider_cost(bad):
    """Five unit stakes, C(W)=min(W, 3/2), toll 5/2 on one triple.

    The only legal opening block has size 2. From that pair the complement
    needs a block of size 3, so r_*=3.
    """
    n = 5
    w = [F(1)] * n
    h = [F(0)] * n
    rows = [(F(0), F(1)), (F(3, 2), F(0))]
    triple = 0b11100

    def L_of(S, triple=triple):
        return F(5, 2) if S & triple else F(0)

    Fv, b = savings_from_cost(n, w, h, rows, L_of)
    if not supermodular(Fv, n):
        bad.append("later-wider cost menu is not supermodular")
        return
    O, _, _ = smallest_maximizer(Fv, n)
    opening = minimal_blocks(Fv, 0, n, n)
    outside = 0b00011
    if O != (1 << n) - 1 or r_star(Fv, O, n) != 3 or opening != [outside]:
        bad.append(("later-wider cost", O, r_star(Fv, O, n), opening, [Fv[s] for s in range(1 << n)]))
        return
    if exhaustive_min_width(Fv, outside, n) != 3:
        bad.append(("later-wider cut", exhaustive_min_width(Fv, outside, n)))
    rep = audit(Fv, n, prices=b, full_paths=True)
    if any(rep.values()):
        bad.append(("later-wider cost audit", rep))


def main():
    bad = []
    check_four_agent(bad)
    check_core_extension(bad)
    check_later_wider_cost(bad)
    check_wider_later(bad)
    check_tie_and_weak_gain(bad)
    check_network_counterexample(bad)

    counts = {
        "cost": 0,
        "convex": 0,
        "dp": 0,
        "nontrivial_O": 0,
        "rstar_hist": {},
        "later_wider": 0,
        "path_cap": 0,
    }
    kinds = ["positive", "flat", "perfect", "zero_due", "high_due", "equal", "zero_toll", "nonlaminar", "positive"]
    # More than the earlier 400, with the edge kinds mixed in.
    for seed in range(2400):
        rnd = random.Random(10_000 + seed)
        n = 4 + (seed % 3)  # 4, 5, 6
        kind = kinds[seed % len(kinds)]
        if kind == "nonlaminar":
            n = 5
        Fv, b, root, w, h, rows = random_cost_instance(n, rnd, kind)
        if not supermodular(Fv, n):
            bad.append(("cost model not supermodular", seed, kind))
            break
        # Full path payments on the smaller half; edge preservation is inside audit.
        rep = audit(Fv, n, prices=b, full_paths=(n <= 5 or seed % 5 == 0), path_cap=8000)
        if rep["path_cap"]:
            counts["path_cap"] += 1
        if any(rep[k] for k in rep if k != "path_cap"):
            bad.append(("cost fuzz", seed, n, kind, rep))
            break
        counts["cost"] += 1
        O, mx, _ = smallest_maximizer(Fv, n)
        if O:
            counts["nontrivial_O"] += 1
            rs = r_star(Fv, O, n)
            counts["rstar_hist"][rs] = counts["rstar_hist"].get(rs, 0) + 1
            opening = exhaustive_min_width(Fv, 0, n)
            if opening is not None and rs > opening:
                counts["later_wider"] += 1
        if root is not None and seed % 3 == 0:
            for S in (0, min(O, (1 << n) - 2)):
                got = dp_min_width(root, n, w, h, rows, S, Fv)
                want = exhaustive_min_width(Fv, S, n)
                if got != want:
                    bad.append(("dp fuzz", seed, S, got, want))
                    break
            else:
                counts["dp"] += 1
            if bad:
                break
        # A dominated extra row does not move F.
        if seed % 17 == 0:
            rows2 = list(rows) + [(F(100), F(100))]
            L_of = (lambda S, root=root: tree_L(root, S)) if root is not None else (
                lambda S, Fv=Fv: F(0)
            )
            # For nonlaminar, rebuild is unnecessary: dominated row cannot change C.
            def C1(W, rows=rows):
                return min(c + W * d for c, d in rows)

            def C2(W, rows2=rows2):
                return min(c + W * d for c, d in rows2)

            for mask in range(1 << n):
                W = sum((w[i] for i in range(n) if mask & (1 << i)), F(0))
                if C1(W) != C2(W):
                    bad.append(("dominated row", seed))
                    break
            if bad:
                break

    for seed in range(800):
        rnd = random.Random(50_000 + seed)
        n = 3 + (seed % 4)  # 3..6
        Fv = random_convex(n, rnd)
        if not supermodular(Fv, n):
            bad.append(("unanimity cone not supermodular", seed))
            break
        rep = audit(Fv, n, prices=None, full_paths=(n <= 5), path_cap=8000)
        if rep["path_cap"]:
            counts["path_cap"] += 1
        if any(rep[k] for k in rep if k != "path_cap"):
            bad.append(("convex fuzz", seed, n, rep))
            break
        counts["convex"] += 1

    rnd = random.Random(7)
    check_interface(bad, rnd)
    table, sizes = check_physical(bad)

    print("four-agent, wider-later, tie, network counterexample, fuzz, interface, physical: done")
    print("cost instances", counts["cost"], "nontrivial terminal clubs", counts["nontrivial_O"])
    print("width histogram", dict(sorted(counts["rstar_hist"].items())))
    print("cost-model instances with a later cut wider than the opening block", counts["later_wider"])
    print("convex instances", counts["convex"], "tree-dp comparisons", counts["dp"])
    print("path enumerations that hit the cap", counts["path_cap"])
    for name, row in table.items():
        print(name, "gross savings pair/triple/four", [round(v, 6) for v in row], "least entry", sizes[name])
    if bad:
        print("FAILURES", len(bad))
        for item in bad[:12]:
            print(" ", item)
        return 1
    print("BRIDGE CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
