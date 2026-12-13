#!/usr/bin/env python3
"""Verification script for "The sharp dissipation floor for Markov jump memories tracking a binary world
through a noisy sensor" (NOISY_SENSOR_PAPER.tex, version 4; the checks are unchanged from version 3, Theorem 5 is checked in theorem5/verify_thm5.py).

Self-contained: needs only Python 3, NumPy, SciPy and mpmath.  Run:  python3 verify_paper.py
Exit status is 0 if and only if every check passes; the last line prints the PASS count.
Fixed random seed, so output is reproducible (runtime a few minutes)."""
import sys, numpy as np, mpmath as mp, warnings
warnings.filterwarnings("ignore")
from scipy.integrate import quad
from scipy.linalg import null_space
rng = np.random.default_rng(20261211)
mp.mp.dps = 30
OK = True
NPASS = NFAIL = 0
def check(name, cond, info=""):
    global OK, NPASS, NFAIL
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))
    OK = OK and bool(cond)
    if cond: NPASS += 1
    else: NFAIL += 1

# ---------------- Part A: fast BSC benchmark ----------------
e, D = 0.2, 0.35
M = 1 - 2*D
Lam = np.log((1-e)/e)                 # half-range of LLR (h_H=-h_L=Lam)
S = np.sinh(Lam/2)
bplus = lambda z: np.exp(2*np.arcsinh(np.cosh(z/2)/S))
A = lambda m: quad(bplus, 0, 2*np.arctanh(m), epsabs=1e-14, epsrel=1e-14)[0]
Psi_quad = M*A(M)
# closed form (paper eq. bsc-floor) in mpmath
E_, Dm = mp.mpf('0.2'), mp.mpf('0.35'); m_ = 1-2*Dm
eps = 1-2*E_; rho = 1-eps**2; lam = 2*mp.atanh(m_); vs = mp.asinh(m_*mp.sqrt(rho)/mp.sqrt(1-m_**2))
Aclosed = (lam + 2*vs + (2*rho*m_ + 2*mp.sqrt(rho)*m_*mp.sqrt(1-eps**2*m_**2))/(1-m_**2))/eps**2
Psi = m_*Aclosed
Phi = m_*2*mp.atanh(m_)               # = r M log((1-D)/D), r=1
print("Psi_cont(closed form) =", mp.nstr(Psi, 20), " quad =", repr(Psi_quad))
print("Phi =", mp.nstr(Phi, 15), " ratio =", mp.nstr(Psi/Phi, 12))
check("Psi = 1.714907135", abs(Psi - mp.mpf('1.714907135')) < 1e-9)
check("closed form == quadrature", abs(float(Psi) - Psi_quad) < 1e-10)
check("Phi = 0.185711763", abs(Phi - mp.mpf('0.185711763')) < 1e-9)
check("ratio = 9.2342408", abs(Psi/Phi - mp.mpf('9.234240804')) < 1e-8)
C = 1/np.tanh(Lam/4)**2
check("C = coth^2(Lam/4) = 9 = b_+(0)", abs(C-9) < 1e-12 and abs(bplus(0)-9) < 1e-12)
m0 = 1e-3; check("linear response Psi/Phi -> 9 as M->0", abs(m0*A(m0)/(m0*2*np.arctanh(m0)) - 9) < 1e-5,
                 "%.10f" % (m0*A(m0)/(m0*2*np.arctanh(m0))))

def stationary(G):
    n = G.shape[0]
    # scale rows to tame stiffness, then solve p G = 0 with normalisation
    A_ = G.T.copy(); A_[-1, :] = 1.0
    rhs = np.zeros(n); rhs[-1] = 1.0
    p = np.linalg.solve(A_, rhs)
    for _ in range(3):  # iterative refinement
        resid = rhs - A_ @ p; p = p + np.linalg.solve(A_, resid)
    return p, np.abs(p @ G).max()/max(1.0, np.abs(G).max())

def fast_design_eval(kH, kL, act, e, r=1.0):
    """Joint (x,s) chain: x telegraph rate r; memory jumps s->t at rate sum_y w(y|x) k_y[s,t].
    Returns heat (resolved convention), loss, p, residual."""
    n = kH.shape[0]; w = {0: (1-e, e), 1: (e, 1-e)}   # w[x] = (P(y=H|x), P(y=L|x)); H favours x=1
    w = {1: (1-e, e), 0: (e, 1-e)}
    G = np.zeros((2*n, 2*n)); idx = lambda x, s: 2*s + x
    for s in range(n):
        for x in (0, 1):
            G[idx(x, s), idx(1-x, s)] += r
            for t in range(n):
                if t != s:
                    G[idx(x, s), idx(x, t)] += w[x][0]*kH[s, t] + w[x][1]*kL[s, t]
    np.fill_diagonal(G, -G.sum(1))
    p, res = stationary(G)
    heat = 0.0
    for s in range(n):
        for t in range(n):
            if s == t: continue
            for x in (0, 1):
                for wy, k in ((w[x][0], kH), (w[x][1], kL)):
                    if k[s, t] > 0:
                        heat += p[idx(x, s)]*wy*k[s, t]*np.log(k[s, t]/k[t, s])
    loss = sum(p[idx(x, s)] for s in range(n) for x in (0, 1) if x != act[s])
    return heat, loss, p, res

