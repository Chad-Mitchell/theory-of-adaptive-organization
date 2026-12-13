"""Explicit constants for Theorem 5 (lower bound, Steps 1-5) and the ladder construction (Step 6)."""
import numpy as np
from math import log, sqrt, tanh, atanh, cosh
from scipy.optimize import brentq
from thm5core import Model

def grid_ext(fun, a, b, n=40001, kind="min"):
    """min or max of a smooth function on [a,b] from a dense grid, with a Lipschitz margin
    (margin = L*h/2, L = 2 x max finite-difference slope on the grid)."""
    z = np.linspace(a, b, n); vals = fun(z); h = z[1] - z[0]
    L = 2 * np.max(np.abs(np.diff(vals))) / h
    return (vals.min() - L * h / 2) if kind == "min" else (vals.max() + L * h / 2)

def lb_constants(m, zeta, zeta0):
    """All constants of the lower-bound chain for I=[-zeta,zeta], I0=[-zeta0,zeta0]."""
    M = m.M
    tau = tanh(zeta / 2); assert tau < M and 0 < zeta0 < zeta
    rhoI = float(m.F(tau) - m.F(M) - m.Fp(M) * (tau - M))
    bmin = float(m.beta(0.0))
    V = max(grid_ext(lambda z: np.abs(m.v(y, z)), -zeta, zeta, kind="max") for y in (1, -1))
    cv = min(grid_ext(lambda z: m.vp(y, z), -zeta, zeta) for y in (1, -1))
    dmin = min(grid_ext(lambda z: m.s(y, z) / np.sqrt(m.beta(z)), -zeta, zeta) for y in (1, -1))
    assert cv > 0 and dmin > 0
    kap = 1 / (2 * (1 + V))
    c2 = bmin * min(1 / (16 * zeta ** 2), kap ** 2 * cv ** 2 / 12)
    g0 = zeta - zeta0
    a3 = 4 * log(cosh(zeta0 / 2)) / rhoI
    Long = 2 * zeta0 / (c2 * g0 ** 3)
    Ca = 1 + 1 / dmin; Cg = 1 / dmin
    K1 = 1 / sqrt(8 * c2 * rhoI)
    c0 = M * zeta0
    return dict(zeta=zeta, zeta0=zeta0, tau=tau, rhoI=rhoI, bmin=bmin, V=V, cv=cv, dmin=dmin, kap=kap,
                c2=c2, g0=g0, a3=a3, Long=Long, Ca=Ca, Cg=Cg, K1=K1, c0=c0,
                c1_inf=c0 / (Ca * K1))

def c1_of_Gamma(C, G):
    """Delta >= c1(G)/sqrt(G) holds for every Gamma=G>0."""
    return C["c0"] / (C["Ca"] * C["K1"] + C["Cg"] * sqrt(C["K1"]) * G ** -0.25 / sqrt(C["bmin"]) + (C["a3"] + C["Long"]) / sqrt(G))

def best_lb(m, G0=100.0, ngrid=24):
    best = None
    zmax = 2 * atanh(m.M) * 0.999
    for zeta in np.linspace(zmax * 0.05, zmax, ngrid):
        for fr in np.linspace(0.05, 0.95, ngrid):
            try:
                C = lb_constants(m, zeta, fr * zeta)
            except AssertionError:
                continue
            val = c1_of_Gamma(C, G0)
            if best is None or val > best[0]:
                best = (val, C)
    return best

# ---------------- Step 6: ladder construction ----------------
def ladder(m, n, c_eta):
    """Symmetric ladder, n edges, wells of mass (1-eta)/2 at +-Z, n-1 interior vertices of mass eta/(n-1),
    eta=c_eta/n^2, MAP actions, Z solved so that E m_S = M_D exactly. Per edge: midpoint z*, J_y = j_y v_y(z*),
    j_H=-j_L=j=K/(v_H-v_L)(z*). Returns dict with masses, rates, exact heat, exit rates."""
    M = m.M; eta = c_eta / n ** 2
    P = np.full(n + 1, eta / (n - 1)); P[0] = P[-1] = (1 - eta) / 2
    def phi(Z):
        z = np.linspace(-Z, Z, n + 1); return float(np.sum(P * np.abs(np.tanh(z / 2)))) - M
    assert M < 1 - eta, "construction needs eta < 1 - M_D"
    Z = brentq(phi, 0.0, 2 * atanh(M / (1 - eta)), xtol=1e-15, rtol=1e-15)
    z = np.linspace(-Z, Z, n + 1); t = np.tanh(z / 2); q = (1 + t) / 2
    p0 = P * (1 - q); p1 = P * q
    K = -np.cumsum(P * t)[:-1]
    py = {y: p0 * m.w[y][0] + p1 * m.w[y][1] for y in (1, -1)}
    kf = {y: np.zeros(n) for y in (1, -1)}; kr = {y: np.zeros(n) for y in (1, -1)}
    fs = {}; heat = 0.0
    for i in range(n):
        z0, z1 = z[i], z[i + 1]; zs = (z0 + z1) / 2
        Dv = m.v(1, zs) - m.v(-1, zs); j = K[i] / Dv
        for y in (1, -1):
            jy = y * j
            f = jy * (m.u(y, z1) - m.v(y, zs)) / (m.u(y, z1) - m.u(y, z0)); g = f - jy
            assert f > 0 and g > 0
            kf[y][i] = f / py[y][i]; kr[y][i] = g / py[y][i + 1]
            heat += jy * np.log1p(jy / g) + jy * (np.log(py[y][i + 1]) - np.log(py[y][i]))  # j log(kf/kr)
    exitr = max(max(np.max(np.concatenate([kf[y], [0]]) + np.concatenate([[0], kr[y]])) for y in (1, -1)), 0)
    return dict(n=n, eta=eta, Z=Z, z=z, P=P, p0=p0, p1=p1, t=t, K=K, kf=kf, kr=kr, heat=heat,
                excess=heat - m.Hfast(), exit=exitr)

