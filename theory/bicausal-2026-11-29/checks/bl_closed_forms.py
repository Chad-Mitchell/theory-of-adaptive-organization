#!/usr/bin/env python3
"""BICAUSAL paper step (29 Nov 2026): closed forms for the bipartite linear pair BL.

dx = -a (x - g y) dt + sqrt(2 T_X) dW_x      (world, or judge A)
dy = -b (y - c x) dt + sqrt(2 T_M) dW_y      (memory, or judge B)

Unit mobilities, Einstein temperatures, independent noises (bipartite).
Prints: stability determinant; stationary covariance; the two bath heats
(Sekimoto, Stratonovich); the entropy production; both information flows
(Horowitz-Esposito / Horowitz-Sandberg definition, l = int J_i d_i ln p(other|i));
the per-bath second laws Q_i/T_i >= l_i; and checks against logged numbers.
In-model paper algebra only; scores nothing.
"""
import sympy as sp

a, b, TX, TM = sp.symbols('a b T_X T_M', positive=True)
g, c = sp.symbols('g c', real=True)
M = sp.Matrix([[a, -a*g], [-b*c, b]])
Dm = sp.diag(TX, TM)
S = sp.Matrix(2, 2, sp.symbols('s0 s1 s1 s2'))
sol = sp.solve(list(M*S + S*M.T - 2*Dm), sp.symbols('s0 s1 s2'), dict=True)[0]
S = S.subs(sol).applyfunc(sp.factor)
print("det M =", sp.factor(M.det()))
print("Sigma =", S)
# forces f = -M z ; heat into bath i = E[f_i^2] - T_i * M_ii  (unit mobility)
def Ef2(row):
    v = M[row, :]
    return sp.factor((v*S*v.T)[0])
QX = sp.factor(Ef2(0) - TX*a)
QM = sp.factor(Ef2(1) - TM*b)
kX, kM = a*g, b*c
print("Q_X =", QX, "| check vs -kX(TX kM - TM kX)/(a+b):",
      sp.simplify(QX + kX*(TX*kM - TM*kX)/(a+b)) == 0)
print("Q_M =", QM, "| check vs +kM(TX kM - TM kX)/(a+b):",
      sp.simplify(QM - kM*(TX*kM - TM*kX)/(a+b)) == 0)
sig = sp.factor(QX/TX + QM/TM)
print("Sigma_dot = Q_X/T_X + Q_M/T_M =", sig, "| equals (TX kM - TM kX)^2/(TX TM (a+b)):",
      sp.simplify(sig - (TX*kM - TM*kX)**2/(TX*TM*(a+b))) == 0)
# information flows. p Gaussian with precision P = S^-1.
P = S.inv()
x, y = sp.symbols('x y', real=True)
z = sp.Matrix([x, y])
f = -M*z
dlnp = -P*z                         # grad ln p(x,y)
dy_ln_py = -y/S[1, 1]               # d/dy ln p(y)
dx_ln_px = -x/S[0, 0]
# l_M = E[(f_y - T_M d_y ln p) (d_y ln p - d_y ln p(y))], i.e. int J_y d_y ln p(x|y)
def gexp(expr):
    """Gaussian expectation of a quadratic form in (x,y) with covariance S."""
    expr = sp.expand(expr)
    return sp.expand(expr.coeff(x, 2)*S[0, 0] + expr.coeff(y, 2)*S[1, 1]
                     + expr.coeff(x, 1).coeff(y, 1)*S[0, 1])
lM = sp.factor(sp.simplify(gexp((f[1] - TM*dlnp[1])*(dlnp[1] - dy_ln_py))))
lX = sp.factor(sp.simplify(gexp((f[0] - TX*dlnp[0])*(dlnp[0] - dx_ln_px))))
print("l_M =", lM)
print("l_X + l_M =", sp.simplify(lX + lM), "(steady state: flows cancel)")
gapM = sp.factor(sp.simplify(QM/TM - lM))
gapX = sp.factor(sp.simplify(QX/TX - lX))
print("Q_M/T_M - l_M =", gapM)
print("Q_X/T_X - l_X =", gapX)
# numeric checks against the repo's logged values
num = {a: 1, TX: 1, TM: 1, b: sp.Rational(6884105, 10**6), c: sp.Rational(592273, 10**6)}
print("A-C1 (g=0): Q_X =", QX.subs(num).subs(g, 0), "; Q_M(g=0) =", sp.N(QM.subs(num).subs(g, 0), 7),
      "(DEVIATIONS.md:10 logs 2.108563)")
print("RI held design at g=0.5: Q_M =", sp.N(QM.subs(num).subs(g, sp.Rational(1, 2)), 7),
      "(DEVIATIONS.md:11 logs 1.849987)")
lMn = lM.subs(num).subs(g, 0)
print("learning rate at g=0:", sp.N(lMn, 7), "(RESULTS.md:18 logs about 1.453 at the g=0 optimum)")
# random positive-temperature spot checks of both second laws on the stable set gc<1
import random
random.seed(20261129)
worst = 1e9
for _ in range(2000):
    vals = {a: random.uniform(.1, 5), b: random.uniform(.1, 5), TX: random.uniform(.2, 3),
            TM: random.uniform(.2, 3), g: random.uniform(-3, 3)}
    vals[c] = random.uniform(-3, 3)
    if vals[g]*vals[c] >= 0.98:
        continue
    worst = min(worst, float(gapM.subs(vals)), float(gapX.subs(vals)))
print("min over random stable designs of (Q_i/T_i - l_i):", worst, "(>= 0 means both per-bath laws hold)")
