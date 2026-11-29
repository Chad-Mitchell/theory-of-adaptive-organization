#!/usr/bin/env python3
"""Checks for theory/nesting-2026-11-28/TIME.md: escape time (T1), annealing (T2), adiabatic tracking and the
dissipation-lag identity (T3), and the speed limit (T4). CONSISTENCY_CHECK only: every value checked follows from a
cited theorem or from a proof on the page, so nothing here is a TEST (process/PREREG_GATE.md section 2, G2), and no
prediction was locked. Output lines `CHECK <id> OK|FAIL ...` and `INFO ...`; last line `FAILS <n>`.

Run:  nice -n 19 python3 theory/nesting-2026-11-28/checks/time_checks.py      > checks/time_checks.out
      nice -n 19 python3 theory/nesting-2026-11-28/checks/time_checks.py toy  > checks/time_toy.out
"""
from __future__ import annotations

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import heapq  # noqa: E402

import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402
import scipy.sparse.linalg as spl  # noqa: E402
from scipy.linalg import eigh_tridiagonal, expm  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

TOY = len(sys.argv) > 1 and sys.argv[1] == "toy"
FAILS = 0


def check(cid, ok, **kv):
    global FAILS
    if not ok:
        FAILS += 1
    body = " ".join(f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in kv.items())
    print(f"CHECK {cid} {'OK' if ok else 'FAIL'} {body}", flush=True)


def info(cid, **kv):
    body = " ".join(f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in kv.items())
    print(f"INFO {cid} {body}", flush=True)


# ---------------------------------------------------------------- T1: Eyring-Kramers escape time
TILT = 0.3


def p1(x):
    return (x * x - 1) ** 2 + TILT * x


def dp1(x):
    return 4 * x * (x * x - 1) + TILT


def d2p1(x):
    return 12 * x * x - 4


A_W, B_G, S_1 = brentq(dp1, 0.5, 1.5), brentq(dp1, -1.5, -0.5), brentq(dp1, -0.5, 0.5)


def mfpt_1d(g, npts):
    """Exact mean time for dX=-g p1'(X)dt+sqrt(2)dW to go from the worse minimum A_W to the global minimum B_G
    (reflecting at +infinity): T = int_B^A e^{g p1(y)} int_y^inf e^{-g p1(z)} dz dy."""
    x = np.linspace(B_G, 4.0, npts)
    h = x[1] - x[0]
    pv = p1(x)
    m = pv.min()
    w = np.exp(-g * (pv - m))
    inner = (np.cumsum(w[::-1])[::-1] - 0.5 * w - 0.5 * w[-1]) * h  # trapezoid tail integral
    ia = int(np.searchsorted(x, A_W))
    f = np.exp(g * (pv[:ia] - m)) * inner[:ia]
    return float(np.trapezoid(f, dx=h))


def ek_1d(g):
    return 2 * np.pi / (g * np.sqrt(d2p1(A_W) * abs(d2p1(S_1)))) * np.exp(g * (p1(S_1) - p1(A_W)))


def t1_one_dim():
    gs = [4, 8, 16] if TOY else [4, 8, 16, 32, 64]
    npts = 40001 if TOY else 400001
    info("T1_wells", worse_min=A_W, global_min=B_G, saddle=S_1, barrier=p1(S_1) - p1(A_W))
    prev = None
    errs = []
    for g in gs:
        t = mfpt_1d(g, npts)
        e = ek_1d(g)
        r = t / e
        errs.append(abs(r - 1))
        info("T1_1d", gamma=g, exact=t, eyring_kramers=e, ratio=r, gamma_times_ratio_minus_1=g * (r - 1))
        prev = r
    mono = all(errs[i + 1] < errs[i] for i in range(len(errs) - 1))
    check("T1_1d_ratio_to_1", mono and errs[-1] < (0.04 if TOY else 0.01), last_ratio=prev, monotone=mono)
    # exponent: d log(gamma T) / d gamma -> barrier (the prefactor carries 1/gamma)
    g1, g2 = gs[-2], gs[-1]
    slope = (np.log(g2 * mfpt_1d(g2, npts)) - np.log(g1 * mfpt_1d(g1, npts))) / (g2 - g1)
    check("T1_1d_exponent", abs(slope - (p1(S_1) - p1(A_W))) < 0.02, slope=slope, barrier=p1(S_1) - p1(A_W))


