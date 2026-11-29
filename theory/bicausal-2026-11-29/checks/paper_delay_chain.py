#!/usr/bin/env python3
"""Code check (not a TEST run): deterministic cross-check of paper_delay.py.

The delay x_B(t - tau) is replaced by the output of m cascaded first-order
lags with rate m/tau (the linear chain trick); the joint covariance then
solves one Lyapunov equation exactly, and converges to the delayed one as
m grows. Also checks tau = 0 against the 2x2 Lyapunov closed form.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap
from delay_model import moments_spectral as moments, moments as moments_exact

def chain(gA, cA, gB, cB, tau, m):
    n = 2 + m
    A = np.zeros((n, n))
    A[0, 0] = -gA; A[0, n - 1] = gA * cA          # x_A reads the chain output y_m
    A[1, 1] = -gB; A[1, 0] = gB * cB
    r = m / tau
    for j in range(m):
        A[2 + j, 2 + j] = -r
        A[2 + j, 1 if j == 0 else 1 + j] = r
    N = np.zeros((n, n)); N[0, 0] = N[1, 1] = 2.0
    S = lyap(A, -N)
    SAA, SBB, SAB, SAy, Syy = S[0, 0], S[1, 1], S[0, 1], S[0, n - 1], S[n - 1, n - 1]
    QA = gA**2 * (SAA - 2 * cA * SAy + cA**2 * Syy) - gA
    QB = gB**2 * (SBB - 2 * cB * SAB + cB**2 * SAA) - gB
    return SAA, SBB, SAB, SAy, QA, QB

for (gA, cA, gB, cB, tau) in [(3.0, 0.6, 3.0, 0.5, 0.2), (np.exp(5), 0.003, np.exp(5), 0.0031, 0.3 / np.exp(5)),
                             (np.exp(5), 0.3, np.exp(5), 0.3, 0.3 / np.exp(5))]:
    SAA, SBB, SAB, SABt = moments(gA, cA, gB, cB, tau)
    QA = gA**2 * (SAA - 2 * cA * SABt + cA**2 * SBB) - gA
    QB = gB**2 * (SBB - 2 * cB * SAB + cB**2 * SAA) - gB
    print(f"point gA={gA:.3f} cA={cA} gB={gB:.3f} cB={cB} tau={tau:.5g}")
    ex = moments_exact(gA, cA, gB, cB, tau)
    print(f"  exact:    SAA={ex[0]:.8f} SBB={ex[1]:.8f} SAB={ex[2]:.8f} SABt={ex[3]:.8f} "
          f"QA={gA**2 * (ex[0] - 2 * cA * ex[3] + cA**2 * ex[1]) - gA:.8g} QB={gB**2 * (ex[1] - 2 * cB * ex[2] + cB**2 * ex[0]) - gB:.8g} residual={ex[4]:.2e}")
    print(f"  spectral: SAA={SAA:.8f} SBB={SBB:.8f} SAB={SAB:.8f} SABt={SABt:.8f} QA={QA:.8g} QB={QB:.8g}")
    qa = {}
    for m in (50, 200, 800):
        c = chain(gA, cA, gB, cB, tau, m)
        qa[m] = c[4]
        print(f"  chain m={m}: SAA={c[0]:.8f} SBB={c[1]:.8f} SAB={c[2]:.8f} SABt~={c[3]:.8f} QA={c[4]:.8g} QB={c[5]:.8g}")
    # QA converges as m^(-1/2) (each 4x in m halves the gap), so extrapolate 2 q(4m) - q(m)
    print(f"  chain QA extrapolated (2 q(800) - q(200)) = {2 * qa[800] - qa[200]:.6g}  vs spectral {QA:.6g}")
M = np.array([[np.exp(5), -np.exp(5) * 0.73], [-np.exp(5) * 0.73, np.exp(5)]])
S = lyap(-M, -np.diag([2.0, 2.0])); sp = moments(np.exp(5), 0.73, np.exp(5), 0.73, 0.0)
print("tau=0 vs Lyapunov, max abs moment diff:", max(abs(sp[0] - S[0, 0]), abs(sp[1] - S[1, 1]), abs(sp[2] - S[0, 1]), abs(sp[3] - S[0, 1])))
