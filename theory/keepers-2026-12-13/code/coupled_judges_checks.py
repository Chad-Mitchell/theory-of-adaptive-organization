"""Two Glauber judges with a free coupling, and a conditional mean-field drop.

Run from anywhere:
  python3 theory/keepers-2026-12-13/code/coupled_judges_checks.py
"""
import math
import numpy as np


def one_judge(r, gamma, h):
    N = 4
    Q = np.zeros((N, N))
    for s in range(N):
        x = 1.0 if s & 1 else -1.0
        a = 1.0 if s & 2 else -1.0
        Q[s ^ 1, s] += r
        Q[s, s] -= r
        th = math.tanh(h * x)
        rate = 0.5 * gamma * (1.0 - a * th)
        Q[s ^ 2, s] += rate
        Q[s, s] -= rate
    A = Q.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    pi = np.linalg.solve(A, rhs)
    pi = np.clip(pi, 0.0, None)
    pi /= pi.sum()
    heat = corr = 0.0
    for s in range(N):
        x = 1.0 if s & 1 else -1.0
        a = 1.0 if s & 2 else -1.0
        corr += pi[s] * a * x
        th = math.tanh(h * x)
        rate = 0.5 * gamma * (1.0 - a * th)
        rev = 0.5 * gamma * (1.0 + a * th)
        heat += pi[s] * rate * math.log(rate / rev)
    return heat, corr


def two_judges(r, gamma, h, k):
    N = 8
    Q = np.zeros((N, N))
    for s in range(N):
        x = 1.0 if s & 1 else -1.0
        a = 1.0 if s & 2 else -1.0
        b = 1.0 if s & 4 else -1.0
        Q[s ^ 1, s] += r
        Q[s, s] -= r
        th1 = math.tanh(h * x + k * b)
        th2 = math.tanh(h * x + k * a)
        r1 = 0.5 * gamma * (1.0 - a * th1)
        r2 = 0.5 * gamma * (1.0 - b * th2)
        Q[s ^ 2, s] += r1
        Q[s, s] -= r1
        Q[s ^ 4, s] += r2
        Q[s, s] -= r2
    A = Q.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    pi = np.linalg.solve(A, rhs)
    pi = np.clip(pi, 0.0, None)
    pi /= pi.sum()
    heat = corr = 0.0
    for s in range(N):
        x = 1.0 if s & 1 else -1.0
        a = 1.0 if s & 2 else -1.0
        b = 1.0 if s & 4 else -1.0
        corr += pi[s] * a * x
        th1 = math.tanh(h * x + k * b)
        th2 = math.tanh(h * x + k * a)
        r1 = 0.5 * gamma * (1.0 - a * th1)
        v1 = 0.5 * gamma * (1.0 + a * th1)
        r2 = 0.5 * gamma * (1.0 - b * th2)
        v2 = 0.5 * gamma * (1.0 + b * th2)
        heat += pi[s] * r1 * math.log(r1 / v1)
        heat += pi[s] * r2 * math.log(r2 / v2)
    return heat, corr, heat / 2.0


def grid_best(gamma, target=0.5, r=1.0):
    alone = None
    for i in range(1, 80):
        h = i * 0.05
        H, c = one_judge(r, gamma, h)
        if c >= target - 1e-3 and (alone is None or H < alone[0]):
            alone = (H, c, h)
    coupled = None
    for i in range(1, 60):
        h = i * 0.05
        for j in range(0, 40):
            k = j * 0.05
            H, c, per = two_judges(r, gamma, h, k)
            if c >= target - 1e-3 and (coupled is None or per < coupled[0]):
                coupled = (per, c, h, k, H)
    return alone, coupled


def mf_corr(k, h, gamma, r, nbin=81):
    ms = np.linspace(-1.0, 1.0, nbin)
    N = 2 * nbin
    dm = ms[1] - ms[0]
    Q = np.zeros((N, N))
    for w, x in ((0, -1.0), (1, 1.0)):
        for i, m in enumerate(ms):
            s = w * nbin + i
            v = gamma * (-m + math.tanh(k * m + h * x))
            if v > 0.0 and i + 1 < nbin:
                rate = v / dm
                Q[w * nbin + i + 1, s] += rate
                Q[s, s] -= rate
            elif v < 0.0 and i - 1 >= 0:
                rate = -v / dm
                Q[w * nbin + i - 1, s] += rate
                Q[s, s] -= rate
            Q[(1 - w) * nbin + i, s] += r
            Q[s, s] -= r
    A = Q.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    pi = np.linalg.solve(A, rhs)
    pi = np.clip(pi, 0.0, None)
    pi /= pi.sum()
    corr = 0.0
    for w, x in ((0, -1.0), (1, 1.0)):
        for i, m in enumerate(ms):
            corr += pi[w * nbin + i] * m * x
    return corr


