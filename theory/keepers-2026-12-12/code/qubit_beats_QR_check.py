#!/usr/bin/env python3
"""Cap-feasible commuting-class qubits below the decay-budget envelope Q_R.

For CLASSICAL_VS_QUANTUM_TRACKING.md. Two explicit qubit pairs, one for each target
contrast 0.59 and 0.50, each a symmetric pair (device - is a pi rotation of device +).
Both are in the commuting class: the Hamiltonian of each sign commutes with that
sign's own stationary state tau. Both meet the spectral cap: every relaxation mode
decays at a rate <= Gamma. Both have longitudinal damping g = n^T A n above Gamma,
so they are outside the narrow class g <= Gamma for which Q_R is the envelope.
Each reaches a heat Tr[(L rho) log tau] below Q_R at the contrast it reaches.

  r = 1, Gamma = 4
  L(rho) = -i[H, rho] + sum_jk K_jk (s_j rho s_k - {s_k s_j, rho}/2),  s = Pauli matrices
  coupled stationary states: L_i(rho_i) + r (rho_j - rho_i) = 0
  contrast z = trace distance between rho_+ and rho_-
  heat = mean over signs of Tr[(L_i rho_i) log tau_i], tau_i the stationary state of L_i
  Q_R(z) = 2 r min_{0<l<=z} l atanh(z^2/l + a l),  a = 2 r / Gamma

Checks, for each pair: K Hermitian and positive semidefinite (complete positivity);
tau a valid density matrix with L(tau) = 0; [H, tau] = 0; the spectral cap, by the
superoperator eigenvalues and by a 50-digit Routh-Hurwitz test on the characteristic
polynomial; the coupled solve; heat below Q_R at the achieved contrast; heat above the
information floor 2 r z atanh z. The longitudinal damping g/Gamma is printed.

The matrices are the repaired designs: the rates of the optimized decimals were scaled
by 0.99999 and the Gibbs biases raised by about 3e-6 so that the contrast returns to the
target. Before that repair the decimals exceeded the cap by about 1e-8.

Exit 0 and "ALL QUBIT BEATS Q_R CHECKS PASS" when every check holds.
"""
import math
import sys

import numpy as np
import sympy as sp

r = 1.0
G = 4.0

# Per target contrast: [(K, H) for device +, (K, H) for device -]; entries (real, imag).
DESIGNS = {
    "0.59": [
        ([[(1.658195835826111, 0.0), (-0.15192771420748594, -0.9756883335211749), (-0.562413652544842, 0.022089140860516273)], [(-0.15192771420748594, 0.9756883335211749), (0.6192574343788206, 0.0), (-0.05156050796184741, -0.24094476342500615)], [(-0.562413652544842, -0.022089140860516273), (-0.05156050796184741, 0.24094476342500615), (0.7225167297602035, 0.0)]],
         [[(0.8183162382893575, 0.0), (0.0, 0.0)], [(0.0, 0.0), (-0.8183162382893575, 0.0)]]),
        ([[(1.9145388265479542, 0.0), (-0.14761851793538755, 0.9905978016439422), (0.026153357909305976, -0.029823240825236064)], [(-0.14761851793538755, -0.9905978016439422), (0.615431078165452, 0.0), (-0.12074357281826233, 0.16833479444275387)], [(0.026153357909305976, 0.029823240825236064), (-0.12074357281826233, -0.16833479444275387), (0.47000009525172937, 0.0)]],
         [[(-0.7528156996488369, 0.0), (-0.31899139793903414, -0.03397758454006815)], [(-0.31899139793903414, 0.03397758454006815), (0.7528156996488369, 0.0)]]),
    ],
    "0.50": [
        ([[(1.7377330580875432, 0.0), (-0.16592480953735103, -0.8588126300350811), (-0.6359469911154069, -0.07253869219667007)], [(-0.16592480953735103, 0.8588126300350811), (0.5886139059715689, 0.0), (0.19649241344022694, -0.23477121703709936)], [(-0.6359469911154069, 0.07253869219667007), (0.19649241344022694, 0.23477121703709936), (0.6736230359266511, 0.0)]],
         [[(0.9383891555572799, 0.0), (0.0, 0.0)], [(0.0, 0.0), (-0.9383891555572799, 0.0)]]),
        ([[(1.565861061711534, 0.0), (-0.6132031024430271, 0.8062060719038193), (-0.34050900120241, 0.12407901158040441)], [(-0.6132031024430271, -0.8062060719038193), (0.9723850361875783, 0.0), (0.2885454422667292, 0.36410807218887725)], [(-0.34050900120241, -0.12407901158040441), (0.2885454422667292, -0.36410807218887725), (0.46172390208664993, 0.0)]],
         [[(-0.7039218841264777, 0.0), (-0.5764539745636258, -0.22971504853869093)], [(-0.5764539745636258, 0.22971504853869093), (0.7039218841264777, 0.0)]]),
    ],
}

