#!/usr/bin/env python3
"""Check for the proof step added to C1 on 29 Nov 2026 (NESTING.md:108, Lemma C1'): if the stationary distribution is the
same at n linearly independent clock vectors, then pi Q_v = 0 for every party v, pi(x_v | x_-v) is proportional to
exp(-beta_v J_v), -log pi is an exact potential for (beta_v J_v), and the chain is reversible; for a weighted potential
game (Theorem N's hierarchy included) that forces beta_v omega_v to be constant on each connected part of the coupling
graph. Contrapositive: a mismatch on a coupled pair makes the stationary distribution depend on the clocks.

CONSISTENCY_CHECK (process/PREREG_GATE.md G2): the author's self-check of the proof step, not preregistered; the step
and this check were independently read on 29 Nov 2026 (PASS WITH FIXES). It checks the statement on random small games; it proves nothing beyond them.

Model: finite games on path move graphs (2 to 4 designs per party), one party moves at a time along one edge, rate
u_v * r(beta_v * dJ_v) with r(z) = min(1, e^-z) (Metropolis) or 1/(1 + e^z) (edge logit); both have the ratio
e^(-beta_v dJ_v) that CA-E needs. Families: (A) Theorem N two- and three-level trees, J_v = omega_v G_v, with
matched beta_v omega_v; (B) the same trees with one coupled pair mismatched; (C) generic games (independent random
cost tables). Each draw is computed at 5 clock vectors (the first is all ones; the others are random positive vectors,
linearly independent with probability one).

Output lines `CHECK <id> OK|FAIL ...` and a final `FAILS <n>`.
Run:  nice -n 19 python3 theory/nesting-2026-11-28/checks/c1_clock_independence.py > c1_clock_independence.out
"""
from __future__ import annotations

import itertools
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

FAILS = 0
TOL_ZERO = 1e-9      # "the same distribution" / "an exact potential"
TOL_MOVE = 1e-6      # "the distribution moves"


def check(name, ok, detail):
    global FAILS
    if not ok:
        FAILS += 1
    print(f"CHECK {name} {'OK' if ok else 'FAIL'} {detail}")


def rate(z, rule):
    return min(1.0, float(np.exp(-z))) if rule == "metropolis" else 1.0 / (1.0 + float(np.exp(z)))


def generators(sizes, J, beta, rule):
    """Q_v for each party (unit clock), states in itertools.product order."""
    states = list(itertools.product(*[range(m) for m in sizes]))
    idx = {s: k for k, s in enumerate(states)}
    S, n = len(states), len(sizes)
    Qs = [np.zeros((S, S)) for _ in range(n)]
    for s in states:
        for v in range(n):
            for d in (-1, 1):
                t = list(s)
                t[v] += d
                if 0 <= t[v] < sizes[v]:
                    t = tuple(t)
                    Qs[v][idx[s], idx[t]] = rate(beta[v] * (J[v][t] - J[v][s]), rule)
    for Q in Qs:
        np.fill_diagonal(Q, -Q.sum(axis=1))
    return states, Qs


def stationary(Q):
    S = Q.shape[0]
    A = np.vstack([Q.T, np.ones(S)])
    b = np.zeros(S + 1)
    b[-1] = 1.0
    return np.linalg.lstsq(A, b, rcond=None)[0]


def tv(p, q):
    return 0.5 * float(np.abs(p - q).sum())


def potential_residual(sizes, J, beta):
    """Max |beta-scaled four-cycle sum| over elementary squares (zero iff an exact potential exists)."""
    n, worst = len(sizes), 0.0
    for s in itertools.product(*[range(m) for m in sizes]):
        for i in range(n):
            for j in range(i + 1, n):
                if s[i] + 1 >= sizes[i] or s[j] + 1 >= sizes[j]:
                    continue
                a, b, c = list(s), list(s), list(s)
                a[i] += 1
                b[j] += 1
                c[i] += 1
                c[j] += 1
                a, b, c = tuple(a), tuple(b), tuple(c)
                cyc = (beta[i] * (J[i][a] - J[i][s]) + beta[j] * (J[j][c] - J[j][a])
                       - beta[i] * (J[i][c] - J[i][b]) - beta[j] * (J[j][b] - J[j][s]))
                worst = max(worst, abs(cyc))
    return worst


def conditional_gibbs_residual(sizes, states, J, beta, p):
    """Max over parties and fibres of |pi(. | x_-v) - exp(-beta_v J_v)/Z| (zero iff pi Q_v = 0 for every v)."""
    idx = {s: k for k, s in enumerate(states)}
    worst = 0.0
    for v in range(len(sizes)):
        others = [range(m) for k, m in enumerate(sizes) if k != v]
        for rest in itertools.product(*others):
            fib = [tuple(list(rest[:v]) + [xv] + list(rest[v:])) for xv in range(sizes[v])]
            pf = np.array([p[idx[s]] for s in fib])
            pf = pf / pf.sum()
            g = np.array([np.exp(-beta[v] * J[v][s]) for s in fib])
            g = g / g.sum()
            worst = max(worst, float(np.abs(pf - g).max()))
    return worst