# A2: finite ladders of paper Section 3.3 (BSC, kappa=0). Convention: well of mass P=1/2 with action 1 at z_+;
# n-1 interior vertices (equally spaced in log odds between z_- and z_+) share total mass eta=n^-2 equally, action 0;
# remaining well gets mass 1-P-eta at coordinate t0 chosen so both conditional means are preserved.
sig = lambda z: 1/(1+np.exp(-z))
def ladder(n):
    P = 0.5; zp = 2*np.arctanh(M); zm = -zp
    eta = n**-2.0
    zint = zm + (zp-zm)*np.arange(1, n)/n
    tint = np.tanh(zint/2)
    t0 = ((1-P)*(-M) - eta*tint.mean())/(1-P-eta)
    z = np.concatenate([[2*np.arctanh(t0)], zint, [zp]])
    mass = np.concatenate([[1-P-eta], np.full(n-1, eta/(n-1)), [P]])
    q = sig(z); act = np.array([0]*n + [1])
    W = mass*(1-q) - mass*q                      # world inflow into hidden 1 (rate r=1)
    Kcut = np.cumsum(W)[:-1]
    N = n+1; kH = np.zeros((N, N)); kL = np.zeros((N, N))
    hH, hL = Lam, -Lam
    for i in range(n):
        zl, zr = z[i], z[i+1]; dl = zr-zl; beta = bplus(zl)
        f, g, uL_, uR_, pl, pr = {}, {}, {}, {}, {}, {}
        for y, h, jy in (("H", hH, 1.0), ("L", hL, -1.0)):
            u = sig(zl+h); sy = np.sqrt(u*(1-u))
            f[y] = 1/(dl*np.sqrt(beta)*sy); g[y] = f[y]-jy
            assert g[y] > 0
            uL_[y], uR_[y] = u, sig(zr+h)
            wy = (lambda x: (1-e) if x == 1 else e) if y == "H" else (lambda x: e if x == 1 else (1-e))
            pl[y] = mass[i]*(q[i]*wy(1) + (1-q[i])*wy(0))
            pr[y] = mass[i+1]*(q[i+1]*wy(1) + (1-q[i+1])*wy(0))
        k = sum(f[y]*uL_[y] - g[y]*uR_[y] for y in ("H", "L"))
        sc = Kcut[i]/k; assert sc > 0
        kH[i, i+1] = sc*f["H"]/pl["H"]; kH[i+1, i] = sc*g["H"]/pr["H"]
        kL[i, i+1] = sc*f["L"]/pl["L"]; kL[i+1, i] = sc*g["L"]/pr["L"]
    return fast_design_eval(kH, kL, act, e), mass, q
prev = None
for n in (16, 64, 256):
    (heat, loss, p, res), mass, q = ladder(n)
    pm = p.reshape(-1, 2).sum(1)
    print(f"ladder n={n:4d}: heat={heat:.9f} gap={heat-float(Psi):.3e} loss={loss:.12f} "
          f"|p-planned|={np.abs(pm-mass).max():.1e} resid={res:.1e}")
    check(f"ladder n={n} loss exactly D", abs(loss-D) < 1e-9)
    check(f"ladder n={n} heat above infimum", heat > float(Psi) - 1e-9)
    if prev is not None: check(f"ladder n={n} gap shrinking", heat - float(Psi) < prev)
    prev = heat - float(Psi)

# A3: random finite fast designs never beat the Jensen floor F_0(1-2L)=(1-2L)A(1-2L) (all-graph lower bound)
worst = np.inf; cnt = 0
for trial in range(400):
    n = rng.integers(2, 6)
    dens = rng.uniform(0.3, 1.0)
    mask = np.triu(rng.random((n, n)) < dens, 1); mask = mask | mask.T
    # connect a path so the chain is irreducible
    for s in range(n-1): mask[s, s+1] = mask[s+1, s] = True
    kH = np.where(mask, np.exp(rng.normal(0, 1.5, (n, n))), 0.0)
    kL = np.where(mask, np.exp(rng.normal(0, 1.5, (n, n))), 0.0)
    np.fill_diagonal(kH, 0); np.fill_diagonal(kL, 0)
    kH *= np.exp(rng.normal(0, 1.5)); kL *= np.exp(rng.normal(0, 1.5))
    act = rng.integers(0, 2, n)
    heat, loss, p, res = fast_design_eval(kH, kL, act, e)
    # use best action map (posterior MAP) too
    pm = p.reshape(-1, 2); act2 = (pm[:, 1] > pm[:, 0]).astype(int)
    for a_ in (act, act2):
        loss = sum(pm[s, x] for s in range(n) for x in (0, 1) if x != a_[s])
        Mm = 1-2*loss
        lb = Mm*A(Mm) if Mm > 1e-9 else 0.0
        cnt += 1
        if Mm > 0.02: worst = min(worst, (heat - lb)/lb); cntpos = globals().get("cntpos", 0) + 1; globals()["cntpos"] = cntpos
check("400 random finite designs (cycles allowed): heat >= (1-2L)A(1-2L)", worst > -1e-9, f"min relative slack (heat-bound)/bound={worst:.4f} over {cntpos} checks with 1-2L>0.02")

# ---------------- Part B: explicit finite-speed XOR premium ----------------
def PhiX(r, D): Mx = 1-2*D; return r*Mx*np.log((1-D)/D)
def Lconst(r, nu, e): return 6*(r+nu) + 8*r/e
def xor_bound(r, e, nu, D):
    Mx, b = 1-2*D, 1-2*e
    return nu*(4*r*Mx**2*(1-b**2)**2/Lconst(r, nu, e))**2
check("explicit premium at (r,e,D,nu)=(1,.2,.35,5) = 1.8822e-5", abs(xor_bound(1, .2, 5, .35) - 1.8822e-5) < 5e-9,
      "%.6e" % xor_bound(1, .2, 5, .35))
# states z=(x,n), x in {+1,-1}, n in {0,1}; y = x*(1-2n)
Z = [(1, 0), (1, 1), (-1, 0), (-1, 1)]
def Kmat(r, nu, e):
    K = np.zeros((4, 4))
    for i, (x, n) in enumerate(Z):
        for j, (x2, n2) in enumerate(Z):
            if n2 == n and x2 == -x: K[i, j] = r
            if x2 == x and n2 != n: K[i, j] = nu*e if n == 0 else nu*(1-e)
    np.fill_diagonal(K, -K.sum(1)); return K
yof = np.array([x*(1-2*n) for x, n in Z]); xof = np.array([x for x, n in Z])
def tvals(q):
    return {y: (q[yof == y] @ xof[yof == y])/q[yof == y].sum() for y in (1, -1)}
def Cfun(q):
    t = tvals(q); return sum(q[yof == y].sum()*t[y]**2 for y in (1, -1))
def Rfun(q, K):
    t = tvals(q); qK = q @ K
    return sum(qK[i]*(2*xof[i]*t[yof[i]] - t[yof[i]]**2) for i in range(4))
