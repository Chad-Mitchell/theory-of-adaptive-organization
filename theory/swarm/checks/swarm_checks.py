#!/usr/bin/env python3
"""Checks for theory/swarm/SWARM_RULE.md (join, stay, leave).

Run from the repo root:
  nice -n 19 python3 theory/swarm/checks/swarm_checks.py

These checks fall into three kinds, labeled in each CHECK line:

- code sanity: algebraic or arithmetic identities (cannot fail unless the
  code disagrees with itself);
- re-test: a proved result in the telegraph class (can fail if the
  optimizer, Phi, or A(s) is wrong);
- worked example: a numerical evaluation of a formula already stated.

They are not evidence about cells, agents or people. Machinery failures
set a nonzero exit code.
"""
from __future__ import annotations

import math
import random
import sys

from scipy.optimize import minimize_scalar

checks_failed = []


def check(name, ok, detail):
    print("CHECK %s %s  %s" % ("PASS" if ok else "FAIL", name, detail))
    if not ok:
        checks_failed.append(name)


# Telegraph signal, symmetric switching rate lam. In drift units u = lam*t the
# chance a reading of age u is wrong is r(u) = (1 - e^{-2u})/2, r_inf = 1/2.
R_INF = 0.5
PHI = 0.25  # integral of (r_inf - r(u)) du = 1/4


def A(s):
    """Average error risk over a read interval of s drift units (CT9's A)."""
    return 0.5 - (1.0 - math.exp(-2.0 * s)) / (4.0 * s)


def part_cost(log_s, lam, share, c, w):
    """Part's cost per unit time: lam*share*c/s + w*A(s) (CT9 with a share)."""
    s = math.exp(log_s)
    return lam * share * c / s + w * A(s)


def best(lam, share, c, w):
    """Best periodic schedule, or stopping (s = inf) if that is cheaper.

    J(s) - w*R_INF = (lam*share*c - w*(1 - exp(-2s))/4)/s, so no finite
    interval beats stopping when pi = 4*lam*share*c/w >= 1 (at pi = 1 every
    finite interval is strictly worse and stopping is the infimum). Decide
    that boundary analytically, not by the bounded search.
    """
    if 4.0 * lam * share * c >= w:
        return math.inf, w * R_INF
    res = minimize_scalar(part_cost, bounds=(-14, 14), method="bounded",
                          args=(lam, share, c, w))
    s, j = math.exp(res.x), res.fun
    if j < w * R_INF:
        return s, j
    return math.inf, w * R_INF


