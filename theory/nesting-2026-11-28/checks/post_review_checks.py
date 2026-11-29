#!/usr/bin/env python3
"""Checks added AFTER the independent read of PR #321 (DEVIATIONS.md, D6). They test the three corrected statements:
B1 (N1 gluing, P/Q roles), B2 (Nash set versus minimizers), B3 (several components, several gamma). CONSISTENCY_CHECK
only: none was preregistered. Output lines `CHECK <id> OK|FAIL ...`.

Run:  nice -n 19 python3 theory/nesting-2026-11-28/checks/post_review_checks.py > post_review_checks.out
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


def nash_set(phi):
    """Points of a 2-party grid game with potential phi where no unilateral change lowers phi."""
    out = set()
    nx, ny = phi.shape
    for i in range(nx):
        for j in range(ny):
            if phi[i, j] <= phi[:, j].min() + 1e-12 and phi[i, j] <= phi[i, :].min() + 1e-12:
                out.add((i, j))
    return out


def b1():
    rng = np.random.default_rng(11)
    worst, wrong = 0.0, 1e9
    for _ in range(200):
        nu, ny = rng.integers(2, 6, size=2)
        P = rng.normal(size=(nu, ny))
        c = rng.normal(size=nu)
        d = rng.normal(size=ny)
        Q = P - (c[:, None] - d[None, :])          # P - Q = c(u) - d(y)
        Phi = P + d[None, :]                        # = Q + c(u)
        worst = max(worst, np.abs(Phi - (Q + c[:, None])).max())
        du_P = np.diff(P, axis=0)
        worst = max(worst, np.abs(np.diff(Phi, axis=0) - du_P).max())     # u-moves follow P
        worst = max(worst, np.abs(np.diff(Phi, axis=1) - np.diff(Q, axis=1)).max())  # y-moves follow Q
        old = P + c[:, None]                         # the swapped text: Phi = P + c
        wrong = min(wrong, np.abs(np.diff(old, axis=0) - du_P).max())
    check("B1_gluing_roles", worst < 1e-12 and wrong > 1e-6, worst_residual=float(worst), swapped_form_min_residual=float(wrong))


def b2():
    g = np.arange(-2, 2.5, 0.5)
    phi = (g[:, None] * g[None, :] - 1.0) ** 2
    i0 = int(np.where(g == 0)[0][0])
    nash = nash_set(phi)
    argmin = {(i, j) for i in range(len(g)) for j in range(len(g)) if phi[i, j] <= phi.min() + 1e-12}
    check("B2_counterexample", (i0, i0) in nash and phi[i0, i0] == 1.0 and phi.min() == 0.0 and argmin <= nash and nash != argmin,
          phi_at_00=float(phi[i0, i0]), phi_min=float(phi.min()), nash_count=len(nash), argmin_count=len(argmin))
    rng = np.random.default_rng(5)
    bad = 0
    for _ in range(300):
        t = rng.normal(size=tuple(rng.integers(2, 6, size=2)))
        if not nash_set(t) >= {(i, j) for i in range(t.shape[0]) for j in range(t.shape[1]) if t[i, j] <= t.min() + 1e-12}:
            bad += 1
    check("B2_minimizers_are_nash", bad == 0, violations=bad, draws=300)


def b3():
    rng = np.random.default_rng(3)
    n = 5
    Fr, Fc = rng.normal(size=n), rng.normal(size=n)
    wr, wc = 1.0, 0.5            # beta*omega for the root and for the uncoupled child
    idx = [(i, j) for i in range(n) for j in range(n)]
    pos = {s: k for k, s in enumerate(idx)}
    Qm = np.zeros((n * n, n * n))
    for (i, j) in idx:
        for i2 in range(n):                      # root moves (one party revising at a time, equal clocks)
            if i2 != i:
                Qm[pos[(i, j)], pos[(i2, j)]] = min(1.0, np.exp(-wr * (Fr[i2] - Fr[i]))) / (2 * (n - 1))
        for j2 in range(n):                      # child moves; J_c = omega_c F_c does not read x_r
            if j2 != j:
                Qm[pos[(i, j)], pos[(i, j2)]] = min(1.0, np.exp(-wc * (Fc[j2] - Fc[j]))) / (2 * (n - 1))
    Qm += np.diag(1 - Qm.sum(axis=1))
    w, v = np.linalg.eig(Qm.T)
    pi = np.real(v[:, np.argmin(np.abs(w - 1))])
    pi = pi / pi.sum()
    prod = np.array([np.exp(-wr * Fr[i] - wc * Fc[j]) for (i, j) in idx])
    prod /= prod.sum()
    tv_prod = 0.5 * np.abs(pi - prod).sum()
    db = np.abs(pi[:, None] * Qm - (pi[:, None] * Qm).T).max()
    Phi = np.array([Fr[i] + Fc[j] for (i, j) in idx])
    A = np.vstack([-Phi, np.ones_like(Phi)]).T
    coef, *_ = np.linalg.lstsq(A, np.log(pi), rcond=None)
    resid = np.abs(A @ coef - np.log(pi)).max()
    check("B3_product_not_single_gamma", db < 1e-12 and tv_prod < 1e-10 and resid > 1e-2,
          detailed_balance=float(db), tv_to_product=float(tv_prod), best_single_gamma=float(coef[0]), single_gamma_residual=float(resid))


b1()
b2()
b3()
print(f"FAILS {FAILS}")
sys.exit(1 if FAILS else 0)