def q0of(q, e):
    qx1 = q[0]+q[1]; qx = {1: qx1, -1: 1-qx1}
    return np.array([qx[x]*((1-e) if n == 0 else e) for x, n in Z])
def FN(q, nu, e):
    out = 0.0
    for x in (1, -1):
        qa = q[[i for i, (xx, n) in enumerate(Z) if xx == x]]
        qx = qa.sum(); pp = qa[1]/qx
        out += nu*qx*(pp-e)*(np.log(pp/(1-pp)) - np.log(e/(1-e)))
    return out
# B1: C(q0) closed form and R(q0) closed form, finite-difference check of R as derivative of C
maxerrC = maxerrR = maxerrDer = 0.0
for _ in range(2000):
    r_, nu_, e_ = np.exp(rng.normal(0, 1)), np.exp(rng.normal(0, 1.5)), rng.uniform(0.01, 0.49)
    b = 1-2*e_; m = rng.uniform(-0.999, 0.999); K = Kmat(r_, nu_, e_)
    q0 = q0of(np.array([(1+m)/2, 0, (1-m)/2, 0]), e_)
    maxerrC = max(maxerrC, abs(Cfun(q0) - (1 - (1-m**2)*(1-b**2)/(1-b**2*m**2))))
    maxerrR = max(maxerrR, abs(Rfun(q0, K) - (-4*r_*m**2*(1-b**2)**2/(1-b**2*m**2)**2)))
    q = rng.dirichlet(np.ones(4)*0.7); h = 1e-7
    der = (Cfun(q + h*(q @ K)) - Cfun(q - h*(q @ K)))/(2*h)
    maxerrDer = max(maxerrDer, abs(der - Rfun(q, K))/(1+abs(der)))
check("C on product face matches 1-(1-m^2)(1-b^2)/(1-b^2m^2)", maxerrC < 1e-12, f"max err {maxerrC:.1e}")
check("R(q0) matches -4rm^2(1-b^2)^2/(1-b^2m^2)^2", maxerrR < 1e-10, f"max err {maxerrR:.1e}")
check("R(q) is the world-only derivative of C (finite difference)", maxerrDer < 1e-6, f"max rel err {maxerrDer:.1e}")
# B2: Step 1 pointwise inequalities and Step 3 Lipschitz constant: sup |R(q)-R(q0)|/d(q) vs 6(r+nu)+8r/e
worst1 = np.inf; worstL = 0.0; worstL_rec = None
grid = [(r_, nu_, e_) for r_ in (0.1, 1, 10) for nu_ in (0.1, 1, 5, 100) for e_ in (0.01, 0.05, 0.2, 0.4, 0.49)]
for (r_, nu_, e_) in grid:
    K = Kmat(r_, nu_, e_); Lc = Lconst(r_, nu_, e_)
    qs = [rng.dirichlet(np.ones(4)*al) for al in (0.05, 0.3, 1, 5) for _ in range(300)]
    # near-face perturbations (small d, where Lipschitz ratio is the relevant one)
    for _ in range(600):
        m = rng.uniform(-1, 1); q0 = q0of(np.array([(1+m)/2, 0, (1-m)/2, 0]), e_)
        dlt = rng.normal(0, 1, 4)*10**rng.uniform(-6, -1); q = np.clip(q0+dlt, 1e-12, None); qs.append(q/q.sum())
    for q in qs:
        q0 = q0of(q, e_); d = np.abs(q-q0).sum()
        if d < 1e-13: continue
        worst1 = min(worst1, FN(q, nu_, e_) - nu_*d**2)
        ratio = abs(Rfun(q, K) - Rfun(q0, K))/d
        if ratio/Lc > worstL: worstL, worstL_rec = ratio/Lc, (r_, nu_, e_, ratio, Lc)
check("Step 1: F_N(q) >= nu d(q)^2 on all samples", worst1 > -1e-12, f"min slack {worst1:.2e}")
check("Step 3: |R(q)-R(q0)| <= [6(r+nu)+8r/e] d(q) on all samples", worstL <= 1.0,
      f"max ratio/L = {worstL:.4f} at (r,nu,e)={worstL_rec[:3]} (observed {worstL_rec[3]:.3f} vs L={worstL_rec[4]:.3f})")
# B3: adversarial maximisation of the Lipschitz ratio (local optimiser from many starts)
from scipy.optimize import minimize
advmax = 0.0
for (r_, nu_, e_) in [(1, 5, 0.2), (1, 0.1, 0.01), (10, 0.1, 0.4), (0.1, 100, 0.05), (1, 1, 0.49)]:
    K = Kmat(r_, nu_, e_); Lc = Lconst(r_, nu_, e_)
    def negratio(v):
        q = np.exp(v - v.max()); q /= q.sum(); q0 = q0of(q, e_); d = np.abs(q-q0).sum()
        return -abs(Rfun(q, K)-Rfun(q0, K))/max(d, 1e-14)
    best = 0
    for _ in range(40):
        res = minimize(negratio, rng.normal(0, 3, 4), method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-10, "fatol": 1e-12})
        best = max(best, -res.fun)
    advmax = max(advmax, best/Lc)
    print(f"  adversarial sup ratio at (r,nu,e)=({r_},{nu_},{e_}): {best:.4f}  L={Lc:.3f}  slack factor {Lc/best:.2f}")
check("Step 3 survives adversarial search", advmax <= 1.0, f"max ratio/L {advmax:.4f}")

