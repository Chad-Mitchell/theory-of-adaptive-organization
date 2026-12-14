#!/usr/bin/env python3
"""Recorded x-axis partner for CLASSICAL_VS_QUANTUM_TRACKING.md.

This script builds the partner given by a pi rotation about x. At the
contrast it reaches, the heat is above Q_R. The audit used a different
partner, about n-sk. This script does not build that partner and does not
refute it. Q_R remains a sketch for the narrow Bloch class (longitudinal
damping at most Gamma). Whether Q_R is optimal at the benchmark contrast
under the spectral cap alone is open. At contrasts 0.50 and 0.59, other
commuting-class devices beat Q_R; that check is qubit_beats_QR_check.py.

  axis n = e3
  A/Gamma = [[0.84, 0, 0.1], [0, 1.14, 0], [0.1, 0, 1.001]]
  omega = -Gamma along n
  partner: pi rotation about x, which sends n to -n
  r = 1, Gamma = 4
  Gibbs bias t = 0.8852081861624044

Heat is Tr(L(rho) log tau), with tau the Gibbs state fixed by that device.
The bath is not covariant. Exit 0 and "ALL ANISOTROPIC QUBIT CHECKS PASS"
when every check holds.
"""
import math
import sys

import numpy as np

r = 1.0
G = 4.0
t = 0.8852081861624044
A = np.array(
    [[0.84, 0.0, 0.1], [0.0, 1.14, 0.0], [0.1, 0.0, 1.001]],
    dtype=float,
)
n = np.array([0.0, 0.0, 1.0])
# pi rotation about x: e3 -> -e3
R = np.diag([1.0, -1.0, -1.0])

I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
SIG = (sx, sy, sz)

FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ((" " + info) if info else ""))
    if not ok:
        FAILS.append(name)


def cross_matrix(w):
    return np.array(
        [[0.0, -w[2], w[1]], [w[2], 0.0, -w[0]], [-w[1], w[0], 0.0]],
        dtype=float,
    )


def rho_of(v):
    return 0.5 * (I2 + v[0] * sx + v[1] * sy + v[2] * sz)


def bloch(rho):
    return np.real(np.array([np.trace(rho @ s) for s in SIG]))


def kossakowski(scale, bias):
    """Hermitian K such that the dissipator has Bloch map -scale * A and fixes bias * n.

    Real part from the unital formula Ad = -2 (tr(K) I - K). Imaginary
    antisymmetric part supplies the affine drift. Checked below, not assumed.
    """
    tr = float(np.trace(A))
    K = ((scale * tr / 4.0) * np.eye(3) - (scale / 2.0) * A).astype(complex)
    s = (scale / 4.0) * bias
    K[0, 1] += -1j * s * A[2, 2]
    K[1, 0] += 1j * s * A[2, 2]
    K[1, 2] += -1j * s * A[0, 2]
    K[2, 1] += 1j * s * A[0, 2]
    return 0.5 * (K + K.conj().T)


def dissipator(K, rho):
    out = np.zeros((2, 2), dtype=complex)
    for i in range(3):
        for j in range(3):
            kij = K[i, j]
            if kij == 0:
                continue
            sjsi = SIG[j] @ SIG[i]
            out += kij * (SIG[i] @ rho @ SIG[j] - 0.5 * (sjsi @ rho + rho @ sjsi))
    return out


def hamiltonian(w):
    return 0.5 * (w[0] * sx + w[1] * sy + w[2] * sz)


def generator(K, H, rho):
    return -1j * (H @ rho - rho @ H) + dissipator(K, rho)


def superop(K, H):
    S = np.zeros((4, 4), dtype=complex)
    for col, (a, b) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
        E = np.zeros((2, 2), dtype=complex)
        E[a, b] = 1.0
        S[:, col] = generator(K, H, E).reshape(4, order="F")
    return S


def expm(M):
    norm = float(np.linalg.norm(M, 1))
    nsq = max(0, int(math.ceil(math.log2(norm)))) if norm > 1.0 else 0
    A = M / (2 ** nsq)
    X = np.eye(M.shape[0], dtype=complex)
    term = np.eye(M.shape[0], dtype=complex)
    for k in range(1, 40):
        term = term @ A / k
        X = X + term
        if float(np.linalg.norm(term)) < 1e-18:
            break
    for _ in range(nsq):
        X = X @ X
    return X


def choi(Phi):
    C = np.zeros((4, 4), dtype=complex)
    for i in range(2):
        for j in range(2):
            E = np.zeros((2, 2), dtype=complex)
            E[i, j] = 1.0
            LE = (Phi @ E.reshape(4, order="F")).reshape((2, 2), order="F")
            for k in range(2):
                for ell in range(2):
                    C[i * 2 + k, j * 2 + ell] += LE[k, ell]
    return 0.5 * (C + C.conj().T)


def logm(m):
    ev, evec = np.linalg.eigh(0.5 * (m + m.conj().T))
    return (evec * np.log(np.clip(ev.real, 1e-30, None))) @ evec.conj().T


