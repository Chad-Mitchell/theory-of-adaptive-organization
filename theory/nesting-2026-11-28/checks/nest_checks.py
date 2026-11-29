#!/usr/bin/env python3
"""Numerical checks for theory/nesting-2026-11-28/NESTING.md. Scores the predictions P1-P9 of PREREG.md.

Run:   nice -n 19 python3 theory/nesting-2026-11-28/checks/nest_checks.py > nest_checks.out
Toy:   NEST_TOY=1 python3 ... (small counts, same code path; used by toy_smoke.py)

Each prediction prints one line `PRED <id> HIT|MISS value=... threshold=...`. A MISS is a result, not a failure of the
script: the exit code is 0 unless an exception is raised. Seeds are fixed, so the output is reproducible.
"""
from __future__ import annotations

import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import math  # noqa: E402

import numpy as np  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nest_lib as L  # noqa: E402

TOY = os.environ.get("NEST_TOY") == "1"
N1 = 12 if TOY else 300      # random hierarchies / fold draws
N6 = 400 if TOY else 10000   # random linear games
N7 = 20 if TOY else 300      # LQ draws for P7
TALLY = {"HIT": 0, "MISS": 0}


def pred(pid, ok, **kv):
    TALLY["HIT" if ok else "MISS"] += 1
    body = " ".join(f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in kv.items())
    print(f"PRED {pid} {'HIT' if ok else 'MISS'} {body}")


def info(name, **kv):
    body = " ".join(f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in kv.items())
    print(f"INFO {name} {body}")


# ---------------------------------------------------------------- two-level object used by P3-P5
def two_level(rng, du=3, dy=(3, 3), scale=1.0):
    """Parent u (one player), team y1,y2. Phi(u,y) = F0(u) + FT(y;u). Parent cost w0 Phi, member j cost wj FT(y;u)."""
    shape = (du,) + tuple(dy)
    F0 = rng.normal(size=du)[:, None, None] * scale
    FT = rng.normal(size=shape) * scale
    Phi = F0 + FT
    om = list(rng.uniform(0.5, 2.0, size=3))
    Js = [om[0] * Phi, om[1] * FT, om[2] * FT]
    return Phi, FT, Js, om


# ================================================================ P1
def section_p1():
    rng = np.random.default_rng(1101)
    worst_c, worst_p, worst_mm = 0.0, 0.0, 0.0
    for t in range(N1):
        n = int(rng.integers(3, 7))
        dims, Js, om, Groot, parent, G = L.random_topdown_hierarchy(rng, n)
        worst_c = max(worst_c, L.wcycle_residual(Js, om))
        worst_p = max(worst_p, L.potential_residual(Js, om, Groot))
        # N2 mismatch identity on every parent-child pair: D(beta_v J_v) - D(beta_w J_w) = (b_v w_v - b_w w_w) D G_w
        beta = rng.uniform(0.5, 3.0, size=n)
        for w in range(1, n):
            v = parent[w]
            dv = L.mixed_diff_base(beta[v] * Js[v], v, w)
            dw = L.mixed_diff_base(beta[w] * Js[w], v, w)
            pred_res = (beta[v] * om[v] - beta[w] * om[w]) * L.mixed_diff_base(G[w], v, w)
            worst_mm = max(worst_mm, float(np.max(np.abs((dv - dw) - pred_res))))
    pred("P1", worst_c < 1e-12 and worst_p < 1e-12, hierarchies=N1, max_cycle_residual=worst_c,
         max_potential_residual=worst_p, threshold=1e-12)
    info("N2_mismatch_identity", max_abs_diff=worst_mm)


