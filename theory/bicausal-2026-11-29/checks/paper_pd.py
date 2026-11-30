#!/usr/bin/env python3
"""PAPER (STOP-COPY 2026-11-29): a read that disturbs the read state (P_D > 0), two judges.

Stand-in model: judge i's read of judge j at copy rate k_i = gamma_i c_i adds
back-action noise to j, D_j = 1 + eta k_i (each bath at that effective
temperature). Exchange-symmetric for every eta. Prints the closed-form heat
sum and, at the reference setting, the best symmetric design on the cap and
the Hessian of J in (c_A, c_B) there. Local only; not a TEST run.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
import sympy as sp
from scipy.linalg import solve_continuous_lyapunov as lyap
from scipy.optimize import minimize_scalar

kA, kB, G, eta = sp.symbols("k_A k_B Gamma eta", positive=True)
TA, TB = 1 + eta * kB, 1 + eta * kA
print("CF heat sum (from the unequal-temperature closed form with T_A=1+eta k_B, T_B=1+eta k_A):",
      sp.factor(sp.expand(-(kA - kB) * (TA * kB - TB * kA) / G)))
kB1 = sp.symbols("k_B1", positive=True)
TB1 = 1 + eta * kA
print("CF one-sided (only A's read disturbs B; T_A=1, T_B=1+eta k_A):",
      sp.factor(sp.expand(-(kA - kB) * (1 * kB - TB1 * kA) / G)),
      " argmin over k_B:", sp.solve(sp.diff(-(kA - kB) * (kB - TB1 * kA) / G, kB), kB))

def J(v, w, wx, eta):
    lgA, cA, lgB, cB = v
    gA, gB = np.exp(lgA), np.exp(lgB)
    M = np.array([[gA, -gA * cA], [-gB * cB, gB]])
    if np.any(np.linalg.eigvals(M).real <= 0):
        return 1e9
    DA, DB = 1 + eta * gB * cB, 1 + eta * gA * cA
    S = lyap(-M, -np.diag([2 * DA, 2 * DB]))
    L = S[0, 0] - 2 * S[0, 1] + S[1, 1]
    QA = gA**2 * (S[0, 0] - 2 * cA * S[0, 1] + cA**2 * S[1, 1]) - DA * gA
    QB = gB**2 * (S[1, 1] - 2 * cB * S[0, 1] + cB**2 * S[0, 0]) - DB * gB
    return QA + QB + 2 * w * L + wx * (S[0, 0] + S[1, 1])

for eta in (0.0, 1e-3, 1e-2, 1e-1):
    r = minimize_scalar(lambda c: J((5, c, 5, c), 10, 1, eta), bounds=(0, 0.999), method="bounded",
                        options=dict(xatol=1e-9))
    c = r.x; h = 1e-4
    f = lambda a, b: J((5, c + a, 5, c + b), 10, 1, eta)
    Haa = (f(h, 0) - 2 * f(0, 0) + f(-h, 0)) / h**2
    Hbb = (f(0, h) - 2 * f(0, 0) + f(0, -h)) / h**2
    Hab = (f(h, h) - f(h, -h) - f(-h, h) + f(-h, -h)) / (4 * h * h)
    ev = np.linalg.eigvalsh(np.array([[Haa, Hab], [Hab, Hbb]]))
    print(f"eta={eta} best symmetric on cap c={c:.5f} J={r.fun:.6f} c-block Hessian eig={np.round(ev, 4)} "
          f"antisym curvature (d,-d)={(Haa + Hbb - 2 * Hab):.4f}")
