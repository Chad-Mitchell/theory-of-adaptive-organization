#!/usr/bin/env python3
"""Checks added AFTER the first lock and after the full run of nest_checks.py (disclosed in DEVIATIONS.md, D4).
They support claims written in NESTING.md that no locked prediction covers. They are CONSISTENCY_CHECK only: each is
an identity or a closed form of the derivation, and none was preregistered. Output lines `CHECK <id> OK|FAIL ...`.

Run:  nice -n 19 python3 theory/nesting-2026-11-28/checks/post_lock_checks.py > post_lock_checks.out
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

FAILS = 0


def check(cid, ok, **kv):
    global FAILS
    if not ok:
        FAILS += 1
    body = " ".join(f"{k}={v:.6g}" if isinstance(v, float) else f"{k}={v}" for k, v in kv.items())
    print(f"CHECK {cid} {'OK' if ok else 'FAIL'} {body}")


def subtree(parent, t):
    n = len(parent)
    out = {t}
    changed = True
    while changed:
        changed = False
        for v in range(n):
            if v not in out and parent[v] in out:
                out.add(v)
                changed = True
    return sorted(out)


def fold_over(arr, team, dims):
    """Reduce full-grid array over the team axes by the response y*(u): returns array over the remaining axes, and
    the flat argmin chosen from the potential."""
    n = len(dims)
    rest = [i for i in range(n) if i not in team]
    perm = rest + list(team)
    a = np.transpose(arr, perm)
    yprod = int(np.prod([dims[i] for i in team]))
    a = a.reshape(tuple(dims[i] for i in rest) + (yprod,))
    return a


def c1_topdown_fold_and_pairs():
    """(a) In a top-down hierarchy the mixed difference D_{ad} G_a equals D_{ad} G_d for every ancestor-descendant pair
    and is zero for every unrelated pair. (b) Folding a subtree by partial minimization leaves a weighted potential game
    on the remaining players, with potential Phi*(u) = min_y Phi(u,y)."""
    rng = np.random.default_rng(2201)
    worst_pair, worst_unrel, worst_fold, folded_count = 0.0, 0.0, 0.0, 0
    for _ in range(150):
        n = int(rng.integers(4, 7))
        dims, Js, om, Groot, parent, G = L.random_topdown_hierarchy(rng, n, 2, 3)
        for a in range(n):
            anc_a = set(L.ancestors(parent, a))
            for d in range(a + 1, n):
                if a in L.ancestors(parent, d):
                    diff = L.mixed_diff_base(G[a], a, d) - L.mixed_diff_base(G[d], a, d)
                    worst_pair = max(worst_pair, float(np.max(np.abs(diff))))
                elif d in anc_a:
                    pass
                else:
                    worst_unrel = max(worst_unrel, float(np.max(np.abs(L.mixed_diff_base(G[a], a, d)))),
                                      float(np.max(np.abs(L.mixed_diff_base(G[d], a, d)))))
        # fold the subtree of a random non-root node t (it has at least itself)
        t = int(rng.integers(1, n))
        team = subtree(parent, t)
        if len(team) == n - 0 or len(team) >= n:
            continue
        rest = [i for i in range(n) if i not in team]
        Pm = fold_over(Groot, team, dims)
        ystar = np.argmin(Pm, axis=-1)
        Phistar = np.min(Pm, axis=-1)
        foldedJ = []
        for p in rest:
            Jp = fold_over(Js[p], team, dims)
            foldedJ.append(np.take_along_axis(Jp, ystar[..., None], axis=-1)[..., 0])
        omr = [om[p] for p in rest]
        worst_fold = max(worst_fold, L.potential_residual(foldedJ, omr, Phistar))
        folded_count += 1
    check("C1a_ancestor_descendant_identity", worst_pair < 1e-12 and worst_unrel < 1e-12,
          max_pair_diff=worst_pair, max_unrelated_mixed=worst_unrel)
    check("C1b_fold_of_subtree_is_potential", worst_fold < 1e-12 and folded_count > 50,
          folds=folded_count, max_potential_residual=worst_fold)


def c2_share_gap_closed_form():
    """Nested shares: Nash total F_N = sqrt(q/(2 lam_min)), lam_k = e_k c / w_k; gap = c F* (x-1)^2 / x with
    x = F_N / F* = eps_min^{-1/2}, eps_k = e_k W / w_k, and eps_min <= 1 with equality iff all eps_k = 1."""
    rng = np.random.default_rng(2202)
    worst_form, worst_x, min_gap, viol_eps = 0.0, 0.0, 1e9, 0
    aligned_zero = 0.0
    for _ in range(400):
        nT = int(rng.integers(2, 6))
        wP = float(rng.uniform(0.3, 3.0))
        wT = rng.uniform(0.3, 3.0, size=nT)
        c, q = float(rng.uniform(0.5, 2.0)), float(rng.uniform(0.5, 2.0))
        sP = float(rng.uniform(0.05, 0.95))
        sT = rng.uniform(0.1, 1.0, size=nT)
        sT = sT / sT.sum()
        gap, x = L.nested_shares_gap(wP, wT, sP, sT, c, q)
        w = np.concatenate([[wP], wT])
        W = w.sum()
        e = np.concatenate([[sP], (1 - sP) * sT])
        eps = e * W / w
        Fs = math.sqrt(W * q / (2 * c))
        closed = c * Fs * (x - 1) ** 2 / x
        worst_form = max(worst_form, abs(gap - closed))
        worst_x = max(worst_x, abs(x - eps.min() ** -0.5))
        min_gap = min(min_gap, gap)
        viol_eps += int(eps.min() > 1 + 1e-12)
        ga, xa = L.nested_shares_gap(wP, wT, wP / W, wT / wT.sum(), c, q)
        aligned_zero = max(aligned_zero, abs(ga), abs(xa - 1))
    check("C2_share_gap_closed_form", worst_form < 1e-10 and worst_x < 1e-10 and min_gap > -1e-12 and viol_eps == 0
          and aligned_zero < 1e-10, max_form_err=worst_form, max_x_err=worst_x, min_gap=min_gap,
          eps_min_above_1=viol_eps, aligned_gap=aligned_zero)


def c3_world_as_root():
    """F3 pair as a top-down root: J_s = (x-th)^2/2, J_w = (th-g x)^2/2 equals g[F_w(th) + F_s(x;th)] + h_w(x) with
    F_s = (x-th)^2/2 and F_w = (1-g) th^2/(2 g); det of the potential's Hessian = (1-g)/g."""
    rng = np.random.default_rng(2203)
    worst_pot, worst_det = 0.0, 0.0
    sign_ok = True
    for _ in range(400):
        g = float(rng.uniform(0.05, 4.0))
        x, th, x2, th2 = rng.normal(size=4) * 2
        Fs = lambda x_, t_: 0.5 * (x_ - t_) ** 2
        Fw = lambda t_: (1 - g) * t_ ** 2 / (2 * g)
        Phi = lambda x_, t_: Fw(t_) + Fs(x_, t_)
        Js = lambda x_, t_: 0.5 * (x_ - t_) ** 2
        Jw = lambda x_, t_: 0.5 * (t_ - g * x_) ** 2
        worst_pot = max(worst_pot, abs((Js(x2, th) - Js(x, th)) - (Phi(x2, th) - Phi(x, th))),
                        abs((Jw(x, th2) - Jw(x, th)) - g * (Phi(x, th2) - Phi(x, th))))
        H = np.array([[1.0, -1.0], [-1.0, 1.0 + (1 - g) / g]])
        worst_det = max(worst_det, abs(np.linalg.det(H) - (1 - g) / g))
        sign_ok = sign_ok and ((np.linalg.det(H) > 0) == (g < 1))
    check("C3_world_as_root_weighted_potential", worst_pot < 1e-12 and worst_det < 1e-12 and sign_ok,
          max_potential_residual=worst_pot, max_det_error=worst_det, det_sign_matches_1_minus_g=int(sign_ok))


