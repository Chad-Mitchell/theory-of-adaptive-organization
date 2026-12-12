#!/usr/bin/env python3
"""Checks for CLASSICAL_VS_QUANTUM_TRACKING.md (telegraph tracking at a bath-rate cap, r = 1, Gamma = 4).

Recomputes, from the closed forms in the note:
  * the reset-only (detailed-balance jump) floor J(z) = 2 r z atanh((1 + a) z), a = 2 r / Gamma;
  * the one-bit escape-budget value E0(z) = r z ln((1 + z) / (1 - (1 + a) z));
  * the finite qubit example (s = t = 1/2, omega = Gamma): z = sqrt(103)/54, Q = 5 ln 3 / 54, by solving the
    stationary Bloch equations as a linear system;
  * the best qubit at free frequency under the decay budget (Q_R) and the escape budget (Q_E);
  * the information floor L(z) = 2 r z atanh(z), which bounds classical and quantum memories alike;
  * the rigorous finite classical-rotor certificate: contrast and heat bounds for (b, M, V) = (0.20, 16, 10^4) and
    (0.1907, 512, 10^5), both beating the best decay-budget qubit at z*
    and the second also beating the best escape-budget qubit.
Exit 0 and "ALL TRACKING CHECKS PASS" when every check holds.
"""
import math
import sys

import numpy as np
from scipy.optimize import minimize_scalar

r, G = 1.0, 4.0
a, c = 2 * r / G, r / G
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok:
        FAILS.append(name)


def J(z):
    return 2 * r * z * math.atanh((1 + a) * z)


def E0(z):
    return r * z * math.log((1 + z) / (1 - (1 + a) * z))


def L(z):
    return 2 * r * z * math.atanh(z)


def envelope(z, budget):
    if budget == "R":
        T = lambda l: z * z / l + a * l
    else:
        T = lambda l: (z * z / l + c * l) / (1 - c * l)

    def f(l):
        t = T(l)
        return 2 * r * l * math.atanh(t) if 0 <= t < 1 else math.inf

    grid = np.linspace(z * 1e-3, z, 20001)
    vals = [f(l) for l in grid]
    i = int(np.argmin(vals))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    res = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-14})
    return min(res.fun, vals[i])


def qubit(s, t, w):
    """Stationary Bloch vectors for axes n_+- = (sqrt(1-s^2), +-s, 0), Gibbs bias t, gamma = delta = Gamma."""
    cth = math.sqrt(1 - s * s)
    ns = [np.array([cth, s, 0.0]), np.array([cth, -s, 0.0])]
    om = w * G
    M = np.zeros((6, 6))
    b = np.zeros(6)
    for i in range(2):
        n = ns[i]
        P = np.outer(n, n)
        W = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
        M[3 * i:3 * i + 3, 3 * i:3 * i + 3] = -G * P - G * (np.eye(3) - P) + om * W - r * np.eye(3)
        M[3 * i:3 * i + 3, 3 * (1 - i):3 * (1 - i) + 3] = r * np.eye(3)
        b[3 * i:3 * i + 3] = -G * t * n
    v = np.linalg.solve(M, b)
    vp, vm = v[:3], v[3:]
    z = np.linalg.norm(vp - vm) / 2
    Q = np.mean([G * (t - ns[i] @ [vp, vm][i]) * math.atanh(t) for i in range(2)])
    return z, Q


zs = math.sqrt(103) / 54
z, Q = qubit(0.5, 0.5, 1.0)
check("finite qubit example: z = sqrt(103)/54 and Q = 5 ln3/54", abs(z - zs) < 1e-12 and abs(Q - 5 * math.log(3) / 54) < 1e-12,
      "z=%.11f Q=%.11f" % (z, Q))

expected = {  # contrast: (J, E0, Q_R, Q_E, L), rounded to 1e-10 or better in the note
    zs: (0.10891629982, 0.09460800936, 0.08399468915, 0.08157076276, 0.07149458377),
    0.222: (0.15371219489, 0.13441080883, 0.12156306503, 0.11756523689, 0.10023691065),
}
for zz, (j0, e0, qr0, qe0, l0) in expected.items():
    got = (J(zz), E0(zz), envelope(zz, "R"), envelope(zz, "E"), L(zz))
    ok = all(abs(x - y) < 2e-10 for x, y in zip(got, (j0, e0, qr0, qe0, l0)))
    check("floors at z=%.11f" % zz, ok, "J=%.11f E0=%.11f Q_R=%.11f Q_E=%.11f L=%.11f" % got)
    check("ordering at z=%.5f: L < Q_E < Q_R < J" % zz, got[4] < got[3] < got[2] < got[0])

# Rigorous finite rotor certificate (note section 3): contrast >= t - e, heat <= 2 r b (t + e),
# e = (2r/Gamma) (t/M + exp(2 lambda / V) - 1), lambda = Gamma + r, t = tanh b.
# The first device beats the best qubit under the decay budget only; the second beats it under both budgets.
for b, M, V, tv_lo, q_hi, beats_e in ((0.20, 16, 10000, 0.19070709, 0.08161743, False),
                                      (0.1907, 512, 100000, 0.18818743, 0.07195319, True)):
    t = math.tanh(b)
    e = (2 * r / G) * (t / M + math.expm1(2 * (G + r) / V))
    lo, hi = t - e, 2 * r * b * (t + e)
    check("rotor certificate b=%g M=%d V=%d" % (b, M, V),
          lo >= tv_lo - 1e-8 and hi <= q_hi + 1e-8 and lo > zs and hi < envelope(zs, "R") and (hi < envelope(zs, "E")) == beats_e,
          "contrast >= %.8f heat <= %.8f (best qubit: decay budget %.8f, escape budget %.8f)"
          % (lo, hi, envelope(zs, "R"), envelope(zs, "E")))

print("FAILS %d" % len(FAILS))
if FAILS:
    sys.exit(1)
print("ALL TRACKING CHECKS PASS")
