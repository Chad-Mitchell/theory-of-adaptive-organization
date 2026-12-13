#!/usr/bin/env python3
"""Verification of the Theorem 5 proof supplement (THM5_PROOF.md).
Checks every lemma with the explicit constants, on random memories of varying size and topology (cycles included),
near-optimal ladders with added cycles, and the Step 6 ladder against the analytic upper bound.
Usage: python3 verify_thm5.py [--quick]"""
import sys, json, time
import numpy as np
from math import sqrt, tanh, atanh, log, cosh
from thm5core import Model
from thm5const import lb_constants, best_lb, c1_of_Gamma, ladder, ladder_check_generator, ub_constants

QUICK = "--quick" in sys.argv
rng = np.random.default_rng(20261213)
RES = {}
def rec(name, ok, detail=""):
    d = RES.setdefault(name, [0, 0, []])
    d[0 if ok else 1] += 1
    if not ok and len(d[2]) < 5: d[2].append(detail)

# ---------- T1/T2: closed forms, convexity, multiplier slope ----------
for e in (0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49):
    for D in (0.05, 0.15, 0.25, 0.35, 0.45):
        m = Model(e, D)
        rec("T1 H_fast: F(M_D) == closed form eq:bsc-floor", abs(m.Hfast() - m.Hfast_closed()) < 1e-10 * max(1, m.Hfast()))
        for zz in (0.3, 1.0, m.lamD):
            rec("T1 B(z): closed form == quadrature", abs(m.B(zz) - m.B_quad(zz)) < 1e-9 * max(1, m.B(zz)))
    m = Model(e, 0.35)
    tt = np.linspace(0, 0.995, 4000); Fv = m.F(tt); d2 = np.diff(Fv, 2)
    rec("T2 F convex on [0,1)", bool(np.all(d2 > -1e-12)))
    rec("T2 F increasing on [0,1)", bool(np.all(np.diff(Fv) > 0)))
    zz = np.linspace(-30, 30, 20001)
    rec("T2 |(log beta)'| < 1", bool(np.all(np.abs(m.dlogbeta(zz)) < 1)))
    z5 = np.linspace(-6, 6, 1201); q_ = 1 / (1 + np.exp(-z5)); bz = m.beta(z5)
    rec("T2 E4 logistic equality (beta-1)(q-u_y) = -2 xi sqrt(beta) s_y (pointwise relative, |z|<=6)",
        all(np.max(np.abs((bz - 1) * (q_ - m.u(y, z5)) + 2 * y * np.sqrt(bz) * m.s(y, z5)) / (np.sqrt(bz) * m.s(y, z5))) < 1e-9 for y in (1, -1)))
    rec("T2 E4 gap v_H - v_L = (s_H+s_L)(beta+1)/(sqrt(beta)(beta-1))",
        bool(np.allclose(m.v(1, z5) - m.v(-1, z5), (m.s(1, z5) + m.s(-1, z5)) * (bz + 1) / (np.sqrt(bz) * (bz - 1)), rtol=1e-10, atol=0)))
    bb = 1 - 2 * e; ww = np.sqrt(1 - bb * bb); tt5 = np.tanh(z5 / 2); RR = np.sqrt(1 - bb * bb * tt5 * tt5)
    rec("T2 E5 closed form v_H' = w(1-t^2)(1-bt)/(4R^3) > 0, v_L'(z)=v_H'(-z)",
        bool(np.allclose(m.vp(1, z5), ww * (1 - tt5 ** 2) * (1 - bb * tt5) / (4 * RR ** 3), rtol=1e-9, atol=0)) and bool(np.allclose(m.vp(-1, z5), m.vp(1, -z5), rtol=1e-9, atol=0)) and bool(np.all(m.vp(1, z5) > 0)))
    rec("T2 beta symmetric", bool(np.allclose(m.beta(z5), m.beta(-z5), rtol=1e-13)))
    rec("T2 E1 beta(0) = coth^2(Lam/4)", abs(m.beta(0.0) - 1 / np.tanh(m.Lam / 4) ** 2) < 1e-10 * m.beta(0.0))
    rec("T2 F even", bool(np.allclose(m.F(tt), m.F(-tt), rtol=0, atol=1e-13)))
    rec("T2 beta even, >=beta(0)>1", bool(np.all(m.beta(zz) >= m.beta(0.0) - 1e-12)) and m.beta(0.0) > 1)
