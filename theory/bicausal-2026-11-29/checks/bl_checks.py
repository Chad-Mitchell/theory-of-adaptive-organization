#!/usr/bin/env python3
"""BICAUSAL paper step (29 Nov 2026): numerical checks for the bipartite linear pair BL.

(1) Capacity bound: Q_X + Q_M >= (T_M - T_X) l_M >= -|T_X - T_M| |l_M| on random stable designs,
    and how close designs come to it.
(2) Two temperatures, shared cost (the STOP-COPY closure with x_A = world, x_B = memory):
    J_tot(lam*speeds) = lam*H + L/lam falls without bound as lam grows when H < 0, and is
    bounded below once |l_M| <= C.
(3) Delayed read in BL: dx = -a(x - g y), dy = -b(y - c x(t - tau)). Every tau is stable iff -1 <= gc < 1
    (at gc = -1 too: the only point where |(i w + a)(i w + b)| = ab is w = 0, where the right side is -ab).
    For gc < -1 the first crossing tau_c(b) tends to COAD-F4's Hayes bound
    a*tau < arccos(1/G)/sqrt(G^2 - 1), G = gc, only in the limit b -> infinity (tau_c is not monotone in b);
    a noiseless Euler run checks one b.
(1b), (3b) are appended after the original output so its line numbers stay: 200,000 more draws for (1)
    with a second seed, and noiseless Euler runs at gc = -1 for several delays.
In-model paper checks only; scores nothing.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import numpy as np
from scipy.linalg import solve_continuous_lyapunov as lyap


def stats(a, b, g, c, TX, TM):
    M = np.array([[a, -a*g], [-b*c, b]])
    S = lyap(-M, -2*np.diag([TX, TM]))
    QX = a*a*(S[0, 0] - 2*g*S[0, 1] + g*g*S[1, 1]) - TX*a
    QM = b*b*(S[1, 1] - 2*c*S[0, 1] + c*c*S[0, 0]) - TM*b
    P = np.linalg.inv(S)
    # l_M = E[(f_y - T_M d_y ln p)(d_y ln p - d_y ln p_y)], all linear in z -> quadratic form
    fy = -M[1]
    dyl = -P[1]
    dyly = np.array([0.0, -1.0/S[1, 1]])
    u = fy - TM*dyl
    v = dyl - dyly
    lM = u @ S @ v
    return QX, QM, lM, S


rng = np.random.default_rng(20261129)
worst, tight = np.inf, 0.0
for _ in range(20000):
    a, b = rng.uniform(0.1, 5, 2)
    TX, TM = rng.uniform(0.2, 3, 2)
    g, c = rng.uniform(-3, 3, 2)
    if g*c >= 0.98:
        continue
    QX, QM, lM, _ = stats(a, b, g, c, TX, TM)
    lhs = QX + QM - (TM - TX)*lM
    worst = min(worst, lhs/(abs(QX) + abs(QM) + 1e-12))
    if abs(TX - TM) > 0.05 and abs(lM) > 1e-9 and QX + QM < 0:
        tight = max(tight, -(QX + QM)/(abs(TX - TM)*abs(lM)))
print("(1) min of [Q_X+Q_M-(T_M-T_X) l_M]/(|Q_X|+|Q_M|) over random stable designs: %.3e (>= 0: bound holds)" % worst)
print("(1) largest engine output -(Q_X+Q_M)/(|T_X-T_M| |l_M|) seen: %.4f (bound: 1)" % tight)

# (2) STOP-COPY closure: judges A (= x) and B (= y), J_tot = Q_A + Q_B + 2w E[(x_A-x_B)^2] + w_x (E x_A^2 + E x_B^2)
def Jtot(gA, cA, gB, cB, TA, TB, w=10.0, wx=0.5):
    QA, QB, lB, S = stats(gA, gB, cA, cB, TA, TB)
    loss = S[0, 0] - 2*S[0, 1] + S[1, 1]
    return QA + QB + 2*w*loss + wx*(S[0, 0] + S[1, 1]), lB
TA, TB = 2.0, 1.0
cA, cB = 0.999, 0.749          # the cap-slice copy levels of paper_temperature.out at T_A/T_B = 2
print("(2) T_A/T_B = 2, c_A = 0.999, c_B = 0.749, gamma_A = gamma_B = lam:")
for lam in (1, 10, 100, 1000, 10000):
    J, l = Jtot(lam, cA, lam, cB, TA, TB)
    print("    lam=%-6g J_tot=%.6g  l_B=%.6g  J_tot + |T_A-T_B||l_B|=%.6g" % (lam, J, l, J + abs(TA - TB)*abs(l)))
for C in (1.0, 10.0, 100.0):
    best = np.inf
    for lam in np.exp(np.linspace(np.log(1e-2), np.log(1e5), 4000)):
        J, l = Jtot(lam, cA, lam, cB, TA, TB)
        if abs(l) <= C:
            best = min(best, J)
    print("    cap C=%-5g: min over lam of J_tot with |l_B| <= C is %.6g >= -|T_A-T_B| C = %.6g" % (C, best, -abs(TA - TB)*C))

# (3) delayed read in BL
def tau_c(a, b, G):
    """First crossing of (s+a)(s+b) = a b G e^{-s tau}, G < -1, on s = i omega."""
    # (a^2+w^2)(b^2+w^2) = a^2 b^2 G^2
    A2 = a*a + b*b
    w2 = (-A2 + np.sqrt(A2*A2 - 4*(a*a*b*b - a*a*b*b*G*G)))/2
    om = np.sqrt(w2)
    return (np.pi - np.arctan(om/a) - np.arctan(om/b))/om
a = 1.0
for G in (-2.0, -4.0):
    hayes = np.arccos(1/G)/np.sqrt(G*G - 1)/a
    row = ", ".join("b=%g: %.6f" % (b, tau_c(a, b, G)) for b in (1, 10, 100, 1e4))
    print("(3) G=gc=%g: a*tau_c %s; Hayes (COAD-F4) %.6f" % (G, row, hayes))

def euler(a, b, g, c, tau, T=200.0, dt=1e-3):
    n = int(round(tau/dt)); N = int(T/dt)
    x = np.zeros(N + 1); y = np.zeros(N + 1); x[:n + 1] = 1.0; y[:n + 1] = 0.0
    for i in range(n, N):
        x[i + 1] = x[i] - dt*a*(x[i] - g*y[i])
        y[i + 1] = y[i] - dt*b*(y[i] - c*x[i - n])
    k = int(20/dt)
    return np.max(np.abs(x[-k:]))/max(np.max(np.abs(x[n:n + k])), 1e-300)
b, g, c = 10.0, -2.0, 1.0
tc = tau_c(1.0, b, g*c)
for f in (0.8, 1.2):
    print("(3) Euler, a=1 b=%g g=%g c=%g, tau=%.1f x tau_c (%.4f): late/early amplitude %.3g" % (b, g, c, f, tc, euler(1.0, b, g, c, f*tc)))

# (1b) more draws for how tight the bound is (appended; the lines above keep their numbers)
rng2 = np.random.default_rng(7)
tight2 = 0.0
for _ in range(200000):
    a, b = rng2.uniform(0.1, 5, 2)
    TX, TM = rng2.uniform(0.2, 3, 2)
    g, c = rng2.uniform(-3, 3, 2)
    if g*c >= 0.98:
        continue
    QX, QM, lM, _ = stats(a, b, g, c, TX, TM)
    if abs(TX - TM) > 0.05 and abs(lM) > 1e-9 and QX + QM < 0:
        tight2 = max(tight2, -(QX + QM)/(abs(TX - TM)*abs(lM)))
print("(1b) largest engine output -(Q_X+Q_M)/(|T_X-T_M| |l_M|) in 200000 more draws (seed 7): %.4f (bound: 1)" % tight2)

# (3b) gc = -1: every delay stable (decay slows as tau grows)
print("(3b) Euler at gc = -1 (a=1, g=-1, c=1), late/early amplitude over T=400; < 1 means decay:")
for b in (1.0, 10.0):
    for tau in (2.0, 5.0, 20.0):
        print("    b=%g tau=%g: %.3g" % (b, tau, euler(1.0, b, -1.0, 1.0, tau, T=400.0)))
