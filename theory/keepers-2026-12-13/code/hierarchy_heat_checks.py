"""Symmetric relay chain: identities, stored profiles, equal-rate comparison, a sign-bias search, one tree.

Run from anywhere:
  python3 theory/keepers-2026-12-13/code/hierarchy_heat_checks.py
"""
import math
import numpy as np
from scipy.optimize import minimize

R = 1.0

# Profiles found by constrained minimization (softmax on the log-deficit, free speed).
# F = ln(repair/spoil), G = repair+spoil. End correlation is held at 1/2 by construction
# of the search; the script recomputes it.
CERT = {
    8: (
        [5.880481367447235, 8.632299444483586, 8.182808944469063, 7.853653908138927,
         7.401668291122037, 7.057053888023584, 6.253838500626158, 4.292442950852099],
        [2.869037679732294, 48469.20466931609, 70.96375049795557, 2733.288831149106,
         45.10860303004979, 3168.879093833008, 38.87058503796708, 32222.947995570168],
        36.67488019491918,
    ),
    16: (
        [6.92481242603397, 10.899348970318936, 10.65516358077793, 10.559639120937849,
         10.468560131243098, 10.3001642740374, 10.153645792194355, 10.021255386499897,
         9.722663444271983, 9.538119024772024, 9.30697114709008, 9.115155896153649,
         8.924471517930955, 8.747479199674899, 8.745224014711082, 5.303091628606808],
        [2.461057789828473, 908.0581224166494, 457.41361987983976, 447.89878831046565,
         437.7011039168673, 433.99101896001184, 366.81160084245, 347.40895344635396,
         343.6879290244921, 267.9961655119342, 278.1878647495164, 218.73235691472132,
         219.97165077702456, 220.9941014278059, 361.14478587871304, 20809342.932413533],
        90.87971156370838,
    ),
}

# Depth-2 binary tree, branching 2, world at the root. Level sizes 2 and 4.
TREE_G = np.array([5.03311109, 6.75524198e9])
TREE_M = np.array([0.94977329, 0.73563268])


def artanh(m):
    return 0.5 * np.log((1.0 + m) / (1.0 - m))


def chain_heat(Gamma, m, r=R):
    """Exact two-point heat and end correlation. Gamma, m length L for relays 1..L."""
    Gamma = np.asarray(Gamma, dtype=float)
    m = np.asarray(m, dtype=float)
    L = len(Gamma)
    if np.any(m >= 1.0) or np.any(m <= -1.0):
        raise ValueError("m out of (-1,1)")
    G0 = np.ones(L + 1)
    for k in range(1, L + 1):
        G0[k] = Gamma[k - 1] * m[k - 1] / (Gamma[k - 1] + 2.0 * r) * G0[k - 1]
    prev = np.zeros(L + 1)
    prev[0] = 1.0
    heat = np.zeros(L)
    for k in range(1, L + 1):
        col = np.zeros(L + 1)
        col[k] = 1.0
        col[0] = G0[k]
        for j in range(1, k):
            left = 1.0 if j == k - 1 else prev[j]
            col[j] = (
                Gamma[k - 1] * m[k - 1] * left + Gamma[j - 1] * m[j - 1] * col[j - 1]
            ) / (Gamma[j - 1] + Gamma[k - 1])
        zeta = col[k - 1]
        heat[k - 1] = Gamma[k - 1] * (m[k - 1] - zeta) * float(artanh(m[k - 1]))
        prev = col
    return float(heat.sum()), float(G0[L]), heat


def from_FG(F, G):
    F = np.asarray(F, dtype=float)
    G = np.asarray(G, dtype=float)
    m = np.tanh(F / 2.0)
    return chain_heat(G, m)


def ctmc_heat(Gamma, m, r=R):
    Gamma = np.asarray(Gamma, dtype=float)
    m = np.asarray(m, dtype=float)
    alpha = Gamma * (1.0 + m) / 2.0
    beta = Gamma * (1.0 - m) / 2.0
    L = len(Gamma)
    n = L + 1
    N = 1 << n
    Q = np.zeros((N, N))
    for s in range(N):
        Q[s ^ 1, s] += r
        Q[s, s] -= r
        for i in range(1, n):
            agree = ((s >> i) & 1) == ((s >> (i - 1)) & 1)
            rate = beta[i - 1] if agree else alpha[i - 1]
            Q[s ^ (1 << i), s] += rate
            Q[s, s] -= rate
    A = Q.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    pi = np.linalg.solve(A, rhs)
    pi = np.clip(pi, 0.0, None)
    pi /= pi.sum()
    heat = 0.0
    for s in range(N):
        for i in range(1, n):
            agree = ((s >> i) & 1) == ((s >> (i - 1)) & 1)
            rate = beta[i - 1] if agree else alpha[i - 1]
            rev = alpha[i - 1] if agree else beta[i - 1]
            heat += pi[s] * rate * math.log(rate / rev)
    z = 0.0
    for s in range(N):
        s0 = 1.0 if s & 1 else -1.0
        sL = 1.0 if (s >> L) & 1 else -1.0
        z += pi[s] * s0 * sL
    return heat, z