mb = Model(0.2, 0.35)
rec("T1 benchmark H_fast = 1.714907135254740", abs(mb.Hfast() - 1.714907135254740) < 1e-12)

# ---------- constants ----------
DLIST = [0.2, 0.3, 0.35, 0.4, 0.45, 0.49]
E = 0.2
CONST = {}
for D in DLIST:
    m = Model(E, D); v, C = best_lb(m, 100.0, ngrid=16 if QUICK else 24); CONST[D] = (m, C)

# ---------- memory utilities ----------
def stationary(m, N, kH, kL):
    """kH,kL: NxN rate parameters per reading (diag ignored). Returns p0,p1 (stationary joint)."""
    idx = lambda x, i: x * N + i
    Q = np.zeros((2 * N, 2 * N))
    for i in range(N):
        Q[idx(0, i), idx(1, i)] = 1; Q[idx(1, i), idx(0, i)] = 1
    for x in (0, 1):
        K = m.w[1][x] * kH + m.w[-1][x] * kL
        Q[x * N:(x + 1) * N, x * N:(x + 1) * N] += K - np.diag(np.diag(K))
    np.fill_diagonal(Q, 0); np.fill_diagonal(Q, -Q.sum(1))
    A = np.vstack([Q.T, np.ones(2 * N)]); b = np.zeros(2 * N + 1); b[-1] = 1
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    return pi[:N], pi[N:]

def analyze(m, N, kH, kL, act, check_theta=False):
    p0, p1 = stationary(m, N, kH, kL)
    P = p0 + p1; z = np.log(p1 / p0); t = np.tanh(z / 2)
    d = 2 * act - 1; mm = d * t
    loss = float(np.sum(np.where(act == 1, p0, p1)))
    ks = {1: kH, -1: kL}
    edges = []; sM = 0.0
    for y in (1, -1):
        k = ks[y]; w0, w1 = m.w[y]
        py = p0 * w0 + p1 * w1
        for s in range(N):
            for tt in range(s + 1, N):
                if k[s, tt] <= 0: continue
                f = k[s, tt] * py[s]; g = k[tt, s] * py[tt]
                sM += (f - g) * log(k[s, tt] / k[tt, s])
                if z[s] <= z[tt]: a, b_, z0, z1, ss, tt2 = f, g, z[s], z[tt], s, tt
                else: a, b_, z0, z1, ss, tt2 = g, f, z[tt], z[s], tt, s
                J = a * m.u(y, z0) - b_ * m.u(y, z1); j = a - b_
                if z1 - z0 > 1e-12:
                    S = m.edge_slack(y, a, b_, z0, z1)
                else:
                    S = m.edge_slack_theta(y, k[s, tt], k[tt, s], (p0[s], p1[s]), (p0[tt], p1[tt]))
                St = m.edge_slack_theta(y, k[s, tt], k[tt, s], (p0[s], p1[s]), (p0[tt], p1[tt])) if check_theta else None
                edges.append(dict(y=y, f=a, g=b_, z0=z0, z1=z1, J=J, j=j, S=S, St=St, T=a + b_))
    G = max(float(np.max(kH.sum(1) - np.diag(kH))), float(np.max(kL.sum(1) - np.diag(kL))))
    return dict(p0=p0, p1=p1, P=P, z=z, t=t, m=mm, loss=loss, sM=sM, edges=edges, Gamma=G)

def overlap(a0, a1, b0, b1):
    return max(0.0, min(a1, b1) - max(a0, b0))

