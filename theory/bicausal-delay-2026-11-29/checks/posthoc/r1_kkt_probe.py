#!/usr/bin/env python3
# Usage (from checks/): python3 posthoc/r1_kkt_probe.py . out/r1_*.json
# POST-HOC diagnostic, NOT scored, not part of the lock (PREREG.md section 3 is unchanged).
# At each polished optimum: fine-quadrature (epsrel 1e-11) gradient and 2x2 Hessian in (c_A, c_B), central
# differences with step 1e-5, one Newton step (ln gamma stays on the cap), and s before and after that step.
# Reads the committed item files only.
import os, sys, json
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
sys.path.insert(0, sys.argv[1])  # the checks/ folder
import numpy as np
import bd_run as R
DM = R.DM
for f in sys.argv[2:]:
    d = json.load(open(f)); v = np.array(d['polished']['v'], float); w, wx, tau, lam = d['w'], d['wx'], d['tau'], d['lam']
    kind = d['cost']; J = lambda x: R.J_fine(kind, x, w, wx, tau, lam)
    h = 1e-5; idx = (1, 3); g = np.zeros(2); H = np.zeros((2, 2)); J0 = J(v)
    E = [np.eye(4)[i] * h for i in idx]
    for a in range(2):
        g[a] = (J(v + E[a]) - J(v - E[a])) / (2 * h); H[a, a] = (J(v + E[a]) - 2 * J0 + J(v - E[a])) / h ** 2
    H[0, 1] = H[1, 0] = (J(v + E[0] + E[1]) - J(v + E[0] - E[1]) - J(v - E[0] + E[1]) + J(v - E[0] - E[1])) / (4 * h * h)
    dc = -np.linalg.solve(H, g); vn = v.copy(); vn[1] += dc[0]; vn[3] += dc[1]
    s0 = DM.signed_A(v); s1 = DM.signed_A(vn)
    print("%s grad(cA,cB)=(%.2e,%.2e) eig(H)=(%.4g,%.4g) dc=(%.2e,%.2e) J %.12g -> %.12g  s %.6f -> %.6f (shift %.1e)" % (
        os.path.basename(f), g[0], g[1], *np.linalg.eigvalsh(H), dc[0], dc[1], J0, J(vn), s0, s1, s1 - s0))