def exchangeable(N, u, k, g, r=1.0):
    """N Glauber memories, field u*x + k * mean of the others. Heat per judge and contrast z."""
    S = 2 * (N + 1)

    def idx(xi, n):
        return xi * (N + 1) + n

    Q = np.zeros((S, S))
    heat_flux = np.zeros(S)
    for xi, x in ((0, 1.0), (1, -1.0)):
        for n in range(N + 1):
            i = idx(xi, n)
            Q[idx(1 - xi, n), i] += r
            if N > 1:
                Hm = u * x + k * (2 * n - N + 1) / (N - 1)
                Hp = u * x + k * (2 * n - N - 1) / (N - 1)
            else:
                Hm = Hp = u * x
            if n < N:
                rate = (N - n) * g * (1.0 + math.tanh(Hm)) / 2.0
                Q[idx(xi, n + 1), i] += rate
                heat_flux[i] += rate * 2.0 * Hm
            if n > 0:
                rate = n * g * (1.0 - math.tanh(Hp)) / 2.0
                Q[idx(xi, n - 1), i] += rate
                heat_flux[i] += rate * (-2.0 * Hp)
    np.fill_diagonal(Q, 0.0)
    np.fill_diagonal(Q, -Q.sum(0))
    A = Q.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(S)
    rhs[-1] = 1.0
    p = np.linalg.solve(A, rhs)
    p = np.clip(p, 0.0, None)
    p /= p.sum()
    P = p.reshape(2, N + 1)
    n = np.arange(N + 1)
    err = (P[0] * (N - n) / N).sum() + (P[1] * n / N).sum()
    heat = (p * heat_flux).sum() / N
    z = 1.0 - 2.0 * err
    return heat, z, heat + 0.0


def spinodal_u(k):
    q = math.sqrt(1.0 - 1.0 / k)
    return k * q - math.atanh(q)


def main():
    # k=0 in the pair must reproduce the single judge (total heat is twice one judge,
    # each judge's marginal correlation matches).
    h, g = 0.75, 8.0
    Hs, cs = one_judge(1.0, g, h)
    Hp, cp, per = two_judges(1.0, g, h, 0.0)
    assert abs(per - Hs) < 1e-9, (per, Hs)
    assert abs(cp - cs) < 1e-9, (cp, cs)
    print(f"uncoupled pair matches one judge: heat/judge {Hs:.4f}, correlation {cs:.4f}")

    cuts = {}
    for gamma in (4.0, 8.0, 16.0):
        alone, coupled = grid_best(gamma)
        assert alone is not None and coupled is not None
        cut = 100.0 * (1.0 - coupled[0] / alone[0])
        cuts[gamma] = cut
        print(f"gamma={gamma:.0f} alone {alone[0]:.4f} (corr {alone[1]:.3f}) "
              f"per judge {coupled[0]:.4f} (corr {coupled[1]:.3f}, k={coupled[3]:.2f}) cut {cut:.1f}%")
    assert 10.0 < cuts[4.0] < 13.0
    assert 19.0 < cuts[8.0] < 24.0
    assert 22.0 < cuts[16.0] < 28.0

    c16 = mf_corr(1.6, 0.4, 8.0, 0.25)
    c18 = mf_corr(1.81, 0.4, 8.0, 0.25)
    print(f"mean-field r=0.25 gamma=8 h=0.4: correlation {c16:.3f} at k=1.6, {c18:.3f} at k=1.81")
    assert c16 > 0.6 and c18 < 0.2
    # Column-stochastic generator: rates were written into columns, diagonal is minus the column sum.
    # The block above filled Q[dest, src] then overwrote the diagonal from the column sums via sum(0)
    # after zeroing it. Re-check the identity heat = 2 r u z on the stored settings.
    points = [
        (20, 0.0, 0.803407, 50.0, 8.0, 2.4676),
        (20, 1.3, 0.392554, 50.0, 8.0, 1.4546),
        (100, 1.3, 0.368968, 50.0, 8.0, 1.4100),
    ]
    solo = None
    for N, k, u, g, w, Jexp in points:
        heat, z, _ = exchangeable(N, u, k, g)
        assert abs(heat - 2.0 * u * z) < 1e-8, (heat, 2 * u * z)
        J = heat + w * (1.0 - z) / 2.0
        print(f"exchangeable N={N} k={k} heat={heat:.4f} z={z:.4f} J={J:.4f}")
        assert abs(J - Jexp) < 5e-3, (J, Jexp)
        if k == 0.0:
            solo = J
        else:
            assert solo is not None
    heat_alt, z_alt, _ = exchangeable(20, 0.3909, 1.2865, 50.0)
    J_alt = heat_alt + 8.0 * (1.0 - z_alt) / 2.0
    heat_st, z_st, _ = exchangeable(20, 0.392554, 1.3, 50.0)
    J_st = heat_st + 8.0 * (1.0 - z_st) / 2.0
    assert J_alt < J_st, (J_alt, J_st)
    print(f"nearby (u,k)=(0.3909,1.2865) gives J={J_alt:.6f}, below stored J={J_st:.6f}")

    cut100 = 100.0 * (1.0 - 1.4100 / 2.4676)
    print(f"J cut at G=50 w=8 N=100 is {cut100:.1f}%")
    lo, hi = 1.01, 3.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if spinodal_u(mid) > 0.3:
            hi = mid
        else:
            lo = mid
    print(f"spinodal at u=0.3 is k={mid:.4f}")
    assert abs(mid - 1.6530) < 1e-3
    print("ALL COUPLED JUDGE CHECKS PASS")


if __name__ == "__main__":
    main()
