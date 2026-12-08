"""Static binary builds only. Each factor row is (expected cost, risk contribution)."""
from fractions import Fraction as F
from itertools import product, combinations
from math import lcm


def bits(n):
    return product(range(2), repeat=n)


def key(scope, assignment):
    return tuple(assignment[i] for i in scope)


def score(factors, x):
    rows = [table[key(scope, x)] for scope, table in factors]
    return tuple(sum((row[i] for row in rows), F(0)) for i in (0, 1))


def oracle(order, factors, price=F(0), dropped=()):
    """Bucket minimum (penalized score, risk tie-break); dropped rows use floors."""
    assert price >= 0
    order = tuple(order)
    rank = {v: i for i, v in enumerate(order)}
    buckets = [[] for _ in order]
    constant = [F(0), F(0)]
    trace = []
    width = 0

    def put(scope, table):
        if scope:
            buckets[min(rank[i] for i in scope)].append((scope, table))
        else:
            for j in (0, 1):
                constant[j] += table[()][j]

    for i, (scope, table) in enumerate(factors):
        values = {s: (c + price*r, r) for s, (c, r) in table.items()}
        if i in dropped:
            put((), {(): (min(v[0] for v in values.values()), F(0))})
        else:
            put(scope, values)
    for v, bucket in zip(order, buckets):
        sep = tuple(sorted({i for scope, _ in bucket for i in scope if i != v}))
        width = max(width, len(sep))
        msg, choices = {}, {}
        for s in bits(len(sep)):
            x = dict(zip(sep, s))
            candidates = []
            for b in (0, 1):
                x[v] = b
                candidates.append((*score(bucket, x), b))
            amount, risk, choices[s] = min(candidates)
            msg[s] = amount, risk
        trace.append((v, sep, choices))
        put(sep, msg)
    x = {}
    for v, sep, choices in reversed(trace):
        x[v] = choices[key(sep, x)]
    return constant[0], x, width


def certificate(order, factors, cap, price, dropped, incumbent):
    """incumbent = ((weight, build), ...), in the declared coordination class."""
    assert all(w >= 0 for w, _ in incumbent) and sum(w for w, _ in incumbent) == 1
    u = r = F(0)
    for w, x in incumbent:
        j, rx = score(factors, x)
        u += w*j
        r += w*rx
    if r > cap:
        raise ValueError("incumbent exceeds cap")
    val, x, width = oracle(order, factors, price, dropped)
    return val - price*cap, u, x, width


def pure_unary(menus, budget):
    """Nonnegative integer risk units. Each local choice is (cost, units)."""
    value = [F(0)]*(budget+1)
    trace = []
    for menu in menus:
        choices = [min(((value[b-r]+c, a) for a, (c, r) in enumerate(menu)
                        if r <= b and value[b-r] is not None), default=(None, None))
                   for b in range(budget+1)]
        value = [v for v, _ in choices]
        trace.append([a for _, a in choices])
    if value[budget] is None:
        return None, ()
    b, x = budget, []
    for menu, policy in reversed(list(zip(menus, trace))):
        x.append(policy[b])
        b -= menu[x[-1]][1]
    return value[budget], tuple(reversed(x))


def public_opt(order, factors, cap):
    """One ex ante cap, exact additive risk in [0,1] and free common draw."""
    dc = lcm(*(c.denominator for _, t in factors for c, _ in t.values()))
    dr = lcm(cap.denominator, *(r.denominator for _, t in factors for _, r in t.values()))
    norm = [(s, {k: (int(c*dc), int(r*dr)) for k, (c, r) in t.items()})
            for s, t in factors]
    span = sum(max(c for c, _ in t.values()) - min(c for c, _ in t.values())
               for _, t in norm)
    budget = cap*dr

    def query(p):
        _, x, _ = oracle(order, norm, p)
        c, r = score(norm, x)
        return c, r, x

    lo, hi = F(0), F(span + 1)
    a = query(lo)
    if a[1] <= budget:
        return ((F(1), a[2]),), F(0)
    b = query(hi)
    if b[1] > budget:
        return (), None
    while (hi-lo)*dr**2 >= 1:
        mid = (lo+hi)/2
        candidate = query(mid)
        if candidate[1] > budget:
            lo, a = mid, candidate
        else:
            hi, b = mid, candidate
    price = (b[0]-a[0])/(a[1]-b[1])
    w = (budget-b[1])/(a[1]-b[1])
    return tuple((q, x) for q, x in ((w, a[2]), (1-w, b[2])) if q), price*dr/dc