# B4: actual finite XOR memories: heat - PhiX(D) >= nu (E d)^2 >= explicit bound; E R(q) >= 0
def xor_design(kp, km, r_, nu_, e_):
    n = kp.shape[0]; K = Kmat(r_, nu_, e_)
    G = np.zeros((4*n, 4*n)); I = lambda i, s: 4*s + i
    for s in range(n):
        for i in range(4):
            for j in range(4):
                if i != j: G[I(i, s), I(j, s)] += K[i, j]
            k = kp if yof[i] == 1 else km
            for t in range(n):
                if t != s: G[I(i, s), I(i, t)] += k[s, t]
    np.fill_diagonal(G, -G.sum(1)); p, res = stationary(G); p = np.clip(p, 0, None); p /= p.sum()
    heat = sum(p[I(i, s)]*(kp if yof[i] == 1 else km)[s, t]*np.log((kp if yof[i] == 1 else km)[s, t]/(kp if yof[i] == 1 else km)[t, s])
               for s in range(n) for t in range(n) for i in range(4) if s != t and (kp if yof[i] == 1 else km)[s, t] > 0)
    P = p.reshape(n, 4); Ps = P.sum(1); qs = P/Ps[:, None]
    loss = sum(Ps[s]*min(qs[s][xof == 1].sum(), qs[s][xof == -1].sum()) for s in range(n))
    Ed = sum(Ps[s]*np.abs(qs[s]-q0of(qs[s], e_)).sum() for s in range(n))
    ER = sum(Ps[s]*Rfun(qs[s], K) for s in range(n))
    return heat, loss, Ed, ER, res
viol1 = viol2 = violR = 0; tot = 0; minratio = np.inf
for trial in range(300):
    r_, nu_, e_ = np.exp(rng.normal(0, 0.7)), np.exp(rng.normal(0.5, 1.2)), rng.uniform(0.03, 0.45)
    n = int(rng.integers(2, 5))
    kp = np.exp(rng.normal(1, 2, (n, n))); km = np.exp(rng.normal(1, 2, (n, n)))
    np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, r_, nu_, e_)
    if loss >= 0.5 - 1e-6: continue
    tot += 1
    prem = heat - PhiX(r_, loss)
    viol1 += prem < nu_*Ed**2 - 1e-9
    viol2 += prem < xor_bound(r_, e_, nu_, loss) - 1e-9
    violR += ER < -1e-9
    minratio = min(minratio, prem/xor_bound(r_, e_, nu_, loss))
check(f"{tot} random finite XOR memories: E R(q) >= 0", violR == 0)
check(f"{tot} random finite XOR memories: heat-Phi_X(D) >= nu (E d)^2", viol1 == 0)
check(f"{tot} random finite XOR memories: heat-Phi_X(D) >= explicit bound", viol2 == 0, f"min premium/bound = {minratio:.3g}")

# B5: tightness: small optimised XOR memories at (1,.2,5,.35) give an UPPER value of the true premium
r_, e_, nu_, Dt = 1.0, 0.2, 5.0, 0.35
def obj(v, n):
    kp = np.exp(v[:n*n].reshape(n, n)); km = np.exp(v[n*n:].reshape(n, n))
    np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, r_, nu_, e_)
    return heat + 200*max(0, loss-Dt)**2*1e3
best_up = np.inf
for n in (2, 3):
    for _ in range(6):
        res = minimize(obj, rng.normal(1, 1.5, 2*n*n), args=(n,), method="Nelder-Mead", options={"maxiter": 6000})
        v = res.x; kp = np.exp(v[:n*n].reshape(n, n)); km = np.exp(v[n*n:].reshape(n, n)); np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
        heat, loss, Ed, ER, _ = xor_design(kp, km, r_, nu_, e_)
        if loss <= Dt + 1e-4: best_up = min(best_up, heat)
print(f"XOR (1,.2,5,.35): Phi_X={PhiX(r_, Dt):.6f}; best small-memory heat found={best_up:.6f} (penalized search, loss tolerance 1e-4; not a certified upper value);"
      f" first-estimate lower premium={xor_bound(r_, e_, nu_, Dt):.3e}")
# B6: parameter sweep of explicit bound
print("sweep: r  e    nu     D     PhiX       explicit premium   premium/PhiX")
for (r_, e_, nu_, D_) in [(1, .2, 5, .35), (1, .2, 1, .35), (1, .2, 0.2, .35), (1, .2, 50, .35), (1, .05, 5, .2), (1, .4, 5, .45), (1, .2, 5, .1), (10, .2, 5, .35)]:
    xb = xor_bound(r_, e_, nu_, D_)
    print(f"      {r_:<3}{e_:<5}{nu_:<7}{D_:<6}{PhiX(r_, D_):<11.5f}{xb:<19.4e}{xb/PhiX(r_, D_):.3e}")
nus = np.logspace(-3, 3, 20001); vals = [xor_bound(1, .2, nu, .35) for nu in nus]
print(f"  maximiser over nu at r=1,e=.2,D=.35: nu*={nus[int(np.argmax(vals))]:.3f} (analytic nu*=r+4r/(3e)={1+4/(3*0.2):.3f}), max={max(vals):.4e}")

# ---------------- Part C: moment identity, sharpened Lipschitz constant, Theorem 3 bound ----------------
def moments(q):
    m = q @ xof; a = q @ yof; c = q @ (xof*yof); return m, a, c
max5 = maxdist = 0.0; worstLi = 0.0
for _ in range(20000):
    r_, nu_, e_ = np.exp(rng.normal(0, 1)), np.exp(rng.normal(0, 1.5)), rng.uniform(0.01, 0.49)
    b = 1-2*e_; K = Kmat(r_, nu_, e_)
    q = rng.dirichlet(np.ones(4)*rng.choice([0.1, 1, 5]))
    if rng.random() < 0.5:
        q0 = q0of(q, e_); q = q0 + (q-q0)*10**rng.uniform(-6, 0); q = np.clip(q, 1e-15, None); q /= q.sum()
    m, a, c = moments(q); h = b*m; da, dc = a-h, c-b
    if 1-a**2 < 1e-6 or q.min() < 1e-9:   # ill-conditioned regression (fiber mass ~0); identity is exact but floating point is not
        continue
    A_ = (m-a*c)/(1-a**2); B_ = (c-a*m)/(1-a**2)
    R5 = -4*r_*A_**2 - 2*nu_*B_*(dc - A_*da)
    max5 = max(max5, abs(R5 - Rfun(q, K))/(1+abs(R5)+r_+nu_))
    d = np.abs(q-q0of(q, e_)).sum()
    maxdist = max(maxdist, abs(d - max(abs(da), abs(dc))))
    if d > 1e-13: worstLi = max(worstLi, abs(Rfun(q, K)-Rfun(q0of(q, e_), K))/d/(4*r_/e_ + 2*nu_))
