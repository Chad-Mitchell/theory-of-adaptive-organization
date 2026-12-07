"""Exact certificates for the two finite games in ITEM_01_transfer.md."""
from fractions import Fraction as Q
from itertools import product


ZERO, ONE = Q(0), Q(1)
UNIT = ZERO, ONE
BITS = (0, 1)


def table(f):
    return tuple(tuple(Q(f(i, j)) for j in BITS) for i in BITS)


def at(m, p, q):
    """Expected cell under independent Bernoulli(p), Bernoulli(q)."""
    return sum(a * b * m[i][j]
               for i, a in enumerate((1-p, p))
               for j, b in enumerate((1-q, q)))


def swap(m):
    return tuple(zip(*m))


def crossing(a, b):
    """Zero of the affine function with values a,b at 0,1."""
    return None if a == b else -a / (b-a)


def cap_interval(m, cap, q):
    """Feasible own probability interval against q (None for empty)."""
    a, b = at(m, ZERO, q), at(m, ONE, q)
    if max(a, b) <= cap:
        return UNIT
    if min(a, b) > cap:
        return None
    root = crossing(a-cap, b-cap)
    return (ZERO, root) if a < b else (root, ONE)


def reply(m, q, interval):
    lo, hi = interval
    slope = at(m, ONE, q) - at(m, ZERO, q)
    return (lo, lo) if slope > 0 else (hi, hi) if slope < 0 else interval


def security(m, risk, cap):
    # Each opposing bit is a complete policy. Intersect both safety constraints.
    slices = [cap_interval(risk, cap, t) for t in UNIT]
    lo, hi = max(s[0] for s in slices), min(s[1] for s in slices)
    assert lo <= hi
    diff = [at(m, x, ZERO)-at(m, x, ONE) for x in UNIT]
    kink = crossing(*diff)
    candidates = {lo, hi}
    if kink is not None and lo <= kink <= hi:
        candidates.add(kink)
    # The upper envelope of two affine costs is affine between kinks.
    value, arg = min((max(at(m, x, t) for t in UNIT), x) for x in candidates)
    return (lo, hi), arg, value


def read_game():
    cap = Q(1, 3)
    fees, stakes = (Q(1, 2), Q(3, 4)), (ONE, Q(3, 2))
    own_risk = table(lambda i, j: Q(i, 2))
    # Each cost matrix is oriented (own bit, other bit).
    costs = [table(lambda i, j: fee*i + w*(i == j == 0))
             for fee, w in zip(fees, stakes)]
    intervals, switches = [], []
    for who, m in zip("AB", costs):
        bounds, arg, value = security(m, own_risk, cap)
        intervals.append(bounds)
        slope = [at(m, ONE, t)-at(m, ZERO, t) for t in UNIT]
        cut = crossing(*slope)
        assert slope[0] < 0 < slope[1]
        switches.append(cut)
        lo, hi = bounds
        print(f"{who}: BR={hi} if other<{cut}, [{lo},{hi}] at {cut}, "
              f"{lo} if other>{cut}; security cost={value} at {arg}")

    def team(p, q):
        return at(costs[0], p, q) + at(costs[1], q, p)

    # An interior choice requires its owner to be indifferent. That puts the
    # opponent at a switch, itself interior, so the opponent must be indifferent
    # too. Thus only corners and the intersection of switches can be equilibria.
    for i, cut in enumerate(switches):
        lo, hi = intervals[1-i]
        assert lo < cut < hi
    axes = [(*intervals[i], switches[1-i]) for i in BITS]
    equilibria = []
    for p, q in product(*axes):
        a, b = reply(costs[0], q, intervals[0])
        c, d = reply(costs[1], p, intervals[1])
        if a <= p <= b and c <= q <= d:
            equilibria.append((p, q))
    # Multiaffine costs on the fixed rectangle attain a minimum at a corner.
    corners = {v: team(*v) for v in product(*intervals)}
    opt = min(corners.values())
    winners = [v for v in corners if corners[v] == opt]
    assert len(winners) == 1
    p, q = winners[0]
    print(f"team (independent): ({p},{q}) cost={opt}")
    for p, q in sorted(equilibria):
        print(f"Nash ({p},{q}): team={team(p,q)} gap={team(p,q)-opt}")
    print(f"worst Nash / team optimum={max(team(*v) for v in equilibria)/opt}")

    # Optional different comparator: a team allowed a common lottery.
    # Dual lower bound T(i,j) >= fee_B - (fee_B-fee_A)*i on all four cells.
    a, b = fees
    assert all(team(i, j) >= b-(b-a)*i for i, j in product(UNIT, repeat=2))
    p = intervals[0][1]
    q = ONE-p
    assert intervals[1][0] <= q <= intervals[1][1]
    assert p*team(ONE, ZERO)+q*team(ZERO, ONE) == b-(b-a)*p
    print(f"team (shared draw): A alone {p}, B alone {q}; cost={p*a+q*b}")


def cap_failure():
    cap = Q(1, 2)
    row_j = table(lambda i, j: 1-i)
    col_j = table(lambda i, j: i != j)
    row_r = table(lambda i, j: cap + cap*i*j)
    col_r = table(lambda i, j: (1-i)*j)
    # Four corner identities certify the bilinear expressions on the whole
    # square, not on a grid. Row always wants the largest feasible p.
    for p, q in product(UNIT, repeat=2):
        assert at(row_r, p, q)-cap == cap*p*q
        assert at(row_j, p, q) == ONE-p
        assert at(col_r, p, q) == (ONE-p)*q
    # pq=0 is exhaustive: q=0 gives p=1 uniquely; q>0 forces p=0.
    for case, p in (("q=0", ONE), ("q>0", ZERO)):
        if case == "q=0":
            assert reply(row_j, ZERO, cap_interval(row_r, cap, ZERO)) == (p, p)
        bounds = cap_interval(swap(col_r), cap, p)
        lo, hi = reply(swap(col_j), p, bounds)
        assert lo == hi and ((lo > 0) if case == "q=0" else (lo == 0))
        print(f"cap game {case}: row BR={p}, column BR there={lo}; impossible")
    print("cap-feasible equilibria: none")


if __name__ == "__main__":
    read_game()
    cap_failure()