# ================================================================ P2
def section_p2():
    rng = np.random.default_rng(1102)
    nu, ny = 2, 2
    du, dyy = (3, 3), (3, 3)
    shape = du + dyy
    res_a, res_b, res_c_pot, res_c_nopot = [], [], [], []
    deg_pot = 0
    for t in range(N1):
        Phi = rng.normal(size=shape)
        om = list(rng.uniform(0.4, 2.5, size=nu))
        # (a) h_p depends on u_{-p} only
        h1 = rng.normal(size=(1, 3, 1, 1)) * np.ones(shape)       # function of u2
        h2 = rng.normal(size=(3, 1, 1, 1)) * np.ones(shape)       # function of u1
        folded, Phistar, ystar = L.folded_game(Phi, [h1, h2], om, nu, ny, du, dyy)
        res_a.append(L.wcycle_residual(folded, om))
        # (b) h_p depends on (u_{-p}, y)
        hb1 = rng.normal(size=(1, 3, 3, 3)) * np.ones(shape)
        hb2 = rng.normal(size=(3, 1, 3, 3)) * np.ones(shape)
        folded_b, _, _ = L.folded_game(Phi, [hb1, hb2], om, nu, ny, du, dyy)
        res_b.append(L.wcycle_residual(folded_b, om))
        # (c) refinement: h_p = w_p d(y) + k_p(u_{-p}), one common d
        d = rng.normal(size=(1, 1, 3, 3)) * np.ones(shape)
        hc1 = om[0] * d + rng.normal(size=(1, 3, 1, 1)) * np.ones(shape)
        hc2 = om[1] * d + rng.normal(size=(3, 1, 1, 1)) * np.ones(shape)
        folded_c, Phistar_c, ystar_c = L.folded_game(Phi, [hc1, hc2], om, nu, ny, du, dyy)
        dflat = d[0, 0].reshape(9)
        dstar = dflat[ystar_c]
        res_c_pot.append(L.potential_residual(folded_c, om, Phistar_c + dstar))
        res_c_nopot.append(L.potential_residual(folded_c, om, Phistar_c))
        # (d) degenerate: the team does not see u, y* is constant; arbitrary y-dependence of h_p keeps a potential
        A = rng.normal(size=du + (1, 1)) * np.ones(shape)
        B = rng.normal(size=(1, 1) + dyy) * np.ones(shape)
        folded_d, _, _ = L.folded_game(A + B, [hb1, hb2], om, nu, ny, du, dyy)
        deg_pot += int(L.wcycle_residual(folded_d, om) < 1e-12)
    ra, rb = np.array(res_a), np.array(res_b)
    pred("P2a", bool(np.all(ra < 1e-12)), draws=N1, max_residual=float(ra.max()), threshold=1e-12)
    frac_b = float(np.mean(rb > 1e-6))
    pred("P2b", frac_b >= 0.9, draws=N1, fraction_above_1em6=frac_b, threshold=0.9)
    info("P2c_common_team_term", max_residual_vs_Phistar_plus_d=float(max(res_c_pot)),
         fraction_not_potential_for_Phistar=float(np.mean(np.array(res_c_nopot) > 1e-6)))
    info("P2d_team_blind_to_u", fraction_potential=deg_pot / N1)


