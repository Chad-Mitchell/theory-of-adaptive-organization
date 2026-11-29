#!/usr/bin/env python3
"""PAPER (STOP-COPY 2026-11-29): unequal bath temperatures, two judges.

Closed forms (derived with sympy in this script, printed) and a local check on
the slice where both gamma sit on the cap ln gamma = 5. No search over gamma,
no multi-start global search: this is not a TEST run.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import warnings; warnings.filterwarnings("ignore")
import numpy as np
import sympy as sp
from scipy.linalg import solve_continuous_lyapunov as lyap
from scipy.optimize import minimize
from scipy.integrate import quad

SETTINGS = [(10, 0.5), (10, 1), (10, 2), (3, 1), (30, 1)]

def closed_forms():
    gA, gB, a, b, TA, TB = sp.symbols("gamma_A gamma_B c_A c_B T_A T_B", positive=True)
    M = sp.Matrix([[gA, -gA * a], [-gB * b, gB]])
    s11, s12, s22 = sp.symbols("s11 s12 s22")
    S = sp.Matrix([[s11, s12], [s12, s22]])
    eq = M * S + S * M.T - sp.diag(2 * TA, 2 * TB)
    S = S.subs(sp.solve([eq[0, 0], eq[0, 1], eq[1, 1]], [s11, s12, s22], dict=True)[0])
    QA = sp.factor(sp.simplify(gA**2 * (S[0, 0] - 2 * a * S[0, 1] + a**2 * S[1, 1]) - TA * gA))
    QB = sp.factor(sp.simplify(gB**2 * (S[1, 1] - 2 * b * S[0, 1] + b**2 * S[0, 0]) - TB * gB))
    print("CF QA =", QA)
    print("CF QB =", QB)
    print("CF QA+QB =", sp.factor(sp.simplify(QA + QB)))
    k, u, T, d, G = sp.symbols("k u T d Gamma", positive=True)
    tot = -(k * (1 + u) - k * (1 - u)) * (T * (1 + d) * k * (1 - u) - T * (1 - d) * k * (1 + u)) / G
    tot = sp.expand(tot)
    print("CF heat sum with kA=k(1+u), kB=k(1-u), TA=T(1+d), TB=T(1-d), Gamma=gA+gB:", sp.factor(tot))
    print("CF argmin over u:", sp.solve(sp.diff(tot, u), u), " min value:", sp.factor(tot.subs(u, d / 2)))

def parts(v, TA, TB):
    lgA, cA, lgB, cB = v
    gA, gB = np.exp(lgA), np.exp(lgB)
    M = np.array([[gA, -gA * cA], [-gB * cB, gB]])
    if np.any(np.linalg.eigvals(M).real <= 0):
        return None
    S = lyap(-M, -np.diag([2 * TA, 2 * TB]))
    L = S[0, 0] - 2 * S[0, 1] + S[1, 1]
    QA = gA**2 * (S[0, 0] - 2 * cA * S[0, 1] + cA**2 * S[1, 1]) - TA * gA
    QB = gB**2 * (S[1, 1] - 2 * cB * S[0, 1] + cB**2 * S[0, 0]) - TB * gB
    return S, L, QA, QB, M

def mirate(M, TA, TB):
    N = np.diag([2 * TA, 2 * TB])
    def f(w):
        R = np.linalg.inv(1j * w * np.eye(2) + M); S = R @ N @ R.conj().T
        return -np.log(max(1 - abs(S[0, 1])**2 / (S[0, 0].real * S[1, 1].real), 1e-300))
    g = M[0, 0]
    edges = [0, g / 10, g, 10 * g, 100 * g, np.inf]
    return sum(quad(f, lo, hi, limit=400)[0] for lo, hi in zip(edges[:-1], edges[1:])) / (2 * np.pi)

def J(v, w, wx, TA, TB, kind, lam=1.0):
    p = parts(v, TA, TB)
    if p is None:
        return 1e9
    S, L, QA, QB, M = p
    info = QA + QB if kind == "heat" else 2 * lam * mirate(M, TA, TB)
    return info + 2 * w * L + wx * (S[0, 0] + S[1, 1])

def cap_slice(w, wx, TA, TB, kind, lam=1.0):
    best = None
    for c0 in ([0.7, 0.7], [0.5, 0.3], [0.3, 0.6], [0.002, 0.002]):
        r = minimize(lambda c: J((5, c[0], 5, c[1]), w, wx, TA, TB, kind, lam), c0,
                     method="L-BFGS-B", bounds=[(0, 0.999)] * 2, options=dict(ftol=1e-15, gtol=1e-12))
        if best is None or r.fun < best.fun:
            best = r
    cA, cB = best.x
    h = 1e-4
    gA = (J((5 - h, cA, 5, cB), w, wx, TA, TB, kind, lam) - best.fun) / h
    gB = (J((5, cA, 5 - h, cB), w, wx, TA, TB, kind, lam) - best.fun) / h
    return cA, cB, best.fun, gA, gB

if __name__ == "__main__":
    closed_forms()
    for kind, lams in (("heat", [1.0]), ("ri", [0.25, 1.0, 4.0])):
        for lam in lams:
            for w, wx in SETTINGS:
                for ratio in (1.5, 2.0, 3.0):
                    TA, TB = 2 * ratio / (1 + ratio), 2 / (1 + ratio)  # mean temperature 1
                    d = (TA - TB) / (TA + TB)
                    cA, cB, Jv, gA, gB = cap_slice(w, wx, TA, TB, kind, lam)
                    sA = (cA - cB) / (cA + cB)
                    print(f"{kind} lam={lam} w={w} wx={wx} TA/TB={ratio} d={d:.4f} cap-slice cA={cA:.5f} cB={cB:.5f} "
                          f"signedA={sA:.4f} A/d={sA/d:.4f} J={Jv:.6f} onesided dJ/d(-lnγ) A,B={gA:.4g},{gB:.4g}", flush=True)
