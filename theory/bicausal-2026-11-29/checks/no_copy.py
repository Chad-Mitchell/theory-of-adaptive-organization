#!/usr/bin/env python3
"""PAPER (STOP-COPY 2026-11-29): the delay-window optimum against the no-copy design (BICAUSAL.md section 6.3).
Heat-priced J at the no-copy design (c_A = c_B = 0, both speeds on the cap) at gamma_cap*tau = 0.3, against the
local minimum logged in paper_delay_local.out, and the best symmetric copy level with no delay at both
(w, w_x) = (10, 0.5) and (10, 1). Not a TEST run."""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
from scipy.optimize import minimize_scalar
from delay_model import J

TAU = 0.3 * np.exp(-5.0)
LOCAL = {(10, 0.5): 0.27589919, (10, 1): 0.28263719}  # heat-priced cap-slice minima, paper_delay_local.out lines 1-2
for (w, wx), jl in LOCAL.items():
    j0 = J((5, 0.0, 5, 0.0), w, wx, TAU, "heat")
    r = minimize_scalar(lambda c: J((5, c, 5, c), w, wx, 0.0, "heat"), bounds=(0, 0.999), method="bounded", options=dict(xatol=1e-9))
    print(f"w={w} wx={wx}: no-copy J={j0:.6f}, delay-window local min J={jl:.6f}, below by {(j0 - jl) / j0 * 100:.3f}%; "
          f"no delay best symmetric c={r.x:.4f} J={r.fun:.6f}")