def test():
    order = (0, 1, 2)
    def edge(i, j, fee):
        return (i, j), {s: (fee*int(s[0] == s[1]), F(0)) for s in bits(2)}
    factors = [((0,), {(0,): (F(1, 2), 0), (1,): (0, F(1, 2))}),
               edge(0, 1, 1), edge(1, 2, 1), edge(0, 2, F(1, 4))]
    cap = F(1, 4)
    # Independent exhaustive check confined to the eight labelled builds.
    def replay(x):
        a, b, c = x
        return F(1-a, 2) + (a == b) + (b == c) + F(a == c, 4), F(a, 2)
    rows = [replay(x) for x in bits(3)]
    pure = min(j for j, r in rows if r <= cap)
    ref = [pure]
    for (j, r), (k, s) in combinations(rows, 2):
        if min(r, s) < cap < max(r, s):
            w = (cap-s)/(r-s)
            ref.append(w*j+(1-w)*k)
    mix, price = public_opt(order, factors, cap)
    lo, hi, _, width = certificate(order, factors, cap, price, set(), mix)
    assert lo == hi == min(ref) == F(1, 2)
    print(f"8 builds: brute pure={pure}, brute public={min(ref)}")
    print(f"exact width={width}, price={price}, [L,U]=[{lo},{hi}]")
    print("public:", ", ".join(f"{w} on {''.join(map(str,key(order,x)))}" for w,x in mix))
    low, high, _, wd = certificate(order, factors, cap, price, {3}, mix)
    cut_val, cut_x, _ = oracle(order, factors, price, {3})
    jc, rc = score(factors, cut_x)
    assert wd == 1 and low == F(1, 4) and high-low == F(1, 4)
    assert jc == pure and rc == 0 and jc-low == F(1, 4) + price*(cap-rc)
    print(f"cut width={wd}, public [{low},{high}], pure [{cut_val-price*cap},{jc}]")
    # Endpoint/interior breakpoints, zero risk, tied and slack rows, empty cap slice.
    for e in (F(0), F(1, 7), F(1, 2), F(1)):
        mix, p = public_opt(order, factors, e)
        l, u, *_ = certificate(order, factors, e, p, set(), mix)
        assert l == u == F(3, 4)-min(F(1, 2), e)
    assert public_opt(order, factors + [((), {(): (0, F(1, 8))})], F(0)) == ((), None)
    # A three-member path: top-down own terms see only the immediately prior bit.
    # Three distinct risk/cost trade-offs and rational breakpoints.
    terms = [((i,), {(0,): (c, 0), (1,): (0, r)}) for i, (c, r) in
             enumerate(zip((F(5, 3), F(2), F(1, 7)), (F(1, 6), F(1, 3), F(1, 2))))]
    terms += [edge(0, 1, F(1, 5)), edge(1, 2, F(1, 9))]
    rows = [score(terms, x) for x in bits(3)]
    for k in range(19):
        e = F(k, 18)
        mix, p = public_opt(order[::-1], terms, e)
        l, u, _, wd = certificate(order[::-1], terms, e, p, set(), mix)
        possible = [j for j, r in rows if r <= e]
        for (j, r), (h, s) in combinations(rows, 2):
            if min(r, s) < e < max(r, s):
                w = (e-s)/(r-s)
                possible.append(w*j+(1-w)*h)
        assert l == u == min(possible) and wd == 1
    print("depth-2 parent path: width=1, 19 caps agree with all eight builds and their pairs")
    weights = (3, 5, 7)
    menus = [[(F(w), 0), (F(0), w)] for w in weights]
    for b in range(sum(weights)+1):
        v, x = pure_unary(menus, b)
        used = lambda x: sum(w*i for w, i in zip(weights, x))
        assert used(x) <= b and v == sum(weights)-used(x)
        assert v == min(sum(weights)-used(y) for y in bits(3) if used(y) <= b)
    total = sum(weights)
    public = min(q * total for q in [F(k, 100) for k in range(101)] if (1 - q) <= F(9, 15))
    q = 1 - F(9, 15)                      # all-protected (cost 15, risk 0) with weight q, all-unprotected (0, 1)
    assert q * total == 6 and public == 6
    v9, _ = pure_unary(menus, 9)
    print(f"unary pure: 16 budgets agree with brute; budget 9/15 costs {v9} (public {q * total})")


if __name__ == "__main__":
    test()
