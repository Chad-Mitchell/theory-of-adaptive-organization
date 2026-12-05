#!/usr/bin/env python3
"""Checks for theory/network-floor-2026-12-05/NOTE.md (about 10 s).

Setting: a world x and a memory m in a bipartite jump process. World rates Lx[m][y, x] (x -> y) are FIXED
and may depend on the memory state (the memory steers its world). Memory rates Lm[x][m', m] are free.
Claim: the least total entropy production rate at expected loss <= D is
    Psi(D) = min { S_F(p) : p a joint law on (x, m), world-marginal balance at each x, E_p loss <= D },
S_F(p) = sum over fixed edges of (p_z w - p_z' w_rev) ln(p_z w / (p_z' w_rev)), a convex function of p.
(1) converse at every design: total EP = S_F(p_realized) + memory EP >= S_F(p_realized), and p_realized is
    balanced; (2) achievability: any balanced positive p is realized by memory rates whose own EP -> 0 as
    their traffic grows; (3) S_F is convex; (4) exogenous one-way case: S_F(pi o q) = world EP + F_L(q),
    the FLUX-FLOOR functional (theory/flux-floor-2026-12-04/NOTE.md).
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from bipartite import analyze  # noqa: E402

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")

def SF(p, Lx):
    nx, nm = p.shape; s = 0.0
    for m in range(nm):
        for x in range(nx):
            for y in range(x + 1, nx):
                a = p[x, m] * Lx[m][y, x]; b = p[y, m] * Lx[m][x, y]; s += (a - b) * np.log(a / b)
    return s

def balance(p, Lx):
    nx, nm = p.shape; r = np.zeros(nx)
    for m in range(nm):
        for x in range(nx):
            for y in range(nx):
                if y != x: r[x] += p[y, m] * Lx[m][x, y] - p[x, m] * Lx[m][y, x]
    return r

rng = np.random.default_rng(2026)
print("1. Converse: 3000 random steered worlds and random memories (nx, nm in 2..4)")
gap = np.inf; bal = 0.0
for _ in range(3000):
    nx, nm = rng.integers(2, 5), rng.integers(2, 5)
    Lx = [rng.exponential(size=(nx, nx)) for _ in range(nm)]
    Lm = [rng.exponential(size=(nm, nm)) * rng.exponential(5) for _ in range(nx)]
    for M in Lx + Lm: np.fill_diagonal(M, 0)
    a = analyze(nx, nm, Lx, Lm)
    gap = min(gap, a["sigmaX"] + a["sigmaM"] - SF(a["p"], Lx)); bal = max(bal, np.abs(balance(a["p"], Lx)).max())
print(f"  min(total EP - S_F(p_realized)) = {gap:.3e}; max world-marginal balance residual = {bal:.1e}")
check("total EP >= S_F(p_realized) and p_realized is balanced", gap > -1e-10 and bal < 1e-9)

print("2. Achievability: realize a balanced p with tree-routed memory currents at traffic t")
nx, nm = 3, 3
Lx = [rng.uniform(0.3, 3, size=(nx, nx)) for _ in range(nm)]
for M in Lx: np.fill_diagonal(M, 0)
Lr = [rng.exponential(size=(nm, nm)) * 3 for _ in range(nx)]
for M in Lr: np.fill_diagonal(M, 0)
p = analyze(nx, nm, Lx, Lr)["p"]
def div0(p):
    r = np.zeros((nx, nm))
    for m in range(nm):
        for x in range(nx):
            for y in range(nx):
                if y != x: r[x, m] += p[y, m] * Lx[m][x, y] - p[x, m] * Lx[m][y, x]
    return r
last = None; mem = {}
for t in (1, 10, 100, 1000):
    Lm = []
    for x in range(nx):
        d = div0(p)[x]; M = np.zeros((nm, nm))
        for k in range(nm - 1):
            j = d[:k + 1].sum(); tt = t + abs(j)
            M[k + 1, k] = (tt / 2 + j / 2) / p[x, k]; M[k, k + 1] = (tt / 2 - j / 2) / p[x, k + 1]
        Lm.append(M)
    a = analyze(nx, nm, Lx, Lm); last = a; mem[t] = a['sigmaM']
    print(f"  t={t:4d}: max|p_realized - p| = {np.abs(a['p'] - p).max():.1e}  total EP = {a['sigmaX'] + a['sigmaM']:.6f}  S_F(p) = {SF(p, Lx):.6f}  memory EP = {a['sigmaM']:.6f}")
check("p is realized exactly; memory EP falls as 1/t; total EP -> S_F(p)", 9 < mem[100] / mem[1000] < 11 and last["sigmaX"] + last["sigmaM"] - SF(p, Lx) < 2e-3 and np.abs(last["p"] - p).max() < 1e-10)

print("3. Convexity of S_F: midpoint test on 2000 random pairs of positive joint laws")
worst = np.inf
for _ in range(2000):
    nx, nm = rng.integers(2, 5), rng.integers(2, 4)
    Lx = [rng.exponential(size=(nx, nx)) for _ in range(nm)]
    for M in Lx: np.fill_diagonal(M, 0)
    p1 = rng.dirichlet(np.ones(nx * nm)).reshape(nx, nm); p2 = rng.dirichlet(np.ones(nx * nm)).reshape(nx, nm)
    worst = min(worst, (SF(p1, Lx) + SF(p2, Lx)) / 2 - SF((p1 + p2) / 2, Lx))
check(f"S_F((p1+p2)/2) <= (S_F(p1)+S_F(p2))/2 (min slack {worst:.2e})", worst > -1e-12)

print("4. One-way limit: exogenous world (rates independent of m), p = pi o q")
err = 0.0
for _ in range(500):
    nx, nm = rng.integers(2, 5), rng.integers(2, 4)
    L = rng.uniform(.2, 3, (nx, nx)); np.fill_diagonal(L, 0)        # L[x, y] = rate x -> y
    G = L - np.diag(L.sum(1)); A = G.T.copy(); A[-1] = 1; b = np.zeros(nx); b[-1] = 1; pi = np.linalg.solve(A, b)
    q = rng.dirichlet(np.ones(nm), size=nx); p = pi[:, None] * q
    Lx = [L.T.copy() for _ in range(nm)]                                # Lx[m][y, x] = rate x -> y
    sw = sum((pi[x] * L[x, y] - pi[y] * L[y, x]) * np.log(pi[x] * L[x, y] / (pi[y] * L[y, x])) for x in range(nx) for y in range(x + 1, nx))
    FL = sum(pi[x] * L[x, y] * np.sum(q[x] * np.log(q[x] / q[y])) for x in range(nx) for y in range(nx) if x != y)
    err = max(err, abs(SF(p, Lx) - (sw + FL)))
check(f"S_F(pi o q) = world EP + sum pi_x L_xy KL(q_x||q_y) over 500 random worlds (max error {err:.1e})", err < 1e-10)

print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