def check_memory(tag, m_any, R):
    """Run the Step 1-5 checks with constants for the smallest listed D >= loss."""
    # Step 1 identity is D-free
    sumS = sum(ed["S"] for ed in R["edges"])
    ident = float(np.sum(R["P"] * m_any.F(R["t"]))) + sumS
    rec("T4 Step1 identity s_M = sum P F(m) + sum S_a [" + tag + "]", abs(ident - R["sM"]) < 1e-7 * max(1, abs(R["sM"])), f"{ident} vs {R['sM']}")
    rec("T4 every S_a >= 0 [" + tag + "]", all(ed["S"] > -1e-10 for ed in R["edges"]))
    Ds = [D for D in DLIST if D >= R["loss"] - 1e-12]
    if not Ds: return False
    D = Ds[0]; m, C = CONST[D]; M = m.M
    Delta = R["sM"] - m.Hfast()
    zeta, zeta0 = C["zeta"], C["zeta0"]
    inI = np.abs(R["z"]) <= zeta
    PrI = float(np.sum(R["P"][inI]))
    rec("T5a Step1: sum S_a <= Delta [" + tag + "]", sumS <= Delta + 1e-9)
    rec("T5b Step1: Pr(z in I) <= Delta/rho_I [" + tag + "]", PrI <= Delta / C["rhoI"] + 1e-12, f"{PrI} {Delta}")
    ok = True; Ilong = 0.0; Blong = 0.0; JlocI0 = 0.0; Uloc = 0.0; gloc = 0.0; Sloc = 0.0; Tloc = 0.0; cut = 0.0
    for ed in R["edges"]:
        B = abs(ed["j"]) + abs(ed["J"])
        dI = overlap(ed["z0"], ed["z1"], -zeta, zeta); l0 = overlap(ed["z0"], ed["z1"], -zeta0, zeta0)
        if dI > 0 and not (ed["S"] >= C["c2"] * B * dI ** 3 * (1 - 1e-9) - 1e-14):
            ok = False
        cut += ed["J"] * l0
        if l0 > 0:
            local = (ed["z0"] >= -zeta) and (ed["z1"] <= zeta)
            if local:
                y = ed["y"]; zz = np.linspace(ed["z0"], ed["z1"], 401)
                a = ed["j"] * m.u(y, zz) - ed["J"]; gg = np.abs(ed["J"] - ed["j"] * m.v(y, zz))
                U = np.trapezoid(a, zz); Uloc += U; gI = np.trapezoid(gg, zz); gloc += gI; Sloc += ed["S"]; Tloc += ed["T"]
                rec("T5f Step5: weighted C-S int|J-jv| <= sqrt(S_a U_a/beta(0)) per edge [" + tag + "]", gI <= sqrt(ed["S"] * U / C["bmin"]) * (1 + 1e-4) + 1e-12)
                JlocI0 += abs(ed["J"]) * l0
                rec("T5f Step5: U_a <= T_a delta^2/8 and U_a <= B_a delta [" + tag + "]",
                    U <= ed["T"] * (ed["z1"] - ed["z0"]) ** 2 / 8 * (1 + 1e-6) + 1e-15 and U <= B * (ed["z1"] - ed["z0"]) * (1 + 1e-6) + 1e-15)
                rec("T5f Step5: |J| <= Ca a + Cg |J - j v| pointwise [" + tag + "]",
                    bool(np.all(abs(ed["J"]) <= C["Ca"] * a + C["Cg"] * gg + 1e-12 * B)))
            else:
                Blong += B; Ilong += abs(ed["J"]) * l0
    rec("T5c Step2: S_a >= c2 B_a delta_a^3 on every edge [" + tag + "]", ok)
    # Step 3 two ways: cut current from edges vs from masses
    zz = np.linspace(-zeta0, zeta0, 2001)
    Kmass = np.array([-np.sum(R["P"][R["z"] <= x] * R["t"][R["z"] <= x]) for x in zz])
    cut_mass = float(np.trapezoid(Kmass, zz))
    rec("T5d Step3: cut integral from edges == from masses [" + tag + "]", abs(cut - cut_mass) < 2e-3 * max(1e-3, abs(cut_mass)) + 1e-6, f"{cut} {cut_mass}")
    rec("T5d Step3: int_I0 K >= M zeta0 - a3 Delta [" + tag + "]", cut >= C["c0"] - C["a3"] * Delta - 1e-9)
    rec("T5e Step4: sum_long B_a <= Delta/(c2 g0^3) [" + tag + "]", Blong <= Delta / (C["c2"] * C["g0"] ** 3) + 1e-9)
    rec("T5f Step5: sum T_local <= Gamma Pr(z in I) [" + tag + "]", Tloc <= R["Gamma"] * PrI * (1 + 1e-9) + 1e-12)
    rec("T5f Step5: sum U <= sqrt(sum T sum S/(8 c2)) [" + tag + "]", Uloc <= sqrt(Tloc * Sloc / (8 * C["c2"])) * (1 + 1e-6) + 1e-12)
    rec("T5f Step5: sum_loc |J| l <= Ca sumU + Cg sqrt(sumS sumU/bmin) [" + tag + "]",
        JlocI0 <= C["Ca"] * Uloc + C["Cg"] * sqrt(Sloc * Uloc / C["bmin"]) * (1 + 1e-6) + 1e-9)
    rec("T5g Theorem: Delta >= c1(Gamma)/sqrt(Gamma) [" + tag + "]", Delta >= c1_of_Gamma(C, R["Gamma"]) / sqrt(R["Gamma"]))
    return True

