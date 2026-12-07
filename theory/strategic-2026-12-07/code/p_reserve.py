"""F1–F5: exact first-hit probabilities, feasibility, and large-player gain."""

from fractions import Fraction as F
from math import comb


def bits(n):
    return [(F(k, n), F(comb(n, k), 2**n)) for k in range(n + 1)]


def main():
    half = F(1, 2)
    for n in (1, 3, 9, 31, 101):
        samples = bits(n)
        p_hit = sum(p for m, p in samples if half - m <= 0)
        err_l1 = sum(2 * p * abs(m - half) for m, p in samples)
        assert err_l1**2 <= F(1, n)
        assert p_hit == half and half - half == 0  # equality is ruin
        # A covered player cannot hit; an exposed player hits with p_hit.
        # The optimal population exposure probability is cap / limit risk.
        pi = half / 1
        assert pi * p_hit <= half and p_hit <= half
        gain = (1 - pi) - (1 - 1)
        assert gain == half
        print(f"threshold: N={n}, finite hit={p_hit}, limit hit=1, "
              f"finite legal gain from exposure={gain}")

    n = 16
    r_inf = (1, F(1, 4), F(5, 4))
    d = F(1, 8)
    p_ever = p_terminal = expected_sup = F(0)
    for m, p in bits(n):
        r1 = F(3, 4) - m
        path = (1, r1, r1 + 1)
        p_ever += p * (min(path) <= 0)
        p_terminal += p * (path[-1] <= 0)
        expected_sup += p * max(abs(x - y) for x, y in zip(path, r_inf))
    omega = int(abs(min(r_inf)) <= d)
    bound = omega + expected_sup / d
    assert 0 < p_ever <= bound and p_terminal == 0 and min(r_inf) > 0
    print(f"recovery: N={n}, finite first hit={p_ever}, limit first hit=0, "
          f"terminal hit={p_terminal}, margin({d})={omega}, (4) bound={bound}")

    heavy, threshold = F(2, 3), F(3, 5)
    for n in (2, 5, 17):
        expected = p_hit = F(0)
        for big in (0, 1):
            for light_mean, p in bits(n - 1):
                m = heavy * big + (1 - heavy) * light_mean
                assert (m >= threshold) == bool(big)
                expected += p * m / 2
                p_hit += p * (m >= threshold) / 2
        assert threshold - expected == F(1, 10) and p_hit == half
        bill_off, bill_on = 1, 1 - heavy + F(1, 3)
        assert bill_off - bill_on == F(1, 3)
        print(f"dominant: N={n}, mean gap={threshold - expected}, "
              f"hit={p_hit}, atomless hit=0, heavy-role gain={bill_off - bill_on}")


if __name__ == "__main__":
    main()
