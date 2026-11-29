#!/usr/bin/env python3
"""PAPER (STOP-COPY 2026-11-29): one-sided read delay, two judges.

Judge A reads x_B(t - tau); judge B reads x_A(t).
Local checks on the slice ln gamma_A = ln gamma_B = 5 (the cap) only: a 2-D
local minimisation over (c_A, c_B) from a few starts, and the one-sided
derivatives in ln gamma at that point (KKT). No search over gamma, no
multi-start global search over the 4-D box: this is not a TEST run.
Moments: delay_model.moments (exact; cross-checked against the spectral route
in paper_delay_chain.py and against a simulation in paper_delay_sim.py).
Usage: paper_delay.py heat|ri
"""
import os, sys
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import minimize

SETTINGS = [(10, 0.5), (10, 1), (10, 2), (3, 1), (30, 1)]
GCAP = np.exp(5.0)
from delay_model import J  # exact moments; spectral MI for the rival

def cap_slice(w, wx, eps, kind):
    tau = eps / GCAP
    starts = ([[0.05, 0.05], [0.003, 0.003], [0.002, 0.004], [0.004, 0.002], [0.3, 0.3]] if kind == "heat"
              else [[0.001, 0.001], [0.0005, 0.001], [0.001, 0.0005]])
    best = None
    for s in starts:
        r = minimize(lambda c: J((5, c[0], 5, c[1]), w, wx, tau, kind), s, method="L-BFGS-B",
                     bounds=[(0, 0.999)] * 2, options=dict(ftol=1e-15, gtol=1e-13))
        if best is None or r.fun < best.fun:
            best = r
    cA, cB = best.x
    h = 1e-4
    dA = (J((5 - h, cA, 5, cB), w, wx, tau, kind) - best.fun) / h
    dB = (J((5, cA, 5 - h, cB), w, wx, tau, kind) - best.fun) / h
    return cA, cB, best.fun, dA, dB

if __name__ == "__main__":
    kind = sys.argv[1]
    # R1 is slow (a quadrature per evaluation): its delay scan is run at the first
    # setting only; R1 at gamma_cap*tau = 0.3, all five settings, is rival_delay.py.
    for w, wx in (SETTINGS if kind == "heat" else SETTINGS[:1]):
        for eps in (0.01, 0.1, 0.3, 0.5, 1.0):
            cA, cB, Jv, dA, dB = cap_slice(w, wx, eps, kind)
            sA = (cA - cB) / (cA + cB)
            print(f"{kind} w={w} wx={wx} gamma_cap*tau={eps} cap-slice cA(delayed)={cA:.6f} cB={cB:.6f} "
                  f"signedA={sA:.4f} J={Jv:.7f} onesided J(lnγ-h)-J over h: A={dA:.4g} B={dB:.4g}", flush=True)
