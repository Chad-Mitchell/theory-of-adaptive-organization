"""Checks for theory/flux-floor-2026-12-04/NOTE.md (4 Dec 2026). Exit 0 = every assertion passes.

Run from the repository root:  python3 theory/flux-floor-2026-12-04/flux_floor_check.py   (about a minute, kT = 1)

The functions are copied from the two author solves of 3-4 Dec 2026 (kept outside this repository):
  flux_cost, chain, binary_channel, reset_device, the biased-telegraph threshold ... gpt-6.2-astra solve_code/frontiers.py
  cL (mpmath), w3 .......................................................... maintainer check mission/check_astra.py
  stat, g_and_grad, kappa_u (squared loss) ................................. claude-opus-5-5 solve_code/b2_mse.py
Only printing, assertions and the converse spot check (part 2) were added. No new derivation.
"""
import numpy as np
import mpmath as mp
from scipy.optimize import minimize, minimize_scalar, brentq
from scipy.special import rel_entr

FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------- astra, frontiers.py
def flux_cost(pi, L, Q):
    """F(q) = sum_{x != y} pi_x L_xy KL(q_x || q_y)."""
    return sum(pi[x] * L[x, y] * rel_entr(Q[x], Q[y]).sum() for x, y in zip(*np.where(L > 0)) if x != y)


def chain(r, s):
    return np.array([s, r]) / (r + s), np.array([[-r, r], [s, -s]])


def binary_channel(p0, p1):
    return np.array([[1 - p0, p0], [1 - p1, p1]])


def reset_device():
    """Achievability: a memory reset at rate lam to b_x = q_x - u_x/lam holds channel Q exactly; heat -> kT F(Q)."""
    L = np.array([[-2., 2., 0.], [0., -3., 3.], [1., 0., -1.]])
    pi = np.array([3., 2., 6.]) / 11
    Q = np.array([[.66, .22, .12], [.2, .5, .3], [.15, .23, .62]])
    u = (L.T @ (pi[:, None] * Q)) / pi[:, None]
    flow = flux_cost(pi, L, Q)
    heats = []
    for lam in (12., 120., 1200.):
        n = len(Q)
        b = Q - u / lam
        joint = np.kron(L, np.eye(n))
        for x in range(n):
            idx = slice(x * n, (x + 1) * n)
            joint[idx, idx] += lam * (np.tile(b[x], (n, 1)) - np.eye(n))
        coeff = joint.T.copy(); coeff[-1] = 1
        rhs = np.zeros(n * n); rhs[-1] = 1
        p = np.linalg.solve(coeff, rhs).reshape(n, n)
        heat = sum(p[x, a] * joint[x * n + a, x * n + c] * np.log(joint[x * n + a, x * n + c] / joint[x * n + c, x * n + a])
                   for x in range(n) for a in range(n) for c in range(n) if a != c)
        assert np.all(b > 0) and np.max(np.abs(p - pi[:, None] * Q)) < 1e-12
        heats.append(heat)
        print(f"     reset rate {lam:g}: heat {heat:.6f}  (F = {flow:.6f})")
    return flow, heats


def biased_threshold(srate):
    """Exact threshold w*/kT for the telegraph with rates (1, srate), Hamming loss (astra's stationarity solve)."""
    pi, L = chain(1., srate)
    q = pi[1]
    logitdiff = lambda s: np.log(s / (1 - s)) - np.log(q / (1 - q))
    station = lambda s: (2 * q - 1) * logitdiff(s) + (s - q) * (2 * s - 1) / (s * (1 - s))
    opt = brentq(station, .5, 1 - 1e-10, xtol=1e-14)
    return (1 + srate) * (opt - q) * logitdiff(opt) / (2 * opt - 1)


# ---------------------------------------------------------------- maintainer cross-check, check_astra.py
mp.mp.dps = 30


def cL(pi, L, nu):
    r = [nu[i] / pi[i] for i in range(len(pi))]
    s = 0
    for x in range(len(pi)):
        for y in range(len(pi)):
            if x != y and L[x][y] > 0:
                s += pi[x] * L[x][y] * (r[x] * mp.log(r[x] / r[y]) - r[x] + r[y])
    return s


def mp_threshold(r01, r10):
    pi = [mp.mpf(r10) / (r01 + r10), mp.mpf(r01) / (r01 + r10)]
    L = [[0, r01], [r10, 0]]
    f = lambda s: cL(pi, L, [1 - s, s]) / (2 * s - 1)
    ss = [mp.mpf(0.5) + mp.mpf(k) / 2000 for k in range(1, 1000)]
    s0 = min(ss, key=f)
    s = mp.findroot(lambda t: mp.diff(f, t), s0)
    return float(f(s))


def cL_np(pi, R, nu):
    r = nu / pi
    F = pi[:, None] * R
    return float(np.sum(F * (r[:, None] * np.log(r[:, None] / r[None, :]) - r[:, None] + r[None, :])))


def w3(R):
    """Hamming threshold w*/kT = inf over posteriors nu of c_L(nu) / gain(nu) on a 3-state world (rates R)."""
    R = np.array(R, float); Q = R.copy(); np.fill_diagonal(Q, -R.sum(1))
    A = np.vstack([Q.T, np.ones(3)]); pi = np.linalg.lstsq(A, np.r_[0, 0, 0, 1.], rcond=None)[0]
    a0 = np.argmax(pi); best = np.inf
    rng = np.random.default_rng(1)
    def obj(z):
        nu = np.exp(z) / np.exp(z).sum(); g = nu.max() - nu[a0]
        if g <= 1e-9:
            return 1e9
        return cL_np(pi, R, nu) / g
    for _ in range(40):
        r = minimize(obj, rng.normal(0, 2, 3), method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 4000})
        best = min(best, r.fun)
    return pi, best


