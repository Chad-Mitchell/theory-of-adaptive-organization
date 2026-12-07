"""Exact reset-test certificate, including mistakes, mixtures and frame costs."""
from fractions import Fraction as F
from math import comb, isqrt


def main():
    K, N, S, frame = 10_000, 2, 1, 600
    delta, cap = F(1, 100), F(1, 4)
    e = delta / K
    # Under the two hypotheses the binary read has probabilities (4/5,1/5)
    # and (1/5,4/5); the deployments cost 0 if correct and 1 if wrong.
    prob = F(4, 5)
    affinity_sq = 4 * prob * (1 - prob)
    affinity = F(isqrt(affinity_sq.numerator), isqrt(affinity_sq.denominator))
    assert affinity**2 == affinity_sq
    n = 1
    while (N - 1) * affinity**n > e:
        n += 1
    assert (N - 1) * affinity**n <= e < (N - 1) * affinity**(n - 1)
    D = (N - 1) * n
    # Fixed tie rule: worst of the two error probabilities includes ties.
    err = sum(comb(n, j) * prob**j * (1 - prob)**(n - j)
              for j in range(n // 2 + 1))
    assert err <= e
    # Diagnostics/baseline cost 1, risk 0. Deployment risks: cap or one.
    m = cap
    weight = e * (1 - cap) / (m + e * (1 - cap))
    risk = (1 - weight) * (cap + err * (1 - cap))
    assert risk <= (1 - weight) * (cap + e * (1 - cap)) == cap
    expected = D + (K - D) * (weight + (1 - weight) * err)
    good_bound = D + K * weight
    assert expected <= good_bound + K * e
    print(f"N={N} K={K} delta={delta} cap={cap} e={e} affinity={affinity}")
    print(f"smallest n={n}; stationary D={D}; two announced segments <= {(S+1)*D}")
    print(f"exact worst error={err}")
    print(f"baseline weight={weight}; guarded good-event excess <= {good_bound}")
    print(f"exact worst marginal deployment risk={risk} <= {cap}")
    print(f"exact worst expected stationary excess with guard={expected}")
    # Unannounced variant: same costs/reports but every deployment has risk 0.
    frames = (K + frame - 1) // frame
    delay = 2 * frame + D
    print(f"cross-safe variant: T={frame}, frames={frames}, surveillance={frames*D}, "
          f"delay<={delay}, excess<={min(K, frames*D + S*delay)}")
    # Check worst phase through two wholly post-change windows.
    last_end = lambda t: 1 + ((t - 1 + frame - 1) // frame + 1) * frame + D - 1
    assert all(last_end(t) - t + 1 <= delay for t in range(1, frame + 1))
    assert 1 - (1 - cap)**2 == F(7, 16)
    print(f"two independent episodes at cap: any hit={1-(1-cap)**2}")


if __name__ == "__main__":
    main()
