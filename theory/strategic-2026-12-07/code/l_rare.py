"""Rare diagnostic: exact inequalities, KL and TV display to 45 places."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import isqrt


def dec(x):
    return D(x.numerator) / D(x.denominator)


def main():
    K = 64
    g, p = F(1, 8 * isqrt(K)), F(1, 16*K)
    exp2 = 4 / p
    assert exp2.denominator == 1
    odds = 2 ** int(exp2)
    a = F(1, 1 + odds)
    P = (1-p, p*(1-a), p*a)
    Q = (1-p, p*a, p*(1-a))
    assert sum(P) == sum(Q) == 1
    assert P[1] / Q[1] == Q[2] / P[2] == odds
    kl_factor = (P[1] - P[2]) * exp2  # both directions, times ln 2
    assert kl_factor == 4*(1-2*a) > 2  # ln 2 = integral_1^2 dx/x > 1/2
    assert 4*g*g == p and 1-4*g*g >= (1-p)**2
    assert F(1, 2) + g >= 2*g  # the diagnostic gap is at least the arm gap
    root = 1 - K*p
    assert (1-p)**K >= root == F(15, 16)
    tv_squared = 1 - root**2
    assert tv_squared < F(1, 4)
    with localcontext() as ctx:
        ctx.prec = 55
        kl = dec(kl_factor) * D(2).ln()
        aff = dec(1-p) + 2 * dec(P[1]*Q[1]).sqrt()
        print(f"K={K} g={g} p={p} tag odds=2^{exp2}:1")
        print(f"diagnostic KL either direction={kl:.45f}; affinity={aff:.45f}")
        print(f"transcript affinity >= {root}; TV <= {dec(tv_squared).sqrt():.45f}")
    print(f"some world's expected excess >= {K*g/2} (sqrt(K)/16)")


if __name__ == "__main__":
    main()