check("identity (23): R(q) = -4rA^2 - 2nu B(dc - A da)", max5 < 1e-8, f"max rel err {max5:.1e}")
check("d(q) = max(|da|,|dc|)", maxdist < 1e-12, f"max err {maxdist:.1e}")
check("improved Lipschitz |R(q)-R(q0)| <= (4r/e+2nu) d", worstLi <= 1+1e-9, f"max ratio/L' = {worstLi:.4f}")
def bplus_bound(r, e, nu, D):
    Mx, b = 1-2*D, 1-2*e; return nu*((1-b**2)*Mx/(1+b+nu/r))**2
check("Theorem 3 premium at benchmark = 0.0042314050", abs(bplus_bound(1, .2, 5, .35) - 0.00423140495868) < 1e-12, "%.11f" % bplus_bound(1, .2, 5, .35))
# Theorem 3 vs the first estimate on a grid
dom = all(bplus_bound(r_, e_, nu_, D_) >= xor_bound(r_, e_, nu_, D_) for r_ in (0.1, 1, 10) for e_ in (0.01, 0.1, 0.3, 0.49) for nu_ in (0.01, 1, 10, 1000) for D_ in (0.01, 0.2, 0.45))
check("Theorem 3 >= first estimate on this parameter grid (grid only, not a theorem)", dom)
# Theorem 3 on random finite XOR memories
violB = 0; tot = 0; minr = np.inf; maxEdc = 0.0
for trial in range(400):
    r_, nu_, e_ = np.exp(rng.normal(0, 0.7)), np.exp(rng.normal(0.5, 1.2)), rng.uniform(0.03, 0.45)
    n = int(rng.integers(2, 5))
    kp = np.exp(rng.normal(1, 2.5, (n, n))); km = np.exp(rng.normal(1, 2.5, (n, n)))
    np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, r_, nu_, e_)
    if loss >= 0.5-1e-6: continue
    tot += 1; prem = heat - PhiX(r_, loss); bb = bplus_bound(r_, e_, nu_, loss)
    violB += prem < bb - 1e-9; minr = min(minr, prem/bb)
check(f"{tot} random finite XOR memories: heat-Phi_X(D) >= Theorem 3 bound", violB == 0, f"min premium/Thm3 = {minr:.3g}")
# adversarially optimised small XOR memories vs Theorem 3 (the most dangerous test: try to minimise premium/bound)
r_, e_, nu_ = 1.0, 0.2, 5.0
def obj2(v, n):
    kp = np.exp(v[:n*n].reshape(n, n)); km = np.exp(v[n*n:].reshape(n, n)); np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, r_, nu_, e_)
    if loss > 0.45: return 1e3
    return (heat - PhiX(r_, loss))/bplus_bound(r_, e_, nu_, loss)
bestratio = np.inf
for n in (2, 3):
    for _ in range(6):
        res = minimize(obj2, rng.normal(1, 2, 2*n*n), args=(n,), method="Nelder-Mead", options={"maxiter": 5000})
        bestratio = min(bestratio, res.fun)
check("optimised small XOR memories (r=1,e=.2,nu=5) never beat Theorem 3", bestratio >= 1-1e-9, f"min premium/Thm3 found = {bestratio:.3f}")

# ---------------- Part D: every number quoted in the paper text ----------------

# ---------------- Part E (version 3): Theorems 4 and 5 ----------------
print("---- Part E: Theorem 4 (fast-refresh limit) and Theorem 5 (finite response rate) ----")
import inspect
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
def thm4_consts(e_, D_):
    b_ = 1-2*e_; S0_ = b_/np.sqrt(1-b_*b_)
    bp_ = lambda z: np.exp(2*np.arcsinh(np.cosh(z/2)/S0_))
    M_ = 1-2*D_; lam_ = np.log((1-D_)/D_)
    Aq = lambda t: quad(bp_, 0, 2*np.arctanh(t), epsabs=1e-13, epsrel=1e-13, limit=200)[0]
    Psi_ = M_*Aq(M_); Fp = Aq(M_) + M_*bp_(lam_)*2/(1-M_*M_)
    def Bcl(L):
        u = np.sinh(L/2); w = 1+S0_**2
        return (L + np.sinh(L) + 2*(u*np.sqrt(w+u*u) + w*np.arcsinh(u/np.sqrt(w))))/S0_**2
    g = lambda L: L + Bcl(L) - Fp
    L = lam_ if g(lam_) >= 0 else brentq(g, lam_, 60, xtol=1e-14)
    BL = Bcl(L); BLq = quad(lambda z: bp_(z)-1, 0, L, epsabs=1e-13, epsrel=1e-13)[0]
    cL = bp_(L)-1; mu = np.tanh(L/2)
    G1 = BL/(2*e_); G2 = mu*(1-b_*mu)*cL/(2*e_*(1-mu)); G = max(G1, G2)
    lg = lambda p: np.log(p/(1-p))
    p_e = brentq(lambda p: (p-e_)/(p*(1-p)) - (lg(p)-lg(e_)), 0.5+1e-12, 1-1e-12, xtol=1e-15)
    m_e = 1/(p_e*(1-p_e))
    return dict(Psi=Psi_, L=L, BL=BL, BLq=BLq, cL=cL, mu=mu, G1=G1, G2=G2, G=G, pe=p_e, me=m_e, C=G*G/m_e,
                floor=(mu*cL*b_)**2/(4*e_*(1-e_)), bp=bp_)
