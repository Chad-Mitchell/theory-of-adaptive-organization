#!/usr/bin/env python3
"""Fast checks for theory/sensor-price-2026-12-05/NOTE.md (about 10 s).

Fixture: a fair telegraph X (flip rate r = 1) read through Y = X xor N, where the noise N is itself a
two-state process with P(N=1) = e refreshed at rate nu; nu = infinity is a memoryless binary symmetric
channel. Heat in units of kT per unit time, Hamming loss, loss cap D.
Checks: (1) the closed form Psi_cont and its explicit minimiser; (2) Psi_cont > Phi_X/(1-2e)^2 and the
small-e and D -> 1/2 constants; (3) the exact symmetric two-state formulas against the direct chain;
(4) the flicker threshold nu*; (5) the 3-state design that beats every 2-state design; (6) the
symmetric extreme-LLR reduction Psi_cont(e*) used for the binomial sensors.
"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize_scalar, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from twostate import stats, best2  # noqa: E402
from mem import Prob  # noqa: E402

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")

from psi_cont import phiX, F, c_star, psi_cont  # noqa: E402

print("1. Psi_cont(e, D): explicit minimiser against a numerical minimisation over c > ln((1-D)/D)")
for e, D, ref in [(.2, .35, 1.71490713525), (.3, .35, 4.39045942357), (.2, .4, 0.737900353), (.3, .4, 1.885174021), (.1, .3, 1.405907173)]:
    lam = np.log((1 - D) / D)
    num = minimize_scalar(lambda c: F(c, e, D), bounds=(lam + 1e-9, lam + 20), method="bounded", options={"xatol": 1e-12}).fun
    v = psi_cont(e, D)
    print(f"  e={e} D={D}: Psi_cont={v:.9f}  numeric min={num:.9f}  Phi_X={phiX(D):.6f}  ratio={v / phiX(D):.2f}")
    check(f"closed form = numeric min = {ref} (e={e}, D={D})", abs(v - num) < 1e-9 and abs(v - ref) < 1e-8)

print("2. Bounds and constants")
grid = [(e, D) for e in np.linspace(.01, .45, 23) for D in np.linspace(.05, .49, 23) if D > e]
check("Psi_cont > Phi_X/(1-2e)^2 > Phi_X on a 23x23 grid with D > e", all(psi_cont(e, D) > phiX(D) / (1 - 2 * e) ** 2 > phiX(D) for e, D in grid))
D = .35
coef = 4 * (1 - 2 * D) ** 2 / np.sqrt(D * (1 - D))
slopes = [(psi_cont(e, D) - phiX(D)) / np.sqrt(e) for e in (1e-6, 1e-8, 1e-10)]
print(f"  small e at D=.35: (Psi_cont - Phi_X)/sqrt(e) = {slopes[0]:.6f}, {slopes[1]:.6f}, {slopes[2]:.6f}; 4(1-2D)^2/sqrt(D(1-D)) = {coef:.6f}")
check("small-e coefficient 0.754765 at D = .35", abs(slopes[2] - coef) < 1e-3 and abs(coef - 0.754765) < 1e-6)
for e in (.05, .2, .3):
    g = (1 + 2 * np.sqrt(e * (1 - e))) ** 2
    Dn = .5 - 1e-4
    rat = psi_cont(e, Dn) * (1 - 2 * e) ** 2 / phiX(Dn)
    print(f"  e={e}: Psi_cont*(1-2e)^2/Phi_X at D=.5-1e-4 = {rat:.6f}; g(e) = {g:.6f}")
    check(f"D -> 1/2 constant g(e) (e={e})", abs(rat - g) < 1e-3)

print("3. Symmetric two-state memory at finite nu: closed-form heat and loss against the direct 4-state chain")
rng = np.random.default_rng(3); mx = 0.0
for _ in range(200):
    r = rng.uniform(.3, 3); e = rng.uniform(.01, .45); nu = rng.uniform(.05, 50); a = np.exp(rng.uniform(-3, 4)); b = np.exp(rng.uniform(-3, 4))
    h, l = stats(a, b, r, e, nu); rho = r + 2 * nu * e * (1 - e); S = a + b
    hA = (a - b) * (rho * S + r * (2 * r + nu)) / ((S + 2 * r) * (S + 2 * r + nu)) * np.log(a / b)
    lA = (r + e * a + (1 - e) * b) / (S + 2 * r)
    mx = max(mx, abs(h - hA) / (abs(h) + 1e-12), abs(l - lA))
check("closed forms agree with the chain over 200 random (r, e, nu, alpha, beta) to 1e-10", mx < 1e-10)

print("4. Flicker threshold: the 2-state integrator beats the snapshot reader iff nu > nu*")
def thr(nu, e=.2, D=.35, r=1.0):
    psi = 2 * nu * e * (1 - e); th = (1 - 2 * D) / (1 - 2 * e); lam = (1 + th) / (1 - th); rho = r + psi
    return psi * (2 * r + nu) * np.log(lam) - 4 * r * th * rho / (1 - th ** 2)
nus = brentq(thr, .01, 100)
print(f"  nu*(e=.2, D=.35) = {nus:.6f}")
check("nu* = 2.976074", abs(nus - 2.976074) < 1e-5)

print("5. More memory states help: a 3-state design beats every 2-state design (e=.3, nu=20, D=.35)")
c = json.load(open(os.path.join(HERE, "counterexample_m3.json")))
P = Prob(1.0, 0.3, 20.0, 3, c["act"], cap=1e9); z = np.zeros(P.np); Pn = len(P.pairs)
for y, K in ((0, c["k0"]), (1, c["k1"])):
    for pi, (a, b) in enumerate(P.pairs):
        z[y * Pn + pi] = np.log(K[a][b])
P.solve(z)
b2 = best2(1.0, 0.3, 20.0, 0.35)[0]
print(f"  3-state: heat={P.heat:.6f} loss={P.loss:.6f};  best 2-state: heat={b2:.6f}")
check("3-state 7.219107 < 2-state 7.998650 at loss <= .35", abs(P.heat - 7.219107) < 1e-6 and P.loss <= .35 + 1e-8 and abs(b2 - 7.998650) < 1e-6)

print("6. Symmetric extreme-LLR reduction: binomial sensors k = 3, 4, 5 (p = .3/.7) give Psi_cont(e*), e* = 1/(1+e^Lambda)")
for k, ref in ((3, 1.1880292), (4, 0.5983150), (5, 0.3949490)):
    Lam = (k - 1) * np.log(.7 / .3); es = 1 / (1 + np.exp(Lam)); v = psi_cont(es, .35)
    print(f"  k={k}: Lambda={Lam:.6f} e*={es:.6f} Psi_cont(e*)={v:.7f}  (continuum program, continuum_program_check.out: {ref})")
    check(f"k={k} matches the continuum program value {ref}", abs(v - ref) < 2e-7)

print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
