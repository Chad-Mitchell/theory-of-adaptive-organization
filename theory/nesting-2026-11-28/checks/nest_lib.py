"""Helpers for theory/nesting-2026-11-28 (nested co-adaptation). Stdlib + numpy + scipy.

Everything here is small dense linear algebra on finite discrete games or linear-quadratic diffusions. No file is
read or written. Run at nice 19 with one BLAS thread (the callers set the thread variables before importing numpy).
"""
from __future__ import annotations

import itertools
import math

import numpy as np
from scipy import linalg as sla


# ---------------------------------------------------------------- finite games: weighted four-cycle residual
def mixed_diff_base(f, a, b):
    """Mixed difference of f along axes a and b relative to base index 0 on both: E[i,j,rest]."""
    f0a = np.take(f, [0], axis=a)
    f0b = np.take(f, [0], axis=b)
    f0ab = np.take(np.take(f, [0], axis=a), [0], axis=b)
    return f - f0a - f0b + f0ab


def wcycle_residual(Js, omegas):
    """Max over player pairs and squares of |D_ab(J_a/w_a) - D_ab(J_b/w_b)|. Zero iff a weighted exact potential
    exists (Monderer and Shapley 1996, Theorem 2.8: four-cycles suffice; weights rescale each cost)."""
    n = len(Js)
    worst = 0.0
    for a in range(n):
        for b in range(a + 1, n):
            ea = mixed_diff_base(Js[a] / omegas[a], a, b)
            eb = mixed_diff_base(Js[b] / omegas[b], a, b)
            worst = max(worst, float(np.max(np.abs(ea - eb))))
    return worst


def potential_residual(Js, omegas, Phi):
    """Max over players and unilateral deviations of |dJ_a - w_a dPhi|."""
    worst = 0.0
    for a, J in enumerate(Js):
        dJ = J - np.take(J, [0], axis=a)
        dP = Phi - np.take(Phi, [0], axis=a)
        worst = max(worst, float(np.max(np.abs(dJ - omegas[a] * dP))))
    return worst


# ---------------------------------------------------------------- top-down hierarchies (Theorem N2)
def random_tree(rng, n):
    return [-1] + [int(rng.integers(0, v)) for v in range(1, n)]


def ancestors(parent, v):
    out = []
    while parent[v] >= 0:
        v = parent[v]
        out.append(v)
    return out


def random_topdown_hierarchy(rng, n, dmin=2, dmax=3, parent=None):
    """Nodes 0..n-1, node 0 the root. Node v has a design x_v in {0..m_v-1}. F_v is a random table over
    (x_v, ancestors' designs). G_v = F_v + sum over children G_c. J_v = omega_v G_v. Returns dims, Js, omegas, G_root."""
    if parent is None:
        parent = random_tree(rng, n)
    dims = [int(rng.integers(dmin, dmax + 1)) for _ in range(n)]
    shape = tuple(dims)
    idx = np.indices(shape)
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[parent[v]].append(v)
    G = [None] * n
    for v in reversed(range(n)):
        anc = ancestors(parent, v)
        table = rng.normal(size=tuple([dims[v]] + [dims[a] for a in anc]))
        Fv = table[tuple([idx[v]] + [idx[a] for a in anc])]
        G[v] = Fv + sum((G[c] for c in children[v]), np.zeros(shape))
    omegas = list(rng.uniform(0.3, 3.0, size=n))
    Js = [omegas[v] * G[v] for v in range(n)]
    return dims, Js, omegas, G[0], parent, G


# ---------------------------------------------------------------- fold of a weighted potential game (Prop. N3)
def folded_game(Phi, hs, omegas_p, nu, ny, dims_u, dims_y):
    """Whole potential Phi(u1..u_nu, y1..y_ny). Parent player p has J_p = w_p Phi + h_p (h_p an array over the full
    grid). Fold the team by partial minimization over y: y*(u) = argmin_y Phi(u, y) (flat argmin, first on ties).
    Returns the folded costs as arrays over u and the folded potential Phi*(u)."""
    nuy = nu + ny
    ushape = tuple(dims_u)
    yprod = int(np.prod(dims_y))
    Pm = Phi.reshape(ushape + (yprod,))
    ystar = np.argmin(Pm, axis=-1)
    Phistar = np.min(Pm, axis=-1)
    folded = []
    for p in range(nu):
        Jp = omegas_p[p] * Phi + hs[p]
        Jm = Jp.reshape(ushape + (yprod,))
        folded.append(np.take_along_axis(Jm, ystar[..., None], axis=-1)[..., 0])
    return folded, Phistar, ystar


