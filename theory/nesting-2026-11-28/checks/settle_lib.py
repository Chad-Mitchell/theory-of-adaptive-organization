"""Helpers for settle_checks.py (SETTLE_MISMATCH.md): finite product move graphs, one party moving at a time,
rates u_i * phi(gamma_i * (J(y) - J(z))) with phi(s)/phi(-s) = e^{-s} (Metropolis, logit, Moran N=8)."""
import itertools
import numpy as np


def phi(rule, s):
    s = float(s)
    if rule == "metropolis":
        return 1.0 if s <= 0 else float(np.exp(-s))
    if rule == "logit":
        return float(1.0 / (1.0 + np.exp(s))) if s < 700 else 0.0
    if rule == "moran8":
        n = 8
        a = -s / (n - 1)
        if abs(a) < 1e-12:
            return 1.0 / n
        if a > 0:
            return float(-np.expm1(-a) / -np.expm1(-n * a))
        b = -a
        return float(np.exp(-(n - 1) * b) * -np.expm1(-b) / -np.expm1(-n * b))
    raise ValueError(rule)


def party_edges(m, kind):
    if kind == "path":
        return [(a, a + 1) for a in range(m - 1)] + [(a + 1, a) for a in range(m - 1)]
    if kind == "complete":
        return [(a, b) for a in range(m) for b in range(m) if a != b]
    raise ValueError(kind)


class Chain:
    def __init__(self, J, gam, u, kinds, rule="metropolis"):
        self.J = np.asarray(J, float)
        self.sizes = self.J.shape
        self.n = len(self.sizes)
        self.gam = np.asarray(gam, float)
        self.u = np.asarray(u, float)
        self.rule = rule
        self.states = list(itertools.product(*[range(m) for m in self.sizes]))
        self.idx = {s: k for k, s in enumerate(self.states)}
        S = len(self.states)
        self.S = S
        self.Jv = np.array([self.J[s] for s in self.states])
        self.Q = np.zeros((S, S))
        self.party = -np.ones((S, S), int)
        for i in range(self.n):
            for (a, b) in party_edges(self.sizes[i], kinds[i]):
                for s in self.states:
                    if s[i] != a:
                        continue
                    t = list(s)
                    t[i] = b
                    k, l = self.idx[s], self.idx[tuple(t)]
                    self.Q[k, l] = self.u[i] * phi(rule, self.gam[i] * (self.Jv[l] - self.Jv[k]))
                    self.party[k, l] = i
        self.nbrs = [list(np.nonzero(self.party[k] >= 0)[0]) for k in range(S)]
        self.r = self.Q.sum(1)
        self.xs = int(np.argmin(self.Jv))

    def pi(self):
        return gth_pi(self.Q)

    def single_basin(self):
        """H1: every state other than the global minimizer has a strictly better unilateral move."""
        return all(k == self.xs or any(self.Jv[y] < self.Jv[k] for y in self.nbrs[k]) for k in range(self.S))

    def has_unilateral_tie(self):
        return any(self.Jv[y] == self.Jv[k] for k in range(self.S) for y in self.nbrs[k])


def gth_pi(Q):
    """Grassmann-Taksar-Heyman stationary distribution of a rate matrix (off-diagonal part Q)."""
    A = np.array(Q, float).copy()
    np.fill_diagonal(A, 0)
    S = A.shape[0]
    for k in range(S - 1, 0, -1):
        s = A[k, :k].sum()
        A[:k, :k] += np.outer(A[:k, k], A[k, :k]) / s
        A[:k, k] /= s
    p = np.zeros(S)
    p[0] = 1.0
    for k in range(1, S):
        p[k] = p[:k] @ A[:k, k]
    return p / p.sum()


def in_trees(ch, root):
    """All spanning in-trees rooted at root, as parent arrays (parent[root] = -1)."""
    others = [z for z in range(ch.S) if z != root]
    for choice in itertools.product(*[ch.nbrs[z] for z in others]):
        par = [-1] * ch.S
        for z, y in zip(others, choice):
            par[z] = y
        ok = True
        for z in others:
            seen = 0
            w = z
            while w != root and seen <= ch.S:
                w = par[w]
                seen += 1
            if w != root:
                ok = False
                break
        if ok:
            yield par


