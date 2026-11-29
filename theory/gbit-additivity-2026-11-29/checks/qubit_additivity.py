#!/usr/bin/env python3
"""Qubit rows of theory/gbit-additivity-2026-11-29/PREREG.md (section 4): a lower-bound search.

Rank-one measurements: vectors v_j in C^d, S = sum v_j v_j^dag, effects S^{-1/2} v_j v_j^dag S^{-1/2}.
Maximize I(W;M) by L-BFGS-B, seed 20261129. One copy: up to 4 outcomes, 100 starts; two copies: product
record in C^4, up to 16 outcomes, 100 starts. Run at nice 19, one thread.
"""
import math
import numpy as np
from scipy.optimize import minimize

SEED, STARTS = 20261129, 100


def h(p):
    return -sum(x * math.log(x) for x in (p, 1 - p) if x > 0)


def mutual_info(params, psis, prior, d, n):
    z = params[: d * n] + 1j * params[d * n:]
    V = z.reshape(n, d)
    S = V.T @ V.conj()
    w, U = np.linalg.eigh(S)
    if w.min() < 1e-12:
        return 0.0
    Sm = (U * (w ** -0.5)) @ U.conj().T
    P = np.abs((V @ Sm.T).conj() @ np.array(psis).T) ** 2      # P[j, x]
    joint = P * prior[None, :]
    pm = joint.sum(axis=1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(np.where(joint > 1e-300, joint * np.log(joint / (pm * prior[None, :])), 0.0).sum())


def search(psis, prior, d, n, rng):
    best = 0.0
    for _ in range(STARTS):
        r = minimize(lambda q: -mutual_info(q, psis, prior, d, n), rng.normal(size=2 * d * n), method="L-BFGS-B",
                     options={"maxiter": 3000})
        best = max(best, -r.fun)
    return best


def main():
    rng = np.random.default_rng(SEED)
    t = math.acos(0.6)
    pair = [np.array([math.cos(t / 2), math.sin(t / 2)]), np.array([math.cos(t / 2), -math.sin(t / 2)])]
    trine = [np.array([math.cos(math.pi * k / 3), math.sin(math.pi * k / 3)]) for k in range(3)]
    rows = [("pair overlap 0.6", pair, math.log(2) - h((1 + math.sqrt(1 - 0.36)) / 2)),
            ("trine", trine, math.log(1.5))]
    miss = False
    for name, st, closed in rows:
        k = len(st); prior = np.full(k, 1.0 / k)
        i1 = search(st, prior, 2, 4, rng)
        two = [np.kron(a, b) for a in st for b in st]
        i2 = search(two, np.full(k * k, 1.0 / (k * k)), 4, 16, rng)
        ok1 = abs(i1 - closed) <= 1e-6
        ok2 = i2 <= 2 * closed + 1e-6
        miss |= not (ok1 and ok2)
        print("%-17s I1 search=%.10f closed=%.10f |diff|=%.1e; two copies best found=%.10f 2*I1=%.10f excess=%+.1e %s"
              % (name, i1, closed, abs(i1 - closed), i2, 2 * closed, i2 - 2 * closed, "pass" if ok1 and ok2 else "MISS"))
    print("QUBIT ROWS:", "MISS" if miss else "PASS")


if __name__ == "__main__":
    main()