# ---------------------------------------------------------------- finite selection chains (CA1-type)
def build_chain(Js, betas, clocks, graph="complete"):
    """Joint chain on the product state space. Party a moves along an edge of its design graph at rate
    clock_a * min(1, exp(-beta_a * (J_a(x') - J_a(x)))). Any rule with the same rate ratio gives the same CA1 law
    (theory/COADAPTATION.md section 2). Returns Q (generator, rows sum to zero) and the shape."""
    shape = Js[0].shape
    n = len(Js)
    N = int(np.prod(shape))
    Q = np.zeros((N, N))
    flat = np.arange(N).reshape(shape)
    for a in range(n):
        m = shape[a]
        for s in range(m):
            for t in range(m):
                if s == t:
                    continue
                if graph == "path" and abs(s - t) != 1:
                    continue
                src = np.take(flat, s, axis=a).ravel()
                dst = np.take(flat, t, axis=a).ravel()
                dJ = (np.take(Js[a], t, axis=a) - np.take(Js[a], s, axis=a)).ravel()
                rate = clocks[a] * np.minimum(1.0, np.exp(-betas[a] * dJ))
                Q[src, dst] += rate
    Q[np.arange(N), np.arange(N)] = -Q.sum(axis=1)
    return Q, shape


def stationary(Q):
    N = Q.shape[0]
    A = np.vstack([Q.T, np.ones(N)])
    b = np.zeros(N + 1)
    b[-1] = 1.0
    pi = np.linalg.lstsq(A, b, rcond=None)[0]
    return pi


def tv(p, q):
    return 0.5 * float(np.abs(np.asarray(p) - np.asarray(q)).sum())


def detailed_balance_residual(Q, pi):
    M = pi[:, None] * Q
    return float(np.max(np.abs(M - M.T)))


def boltzmann(Phi, gamma):
    w = np.exp(-gamma * (Phi - Phi.min()))
    return (w / w.sum())


# ---------------------------------------------------------------- linear-quadratic diffusions
def lyap_cov(K, V, Qdrift=None):
    """Stationary covariance of dz = -V K z dt + sqrt(2V) dW (+ drift covariance 2Q): V K S + S K^T V = 2V (+2Q)."""
    A = V @ K
    n = K.shape[0]
    rhs = 2 * V + (0 if Qdrift is None else 2 * Qdrift)
    return sla.solve_continuous_lyapunov(A, rhs)


def schur_u(M, nu):
    Muu, Muy = M[:nu, :nu], M[:nu, nu:]
    Myu, Myy = M[nu:, :nu], M[nu:, nu:]
    return Muu - Muy @ np.linalg.solve(Myy, Myu)


def min_eig_sym(M):
    return float(np.linalg.eigvalsh(0.5 * (M + M.T))[0])


def random_spd(rng, n, shift=0.3):
    B = rng.normal(size=(n, n))
    return B @ B.T / n + shift * np.eye(n)


def random_antisym(rng, n, scale=1.0):
    B = rng.normal(size=(n, n)) * scale
    return B - B.T


def f2_hierarchy_K(c):
    """F2 of theory/COADAPTATION.md: J_i = (x_i + c x_{i+1})^2 / 2, indices mod 3, so K = I + c P. Parent x1, team {x2, x3}."""
    P = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=float)
    return np.eye(3) + c * P


def f2_stable(c, rho):
    K = f2_hierarchy_K(c)
    V = np.diag([1.0, rho, rho])
    ev = np.linalg.eigvals(-V @ K)
    return float(np.max(ev.real))


def f2_band(c):
    """Closed-form instability band in the speed ratio rho = team speed / parent speed: stable iff
    2 rho^2 + (4 - c^3) rho + 2 > 0 (Routh-Hurwitz). Returns (rho_lo, rho_hi) with rho_lo rho_hi = 1, or None."""
    b = c ** 3 - 4.0
    disc = b * b - 16.0
    if disc <= 0 or b <= 0:
        return None
    r = math.sqrt(disc)
    return ((b - r) / 4.0, (b + r) / 4.0)