def t1_gap():
    """Relaxation: the spectral gap lambda_1 of a fine reversible discretization times the exact mean escape time
    tends to 1 (Bovier-Gayrard-Klein 2005: lambda_1 = (1+o(1))/E tau)."""
    gs = [4, 8] if TOY else [4, 8, 12, 16]
    h = 0.004 if TOY else 0.002
    x = np.arange(-2.4, 2.6 + h / 2, h)
    for g in gs:
        pv = p1(x)
        # rates i->i+1 and i+1->i, reversible w.r.t. exp(-g p1): q = h^-2 exp(-g dP/2)
        up = np.exp(-g * (pv[1:] - pv[:-1]) / 2) / h / h
        dn = np.exp(-g * (pv[:-1] - pv[1:]) / 2) / h / h
        diag = np.zeros(len(x))
        diag[:-1] += up
        diag[1:] += dn
        off = -np.sqrt(up * dn)  # symmetrized
        ev = eigh_tridiagonal(diag, off, select="i", select_range=(0, 1), eigvals_only=True)
        lam = ev[1]
        t = mfpt_1d(g, 400001 if not TOY else 40001)
        info("T1_gap", gamma=g, lambda1=lam, lambda1_times_exact_tau=lam * t, lambda1_times_ek=lam * ek_1d(g))
    check("T1_gap_times_tau", abs(lam * t - 1) < (0.15 if TOY else 0.05), last=lam * t)


K2, C2 = 2.0, 0.5


def phi2(x, y):
    return p1(x) + 0.5 * K2 * (y - C2 * x) ** 2


def hess2(x):
    return np.array([[d2p1(x) + K2 * C2 * C2, -K2 * C2], [-K2 * C2, K2]])


def ek_2d(g, m):
    hs, ha = hess2(S_1), hess2(A_W)
    mu = np.linalg.eigvals(m @ hs).real.min()
    pref = 2 * np.pi / (g * abs(mu)) * np.sqrt(abs(np.linalg.det(hs)) / np.linalg.det(ha))
    return pref * np.exp(g * (phi2(S_1, C2 * S_1) - phi2(A_W, C2 * A_W)))


def mfpt_2d(g, m, h, half=2.0, r=0.1):
    xs = np.arange(-half, half + h / 2, h)
    n = len(xs)
    xx, yy = np.meshgrid(xs, xs, indexing="ij")
    f = phi2(xx, yy).ravel()
    idx = np.arange(n * n).reshape(n, n)
    rows, cols, vals = [], [], []
    for dx, dy, mob in ((1, 0, m[0, 0]), (-1, 0, m[0, 0]), (0, 1, m[1, 1]), (0, -1, m[1, 1])):
        src = idx[max(0, -dx):n - max(0, dx), max(0, -dy):n - max(0, dy)].ravel()
        dst = idx[max(0, -dx) + dx:n - max(0, dx) + dx, max(0, -dy) + dy:n - max(0, dy) + dy].ravel()
        rows.append(src)
        cols.append(dst)
        vals.append((mob / h / h) * np.exp(-g * (f[dst] - f[src]) / 2))
    q = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n * n, n * n))
    q = q - sp.diags(np.asarray(q.sum(axis=1)).ravel())
    tgt = (((xx - B_G) ** 2 + (yy - C2 * B_G) ** 2) < r * r).ravel()
    free = ~tgt
    t = np.zeros(n * n)
    t[free] = spl.spsolve(q[free][:, free].tocsc(), -np.ones(int(free.sum())))
    ia = int(np.argmin((xx.ravel() - A_W) ** 2 + (yy.ravel() - C2 * A_W) ** 2))
    return float(t[ia])


