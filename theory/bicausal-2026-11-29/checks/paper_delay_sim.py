#!/usr/bin/env python3
"""Code check (not a TEST run): the spectral moments and heats of paper_delay.py
against an Euler-Maruyama simulation of the delayed pair at one toy point
(gamma_A = gamma_B = 3, c_A = 0.6, c_B = 0.5, tau = 0.2, D = 1), seed 20261129.
Heat by the Stratonovich (midpoint) sum of F_i o dx_i.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
from delay_model import moments_spectral as moments

gA = gB = 3.0; cA, cB, tau = 0.6, 0.5, 0.2
dt, n, burn = 5e-4, 4_000_000, 20_000
lag = int(round(tau / dt))
rng = np.random.default_rng(20261129)
xi = rng.standard_normal((n, 2)) * np.sqrt(2 * dt)
x = np.zeros((n, 2)); QA = QB = 0.0
m = np.zeros(4); cnt = 0
for t in range(lag, n - 1):
    FA = -gA * (x[t, 0] - cA * x[t - lag, 1]); FB = -gB * (x[t, 1] - cB * x[t, 0])
    x[t + 1, 0] = x[t, 0] + FA * dt + xi[t, 0]
    x[t + 1, 1] = x[t, 1] + FB * dt + xi[t, 1]
    if t > burn:
        FA1 = -gA * (x[t + 1, 0] - cA * x[t + 1 - lag, 1]); FB1 = -gB * (x[t + 1, 1] - cB * x[t + 1, 0])
        QA += 0.5 * (FA + FA1) * (x[t + 1, 0] - x[t, 0]); QB += 0.5 * (FB + FB1) * (x[t + 1, 1] - x[t, 1])
        m += (x[t, 0]**2, x[t, 1]**2, x[t, 0] * x[t, 1], x[t, 0] * x[t - lag, 1]); cnt += 1
T = cnt * dt
SAA, SBB, SAB, SABt = moments(gA, cA, gB, cB, tau)
print("sim  E[xA^2] E[xB^2] E[xA xB] E[xA xB(t-tau)]:", np.round(m / cnt, 4), " QA, QB:", round(QA / T, 4), round(QB / T, 4))
print("spec E[xA^2] E[xB^2] E[xA xB] E[xA xB(t-tau)]:", np.round([SAA, SBB, SAB, SABt], 4),
      " QA, QB:", round(gA**2 * (SAA - 2 * cA * SABt + cA**2 * SBB) - gA, 4), round(gB**2 * (SBB - 2 * cB * SAB + cB**2 * SAA) - gB, 4))
print("one-sigma heat noise of the sim estimate, about sqrt(n)*|F|*sqrt(2dt)/T:", round(np.sqrt(cnt) * 1.0 * np.sqrt(2 * dt) / T, 4))
