"""Replay the small mathematical witnesses in Items 1 and 2, using exact arithmetic."""
from fractions import Fraction as F
from itertools import product, combinations
import sympy as sy


def minimax(points):
    """Linear objective max(row0,row1) on the convex hull of two-task scores."""
    vals = [max(z) for z in points]
    for (a, b), (c, d) in combinations(points, 2):
        diff = (a-b) - (c-d)
        if diff:
            p = (d-c)/diff
            if 0 <= p <= 1:
                v = p*a+(1-p)*c
                assert v == p*b+(1-p)*d
                vals.append(v)
    return min(vals)


def main():
    bits = tuple(product(range(2), repeat=2))
    for i, j in product(range(2), repeat=2):
        assert {x^y for x, y in bits if (x, y)[i] == j} == {0, 1}
    e = sy.symbols("e")
    err = sum(e**sum(t)*(1-e)**(3-sum(t)) for t in product(range(2), repeat=3) if sum(t) >= 2)
    assert sy.expand(err - (3*e**2-2*e**3)) == 0
    assert sy.expand(e-err-e*(1-e)*(1-2*e)) == 0
    joint = 1-(1-F(1,4))**2
    assert F(1,4) < F(1,3) < joint
    print(f"parity: both singletons blind; majority error={sy.expand(err)}; any-ruin={joint}")

    p = sy.symbols("p")
    for lhs, rhs in [(F(1,2), p/2), (1-p, (1-p)/2)]:
        assert sy.expand(lhs - (1-p)/2 - rhs) == 0
    blind = [(F(1,2), F(1,2)), (F(0), F(1))]
    for fee in (F(0), F(1,8), F(1,4), F(1,3)):
        menu = blind + [(fee+a[0], fee+b[1]) for a, b in product(blind, repeat=2)]
        abs_cost = minimax(menu)
        regret = minimax([(x, y-F(1,2)) for x, y in menu])
        assert abs_cost == F(1,2) and regret == min(fee, F(1,4))
        print(f"H3 fee={fee}: worst cost={abs_cost}, worst regret={regret}")

    a, b = (F(1), F(1,4)), (F(3,5), F(3,5))
    assert sum(a)/2 > sum(b)/2 and a[0]*a[1] < b[0]*b[1]
    assert sum(a)/2 == F(5,8) and a[0]*a[1] == F(1,2)**2
    # H4: absorbing failure now vs two safe report branches with different actions.
    p0, safe = F(1,5), (F(3,10), F(1,2))
    risk = ((F(1,4), F(1,8)), (F(1,3), F(1,2)))
    assert p0+sum(safe) == 1
    best = p0 + sum(s*min(row) for s, row in zip(safe, risk))
    assert best == min(p0+sum(safe[i]*risk[i][a[i]] for i in range(2))
                       for a in product(range(2), repeat=2)) == F(97,240)
    print(f"H4 arithmetic survival={sum(a)/2},{sum(b)/2}; geometric=1/2,3/5; tree ruin={best}")

    x = sy.symbols("x")
    gap = (3-5*x/2)-(1-x)
    assert sy.expand(gap-(2-3*x/2)) == 0 and gap.subs(x,1) == F(1,2)
    # Matched-error OU formula: check onset and convexity symbolically.
    x, k, v = sy.symbols("x k v", positive=True)  # k=kBT*a, v=s*v_item
    H = k*(v-x)/x
    assert sy.simplify(sy.diff(H,x).subs(x,v)+k/v) == 0
    assert sy.simplify(sy.diff(H,x,2)-2*k*v/x**3) == 0
    # Review witness: s=2, kBT*a=1, variance per mode=1, stake=2.
    heats, totals = [], []
    for copies in (1, 2):
        heat = copies * H.subs({k: 1, v: 2})
        total = heat + 2*x
        x_opt, = sy.solve(sy.diff(total, x), x)  # x is positive, objective strictly convex
        assert x_opt < 2
        heats.append(sy.simplify(heat.subs(x, x_opt)))
        totals.append(sy.simplify(total.subs(x, x_opt)))
    assert heats[0] > heats[1] and totals[0] < totals[1]
    print(f"OU at own optima: shared/local heat={heats[0]},{heats[1]}; total={totals[0]},{totals[1]}")
    # Same cost-bit curve, different target relevance, with contingent Bayes guesses.
    res = []
    for i in (0, 1):
        loss = min(sum(F(int(table[pair[i]] != pair[0]), 4) for pair in bits)
                   for table in product(range(2), repeat=2))
        res.append(min(4*F(1,2), 1+4*loss))
    assert res == [1, 2]
    print(f"LY-2 min invasion gap=1/2; shared OU onset=k/v; same-curve minima={res[0]},{res[1]}")
    # Quarter- and zero-error currency optima via vertices at or below loss cap.
    for cap in (F(1,4), F(0)):
        rows = [(F(2-i,4), F(i), (F(0), F(1), F(3))[i]) for i in range(3)]
        vals = [r[1:] for r in rows if r[0] <= cap]
        for r, s in combinations(rows, 2):
            if r[0] > cap > s[0]:
                q = (cap-s[0])/(r[0]-s[0])
                vals.append(tuple(q*r[i]+(1-q)*s[i] for i in (1, 2)))
        t, d = (min(v[i] for v in vals) for i in range(2))
        assert (t, d) == ((1,1) if cap else (2,3))
        print(f"error cap={cap}: min minutes={t}, min dollars={d}")


if __name__ == "__main__":
    main()