# ================================================================ P3 and P4 (discrete chains)
def section_p3_p4():
    rng = np.random.default_rng(1103)
    gamma = 3.0
    worst_pi, worst_db, worst_marg, worst_avg = 0.0, 0.0, 0.0, 0.0
    ratios = [1.0, 20.0, 1000.0]
    for t in range(3 if TOY else 6):
        Phi, FT, Js, om = two_level(rng)
        betas = [gamma / o for o in om]
        PiB = L.boltzmann(Phi, gamma)
        # free energy fold of the team, parent marginal
        PhiF = -np.log(np.exp(-gamma * Phi).sum(axis=(1, 2))) / gamma
        margB = L.boltzmann(PhiF, gamma)
        for r in ratios:
            Q, shape = L.build_chain(Js, betas, [1.0, r, r])
            pi = L.stationary(Q)
            worst_pi = max(worst_pi, L.tv(pi, PiB.ravel()))
            worst_db = max(worst_db, L.detailed_balance_residual(Q, PiB.ravel()))
            worst_marg = max(worst_marg, L.tv(pi.reshape(shape).sum(axis=(1, 2)), margB))
        # averaged parent chain: rates averaged over the team's conditional Boltzmann law
        cond = np.exp(-gamma * (Phi - Phi.min())); cond = cond / cond.sum(axis=(1, 2), keepdims=True)
        du = Phi.shape[0]
        qbar = np.zeros((du, du))
        for s in range(du):
            for u2 in range(du):
                if s == u2:
                    continue
                dJ = Js[0][u2] - Js[0][s]                      # over (y1,y2) at fixed y
                rate = np.minimum(1.0, np.exp(-betas[0] * dJ))
                qbar[s, u2] = float((cond[s] * rate).sum())
        M = margB[:, None] * qbar
        worst_avg = max(worst_avg, float(np.max(np.abs(M - M.T))))
    # three levels (chain root - middle - leaf, plus a second leaf), matched strengths, three clock settings
    rngd = np.random.default_rng(11033)
    worst_deep = 0.0
    for t in range(2 if TOY else 5):
        dims_, Js_, om_, Gr_, par_, G_ = L.random_topdown_hierarchy(rngd, 4, parent=[-1, 0, 1, 1])
        Pi_ = L.boltzmann(Gr_, gamma)
        for clocks in ([1, 1, 1, 1], [1, 20, 400, 400], [400, 20, 1, 1]):
            Q_, sh_ = L.build_chain(Js_, [gamma / o for o in om_], clocks)
            worst_deep = max(worst_deep, L.tv(L.stationary(Q_), Pi_.ravel()))
    pred("P3_three_levels", worst_deep < 1e-10, max_tv_to_boltzmann=worst_deep, threshold=1e-10)
    pred("P3_identity", worst_marg < 1e-10, max_tv_marginal_vs_free_energy=worst_marg, threshold=1e-10)
    pred("P4", worst_db < 1e-12 and worst_avg < 1e-12, ratios="1,20,1000", max_detailed_balance=worst_db,
         max_averaged_chain_detailed_balance=worst_avg, max_tv_to_boltzmann=worst_pi, threshold=1e-12)
    # TV slope: parent lattice u, team lattice y, Phi = u^2/2 + k(u)(y - 0.7u)^2/2, k(u) = 1 + 0.5 tanh(u)
    nu_pts, ny_pts = (61, 121) if TOY else (241, 481)
    u = np.linspace(-3, 3, nu_pts)
    y = np.linspace(-6, 6, ny_pts)
    k = 1.0 + 0.5 * np.tanh(u)
    Phi = 0.5 * u[:, None] ** 2 + 0.5 * k[:, None] * (y[None, :] - 0.7 * u[:, None]) ** 2
    gs = [8.0, 16.0, 32.0, 64.0]
    tvs = []
    for g in gs:
        m = np.exp(-g * (Phi - Phi.min())).sum(axis=1)
        m = m / m.sum()
        ps = np.exp(-g * 0.5 * u ** 2)
        ps = ps / ps.sum()
        tvs.append(L.tv(m, ps))
    slope = float(np.polyfit(np.log(gs), np.log(tvs), 1)[0])
    pred("P3_slope", -1.3 <= slope <= -0.7, slope=slope, band="[-1.3,-0.7]")
    info("P3_tv_values", **{f"gamma{int(g)}": t for g, t in zip(gs, tvs)})
    # LQ: Schur complement identity for the potential case
    rng = np.random.default_rng(11031)
    worst_lq, worst_split = 0.0, 0.0
    for t in range(N1):
        nu, ny = [(1, 2), (2, 2), (2, 3)][t % 3]
        n = nu + ny
        S = L.random_spd(rng, n)
        V = np.diag(rng.uniform(0.1, 10.0, size=n))
        Sig = L.lyap_cov(S, V)
        Sch = L.schur_u(S, nu)
        worst_lq = max(worst_lq, float(np.max(np.abs(Sig[:nu, :nu] - np.linalg.inv(Sch))) / np.max(np.abs(Sig[:nu, :nu]))))
        # level split of the potential excess: E[Phi] = d/2 = d_P/2 + d_T/2 (gamma = 1)
        worst_split = max(worst_split, abs(0.5 * np.trace(S @ Sig) - n / 2))
    pred("P3_LQ", worst_lq < 1e-12, draws=N1, max_rel_diff=worst_lq, threshold=1e-12)
    info("P3_LQ_excess", max_abs_dev_from_d_over_2=worst_split)