# ---------- T3: single-edge slack, two ways ----------
nT3 = 60 if QUICK else 300
for _ in range(nT3):
    y = rng.choice([1, -1]); m = mb
    ps = rng.dirichlet([1, 1]) * rng.uniform(0.01, 1); pt = rng.dirichlet([1, 1]) * rng.uniform(0.01, 1)
    kf, kr = np.exp(rng.normal(0, 2, 2))
    S_th = m.edge_slack_theta(y, kf, kr, ps, pt)
    w0, w1 = m.w[y]
    f = kf * (ps[0] * w0 + ps[1] * w1); g = kr * (pt[0] * w0 + pt[1] * w1)
    z0, z1 = log(ps[1] / ps[0]), log(pt[1] / pt[0])
    if z0 > z1: f, g, z0, z1 = g, f, z1, z0
    S_z = m.edge_slack(y, f, g, z0, z1)
    rec("T3 edge slack: z-form (completed square) == theta-form (eq:quadratic)", abs(S_z - S_th) < 1e-7 * max(1e-6, abs(S_th)), f"{S_z} {S_th}")
    # edge identity H_y = sum_x J_x dV_x + j d(log P + G) + S, checked in aggregate by T4

# ---------- T4/T5: random memories ----------
def random_graph(N, kind):
    A = np.zeros((N, N), bool)
    if kind == "dense": A[:] = True
    elif kind == "ring":
        for i in range(N): A[i, (i + 1) % N] = True
    elif kind == "er":
        A = rng.random((N, N)) < min(1, 3.0 / N)
        for i in range(N): A[i, (i + 1) % N] = True  # Hamiltonian cycle keeps it connected, adds cycles
    elif kind == "tree":
        for i in range(1, N): A[i, rng.integers(0, i)] = True
    A = A | A.T; np.fill_diagonal(A, False); return A

nmem = 0; nused = 0
sizes = [2, 3, 4, 6, 8, 12, 16, 24] if not QUICK else [2, 4, 8, 12]
reps = 4 if not QUICK else 2
t0 = time.time()
for N in sizes:
    for kind in ("dense", "ring", "er", "tree"):
        if N == 2 and kind != "dense": continue
        for rep in range(reps):
            A = random_graph(N, kind)
            # design: states placed on a random 'intended' posterior axis, rates biased so H moves up and L moves down
            pos = np.sort(rng.normal(0, 1, N)); scale = np.exp(rng.uniform(0, 4))
            kH = np.zeros((N, N)); kL = np.zeros((N, N))
            for s in range(N):
                for t_ in range(N):
                    if A[s, t_]:
                        bias = np.sign(pos[t_] - pos[s])
                        kH[s, t_] = scale * np.exp(rng.normal(1.0 * bias, 1)); kL[s, t_] = scale * np.exp(rng.normal(-1.0 * bias, 1))
            for actkind in ("MAP", "random"):
                R0 = None
                p0, p1 = stationary(mb, N, kH, kL)
                act = (p1 > p0).astype(int) if actkind == "MAP" else rng.integers(0, 2, N)
                R = analyze(mb, N, kH, kL, act, check_theta=(N <= 4))
                nmem += 1
                if N <= 4:
                    rec("T3 edge slack two ways inside memories", all(abs(ed["S"] - ed["St"]) < 1e-7 * max(1e-6, ed["S"]) for ed in R["edges"]))
                if check_memory(f"random/{kind}", mb, R): nused += 1

