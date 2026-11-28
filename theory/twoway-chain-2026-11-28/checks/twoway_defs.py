"""Definitions shared by twoway_checks.py (copied verbatim from its top part, up to the run loop) and diag_limit.py."""

import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import sys, csv
import numpy as np, scipy.linalg as sla, mpmath as mp

KAPPA, R_, RR = 0.25, 1.0, 1.0           # kappa, cutoff R = 2 sqrt(kappa), drag price r
WS = [0.01, 1.0, 100.0]                  # w;  c0 = sqrt(w/r) = eta (R=1);  theta = 16 w
PS = [0.0, 1.0]
NS = list(range(2, 65)) + [96, 128]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s)

def build(n, arm, w, p):
    L = KAPPA * (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1))
    A = np.block([[np.zeros((n, n)), np.eye(n)], [-L, np.zeros((n, n))]])
    if arm == "D":
        Bm = np.eye(n)
    else:
        Bm = np.zeros((n, 1)); Bm[n - 1, 0] = 1.0
    B = np.vstack([np.zeros((n, Bm.shape[1])), Bm])
    if arm == "F":
        qd = np.zeros(2 * n); qd[0] = w
    else:
        qd = np.concatenate([w * np.ones(n), p * np.ones(n)])
    Q = np.diag(qd)
    return A, B, Q, np.eye(B.shape[1]) * RR

def poles_are(A, B, Q, Rm):
    P = sla.solve_continuous_are(A, B, Q, Rm)
    K = np.linalg.solve(Rm, B.T @ P)
    res = A.T @ P + P @ A - P @ B @ np.linalg.solve(Rm, B.T @ P) + Q
    rel = np.linalg.norm(res) / (1 + np.linalg.norm(P))
    return np.linalg.eigvals(A - B @ K), rel

def poles_ham(A, B, Q, Rm):
    N = A.shape[0]
    H = np.block([[A, -B @ np.linalg.solve(Rm, B.T)], [-Q, -A.T]])
    ev = np.linalg.eigvals(H)
    return ev[ev.real < 0]

def hd(a, b):                              # Hausdorff distance between two finite complex sets
    d = np.abs(a[:, None] - b[None, :])
    return max(d.min(axis=1).max(), d.min(axis=0).max())

def zetas(s):
    return -s.real / np.abs(s)

def stats(s):
    z = zetas(s); up = s[s.imag > 1e-12]
    mid = up[np.argmin(np.abs(up.imag - R_ * np.sin(np.pi / 4)))] if len(up) else None
    zmid = float(-mid.real / abs(mid)) if mid is not None else float("nan")
    ups = up[np.argsort(up.imag)]
    zlow = [float(-q.real / abs(q)) for q in ups[:3]]
    return dict(zmin=float(z.min()), amin=float((-s.real).min()), zmid=zmid, zlow=zlow,
                imag_at_min=float(abs(s[np.argmin(z)].imag)))

def d_closed(n, w, p):
    c0 = np.sqrt(w / RR); out = []
    for j in range(1, n + 1):
        lam = 4 * KAPPA * np.sin(j * np.pi / (2 * (n + 1))) ** 2
        om2 = np.sqrt(lam ** 2 + c0 ** 2); k1 = om2 - lam; k2 = np.sqrt(2 * k1 + p / RR)
        out += list(np.roots([1, k2, om2]))
    return np.array(out, dtype=complex)

def f_closed(n, theta):
    mp.mp.dps = 60
    U = [mp.mpf(1), None]
    # U_n via recurrence as coefficient lists (low to high) in x
    c0 = [mp.mpf(1)]; c1 = [mp.mpf(0), mp.mpf(2)]
    if n == 0: pol = c0
    elif n == 1: pol = c1
    else:
        a, b = c0, c1
        for _ in range(2, n + 1):
            nxt = [mp.mpf(0)] * (len(b) + 1)
            for i, v in enumerate(b): nxt[i + 1] += 2 * v
            for i, v in enumerate(a): nxt[i] -= v
            a, b = b, nxt
        pol = b
    sq = mp.sqrt(theta); res = []
    for sign in (1, -1):
        q = list(pol); q[0] = q[0] - sign * 1j * sq        # U_n(x) -/+ i sqrt(theta)
        roots = mp.polyroots(q[::-1], maxsteps=400, extraprec=240)
        for x in roots:
            s2 = 2 * mp.mpf(KAPPA) * (x - 1)
            s = mp.sqrt(s2)
            if s.real > 0: s = -s
            res.append(complex(s))
    return np.array(res, dtype=complex)

