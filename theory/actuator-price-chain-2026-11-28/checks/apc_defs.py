"""Model helpers for the controller-price chain (PREREG.md section 1). Units R = 2 sqrt(kappa) = 1, r = 1, p = 0, sigma = 1."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import math
import numpy as np
import scipy.linalg as sla

KAPPA, RR, SIGMA2 = 0.25, 1.0, 1.0
INF = float("inf")
RES_TOL = 1e-8          # relative ARE residual tolerance; larger counts as a solver flag
FLAGS = []              # (n, S, w, residual) for every solve above RES_TOL

def stabilizable(n, S):
    """Exact integer test: (A, B_S) is stabilizable iff no mode j has k*j = 0 mod (n+1) for every k in S."""
    S = tuple(S)
    if not S:
        return False
    for j in range(1, n + 1):
        if all((k * j) % (n + 1) == 0 for k in S):
            return False
    return True

def plant(n, S):
    L = KAPPA * (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1))
    A = np.block([[np.zeros((n, n)), np.eye(n)], [-L, np.zeros((n, n))]])
    S = sorted(S)
    B = np.zeros((2 * n, len(S)))
    for col, k in enumerate(S):
        B[n + k - 1, col] = 1.0
    return A, B

def solve(n, S, w):
    """Return (J_LQ, K, closed-loop poles) at the stabilizing Riccati solution; J_LQ = sigma^2 tr P_yy (inf if not stabilizable)."""
    if not stabilizable(n, S):
        return INF, None, None
    A, B = plant(n, S)
    Q = np.diag(np.concatenate([w * np.ones(n), np.zeros(n)]))
    Rm = RR * np.eye(B.shape[1])
    P = sla.solve_continuous_are(A, B, Q, Rm)
    K = np.linalg.solve(Rm, B.T @ P)
    res = A.T @ P + P @ A - P @ B @ K + Q
    rel = np.linalg.norm(res) / (1 + np.linalg.norm(P))
    if rel > RES_TOL:
        FLAGS.append((n, tuple(sorted(S)), w, float(rel)))
    J = SIGMA2 * float(np.trace(P[n:, n:]))
    return J, K, np.linalg.eigvals(A - B @ K)

def jlq(n, S, w):
    return solve(n, S, w)[0]

def zeta_min(s):
    z = np.where(np.abs(s) > 0, -s.real / np.abs(s), 1.0)
    return float(z.min())

def j_all_closed(n, w):
    """Arm D closed form: sigma^2 * sum_j r k2(lambda_j), k2 = sqrt(2 (om2 - lam)), om2 = sqrt(lam^2 + w/r)."""
    tot = 0.0
    for j in range(1, n + 1):
        lam = 4 * KAPPA * math.sin(j * math.pi / (2 * (n + 1))) ** 2
        om2 = math.sqrt(lam * lam + w / RR)
        tot += RR * math.sqrt(2 * (om2 - lam))
    return SIGMA2 * tot

def j_lyap(n, S, w):
    """Independent route: closed-loop cost from the Lyapunov equation, sigma^2 tr X with
    (A-BK)^T X + X (A-BK) + Q + K^T R K = 0 (cost per unit noise intensity on the flows)."""
    J, K, s = solve(n, S, w)
    if K is None:
        return INF
    A, B = plant(n, S)
    Q = np.diag(np.concatenate([w * np.ones(n), np.zeros(n)]))
    Acl = A - B @ K
    X = sla.solve_continuous_lyapunov(Acl.T, -(Q + K.T @ (RR * np.eye(K.shape[0])) @ K))
    return SIGMA2 * float(np.trace(X[n:, n:]))
