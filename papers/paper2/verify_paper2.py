"""Run formula, moment, and local proof checks for Paper 2 from any directory."""
import os
import sys
from pathlib import Path

# Keep imported sources read-only, and avoid threaded BLAS overhead on small solves.
sys.dont_write_bytecode = True
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
import numpy as np
from balanced import Phi, L_floor, H_alpha, b, rho, heats
from verify_lemmas import run_checks
from scipy.linalg import solve_continuous_lyapunov
from scipy.stats import norm
from fractions import Fraction as Fr
fails = 0; npass = 0
def check(name, val, target, tol):
    global fails, npass
    ok = abs(val-target) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {val:.10g} (expected {target:.10g}, tol {tol:g})")
    if ok: npass += 1
    else: fails += 1
D = 0.35
# --- Sec. 2: double-precision routines and rounded table entries.
# high_precision_and_field separately checks the manuscript's decimal prefixes.
check("Phi(0.35) double", Phi(D), 0.18571176252186703, 5e-16)
check("H_0(0.35) double", H_alpha(0, D), 1.7149071352547402, 5e-15)
for a, t in ((0.1, 0.200449), (1, 0.196300), (4, 0.193212), (10, 0.191313), (100, 0.187962)):
    check(f"L_alpha uncapped floor alpha={a}", L_floor(a, D), t, 5e-7)
for a, t in ((0.1, 1.589354), (1, 1.019380), (4, 0.585196), (10, 0.411582), (100, 0.242983)):
    check(f"H_alpha(0.35) alpha={a}", H_alpha(a, D), t, 5e-7)
# closed form of the effective-channel identity: H_alpha = Paper-1 floor with b_eff^2 = b^2(1+alpha)/(1+alpha b^2)
def H_fast(D, b_):
    rho_ = 1-b_*b_; M = 1-2*D; lam = np.log((1-D)/D); v = np.arcsinh(M*np.sqrt(rho_)/np.sqrt(1-M*M))
    return M/b_**2*(lam + 2*v + (2*rho_*M + 2*M*np.sqrt(rho_)*np.sqrt(1-b_*b_*M*M))/(1-M*M))
for a in (0, 0.1, 1, 4, 10, 100):
    beff = np.sqrt(b*b*(1+a)/(1+a*b*b))
    check(f"H_alpha = Paper-1 closed form at b_eff, alpha={a}", H_alpha(a, D), H_fast(D, beff), 1e-9)
# --- magnetic counterexample (Sec. 6): k=36, K=1e4, B=24, f=5.5, m=1/nu
def mag(nu, k=36., K=1e4, B=24., f=5.5):
    m = 1/nu
    A = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-k/m, 0, -1/m, B/m], [0, -K/m, -B/m, -1/m]]); g = np.array([0, 0, f/m, 0]); I = np.eye(4)
    chi = lambda s0: 1/(1 + m*s0 + k/s0 + B*B/(1 + m*s0 + K/s0))
    s_power = f*f*(b*b*chi(2.0) + rho*chi(nu+2.0))
    s_res = f*sum(w*np.linalg.solve(l*I-A, g)[2] for w, l in ((b*b, 2.0), (rho, nu+2.0)))
    # kinetic heat by augmented Lyapunov (Y represented by two OU components with the same 2nd-order statistics)
    Aa = np.zeros((6, 6)); Aa[:4, :4] = A; Aa[:4, 4] = g; Aa[:4, 5] = g; Aa[4, 4] = -2.0; Aa[5, 5] = -(nu+2.0)
    Q = np.zeros((6, 6)); Q[2, 2] = Q[3, 3] = 2/m**2; Q[4, 4] = 2*2.0*b*b; Q[5, 5] = 2*(nu+2.0)*rho
    C = solve_continuous_lyapunov(Aa, -Q); s_kin = C[2, 2] + C[3, 3] - 2/m
    Qt = np.zeros((4, 4)); Qt[2, 2] = Qt[3, 3] = 2/m**2; Cth = solve_continuous_lyapunov(A, -Qt)
    Cd = C[:4, :4] - Cth
    muZ = np.sqrt(k)*b*np.linalg.solve(2.0*I-A, g)[0]; varZ = k*Cd[0, 0] - muZ**2
    loss = norm.cdf(-muZ) + varZ/np.sqrt(8*np.pi*np.e)
    return s_power, s_res, s_kin, loss, Cth[0, 0], muZ, varZ
for nu, hs, ls in ((1e5, 0.6397766705, 0.3082493683), (1e6, 0.6367944754, 0.3082275483), (1e8, 0.6364663134, 0.3082251483)):
    sp, sr, sk, l, cth, mu, var = mag(nu)
    check(f"magnetic heat (power formula) nu={nu:.0e}", sp, hs, 2e-9)
    check(f"magnetic heat (resolvent) nu={nu:.0e}", sr, hs, 2e-9)
    check(f"magnetic heat (kinetic, Lyapunov) nu={nu:.0e}", sk, hs, 5e-7 if nu > 1e6 else (5e-9 if nu > 1e5 else 2e-9))   # dense Lyapunov solve loses digits as nu grows
    check(f"magnetic sign-readout loss bound nu={nu:.0e}", l, ls, 2e-9)
    check(f"thermal var q = 1/k nu={nu:.0e}", cth, 1/36, 1e-8)