T4 = thm4_consts(0.2, 0.35)
check("Thm 4: Psi_e(D) at benchmark equals H_fast = 1.714907135", abs(T4["Psi"] - float(Psi)) < 1e-10)
check("Thm 4: smallest admissible clip level = 1.2173627", abs(T4["L"] - 1.2173627) < 5e-8, "%.8f" % T4["L"])
check("Thm 4: B_l closed form = quadrature = 10.902139", abs(T4["BL"] - T4["BLq"]) < 1e-10 and abs(T4["BL"] - 10.902139) < 5e-7, "%.7f" % T4["BL"])
check("Thm 4: c_l = 11.004299, mu = 0.5431982", abs(T4["cL"] - 11.004299) < 5e-7 and abs(T4["mu"] - 0.5431982) < 5e-8)
check("Thm 4: branches 27.255348 (boundary) > 22.051852 (kink)", abs(T4["G1"] - 27.255348) < 5e-7 and abs(T4["G2"] - 22.051852) < 5e-7 and T4["G1"] > T4["G2"])
check("Thm 4: p_e = 0.6598897, m_e = 4.455627 > 4", abs(T4["pe"] - 0.6598897) < 5e-8 and abs(T4["me"] - 4.455627) < 5e-7 and T4["me"] > 4)
ps = np.linspace(1e-6, 1-1e-6, 200001); ps = ps[np.abs(ps-0.2) > 1e-4]
check("Thm 4: m_e is the minimum secant slope of logit at e", abs(np.min((np.log(ps/(1-ps)) - np.log(.25))/(ps-.2)) - T4["me"]) < 1e-6)
check("Thm 4: C = G^2/m_e = 166.72", abs(T4["C"] - 166.72) < 5e-3, "%.4f" % T4["C"])
check("Thm 4: bound positive for nu > 97.22 r; within 1% for nu > 9,722 r", abs(T4["C"]/T4["Psi"] - 97.22) < 0.005 and abs(100*T4["C"]/T4["Psi"] - 9722) < 0.5, "%.3f, %.1f" % (T4["C"]/T4["Psi"], 100*T4["C"]/T4["Psi"]))
check("Thm 4 remark: architecture floor 20.10 (nu ~ 11.7 r)", abs(T4["floor"] - 20.10) < 5e-3 and abs(T4["floor"]/T4["Psi"] - 11.7) < 0.05, "%.4f" % T4["floor"])
Lo = 1.217362748432814;  # smallest admissible clip level, as in the paper
CLo = (T4["bp"](Lo)-1)*(1+np.exp(Lo))/(2*.2*.8)
check("Thm 4 remark: crude constant C_l^2/4 ~ 5,667 (positive for nu >~ 3,300 r), about 34x larger", abs(CLo**2/4 - 5667) < 1 and 3300 <= CLo**2/4/T4["Psi"] < 3350 and abs(CLo**2/4/T4["C"] - 34) < 0.5, "%.1f" % (CLo**2/4))
check("Sec 5: 9 Phi_X(D) = 1.6714", abs(9*float(Phi) - 1.6714) < 5e-5, "%.6f" % (9*float(Phi)))

def lemma_parts(qc, e_, T):
    # qc rows: (q11, q10, q01, q00) with x the hidden bit and y the reading
    L = T["L"]; zg = np.linspace(-L, L, 400001); sg = 1/(1+np.exp(-zg)); cg = T["bp"](zg)-1
    W1g = cumulative_trapezoid(cg*(1-sg), zg, initial=0); W0g = cumulative_trapezoid(-cg*sg, zg, initial=0)
    i0 = len(zg)//2; W1g -= W1g[i0]; W0g -= W0g[i0]
    W1 = lambda z: np.interp(z, zg, W1g); W0 = lambda z: np.interp(z, zg, W0g)
    q11, q10, q01, q00 = qc.T; q = q11+q10; t = 2*q-1; z = np.log(q/(1-q)); h = np.log((1-e_)/e_)
    z1 = np.log(q11/q01) - h; z0 = np.log(q10/q00) + h
    al = q11-q00; ga = q10-q01
    tele = al*(W1(z1)-W0(z0)) + ga*(W1(z0)-W0(z1))
    Err = tele - t*(W1(z)-W0(z))
    q0 = np.stack([q*(1-e_), q*e_, (1-q)*e_, (1-q)*(1-e_)], 1)
    d = np.abs(qc-q0).sum(1)
    n1 = q10/q; n0 = q01/(1-q); lg = lambda p: np.log(p/(1-p))
    KL = q*(n1-e_)*(lg(n1)-lg(e_)) + (1-q)*(n0-e_)*(lg(n0)-lg(e_))
    Wv = np.stack([W1(z1), W1(z0), W0(z1), W0(z0)], 1)       # W_x(z_y) in cell order 11,10,01,00
    Rf = ((qc-q0)*Wv).sum(1)
    # generator checks: world flip (x,y)->(1-x,1-y) at rate 1; refresh keeps x, flips y (n:0->1 at nu e, 1->0 at nu(1-e))
    KX = np.zeros((4, 4)); KX[0, 3] = KX[3, 0] = KX[1, 2] = KX[2, 1] = 1.0
    KN = np.zeros((4, 4)); nu0 = 1.0
    KN[0, 1] = nu0*e_; KN[1, 0] = nu0*(1-e_); KN[3, 2] = nu0*e_; KN[2, 3] = nu0*(1-e_)
    np.fill_diagonal(KX, -KX.sum(1)); np.fill_diagonal(KN, -KN.sum(1))
    idX = np.abs(-((qc @ KX)*Wv).sum(1) - tele).max()
    idN = np.abs(-((qc @ KN)*Wv).sum(1) - nu0*Rf).max()
    return Err, d, KL, Rf, idX, idN
def sample_posteriors(N, e_, L):
    out = [rng.dirichlet(np.ones(4), N)]
    lu = np.exp(rng.uniform(-27, 0, (N, 4))); out.append(lu/lu.sum(1, keepdims=True))
    qx = rng.uniform(0.001, 0.999, N); base = np.stack([qx*(1-e_), qx*e_, (1-qx)*e_, (1-qx)*(1-e_)], 1)
    pert = base*(1 + np.exp(rng.uniform(np.log(1e-7), np.log(1e-1), (N, 1)))*rng.normal(size=(N, 4)))
    pert = np.clip(pert, 1e-300, None); out.append(pert/pert.sum(1, keepdims=True))
    qk = 1/(1+np.exp(-L*rng.choice([-1, 1], N))); n1 = rng.uniform(1e-6, 1-1e-6, N); n0 = rng.uniform(1e-6, 1-1e-6, N)
    out.append(np.stack([qk*(1-n1), qk*n1, (1-qk)*n0, (1-qk)*(1-n0)], 1))
    eta = np.exp(rng.uniform(np.log(1e-6), np.log(1e-2), N)); qb = 1-eta; nb = eta**2
    out.append(np.stack([qb*(1-nb), qb*nb, (1-qb)*e_, (1-qb)*(1-e_)], 1))
    return np.concatenate(out)
