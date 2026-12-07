"""P1–P2: normalized multipliers and finite-time shares in exact arithmetic."""

from fractions import Fraction as F


def multipliers(x, f_a, f_b):
    mean = x * f_a + (1 - x) * f_b
    return f_a / mean, f_b / mean


def persistent(x):
    return multipliers(x, 2 - x, 1 + x)


def main():
    x = F(1, 2)
    for t in range(1, 11):
        x *= multipliers(x, 1, 2)[0]
        assert x == F(1, 1 + 2**t)
    assert multipliers(F(0), 1, 2) == (F(1, 2), 1)
    print(f"constant fecundities: share at H={t}: {x}; "
          "all-B resident: rare multiplier=1/2, resident multiplier=1")

    for endpoint in map(F, (0, 1)):
        a, b = persistent(endpoint)
        assert (a, b) == ((2, 1) if endpoint == 0 else (1, 2))
        # Sign of (log(a)+log(b))/2 is the sign of a*b-1.
        assert a * b == 2 and endpoint * a == endpoint
        print(f"frequency dependence: x={endpoint}: A multiplier={a}, "
              f"B multiplier={b}, twice weighted log margin=log({a*b})")
    h = 4
    for n in (16, 256, 4096):
        x = F(1, n)
        for _ in range(h):
            a, b = persistent(x)
            assert 0 < a <= 2 and a * x + b * (1 - x) == 1
            x *= a
        upper = F(2**h, n)
        assert 0 < x <= upper
        print(f"start=1/{n}, H={h}: 0 < exact share <= {upper}")


if __name__ == "__main__":
    main()
