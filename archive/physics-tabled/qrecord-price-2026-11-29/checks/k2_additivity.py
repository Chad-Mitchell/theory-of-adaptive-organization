#!/usr/bin/env python3
"""K2 of theory/qrecord-price-2026-11-29/PREREG.md: accessible information of two equiprobable pure qubit
states, one copy and two copies, against Levitin's closed form and the Holevo quantity.

Rank-one measurements with n outcomes: vectors v_j in C^d, S = sum v_j v_j^dag, u_j = S^{-1/2} v_j, effects
u_j u_j^dag (every rank-one measurement with n outcomes arises this way). Maximize I(W;M) by L-BFGS-B from
200 random starts (fixed seed). Fine-grained (rank-one) measurements suffice for the supremum. Run at nice 19,
one thread.
"""
import math
import sys
import numpy as np
from scipy.optimize import minimize

SEED = 20261129
STARTS = 200


def h(p):
    return -sum(x * math.log(x) for x in (p, 1 - p) if x > 0)


def states(c, copies):
    t = math.acos(c)
    a = np.array([math.cos(t / 2), math.sin(t / 2)]); b = np.array([math.cos(t / 2), -math.sin(t / 2)])
    one = [a, b]
    if copies == 1:
        return one
    return [np.kron(x, y) for x in one for y in one]


def mutual_info(params, psis, d, n):
    z = params[: d * n] + 1j * params[d * n:]
    V = z.reshape(n, d)
    S = V.T @ V.conj()                       # sum_j v_j v_j^dag (as d x d)
    w, U = np.linalg.eigh(S)
    if w.min() < 1e-12:
        return 0.0
    Sm = (U * (w ** -0.5)) @ U.conj().T
    Uv = V @ Sm.T                            # rows u_j = S^{-1/2} v_j
    P = np.abs(Uv.conj() @ np.array(psis).T) ** 2   # P[j, x] = |<u_j|psi_x>|^2
    px = 1.0 / len(psis)
    pm = P.mean(axis=1)
    val = 0.0
    for j in range(n):
        for x in range(len(psis)):
            if P[j, x] > 1e-300:
                val += px * P[j, x] * math.log(P[j, x] / pm[j])
    return val


def iacc(psis, d, n, rng):
    best = 0.0
    for _ in range(STARTS):
        x0 = rng.normal(size=2 * d * n)
        r = minimize(lambda p: -mutual_info(p, psis, d, n), x0, method="L-BFGS-B",
                     options={"maxiter": 2000})
        best = max(best, -r.fun)
    return best


def main():
    rng = np.random.default_rng(SEED)
    miss = False
    for c in (0.3, 0.6, 0.9):
        chi = h((1 + c) / 2)
        lev = math.log(2) - h((1 + math.sqrt(1 - c * c)) / 2)
        one = iacc(states(c, 1), 2, 4, rng)
        two = iacc(states(c, 2), 4, 16, rng)
        okb = abs(one - lev) <= 1e-6 and chi - lev >= 1e-3
        okc = two <= 2 * lev + 1e-5
        miss |= not (okb and okc)
        print("c=%.1f chi=%.10f Levitin=%.10f I1_numeric=%.10f |diff|=%.2e chi-Iacc=%.6f (b) %s"
              % (c, chi, lev, one, abs(one - lev), chi - lev, "pass" if okb else "MISS"))
        print("      two copies: best found=%.10f 2*Iacc=%.10f excess=%.2e (c) %s"
              % (two, 2 * lev, two - 2 * lev, "pass" if okc else "MISS"))
        sys.stdout.flush()
    print("K2:", "MISS" if miss else "PASS")


if __name__ == "__main__":
    main()