def tree_game(rng, parents, sizes):
    """Theorem N setting: own term F_u depends on x_u and its ancestors' designs; G_v = sum of F_u over sub(v);
    J_v = omega_v G_v. Returns (J tables, omega, Phi, coupled ancestor-descendant pairs)."""
    n = len(sizes)
    shape = tuple(sizes)

    def ancestors(u):
        out = []
        while parents[u] is not None:
            u = parents[u]
            out.append(u)
        return out

    F = []
    for u in range(n):
        keep = [u] + ancestors(u)
        sub_shape = [sizes[k] if k in keep else 1 for k in range(n)]
        F.append(np.broadcast_to(rng.uniform(0, 2, sub_shape), shape).copy())
    sub = [[u for u in range(n) if u == v or v in ancestors(u)] for v in range(n)]
    G = [sum(F[u] for u in sub[v]) for v in range(n)]
    omega = rng.uniform(0.5, 2.0, n)
    J = [omega[v] * G[v] for v in range(n)]
    pairs = [(a, d) for d in range(n) for a in ancestors(d)]
    return J, omega, sum(F), pairs


TREES = [([None, 0], 2), ([None, 0, 0], 3), ([None, 0, 1], 3)]   # parent of each node; root first


def run_family(rng, family, draws, rule):
    rows = []
    for _ in range(draws):
        parents, n = TREES[int(rng.integers(len(TREES)))]
        sizes = [int(rng.integers(2, 5)) for _ in range(n)]
        if family == "generic":
            J = [rng.uniform(0, 2, tuple(sizes)) for _ in range(n)]
            beta = rng.uniform(0.5, 3.0, n)
            Phi, gamma = None, None
        else:
            J, omega, Phi, pairs = tree_game(rng, parents, sizes)
            gamma = rng.uniform(0.5, 3.0)
            beta = gamma / omega
            if family == "mismatched":
                beta = beta.copy()
                beta[pairs[int(rng.integers(len(pairs)))][1]] *= float(rng.choice([1 / 3, 3.0]))
        states, Qs = generators(sizes, J, beta, rule)
        Jd = [{s: float(Jv[s]) for s in states} for Jv in J]
        us = [np.ones(n)] + [np.exp(rng.uniform(-3, 3, n)) for _ in range(4)]
        pis = [stationary(sum(u[v] * Qs[v] for v in range(n))) for u in us]
        row = dict(
            pot=potential_residual(sizes, Jd, beta),
            move=max(tv(pis[0], q) for q in pis[1:]),
            piQ=max(float(np.abs(pis[0] @ Q).max()) for Q in Qs),
            cond=conditional_gibbs_residual(sizes, states, Jd, beta, pis[0]),
        )
        if family == "matched":
            e = np.array([np.exp(-gamma * Phi[s]) for s in states])
            row["gibbs"] = tv(e / e.sum(), pis[0])
        rows.append(row)
    return rows


def main():
    rng = np.random.default_rng(20261129)
    for rule in ("metropolis", "logit"):
        m = run_family(rng, "matched", 100, rule)
        check(f"C1_{rule}_matched_clock_free", all(r["move"] < TOL_ZERO and r["pot"] < TOL_ZERO for r in m),
              f"draws=100 max_tv_across_clocks={max(r['move'] for r in m):.1e} "
              f"max_tv_to_exp(-gamma*Phi)={max(r['gibbs'] for r in m):.1e} "
              f"max_|pi*Q_v|={max(r['piQ'] for r in m):.1e} max_cond_gibbs={max(r['cond'] for r in m):.1e}")
        for fam in ("mismatched", "generic"):
            rows = run_family(rng, fam, 100, rule)
            ok = all(r["pot"] > TOL_ZERO and r["move"] > TOL_MOVE and r["piQ"] > TOL_MOVE and r["cond"] > TOL_MOVE
                     for r in rows)
            check(f"C1_{rule}_{fam}_moves", ok,
                  f"draws=100 min_tv_across_clocks={min(r['move'] for r in rows):.2e} "
                  f"median={float(np.median([r['move'] for r in rows])):.2e} "
                  f"min_|pi*Q_v|={min(r['piQ'] for r in rows):.2e} min_cond_gibbs={min(r['cond'] for r in rows):.2e} "
                  f"min_|cycle_sum|={min(r['pot'] for r in rows):.2e}")
            allrows = m + rows
            agree = sum((r["move"] < TOL_ZERO) == (r["pot"] < TOL_ZERO) for r in allrows)
            check(f"C1_{rule}_{fam}_iff", agree == len(allrows),
                  f"clock-free <=> beta-scaled exact potential, matched 100 + {fam} 100: {agree}/{len(allrows)}")
    print(f"FAILS {FAILS}")


if __name__ == "__main__":
    main()
