#!/usr/bin/env python3
"""Rival R1 (rational inattention without heat) at gamma_cap*tau = 0.3. Run on
29 Nov 2026 for a STOP-COPY prereg draft that was never locked; STOP-COPY was
folded into BICAUSAL instead (theory/bicausal-2026-11-29/BICAUSAL.md section 6.3). This minimises the RIVAL's cost only; it does
not evaluate or search the heat-priced cost, so it scores nothing.

Usage: rival_delay.py W WX LAM   (one setting per process)
Multi-start L-BFGS-B over (ln gA, cA, ln gB, cB) in the 25 Nov box (theory/stop-copying-2026-11-25/PREREG.md), 12 uniform
starts (numpy default_rng(20261130)) plus 4 structured starts.
"""
import os, sys, json, time
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import minimize
from delay_model import J, signed_A

TAU = 0.3 * np.exp(-5.0)
BOUNDS = [(-3, 5), (0, 0.999), (-3, 5), (0, 0.999)]
w, wx, lam = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
rng = np.random.default_rng(20261130)
starts = [np.array([rng.uniform(-3, 5), rng.uniform(0, 0.999), rng.uniform(-3, 5), rng.uniform(0, 0.999)]) for _ in range(12)]
starts += [np.array(s) for s in ([5, 1e-3, 5, 1e-3], [5, 5e-4, 5, 1e-3], [5, 1e-3, 5, 5e-4], [4, 1e-2, 4, 1e-2])]
t0 = time.process_time(); res = []
for s in starts:
    r = minimize(lambda v: J(v, w, wx, TAU, "ri", lam), s, method="L-BFGS-B", bounds=BOUNDS,
                 options=dict(ftol=1e-13, gtol=1e-10, maxiter=2000))
    res.append((float(r.fun), [float(x) for x in r.x], signed_A(r.x)))
res.sort(key=lambda t: t[0])
best = res[0]
near = [t for t in res if abs(t[0] - best[0]) <= 1e-6 * abs(best[0])]
print(json.dumps({"rival": "R1", "w": w, "wx": wx, "lam": lam, "gamma_cap_tau": 0.3, "best_J": best[0],
                  "best_v": best[1], "signed_A": best[2], "n_starts_at_best": len(near),
                  "signed_A_at_best_starts": [t[2] for t in near],
                  "cpu_s": round(time.process_time() - t0, 1)}))