I2 = np.eye(2, dtype=complex)
SIG = (
    np.array([[0, 1], [1, 0]], dtype=complex),
    np.array([[0, -1j], [1j, 0]], dtype=complex),
    np.array([[1, 0], [0, -1]], dtype=complex),
)
FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ((" " + info) if info else ""))
    if not ok:
        FAILS.append(name)


def mat(rows):
    return np.array([[complex(a, b) for a, b in row] for row in rows], dtype=complex)


def herm(m):
    return 0.5 * (m + m.conj().T)


def generator(K, H, rho):
    out = -1j * (H @ rho - rho @ H)
    for j in range(3):
        for k in range(3):
            out = out + K[j, k] * (SIG[j] @ rho @ SIG[k] - 0.5 * (SIG[k] @ SIG[j] @ rho + rho @ SIG[k] @ SIG[j]))
    return out


def superop(K, H):
    S = np.zeros((4, 4), dtype=complex)
    for col, (a, b) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
        E = np.zeros((2, 2), dtype=complex)
        E[a, b] = 1.0
        S[:, col] = generator(K, H, E).reshape(4, order="F")
    return S


def stationary(S):
    w, V = np.linalg.eig(S)
    j = int(np.argmin(np.abs(w)))
    tau = V[:, j].reshape((2, 2), order="F")
    tau = herm(tau / np.trace(tau))
    return tau, w


def logm_h(m):
    ev, U = np.linalg.eigh(herm(m))
    return (U * np.log(ev)) @ U.conj().T


def cap_exact(K, H):
    """50-digit Routh-Hurwitz test of the spectral cap.

    In the Pauli basis the generator splits into the trace coordinate (eigenvalue 0)
    and a 3x3 block M3 on the Bloch vector. A mode decays at rate -Re(lambda), lambda
    an eigenvalue of M3. All rates are <= Gamma iff every eigenvalue mu of
    N = M3 + Gamma I has Re(mu) >= 0, iff the roots -mu of det(s I + N) = s^3 + b s^2
    + c s + d have Re <= 0, iff b >= 0, d >= 0 and b c - d >= 0.
    Returns (ok, b, c, d, bc - d, g/Gamma) with g the longitudinal damping n^T A n.
    """
    Ks = sp.Matrix(3, 3, lambda j, k: sp.Float(K[j, k].real, 50) + sp.I * sp.Float(K[j, k].imag, 50))
    Hs = sp.Matrix(2, 2, lambda j, k: sp.Float(H[j, k].real, 50) + sp.I * sp.Float(H[j, k].imag, 50))
    Ss = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]

    def L(rho):
        out = -sp.I * (Hs * rho - rho * Hs)
        for j in range(3):
            for k in range(3):
                out += Ks[j, k] * (Ss[j] * rho * Ss[k] - sp.Rational(1, 2) * (Ss[k] * Ss[j] * rho + rho * Ss[k] * Ss[j]))
        return out

    basis = [sp.eye(2)] + Ss
    Mb = sp.Matrix.hstack(*[sp.Matrix([sp.trace(s * L(b)) / 2 for s in basis]) for b in basis])
    M3 = Mb[1:, 1:]
    N = M3 + sp.Integer(4) * sp.eye(3)
    poly = sp.Poly((-N).charpoly().as_expr())
    b, c, d = [sp.re(x) for x in poly.all_coeffs()[1:]]
    ok = bool(b >= 0 and d >= 0 and b * c - d >= 0)
    # stationary Bloch vector g_b solves M3 g_b + kappa = 0; n = g_b/|g_b|; A = -sym(M3)
    kap = Mb[1:, 0]
    gb = -M3.solve(kap)
    t2 = sum(sp.re(x) ** 2 for x in gb)
    A = -(M3 + M3.T) / 2
    g = sp.re((gb.T * A * gb)[0]) / t2
    return ok, b, c, d, b * c - d, g / 4