def equal_rate(L, z_target=0.5, r=R):
    """Penalty search for a common (Gamma, m). A shortfall below the target is penalized, but a small shortfall can remain. The returned point is not a feasible optimum at correlation 1/2."""

    def objective(x):
        Gamma = math.exp(x[0])
        ath = math.exp(x[1])
        m = math.tanh(ath)
        H, Z, _ = chain_heat(np.full(L, Gamma), np.full(L, m), r)
        gap = z_target - Z
        return H + (1.0e6 * gap * gap if gap > 0 else 0.0)

    x0 = np.array([math.log(max(2.0, L)), 0.5 * math.log(L) + 0.5])
    res = minimize(objective, x0, method="Nelder-Mead",
                   options={"xatol": 1e-12, "fatol": 1e-12, "maxiter": 4000})
    Gamma = math.exp(res.x[0])
    m = math.tanh(math.exp(res.x[1]))
    H, Z, _ = chain_heat(np.full(L, Gamma), np.full(L, m), r)
    return H, Z, Gamma, m


def asym_ctmc(rates, r=R):
    """Sign-dependent relays. rates[i] = (repair+, spoil+, repair-, spoil-)."""
    L = len(rates)
    n = L + 1
    N = 1 << n
    Q = np.zeros((N, N))
    for s in range(N):
        Q[s ^ 1, s] += r
        Q[s, s] -= r
        for i in range(1, n):
            parent = (s >> (i - 1)) & 1
            child = (s >> i) & 1
            ap, bp, am, bm = rates[i - 1]
            if parent == 1 and child == 0:
                rate = ap
            elif parent == 1 and child == 1:
                rate = bp
            elif parent == 0 and child == 1:
                rate = am
            else:
                rate = bm
            Q[s ^ (1 << i), s] += rate
            Q[s, s] -= rate
    A = Q.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    pi = np.linalg.solve(A, rhs)
    pi = np.clip(pi, 0.0, None)
    pi /= pi.sum()
    heat = 0.0
    for s in range(N):
        for i in range(1, n):
            parent = (s >> (i - 1)) & 1
            child = (s >> i) & 1
            ap, bp, am, bm = rates[i - 1]
            if parent == 1 and child == 0:
                rate, rev = ap, bp
            elif parent == 1 and child == 1:
                rate, rev = bp, ap
            elif parent == 0 and child == 1:
                rate, rev = am, bm
            else:
                rate, rev = bm, am
            if rate > 1e-18 and rev > 1e-18:
                heat += pi[s] * rate * math.log(rate / rev)
    z = 0.0
    for s in range(N):
        s0 = 1.0 if s & 1 else -1.0
        sL = 1.0 if (s >> L) & 1 else -1.0
        z += pi[s] * s0 * sL
    return heat, z


def sym_rates(F, G):
    m = math.tanh(F / 2.0)
    a = G * (1.0 + m) / 2.0
    b = G * (1.0 - m) / 2.0
    return (a, b, a, b)


def search_L3():
    """Fixed-seed search. Symmetric rates, then sign-dependent rates. Chain length 3."""
    rng = np.random.default_rng(1)

    def pack(x, sign_dependent):
        rates = []
        if sign_dependent:
            for i in range(3):
                rates.append(tuple(np.exp(np.clip(x[4 * i:4 * i + 4], -8, 12))))
        else:
            for i in range(3):
                F = float(np.clip(x[2 * i], 0.2, 20))
                G = math.exp(float(np.clip(x[2 * i + 1], -2, 12)))
                rates.append(sym_rates(F, G))
        return rates

    def obj(x, sign_dependent, z=0.5):
        H, Z = asym_ctmc(pack(x, sign_dependent))
        gap = z - Z
        return H + (2.0e4 * gap * gap if gap > 0 else 0.0)

    def run(sign_dependent, nstart):
        best = None
        for _ in range(nstart):
            if sign_dependent:
                x0 = rng.normal(0.0, 0.5, size=12)
                x0[0::4] += 1.0
                x0[2::4] += 1.0
                x0[1::4] -= 2.0
                x0[3::4] -= 2.0
            else:
                x0 = rng.normal(0.0, 0.3, size=6)
                x0[0::2] += 2.0
                x0[1::2] += math.log(6.0)
            res = minimize(lambda x, sd=sign_dependent: obj(x, sd), x0, method="Nelder-Mead",
                           options={"maxiter": 1200, "xatol": 1e-8, "fatol": 1e-8})
            H, Z = asym_ctmc(pack(res.x, sign_dependent))
            if Z >= 0.49 and (best is None or H < best[0]):
                best = (H, Z)
        return best

    return run(False, 6), run(True, 8)


