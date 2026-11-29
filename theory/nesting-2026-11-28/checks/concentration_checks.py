#!/usr/bin/env python3
"""Checks for NESTING.md N2a (jointly convex: Nash set = argmin) and N2b (concentration of the Boltzmann law on the
joint optimum as gamma grows). Added after the independent read of PR #321 and the parent's added scope (DEVIATIONS.md,
D6). CONSISTENCY_CHECK only: none was preregistered. Output lines `CHECK <id> OK|FAIL ...`.

Run:  nice -n 19 python3 theory/nesting-2026-11-28/checks/concentration_checks.py > concentration_checks.out
"""
from __future__ import annotations

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

FAILS = 0


def check(cid, ok, **kv):
    global FAILS
    if not ok:
        FAILS += 1
    body = " ".join(f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in kv.items())
    print(f"CHECK {cid} {'OK' if ok else 'FAIL'} {body}")


def n2a_quadratic():
    """Phi = x'Ax/2 + b'x, A symmetric positive definite, one scalar design per party: the Nash conditions
    (A x + b)_v = 0 for every v are the stationarity conditions of Phi, so Nash = argmin (one point)."""
    rng = np.random.default_rng(21)
    worst = 0.0
    for _ in range(200):
        n = int(rng.integers(2, 7))
        M = rng.normal(size=(n, n))
        A = M @ M.T + 0.1 * np.eye(n)
        b = rng.normal(size=n)
        xs = -np.linalg.solve(A, b)                       # argmin
        # Nash by Gauss-Seidel best replies (each party minimizes Phi over its own coordinate)
        x = rng.normal(size=n)
        for _ in range(4000):
            for v in range(n):
                x[v] = -(b[v] + A[v] @ x - A[v, v] * x[v]) / A[v, v]
        worst = max(worst, float(np.abs(x - xs).max()))
    check("N2a_quadratic_nash_is_argmin", worst < 1e-6, worst_distance=worst, draws=200)


def metropolis_Q(phi, gamma):
    n1, n2 = phi.shape
    idx = [(i, j) for i in range(n1) for j in range(n2)]
    pos = {s: k for k, s in enumerate(idx)}
    Q = np.zeros((len(idx), len(idx)))
    for (i, j) in idx:
        for i2 in range(n1):
            if i2 != i:
                Q[pos[(i, j)], pos[(i2, j)]] = np.exp(min(0.0, -gamma * (phi[i2, j] - phi[i, j]))) / (n1 + n2)
        for j2 in range(n2):
            if j2 != j:
                Q[pos[(i, j)], pos[(i, j2)]] = np.exp(min(0.0, -gamma * (phi[i, j2] - phi[i, j]))) / (n1 + n2)
    return Q, idx


def n2b_counterexample_grid():
    """Phi = (xy-1)^2 on a grid: (0,0) is a Nash point with Phi = 1, the minimum is 0. The one-party-at-a-time
    Metropolis chain is reversible with respect to exp(-gamma Phi) (detailed balance checked at every gamma, and the
    move graph is connected, so that is its stationary law). The Gibbs mass on the argmin tends to 1 and the mass at
    the worse Nash point (0,0) to 0, and the mass outside the argmin is below |X| exp(-gamma * gap)."""
    g = np.arange(-2, 2.5, 0.5)
    phi = (g[:, None] * g[None, :] - 1.0) ** 2
    i0 = int(np.where(g == 0)[0][0])
    vals = np.sort(np.unique(np.round(phi, 12)))
    gap = float(vals[1] - vals[0])
    argmin_mask = phi <= phi.min() + 1e-12
    masses = []
    for gamma in (1.0, 20.0, 100.0, 400.0, 1600.0):
        Q, idx = metropolis_Q(phi, gamma)
        lw = np.array([-gamma * phi[i, j] for (i, j) in idx])
        pi = np.exp(lw - lw.max())
        pi /= pi.sum()
        db = float(np.abs(pi[:, None] * Q - (pi[:, None] * Q).T).max() / pi.max())
        pm = float(sum(pi[k] for k, (i, j) in enumerate(idx) if argmin_mask[i, j]))
        p00 = float(pi[idx.index((i0, i0))])
        bound = float(phi.size * np.exp(-gamma * gap))
        masses.append(pm)
        check("N2b_grid_gamma_%g" % gamma, db < 1e-12 and (1 - pm) <= bound + 1e-12, mass_on_argmin=pm, mass_at_nash_00=p00,
              detailed_balance_rel=db, finite_bound_on_mass_outside=bound)
    mono = all(a <= b + 1e-15 for a, b in zip(masses, masses[1:]))
    check("N2b_concentrates_on_joint_optimum", mono and masses[-1] > 0.999 and p00 < 1e-12, gap=gap, final_mass_on_argmin=masses[-1],
          final_mass_at_00=p00)


def n2b_components():
    """Two components with different gamma_c: the product law concentrates on argmin Phi_1 x argmin Phi_2 as both grow."""
    rng = np.random.default_rng(8)
    F1, F2 = rng.normal(size=6), rng.normal(size=7)
    res = []
    for k in (1, 5, 25, 125):
        p1 = np.exp(-k * (F1 - F1.min())); p1 /= p1.sum()
        p2 = np.exp(-0.5 * k * (F2 - F2.min())); p2 /= p2.sum()
        res.append(p1[F1.argmin()] * p2[F2.argmin()])
    check("N2b_components_product", res[-1] > 0.999 and all(a <= b + 1e-15 for a, b in zip(res, res[1:])), mass_at_joint_optimum=float(res[-1]), first=float(res[0]))


n2a_quadratic()
n2b_counterexample_grid()
n2b_components()
print(f"FAILS {FAILS}")
sys.exit(1 if FAILS else 0)
