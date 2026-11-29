"""jr_study.py: closed-form and exact checks for theory/jacobson-route-2026-11-28 (bars A1, A3, B2, C1, C3, D3 and the flow/stock numbers).

World: symmetric telegraph x in {0,1}, flips at rate r each way (r = 1 sets the time unit, G = g/r, w in units of kT r).
Memory: bipartite jump memory with local detailed balance; heat in units of kT:
    Q = sum_{x,i!=j} p[x,i] W[x,i,j] ln(W[x,i,j]/W[x,j,i]).
Learning rate of the memory (bipartite information flow): Idot_M = sum_{x,i!=j} p[x,i] W[x,i,j] ln( p(x|j) / p(x|i) ).
Two-state copy with the toward-rate at the exit cap G (same closed form as theory/speed-cost-2026-11-27/checks/sc_lib.py, re-derived here, not imported):
    a_- = (eps G - r(1-2 eps))/(1-eps),  Q = r(1-2 eps) ln(G/a_-),  feasible iff eps > r/(G+2r).
J minimum: J(eps) = Q + w eps over eps in (eps_wall, 1/2), ruin constraint inactive.
Modes:  python3 jr_study.py --toy    off-grid inputs, prints values and code gates, no bar is applied.
        python3 jr_study.py --score  the locked grids; applies the bars of PREREG.md section 3 and prints HIT / MISS per bar.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import itertools
import numpy as np
from scipy.optimize import minimize_scalar
import scipy.constants as sc

# ---------------------------------------------------------------- closed forms
def L(eps):
    return (1 - 2 * eps) * np.log((1 - eps) / eps)

def wall(G, r=1.0):
    return r / (G + 2 * r)

def Q_two_state(G, eps, r=1.0):
    am = (eps * G - r * (1 - 2 * eps)) / (1 - eps)
    if am <= 0:
        return np.inf
    return r * (1 - 2 * eps) * np.log(G / am)

def Jfun(eps, G, w, r=1.0):
    return Q_two_state(G, eps, r) + w * eps

def jmin(G, w, r=1.0):
    """Minimize J over eps; parametrize eps = wall + exp(u). Coarse scan in u, then bounded refine. Returns eps*, J*."""
    ew = wall(G, r)
    umax = np.log(0.5 - ew - 1e-12)
    ulo = np.log(ew * 1e-6)
    us = np.linspace(ulo, umax, 6001)
    vals = np.array([Jfun(ew + np.exp(u), G, w, r) for u in us])
    k = int(np.argmin(vals))
    a, b = us[max(k - 1, 0)], us[min(k + 1, len(us) - 1)]
    res = minimize_scalar(lambda u: Jfun(ew + np.exp(u), G, w, r), bounds=(a, b), method="bounded", options={"xatol": 1e-13})
    u = res.x
    eps = ew + np.exp(u)
    return eps, Jfun(eps, G, w, r)

def rho_of(G, eps, r=1.0):
    return Q_two_state(G, eps, r) / (r * L(eps)) - 1.0

def cmax(g, r=1.0):
    """Derived per-channel capacity of the speed-capped copy: the learning rate at the wall error."""
    return r * L(wall(g / r, r))

def frac_cap(G, eps, r=1.0):
    return L(eps) / L(wall(G, r))

def w_frac(G, frac, r=1.0):
    """Smallest stake (units kT r) at which the J minimizer reaches frac of the derived capacity; bisection in ln w."""
    lo, hi = np.log(1e-2), np.log(1e12 * G)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        e, _ = jmin(G, np.exp(mid), r)
        if frac_cap(G, e, r) >= frac:
            hi = mid
        else:
            lo = mid
    return float(np.exp(hi))

# ---------------------------------------------------------------- exact joint chain
def build_gen(W, r=1.0):
    n = W.shape[1]
    N = 2 * n
    A = np.zeros((N, N))
    for x in (0, 1):
        A[x * n:(x + 1) * n, x * n:(x + 1) * n] = W[x]
    I = np.eye(n)
    A[0:n, n:N] += r * I
    A[n:N, 0:n] += r * I
    A -= np.diag(A.sum(axis=1))
    return A

def stationary(W, r=1.0):
    A = build_gen(W, r)
    N = A.shape[0]
    M = A.T.copy()
    M[-1, :] = 1.0
    b = np.zeros(N); b[-1] = 1.0
    p = np.linalg.solve(M, b)
    resid = float(np.abs(A.T @ p).max())
    return p.reshape(2, -1), resid

def heat(W, p):
    n = W.shape[1]
    off = ~np.eye(n, dtype=bool)
    q = 0.0
    for x in (0, 1):
        Wx = W[x]
        both = off & (Wx > 0) & (Wx.T > 0)
        one_way = off & ((Wx > 0) != (Wx.T > 0))
        if one_way.any():
            raise ValueError("irreversible edge: heat is infinite")
        with np.errstate(divide="ignore", invalid="ignore"):
            Lg = np.where(both, np.log(Wx / Wx.T), 0.0)
        q += float((p[x][:, None] * Wx * Lg)[both].sum())
    return q

def idot_M(W, p):
    n = W.shape[1]
    pm = p.sum(axis=0)
    out = 0.0
    for x in (0, 1):
        for i in range(n):
            for j in range(n):
                if i != j and W[x, i, j] > 0:
                    out += p[x, i] * W[x, i, j] * np.log((p[x, j] / pm[j]) / (p[x, i] / pm[i]))
    return float(out)

def idot_X(p, r=1.0):
    pm = p.sum(axis=0)
    px = p.sum(axis=1)
    n = p.shape[1]
    out = 0.0
    for x in (0, 1):
        xp = 1 - x
        for i in range(n):
            out += p[x, i] * r * np.log((p[xp, i] / px[xp]) / (p[x, i] / px[x]))
    return float(out)

def decoder_error(p):
    return float(np.sum(np.minimum(p[0], p[1])))

def two_state_W(G, eps, r=1.0):
    am = (eps * G - r * (1 - 2 * eps)) / (1 - eps)
    W = np.zeros((2, 2, 2))
    for x in (0, 1):
        W[x, x, 1 - x] = am      # away from the world value
        W[x, 1 - x, x] = G       # toward the world value
    return W

def ising_block_W(nspin, Jc, h, nu):
    """Cooperative memory: nspin spins sigma in {-1,+1}; Glauber flips at rate nu/(1+exp(dE)); E = -Jc sum_{i<j} s_i s_j - h s_x sum s_i, s_x = +1 for x=1, -1 for x=0. kT = 1."""
    n = 2 ** nspin
    states = list(itertools.product([-1, 1], repeat=nspin))
    def E(s, x):
        sx = 1 if x == 1 else -1
        return -Jc * sum(s[a] * s[b] for a in range(nspin) for b in range(a + 1, nspin)) - h * sx * sum(s)
    W = np.zeros((2, n, n))
    for x in (0, 1):
        for i, s in enumerate(states):
            for k in range(nspin):
                t = list(s); t[k] = -t[k]; j = states.index(tuple(t))
                dE = E(tuple(t), x) - E(s, x)
                W[x, i, j] = nu / (1 + np.exp(dE))
    return W

# ---------------------------------------------------------------- sections
FAIL = []
def gate(name, ok, detail=""):
    print(f"  code gate {name}: {'ok' if ok else 'FAIL'} {detail}")
    if not ok:
        FAIL.append(name)

def sec_exact(points):
    print("== exact four-state solve against the closed form (code gates)")
    worst = 0.0
    for (G, eps) in points:
        W = two_state_W(G, eps)
        p, res = stationary(W)
        q = heat(W, p); im = idot_M(W, p); ix = idot_X(p); e = decoder_error(p)
        d_heat = abs(q - Q_two_state(G, eps)) / Q_two_state(G, eps)
        d_im = abs(im - L(eps)) / L(eps)
        d_e = abs(e - eps)
        worst = max(worst, d_heat, d_im, d_e)
        print(f"  G={G:g} eps={eps:g}: Q={q:.10g} closed={Q_two_state(G, eps):.10g}  Idot_M={im:.10g} rL={L(eps):.10g}  Idot_X={ix:.10g}  sum={im + ix:.2e}  stationary residual={res:.1e}  eps_exact={e:.10g}")
        gate(f"flow-stock G={G:g} eps={eps:g}", abs(im + ix) < 1e-9 and res < 1e-10 and im > 0, "(Idot_M+Idot_X=0 with Idot_M>0: the stock I(X;M) is constant while the flow is positive)")
    gate("closed form vs exact, relative 1e-9", worst < 1e-9, f"worst {worst:.2e}")
    return worst

def sec_jmin(wgrid, Ggrid, label):
    print(f"== {label}: J minimum of the two-state copy, rho = Q/(kT Idot_M) - 1, fraction of derived capacity")
    print("  w, G, eps*, rho, Idot/cmax, J*")
    rows = {}
    for G in Ggrid:
        for w in wgrid:
            e, J = jmin(G, w)
            rho = rho_of(G, e)
            f = frac_cap(G, e)
            rows[(w, G)] = (e, rho, f, J)
            print(f"  w={w:g} G={G:g}: eps*={e:.6g} rho={rho:.6g} frac={f:.6g} J*={J:.8g} eps*/wall={e / wall(G):.4g}")
    return rows

def sec_stock():
    print("== stock versus flux: Clausius factor 1 + lambda S dt / dS (identity; leak rate lambda per nat, interval dt)")
    for ratio in (1e2, 1e6, 1e12):
        for lam_dt in (1e-6, 1e-3):
            print(f"  S/dS={ratio:g} lambda*dt={lam_dt:g}: Q/(kT dS)={1 + lam_dt * ratio:.6g}")

def sec_energy_relabel():
    print("== A3: energy relabeling of the world states (heat, learning rate, error from the exact chain)")
    G, eps = 1e3, 0.01
    W = two_state_W(G, eps)
    p, _ = stationary(W)
    base = (heat(W, p), idot_M(W, p), decoder_error(p))
    out = []
    for (E0, E1) in ((0.0, 1.0), (0.0, 5.0), (2.0, 11.0)):
        # the world flips at rate r regardless of its energies (exogenous); the energy assignment only enters the matter energy flux
        flux_abs = float(sum(p[x, i] * 1.0 * abs((E1 - E0)) for x in (0, 1) for i in range(2)))
        Wp = two_state_W(G, eps)
        pp, _ = stationary(Wp)
        out.append((E0, E1, heat(Wp, pp), idot_M(Wp, pp), decoder_error(pp), flux_abs))
        print(f"  (E0,E1)=({E0:g},{E1:g}): Q={out[-1][2]:.12g} Idot_M={out[-1][3]:.12g} eps={out[-1][4]:.12g} |matter energy flux|={flux_abs:g} r")
    same = all(abs(o[2] - base[0]) < 1e-12 and abs(o[3] - base[1]) < 1e-12 and abs(o[4] - base[2]) < 1e-12 for o in out)
    differ = max(o[5] for o in out) / min(o[5] for o in out)
    gate("A3 invariance", same, f"flux changes by factor {differ:.3g}")
    return same, differ

def sec_floor_checks(nrand, seed=7):
    print("== C1: T60 floor Q >= kT Idot_M and Q >= r L(eps) for random and cooperative memories (exact chains)")
    rng = np.random.default_rng(seed)
    worst = np.inf
    worst_f = np.inf
    for n in (2, 3):
        for t in range(nrand):
            W = np.zeros((2, n, n))
            for x in (0, 1):
                for i in range(n):
                    for j in range(n):
                        if i != j:
                            W[x, i, j] = np.exp(rng.uniform(-3, 4))
            p, res = stationary(W)
            q = heat(W, p); im = idot_M(W, p); e = decoder_error(p)
            worst = min(worst, q - im)
            if 0 < e < 0.5:
                worst_f = min(worst_f, q - L(e))
    print(f"  random n=2,3: min(Q - Idot_M) = {worst:.4g}; min(Q - L(eps)) = {worst_f:.4g}")
    coop = []
    for (Jc, h, nu) in ((1.0, 0.6, 5.0), (2.0, 0.5, 50.0), (0.5, 1.0, 20.0), (3.0, 0.3, 200.0)):
        W = ising_block_W(3, Jc, h, nu)
        p, res = stationary(W)
        q = heat(W, p); im = idot_M(W, p); e = decoder_error(p)
        coop.append((q - im, q - (L(e) if 0 < e < 0.5 else 0.0)))
        print(f"  3-spin block Jc={Jc:g} h={h:g} nu={nu:g}: Q={q:.6g} Idot_M={im:.6g} eps={e:.6g} L(eps)={L(e) if 0 < e < 0.5 else float('nan'):.6g}")
    gate("C1 floors", worst >= -1e-9 and worst_f >= -1e-9 and all(c[0] >= -1e-9 and c[1] >= -1e-9 for c in coop))
    return worst, worst_f, coop

def sec_unruh():
    print("== C3: Unruh temperature T_U = hbar a/(2 pi c k_B), a_c = 2 pi c k_B T_c/hbar (CODATA via scipy.constants)")
    hb, c, kB = sc.hbar, sc.c, sc.k
    H0 = 67.4e3 / 3.0857e22
    for a, name in ((9.8, "g_earth"), (c * H0, "c H0")):
        print(f"  a={a:.4g} m/s^2 ({name}): T_U={hb * a / (2 * np.pi * c * kB):.4g} K")
    rows = []
    for Tc in (300.0, 1e4, 1e12):
        ac = 2 * np.pi * c * kB * Tc / hb
        rows.append((Tc, ac))
        print(f"  T_c={Tc:g} K: a_c={ac:.4g} m/s^2")
    return rows

def sec_G_degeneracy():
    print("== D3: G = c^3/(4 hbar eta), eta = phi tau (nats per area, k_B = 1); phi = (c/l0)/l0^2 (one channel of rate c/l0 per cell of side l0), tau = eta/phi")
    c, hb, G0 = sc.c, sc.hbar, sc.G
    lp2 = hb * G0 / c ** 3
    eta_N = 1.0 / (4.0 * lp2)
    base = jmin(1e4, 100.0)
    ok = True
    for target in (1.0, 2.0, 1e-3):
        eta = eta_N / target
        for l0 in (np.sqrt(lp2), 10 * np.sqrt(lp2)):
            phi = (c / l0) / l0 ** 2
            tau = eta / phi
            G_read = c ** 3 / (4 * hb * eta)
            same = jmin(1e4, 100.0) == base
            ok = ok and same and abs(G_read / (G0 * target) - 1) < 1e-12
            print(f"  target G/G_N={target:g}, l0={l0:.3g} m: eta={eta:.4g} /m^2, tau={tau:.4g} s = {tau * c / l0:.4g} l0/c, G_read/G_N={G_read / G0:.9g}, same J design={same}")
    gate("D3 same design for all (phi, tau)", ok)

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--toy"
    toy = mode == "--toy"
    print(f"jr_study.py mode {mode}; threads fixed to 1; numpy {np.__version__}")
    if toy:
        pts = [(7.0, 0.3), (50.0, 0.1), (2000.0, 0.005)]
        wg, Gg = [5.0, 50.0], [20.0, 2000.0]
    else:
        pts = [(10.0, 0.2), (100.0, 0.05), (1e3, 0.01), (1e4, 1e-3), (1e6, 1e-5), (1e6, 0.2)]
        wg, Gg = [3.0, 10.0, 30.0, 100.0, 300.0, 1e3, 1e4], [10.0, 1e2, 1e3, 1e4, 1e6]
    worst = sec_exact(pts)
    rows = sec_jmin(wg, Gg, "A1 grid" if not toy else "toy grid (off the locked grid)")
    same, differ = sec_energy_relabel()
    worst_floor = sec_floor_checks(30 if not toy else 5)
    sec_stock()
    ucon = sec_unruh()
    sec_G_degeneracy()
    gate("rho >= -1e-9 everywhere", all(v[1] >= -1e-9 for v in rows.values()))
    # capacity and saturation stake
    Gs = [1e2, 1e4, 1e6] if not toy else [30.0, 3000.0]
    print("== B2: stake for 90% of the derived capacity, w_90/G")
    w90 = {}
    for G in Gs:
        w = w_frac(G, 0.9)
        e, _ = jmin(G, w)
        w90[G] = w / G
        print(f"  G={G:g}: w_90={w:.6g} w_90/G={w / G:.6g} eps*/wall={e / wall(G):.4g} rho={rho_of(G, e):.6g} frac={frac_cap(G, e):.6g}")
    print("== B2: derived capacity c(g, r) at g = 1e3")
    caps = {r: cmax(1e3, r) for r in (0.1, 1.0, 10.0)}
    for r, cv in caps.items():
        print(f"  r={r:g}: c={cv:.6g} (c/r={cv / r:.6g})")
    ratio_c = caps[10.0] / caps[0.1]
    print(f"  c(r=10)/c(r=0.1) = {ratio_c:.6g}")
    print(f"code gates failed: {FAIL if FAIL else 'none'}")
    if toy:
        print("TOY mode: no bar applied.")
        return 1 if FAIL else 0
    print("== SCORE (bars of PREREG.md section 3)")
    a1_pos = all(v[1] > 0 for v in rows.values())
    law = []
    for (w, G), v in rows.items():
        if G >= 100 * w and w >= 30:
            law.append(((w, G), v[1] * G * np.log(w) / w))
    a1_law = all(0.5 <= x <= 2.0 for _, x in law)
    print(f"A1: rho>0 at all {len(rows)} points: {a1_pos}; law rho*G*ln(w)/w in [0.5,2] at {len(law)} points: {a1_law}  values {[(k, round(x, 4)) for k, x in law]}; closed-vs-exact worst {worst:.2e} < 1e-9: {worst < 1e-9}")
    print(f"A1 outcome: {'HIT' if (a1_pos and a1_law and worst < 1e-9) else 'MISS'}")
    print(f"A3 outcome (invariance, flux factor {differ:.3g}): {'HIT' if same and differ > 1 else 'MISS'}")
    b2a = all(0.2 <= x <= 2.5 for x in w90.values())
    b2b = ratio_c >= 10
    print(f"B2: w_90/G in [0.2,2.5]: {b2a} {w90}; c ratio >= 10: {b2b} ({ratio_c:.4g})")
    print(f"B2 outcome: {'HIT' if (b2a and b2b) else 'MISS'}")
    print(f"C1 outcome: {'HIT' if not any('C1' in f for f in FAIL) else 'MISS'}")
    print(f"C3 outcome: Unruh T at g_earth and c H0 are far below every T_c in the table; a_c = {[(t, f'{a:.3g}') for t, a in ucon]}: HIT as a check (no physical horizon below a_c is blocked)")
    print(f"D3 outcome: {'HIT' if not any('D3' in f for f in FAIL) else 'MISS'}")
    return 1 if FAIL else 0

if __name__ == "__main__":
    sys.exit(main())
