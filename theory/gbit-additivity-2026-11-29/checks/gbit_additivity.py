#!/usr/bin/env python3
"""Polytope rows and positive control of theory/gbit-additivity-2026-11-29/PREREG.md (section 4).

I_min = max over measurements of I(W;M). I(W;M) is convex in p(m|w) and unchanged by merging proportional
outcomes, so the maximum is at a vertex of {c >= 0 : sum_j c_j r_j = u}, r_j the extreme rays of the effect
cone. Every subset of rays of size <= dim is solved; nonnegative exact solutions are kept (a superset of the
vertices, all of them valid measurements), and I(W;M) is evaluated on each. Run at nice 19, one thread.
"""
import itertools
import math
import numpy as np
from scipy.spatial import ConvexHull

TOL_C = 1e-10


def measurements(R, u):
    n, D = R.shape
    found = []
    for k in range(1, D + 1):
        combos = list(itertools.combinations(range(n), k))
        for s in range(0, len(combos), 100000):
            idx = np.array(combos[s:s + 100000])
            A = np.transpose(R[idx], (0, 2, 1))              # (B, D, k)
            c = np.einsum("bkd,d->bk", np.linalg.pinv(A), u)
            res = np.abs(np.einsum("bdk,bk->bd", A, c) - u).max(axis=1)
            ok = (res < 1e-9) & (c.min(axis=1) > -TOL_C)
            for b in np.nonzero(ok)[0]:
                cc = np.zeros(n); cc[idx[b]] = np.clip(c[b], 0, None)
                found.append(cc)
    M = np.unique(np.round(np.array(found), 12), axis=0)
    assert np.abs(M @ R - u).max() < 1e-8
    return M


def mi(P, p):
    """P[m, w] = p(m|w); p prior."""
    joint = P * p[None, :]
    pm = joint.sum(axis=1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(joint > 0, joint * np.log(joint / (pm * p[None, :])), 0.0)
    return t.sum()


def imin(M, R, states, p):
    E = R @ np.asarray(states).T                              # E[j, w] = r_j . s_w
    best = 0.0
    for c in M:
        P = c[:, None] * E
        keep = P.sum(axis=1) > 0
        best = max(best, mi(P[keep], p))
    return best


# one gbit: s = (1, x, y)
R1 = np.array([[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1]], float)
u1 = np.array([1.0, 0, 0])
verts = [np.array([1.0, a, b]) for a in (1, -1) for b in (1, -1)]
prodv = [np.kron(a, b) for a in verts for b in verts]
u2 = np.kron(u1, u1)
R2max = np.array([np.kron(a, b) for a in R1 for b in R1])
# minimal tensor product: facets of conv{product vertex pairs}, in coordinates s1 (x) s2 (first entry is 1)
Z = np.array([v[1:] for v in prodv])
hull = ConvexHull(Z)
rays = []
for eq in hull.equations:                                     # n.z + b <= 0 inside  ->  e(s) = -(b, n).s >= 0
    r = -np.r_[eq[-1], eq[:-1]]
    r = r / np.abs(r).max()
    if not any(np.allclose(r, q, atol=1e-9) for q in rays):
        rays.append(r)
R2min = np.array(rays)
assert (np.array(prodv) @ R2min.T).min() > -1e-9

print("rays: one gbit %d; maximal product %d; minimal product %d (locked: 24)" % (len(R1), len(R2max), len(R2min)))
M1 = measurements(R1, u1)
M2max = measurements(R2max, u2)
M2min = measurements(R2min, u2)
print("measurements enumerated: one gbit %d, maximal %d, minimal %d" % (len(M1), len(M2max), len(M2min)))

miss = len(R2min) != 24
records = {
    "G1": ([(1, 1), (1, -1), (-1, 1), (-1, -1)], [0.25] * 4),
    "G2": ([(0.6, 0.2), (-0.2, 0.5)], [0.5, 0.5]),
    "G3": ([(1, 0), (-0.5, 0.8), (-0.5, -0.8)], [0.5, 0.3, 0.2]),
}
for name, (pts, pr) in records.items():
    s = [np.array([1.0, a, b]) for a, b in pts]; p = np.array(pr)
    i1 = imin(M1, R1, s, p)
    s2 = [np.kron(a, b) for a in s for b in s]; p2 = np.kron(p, p)
    for label, M, R in (("minimal", M2min, R2min), ("maximal", M2max, R2max)):
        i2 = imin(M, R, s2, p2)
        d = i2 - 2 * i1
        kind = "additive" if abs(d) <= 1e-9 else ("superadditive" if d > 0 else "subadditive")
        miss |= kind != "additive"
        print("%s %-8s I1=%.12f I2=%.12f I2-2I1=%+.2e %s" % (name, label, i1, i2, d, kind))

# classical bits: one bit = segment with vertices (1,0),(0,1) in coordinates (p0, p1); rays = coordinate functionals
Rc = np.eye(2); uc = np.ones(2); Rc2 = np.array([np.kron(a, b) for a in Rc for b in Rc]); uc2 = np.ones(4)
Mc1 = measurements(Rc, uc); Mc2 = measurements(Rc2, uc2)
for name, (st, pr) in {"C1": ([(0.9, 0.1), (0.1, 0.9)], [0.5, 0.5]), "C2": ([(0.8, 0.2), (0.3, 0.7)], [0.7, 0.3])}.items():
    s = [np.array(v) for v in st]; p = np.array(pr)
    i1 = imin(Mc1, Rc, s, p); i2 = imin(Mc2, Rc2, [np.kron(a, b) for a in s for b in s], np.kron(p, p))
    d = i2 - 2 * i1; kind = "additive" if abs(d) <= 1e-9 else ("superadditive" if d > 0 else "subadditive")
    miss |= kind != "additive"
    print("%s classical I1=%.12f I2=%.12f I2-2I1=%+.2e %s" % (name, i1, i2, d, kind))

# positive control: CHSH-correlated record (not a product record)
def chsh(v):
    x1, y1, x2, y2 = v
    return x1 * x2 + x1 * y2 + y1 * x2 - y1 * y2
plus, minus = [], []
for x1, y1, x2, y2 in itertools.product((1, -1), repeat=4):
    st = np.kron([1.0, x1, y1], [1.0, x2, y2])
    (plus if chsh((x1, y1, x2, y2)) == 2 else minus).append(st)
w0 = np.mean(plus, axis=0); w1 = np.mean(minus, axis=0); pc = np.array([0.5, 0.5])
cmin = imin(M2min, R2min, [w0, w1], pc); cmax = imin(M2max, R2max, [w0, w1], pc)
marg = [np.array([w[0], w[3], w[6]]) for w in (w0, w1)]       # copy-1 marginal: contract copy 2 with u
marg2 = [np.array([w[0], w[1], w[2]]) for w in (w0, w1)]
m1 = imin(M1, R1, marg, pc); m2 = imin(M1, R1, marg2, pc)
okc = abs(cmin - math.log(2)) <= 1e-9 and cmax <= math.log(2) - 1e-3 and m1 <= 1e-12 and m2 <= 1e-12
miss |= not okc
print("control CHSH record: minimal I=%.12f (ln2=%.12f), maximal I=%.12f, copy1 alone %.1e, copy2 alone %.1e: %s"
      % (cmin, math.log(2), cmax, m1, m2, "pass" if okc else "MISS"))
print("POLYTOPE ROWS:", "MISS" if miss else "PASS")