# ================================================================ P5
def section_p5():
    rng = np.random.default_rng(1105)
    gamma = 3.0
    Phi, FT, Js, om = two_level(rng, scale=1.0)
    matched = [gamma / o for o in om]
    mism = [matched[0], 3.0 * matched[1], 3.0 * matched[2]]
    Qs = {}
    for r in (1.0, 20.0):
        Q, shape = L.build_chain(Js, mism, [1.0, r, r])
        Qs[r] = L.stationary(Q)
    tvr = L.tv(Qs[1.0], Qs[20.0])
    pred("P5_clock_dependence", tvr > 1e-3, tv_between_clock_1_and_20=tvr, threshold=1e-3)
    # cycle-sum identity on the parent-member pairs
    worst = 0.0
    for j in (1, 2):
        dv = L.mixed_diff_base(mism[0] * Js[0], 0, j)
        dw = L.mixed_diff_base(mism[j] * Js[j], 0, j)
        pr = (mism[0] * om[0] - mism[j] * om[j]) * L.mixed_diff_base(FT, 0, j)
        worst = max(worst, float(np.max(np.abs((dv - dw) - pr))))
    pred("P5_cycle_identity", worst < 1e-12, max_abs_diff=worst, threshold=1e-12)
    Q, shape = L.build_chain(Js, mism, [1.0, 1.0, 1.0])
    info("P5_reversibility", detailed_balance_vs_boltzmann_pi=L.detailed_balance_residual(Q, Qs[1.0]))
    # same chain, matched strengths: clock independence
    tvm = []
    for r in (1.0, 20.0):
        Q, shape = L.build_chain(Js, matched, [1.0, r, r])
        tvm.append(L.stationary(Q))
    info("P5_matched_control", tv_between_clock_1_and_20=L.tv(tvm[0], tvm[1]))
    # median over draws for context
    vals = []
    for t in range(5 if TOY else 30):
        Phi_, FT_, Js_, om_ = two_level(rng)
        mt = [gamma / o for o in om_]
        mm = [mt[0], 3 * mt[1], 3 * mt[2]]
        p1 = L.stationary(L.build_chain(Js_, mm, [1.0, 1.0, 1.0])[0])
        p2 = L.stationary(L.build_chain(Js_, mm, [1.0, 20.0, 20.0])[0])
        vals.append(L.tv(p1, p2))
    info("P5_context_draws", median_tv=float(np.median(vals)), min_tv=float(np.min(vals)))


