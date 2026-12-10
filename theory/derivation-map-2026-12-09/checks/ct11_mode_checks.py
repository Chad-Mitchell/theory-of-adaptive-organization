"""Two checks for the corrections of the claims removed from CORE (derivation map, phase 3).

python3 theory/derivation-map-2026-12-09/checks/ct11_mode_checks.py

1. CT11 (freeze, hold or look up). For 3,000 seeded random parameter sets, compare by brute force over the refresh
   interval T in (0, H] whether holding (with upkeep h) is at most the lookup cost mu*u, against (a) the retained-plan
   rule T = min(H, sqrt(2c/(W q))), kept iff h + c/T + W q T/2 <= mu u, and (b) the one-line shorthand "look up iff
   q > q_c = (mu u - h)^2 / (2 c W)". Also checks that q_f < q_c iff mu u H > 2c + h H, and the N^2 ratio at h = 0.
2. Per-mode heat count. Modes with rates a_k, unit variance, kT = 1 and stake w: a mode beats blind iff its optimal
   cost kT a (v - s)/s + w s over s in (0, v] is strictly below the blind cost w v. Compares that count with the hard
   count floor(log_rho(w v/(kT a))) + 1 (which counts a mode exactly at threshold) and with
   min(n, max(0, ceil(log_rho(w v/(kT a))))).
Stdlib and numpy only; the output is reproducible (seeded).
"""
import math
import numpy as np


def ct11():
    rng = np.random.default_rng(1)
    bad_new = bad_old = 0
    n = 3000
    for _ in range(n):
        c, W, H = rng.uniform(.1, 3, 3)
        h = rng.uniform(0, .5) * rng.integers(0, 2)
        mu_u = h + rng.uniform(.01, 4)
        q = 10 ** rng.uniform(-3, 1.5)
        Ts = np.linspace(H / 200000, H, 200000)
        hold = (c / Ts + W * q * Ts / 2).min() + h
        truth = hold <= mu_u
        T = min(H, math.sqrt(2 * c / (W * q)))
        new = (h + c / T + W * q * T / 2) <= mu_u + 1e-12
        qf, qc = 2 * c / (W * H * H), (mu_u - h) ** 2 / (2 * c * W)
        old = not (q > qc)
        assert (qf < qc) == (mu_u * H > 2 * c + h * H)
        bad_new += truth != new
        bad_old += truth != old
    print("CT11: %d draws; retained-plan rule mismatches %d; one-line shorthand mismatches %d" % (n, bad_new, bad_old))
    c = W = H = 1.0
    h, mu_u, q = 0.0, 0.5, 1 / 16
    print("CT11 example: q_c = %.4f, freeze %.5f, lookup %.5f" % ((mu_u - h) ** 2 / (2 * c * W), c / H + W * q * H / 2 + h, mu_u))
    for N in (2, 5):
        c, W, H, mu_u = 1., 1., 3., 2.
        r1 = (mu_u ** 2 / (2 * c * W)) / (2 * c / (W * H * H))
        rN = ((N * mu_u) ** 2 / (2 * c * N * W)) / (2 * c / (N * W * H * H))
        print("CT11 shared store N=%d: q_c/q_f ratio multiplied by %.1f" % (N, rN / r1))


def modes():
    rates, v, kT, rho = [1, 10, 100], 1.0, 1.0, 10.0
    s = np.linspace(1e-6, v, 2_000_001)
    print("modes: rates (1,10,100), v=1, kT=1; columns: w, strictly beat blind, hard count, ceil form")
    for w in (0.5, 1, 2, 10, 20, 100, 200):
        beat = 0
        for a in rates:
            f = kT * a * (v - s) / s + w * s
            if f.min() < w * v - 1e-9:
                beat += 1
        R = w * v / kT
        hard = min(3, math.floor(math.log(R, rho) + 1e-12) + 1) if R >= 1 else 0
        ceil_form = min(3, max(0, math.ceil(math.log(R, rho) - 1e-12)))
        print("w=%-5s %d %d %d" % (w, beat, hard, ceil_form))


if __name__ == "__main__":
    ct11()
    modes()