check("magnetic heat joint limit (exact fraction 58814591/92408500)", float(Fr(58814591, 92408500)), 0.6364629985, 1e-10)
# limit from formula: f^2 [ b^2 / (1 + k/2 + B^2/(1+K/2)) + rho (1+alpha)/((1+alpha)^2+B^2) ], alpha = 1
lim = 5.5**2*(b*b/(1 + 36/2 + 24**2/(1 + 1e4/2)) + rho*2/(4 + 24**2))
check("magnetic heat joint limit (formula)", lim, 58814591/92408500, 1e-12)
check("magnetic mu_Z limit 165033/318650", 165033/318650, 0.5179130708, 1e-10)
check("1 - magnetic heat (nu=1e5) / H_1(0.35) = 37% below", 1 - mag(1e5)[0]/H_alpha(1, D), 0.3724, 5e-4)
check("H_1 at the magnetic loss bound 0.30825", H_alpha(1, 0.3082493683), 1.728517, 5e-6)
# --- bounded-field crossover (Sec. 6.3)
for B_, t in ((0, 1.019380), (1, 0.877551), (5, 0.372991), (24, 0.217704), (100, 0.192964)):
    check(f"crossover H_(1,Bmax)(0.35), Bmax={B_}", H_alpha(1, D, B_), t, 5e-7)
check("crossover Bmax -> infinity tends to Phi", H_alpha(1, D, 1e7), Phi(D), 1e-6)
# --- switched-linear example (Sec. 5): k=30 / k=3, f=15 / -0.6, alpha=1, nu=300
h = heats(np.array([[30.]]), np.array([[3.]]), np.array([15.]), np.array([-0.6]), 1/300, 300.)
check("switched example heat (kinetic form)", h['heat_kin'], 7.3099616755, 1e-10)
check("switched example heat (work form)", h['heat_work'], 7.3099616755, 1e-10)
check("switched example, Gaussian kinetic term of (Gaussian balance)", h['gauss_kin'], 3.3882444442, 1e-10)
check("switched example, Gaussian switching term of (Gaussian balance)", h['gauss_switch'], 3.9217172313, 1e-10)
check("identity (Gaussian balance) residual", h['heat_kin'] - h['rhs31'], 0.0, 1e-8)
# nonsymmetric example of Astra Sec. 3.2
Kp = np.array([[7, 1], [-0.5, 2.]]); Km = np.array([[4, -0.2], [0.4, 3.]])
for nu, t in ((100, 0.7267855491), (1000, 0.7496831188)):
    hh = heats(Kp, Km, np.array([1., 0]), np.array([-1., 0]), 1/nu, nu)
    check(f"nonsymmetric 2D example heat nu={nu}", hh['heat_kin'], t, 1e-10)
    check(f"nonsymmetric 2D example work nu={nu}", hh['heat_work'], t, 1e-10)
    check(f"nonsymmetric 2D example (Gaussian balance) residual nu={nu}", hh['heat_kin'] - hh['rhs31'], 0, 1e-8)
# --- sharp two-block quadratic form of Theorem 2 (Sec. 4): PSD exactly at k = beta_alpha - 1, indefinite 2% above
worst_sharp, worst_over = -np.inf, np.inf
rr = np.random.default_rng(3)
for it in range(2000):
    a = 10**rr.uniform(-2, 2); z = rr.uniform(-6, 6); t = np.tanh(z/2); s0 = np.sqrt(1-t*t)
    C = rho/(b*b*(1+a)); beta = (np.sqrt(1+C*np.cosh(z/2)**2) + np.sqrt(C)*np.cosh(z/2))**2
    def Qm(k):
        be = 1+k; c = k*(1+a)*b*s0/np.sqrt(rho)/2
        return np.array([[1, 0, 0, c], [0, be, -c, 0], [0, -c, 1+a, 0], [c, 0, 0, (1+a)*be]])
    ev = np.linalg.eigvalsh(Qm(beta-1)); worst_sharp = max(worst_sharp, -ev.min()/np.abs(ev).max())
    worst_over = min(worst_over, -np.linalg.eigvalsh(Qm(1.02*(beta-1))).min())
check("sharp form: most negative normalised eigenvalue at k = beta_alpha - 1 (should be ~0)", worst_sharp, 0.0, 1e-12)
check(f"all 2000 cases indefinite at 2% excess (minimum violation {worst_over:.6g})", int(worst_over > 0), 1, 0)
check("equality root: (1+k) = beta_alpha solves k^2(1+alpha) b^2 s0^2/rho = 4(1+k) at alpha=1,z=0.7",
      (lambda a, z: (lambda C, s0: (lambda be: (be-1)**2*(1+a)*b*b*s0*s0/rho - 4*be)((np.sqrt(1+C*np.cosh(z/2)**2)+np.sqrt(C)*np.cosh(z/2))**2))(rho/(b*b*(1+a)), np.sqrt(1-np.tanh(z/2)**2)))(1.0, 0.7), 0.0, 1e-12)
# The Section 7 local counter-test differentiates DG in verify_lemmas.
run_checks(check)
print(f"\nSUMMARY: {npass} checks PASS, {fails} FAIL")
print("ALL PASS" if fails == 0 else "SOME CHECKS FAILED")
sys.exit(1 if fails else 0)
