"""Stale-read stationarity and fresh/delayed alternating writes; exact arithmetic."""
import sys
sys.dont_write_bytecode = True  # import the adjacent exact solver without artifacts
from itertools import product
from fractions import Fraction as F

import mpmath as mp

from e_local import act, influence, scan, stationary, step


def main():
    mp.mp.dps = 60
    S = list(product((0, 1), repeat=2))
    histories = list(product(S, repeat=2))
    def copy(x, i):
        return F(3, 4) if x[1-i] else F(1, 4)
    def transition(hist):
        old, cur = hist
        for i in (0, 1):
            u = copy(old, i)
            for v, prob in ((0, 1-u), (1, u)):
                yield (cur, cur[:i]+(v,)+cur[i+1:]), prob/2
    P = step(histories, transition)
    pi = stationary(P)
    cur = [sum(w for (_, y), w in zip(histories, pi) if y == x) for x in S]
    fresh = stationary(scan(S, copy))
    assert cur != fresh
    alpha = max(map(sum, influence(S, copy)))
    s = 1-(1-alpha)/2
    mu = [F(i == 0) for i in range(len(histories))]
    for k in range(25):
        site_err = abs(sum(w for (_, y), w in zip(histories, mu) if y[0])-F(1, 2))
        history_tv = sum(abs(w-z) for w, z in zip(mu, pi))/2
        assert site_err <= s**(k//2) and history_tv <= 4*s**(k//2)
        assert mp.mpf(site_err.numerator)/site_err.denominator <= mp.exp(-mp.mpf(k)/6)
        if k != 24:
            mu = act(mu, P)
    print("C row max", alpha, "fresh law 00..11", *fresh, "delayed marginal", *cur)
    print("tick 24: current site TV", site_err, "<=", s**12,
          "; full history TV", history_tv, "<=", 4*s**12)

    def writes(lag):
        old = x = (0, 1)
        sequence = []
        for k in range(12):
            i = k % 2
            v = (old if lag else x)[1-i]
            old, x = x, x[:i]+(v,)+x[i+1:]
            sequence.append(v)
        return sequence
    assert writes(0) == [1]*12 and writes(1) == [1, 0, 1]*4
    print("alternating copy, fresh writes:", *writes(0), "; stale writes:", *writes(1))


if __name__ == "__main__":
    main()
