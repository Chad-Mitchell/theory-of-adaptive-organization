#!/usr/bin/env python3
"""PAPER (STOP-COPY 2026-11-29): how fast a delay removes the zero-heat reciprocal
design. Best symmetric design (c_A = c_B, both gamma on the cap) of the
heat-priced cost at the reference setting (w, w_x) = (10, 1), for small delays.
One-dimensional, local; not a TEST run."""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
from scipy.optimize import minimize_scalar
from delay_model import J

for eps in (0.0, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3):
    r = minimize_scalar(lambda c: J((5, c, 5, c), 10, 1, eps * np.exp(-5.0), "heat"), bounds=(0, 0.999),
                        method="bounded", options=dict(xatol=1e-9))
    print(f"gamma_cap*tau={eps:g} best symmetric c={r.x:.5f} J={r.fun:.7f}")