worstG = 0.0; worstK = np.inf; worstR = 0.0; worstId = 0.0; ntot = 0
for (e_, D_) in [(0.2, 0.35), (0.05, 0.35), (0.4, 0.35), (0.2, 0.2), (0.2, 0.48)]:
    T = T4 if (e_, D_) == (0.2, 0.35) else thm4_consts(e_, D_)
    qc = sample_posteriors(20000, e_, T["L"]); ntot += len(qc)
    Err, d, KL, Rf, idX, idN = lemma_parts(qc, e_, T)
    ok = d > 1e-12
    worstG = max(worstG, np.max(np.abs(Err[ok])/(T["G"]*d[ok])))
    worstK = min(worstK, np.min(KL[ok]/(T["me"]/4*d[ok]**2)))
    worstR = min(worstR, Rf.min()); worstId = max(worstId, idX, idN)
check(f"Lemma 1: |Err| <= G d on {ntot} random/extreme posteriors at 5 (e,D)", worstG <= 1 + 1e-6, "max |Err|/(G d) = %.7f" % worstG)
check(f"Thm 4 Step 5: KL >= (m_e/4) d^2 on the same posteriors", worstK >= 1 - 1e-9, "min ratio = %.7f" % worstK)
check(f"Thm 4 Step 4: refresh term Rf >= 0 on the same posteriors", worstR >= -1e-12, "min Rf = %.2e" % worstR)
check("Thm 4 Steps 4-5: generator identities for the telegraph and refresh terms", worstId < 1e-9, "max err %.1e" % worstId)
# Theorem 4 on random finite XOR memories across nu
violT4 = 0; totT4 = 0; minmarg = np.inf; cache = {}
for trial in range(150):
    e_ = [0.05, 0.2, 0.4][trial % 3]; nu_ = [1.0, 10.0, 100.0, 1e3, 1e4][(trial//3) % 5]
    n = int(rng.integers(2, 5))
    kp = np.exp(rng.normal(1, 2.5, (n, n))); km = np.exp(rng.normal(1, 2.5, (n, n)))
    np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, 1.0, nu_, e_)
    if not (0.005 < loss < 0.495) or res > 1e-8: continue
    T = thm4_consts(e_, loss); totT4 += 1
    marg = heat - (T["Psi"] - T["C"]/nu_); minmarg = min(minmarg, marg); violT4 += marg < -1e-9
check(f"Thm 4: {totT4} random finite XOR memories (e in .05,.2,.4; nu = 1..1e4) obey H >= Psi_e(D) - C r^2/nu", violT4 == 0 and totT4 > 50, "min margin %.3g" % minmarg)
check("Sec 5: Part B small optimized memory at nu=5r (loss <= D+1e-4) lies below H_fast and below 9 Phi_X", best_up < float(Psi) and best_up < 9*float(Phi), "%.4f" % best_up)
# Sec 5: two explicit small optimized XOR memories (found by local search, re-evaluated here), loss <= D exactly
for nu_, vv, hq in ((1.0, [-375.12459705575253,1.0977275245757792,2.359645202679197,29314.37989281316,2269.8769678400786,2.490493122100456,1.1643835107547431,60073.67679112158], 0.818), (5.0, [-2.757619579725221,2.571747180496718,1.3194688224541082,1.2803750890572,1.1378512498687678,1.2385111295938678,2.5241748080547515,4.719819809617428], 1.346)):
    vv = np.array(vv); n = 2
    kp = np.exp(vv[:n*n].reshape(n, n)); km = np.exp(vv[n*n:].reshape(n, n)); np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, 1.0, nu_, 0.2)
    check(f"Sec 5: explicit two-state XOR memory at nu={nu_:g}r: loss <= 0.35, s_M = {hq}, below H_fast and 9 Phi_X", loss <= 0.35 and abs(heat - hq) < 5e-4 and heat < 9*float(Phi) < float(Psi) and res < 1e-8, "s_M=%.5f loss=%.8f" % (heat, loss))
# Theorem 5: peak exit rates of the Section 3.3 ladders, and the table of Section 6
lsrc = inspect.getsource(ladder).replace("def ladder(n):", "def ladder_k(n):").replace("return fast_design_eval(kH, kL, act, e), mass, q", "return fast_design_eval(kH, kL, act, e), kH, kL")
exec(lsrc)
prods = []
for n in (16, 64, 256):
    (heat, loss, p, res), kH_, kL_ = ladder_k(n)
    Gam = max(kH_.sum(1).max(), kL_.sum(1).max()); prods.append((heat-float(Psi))*np.sqrt(Gam))
    print(f"  ladder n={n}: peak exit rate {Gam:.4e}, excess {heat-float(Psi):.4e}, excess*sqrt(peak) {prods[-1]:.4f}")
check("Sec 6: ladder excess*sqrt(peak exit) = 4.69, 4.70, 4.71", all(abs(a-b_) < 5e-3 for a, b_ in zip(prods, (4.69, 4.70, 4.71))))
Ktab = np.array([100, 300, 623.6, 2588.0, 7427.4, 34057.9]); Etab = np.array([0.102695, 0.058040, 0.040006, 0.019475, 0.011464, 0.005345])
sl = np.polyfit(np.log(Ktab), np.log(Etab), 1)[0]
check("Sec 6 table: fitted log-log slope = -0.506", abs(sl + 0.506) < 5e-4, "%.4f" % sl)
check("Sec 6 table: excess*sqrt(Gamma) = 1.027, 1.005, 0.999, 0.991, 0.988, 0.9864", np.allclose(Etab*np.sqrt(Ktab), [1.027, 1.005, 0.999, 0.991, 0.988, 0.9864], atol=6e-4))

