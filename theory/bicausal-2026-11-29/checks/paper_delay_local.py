#!/usr/bin/env python3
"""PAPER (STOP-COPY 2026-11-29): local check at the delay gamma_cap*tau = 0.3 (no prereg locked; BICAUSAL.md section 6.3).

For the heat-priced cost and for R1, at each of the five 25 Nov settings: the 2-D minimum on
the cap slice (ln gamma_A = ln gamma_B = 5) from four starts, the one-sided
ln gamma derivatives there (KKT for the cap), and the Hessian of J in
(c_A, c_B) (the critical cone). Local only; not a TEST run.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import minimize
from delay_model import J

TAU = 0.3 * np.exp(-5.0)
SETTINGS = [(10, 0.5), (10, 1), (10, 2), (3, 1), (30, 1)]
for kind in ("heat", "ri"):
    for w, wx in SETTINGS:
        f = lambda c: J((5, c[0], 5, c[1]), w, wx, TAU, kind)
        best = None
        for s in ([0.003, 0.003], [0.002, 0.004], [0.004, 0.002], [0.0008, 0.0009]):
            r = minimize(f, s, method="L-BFGS-B", bounds=[(0, 0.999)] * 2, options=dict(ftol=1e-15, gtol=1e-13))
            if best is None or r.fun < best.fun:
                best = r
        cA, cB = best.x; h = 2e-5
        H = np.zeros((2, 2)); e = np.eye(2) * h
        for i in range(2):
            for j in range(2):
                H[i, j] = (f(best.x + e[i] + e[j]) - f(best.x + e[i] - e[j]) - f(best.x - e[i] + e[j]) + f(best.x - e[i] - e[j])) / (4 * h * h)
        hg = 1e-4
        dA = (J((5 - hg, cA, 5, cB), w, wx, TAU, kind) - best.fun) / hg
        dB = (J((5, cA, 5 - hg, cB), w, wx, TAU, kind) - best.fun) / hg
        print(f"{kind} w={w} wx={wx} cap-slice cA(delayed)={cA:.6f} cB={cB:.6f} signedA={(cA - cB) / (cA + cB):.4f} "
              f"J={best.fun:.8f} c-Hessian eig={np.round(np.linalg.eigvalsh(H), 3)} "
              f"[J(lnγ_i - h) - J]/h: A={dA:.4g} B={dB:.4g}", flush=True)
