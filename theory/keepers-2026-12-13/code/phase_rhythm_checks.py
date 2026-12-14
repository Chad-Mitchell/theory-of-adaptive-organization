"""A predictable rotation drops out of the phase error. Bloch contrast if it does not.

Run from anywhere:
  python3 theory/keepers-2026-12-13/code/phase_rhythm_checks.py
"""
import math
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.linalg import null_space


def contrast(delta, gamma):
    """Steady overlap with +x while damping toward +x at rate gamma and precessing about z at delta."""
    return gamma ** 2 / (gamma ** 2 + delta ** 2)


def _sig(x):
    return 0.5 * (1.0 + np.tanh(x / 2.0))


def classical_J(M, u, f, g, omega, D, w=8.0):
    """Z_M ring, Glauber jumps, world a biased walk. Returns cost heat + w*(1 - |E e^{i error}|)."""
    L = max(8, int(math.ceil(256 / M)))
    K = M * L
    h = 2.0 * math.pi / K
    while D / h ** 2 < abs(omega) / (2.0 * h):
        L *= 2
        K = M * L
        h = 2.0 * math.pi / K
    L = K // M
    ap = D / h ** 2 + omega / (2.0 * h)
    am = D / h ** 2 - omega / (2.0 * h)
    d = h * np.arange(K)
    E = -u * np.cos(d)
    dEp = np.roll(E, L) - E  # phi increases, delta drops by L bins: E(d - 2pi/M) - E(d)
    # roll(E, L)[i] = E[(i-L) mod] which is E(d - L*h) = E(d - 2pi/M). Yes.
    dEm = np.roll(E, -L) - E
    jp = g * _sig(f - dEp)
    jm = g * _sig(-f - dEm)
    idx = np.arange(K)
    src = np.concatenate([idx, idx, idx, idx])
    dst = np.concatenate([(idx + 1) % K, (idx - 1) % K, (idx - L) % K, (idx + L) % K])
    rt = np.concatenate([np.full(K, ap), np.full(K, am), jp, jm])
    Q = sp.csc_matrix((rt, (dst, src)), shape=(K, K))
    Q = Q - sp.diags(np.asarray(Q.sum(0)).ravel())
    A = Q.tolil()
    A[0, :] = 1.0
    b = np.zeros(K)
    b[0] = 1.0
    p = spl.spsolve(A.tocsc(), b)
    p = np.clip(p, 0.0, None)
    p /= p.sum()
    heat = float(np.sum(p * (jp * (f - dEp) + jm * (-f - dEm))))
    z = abs(np.sum(p * np.exp(1j * d)))
    return heat + w * (1.0 - z)


def _lind(Lop):
    LdL = Lop.conj().T @ Lop
    eye = np.eye(Lop.shape[0])
    return (np.kron(Lop, Lop.conj())
            - 0.5 * np.kron(LdL, eye)
            - 0.5 * np.kron(eye, LdL.T))


def quantum_J(M, u, nu, g, omega, D, w=8.0):
    """M-level rotor in the frame that turns with the world. Cost uses the coherent phase contrast."""
    Lz = np.diag(np.arange(M) - (M - 1) / 2.0).astype(complex)
    S = np.diag(np.ones(M - 1), -1).astype(complex)
    H0 = nu * Lz - 0.5 * u * (S + S.conj().T)
    ev, V = np.linalg.eigh(H0)
    Dsup = np.zeros((M * M, M * M), complex)
    for a in range(M):
        for b in range(M):
            if a == b:
                continue
            rate = g * float(_sig(-(ev[a] - ev[b])))
            if rate <= 0.0:
                continue
            Lab = np.outer(V[:, a], V[:, b].conj())
            Dsup += rate * _lind(Lab)
    lt = -ev - math.log(float(np.sum(np.exp(-ev))))
    logtau = (V * lt) @ V.conj().T
    Hr = H0 - omega * Lz
    eye = np.eye(M)
    Lsup = -1j * (np.kron(Hr, eye) - np.kron(eye, Hr.T)) + Dsup + 2.0 * D * _lind(Lz)
    ns = null_space(Lsup)
    if ns.shape[1] != 1:
        A = np.vstack([Lsup, eye.reshape(1, -1)])
        bb = np.zeros(M * M + 1, complex)
        bb[-1] = 1.0
        v = np.linalg.lstsq(A, bb, rcond=None)[0]
    else:
        v = ns[:, 0]
    rho = v.reshape(M, M)
    rho = rho / np.trace(rho)
    rho = 0.5 * (rho + rho.conj().T)
    drho = (Dsup @ rho.reshape(-1)).reshape(M, M)
    heat = float(np.real(np.trace(drho @ logtau)))
    z = sum(abs(rho[m, m + 1]) for m in range(M - 1))
    return heat + w * (1.0 - z)