print("---- Part D: numbers quoted in the paper ----")
PhiQ = mp.mpf('0.35')*0 + (1-2*Dm)*2*mp.atanh(1-2*Dm)
check("Sec 2.2: Phi_X(D)=0.185711762521867", abs(PhiQ - mp.mpf('0.185711762521867')) < 5e-16, mp.nstr(PhiQ, 17))
check("Sec 2.2: H_fast(D)=1.714907135254740", abs(Psi - mp.mpf('1.714907135254740')) < 5e-15, mp.nstr(Psi, 17))
check("Sec 2.2: ratio = 9.234240803959926", abs(Psi/PhiQ - mp.mpf('9.234240803959926')) < 5e-15, mp.nstr(Psi/PhiQ, 17))
check("Abstract: infimum 1.714907135 and ratio 9.234240804", abs(Psi - mp.mpf('1.714907135')) < 5e-10 and abs(Psi/PhiQ - mp.mpf('9.234240804')) < 5e-10)
b3 = bplus_bound(1, .2, 5, .35)
check("Sec 4.4: Theorem 3 term = 5(0.64*0.3/6.6)^2 = 0.00423140495868", abs(b3 - 0.00423140495868) < 5e-15 and abs(5*(0.64*0.3/6.6)**2 - b3) < 1e-15, "%.14f" % b3)
check("Sec 4.4: certified bound 0.18994316748054", abs(float(PhiQ) + b3 - 0.18994316748054) < 5e-14, "%.14f" % (float(PhiQ)+b3))
first = xor_bound(1, .2, 5, .35)
def sharp_bound(r, e, nu, D):
    Mx, b = 1-2*D, 1-2*e
    return nu*(4*r*Mx**2*(1-b**2)**2/(4*r/e + 2*nu))**2
sharp = sharp_bound(1, .2, 5, .35)
check("Remark: first estimate at benchmark = 1.88e-5", abs(first - 1.88e-5) < 5e-8, "%.4e" % first)
check("Remark: sharpened estimate at benchmark = 1.21e-4", abs(sharp - 1.21e-4) < 5e-7, "%.4e" % sharp)
check("Remark: Theorem 3 = 4.23e-3 at benchmark", abs(b3 - 4.23e-3) < 5e-6)
check("Remark: at the benchmark Theorem 3 exceeds both estimates", b3 > sharp > first)
# Fix 1: the counterexample parameter point
cx = (1, .25, 1000, .1)
t3c, shc, fic = bplus_bound(*cx[:2], cx[2], cx[3]) if False else bplus_bound(cx[0], cx[1], cx[2], cx[3]), sharp_bound(cx[0], cx[1], cx[2], cx[3]), xor_bound(cx[0], cx[1], cx[2], cx[3])
print(f"  counterexample (r,e,nu,D)={cx}: Theorem 3 = {t3c:.6e}, sharpened estimate = {shc:.6e}, first estimate = {fic:.6e}")
check("Fix 1: at (r,e,D,nu)=(1,.25,.1,1000) sharpened estimate = 5.10e-4", abs(shc - 5.10e-4) < 5e-7, "%.7e" % shc)
check("Fix 1: at the same point Theorem 3 = 3.59e-4", abs(t3c - 3.59e-4) < 5e-7, "%.7e" % t3c)
check("Fix 1: sharpened estimate EXCEEDS Theorem 3 there (so 'Theorem 3 dominates both' is false)", shc > t3c)
check("Fix 1: exact values 0.0005102041 and 0.0003589224", abs(shc - 0.0005102041) < 5e-11 and abs(t3c - 0.0003589224) < 5e-11)
# no other parameter in a broad sweep contradicts the 'valid lower bound' claim: random memories at the counterexample (e,r,nu)
viol = 0; tot2 = 0; minr2 = np.inf
for trial in range(120):
    n = int(rng.integers(2, 5))
    kp = np.exp(rng.normal(3, 2.5, (n, n))); km = np.exp(rng.normal(3, 2.5, (n, n)))
    np.fill_diagonal(kp, 0); np.fill_diagonal(km, 0)
    heat, loss, Ed, ER, res = xor_design(kp, km, 1.0, 1000.0, 0.25)
    if loss >= 0.5 - 1e-6 or res > 1e-8: continue
    tot2 += 1; prem = heat - PhiX(1.0, loss)
    big = max(bplus_bound(1.0, .25, 1000.0, loss), sharp_bound(1.0, .25, 1000.0, loss))
    viol += prem < big - 1e-9; minr2 = min(minr2, prem/big)
check(f"Fix 1: {tot2} random finite memories at (r,e,nu)=(1,.25,1000): premium >= both bounds (both valid)", viol == 0 and tot2 > 20, f"min premium/max-bound = {minr2:.3g}")
# Reproducibility paragraph: ladder heats and convention
check("Sec Repro: ladder heats 1.730952821, 1.715910277, 1.714969988", all(abs(ladder(n)[0][0] - h) < 5e-10 for n, h in ((16, 1.730952821), (64, 1.715910277), (256, 1.714969988))))
(hh, ll, pp, rr), mass_, q_ = ladder(64)
check("Ladder convention: P=1/2, eta=n^-2 equal over n-1 interior vertices, well mass 1-P-eta", abs(mass_[-1] - .5) < 1e-15 and abs(mass_[1:-1].sum() - 64**-2.0) < 1e-15 and np.allclose(mass_[1:-1], mass_[1]) and abs(mass_[0] - (.5 - 64**-2.0)) < 1e-15)
tq = np.tanh(np.log(q_/(1-q_))/2)
check("Ladder convention: t0 preserves the conditional mean of the action-0 group", abs((mass_[:-1]*tq[:-1]).sum() - (-M)*(1-.5)) < 1e-12 or abs((mass_[:-1]*tq[:-1]).sum() + M*(1-.5)) < 1e-12, "%.3e" % (mass_[:-1]*tq[:-1]).sum())
print(f"SUMMARY: {NPASS} checks PASS, {NFAIL} FAIL")
print("ALL PASS" if OK else "SOME CHECKS FAILED")
sys.exit(0 if OK else 1)
