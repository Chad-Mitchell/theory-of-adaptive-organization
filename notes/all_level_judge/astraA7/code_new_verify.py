"""Exact finite witnesses and renewal arithmetic for VERIFY.md."""

from fractions import Fraction as F
from itertools import product

from checks import check_pe, pure_value


def check_static():
    half = F(1, 2)
    a = [(4, F(0)), (3, half), (0, F(1))]
    assert max(r + s for _, r in a for s in (0, half)) == F(3, 2)
    fixed = [(j + F(c), r) for (j, r), c in product(a, (0, 1))]
    assert pure_value(fixed, half) == 3
    assert check_pe(fixed, half, "CE1 repaired") == 2

    # A fails with probability 1/2 if cheap; B fails surely if cheap.
    for safe_a in (1, 2):
        rows = [(F(safe_a + 1), F(0)), (F(1), half),
                (F(safe_a), F(1)), (F(0), F(1))]
        assert pure_value(rows, half) == check_pe(rows, half, "union") == 1
        if safe_a == 1:
            # SS/CC and CS/SC give identical marginals.
            assert (rows[0][1] + rows[3][1]) / 2 == half
            assert (rows[1][1] + rows[2][1]) / 2 == F(3, 4)
        else:
            assert 3 * half < safe_a and 3 > 1
            assert [j + 3 * r for j, r in rows] == [3, F(5, 2), 5, 3]

    rows = [(F(1), F(0)), (F(0), half)]
    for cap in (half, F(1, 4), F(0)):
        assert check_pe(rows, cap, "jump") == 1 - 2 * cap
    p = F(1, 3)
    assert 3 - 2 * p == 2 + p == F(7, 3)


def check_renewal():
    # exp(z*b) = 2. The continuous stopping argument is in VERIFY.md.
    e = F(2)
    reach = 2 / (e + 1 / e)
    assert reach == F(4, 5) and (e - 1) / (e + 1) == F(1, 3)

    def policy(q):
        # q = cheap probability freshly sampled at each reset.
        p, k = q / 2, 1 - q / 2
        assert k + p == 1
        denom = 1 - reach * (1 - p)
        risk = reach * p / denom
        # Expected running cost until exit or expiry = (1-reach)*H(0) - reach*K.
        # Store total cost as a pair of coefficients on H(0) and 1.
        cost = ((1 - reach) / denom, reach * (k - 1) / denom)
        assert cost == (1 - risk, -risk)  # J + (H(0)+1)*risk = H(0)
        return (risk, *cost)

    safe, cheap, fresh = map(policy, (F(0), F(1), F(1, 2)))
    assert (safe[0], cheap[0], fresh[0]) == (0, F(2, 3), F(1, 2))
    assert tuple((s + 3 * c) / 4 for s, c in zip(safe, cheap)) == fresh
    assert policy(F(3, 4))[0] == F(3, 5)


if __name__ == "__main__":
    check_static()
    check_renewal()
    print("Static repairs, union witnesses and reset lotteries passed.")
