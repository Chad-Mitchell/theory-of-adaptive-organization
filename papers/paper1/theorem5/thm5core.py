"""Core functions for the Theorem 5 proof supplement (Paper 1, finite response rate).
Binary symmetric channel, crossover e; symmetric telegraph world, r = 1.
Notation follows papers/paper1/NOISY_SENSOR_PAPER.tex."""
import numpy as np
from math import log, sqrt, sinh, cosh, tanh, atanh, asinh, exp
from scipy.integrate import quad
from scipy.optimize import brentq

class Model:
    def __init__(self, e, D):
        assert 0 < e < 0.5 and 0 < D < 0.5
        self.e, self.D = e, D
        self.Lam = log((1 - e) / e)          # h_H = -h_L = Lam, h_* = 0
        self.S0 = sinh(self.Lam / 2)         # = b / sqrt(rho)
        self.M = 1 - 2 * D
        self.lamD = log((1 - D) / D)
        self.h = {+1: self.Lam, -1: -self.Lam}   # readings: +1 = high (H), -1 = low (L)
        self.w = {+1: (e, 1 - e), -1: (1 - e, e)} # w[y] = (w_{0y}, w_{1y})

    # multiplier beta_+ and derived functions
    def beta(self, z):
        return np.exp(2 * np.arcsinh(np.cosh(z / 2) / self.S0))
    def dlogbeta(self, z):
        c = np.cosh(z / 2)
        return np.sinh(z / 2) / np.sqrt(self.S0 ** 2 + c ** 2)
    def B(self, z):
        """closed form of int_0^z beta (eq. after bsc-floor)"""
        S2 = self.S0 ** 2; K = S2 + 1; u = np.sinh(z / 2)
        return z + (z + np.sinh(z)) / S2 + (4 / S2) * (u * np.sqrt(K + u * u) / 2 + (K / 2) * np.arcsinh(u / np.sqrt(K)))
    def B_quad(self, z):
        return quad(lambda x: float(self.beta(x)), 0, z, epsabs=1e-14, epsrel=1e-13)[0]
    def F(self, m):
        m = np.abs(m)
        return m * self.B(2 * np.arctanh(m))
    def Fp(self, m):   # derivative on m>=0: A(m) + m A'(m), A'(m) = beta(z) * 2/(1-m^2)
        z = 2 * np.arctanh(m)
        return self.B(z) + m * self.beta(z) * 2 / (1 - m * m)
    def Hfast(self):
        return float(self.F(self.M))
    def Hfast_closed(self):
        e = self.e; b = 1 - 2 * e; rho = 1 - b * b; M = self.M
        vs = asinh(M * sqrt(rho) / sqrt(1 - M * M))
        return M / b ** 2 * (self.lamD + 2 * vs + (2 * rho * M + 2 * M * sqrt(rho) * sqrt(1 - b * b * M * M)) / (1 - M * M))
    def R(self, m, mbar=None):
        """tangent remainder of F at mbar (default M_D)"""
        mb = self.M if mbar is None else mbar
        return self.F(m) - self.F(mb) - self.Fp(mb) * (m - mb)

    # reading-resolved logistic quantities
    def u(self, y, z):
        return 1 / (1 + np.exp(-(z + self.h[y])))
    def s(self, y, z):
        uu = self.u(y, z); return np.sqrt(uu * (1 - uu))
    def v(self, y, z):    # v_y = u - xi_y s / sqrt(beta), xi = +1 for high reading
        return self.u(y, z) - y * self.s(y, z) / np.sqrt(self.beta(z))
    def vp(self, y, z):   # derivative of v_y
        uu = self.u(y, z); ss = np.sqrt(uu * (1 - uu)); sb = np.sqrt(self.beta(z))
        dss = (1 - 2 * uu) * ss / 2
        return uu * (1 - uu) - y * (dss / sb - ss * self.dlogbeta(z) / (2 * sb))

    # single reading-resolved edge
    def edge_slack(self, y, f, g, z0, z1, n=0):
        """exact slack S_a of an edge oriented z0<z1 (Step 2 identity), by adaptive quadrature."""
        J = f * self.u(y, z0) - g * self.u(y, z1); j = f - g
        def integrand(z):
            a = j * self.u(y, z) - J
            return self.beta(z) * (J - j * self.v(y, z)) ** 2 / a
        return quad(integrand, z0, z1, epsabs=1e-15, epsrel=1e-11, limit=200)[0]
    def edge_slack_theta(self, y, k_f, k_r, p_s, p_t):
        """slack via the theta-form quadratic (eq:quadratic) directly from joint masses p_s=(p0s,p1s)."""
        w0, w1 = self.w[y]
        M0 = lambda th: (1 - th) * k_f * p_s[0] + th * k_r * p_t[0]
        M1 = lambda th: (1 - th) * k_f * p_s[1] + th * k_r * p_t[1]
        J0 = w0 * (k_f * p_s[0] - k_r * p_t[0]); J1 = w1 * (k_f * p_s[1] - k_r * p_t[1]); j = J0 + J1
        dM0 = k_r * p_t[0] - k_f * p_s[0]; dM1 = k_r * p_t[1] - k_f * p_s[1]
        def q(th):
            m0, m1 = M0(th), M1(th)
            z = log(m1 / m0); zp = dM1 / m1 - dM0 / m0
            T = w0 * m0 + w1 * m1
            uu = 1 / (1 + exp(-(z + self.h[y]))); vv = 1 / (1 + exp(-z)); b = float(self.beta(z))
            return j * j / T + (b - 1) * (vv - uu) * j * zp + b * T * uu * (1 - uu) * zp * zp
        return quad(q, 0, 1, epsabs=1e-15, epsrel=1e-11, limit=200)[0]