def t1_two_dim():
    """Parent x and child y with clocks M = diag(m_x, m_y): the exponent gamma*barrier does not depend on the
    clocks; the prefactor does, through the negative eigenvalue of M H_s."""
    gs = [6, 10] if TOY else [6, 10, 14, 18]
    h = 0.025 if TOY else 0.0125
    ms = [np.diag([1.0, 1.0]), np.diag([1.0, 10.0]), np.diag([10.0, 1.0])]
    last = {}
    for g in gs:
        for m in ms:
            t = mfpt_2d(g, m, h)
            e = ek_2d(g, m)
            last[(m[0, 0], m[1, 1])] = (t, e)
            info("T1_2d", gamma=g, m_x=m[0, 0], m_y=m[1, 1], exact_grid=t, eyring_kramers=e, ratio=t / e)
    worst = max(abs(t / e - 1) for t, e in last.values())
    check("T1_2d_ratio", worst < (0.4 if TOY else 0.06), worst_abs_ratio_minus_1_at_largest_gamma=worst)
    # clock dependence of the prefactor: ratio of times at fixed gamma equals ratio of EK prefactors
    t11, e11 = last[(1.0, 1.0)]
    t101, e101 = last[(10.0, 1.0)]
    check("T1_2d_clock_prefactor", abs((t11 / t101) / (e11 / e101) - 1) < (0.3 if TOY else 0.05),
          time_ratio=t11 / t101, ek_ratio=e11 / e101)


# ---------------------------------------------------------------- shared finite-chain helpers
def depths(phi, nbrs):
    """Hajek depth of every state: min over paths to a strictly lower state of (max phi on path) - phi(x);
    infinity for global minimizers. Minimax Dijkstra from each state."""
    n = len(phi)
    out = np.full(n, np.inf)
    for s in range(n):
        best = np.full(n, np.inf)
        best[s] = phi[s]
        pq = [(phi[s], s)]
        while pq:
            hgt, u = heapq.heappop(pq)
            if hgt > best[u]:
                continue
            if phi[u] < phi[s] - 1e-12:
                out[s] = hgt - phi[s]
                break
            for v in nbrs[u]:
                nh = max(hgt, phi[v])
                if nh < best[v]:
                    best[v] = nh
                    heapq.heappush(pq, (nh, v))
    return out


# ---------------------------------------------------------------- T2: annealing (Hajek)
PHI_PATH = np.array([2.0, 1.0, 0.0, 1.0, 2.5, 1.5, 0.8, 1.6, 3.0])


