"""Post-lock diagnostics for RESULTS.md (not locked bars; written after the scored run, see PREREG section 5 'Report').
(1) where the least damped pole sits; (2) collapse of n*a_j against frequency (continuum limit: wave with a boundary absorber);
(3) arm F strong-stake asymptotics n*a = (R/2) cos(phi/2) ln(2 sqrt(theta) sin phi) against the exact poles; (4) damping spread."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"): os.environ[v] = "1"
import numpy as np, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("tc_defs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "twoway_defs.py"))
tc = importlib.util.module_from_spec(spec); spec.loader.exec_module(tc)
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s)
say("== (1) least damped pole: |Im s|/R, zeta, n*a at the minimum")
for arm, w, p in (("E", 1.0, 0.0), ("E", 0.01, 0.0), ("F", 1.0, 0.0), ("F", 100.0, 0.0), ("D", 1.0, 0.0)):
    for n in (16, 64, 128):
        s, _ = tc.poles_are(*tc.build(n, arm, w, p)); z = tc.zetas(s); i = np.argmin(z)
        say(f"arm {arm} w={w} p={p:g} n={n}: |Im s|/R={abs(s[i].imag):.5f} (band edge 1) zeta={z[i]:.3e} a={-s[i].real:.3e} n*a={n*(-s[i].real):.4f}")
say("\n== (2) collapse of n*a_j against frequency, arm E w=1 p=0 and arm F w=100 (n=64 against n=128), pole nearest each target frequency")
for arm, w in (("E", 1.0), ("F", 100.0), ("F", 1.0)):
    rows = {}
    for n in (64, 128):
        s, _ = tc.poles_are(*tc.build(n, arm, w, 0.0)); up = s[s.imag > 1e-9]
        rows[n] = up
    line = []
    for f in (0.2, 0.4, 0.6, 0.8, 0.9):
        vals = []
        for n in (64, 128):
            up = rows[n]; q = up[np.argmin(np.abs(up.imag - f))]; vals.append((q.imag, n * (-q.real)))
        line.append(f"f~{f}: n=64 n*a={vals[0][1]:.4f} | n=128 n*a={vals[1][1]:.4f}")
    say(f"arm {arm} w={w}: " + " ; ".join(line))
say("\n== (3) arm F, asymptotics n*a = (R/2) cos(phi/2) ln(2 sqrt(theta) sin(phi)), phi = 2 asin(|Im s|/R); valid where 2 sqrt(theta) sin(phi) > 1")
for w in (1.0, 100.0):
    theta = w / (tc.RR * tc.KAPPA ** 2)
    for n in (64, 128):
        s, _ = tc.poles_are(*tc.build(n, "F", w, 0.0)); up = s[s.imag > 1e-9]
        errs = []
        for q in up:
            ph = 2 * np.arcsin(min(abs(q.imag) / tc.R_, 1)); arg = 2 * np.sqrt(theta) * np.sin(ph)
            if arg > 3.0 and 0.3 < ph < 2.6:
                pred = 0.5 * tc.R_ * np.cos(ph / 2) * np.log(arg); errs.append(abs(n * (-q.real) - pred) / pred)
        say(f"theta={theta:g} n={n}: modes tested={len(errs)}, max rel error={max(errs):.3f}, median rel error={np.median(errs):.3f}")
say("\n== (4) damping spread: fraction of the n pole pairs with zeta below 0.05, median zeta (arms E w=1 p=0 and F w=1)")
for arm in ("E", "F", "D"):
    for n in (16, 64, 128):
        s, _ = tc.poles_are(*tc.build(n, arm, 1.0, 0.0)); up = s[s.imag > 1e-9]; z = tc.zetas(up)
        say(f"arm {arm} n={n}: median zeta={np.median(z):.4f}, fraction zeta<0.05={np.mean(z<0.05):.3f}, max zeta={z.max():.4f}")
say("\n== (5) is E's plateau a sanity-checkable ceiling? best min-zeta of a plain end dashpot u = -c*y_n (c scanned) against the J-optimal E (w=1,p=0)")
from scipy.optimize import minimize_scalar
for n in (16, 64):
    A, B, Q, Rm = tc.build(n, "E", 1.0, 0.0)
    def negz(c):
        K = np.zeros((1, 2 * n)); K[0, 2 * n - 1] = c
        return -tc.zetas(np.linalg.eigvals(A - B @ K)).min()
    best = min(((negz(c), c) for c in np.geomspace(0.02, 5, 400)))
    s_, _ = tc.poles_are(A, B, Q, Rm)
    say(f"n={n}: best end-dashpot zeta_min={-best[0]:.5f} at c={best[1]:.4f} (matched impedance sqrt(kappa)=0.5); J-optimal E zeta_min={tc.zetas(s_).min():.5f}")
say("\n== (6) sensitivity to extensive pricing (diagnostic): D with the per-store drag price growing with the chain (r_k = n, p=0, w=1) and E with the per-store stake falling (w_k = 1/n, a fixed total stake, p=0)")
for n in (16, 64, 128):
    A, B, Q, Rm = tc.build(n, "D", 1.0, 0.0); Rm = np.eye(n) * float(n)
    s_, _ = tc.poles_are(A, B, Q, Rm)
    lam = 4 * tc.KAPPA * np.sin(n * np.pi / (2 * (n + 1))) ** 2; c0 = np.sqrt(1.0 / n); om2 = np.sqrt(lam ** 2 + c0 ** 2)
    zc = np.sqrt(0.5 * (1 - lam / om2))
    say(f"D, r_k=n: n={n}: zeta_min={tc.zetas(s_).min():.5f} (closed form {zc:.5f}); zeta_min*sqrt(n)={tc.zetas(s_).min()*np.sqrt(n):.4f}")
for n in (16, 64, 128):
    A, B, Q, Rm = tc.build(n, "E", 1.0 / n, 0.0)
    s_, _ = tc.poles_are(A, B, Q, Rm)
    say(f"E, w_k=1/n: n={n}: zeta_min={tc.zetas(s_).min():.5f}, a_min={(-s_.real).min():.5f}")
say("\n== (7) the cost itself (diagnostic): stationary J* per store, J*/(n sigma^2) = tr(P_vv)/n, noise sigma dW_k on every flow (R=1, r=1, w=1, p=0; arm F has one priced store so J* is not per store)")
import scipy.linalg as sla
for arm in ("D", "E"):
    for n in (16, 64, 128):
        A, B, Q, Rm = tc.build(n, arm, 1.0, 0.0)
        P = sla.solve_continuous_are(A, B, Q, Rm)
        say(f"arm {arm} n={n}: J*/(n sigma^2) = {np.trace(P[n:, n:]) / n:.5f}")
for n in (16, 64, 128):
    A, B, Q, Rm = tc.build(n, "F", 1.0, 0.0)
    P = sla.solve_continuous_are(A, B, Q, Rm)
    say(f"arm F n={n}: J*/sigma^2 = {np.trace(P[n:, n:]):.5f}")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "diag_limit.out"), "w").write("\n".join(OUT) + "\n")