def main():
    # 1. Identity: J_i = w*[lam*c'/s + A(s)] with c' = share*c/w.
    rng = random.Random(20261123)
    worst = 0.0
    for _ in range(2000):
        lam, sh, c, w, s = (rng.uniform(0.01, 3), rng.uniform(0.05, 1),
                            rng.uniform(0.01, 3), rng.uniform(0.1, 5),
                            rng.uniform(0.01, 10))
        lhs = part_cost(math.log(s), lam, sh, c, w)
        rhs = w * (lam * (sh * c / w) / s + A(s))
        worst = max(worst, abs(lhs - rhs) / max(1.0, abs(lhs)))
    check("identity_net_share", worst < 1e-12, "code sanity (algebraic identity); max rel diff %.2e" % worst)

    # 2. Stay iff pi = lam*s*c/(w*Phi) < 1 (CT9 re-tested in the telegraph class).
    mism = 0
    tested = 0
    for _ in range(2000):
        lam, sh, c, w = (10 ** rng.uniform(-2, 0.5), rng.uniform(0.05, 1),
                         10 ** rng.uniform(-2, 0.5), 10 ** rng.uniform(-1, 0.7))
        pi = lam * sh * c / (w * PHI)
        if abs(pi - 1) < 0.02:
            continue  # optimizer tolerance near the boundary
        tested += 1
        stays = math.isfinite(best(lam, sh, c, w)[0])
        mism += stays != (pi < 1)
    check("stay_iff_pi_below_1", mism == 0,
          "re-test; %d mismatches in %d draws away from pi=1" % (mism, tested))

    # 3. One index: the schedule depends on (share, c, w) only via share*c/w.
    trip = [(1, 1, 1), (0.5, 2, 1), (2, 1, 2)]
    ss = [best(0.1, a, b, d)[0] for a, b, d in trip]
    check("one_index", max(ss) - min(ss) < 1e-5,
          "re-test; s* = %s" % ", ".join("%.6f" % x for x in ss))

    # 4. Alignment: the part's schedule equals the whole's (full c, stake W)
    #    at share = w/W; equal shares need not (CT29 alignment clause, one party).
    #    At w=0.2 equal shares give pi = 1 exactly: every finite interval is
    #    strictly worse than stopping, so the part leaves.
    lam, c, W = 0.1, 1.0, 1.0
    s_whole = best(lam, 1.0, c, W)[0]
    ok = True
    rows = []
    for w in (0.2, 0.5, 0.8):
        s_al = best(lam, w / W, c, w)[0]
        s_eq = best(lam, 0.5, c, w)[0]
        eq_txt = "leave (pi=%.2f)" % (4 * lam * 0.5 * c / w) if math.isinf(s_eq) else "%.6f" % s_eq
        rows.append("w=%.1f aligned %.6f equal-share %s" % (w, s_al, eq_txt))
        ok &= abs(s_al - s_whole) < 1e-5
        if abs(w - 0.5) > 1e-9:
            ok &= abs(s_eq - s_whole) > 1e-3
    check("alignment_share_equals_stake_share", ok,
          "re-test; whole s* %.6f; %s" % (s_whole, "; ".join(rows)))

    # 5. Levers multiply: pi0 = 2.04; two 30% cuts and one 51% cut reach pi=1.
    pi0 = 2.04
    two30, one51, two20 = pi0 * 0.7 * 0.7, pi0 * 0.49, pi0 * 0.8 * 0.8
    check("levers_multiply", abs(two30 - 1.0) < 1e-3 and abs(one51 - 1.0) < 1e-3
          and two20 > 1.0,
          "code sanity (arithmetic); two 30%%: %.4f, one 51%%: %.4f, two 20%%: %.4f" % (two30, one51, two20))

    # 6. Churn cliff (Lemma B1): reads per unit time f* = lam/s* rise with lam,
    #    peak, then fall steeply to 0 at lam_c = Phi/(share*c/w) = 0.25 here.
    lams = [0.005, 0.01, 0.02, 0.05, 0.1, 0.15, 0.2, 0.22, 0.24, 0.249, 0.251, 0.3]
    fs = []
    for lam in lams:
        s, _ = best(lam, 1.0, 1.0, 1.0)
        fs.append(0.0 if math.isinf(s) else lam / s)
    for lam, f in zip(lams, fs):
        print("  lam=%-6g reads per unit time f*=%.4f" % (lam, f))
    k = fs.index(max(fs))
    rises = all(fs[i] < fs[i + 1] for i in range(k))
    falls = all(fs[i] >= fs[i + 1] for i in range(k, len(fs) - 1))
    check("churn_cliff", rises and falls and 0 < k < len(fs) - 3
          and fs[-2] == 0.0 and fs[-1] == 0.0 and fs[-3] > 0.0,
          "re-test; peak f*=%.4f at lam=%g; f*=0 for lam>=0.251" % (fs[k], lams[k]))

    # 7. Re-form band (CL19 via FLUID_LAYERS): b*^2/sigma^2 = sqrt(6k/(w sigma^2)).
    worst = 0.0
    for _ in range(200):
        kk, ww, sg2 = rng.uniform(0.01, 10), rng.uniform(0.01, 10), rng.uniform(0.01, 10)
        b = (6 * kk * sg2 / ww) ** 0.25
        worst = max(worst, abs(b * b / sg2 - math.sqrt(6 * kk / (ww * sg2))))
    check("reform_band_lifetime", worst < 1e-12, "code sanity (algebraic identity, not a test of CL19); max abs diff %.2e" % worst)


    # 8. Tampering, derived inside the rule. The whole enforces its own optimal
    #    schedule T_W (full price c, stake W). The part may comply (cost
    #    J_i(T_W)), deviate openly (penalty e), or tamper at cost t + q*P:
    #    - enforcement tamper (signal intact): then its own best, w*g(c'), with
    #      g(c') = min(min_T lam*c'/T + A(T), r_inf);
    #    - channel tamper (signal moved): the part loses the signal's worth, so the
    #      channel test is the corrected one (SWARM_RULE section 4, 9 Dec 2026).
    #    Enforcement tampering pays iff fee < min(D_enf, e); channel-only tampering
    #    iff fee < min(D_ch, e - w(r_inf - g)).
    def sched_cost(T, lam, share, c, w):
        return lam * share * c / T + w * A(T)

    lam, c, W = 0.1, 1.0, 1.0
    T_W = best(lam, 1.0, c, W)[0]
    rows = []
    ok_aligned = True
    ok_order = True
    ok_pos = True
    for w in (0.2, 0.5, 0.8):
        for share in (w / W, 0.5 * w / W, 1.5 * w / W, 2.0 * w / W, 3.0 * w / W):
            comply = sched_cost(T_W, lam, share, c, w)
            s_own, j_own = best(lam, share, c, w)
            d_enf = comply - j_own
            d_ch = comply - w * R_INF
            sig_val = w * R_INF - j_own  # what the signal is worth to the part
            ok_order &= abs((d_enf - d_ch) - sig_val) < 1e-12 and d_ch <= d_enf + 1e-15
            if abs(share - w / W) < 1e-12:
                ok_aligned &= abs(d_enf) < 1e-9
            else:
                ok_pos &= d_enf > 1e-6
            pi_i = lam * share * c / (w * PHI)
            rows.append("w=%.1f s/(w/W)=%.1f pi_i=%.2f D_enf=%.5f D_ch=%.5f" % (
                w, share * W / w, pi_i, d_enf, d_ch))
    for r in rows:
        print("  " + r)
    check("tamper_gain_zero_iff_aligned", ok_aligned and ok_pos,
          "re-test, no collateral, pi_W=0.4; D_enf = 0 at s = w/W and > 0 at 0.5x, 1.5x, 2x, 3x")
    check("channel_tamper_costs_signal_value", ok_order,
          "code sanity (identity given the two option costs); D_enf - D_ch = w*(r_inf - g)")

    # 9. Redundancy: N independent checks must all be moved; each costs t and
    #    each detects with chance q. Deterred iff D < N*t + (1-(1-q)^N)*P.
    w, share = 0.5, 3.0 * 0.5 / W
    D = sched_cost(T_W, lam, share, c, w) - best(lam, share, c, w)[1]
    t, q, P = 0.005, 0.1, 0.2
    deter = [N * t + (1 - (1 - q) ** N) * P for N in range(1, 11)]
    n_star = next((N for N, x in enumerate(deter, 1) if x > D), None)
    mono = all(deter[i] < deter[i + 1] for i in range(len(deter) - 1))
    check("redundancy_deterrence", mono and n_star is not None and deter[0] < D,
          "worked example; D=%.5f; deterrence N=1..10: %s; first N that deters: %s" % (
              D, ", ".join("%.4f" % x for x in deter), n_star))


    # 10. Collateral and the ruin cap (corrected 9 Dec 2026, derivation-map
    #     audit rows N19 and S06). The part's tamper gain is measured against
    #     its own best open schedule on its own information, g_i, which may be
    #     any interval (a very long one included), or leaving:
    #     D_enf = J_i(T_enf) - w*g_i (SWARM_RULE.md section 4, "The minimum").
    #     With full proportional ledgers (s = w/W and every leave or risk
    #     charge shared at w/W) the part's costs are (w/W) times the whole's,
    #     so D_enf = 0 exactly when T_enf is the whole's optimum over the same
    #     options. A designated schedule that is not the whole's optimum
    #     leaves D_enf > 0 whatever is shared.
    def J_W(T, lam, c, W):
        return lam * c / T + W * A(T)

    def own_best(lam, share, c, w, leave_cost):
        res = minimize_scalar(part_cost, bounds=(-14, 14), method="bounded",
                              args=(lam, share, c, w))
        return min(res.fun, leave_cost)

    w = 0.5
    W = 1.0
    c = 1.0
    share = w / W

    # 10a. pi_W = 1.6 > 1, designated T = 1. J_W falls with T toward W*r_inf
    #      and has no finite minimum, so T = 1 is not the whole's optimum.
    #      Collateral C is charged on leaving only. Long intervals avoid it,
    #      so sharing C does not remove the gain at T = 1. The gain 0.09192
    #      is a supremum (approached as T grows), not attained.
    lam_hi, T_enf = 0.4, 1.0
    JW_a = J_W(T_enf, lam_hi, c, W)
    C_a = JW_a - W * R_INF + 0.05
    Ji_a = sched_cost(T_enf, lam_hi, share, c, w)
    D_unshared_C = Ji_a - own_best(lam_hi, share, c, w, w * R_INF)
    D_shared_C = Ji_a - own_best(lam_hi, share, c, w, w * R_INF + share * C_a)
    decreasing = J_W(2.0, lam_hi, c, W) < JW_a and J_W(100.0, lam_hi, c, W) < J_W(2.0, lam_hi, c, W)
    print("  10a designated T=1 at pi_W=1.6 (not the whole's optimum): D_enf=%.5f unshared C, %.5f shared C=%.5f"
          % (D_unshared_C, D_shared_C, C_a))
    check("designated_schedule_gain_survives_shared_collateral",
          decreasing and D_unshared_C > 0.05 and D_shared_C > 0.05 and abs(D_shared_C - D_unshared_C) < 1e-6,
          "re-test; T=1 is not optimal for the whole (J_W falls with T); D_enf=%.5f with C shared" % D_shared_C)

    # 10a'. Same parameters on the menu {T=1, leave} for whole and part. Then
    #       T = 1 is the whole's attained optimum (J_W(1) <= W*r_inf + C), the
    #       unshared gain is attained, and sharing C at w/W removes it.
    D_menu_unshared = Ji_a - min(Ji_a, w * R_INF)
    D_menu_shared = Ji_a - min(Ji_a, w * R_INF + share * C_a)
    print("  10a' menu {T=1, leave}: whole J_W(1)=%.5f <= leave %.5f; D_enf=%.5f unshared C, %.5f shared C"
          % (JW_a, W * R_INF + C_a, D_menu_unshared, D_menu_shared))
    check("collateral_example_on_finite_menu",
          JW_a <= W * R_INF + C_a and abs(D_menu_unshared - 0.09192) < 1e-4 and D_menu_shared == 0.0,
          "re-test; on {T=1, leave} T=1 is the whole's optimum; D_enf=%.5f unshared, %.5f shared"
          % (D_menu_unshared, D_menu_shared))

    # 10b. Full proportional ledgers at the whole's optimum: pi_W = 0.4 with
    #      collateral C on leaving, shared at w/W. The part's best schedule is
    #      the whole's, so D_enf = 0 (check 8's case with C added).
    lam_lo = 0.1
    T_W0 = best(lam_lo, 1.0, c, W)[0]
    C_b = 0.1
    D_prop = sched_cost(T_W0, lam_lo, share, c, w) - own_best(lam_lo, share, c, w, w * R_INF + share * C_b)
    check("proportional_ledgers_zero_gain_at_whole_optimum", abs(D_prop) < 1e-9,
          "re-test; T_W=%.6f, D_enf=%.2e" % (T_W0, D_prop))

    # 10c. Ruin cap at pi_W = 0.4: only T <= 0.1 meets the cap, so the whole
    #      enforces T_cap = 0.1. Ruin rows r(T) = 1 for T > 0.1, 0 otherwise.
    #      Unshared cap: the part's own best is its interior optimum, so
    #      D_enf = J_i(0.1) - w*g_i. Theorem P-eps (CORE.md:124-128) gives
    #      the cap's supporting price lam* = J_W(0.1) - min_T J_W(T) per unit
    #      of risk; charged at w/W on every plan's risk row it leaves the part
    #      tied between T_cap and its old optimum (D_enf = 0, a weak tie).
    #      The indifference price mu = J_W(0.1) - W*r_inf used before this
    #      correction is too low: the part then prefers its own schedule.
    T_cap = 0.1
    JW_c = J_W(T_cap, lam_lo, c, W)
    Ji_c = sched_cost(T_cap, lam_lo, share, c, w)
    g_own = own_best(lam_lo, share, c, w, w * R_INF)
    D_unshared_cap = Ji_c - g_own
    lam_star = JW_c - best(lam_lo, 1.0, c, W)[1]
    mu_old = JW_c - W * R_INF
    # Gains are against the part's best option, complying included, so a
    # gain is never negative.
    def gain(price):
        return Ji_c - min(Ji_c, g_own + share * price, w * R_INF + share * price)
    D_old = gain(mu_old)
    D_star = gain(lam_star)
    D_above = gain(1.0)
    D_below = gain(lam_star - 0.01)
    print("  10c cap forcing T=0.1 at pi_W=0.4: D_enf=%.5f unshared; %.5f at mu=%.5f; %.2e at P-eps price %.5f"
          % (D_unshared_cap, D_old, mu_old, D_star, lam_star))
    check("unshared_ruin_cap_D_positive", D_unshared_cap > 0.3,
          "re-test; unshared cap forcing T=0.1; D_enf=%.5f at s=w/W, own schedule allowed" % D_unshared_cap)
    check("indifference_price_too_low", D_old > 0.05,
          "re-test; sharing mu=%.5f leaves D_enf=%.5f > 0" % (mu_old, D_old))
    check("supporting_price_ties", abs(D_star) < 1e-9,
          "re-test; sharing the cap's supporting price %.5f per unit of risk gives D_enf=%.2e (a tie)" % (lam_star, D_star))
    check("supporting_price_is_least",
          D_above == 0.0 and D_below > 0.0,
          "re-test; 0.67307 is the least supporting price: D_enf=%.1f at price 1.0, %.5f at %.5f"
          % (D_above, D_below, lam_star - 0.01))

    if checks_failed:
        print("FAILS %d: %s" % (len(checks_failed), ", ".join(checks_failed)))
        sys.exit(1)
    print("FAILS 0")
    print("ALL SWARM CHECKS PASS")


if __name__ == "__main__":
    main()