def envelope_R(z):
    """Q_R(z) = 2 r min_{0<l<=z} l atanh(z^2/l + a l), a = 2 r / Gamma."""
    a = 2.0 * r / G
    disc = 1.0 - 4.0 * a * z * z
    root = math.sqrt(disc)
    lo = max(1e-12, (1.0 - root) / (2.0 * a))
    hi = min(z, (1.0 + root) / (2.0 * a) - 1e-15)

    def f(l):
        return 2.0 * r * l * math.atanh((z * z) / l + a * l)

    gr = (math.sqrt(5.0) - 1.0) / 2.0
    c, d = hi - gr * (hi - lo), lo + gr * (hi - lo)
    fc, fd = f(c), f(d)
    for _ in range(80):
        if fc < fd:
            hi, d, fd = d, c, fc
            c = hi - gr * (hi - lo)
            fc = f(c)
        else:
            lo, c, fc = c, d, fd
            d = lo + gr * (hi - lo)
            fd = f(d)
    return min(fc, fd)


w = np.array([0.0, 0.0, -G])
K = kossakowski(G, t)
H = hamiltonian(w)
M = cross_matrix(w) - G * A

# Bloch map of the GKSL dissipator: Ad v + c.
c0 = bloch(dissipator(K, rho_of(np.zeros(3))))
cols = []
for k in range(3):
    ek = np.zeros(3)
    ek[k] = 1.0
    cols.append(bloch(dissipator(K, rho_of(ek))) - c0)
Ad = np.column_stack(cols)
check(
    "dissipator Bloch map is -Gamma A, and Gamma A (t n) cancels it at the Gibbs point",
    np.max(np.abs(Ad + G * A)) < 1e-10 and np.max(np.abs(c0 - G * (A @ (t * n)))) < 1e-10,
)

kmin = float(np.linalg.eigvalsh(kossakowski(1.0, t)).real.min())
check(
    "Kossakowski min eigenvalue per unit Gamma is 0.015816 and positive",
    abs(kmin - 0.01581619255) < 1e-9 and kmin > 0.0,
    "min=%.9f" % kmin,
)

tau = rho_of(t * n)
check(
    "Gibbs stationary: L(tau) = 0",
    np.linalg.norm(generator(K, H, tau)) < 1e-10,
    "norm=%.3e" % np.linalg.norm(generator(K, H, tau)),
)

Phi = expm(superop(K, H) * 0.05)
choi_min = float(np.linalg.eigvalsh(choi(Phi)).real.min())
check("Choi min eigenvalue of the channel at dt=0.05 is positive", choi_min > 0.0, "min=%.6f" % choi_min)

decay = -np.linalg.eigvals(M).real
decay_max = float(np.max(decay)) / G
check(
    "every relaxation mode decays at 0.999563 Gamma, below Gamma",
    abs(decay_max - 0.99956344329) < 1e-9 and decay_max < 1.0,
    "max/Gamma=%.9f" % decay_max,
)

# Partner device: Bloch rotation by the same pi, so K' = R K R and omega' = R omega.
K2 = R @ K @ R
w2 = R @ w
H2 = hamiltonian(w2)
tau2 = rho_of(-t * n)
check(
    "pi-rotated device is Gibbs stationary at -t e3",
    np.linalg.norm(generator(K2, H2, tau2)) < 1e-10,
)

# Conditional steady state of the telegraph. Symmetry v- = R v+ is checked, not used as the only solve.
b_aff = G * (A @ (t * n))
S6 = np.zeros((6, 6))
S6[0:3, 0:3] = M - r * np.eye(3)
S6[0:3, 3:6] = r * np.eye(3)
M2 = cross_matrix(w2) - G * (R @ A @ R)
S6[3:6, 3:6] = M2 - r * np.eye(3)
S6[3:6, 0:3] = r * np.eye(3)
rhs = np.zeros(6)
rhs[0:3] = -b_aff
rhs[3:6] = -(R @ b_aff)
sol = np.linalg.solve(S6, rhs)
vp, vm = sol[:3], sol[3:]
z = float(np.linalg.norm(vp - vm) / 2.0)
check("partner state is the pi rotation of the first", np.max(np.abs(vm - R @ vp)) < 1e-10)
check(
    "stationary contrast z = 0.589106",
    abs(z - 0.58910582545) < 1e-9 and np.linalg.norm(vp) < 1.0,
    "z=%.9f" % z,
)

rho = rho_of(vp)
heat = float(np.real(np.trace(generator(K, H, rho) @ logm(tau))))
heat2 = float(np.real(np.trace(generator(K2, H2, rho_of(vm)) @ logm(tau2))))
check("the two devices give the same heat", abs(heat - heat2) < 1e-9)
check(
    "heat Tr(L rho log tau) = 1.648346",
    abs(heat - 1.648346) < 5e-7,
    "heat=%.9f" % heat,
)

q59 = envelope_R(0.59)
qz = envelope_R(z)
check(
    "Q_R(0.59) = 1.649947; the heat is below it only at that rounded contrast",
    abs(q59 - 1.64994685) < 2e-8 and heat < q59,
    "Q_R(0.59)=%.9f" % q59,
)
check(
    "x-axis partner misses Q_R at its contrast: heat 1.648346 is above Q_R(0.589106) = 1.640105",
    heat > qz and abs(qz - 1.64010455) < 2e-8 and abs(z - 0.589106) < 5e-7,
    "heat=%.9f Q_R(z)=%.9f" % (heat, qz),
)

print("FAILS %d" % len(FAILS))
if FAILS:
    sys.exit(1)
print("ALL ANISOTROPIC QUBIT CHECKS PASS")