def boxed_construction(L, speed_factor=4.0, alpha=0.02):
    """Explicit profile from the Dec 12 derivation: common speed G = speed_factor * L,
    copy bias x = exp(-λ)/λ on all but the last two relays. λ = ln(G sqrt(L))."""
    G = speed_factor * L
    lam = math.log(G * math.sqrt(L))
    x = np.full(L, math.exp(-lam) / lam)
    x[-2] = 1.0 / G
    x[-1] = alpha
    q = np.clip(np.exp(-x), 1e-8, 1.0 - 1e-12)
    H, Z, _ = chain_heat(np.full(L, float(G)), q)
    lead = (1.0 - 1.0 / L) * lam + (1.0 - 2.0 / L) * math.log(lam)
    return H / L, Z, lead, lam


def main():
    rng = np.random.default_rng(0)
    for L in (1, 2, 3):
        for _ in range(4):
            Gamma = rng.uniform(0.4, 6.0, size=L)
            m = rng.uniform(0.05, 0.9, size=L)
            h1, z1, _ = chain_heat(Gamma, m)
            h2, z2 = ctmc_heat(Gamma, m)
            # product formula, separate from the heat
            prod = 1.0
            for g, mm in zip(Gamma, m):
                prod *= g * mm / (g + 2.0 * R)
            assert abs(h1 - h2) < 1e-8, (L, h1, h2)
            assert abs(z1 - z2) < 1e-8, (L, z1, z2)
            assert abs(z1 - prod) < 1e-12, (z1, prod)
    print("identity checks: two-point heat matches the master equation; end correlation is the product")

    for L, (F, G, Hexp) in CERT.items():
        H, Z, _ = from_FG(F, G)
        assert abs(Z - 0.5) < 1e-9, (L, Z)
        assert abs(H - Hexp) < 1e-6, (L, H, Hexp)
        Hu, Zu, Gu, mu = equal_rate(L)
        assert abs(Zu - 0.5) < 5e-3, (L, Zu)
        assert Hu > H + 5.0, (L, Hu, H)
        per = Hu / L
        form = math.log(Gu) + 0.5 * math.log(L) + math.log(math.log(Gu * math.sqrt(L)))
        print(f"L={L} profile heat {H:.6f} at Z={Z:.6f}; equal-rate heat {Hu:.4f} "
              f"(Gamma={Gu:.3f}); equal-rate per stage minus ln(G)+0.5 ln L+ln ln(G sqrt(L)) = {per - form:.3f}")

    (Hs, Zs), (Ha, Za) = search_L3()
    print(f"L=3 symmetric search heat {Hs:.4f} at Z={Zs:.4f}; sign-dependent search heat {Ha:.4f} at Z={Za:.4f}")
    assert Zs >= 0.49 and Za >= 0.49
    assert Ha + 0.2 >= Hs, (Hs, Ha)

    weights = np.array([2.0, 4.0])
    heat, Z, stage = chain_heat(TREE_G, TREE_M)
    total = float(np.dot(weights, stage))
    assert abs(Z - 0.5) < 1e-6, Z
    assert abs(total - 9.913) < 0.01, total
    quoted = math.log(2) / (2 - 1) + math.log(math.log(2)) / (2 * (2 - 1))
    print(f"binary tree depth 2 total heat {total:.4f} at Z={Z:.4f}; "
          f"quoted structural expression at L=2, b=2 is {quoted:.3f}")
    prev = None
    for L in (64, 256, 1024):
        per, Zb, lead, lam = boxed_construction(L)
        resid = per - lead
        print(f"speed box G=4L L={L} per-stage {per:.4f} Z={Zb:.4f} "
              f"lead {lead:.4f} remainder {resid:.3f}")
        assert Zb > 0.5
        assert 0.5 < resid < 2.5
        if prev is not None:
            assert resid - prev < 0.4
        prev = resid
    print("ALL HIERARCHY CHECKS PASS")


if __name__ == "__main__":
    main()
