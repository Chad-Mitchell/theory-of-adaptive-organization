"""jrsat_lib.py: helpers for theory/jr-n1-sat-2026-11-29 (JR-N1-SAT).

Reuses, without editing, two helpers already on main:
  theory/speed-cost-2026-11-27/checks/sc_lib.py    (generator, stationary state, heat, caps, starts, decoder classes)
  theory/jacobson-route-2026-11-28/checks/jr_study.py (two-state closed form, its J minimum, idot_M)

World: symmetric telegraph x in {0,1}, flips at rate r = 1 each way (G = g/r, w in units of kT r).
Memory: n states, bipartite jumps W[x,i,j] with local detailed balance at one bath temperature.
Cost:   J = Qdot/kT + w * eps, eps = Hamming error of the decoder lam (error-indicator loss), ruin inactive.
Caps:   'exit'  sum_{j != i} W[x,i,j] <= G for every (x,i)   (scored arm A; speed-cost PREREG.md:32, arm A)
        'edge'  W[x,i,j] <= G for every edge                 (positive-control arm C only; excluded from scoring)
Derived: E   = Qdot/(kT r L(eps)) - 1   excess over the telegraph floor (CORE.md:74)
         rho = Qdot/(kT Idot_M) - 1     Clausius deficit (jacobson DERIVATION.md:24); 0 <= rho <= E (Lemma A).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import numpy as np
from scipy.optimize import minimize

_HERE = os.path.dirname(os.path.abspath(__file__))
_THEORY = os.path.normpath(os.path.join(_HERE, '..', '..'))
sys.path.insert(0, os.path.join(_THEORY, 'speed-cost-2026-11-27', 'checks'))
sys.path.insert(0, os.path.join(_THEORY, 'jacobson-route-2026-11-28', 'checks'))
import sc_lib as S          # noqa: E402
import jr_study as JR       # noqa: E402

LOWER = S.LOWER

def floor_heat(eps, r=1.0):
    return S.floor_heat(eps, r)

def measures(W, lam, r=1.0):
    """Exact stationary chain: heat/kT, error of decoder lam, learning rate, E, rho."""
    p = S.stationary(W, r)
    q = S.heat(W, p)
    e = S.error(p, lam)
    im = JR.idot_M(W, p)
    E = q / floor_heat(e, r) - 1.0
    rho = q / im - 1.0 if im > 0 else float('inf')
    return {'heat': float(q), 'eps': float(e), 'idot_M': float(im), 'E': float(E), 'rho': float(rho)}

def two_state_reference(G, w, r=1.0):
    """Closed-form J minimum of the two-state copy (toward-rate at the exit cap), via jr_study.jmin."""
    eps, J = JR.jmin(G, w, r)
    q = JR.Q_two_state(G, eps, r)
    E2 = q / (r * JR.L(eps)) - 1.0
    return {'eps_star': float(eps), 'J2': float(J), 'heat2': float(q), 'E2': float(E2), 'rho2': float(E2), 'wall': float(JR.wall(G, r))}

def solve_J(n, G, w, lam, cap, z0, r=1.0, maxiter=400):
    """Minimize J = heat + w * error(lam) over log-rates z in [ln LOWER, 0] (so every W <= G), with the exit cap
    as an inequality constraint when cap == 'exit'. SLSQP, ftol 1e-14. Returns a dict or None."""
    nv = 2 * n * (n - 1)
    lo = np.log(LOWER)
    cache = {}
    def ev(z):
        key = z.tobytes()
        if key not in cache:
            if len(cache) > 4000:
                cache.clear()
            W = S.unpack(z, n, G); p = S.stationary(W, r)
            cache[key] = S.heat(W, p) + w * S.error(p, lam)
        return cache[key]
    cons = []
    if cap == 'exit':
        def c_exit(z):
            W = S.unpack(z, n, G); return (G - S.exit_sums(W)).ravel() / G
        cons.append({'type': 'ineq', 'fun': c_exit})
    elif cap != 'edge':
        raise ValueError(cap)
    try:
        res = minimize(ev, z0, method='SLSQP', bounds=[(lo, 0.0)] * nv, constraints=cons,
                       options={'maxiter': maxiter, 'ftol': 1e-14})
    except Exception:
        return None
    z = np.clip(res.x, lo, 0.0)
    W = S.unpack(z, n, G)
    m = measures(W, lam, r)
    capviol = 0.0
    if cap == 'exit':
        capviol = float(max(0.0, (S.exit_sums(W) - G).max() / G))
    m.update({'J': m['heat'] + w * m['eps'], 'z': z, 'capviol': capviol,
              'ok': bool(np.isfinite(m['heat']) and capviol <= 1e-7)})
    return m

def labelings(n):
    return S.labelings(n)

def random_start(n, G, rng, cap):
    return S.random_start(n, G, rng, cap)

def embedded_start(n, G, eps_star, lam, r=1.0):
    return S.embedded_two_state_start(n, G, eps_star, lam, r)