def c4_unilateral_fold_when_team_sees_parent_cost():
    """Stackelberg-type failure in one line: parent p with J_p = w_p Phi + h_p(y), the team's response depends on u_p.
    The folded costs are a weighted potential iff the game (h~_p / w_p) is an exact potential game
    (h~_p = h_p(y*(u))). Checked on random draws against the four-cycle test of the folded game."""
    rng = np.random.default_rng(2204)
    agree, total, nonpot = 0, 0, 0
    shape = (3, 3, 3, 3)
    for _ in range(200):
        Phi = rng.normal(size=shape)
        om = list(rng.uniform(0.4, 2.5, size=2))
        kind = int(rng.integers(0, 3))
        if kind == 0:      # y-free
            hs = [rng.normal(size=(1, 3, 1, 1)) * np.ones(shape), rng.normal(size=(3, 1, 1, 1)) * np.ones(shape)]
        elif kind == 1:    # generic y dependence
            hs = [rng.normal(size=(1, 3, 3, 3)) * np.ones(shape), rng.normal(size=(3, 1, 3, 3)) * np.ones(shape)]
        else:              # common team term
            d = rng.normal(size=(1, 1, 3, 3)) * np.ones(shape)
            hs = [om[0] * d, om[1] * d]
        folded, Phistar, ystar = L.folded_game(Phi, hs, om, 2, 2, (3, 3), (3, 3))
        folded_pot = L.wcycle_residual(folded, om) < 1e-10
        # reduced game: costs h~_p / w_p
        hr = []
        for p in range(2):
            Hm = hs[p].reshape((3, 3, 9))
            hr.append(np.take_along_axis(Hm, ystar[..., None], axis=-1)[..., 0] / om[p])
        reduced_pot = L.wcycle_residual(hr, [1.0, 1.0]) < 1e-10
        total += 1
        agree += int(folded_pot == reduced_pot)
        nonpot += int(not folded_pot)
    check("C4_fold_potential_iff_reduced_game_potential", agree == total and nonpot > 20, draws=total, agree=agree,
          not_potential=nonpot)


def main():
    print("post_lock_checks.py")
    c1_topdown_fold_and_pairs()
    c2_share_gap_closed_form()
    c3_world_as_root()
    c4_unilateral_fold_when_team_sees_parent_cost()
    print(f"FAILS {FAILS}")
    print("DONE")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
