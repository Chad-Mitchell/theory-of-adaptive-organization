"""Synthetic arithmetic for Item 3. No files, training runs or field data."""
from fractions import Fraction as F
from itertools import product
from math import e, pi
import sympy as sp


def main():
    # Means for a uniform interval; the good and bad path bounds do not
    # depend on these averages.
    means = [F(lo*lo + lo*hi + hi*hi, 3) for lo, hi in [(-1, 1), (4, 36)]]
    assert 32/(pi*e) > 2 and max(x*x for x in (-1, 1)) < 2 < 4**2
    print(f"T11: entropy-power floor={32/(pi*e):.6f} > income=2; "
          f"mean increment={2-sum(means)/2}; eventual ruin={F(1,2)}")
    assert all((s-s)**2 == 0 and s*s+(-s)**2 == 2 for s in (-1, 1))
    k01, k10 = F(1, 2), F(1, 4)
    lo, hi = (1-k10)/2, (1+k01)/2
    for i, old in product(range(17), (0, 1)):
        p = F(i, 16)
        risks = (p, 1-p)
        gain = risks[old] - (risks[1-old] + (k01, k10)[old])
        assert (gain > 0) == ((p > hi) if old == 0 else (p < lo))
    switches = [k < x*x for x, k in enumerate([1, F(1, 2), 5])]
    assert switches == [False, True, False]
    print(f"UFR: opposite kicks cost 2 in squared steps, 0 in final displacement; "
          f"inaction interval=[{lo},{hi}]; non-band reset decisions={switches}")
    p, fee = F(1, 4), F(3, 8)
    d, cumulative, rates = F(0), F(0), []
    for length in range(1, 33):
        cumulative += d
        d = p + (1-2*p)*d
        assert d == (1-(1-2*p)**length)/2
        rates.append((fee+cumulative)/length)
    assert min(rates) == F(5, 16) and rates.index(min(rates))+1 == 2
    print(f"age-only example: p={p}, fee={fee}, period=2, rate={min(rates)}, never=1/2")
    xx, xm, mm = sp.symbols("xx xm mm")
    cov = sp.Matrix([[xx, xm], [xm, mm]])
    costs = []
    for s, fee in [(1, 0), (sp.Rational(1, 2), sp.Rational(1, 10))]:
        A = sp.Matrix([[s, 0], [-1, 1]])
        eq = A*cov + cov*A.T - 2*sp.diag(s, 1)
        sol = sp.solve(list(eq), [xx, xm, mm], dict=True)[0]
        loss = (xx-2*xm+mm).subs(sol)
        qx, qm = s*(sol[xx]-1), loss-1
        costs.append(qx+qm+fee+loss)
        print(f"CL11: s={s} Qx={qx} Qm={qm} loss={loss} fee={fee} J={costs[-1]}")
    assert costs == [2, sp.Rational(53, 30)] and 2-(costs[1]-sp.Rational(1, 10)) == sp.Rational(1, 3)
    st = (0, 1)
    path = [st]
    for _ in range(2):
        st = st[::-1]
        path.append(st)
    assert path[0] == path[2] != path[1] and all(x != y for x, y in path)
    print(f"simultaneous response orbit: {path}")


if __name__ == "__main__":
    main()