# ================================================================ P6 and P8
def section_p6_p8():
    rng = np.random.default_rng(1106)
    viol = 0
    worst_gap = -1e9
    for t in range(N6):
        nu, ny = [(1, 2), (2, 2), (2, 3), (3, 2)][t % 4]
        n = nu + ny
        S = L.random_spd(rng, n, shift=0.2)
        A = L.random_antisym(rng, n, scale=rng.uniform(0.2, 3.0))
        K = S + A
        m = L.min_eig_sym(K)
        Kt = L.schur_u(K, nu)
        gap = m - L.min_eig_sym(Kt)
        worst_gap = max(worst_gap, gap)
        if gap > 1e-9:
            viol += 1
    rngn = np.random.default_rng(11065)
    wn = max(L.fold_nonlinear_check(rngn, *[(1, 2), (2, 2), (2, 3)][t % 3], npairs=20 if TOY else 60) for t in range(6 if TOY else 40))
    pred("P6c_nonlinear_fold", wn < 1e-8, max_shortfall=float(wn), tolerance=1e-8)
    pred("P6a", viol == 0, draws=N6, violations=viol, max_modulus_loss=worst_gap, tolerance=1e-9)
    # converse: levels monotone, whole not
    cand, bad = 0, 0
    rng2 = np.random.default_rng(11061)
    for t in range(N6):
        nu, ny = [(1, 2), (2, 2), (2, 3), (3, 2)][t % 4]
        n = nu + ny
        K = rng2.normal(size=(n, n)) + rng2.uniform(0.5, 3.0) * np.eye(n)
        if L.min_eig_sym(K[nu:, nu:]) <= 0:
            continue
        Kt = L.schur_u(K, nu)
        if L.min_eig_sym(Kt) <= 0:
            continue
        cand += 1
        if L.min_eig_sym(K) <= 0:
            bad += 1
    frac = bad / cand if cand else 0.0
    pred("P6b", cand > 0 and frac >= 0.005, candidates=cand, whole_not_monotone=bad, fraction=frac, threshold=0.005)
    # extra: levels strongly monotone and still unstable at some speed ratio (three players, parent 1, team 2)
    rng3 = np.random.default_rng(11062)
    found = 0
    tried = 0
    for t in range(N6 // 4):
        K = rng3.normal(size=(3, 3)) + rng3.uniform(0.5, 3.0) * np.eye(3)
        if L.min_eig_sym(K[1:, 1:]) <= 0 or L.min_eig_sym(K[:1, :1]) <= 0 or L.min_eig_sym(L.schur_u(K, 1)) <= 0:
            continue
        tried += 1
        if L.min_eig_sym(K) > 0:
            continue
        worst = max(np.max(np.linalg.eigvals(-np.diag([1.0, r, r]) @ K).real) for r in np.logspace(-3, 3, 61))
        found += int(worst > 1e-9)
    info("EXTRA_levels_monotone_whole_unstable_for_some_speed", candidates=tried, unstable=found)
    # P8: the F2 hierarchy, c = 3
    c = 3.0
    band = L.f2_band(c)
    ratios = [0.01, 0.1, 1.0, 10.0, 30.0, 100.0]
    stab = [L.f2_stable(c, r) < 0 for r in ratios]
    info("P8_stable_flags", **{f"rho{r}": int(s) for r, s in zip(ratios, stab)})
    # numerical thresholds by bisection on the sign of the max real part
    def edge(lo, hi):
        flo = L.f2_stable(c, lo) < 0
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            if (L.f2_stable(c, mid) < 0) == flo:
                lo = mid
            else:
                hi = mid
        return math.sqrt(lo * hi)
    up = edge(1.0, 1e4)
    lo_ = edge(1e-4, 1.0)
    info("P8_thresholds", analytic_lo=band[0], analytic_hi=band[1], numeric_lo=lo_, numeric_hi=up)
    # whole stable at equal speed? reduced parent operator and team stability
    K = L.f2_hierarchy_K(c)
    Kt = L.schur_u(K, 1)[0, 0]
    team_stable = all(np.max(np.linalg.eigvals(-np.diag([a, b]) @ K[1:, 1:]).real) < 0
                      for a in (0.1, 1.0, 10.0) for b in (0.1, 1.0, 10.0))
    info("P8_levels", reduced_parent_modulus=float(Kt), team_stable_all_speeds=int(team_stable),
         team_block_monotone=int(L.min_eig_sym(K[1:, 1:]) > 0))
    ok_up = (not stab[2]) and stab[4] and stab[5] and abs(up - band[1]) < 1e-6 * band[1]
    pred("P8", ok_up and Kt > 0 and team_stable, equal_speed_stable=int(stab[2]), stable_at_30_and_100=int(stab[4] and stab[5]),
         upper_threshold=up)
    below = [not s for s in stab[:2]]
    info("P8_refinement_lower_edge", unstable_at_rho_0p01=int(below[0]), unstable_at_rho_0p1=int(below[1]),
         lower_threshold=lo_, product_of_thresholds=lo_ * up)


# ================================================================ P7
def section_p7():
    rng = np.random.default_rng(1107)
    dev, spd, tr_dev = [], [], []
    for t in range(N7):
        nu, ny = 1, 3
        n = nu + ny
        S = L.random_spd(rng, n)
        A = np.zeros((n, n))
        A[nu:, nu:] = L.random_antisym(rng, ny, scale=rng.uniform(0.5, 3.0))
        K = S + A
        V1 = np.diag(rng.uniform(0.2, 5.0, size=n))
        V2 = np.diag(rng.uniform(0.2, 5.0, size=n))
        S1 = L.lyap_cov(K, V1)
        S2 = L.lyap_cov(K, V2)
        tr_dev.append(abs(np.trace(S @ S1) - n) / n)
        tgt = np.linalg.inv(L.schur_u(S, nu))
        dev.append(float(np.max(np.abs(S1[:nu, :nu] - tgt)) / np.max(np.abs(tgt))))
        spd.append(float(np.max(np.abs(S1[:nu, :nu] - S2[:nu, :nu])) / np.max(np.abs(S1[:nu, :nu]))))
    dev, spd = np.array(dev), np.array(spd)
    frac = float(np.mean(dev > 1e-3))
    pred("P7", frac >= 0.9 and max(tr_dev) < 1e-10, draws=N7, fraction_marginal_not_boltzmann=frac,
         max_trace_dev=float(max(tr_dev)), threshold=0.9)
    info("P7_speed_dependence", fraction_above_1em3=float(np.mean(spd > 1e-3)), median_dev=float(np.median(dev)))


# ================================================================ P9
def section_p9():
    wP, wT = 2.0, np.array([1.0, 1.5, 0.5])
    W = wP + wT.sum()
    sP0 = wP / W
    sT0 = wT / wT.sum()
    g0, x0 = L.nested_shares_gap(wP, wT, sP0, sT0)
    out = {}
    for kappa in (0.5, 0.9, 0.95, 1.05, 1.1, 2.0):
        sP = min(kappa * sP0, 0.999)
        out[kappa], _ = L.nested_shares_gap(wP, wT, sP, sT0)
    # inner-level mismatch: shift the team's split
    gi, _ = L.nested_shares_gap(wP, wT, sP0, np.array([0.4, 0.3, 0.3]))
    r_up = out[1.1] / out[1.05]
    r_dn = out[0.9] / out[0.95]
    ok = abs(g0) < 1e-12 and out[2.0] > 0 and out[0.5] > 0 and 3.2 <= r_up <= 4.8
    pred("P9", ok, gap_aligned=float(g0), gap_2x=float(out[2.0]), gap_half=float(out[0.5]), ratio_1p1_over_1p05=float(r_up),
         band="[3.2,4.8]")
    info("P9_context", ratio_0p9_over_0p95=float(r_dn), gap_inner_level_mismatch=float(gi))
    rng = np.random.default_rng(1109)
    info("NS_potential_any_shares", max_abs_residual=L.nested_shares_potential_residual(rng, trials=50 if TOY else 400))


def main():
    print("nest_checks.py " + ("TOY" if TOY else "FULL"))
    section_p1()
    section_p2()
    section_p3_p4()
    section_p5()
    section_p6_p8()
    section_p7()
    section_p9()
    print(f"TALLY HIT {TALLY['HIT']} MISS {TALLY['MISS']}")
    print("DONE")


if __name__ == "__main__":
    main()
