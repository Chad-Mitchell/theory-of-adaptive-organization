#!/usr/bin/env python3
"""K1 of theory/qrecord-price-2026-11-29/PREREG.md: optimal guessing probability by linear program.

For each entry, the uniform record over the listed states. Effects are affine e(x) = a + b.x, valid when
e >= 0 at every vertex of the (inscribed) polytope; a measurement is k effects summing to the unit effect.
P*_guess = max (1/k) sum_i e_i(omega_i). For the ball and the disk the polytope is inscribed and contains the
record's states as vertices, so its valid effects include every effect valid on the round body and the LP
value is an upper bound on the round body's P*_guess. I_min <= ln k + ln P*_guess, and I_max = ln k on a
uniform record of distinct pure states (PREREG C3). Run at nice 19, one thread.
"""
import math
import numpy as np
from scipy.optimize import linprog


def pguess(vertices, states):
    V = np.asarray(vertices, float); S = np.asarray(states, float)
    k, d = S.shape
    nv = k * (1 + d)                      # variables: (a_i, b_i) for each outcome i
    c = np.zeros(nv)
    for i in range(k):                    # maximize (1/k) sum_i a_i + b_i . s_i
        c[i * (1 + d)] = -1.0 / k
        c[i * (1 + d) + 1:(i + 1) * (1 + d)] = -S[i] / k
    A_ub = []; b_ub = []
    for i in range(k):                    # -(a_i + b_i . v) <= 0 at every vertex
        for v in V:
            row = np.zeros(nv); row[i * (1 + d)] = -1.0; row[i * (1 + d) + 1:(i + 1) * (1 + d)] = -v
            A_ub.append(row); b_ub.append(0.0)
    A_eq = []; b_eq = []
    row = np.zeros(nv)                    # sum_i a_i = 1
    for i in range(k): row[i * (1 + d)] = 1.0
    A_eq.append(row); b_eq.append(1.0)
    for j in range(d):                    # sum_i b_i = 0
        row = np.zeros(nv)
        for i in range(k): row[i * (1 + d) + 1 + j] = 1.0
        A_eq.append(row); b_eq.append(0.0)
    r = linprog(c, A_ub=np.array(A_ub), b_ub=b_ub, A_eq=np.array(A_eq), b_eq=b_eq,
                bounds=[(None, None)] * nv, method="highs")
    assert r.status == 0, r.message
    return -r.fun


def polygon(n, phase=0.0):
    return [(math.cos(phase + 2 * math.pi * j / n), math.sin(phase + 2 * math.pi * j / n)) for j in range(n)]


def sphere_points(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]


def bloch(theta, phi=0.0):
    return np.array([math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta)])


entries = []
entries.append(("bit", [(-1.0,), (1.0,)], [(-1.0,), (1.0,)], True))
tri = polygon(3); entries.append(("triangle", tri, tri, True))
for n, name in [(4, "square"), (5, "pentagon"), (6, "hexagon")]:
    P = polygon(n); entries.append((name, P, P, False))
disk = polygon(360); entries.append(("disk (rebit), 3 at 120 deg", disk, polygon(3), False))
# qubit pair with |<a|b>| = 0.6: Bloch angle t with cos^2(t/2) = 0.36
t = 2 * math.acos(0.6)
pair = [bloch(t / 2), bloch(-t / 2)]
trine = [bloch(math.pi / 2, 2 * math.pi * j / 3) for j in range(3)]
tet = [np.array(v) / math.sqrt(3) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
base = sphere_points(4000)
for name, st in [("qubit pair |<a|b>|=0.6", pair), ("qubit trine", trine), ("qubit tetrahedron", tet)]:
    entries.append((name, np.vstack([base, np.array(st)]), st, False))

miss = False
print("%-30s %3s %14s %12s %14s %8s" % ("entry", "k", "P*_guess", "ln k", "I_min bound", "outcome"))
for name, verts, states, simplex in entries:
    k = len(states); p = pguess(verts, states)
    bound = math.log(k) + math.log(p)
    ok = (p >= 1 - 1e-9) if simplex else (p <= 1 - 1e-6)
    miss |= not ok
    print("%-30s %3d %14.10f %12.8f %14.8f %8s" % (name, k, p, math.log(k), bound, "pass" if ok else "MISS"))
print("reference: Helstrom pair 0.9, trine 2/3 = %.10f, tetrahedron 1/2 (round-body values; LP is an upper bound)" % (2 / 3))
print("K1:", "MISS" if miss else "PASS")
