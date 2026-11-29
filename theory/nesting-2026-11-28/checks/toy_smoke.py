#!/usr/bin/env python3
"""Toy-input run of the helpers that nest_checks.py calls (launch rule, theory/PREREG_GATE.md section 2).
Run from the repo root after the lock:
  nice -n 19 python3 theory/nesting-2026-11-28/checks/toy_smoke.py > theory/nesting-2026-11-28/checks/toy_smoke.out
It prints helper outputs on fixed toy inputs, then the output of nest_checks.py in toy mode (NEST_TOY=1, small
counts, same code path). It scores nothing: the PRED lines of the toy run are not the preregistered result."""
import os
import subprocess
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import nest_lib as L  # noqa: E402

rng = np.random.default_rng(12345)
dims, Js, om, Phi, parent, G = L.random_topdown_hierarchy(rng, 3, 2, 2)
print("topdown n=3 dims = %s parent = %s" % (dims, parent))
print("topdown n=3 weights = %s" % ["%.9f" % x for x in om])
print("topdown potential residual = %.3e" % L.potential_residual(Js, om, Phi))
print("wcycle residual = %.3e" % L.wcycle_residual(Js, om))
M = np.array([[2.0, 0.5, 0.1], [0.3, 1.5, 0.2], [0.1, 0.4, 1.0]])
print("schur_u(M, 1) = %s" % [["%.9f" % x for x in r] for r in np.atleast_2d(L.schur_u(M, 1))])
print("min_eig_sym(M) = %.9f" % L.min_eig_sym(M))
print("f2_band(3.0) = %s" % ["%.9f" % x for x in L.f2_band(3.0)])
print("f2_stable(3.0, 1.0) = %s" % L.f2_stable(3.0, 1.0))
print("nested_shares_gap aligned (gap, F_N/F*) = (%.3e, %.9f)" % L.nested_shares_gap(2.0, [1.0, 2.0], 0.4, [1 / 3, 2 / 3]))
print("nested_shares_gap mismatched (gap, F_N/F*) = (%.9f, %.9f)" % L.nested_shares_gap(2.0, [1.0, 2.0], 0.6, [1 / 3, 2 / 3]))
Q = np.array([[-1.0, 1.0], [2.0, -2.0]])
pi = L.stationary(Q)
print("stationary([[-1,1],[2,-2]]) = %s" % ["%.9f" % x for x in pi])
print("detailed_balance_residual = %.3e" % L.detailed_balance_residual(Q, pi))
print("boltzmann([0,1,2], 1) = %s" % ["%.9f" % x for x in L.boltzmann(np.array([0.0, 1.0, 2.0]), 1.0)])
print("---- nest_checks.py in toy mode ----")
env = dict(os.environ, NEST_TOY="1")
r = subprocess.run([sys.executable, os.path.join(HERE, "nest_checks.py")], capture_output=True, text=True, env=env)
sys.stdout.write(r.stdout)
print("toy exit code %d" % r.returncode)
if r.returncode != 0:
    sys.stdout.write(r.stderr[-2000:])
