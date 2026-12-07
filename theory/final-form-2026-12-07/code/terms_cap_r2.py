"""Finite cap LP/dual and ledger examples, exact arithmetic on synthetic rows."""
from fractions import Fraction as F
from itertools import product


def verify(rows, eps):
    pure = [j for r, j in rows if r <= eps]
    allowed = pure.copy()
    for r, j in rows:
        for s, k in rows:
            if r < eps < s:
                allowed.append(((s-eps)*j+(eps-r)*k)/(s-r))
    v = min(allowed)
    lam = max([F(0)] + [(v-j)/(r-eps) for r, j in rows if r > eps])
    dual = min(j+lam*(r-eps) for r, j in rows)
    assert dual == v
    return min(pure), v, lam


def main():
    fee = lambda n, m: int(n+m > 0)
    interaction = fee(1, 1)-fee(1, 0)-fee(0, 1)+fee(0, 0)
    assert interaction == -1
    a = [F(i, 4) for i in range(5)]
    assert all(x + (1-x) == fee(1, 1) for x in a)
    print(f"activation mixed difference={interaction}; "
          f"diagonal-only price fits include {[(str(x), str(1-x)) for x in a]}")
    risk = (F(0), F(1, 2), F(1))
    rows = list(zip(risk, (F(2), F(3, 2), F(0))))
    pure, mixed, lam = verify(rows, F(1, 2))
    assert (pure, mixed, lam) == (F(3, 2), 1, 2)
    print(f"cap=1/2: pure={pure}, mixed={mixed}, supporting price={lam}, "
          f"penalized endpoints={rows[0][1]+lam*risk[0]},{rows[-1][1]+lam*risk[-1]}")
    count = 0
    for scores in product(range(4), repeat=3):
        for k in range(5):
            verify(list(zip(risk, map(F, scores))), F(k, 4))
            count += 1
    print(f"one-cap supporting bounds agree with exact vertex minima: {count} finite programs")


if __name__ == "__main__":
    main()
