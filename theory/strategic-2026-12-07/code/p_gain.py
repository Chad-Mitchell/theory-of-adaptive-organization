"""D1–D4: price every reachable query/prediction row, exactly."""

from fractions import Fraction as F
from itertools import product
from math import comb


N, fee, cap = 16, F(1, 16), F(1, 2)
# After one's private bit: (buy?, prediction without report / on 0, on 1).
options = [(False, a, a) for a in range(2)]
options += [(True, a0, a1) for a0, a1 in product(range(2), repeat=2)]
rows = list(product(options, repeat=2))


def ledger(row, population):
    bill = hit = F(0)
    for own in range(2):
        buy, a0, a1 = row[own]
        # Conditional on own bit, the other N-1 bits are still fair.
        masses = [(F(1, 2), F(1))] if population else [
            (F(k + own, N), F(comb(N - 1, k), 2 ** (N - 1)))
            for k in range(N)
        ]
        for m, prob in masses:
            p1 = (1 - m) * a0 + m * a1 if buy else F(a0)
            bill += prob * ((1 - p1) * m + p1 * (1 - m) + buy * fee) / 2
            hit += prob * p1 / 2
    return bill, hit


def main():
    finite = {r: ledger(r, False) for r in rows}
    limit = {r: ledger(r, True) for r in rows}
    default = (options[0], options[0])
    own_bit = (options[0], options[1])
    assert limit[default] == finite[default] == (F(1, 2), 0)
    assert min(j for j, _ in limit.values()) == limit[default][0]
    best = min(j for j, _ in finite.values())
    assert finite[own_bit] == (best, cap)
    # The minimum over ALL pure rows is attained feasibly, hence is the
    # constrained lottery optimum as well (all mixtures average their bills).
    gain = finite[default][0] - best
    assert gain == F(1, 2 * N)
    d = sum(F(comb(N, k), 2**N) * abs(2 * F(k, N) - 1)
            for k in range(N + 1))
    assert d**2 <= F(1, N)  # multinomial L1 bound, K=2
    # D_t is the same at both dates. L=a=1/2, B=1, H=2.
    for r in rows:
        assert abs(finite[r][0] - limit[r][0]) <= 2 * d
        assert abs(finite[r][1] - limit[r][1]) <= d
    # D2: check the two directions of the exact-cap repair row by row.
    e = max(abs(finite[r][1] - limit[r][1]) for r in rows)
    theta = e / (cap + e)  # default has zero risk in both games
    for src, dst in ((finite, limit), (limit, finite)):
        for r in rows:
            if src[r][1] <= cap:
                assert (1 - theta) * dst[r][1] + theta * dst[default][1] <= cap
    print(f"N={N}, rows={len(rows)}, fee={fee}, cap={cap}")
    print(f"limit incumbent bill={limit[default][0]}, finite optimum bill={best}, "
          f"risk={finite[own_bit][1]}, maximum legal gain={gain}")
    print(f"per-date E||M-m||_1={d}, max risk discrepancy={e}, "
          f"two-way repair weight={theta}")


if __name__ == "__main__":
    main()