def lemma0_ratio(ch, x):
    """Tree form of Lemma 0: E_T[exp(sum over the x -> x* path in T of gamma_i * dJ)], T ~ prod q over in-trees at x*."""
    xs = ch.xs
    num = 0.0
    den = 0.0
    for par in in_trees(ch, xs):
        w = 1.0
        for z in range(ch.S):
            if z != xs:
                w *= ch.Q[z, par[z]]
        s = 0.0
        z = x
        while z != xs:
            y = par[z]
            s += ch.gam[ch.party[z, y]] * (ch.Jv[y] - ch.Jv[z])
            z = y
        num += w * np.exp(s)
        den += w
    return num / den


def s1_functionals(ch):
    """U (minimal Feynman-Kac solution; inf if the tilted kernel is not transient) and M of Theorem S1."""
    xs = ch.xs
    S = ch.S
    others = [z for z in range(S) if z != xs]
    gmin, gmax = ch.gam.min(), ch.gam.max()
    P = ch.Q / ch.r[:, None]
    D = ch.Jv[None, :] - ch.Jv[:, None]
    mask = ch.party >= 0
    delta = np.zeros((S, S))
    eta = np.zeros((S, S))
    delta[mask] = ch.gam[ch.party[mask]] - gmin
    eta[mask] = gmax - ch.gam[ch.party[mask]]
    Pt = P * np.exp(delta * np.maximum(D, 0))
    Pss = Pt[np.ix_(others, others)]
    rho = float(np.max(np.abs(np.linalg.eigvals(Pss))))
    if rho < 1 - 1e-12:
        U = np.linalg.solve(np.eye(len(others)) - Pss, Pt[others, xs])
    else:
        U = np.full(len(others), np.inf)
    c = (P * eta * np.maximum(D, 0)).sum(1)[others]
    M = np.linalg.solve(np.eye(len(others)) - P[np.ix_(others, others)], c)
    return others, U, M


def path_extremes(ch, x):
    """Max and min over self-avoiding paths x -> x* of sum gamma_i * dJ (Maes-Netocny 2013, Cor. II.2 form)."""
    xs = ch.xs
    best = [-np.inf, np.inf]

    def dfs(z, s, seen):
        if z == xs:
            best[0] = max(best[0], s)
            best[1] = min(best[1], s)
            return
        for y in ch.nbrs[z]:
            if y not in seen:
                seen.add(y)
                dfs(y, s + ch.gam[ch.party[z, y]] * (ch.Jv[y] - ch.Jv[z]), seen)
                seen.discard(y)

    dfs(x, 0.0, {x})
    return best[0], best[1]


def descent_length(ch):
    """l(z): number of steps in the longest strictly descending unilateral path from z (l(x*) = 0 under H1)."""
    order = np.argsort(ch.Jv, kind="stable")
    ell = np.zeros(ch.S, int)
    for z in order:
        lower = [ell[y] + 1 for y in ch.nbrs[z] if ch.Jv[y] < ch.Jv[z]]
        ell[z] = max(lower) if lower else 0
    return ell


def s3_constants(ch):
    """eps0 = max U(z)/D(z), eps1 = max E(z)/D(z) over z != x*, as in Corollary S3'."""
    gmin = ch.gam.min()
    e0 = e1 = 0.0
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
        e0 = max(e0, Up / D)
        e1 = max(e1, E / D)
    return e0, e1


def resistance(ch, c, z, y):
    return c[ch.party[z, y]] * max(ch.Jv[y] - ch.Jv[z], 0.0)


def stochastic_potential(ch, c):
    """SP_c(x) = min over in-trees at x of the summed resistances c_i (J(y) - J(z))_+ (enumeration)."""
    sp = np.zeros(ch.S)
    for x in range(ch.S):
        best = np.inf
        for par in in_trees(ch, x):
            s = sum(resistance(ch, c, z, par[z]) for z in range(ch.S) if z != x)
            best = min(best, s)
        sp[x] = best
    return sp


def zero_resistance_recurrent(ch):
    """States in closed communicating classes of the zero-resistance chain (moves with dJ <= 0, ties included)."""
    S = ch.S
    reach = np.eye(S, dtype=bool)
    for z in range(S):
        for y in ch.nbrs[z]:
            if ch.Jv[y] <= ch.Jv[z]:
                reach[z, y] = True
    for k in range(S):
        reach |= reach[:, [k]] & reach[[k], :]
    return [z for z in range(S) if all(reach[y, z] for y in range(S) if reach[z, y])]