def t2_path():
    n = len(PHI_PATH)
    nb = [[j for j in (i - 1, i + 1) if 0 <= j < n] for i in range(n)]
    dep = depths(PHI_PATH, nb)
    dstar = float(np.max(dep[np.isfinite(dep)]))
    check("T2_depth", abs(dstar - 1.7) < 1e-12, dstar=dstar)
    du = PHI_PATH[1:] - PHI_PATH[:-1]
    kmax = 10 ** 4 if TOY else 10 ** 6
    marks = [10 ** 3, 10 ** 4] if TOY else [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
    res = {}
    for frac in (0.5, 1.0, 2.0):
        c = frac * dstar
        rho = np.zeros(n)
        rho[6] = 1.0
        rec = []
        for k in range(1, kmax + 1):
            g = np.log(k + 1) / c
            pu = 0.5 * np.exp(-g * np.maximum(du, 0))
            pd = 0.5 * np.exp(-g * np.maximum(-du, 0))
            fu = rho[:-1] * pu
            fd = rho[1:] * pd
            rho = rho.copy()
            rho[:-1] += fd - fu
            rho[1:] += fu - fd
            if k in marks:
                rec.append(float(rho[5:].sum()))
                info("T2_path", c_over_dstar=frac, step=k, mass_global_min=rho[2], mass_worse_well=rho[5:].sum())
        res[frac] = rec
    # c < d*: the worse well keeps mass (Hajek: the sum of exp(-d* gamma_k) converges); c >= d*: its mass falls.
    stuck = res[0.5][-1] > 0.9 and abs(res[0.5][-1] - res[0.5][-2]) < 1e-3
    falls1 = all(res[1.0][i + 1] < res[1.0][i] for i in range(len(res[1.0]) - 1))
    falls2 = all(res[2.0][i + 1] < res[2.0][i] for i in range(len(res[2.0]) - 1))
    check("T2_path_hajek_split", stuck and falls1 and falls2, worse_mass_c_half=res[0.5][-1],
          worse_mass_c_1=res[1.0][-1], worse_mass_c_2=res[2.0][-1])


# nested two-party example: parent x in 0..7, child y in 0..4, Phi = A(x) + k (y - x//2)^2
A_PAR = np.array([1.5, 0.6, 0.0, 1.2, 2.2, 1.0, 0.4, 1.4])
NX, NY, KCH = 8, 5, 0.5


def nested_tables(theta=0.0):
    xs, ys = np.meshgrid(np.arange(NX), np.arange(NY), indexing="ij")
    f_par = A_PAR[xs]
    f_ch = KCH * (ys - xs // 2 - theta) ** 2
    return f_par.ravel(), f_ch.ravel()


def nested_nbrs():
    nb = []
    for x in range(NX):
        for y in range(NY):
            lst = []
            if x > 0:
                lst.append(((x - 1) * NY + y, 0))
            if x < NX - 1:
                lst.append(((x + 1) * NY + y, 0))
            if y > 0:
                lst.append((x * NY + y - 1, 1))
            if y < NY - 1:
                lst.append((x * NY + y + 1, 1))
            nb.append(lst)
    return nb


def nested_kernel(g, om, clocks, f_par, f_ch, from_costs=True):
    """Discrete-time random-scan kernel. Party v (0 parent, 1 child) is picked with probability clocks[v]/sum,
    proposes a neighbour, and accepts with exp(-beta_v (Delta J_v)^+), beta_v = g / om[v] (matched),
    J_parent = om[0] * (F_par + F_ch) (subtree cost of the root), J_child = om[1] * F_ch. With from_costs=False
    the acceptance is Metropolis on Phi at strength g."""
    nb = nested_nbrs()
    n = NX * NY
    phi = f_par + f_ch
    jv = (om[0] * phi, om[1] * f_ch)
    pk = np.zeros((n, n))
    w = np.asarray(clocks, float) / np.sum(clocks)
    for s in range(n):
        for t, v in nb[s]:
            nprop = sum(1 for _, vv in nb[s] if vv == v)
            if from_costs:
                dj = jv[v][t] - jv[v][s]
                acc = np.exp(-(g / om[v]) * max(dj, 0.0))
            else:
                acc = np.exp(-g * max(phi[t] - phi[s], 0.0))
            pk[s, t] = w[v] / nprop * acc
        pk[s, s] = 1.0 - pk[s].sum()
    return pk


def t2_nested():
    f_par, f_ch = nested_tables()
    phi = f_par + f_ch
    nb = [[t for t, _ in lst] for lst in nested_nbrs()]
    dep = depths(phi, nb)
    dstar = float(np.max(dep[np.isfinite(dep)]))
    worse = 6 * NY + 3
    glob = 2 * NY + 1
    info("T2_nested", dstar=dstar, worse_nash_phi=phi[worse], global_phi=phi[glob], worse_depth=dep[worse])
    # time-varying stakes, matched strengths: the kernel built from the parties' own costs equals Metropolis on Phi
    rng = np.random.default_rng(7)
    diff = 0.0
    for _ in range(20 if TOY else 200):
        g = rng.uniform(0.1, 5)
        om = rng.uniform(0.2, 5, size=2)
        cl = rng.uniform(0.1, 10, size=2)
        diff = max(diff, np.abs(nested_kernel(g, om, cl, f_par, f_ch, True)
                               - nested_kernel(g, om, cl, f_par, f_ch, False)).max())
    check("T2_nested_matched_is_annealing_on_phi", diff < 1e-14, max_abs_diff=diff)
    kmax = 2 * 10 ** 3 if TOY else 2 * 10 ** 5
    res = {}
    for frac in (0.5, 2.0):
        c = frac * dstar
        rho = np.zeros(NX * NY)
        rho[worse] = 1.0
        for k in range(1, kmax + 1):
            g = np.log(k + 1) / c
            om = (1.0 + 0.5 * np.sin(k / 997.0), 2.0 + np.cos(k / 313.0))  # stakes vary in time
            if k == 1 or k % 50 == 0:
                pk = nested_kernel(g, om, (1.0, 5.0), f_par, f_ch, True)
            rho = rho @ pk
        mask = np.array([x >= 5 for x in range(NX) for _ in range(NY)])
        res[frac] = float(rho[mask].sum())
        info("T2_nested_anneal", c_over_dstar=frac, steps=kmax, mass_worse_side=res[frac], mass_global=rho[glob])
    check("T2_nested_split", res[0.5] > 0.5 and res[2.0] < res[0.5] / (1 if TOY else 3), worse_side_c_half=res[0.5],
          worse_side_c_2=res[2.0])


# ---------------------------------------------------------------- T3/T4: tracking, lag identity, speed limit
LIN = (np.arange(len(PHI_PATH)) - 4) / 4.0


def q_path(f, g, u=1.0):
    n = len(f)
    q = np.zeros((n, n))
    for i in range(n):
        for j in (i - 1, i + 1):
            if 0 <= j < n:
                q[i, j] = u * min(1.0, np.exp(-g * (f[j] - f[i])))
        q[i, i] = -q[i].sum()
    return q


def gibbs(f, g):
    p = np.exp(-g * (f - f.min()))
    return p / p.sum()


def gap_rev(q, p):
    d = np.sqrt(p)
    s = (d[:, None] * q) / d[None, :]
    s = (s + s.T) / 2
    return float(np.sort(np.linalg.eigvalsh(-s))[1])


def kl(r, p):
    m = r > 0
    return float(np.sum(r[m] * np.log(r[m] / p[m])))


def dirichlet_hlogh(q, p, r):
    h = r / p
    lh = np.log(h)
    return 0.5 * float(np.sum(p[:, None] * q * (h[None, :] - h[:, None]) * (lh[None, :] - lh[:, None])))


def track(phi_t, dphi_t, g, tend, dt, qbuild):
    """Exact distribution rho_t from rho_0 = pi_0; comparison bound u_t on sqrt(KL) (TIME.md T3 proof); dissipation-lag
    identity; speed-limit data."""
    t = 0.0
    f0 = phi_t(0.0)
    rho = gibbs(f0, g)
    u = 0.0
    viol_tv = viol_kl = 0
    worst_ratio = 0.0
    max_tv = 0.0
    work = 0.0
    sig = 0.0
    ent_lb_viol = 0
    qbar = 0.0
    steps = int(round(tend / dt))
    lnz0 = np.log(np.sum(np.exp(-g * (f0 - f0.min())))) - g * f0.min()
    hist_rho = [rho.copy()]
    hist_pi = [rho.copy()]
    for _ in range(steps):
        tm = t + dt / 2
        fm = phi_t(tm)
        q = qbuild(fm, g)
        pm = gibbs(fm, g)
        lam = gap_rev(q, pm)
        ps = pm.min()
        alpha = lam * (1 - 2 * ps) / np.log(1 / ps - 1)  # Diaconis-Saloff-Coste lower bound on the LS constant
        fdot = g * dphi_t(tm)
        osc = float(fdot.max() - fdot.min())
        qbar = max(qbar, float((-np.diag(q)).max()))
        e_half = expm(q * dt / 2)
        rmid = rho @ e_half
        work += dt * g * float(rmid @ dphi_t(tm))
        e_d = dirichlet_hlogh(q, pm, rmid)
        sig += dt * e_d
        if e_d < 4 * alpha * kl(rmid, pm) - 1e-12:
            ent_lb_viol += 1
        rho = rmid @ e_half
        t += dt
        a2 = 2 * alpha
        b = osc / (2 * np.sqrt(2))
        u = u * np.exp(-a2 * dt) + b / a2 * (1 - np.exp(-a2 * dt))
        p = gibbs(phi_t(t), g)
        tv = 0.5 * float(np.abs(rho - p).sum())
        max_tv = max(max_tv, tv)
        if tv > u / np.sqrt(2) + 1e-9:
            viol_tv += 1
        if kl(rho, p) > u * u + 1e-9:
            viol_kl += 1
        worst_ratio = max(worst_ratio, tv / (u / np.sqrt(2) + 1e-300))
        hist_rho.append(rho.copy())
        hist_pi.append(p.copy())
    f1 = phi_t(t)
    lnz1 = np.log(np.sum(np.exp(-g * (f1 - f1.min())))) - g * f1.min()
    gw_diss = work + (lnz1 - lnz0)  # gamma*(W - Delta F), gamma*F = -ln Z
    return dict(max_tv=max_tv, viol_tv=viol_tv, viol_kl=viol_kl, worst=worst_ratio, bound_end=u / np.sqrt(2),
                gwdiss=gw_diss, kl_end=kl(rho, gibbs(f1, g)), sigma=sig, ent_lb_viol=ent_lb_viol, gap_end=lam,
                qbar=qbar, rho=np.array(hist_rho), pi=np.array(hist_pi))


def t3_track():
    cases = [(1.0, 0.6, 0.01), (1.0, 0.6, 1.0)] if TOY else \
        [(1.0, 0.6, 0.001), (1.0, 0.6, 0.01), (1.0, 0.6, 0.1), (1.0, 0.6, 1.0), (3.0, 0.6, 0.0002), (3.0, 0.6, 0.2)]
    allok = True
    idmax = 0.0
    for g, amp, w in cases:
        def phi_t(t, amp=amp, w=w):
            return PHI_PATH + amp * np.sin(w * t) * LIN

        def dphi_t(t, amp=amp, w=w):
            return amp * w * np.cos(w * t) * LIN

        tend = 1.5 * 2 * np.pi / w
        nst = 600 if TOY else 4000
        dt = min(0.25, tend / nst)
        r = track(phi_t, dphi_t, g, tend, dt, q_path)
        ident = abs(r["gwdiss"] - (r["kl_end"] + r["sigma"]))
        idmax = max(idmax, ident / max(r["gwdiss"], 1e-12))
        info("T3_track", gamma=g, amp=amp, omega=w, gap_end=r["gap_end"], max_tv=r["max_tv"],
             bound_at_end=r["bound_end"], worst_tv_over_bound=r["worst"], gamma_W_diss=r["gwdiss"],
             kl_end=r["kl_end"], int_sigma=r["sigma"])
        allok &= r["viol_tv"] == 0 and r["viol_kl"] == 0 and r["ent_lb_viol"] == 0
    check("T3_adiabatic_bound_holds", allok)
    check("T3_dissipation_lag_identity", idmax < 1e-4, max_rel_residual=idmax)


def t3_nested():
    """The same bound on the nested parent-child chain (continuous time, clocks 1 and 5, matched strengths) with the
    child's target moving: F_child = k (y - x//2 - theta_t)^2, theta_t = 0.8 sin(w t)."""
    clocks = (1.0, 5.0)
    nb = nested_nbrs()

    def qbuild(f, g):
        n = len(f)
        q = np.zeros((n, n))
        for s in range(n):
            for t, v in nb[s]:
                q[s, t] = clocks[v] * min(1.0, np.exp(-g * (f[t] - f[s])))
            q[s, s] = -q[s].sum()
        return q

    def phi_t(t, w):
        fp, fc = nested_tables(0.8 * np.sin(w * t))
        return fp + fc

    def dphi_t(t, w):
        xs, ys = np.meshgrid(np.arange(NX), np.arange(NY), indexing="ij")
        th = 0.8 * np.sin(w * t)
        return (-2 * KCH * (ys - xs // 2 - th) * 0.8 * w * np.cos(w * t)).ravel()

    ok = True
    qmax = 0.0
    for w in ((0.01,) if TOY else (0.003, 0.03, 0.3)):
        tend = 1.5 * 2 * np.pi / w
        dt = min(0.25, tend / (400 if TOY else 2000))
        r = track(lambda t: phi_t(t, w), lambda t: dphi_t(t, w), 1.0, tend, dt, qbuild)
        info("T3_nested", omega=w, gap_end=r["gap_end"], max_tv=r["max_tv"], worst_tv_over_bound=r["worst"],
             gamma_W_diss=r["gwdiss"], kl_end=r["kl_end"], int_sigma=r["sigma"])
        ok &= r["viol_tv"] == 0 and r["viol_kl"] == 0 and r["ent_lb_viol"] == 0
        qmax = max(qmax, r["qbar"])
    check("T3_nested_bound_holds", ok)
    # TIME.md T4 (c) with per-edge clocks: parent degree 2, child degree 2, clocks 1 and 5
    bound = clocks[0] * 2 + clocks[1] * 2
    check("T4_nested_qbar_per_edge_clock_bound", qmax <= bound + 1e-12 and qmax > sum(clocks), observed_qbar=qmax,
          bound_sum_u_delta=bound, clock_sum=float(sum(clocks)))


def t4_speed():
    g, amp, w = 1.0, 3.0, 40.0

    def phi_t(t):
        return PHI_PATH + amp * np.sin(w * t) * LIN

    def dphi_t(t):
        return amp * w * np.cos(w * t) * LIN

    tend = 4 * 2 * np.pi / w
    dt = tend / (800 if TOY else 4000)
    r = track(phi_t, dphi_t, g, tend, dt, q_path)
    rho, pi = r["rho"], r["pi"]
    # TIME.md T4 (c), per-edge clocks (CA-E): qbar <= sum_v u_v * delta_v = 1 * 2 (one party, path degree 2)
    qbar = 1.0 * 2
    clock_sum = 1.0
    check("T4_qbar_per_edge_clock_bound", r["qbar"] <= qbar + 1e-12 and r["qbar"] > clock_sum, observed_qbar=r["qbar"], bound=qbar,
          clock_sum=clock_sum)
    # (i) the tracked distribution moves at most qbar per unit time in total variation
    sp_ = 0.5 * np.abs(np.diff(rho, axis=0)).sum(axis=1) / dt
    ok1 = bool(sp_.max() <= qbar + 1e-9)
    # (ii) over every window of half a period: lag_s + lag_t >= TV(pi_s, pi_t) - qbar*tau
    lag = 0.5 * np.abs(rho - pi).sum(axis=1)
    m = int(round((np.pi / w) / dt))
    lhs = lag[:-m] + lag[m:]
    rhs = 0.5 * np.abs(pi[:-m] - pi[m:]).sum(axis=1) - qbar * m * dt
    ok2 = bool(np.all(lhs >= rhs - 1e-9))
    check("T4_speed_limit", ok1 and ok2, max_speed=float(sp_.max()), qbar=qbar,
          best_lower_bound_on_max_lag=float(rhs.max() / 2), observed_max_lag=float(lag.max()))
    check("T4_bound_bites", rhs.max() / 2 > 0.1, best_lower_bound_on_max_lag=float(rhs.max() / 2))


def main():
    print(f"MODE {'toy' if TOY else 'full'}")
    t1_one_dim()
    t1_gap()
    t1_two_dim()
    t2_path()
    t2_nested()
    t3_track()
    t3_nested()
    t4_speed()
    print(f"FAILS {FAILS}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