# ---------------------------------------------------------------- opus, b2_mse.py
def g_and_grad(h, F, pi, u):
    f = np.exp(h - h.max()); lf = np.log(f)
    g = np.sum(F * (f[:, None] * (lf[:, None] - lf[None, :]) - f[:, None] + f[None, :]))
    dg = (F * (lf[:, None] - lf[None, :])).sum(1) + (F * (1 - f[:, None] / f[None, :])).sum(0)
    N = np.dot(pi * f, u)
    if N <= 1e-300:
        return 1e6, np.zeros_like(h)
    R = g / N
    return R, (dg - R * pi * u) / N * f


def kappa_u(W, pi, u, rng, starts=6):
    F = pi[:, None] * W
    best = np.inf
    for h0 in [rng.normal(0, 1, len(pi)) + 2 * (u > 0) for _ in range(starts)]:
        r = minimize(g_and_grad, h0, args=(F, pi, u), jac=True, method='L-BFGS-B',
                     options=dict(maxiter=20000, ftol=1e-15, gtol=1e-11))
        best = min(best, r.fun)
    return best


@np.errstate(all="ignore")
def main():
    print("1. Achievability (astra reset device, 3-state non-reversible world): heat falls toward kT F(q)")
    flow, heats = reset_device()
    check(heats[0] > heats[1] > heats[2] > flow and heats[2] - flow < 0.01,
          "heat %.6f -> %.6f -> %.6f decreases to F = %.6f from above" % (heats[0], heats[1], heats[2], flow))

    print("2. Converse spot check: a decision read from the memory costs no more than the memory, F(q_A) <= F(q_M)")
    rng = np.random.default_rng(3)
    worst = np.inf
    for _ in range(3000):
        n = rng.integers(2, 5); m = rng.integers(2, 6); k = rng.integers(2, 4)
        R = rng.exponential(1, (n, n)); np.fill_diagonal(R, 0); L = R.copy(); np.fill_diagonal(L, -R.sum(1))
        A = np.vstack([L.T, np.ones(n)]); pi = np.linalg.lstsq(A, np.r_[np.zeros(n), 1.], rcond=None)[0]
        qM = rng.dirichlet(np.ones(m), size=n)
        K = rng.dirichlet(np.ones(k), size=m)          # decision kernel a | m
        worst = min(worst, flux_cost(pi, L, qM) - flux_cost(pi, L, qM @ K))
    check(worst >= -1e-12, "min over 3000 random worlds/memories of F(q_M) - F(q_A) = %.3g (>= 0)" % worst)

    print("3. Symmetric telegraph, Hamming loss (tied blind actions): F is quadratic in the gain, so w* = 0")
    pi, L = chain(1., 1.)
    for g in (.02, .005, .00125):
        p1 = lambda p0: p0 + 2 * g
        best = minimize_scalar(lambda p0: flux_cost(pi, L, binary_channel(p0, p1(p0))), bounds=(0, 1 - 2 * g), method="bounded").fun
        check(np.isclose(best, 4 * g * np.arctanh(2 * g), rtol=1e-9, atol=1e-15),
              "gain %g: min F = 4 g artanh(2g) = %.3e (F/g = %.5f -> 0)" % (g, best, best / g))

    print("4. Biased telegraphs, Hamming loss (unique blind action): positive thresholds")
    for srate, want in ((3., 8.729469), (1.5, 2.026969)):
        wc = biased_threshold(srate)
        wm = mp_threshold(1, srate)
        check(abs(wc - want) < 5e-7 and abs(wm - wc) < 1e-7,
              "rates (1, %g): w*/kT = %.9f (astra), %.9f (mpmath cross-check); stated %.6f" % (srate, wc, wm, want))

    print("5. Three-state worlds, Hamming loss")
    pi3, w_u = w3([[0, 1, 1], [2, 0, 1], [2, 1, 0]])
    check(abs(w_u - 5.50225) < 5e-5, "unique blind action, pi = %s: w*/kT = %.5f (stated 5.50225)" % (np.round(pi3, 4), w_u))
    pi3, w_t = w3([[0, 1, .5], [1, 0, .5], [2, 2, 0]])
    check(w_t < 1e-3, "two tied blind actions, pi = %s: w*/kT = %.1e (below 1e-3; -> 0)" % (np.round(pi3, 4), w_t))

    print("6. Symmetric telegraph, squared loss (unique blind action a = 0): w* = 2 r kT")
    r = 1.3
    W = np.array([[0, r], [r, 0]]); pi = np.array([.5, .5]); xs = np.array([1., -1.])
    rng = np.random.default_rng(11)
    for amin in (0.2, 0.05, 0.01):
        acts = np.unique(np.concatenate([[0.0], np.linspace(-1, 1, 21), [amin, -amin]]))
        acts = acts[(acts == 0) | (np.abs(acts) >= amin)]
        k = min(kappa_u(W, pi, xs ** 2 - (xs - a) ** 2, rng) for a in acts if a != 0)
        check(k >= 2 * r * (1 - 1e-6) and k / (2 * r) < 1 + 2 * amin,
              "smallest |a| = %g: w*/kT = %.6f, 2r = %.6f (approached from above)" % (amin, k, 2 * r))

    print("RESULT:", "FAIL (%d)" % len(FAILS) if FAILS else "PASS")
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
