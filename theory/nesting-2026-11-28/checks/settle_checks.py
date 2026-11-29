"""Checks for theory/nesting-2026-11-28/SETTLE_MISMATCH.md (settling under mismatched beta*omega on finite menus).

CONSISTENCY_CHECKs of proved statements (S1, S2 in its known form, S3', M2, Lemma M, the M2 corollary with weak
minima) and the numbers quoted on the page (the tie example, the F6 s9 re-parameterization, the M2 family sweep and
its counterexample, I1, I2). Deterministic: fixed seeds, single BLAS thread; the output is compared byte for byte
with settle_checks.out by tools/test_settle_checks.py. Run: nice -n 19 python3 settle_checks.py
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import settle_lib as L  # noqa: E402

TOL = 1e-9
FAILS = []
RULES = ["metropolis", "logit", "moran8"]
SHAPES = [((2, 2), ["path", "path"]), ((2, 3), ["path", "path"]), ((2, 3), ["path", "complete"]),
          ((3, 3), ["path", "path"]), ((2, 2, 2), ["path", "path", "path"])]


def check(name, ok, detail):
    print(f"{name}: {'OK' if ok else 'FAIL'} ({detail})")
    if not ok:
        FAILS.append(name)


def random_chain(rng, shapes=SHAPES, gam_range=(0.2, 8.0), clock=3.0):
    sizes, kinds = shapes[rng.integers(len(shapes))]
    J = rng.uniform(0, 2, sizes)
    n = len(sizes)
    gam = rng.uniform(*gam_range, n)
    u = np.exp(rng.uniform(-clock, clock, n))
    return L.Chain(J, gam, u, kinds, RULES[rng.integers(3)])


def log_ratios(ch):
    p = ch.pi()
    others = [z for z in range(ch.S) if z != ch.xs]
    return others, np.log(p[others]) - np.log(p[ch.xs])


# ---------------------------------------------------------------- A. Lemma 0 (KNOWN), tree form
rng = np.random.default_rng(20261129)
worst = 0.0
n_pairs = 0
for _ in range(120):
    ch = random_chain(rng, shapes=SHAPES[:3])
    others, lr = log_ratios(ch)
    for k, x in enumerate(others):
        worst = max(worst, abs(np.log(L.lemma0_ratio(ch, x)) - lr[k]))
        n_pairs += 1
check("A_lemma0_tree_form", worst < TOL, f"{n_pairs} (state, chain) pairs over 120 chains, |log error| below {TOL:g}")

# ---------------------------------------------------------------- B, C. S1 and S2 on any landscape
rng = np.random.default_rng(1)
viol_up = viol_lo = viol_s2 = viol_s2lo = 0
n_up = n_lo = 0
slack_up = []
slack_s2 = []
for _ in range(400):
    ch = random_chain(rng)
    others, lr = log_ratios(ch)
    _, U, M = L.s1_functionals(ch)
    gmin, gmax = ch.gam.min(), ch.gam.max()
    for k, x in enumerate(others):
        dl = ch.Jv[x] - ch.Jv[ch.xs]
        lo = -gmax * dl - M[k]
        n_lo += 1
        viol_lo += lr[k] < lo - TOL
        if np.isfinite(U[k]):
            up = -gmin * dl + np.log(U[k])
            n_up += 1
            viol_up += lr[k] > up + TOL
            slack_up.append(up - lr[k])
        if ch.S <= 8:
            mx, mn = L.path_extremes(ch, x)
            viol_s2 += lr[k] > mx + TOL
            viol_s2lo += lr[k] < mn - TOL
            slack_s2.append(mx - lr[k])
check("B_S1_upper", viol_up == 0, f"{n_up} states with U finite, violations {viol_up}, median slack "
      f"{np.median(slack_up):.2f} nats")
check("B_S1_lower", viol_lo == 0, f"{n_lo} states, violations {viol_lo}")
check("C_S2_path_form_known", viol_s2 == 0 and viol_s2lo == 0,
      f"{len(slack_s2)} states, violations {viol_s2 + viol_s2lo}, median upper slack {np.median(slack_s2):.2f} nats")

# ---------------------------------------------------------------- D. S3' (single basin, no ties, strong selection)
rng = np.random.default_rng(2)
n_draw = n_apply = viol = star_fail = 0
for _ in range(600):
    sizes, kinds = SHAPES[rng.integers(len(SHAPES))]
    S = int(np.prod(sizes))
    J = (rng.permutation(S) + rng.uniform(0, 0.4, S)).reshape(sizes) / S
    lam = float(rng.choice([15.0, 30.0, 60.0, 120.0, 240.0]))
    c = rng.uniform(1, 2, len(sizes))
    u = np.exp(rng.uniform(-1, 1, len(sizes)))
    ch = L.Chain(J, lam * c, u, kinds, RULES[rng.integers(3)])
    if not ch.single_basin() or ch.has_unilateral_tie():
        continue
    n_draw += 1
    e0, e1 = L.s3_constants(ch)
    ell = L.descent_length(ch)
    Lmax = int(ell.max())
    if not (Lmax * e0 <= 0.25 and Lmax * e1 <= 0.1):
        continue
    n_apply += 1
    others, lr = log_ratios(ch)
    gmin = ch.gam.min()
    for k, x in enumerate(others):
        bound = 5 * e1 * ell[x] - gmin * (ch.Jv[x] - ch.Jv[ch.xs])
        viol += lr[k] > bound + TOL
    eta = 5 * e1
    for z in range(ch.S):
        if z == ch.xs:
            continue
        D = Up = E = 0.0
        for y in ch.nbrs[z]:
            d = ch.Jv[y] - ch.Jv[z]
            q = ch.Q[z, y]
            if d < 0:
                D += q
            else:
                Up += q
                if d > 0:
                    x_ = (ch.gam[ch.party[z, y]] - gmin) * d
                    if q > 0:
                        E += q * np.expm1(x_) if x_ < 700 else float(np.exp(np.log(q) + x_))
        k_ = Lmax - ell[z]
        grow = np.expm1(k_ * np.log1p(eta))  # a^(L - l(z)) - 1 with a = 1 + 5 eps1, without rounding a to 1
        lhs = E * (1 + grow) + Up * grow
        star_fail += lhs > D * eta / (1 + eta) * (1 + 1e-12)
check("D_S3prime", n_apply >= 50 and viol == 0 and star_fail == 0,
      f"{n_draw} single-basin draws without ties, S3' applies to {n_apply}, bound violations {viol}, "
      f"certificate failures {star_fail}")

# ---------------------------------------------------------------- E. ties: eps0 does not decay
eps0 = {}
for label, J in (("tie", [[0.0, 1.0, 1.0], [2.0, 3.0, 3.0]]), ("no_tie", [[0.0, 1.0, 1.5], [2.0, 3.0, 3.5]])):
    vals = eps0[label] = []
    for lam in (10.0, 100.0, 1000.0):
        ch = L.Chain(np.array(J), lam * np.array([1.0, 3.0]), np.ones(2), ["path", "complete"], "metropolis")
        assert ch.single_basin()
        vals.append(L.s3_constants(ch)[0])
    print(f"E_eps0_{label}: J={J}, party 2 on the complete graph, c=(1,3), Metropolis, unit clocks; "
          f"eps0 at lambda=10,100,1000: " + ", ".join(f"{v:.3e}" for v in vals))
check("E_tie_blocks_decay", min(eps0["tie"]) >= 0.999 and eps0["no_tie"][-1] < 1e-6 and
      eps0["no_tie"][0] > eps0["no_tie"][1] > eps0["no_tie"][2], "with the tie eps0 stays at 1; without it, it decays")

# ---------------------------------------------------------------- F. the plain bound, for scale
rng = np.random.default_rng(3)
n_sb = n_miss = 0
worst = 0.0
for _ in range(600):
    ch = random_chain(rng, gam_range=(0.5, 10.0))
    if not ch.single_basin():
        continue
    n_sb += 1
    others, lr = log_ratios(ch)
    gmin = ch.gam.min()
    m = max(lr[k] + gmin * (ch.Jv[x] - ch.Jv[ch.xs]) for k, x in enumerate(others))
    n_miss += m > TOL
    worst = max(worst, m)
print(f"F_plain_bound_for_scale: {n_sb} single-basin draws, pi(x)/pi(x*) <= exp(-gamma_min*Delta) misses in "
      f"{n_miss}, largest miss {worst:.2f} nats")

# ---------------------------------------------------------------- G. M2, Lemma M, the corollary with weak minima
rng = np.random.default_rng(4)
G_SHAPES = [((2, 2), ["path", "path"]), ((2, 3), ["path", "path"]), ((3, 2), ["path", "complete"]),
            ((2, 2, 2), ["path", "path", "path"])]
lemma_err = 0.0
m2_viol = worse = n_inst = cor_hyp = cor_viol = multi = 0
ratio_max = 0.0
for _ in range(300):
    sizes, kinds = G_SHAPES[rng.integers(len(G_SHAPES))]
    J = rng.uniform(0, 2, sizes)
    ch = L.Chain(J, np.ones(len(sizes)), np.ones(len(sizes)), kinds, "metropolis")
    rec = L.zero_resistance_recurrent(ch)
    if len(set(rec) - {ch.xs}) == 0:
        continue
    multi += 1
    n_inst += 1
    c = np.exp(rng.uniform(0, np.log(6.0), len(sizes)))
    sp1 = L.stochastic_potential(ch, np.ones(len(sizes)))
    spc = L.stochastic_potential(ch, c)
    dJ = ch.Jv - ch.Jv[ch.xs]
    lemma_err = max(lemma_err, float(np.max(np.abs((sp1 - sp1[ch.xs]) - dJ))))
    rho = c.max() / c.min()
    bound = (rho - 1) * sp1[ch.xs]
    winners = [x for x in range(ch.S) if spc[x] <= spc.min() + 1e-12]
    for x in winners:
        m2_viol += dJ[x] > bound + 1e-9
        if x != ch.xs:
            worse += 1
            ratio_max = max(ratio_max, dJ[x] / bound)
    g = min(dJ[z] for z in rec if z != ch.xs)
    if rho < 1 + g / sp1[ch.xs]:
        cor_hyp += 1
        cor_viol += winners != [ch.xs]
check("G_lemmaM_identity", lemma_err < TOL, f"SP_1(x)-SP_1(x*) = J(x)-J* on {n_inst} multi-basin instances")
check("G_M2_bound", m2_viol == 0, f"{n_inst} instances (c ratio up to 6), worse-basin winners {worse}, "
      f"violations {m2_viol}, largest (J-J*)/bound among worse winners {ratio_max:.2f}")
check("G_M2_corollary_weak_minima", cor_viol == 0, f"hypothesis c_max/c_min < 1 + g/SP_1(x*) met in {cor_hyp} "
      f"instances, optimum not the unique winner in {cor_viol}")

# I1 example: a plateau of weak minima; g over strict minima only would claim the optimum always wins
J_i1 = np.array([[0.0, 10.0, 10.0], [1.0, 0.1, 0.1]])
ch = L.Chain(J_i1, np.ones(2), np.ones(2), ["path", "path"], "metropolis")
strict = [z for z in range(ch.S) if all(ch.Jv[y] > ch.Jv[z] for y in ch.nbrs[z])]
rec = L.zero_resistance_recurrent(ch)
sp1 = L.stochastic_potential(ch, np.ones(2))
spc = L.stochastic_potential(ch, np.array([1.0, 3.0]))
print(f"G_I1_example: J={J_i1.tolist()} (path graphs); strict local minima {[ch.states[z] for z in strict]}; "
      f"zero-resistance recurrent states {[ch.states[z] for z in rec]}; SP_1(x*)={sp1[ch.xs]:.4f}; "
      f"g over weak minima {min(ch.Jv[z] for z in rec if z != ch.xs):.4f}; "
      f"argmin SP_c at c=(1,3): {[ch.states[z] for z in range(ch.S) if spc[z] <= spc.min() + 1e-12]}")
for lam in (5.0, 10.0, 20.0, 40.0):
    pm = L.Chain(J_i1, lam * np.array([1.0, 3.0]), np.ones(2), ["path", "path"], "metropolis").pi()[ch.xs]
    pmm = L.Chain(J_i1, lam * np.array([1.0, 1.0]), np.ones(2), ["path", "path"], "metropolis").pi()[ch.xs]
    print(f"G_I1_mass lambda={lam:g}: pi(x*) mismatched c=(1,3) {pm:.3e}; matched {pmm:.4f}")

# ---------------------------------------------------------------- H. F6 s9 re-parameterized (J_B = 0.1)
J_h = np.array([[0.0, 10.0], [1.0, 0.1]])
A, B = (0, 0), (1, 1)
slopes = []
for rule in RULES:
    for lam in (5.0, 10.0, 20.0, 40.0):
        for u in ((1.0, 1.0), (1.0, 50.0), (30.0, 1.0)):
            ch = L.Chain(J_h, lam * np.array([1.0, 3.0]), np.array(u), ["path", "path"], rule)
            p = ch.pi()
            slopes.append(np.log(p[ch.idx[B]] / p[ch.idx[A]]) / lam)
print(f"H_s9_reparam: J={J_h.tolist()}, c=(1,3), 3 rules x lambda 5,10,20,40 x clocks (1,1),(1,50),(30,1): "
      f"(1/lambda) log(pi_B/pi_A) in [{min(slopes):.4f}, {max(slopes):.4f}]")
ms = []
for rule in RULES:
    for lam in (5.0, 10.0, 20.0, 40.0):
        p = L.Chain(J_h, lam * np.ones(2), np.ones(2), ["path", "path"], rule).pi()
        ms.append(np.log(p[3] / p[0]) / lam)
print(f"H_s9_matched: c=(1,1): (1/lambda) log(pi_B/pi_A) in [{min(ms):.4f}, {max(ms):.4f}]")
check("H_resistances", abs(min(1 * 1.0, 3 * 10.0) - 1.0) == 0 and abs(min(3 * 0.9, 1 * 9.9) - 2.7) < 1e-12,
      "R(A->B) = min(c1*1, c2*10) = 1, R(B->A) = min(c2*0.9, c1*9.9) = 2.7, difference 1.7")
tv = []
for rule in RULES:
    for lam in (5.0, 10.0, 20.0, 40.0):
        ps = [L.Chain(J_h, lam * np.array([1.0, 3.0]), np.array(u), ["path", "path"], rule).pi()
              for u in ((1.0, 1.0), (1.0, 100.0), (100.0, 1.0))]
        tv.append(max(0.5 * np.abs(ps[0] - q).sum() for q in ps))
check("H_s9_finite_lambda_clocks", max(tv) < 1e-15, "TV between clocks (1,1), (1,100), (100,1) below 1e-15 at "
      "every rule and lambda: on this landscape the finite-lambda masses are clock-free too")
rng = np.random.default_rng(5)
tvg = []
for _ in range(200):
    J = rng.uniform(0, 2, (2, 2))
    g = rng.uniform(0.5, 5, 2)
    ps = [L.Chain(J, g, np.array(u), ["path", "path"], "metropolis").pi() for u in ((1.0, 1.0), (1.0, 50.0), (30.0, 1.0))]
    tvg.append(max(0.5 * np.abs(ps[0] - q).sum() for q in ps))
print(f"H_generic_2x2_clocks: 200 random 2x2 landscapes, mismatched strengths: TV between clock settings above 1e-6 "
      f"in {sum(t > 1e-6 for t in tvg)}, largest {max(tvg):.4f}")


# ---------------------------------------------------------------- I. the family [[0,H],[h,eps]] (M2 tightness)
def fam(h, H, eps, c1, c2):
    rab = min(c1 * h, c2 * H)
    rba = min(c2 * (h - eps), c1 * (H - eps))
    return rab, rba


h = 1.0
eps_g = np.linspace(0.01, 0.99, 50)
H_g = np.geomspace(1.0, 40.0, 100)
rho_g = np.geomspace(1.01, 40.0, 80)
EPS, HH, RHO = np.meshgrid(eps_g, H_g, rho_g, indexing="ij")
keep = HH > EPS
EPS, HH, RHO = EPS[keep], HH[keep], RHO[keep]
sp1 = np.minimum(h - EPS, HH - EPS)
m2_allows = EPS < (RHO - 1) * sp1
res = {}
for orient, (c1, c2) in (("weak_exits_A", (np.ones_like(RHO), RHO)), ("strong_party_1", (RHO, np.ones_like(RHO)))):
    rab = np.minimum(c1 * h, c2 * HH)
    rba = np.minimum(c2 * (h - EPS), c1 * (HH - EPS))
    clear = np.abs(rba - rab) > 1e-9
    bwins = rba > rab
    res[orient] = (rab, rba, clear, bwins)
rab, rba, clear, bwins = res["weak_exits_A"]
sub = HH - EPS >= RHO * (h - EPS)
thr = EPS < h * (1 - 1 / RHO)
agree_sub = int(np.sum((bwins == thr)[sub & clear]))
n_sub = int(np.sum(sub & clear))
outside = (~sub) & clear
loose = int(np.sum(m2_allows & ~bwins & outside))
thr_wrong = int(np.sum((thr & ~bwins) & outside))
m2v = int(np.sum(bwins & ~m2_allows & clear))
_, _, clear2, bwins2 = res["strong_party_1"]
print(f"I_family_grid: h=1, eps in [0.01,0.99] (50), H in [1,40] (100; H >= h, so (1,0) is the low corner), c2/c1 in [1.01,40] (80); "
      f"{int(np.sum(clear))} points with R(A->B) != R(B->A)")
check("I_M2_never_violated", m2v == 0 and int(np.sum(bwins2 & ~m2_allows & clear2)) == 0,
      "B wins only where M2 allows it, both orientations")
check("I_subfamily_exact", agree_sub == n_sub, f"on H-eps >= (c2/c1)(h-eps), weak party exits A: B wins iff "
      f"eps < h(1-c1/c2) at {agree_sub} of {n_sub} points")
print(f"I_outside_subfamily: {int(np.sum(outside))} points; M2 (and h(1-c1/c2)) allow B but A wins at {loose} "
      f"({thr_wrong} of them below h(1-c1/c2))")
print(f"I_other_orientation: strong party makes A's exit: B wins at {int(np.sum(bwins2 & clear2))} of "
      f"{int(np.sum(clear2))} points; M2 allows B at {int(np.sum(m2_allows & clear2))}")

# exact numerics on a sample of grid points, away from resistance ties
rng = np.random.default_rng(6)
idx = np.nonzero(clear & (np.abs(rba - rab) > 0.05) & (np.maximum(rab, rba) < 25))[0]
pick = rng.choice(idx, 200, replace=False)
agree = 0
for k in pick:
    lam = 400.0 / max(rab[k], rba[k]) if max(rab[k], rba[k]) > 1 else 400.0
    lam = min(lam, 60.0 / abs(rba[k] - rab[k]) + 40.0)
    Jf = np.array([[0.0, HH[k]], [h, EPS[k]]])
    p = L.Chain(Jf, lam * np.array([1.0, RHO[k]]), np.ones(2), ["path", "path"], "metropolis").pi()
    agree += (p[3] > p[0]) == bwins[k]
check("I_exact_numerics_sample", agree == 200, f"sign of log(pi_B/pi_A) matches the resistance prediction at "
      f"{agree} of 200 sampled grid points (Metropolis, large lambda)")

# the counterexample to the stated threshold (hostile review, case 267)
h7, H7, e7, r7 = 1.9711024904320666, 2.9818689688057387, 1.0252672713721607, 6.537175708347122
rab7, rba7 = fam(h7, H7, e7, 1.0, r7)
print(f"I_case267: h={h7:.4f}, H={H7:.4f}, eps={e7:.4f}, c=(1,{r7:.3f}); h(1-c1/c2)={h7 * (1 - 1 / r7):.3f}; "
      f"M2 bound {(r7 - 1) * (h7 - e7):.3f}; H-eps={H7 - e7:.3f} < (c2/c1)(h-eps)={r7 * (h7 - e7):.3f}; "
      f"R(B->A)-R(A->B)={rba7 - rab7:.4f}")
for lam in (10.0, 40.0, 160.0):
    p = L.Chain(np.array([[0.0, H7], [h7, e7]]), lam * np.array([1.0, r7]), np.ones(2), ["path", "path"], "metropolis").pi()
    print(f"I_case267_exact lambda={lam:g}: (1/lambda) log(pi_B/pi_A) = {np.log(p[3] / p[0]) / lam:.4f}")

# ---------------------------------------------------------------- J. I2: worst-case TV under bounded tree weights
rng = np.random.default_rng(7)
viol = 0
for _ in range(2000):
    S = int(rng.integers(2, 12))
    a = float(rng.uniform(0.01, 4))
    w0 = rng.dirichlet(np.ones(S))
    w1 = w0 * np.exp(rng.uniform(-a, a, S))
    viol += 0.5 * np.abs(w1 / w1.sum() - w0).sum() > np.tanh(a / 2) + 1e-12
check("J_I2_tanh", viol == 0, "TV(pi_1, pi_0) <= tanh(a/2) when W_1/W_0 lies in [e^-a, e^a], 2000 draws")

print(f"FAILS {len(FAILS)}")
sys.exit(1 if FAILS else 0)