def envelope_R(z):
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
    for _ in range(200):
        if fc < fd:
            hi, d, fd = d, c, fc
            c = hi - gr * (hi - lo)
            fc = f(c)
        else:
            lo, c, fc = c, d, fd
            d = lo + gr * (hi - lo)
            fd = f(d)
    return min(fc, fd)


for target, pair in DESIGNS.items():
    devs = [(mat(K), mat(H)) for K, H in pair]
    tag = "z=%s" % target
    Ms, taus = [], []
    for i, (K, H) in enumerate(devs):
        p = "%s device %s" % (tag, "+-"[i])
        check(p + ": K Hermitian", float(np.abs(K - K.conj().T).max()) < 1e-14)
        kmin = float(np.linalg.eigvalsh(herm(K)).min())
        check(p + ": K positive semidefinite (completely positive)", kmin > 0.0, "min=%.3e" % kmin)
        S = superop(K, H)
        Ms.append(S)
        tau, w = stationary(S)
        taus.append(tau)
        ev = np.linalg.eigvalsh(tau)
        check(p + ": tau valid density matrix", abs(np.trace(tau).real - 1) < 1e-12 and ev.min() > 0.0,
              "eigenvalues %.6f %.6f" % (ev[0], ev[1]))
        res = float(np.abs(generator(K, H, tau)).max())
        check(p + ": tau stationary, L(tau) = 0", res < 1e-12, "residual=%.2e" % res)
        com = float(np.abs(H @ tau - tau @ H).max())
        check(p + ": commuting class, [H, tau] = 0", com < 1e-12, "norm=%.2e" % com)
        dec = sorted((-w.real).tolist())
        dmax = max(dec[1:]) / G
        check(p + ": spectral cap, every relaxation mode decays at <= Gamma (eigenvalues)",
              abs(dec[0]) < 1e-10 and dmax <= 1.0, "max/Gamma=%.9f" % dmax)
        ok, b, c, d, bcd, gG = cap_exact(K, H)
        check(p + ": spectral cap, 50-digit Routh-Hurwitz test", ok,
              "b=%.3e d=%.3e bc-d=%.3e" % (b, d, bcd))
        check(p + ": outside the narrow class, longitudinal damping g > Gamma", gG > 1.0, "g/Gamma=%.4f" % gG)

    Big = np.zeros((8, 8), dtype=complex)
    Big[:4, :4] = Ms[0] - r * np.eye(4)
    Big[:4, 4:] = r * np.eye(4)
    Big[4:, 4:] = Ms[1] - r * np.eye(4)
    Big[4:, :4] = r * np.eye(4)
    tr = lambda idx: np.array([1.0 if k in idx else 0.0 for k in range(8)])
    rows = np.vstack([Big, tr([0, 3]), tr([4, 7])])
    rhs = np.r_[np.zeros(8), 1.0, 1.0]
    x = np.linalg.lstsq(rows, rhs, rcond=None)[0]
    resid = float(np.abs(rows @ x - rhs).max())
    rho = [herm(x[:4].reshape((2, 2), order="F")), herm(x[4:].reshape((2, 2), order="F"))]
    check(tag + ": coupled stationary solve", resid < 1e-12 and min(np.linalg.eigvalsh(q).min() for q in rho) > 0,
          "residual=%.2e" % resid)
    z = 0.5 * float(np.abs(np.linalg.eigvalsh(rho[0] - rho[1])).sum())
    check(tag + ": achieved contrast equals the target", abs(z - float(target)) < 1e-9, "z=%.10f" % z)
    heats = [float(np.trace(generator(K, H, q) @ logm_h(tau)).real) for (K, H), q, tau in zip(devs, rho, taus)]
    heat = float(np.mean(heats))
    qr = envelope_R(z)
    floor = 2.0 * r * z * math.atanh(z)
    check(tag + ": heat below Q_R at the achieved contrast", heat < qr,
          "heat=%.6f Q_R(z)=%.6f" % (heat, qr))
    check(tag + ": heat above the information floor 2 r z atanh z", heat > floor,
          "floor=%.6f" % floor)

print("FAILS %d" % len(FAILS))
if FAILS:
    sys.exit(1)
print("ALL QUBIT BEATS Q_R CHECKS PASS")