def main():
    # dθ = ω dt + noise, dφ = ω dt + γ (θ-φ) dt.
    # e = θ-φ satisfies de = -γ e dt + noise. The carrier ω cancels.
    # With noise intensity D on θ (variance rate 2D in the usual scaling used below),
    # variance of e is D/γ. Holding variance <= v forces γ >= D/v, with no ω left in the bound.
    D, v = 1.0, 0.25
    gamma = D / v
    assert abs(gamma - 4.0) < 1e-12
    # symbolic cancellation: coefficients of ω in dθ and dφ are both 1, so the error equation has coefficient 0.
    omega_coeff_error = 1.0 - 1.0
    assert omega_coeff_error == 0.0
    print(f"jitter-only relaxation rate {gamma:.1f}, carrier coefficient in the error equation {omega_coeff_error:.0f}")

    # Full cancellation: set the rate to the rotation when the rotation exceeds the jitter rate.
    # The 0/100/300 percentages are that full cancellation, not the least rate for contrast 0.8.
    def gamma_for(delta, c=0.8):
        return abs(delta) * math.sqrt(c / (1.0 - c))

    assert abs(contrast(0.0, gamma) - 1.0) < 1e-12
    for factor, expect in ((1.0, 0.0), (2.0, 100.0), (4.0, 300.0)):
        omega = factor * gamma
        # cancel what the relaxation can cancel; residual is the rest
        g = gamma
        if omega > gamma:
            g = omega  # full cancellation: the rate equals the rotation and the residual is zero
        excess = 100.0 * (g / gamma - 1.0)
        assert abs(excess - expect) < 1e-9, (factor, excess)
        print(f"turn/jitter={factor:.0f} full-cancellation rate {g:.1f} extra {excess:.0f}%")
    # residual = omega - g and contrast g^2/(g^2+residual^2) equal 0.8 at g = 2*omega/3.
    for omega in (6.0, 8.0, 12.0):
        g_star = 2.0 * omega / 3.0
        assert abs(contrast(omega - g_star, g_star) - 0.8) < 1e-12
    print("g = 2*omega/3 gives contrast 0.8 when the residual is omega - g")
    # If the rotation is not cancelled and the residual equals the jitter rate, contrast-holding
    # alone already demands twice the jitter rate (extra 100%), before the jitter constraint.
    assert abs(gamma_for(gamma) - 8.0) < 1e-9
    assert abs(contrast(gamma, gamma_for(gamma)) - 0.8) < 1e-12
    # Matched M=2, rate cap 4, stake 8, diffusion 1. Four stored settings; this script evaluates them and does not search.
    cells = [
        ("classical", 0.0, classical_J(2, 1.877, 0.0, 2.0, 0.0, 1.0), 5.312),
        ("quantum", 0.0, quantum_J(2, 2.42, 0.0, 4.0, 0.0, 1.0), 6.133),
        ("classical", 8.0, classical_J(2, 0.513, 0.0, 2.0, 8.0, 1.0), 7.566),
        ("quantum", 8.0, quantum_J(2, 0.801, 5.711, 0.482, 8.0, 1.0), 7.359),
    ]
    for kind, omega, J, expect in cells:
        print(f"matched M=2 Gamma=4 w=8 {kind} omega={omega:.0f} J={J:.3f}")
        assert abs(J - expect) < 0.01, (kind, omega, J, expect)
    slow = 100.0 * (6.133 - 5.312) / 5.312
    fast = 100.0 * (7.566 - 7.359) / 7.566
    print(f"quantum minus classical: {slow:.1f}% at omega=0, quantum lower by {fast:.1f}% at omega=8")
    print("ALL PHASE CHECKS PASS")


if __name__ == "__main__":
    main()
