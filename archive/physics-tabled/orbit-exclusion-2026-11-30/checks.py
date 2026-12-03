"""Tiny arithmetic checks for PAPER.md (orbit-exclusion, 30 Nov 2026). Not a test; no prediction is scored.
Run: OMP_NUM_THREADS=1 nice -n 19 python3 checks.py > checks.out"""
import numpy as np

def N(z):  # l4-modulus norm on C^2
    return (abs(z[0])**4 + abs(z[1])**4) ** 0.25

def d(x, y):  # operational distance in a centrally symmetric NR body: N(x-y)/2
    return N(np.asarray(x) - np.asarray(y)) / 2

# (1) From x0 = (1,0): the swap path (1,0) -> (0,1) -> (-1,0) at T = 2, against the disk's T sin^2(pi/2T) = 1.
x0, x1, x2 = np.array([1, 0j]), np.array([0j, 1]), np.array([-1, 0j])
cost_swap = d(x0, x1)**2 + d(x1, x2)**2
print("(1) swap path cost at T=2 from (1,0): %.12f ; 1/sqrt(2) = %.12f ; disk T=2: %.12f"
      % (cost_swap, 2**-0.5, 2*np.sin(np.pi/4)**2))

# (2) Cross-orbit pure pairs at small distance: y(s) = ((1-s^4)^(1/4), s) is pure (N = 1) and lies off the
# orbit of (1,0) (both coordinates non-zero: tangential Hessian rank 3, against 1 at (1,0)).
for s in [0.3, 0.1, 0.03, 0.01]:
    y = np.array([(1 - s**4) ** 0.25, s + 0j])
    print("(2) s=%-5g N(y)=%.12f d((1,0),y)=%.6f  s/2=%.6f" % (s, N(y), d(x0, y), s/2))

# (3) Prints the numbers only (no check): product distance d = max(d1, d2) on Omega1 x Omega2: checked on the l4 body x disk for the pair
# ((1,0), q) vs (y, -q), with y on the torus: the formula gives max(d1, 1) = 1.
a = 2 ** -0.25
y = np.array([a + 0j, a + 0j])
print("(3) d1((1,0),(a,a)) = %.6f ; d2(q,-q) = 1 ; product distance = max = 1" % d(x0, y))

# (4) Every one-parameter subgroup of SO(3) fixes an axis: exp(tX) X-axis = kernel of X (antisymmetric 3x3).
rng = np.random.default_rng(0)
worst = 0.0
for _ in range(1000):
    A = rng.normal(size=(3, 3)); X = A - A.T
    w, V = np.linalg.eigh(X @ X.T)       # kernel of X = eigenvector of X X^T with eigenvalue 0
    worst = max(worst, np.linalg.norm(X @ V[:, 0]))
print("(4) max |X k| over 1000 random so(3) generators (k = kernel vector): %.2e" % worst)

# (5) Worst start at T = 2: from the diagonal start (a, a), every midpoint in its G-orbit (phases, swap) costs >= 1.
A = np.linspace(0, 2*np.pi, 721); P, Q = np.meshgrid(A, A)
xd = np.array([a + 0j, a + 0j])
mids = np.stack([a*np.exp(1j*P), a*np.exp(1j*Q)], -1)   # the swap leaves this orbit unchanged
Nv = lambda z: (np.abs(z[..., 0])**4 + np.abs(z[..., 1])**4) ** 0.25
cost = (Nv(mids - xd)/2)**2 + (Nv(mids + xd)/2)**2
print("(5) min over 721^2 midpoints from (a,a) at T=2: %.9f (ball value 1)" % cost.min())