# ---------- T6: near-optimal memories: ladders + random chords (cycles) + perturbations ----------
nlad = 0
for n in ([8, 12, 16, 24] if not QUICK else [8, 12]):
    for c_eta in (0.5, 1.0):
        L = ladder(mb, n, c_eta); N = n + 1
        kH = np.zeros((N, N)); kL = np.zeros((N, N))
        for i in range(n):
            kH[i, i + 1] = L["kf"][1][i]; kH[i + 1, i] = L["kr"][1][i]
            kL[i, i + 1] = L["kf"][-1][i]; kL[i + 1, i] = L["kr"][-1][i]
        act = (L["t"] > 0).astype(int)
        for variant in ("exact", "chords", "perturb", "chords+perturb"):
            for rep in range(1 if variant == "exact" else (2 if QUICK else 3)):
                h, l = kH.copy(), kL.copy()
                if "chords" in variant:
                    for _ in range(max(2, n // 3)):
                        a_, b_ = rng.choice(N, 2, replace=False)
                        rate = np.exp(rng.uniform(-2, 4))
                        for k_ in (h, l):
                            k_[a_, b_] += rate * np.exp(rng.normal(0, 0.5)); k_[b_, a_] += rate * np.exp(rng.normal(0, 0.5))
                if "perturb" in variant:
                    mask = h > 0
                    h[mask] *= np.exp(rng.normal(0, 0.05, mask.sum())); l[mask] *= np.exp(rng.normal(0, 0.05, mask.sum()))
                R = analyze(mb, N, h, l, act)
                nlad += 1
                check_memory("ladder/" + variant, mb, R)

# ---------- T7: Step 6 ladder vs analytic bound ----------
U = ub_constants(mb, 1.0, 8)
ns = [8, 12, 16, 24, 32, 48, 64, 96, 128, 256, 512, 1024, 2048] + ([] if QUICK else [4096])
lad = {}
for n in ns:
    L = ladder(mb, n, 1.0); lad[n] = L
    rec("T7 ladder excess <= Bc/n^2 (analytic, n>=n0)", L["excess"] <= U["Bc"] / n ** 2, f"n={n}")
    rec("T7 ladder peak exit <= A n^4 (analytic, n>=n0)", L["exit"] <= U["A"] * n ** 4, f"n={n}")
    rec("T7 ladder excess > 0", L["excess"] > 0)
    if n <= 64:
        chk = ladder_check_generator(mb, L)
        rec("T7 ladder: generator solve reproduces masses, loss=D, heat, exit", chk["maxdev"] < 1e-8 and abs(chk["loss"] - 0.35) < 1e-8
            and abs(chk["heat"] - L["heat"]) < 1e-7 and abs(chk["exit"] - L["exit"]) < 1e-9 * L["exit"], str(chk))
# computed envelope over consecutive n (monotonicity of H_Gamma in Gamma)
env_n = list(range(2, 257))
envL = {n: ladder(mb, n, 1.0) for n in env_n}
c2_env = max(envL[n]["excess"] * sqrt(envL[n + 1]["exit"]) for n in env_n[:-1])
G_env = (envL[2]["exit"], envL[256]["exit"])
rec("T7 envelope: peak exit strictly increasing in n (intervals tile)", all(envL[n + 1]["exit"] > envL[n]["exit"] for n in env_n[:-1]))
rec("T7 envelope overlaps analytic range (R_256 >= Gamma0)", G_env[1] >= U["Gamma0"])
rec("T7 envelope constant <= 8.014 and R_2 <= 6.88", c2_env <= 8.014 and G_env[0] <= 6.88)
n_cov = min(n for n in env_n if envL[n]["exit"] >= U["Gamma0"])
rec("T7 envelope up to first n with R_n >= Gamma0 also <= 8.014", max(envL[n]["excess"] * sqrt(envL[n + 1]["exit"]) for n in range(2, n_cov)) <= 8.014)
# Theorem sandwich on the ladder family and on the paper's optimized table
C35 = CONST[0.35][1]
for n in env_n:
    L = envL[n]; G = L["exit"]
    rec("T8 sandwich c1/sqrt(G) <= ladder excess", L["excess"] >= c1_of_Gamma(C35, G) / sqrt(G))
    if G >= U["Gamma0"]:
        rec("T8 ladder excess <= c2_analytic/sqrt(G) for G>=Gamma0", L["excess"] <= U["c2"] / sqrt(G))
table = [(100, 0.102695), (300, 0.058040), (624, 0.040006), (2588, 0.019475), (7427, 0.011464), (34058, 0.005345)]
for G, ex in table:
    rec("T8 paper's recorded optimized excesses (table) >= c1(G)/sqrt(G)", ex >= c1_of_Gamma(C35, G) / sqrt(G))
    if G >= G_env[0]:
        # upper envelope at G: best ladder with exit <= G
        best = min(envL[n]["excess"] for n in env_n if envL[n]["exit"] <= G)
        rec("T8 paper's recorded optimized excesses (table) <= best constructed ladder with exit <= G", ex <= best)

# ---------- T9: general (e,D) ----------
gen = []
for e in (0.1, 0.2, 0.3, 0.4):
    for D in (0.1, 0.2, 0.35, 0.45):
        m = Model(e, D)
        v, C = best_lb(m, 100.0, ngrid=12 if QUICK else 18)
        try:
            Ue = None
            for n0 in (8, 16, 32, 64, 128):
                try: Ue = ub_constants(m, 1.0, n0); break
                except AssertionError: pass
        except Exception: Ue = None
        rec("T9 constants exist: c1>0", C["c1_inf"] > 0)
        rec("T9 constants exist: analytic c2 finite", Ue is not None)
        if Ue:
            for n in (Ue["n0"], 2 * Ue["n0"], 8 * Ue["n0"]):
                L = ladder(m, n, 1.0)
                rec("T9 ladder within analytic bounds", L["excess"] <= Ue["Bc"] / n ** 2 and L["exit"] <= Ue["A"] * n ** 4)
                rec("T9 ladder excess >= c1/sqrt(exit)", L["excess"] >= c1_of_Gamma(C, L["exit"]) / sqrt(L["exit"]))
            if Ue["n0"] <= 32:
                chk = ladder_check_generator(m, ladder(m, Ue["n0"], 1.0))
                rec("T9 ladder generator check loss=D", abs(chk["loss"] - D) < 1e-8)
        gen.append(dict(e=e, D=D, c1_inf=C["c1_inf"], c1_100=v, c2=(Ue or {}).get("c2"), Gamma0=(Ue or {}).get("Gamma0"),
                        ladder_prod=(lad_p := (lambda L: L["excess"] * sqrt(L["exit"]))(ladder(m, 256, 1.0)))))

# ---------- report ----------
tot_p = sum(v[0] for v in RES.values()); tot_f = sum(v[1] for v in RES.values())
print(f"memories analyzed: random={nmem} (with a listed D >= loss: {nused}), ladder-family={nlad}; time {time.time()-t0:.0f}s")
for k in sorted(RES):
    p, f, ex = RES[k]
    print(f"{'PASS' if f == 0 else 'FAIL'} {p:5d}/{p+f:<5d} {k}" + (f"  e.g. {ex[:2]}" if f else ""))
print(f"TOTAL PASS {tot_p}  FAIL {tot_f}")
C = CONST[0.35][1]
print("benchmark lower-bound constants:", json.dumps({k: float(v) for k, v in C.items()}))
print("benchmark c1(Gamma): " + ", ".join(f"G={G:g}: {c1_of_Gamma(C, G):.3e}" for G in (1, 100, 1e4, 1e6, 1e12)))
print("benchmark analytic upper constants:", json.dumps({k: float(v) for k, v in U.items()}))
print(f"computed envelope (ladders n=2..256, c_eta=1): excess <= {c2_env:.4f}/sqrt(Gamma) for Gamma in [{G_env[0]:.4g}, {G_env[1]:.4g}]")
print("ladder excess*sqrt(exit): " + ", ".join(f"n={n}: {lad[n]['excess']*sqrt(lad[n]['exit']):.4f}" for n in ns))
print("general (e,D):")
for g in gen: print("  " + json.dumps({k: (round(v, 6) if isinstance(v, float) else v) for k, v in g.items()}))
