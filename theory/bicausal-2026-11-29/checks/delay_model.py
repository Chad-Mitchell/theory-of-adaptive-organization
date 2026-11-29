"""Model helper for theory/bicausal-2026-11-29 (STOP-COPY worked cases) (one-sided read delay).

Two linear judges, judge A reads x_B(t - tau), judge B reads x_A(t):
  dx_A = -gamma_A (x_A - c_A x_B(t - tau)) dt + sqrt(2D) dW_A
  dx_B = -gamma_B (x_B - c_B x_A)          dt + sqrt(2D) dW_B,   D = kT = 1.
Heat into judge i's bath (first-law Sekimoto heat of the delayed force; the
Ito-Stratonovich term only involves dF_i/dx_i(t) = -gamma_i):
  Q_A = gamma_A^2 E[(x_A - c_A x_B(t - tau))^2] - gamma_A,
  Q_B = gamma_B^2 E[(x_B - c_B x_A)^2]          - gamma_B.
Costs: J_i = Q_i + w E[(x_i - x_j)^2] + w_x E[x_i^2]; J_tot = J_A + J_B.
Rival R1 (rational inattention, no heat): Q_A + Q_B replaced by 2 lam I_rate,
I_rate the Gaussian mutual-information rate between the two processes.

moments() is exact: the stationary covariance function K(s) = E[x(t+s) x(t)^T]
solves K'(s) = A0 K(s) + A1 K(s - tau) for s > 0 with K(-s) = K(s)^T; on
[0, tau] the pair U(s) = K(s), V(s) = K(tau - s)^T solves a linear ODE, closed
by V(tau) = U(0), V(0) = U(tau)^T, U(0) = U(0)^T and the s = 0 balance
A0 K0 + K0 A0^T + A1 K(tau)^T + K(tau) A1^T + 2I = 0. moments_spectral() is
the independent spectral route (quad, epsabs 0, epsrel 1e-11).
No function here searches or scores anything.
"""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm, solve_continuous_lyapunov as lyap

UNSTABLE = 1e9
_T = np.zeros((4, 4))
for _i in range(2):
    for _j in range(2):
        _T[_i + 2 * _j, _j + 2 * _i] = 1.0  # vec(X^T) = _T vec(X), column-major vec


def stable(cA, cB):
    """Delay-independent: (s+gA)(s+gB) = gA gB cA cB e^{-s tau} has no root with
    Re s >= 0 for any tau >= 0 iff cA cB < 1 (cA, cB >= 0)."""
    return cA * cB < 1.0


def moments(gA, cA, gB, cB, tau):
    """Exact (E[xA^2], E[xB^2], E[xA xB], E[xA(t) xB(t - tau)]) and the residual."""
    A0 = np.array([[-gA, 0.0], [gB * cB, -gB]])
    A1 = np.array([[0.0, gA * cA], [0.0, 0.0]])
    N = 2.0 * np.eye(2)
    if tau == 0:
        K = lyap(A0 + A1, -N)
        return K[0, 0], K[1, 1], K[0, 1], K[0, 1], 0.0
    I = np.eye(2)
    B = np.zeros((8, 8))
    B[:4, :4] = np.kron(I, A0); B[:4, 4:] = np.kron(I, A1)
    B[4:, 4:] = -np.kron(A0, I); B[4:, :4] = -np.kron(A1, I)
    E = expm(B * tau)
    rows = [E[4:, :] - np.hstack([np.eye(4), np.zeros((4, 4))]),
            np.hstack([np.zeros((4, 4)), np.eye(4)]) - _T @ E[:4, :],
            np.hstack([np.kron(I, A0) + np.kron(A0, I), np.kron(I, A1) + np.kron(A1, I) @ _T]),
            np.hstack([np.eye(4) - _T, np.zeros((4, 4))])]
    rhs = [np.zeros(4), np.zeros(4), -N.flatten(order="F"), np.zeros(4)]
    M = np.vstack(rows); b = np.concatenate(rhs)
    z0 = np.linalg.lstsq(M, b, rcond=None)[0]
    U0 = z0[:4].reshape(2, 2, order="F"); Ut = (E @ z0)[:4].reshape(2, 2, order="F")
    return U0[0, 0], U0[1, 1], U0[0, 1], Ut[0, 1], float(np.linalg.norm(M @ z0 - b))


def spec(om, gA, cA, gB, cB, tau):
    M = np.array([[1j * om + gA, -gA * cA * np.exp(-1j * om * tau)], [-gB * cB, 1j * om + gB]])
    G = np.linalg.inv(M)
    return G @ np.diag([2.0, 2.0]) @ G.conj().T


def _int(f, g, epsrel=1e-11):
    edges = [0, g / 10, g, 10 * g, 100 * g, np.inf]
    return sum(quad(f, lo, hi, limit=1000, epsabs=0.0, epsrel=epsrel)[0] for lo, hi in zip(edges[:-1], edges[1:]))


def moments_spectral(gA, cA, gB, cB, tau):
    g = max(gA, gB)
    SAA = _int(lambda om: spec(om, gA, cA, gB, cB, tau)[0, 0].real, g) / np.pi
    SBB = _int(lambda om: spec(om, gA, cA, gB, cB, tau)[1, 1].real, g) / np.pi
    SAB = _int(lambda om: spec(om, gA, cA, gB, cB, tau)[0, 1].real, g) / np.pi
    SABt = _int(lambda om: (spec(om, gA, cA, gB, cB, tau)[0, 1] * np.exp(1j * om * tau)).real, g) / np.pi
    return SAA, SBB, SAB, SABt


def mi_rate(gA, cA, gB, cB, tau):
    def f(om):
        S = spec(om, gA, cA, gB, cB, tau)
        return -np.log(max(1 - abs(S[0, 1])**2 / (S[0, 0].real * S[1, 1].real), 1e-300))
    return _int(f, max(gA, gB), epsrel=1e-9) / (2 * np.pi)


def parts(v, tau):
    lgA, cA, lgB, cB = v
    gA, gB = np.exp(lgA), np.exp(lgB)
    SAA, SBB, SAB, SABt, _ = moments(gA, cA, gB, cB, tau)
    L = SAA - 2 * SAB + SBB
    QA = gA**2 * (SAA - 2 * cA * SABt + cA**2 * SBB) - gA
    QB = gB**2 * (SBB - 2 * cB * SAB + cB**2 * SAA) - gB
    return SAA, SBB, L, QA, QB


def J(v, w, wx, tau, kind="heat", lam=1.0):
    lgA, cA, lgB, cB = v
    if not stable(cA, cB):
        return UNSTABLE
    SAA, SBB, L, QA, QB = parts(v, tau)
    if kind == "heat":
        info = QA + QB
    else:
        info = 2 * lam * mi_rate(np.exp(lgA), cA, np.exp(lgB), cB, tau)
    return float(info + 2 * w * L + wx * (SAA + SBB))


def signed_A(v):
    """(k_A - k_B)/(k_A + k_B), A the delayed judge; None if k_A + k_B < 1e-6."""
    kA, kB = np.exp(v[0]) * v[1], np.exp(v[2]) * v[3]
    s = kA + kB
    return None if s < 1e-6 else (kA - kB) / s