def ladder_check_generator(m, L):
    """Independent check: build the full joint generator, solve for the stationary law, recompute loss and heat."""
    n = L["n"]; N = n + 1; e = m.e
    idx = lambda x, i: x * N + i
    Q = np.zeros((2 * N, 2 * N))
    for i in range(N):
        Q[idx(0, i), idx(1, i)] += 1; Q[idx(1, i), idx(0, i)] += 1
    for x in (0, 1):
        for i in range(n):
            for y in (1, -1):
                wxy = m.w[y][x]
                Q[idx(x, i), idx(x, i + 1)] += wxy * L["kf"][y][i]
                Q[idx(x, i + 1), idx(x, i)] += wxy * L["kr"][y][i]
    np.fill_diagonal(Q, -Q.sum(1))
    A = np.vstack([Q.T, np.ones(2 * N)]); b = np.zeros(2 * N + 1); b[-1] = 1
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    p0 = pi[:N]; p1 = pi[N:]
    act = (L["t"] > 0).astype(int)
    loss = float(np.sum(np.where(act == 1, p0, p1)))
    heat = 0.0
    for i in range(n):
        for y in (1, -1):
            for x in (0, 1):
                pxs = (p0, p1)[x]; wxy = m.w[y][x]
                heat += (pxs[i] * wxy * L["kf"][y][i] - pxs[i + 1] * wxy * L["kr"][y][i]) * np.log(L["kf"][y][i] / L["kr"][y][i])
    exits = []
    for i in range(N):
        for y in (1, -1):
            exits.append((L["kf"][y][i] if i < n else 0) + (L["kr"][y][i - 1] if i > 0 else 0))
    return dict(loss=loss, heat=heat, maxdev=float(np.max(np.abs(np.concatenate([p0 - L["p0"], p1 - L["p1"]])))), exit=max(exits))

def ub_constants(m, c_eta, n0):
    """Analytic bounds: for n>=n0, excess_n <= Bc/n^2 and peak exit rate <= A n^4. Then for Gamma>=Gamma0=A n0^4,
    H_Gamma - H_fast <= c2/sqrt(Gamma), c2 = Bc sqrt(A) ((n0+1)/n0)^2."""
    M = m.M; eta0 = c_eta / n0 ** 2; amax = M / (1 - eta0)
    Zmax = 2 * atanh(amax); Zmin = 2 * atanh(M)
    bmax = float(m.beta(Zmax))
    V1 = max(grid_ext(lambda z: np.abs(m.vp(y, z)), -Zmax, Zmax, kind="max") for y in (1, -1))
    dmin = min(grid_ext(lambda z: m.s(y, z) / np.sqrt(m.beta(z)), -Zmax, Zmax) for y in (1, -1))
    dmax = max(grid_ext(lambda z: m.s(y, z) / np.sqrt(m.beta(z)), -Zmax, Zmax, kind="max") for y in (1, -1))
    Dv = grid_ext(lambda z: m.v(1, z) - m.v(-1, z), -Zmax, Zmax)
    upm = min(grid_ext(lambda z: m.u(y, z) * (1 - m.u(y, z)), -Zmax, Zmax) for y in (1, -1))
    margin = dmin - Zmax / (4 * n0)
    assert margin > 0 and Dv > 0 and eta0 < 1 - M
    slack = M * bmax * V1 ** 2 * 8 * Zmax ** 3 / (12 * Dv * margin)
    R0 = float(-m.F(M) + m.Fp(M) * M)
    Ra = float(m.F(amax) - m.F(M) - m.Fp(M) * (amax - M))
    jens = c_eta * max(R0, Ra) + M * c_eta / (1 - eta0) * float(m.Fp(amax) - m.Fp(M))
    Bc = slack + jens
    A = M * (2 * dmax + Zmax / (4 * n0)) / (4 * Dv * Zmin * upm * m.e * c_eta)
    # wells: exit <= j(dmax+delta/8)/(upm*delta*e*(1-eta0)/2) <= A_w n ; check A_w n <= A n^4 for n >= n0
    A_w = (M / (2 * Dv)) * (2 * dmax + Zmax / (4 * n0)) / (upm * 2 * Zmin * m.e * (1 - eta0) / 2)
    assert A_w <= A * n0 ** 3
    c2 = Bc * sqrt(A) * ((n0 + 1) / n0) ** 2
    return dict(c_eta=c_eta, n0=n0, Bc=Bc, slack=slack, jens=jens, A=A, c2=c2, Gamma0=A * n0 ** 4,
                Zmax=Zmax, bmax=bmax, V1=V1, dmin=dmin, dmax=dmax, Dv=Dv, upm=upm)