# ---------------------------------------------------------------- nested stake shares (Proposition NS)
def nested_shares_gap(wP, wT, sP, sT_members, c=1.0, q=1.0):
    """One parent-level leaf P and a team of members with stakes wT (array). Level-0 shares: P pays sP of the read bill,
    the team pays 1 - sP, split inside the team by sT_members (sums to 1). Effective shares e = (sP, (1-sP) sT).
    Leaf cost J_k = e_k R + w_k g(F), R = c sum f, g(F) = q/(2F). Potential Phi = sum (e_k c / w_k) f_k + g(F).
    Nash total reads F_N = sqrt(q / (2 lam_min)), lam_min = min_k e_k c / w_k (only the cheapest-effective reader reads).
    Joint optimum F* = sqrt(W q / (2 c)). Returns (gap in the joint cost, F_N / F*)."""
    w = np.concatenate([[wP], np.asarray(wT, float)])
    W = w.sum()
    e = np.concatenate([[sP], (1.0 - sP) * np.asarray(sT_members, float)])
    lam = e * c / w
    FN = math.sqrt(q / (2.0 * lam.min()))
    Fs = math.sqrt(W * q / (2.0 * c))
    J = lambda F: c * F + W * q / (2.0 * F)
    return J(FN) - J(Fs), FN / Fs


def nested_shares_potential_residual(rng, n=5, trials=200):
    """Check J_k(f_k', f_-k) - J_k(f) = w_k [Phi(f') - Phi(f)] for random shares (any shares, not stake-proportional)."""
    worst = 0.0
    for _ in range(trials):
        w = rng.uniform(0.2, 2.0, size=n)
        e = rng.uniform(0.05, 1.0, size=n)
        e = e / e.sum()
        cc = rng.uniform(0.5, 2.0, size=n)
        f = rng.uniform(0.1, 2.0, size=n)
        k = int(rng.integers(0, n))
        fp = f.copy()
        fp[k] = rng.uniform(0.1, 2.0)
        g = lambda F: 1.0 / (2.0 * F)
        J = lambda ff, i: e[i] * float(np.dot(cc, ff)) + w[i] * g(ff.sum())
        Phi = lambda ff: float(np.sum(e * cc * ff / w)) + g(ff.sum())
        lhs = J(fp, k) - J(f, k)
        rhs = w[k] * (Phi(fp) - Phi(f))
        worst = max(worst, abs(lhs - rhs))
    return worst


# ---------------------------------------------------------------- nonlinear strongly monotone fold (Prop. N6)
def fold_nonlinear_check(rng, nu, ny, npairs=60):
    """F(z) = K z + C^T tanh(C z) with K = S + A (S > 0, A antisymmetric), so F is m-strongly monotone with
    m = lambda_min(S). Fold the team: y_N(u) solves F_y(u, y) = 0; F~(u) = F_u(u, y_N(u)). Returns the worst
    shortfall of (u-u').(F~(u)-F~(u')) below m |u-u'|^2 over random pairs (negative = no violation)."""
    from scipy.optimize import fsolve
    n = nu + ny
    S = random_spd(rng, n, shift=0.3)
    A = random_antisym(rng, n, scale=rng.uniform(0.2, 2.0))
    K = S + A
    C = rng.normal(size=(n, n)) * 0.7
    m = min_eig_sym(K)
    F = lambda z: K @ z + C.T @ np.tanh(C @ z)

    def yN(u):
        g = lambda y: F(np.concatenate([u, y]))[nu:]
        y0 = np.linalg.solve(K[nu:, nu:], -K[nu:, :nu] @ u)
        return fsolve(g, y0, xtol=1e-13)

    def Ft(u):
        z = np.concatenate([u, yN(u)])
        return F(z)[:nu]

    worst = -1e9
    for _ in range(npairs):
        u1 = rng.normal(size=nu) * 2.0
        u2 = rng.normal(size=nu) * 2.0
        lhs = float((u1 - u2) @ (Ft(u1) - Ft(u2)))
        rhs = m * float((u1 - u2) @ (u1 - u2))
        worst = max(worst, rhs - lhs)
    return worst
