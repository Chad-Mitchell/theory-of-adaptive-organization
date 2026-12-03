"""jrsat_reference.py: closed-form two-state reference values for JR-N1-SAT, recomputed here and committed with the lock.
No search. Part of the lock (PREREG.md section 2). Usage: python3 jrsat_reference.py > jrsat_reference.out

1. eps*, J2, E2 = rho2 at the J minimum of the two-state copy (jr_study.jmin, on main), primary point and secondary grid.
2. An independent re-derivation of the same minimum (own 1-D scan, not jr_study), agreement printed.
3. An exact stationary-chain check of the two-state copy at eps*: heat, error, idot_M, E and rho from sc_lib/jr_study,
   against the closed form (rho2 must equal E2, since idot_M = r L(eps) at the copy).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jrsat_lib as L

PRIMARY = (1e4, 1.0)                         # (G, w/G)
SECONDARY = [(G, f) for G in (1e2, 1e4, 1e6) for f in (0.3, 1.0, 3.0)]

def own_jmin(G, w, r=1.0):
    wall = r / (G + 2 * r)
    def Q(e):
        am = (e * G - r * (1 - 2 * e)) / (1 - e)
        return np.inf if am <= 0 else r * (1 - 2 * e) * np.log(G / am)
    J = lambda u: Q(wall * (1 + np.exp(u))) + w * wall * (1 + np.exp(u))
    us = np.linspace(-30, np.log(0.5 / wall - 1) - 1e-9, 20001)
    k = int(np.argmin([J(u) for u in us]))
    res = minimize_scalar(J, bounds=(us[max(k - 1, 0)], us[min(k + 1, len(us) - 1)]), method='bounded', options={'xatol': 1e-13})
    e = wall * (1 + np.exp(res.x)); q = Q(e)
    return e, q + w * e, q / (r * (1 - 2 * e) * np.log((1 - e) / e)) - 1

def main():
    print("JR-N1-SAT closed-form two-state reference (no search)")
    print("G, w/G, wall, eps*, eps*/wall, J2, E2 (= rho2), own-scan eps*, own-scan E2, rel. diff E2")
    for (G, f) in [PRIMARY] + SECONDARY:
        w = f * G
        ref = L.two_state_reference(G, w)
        e2, J2b, E2b = own_jmin(G, w)
        tag = "PRIMARY" if (G, f) == PRIMARY else "secondary"
        print(f"{tag}: G={G:.0e} w/G={f} wall={ref['wall']:.6e} eps*={ref['eps_star']:.6e} eps*/wall={ref['eps_star']/ref['wall']:.4f} "
              f"J2={ref['J2']:.9f} E2={ref['E2']:.6f} | own eps*={e2:.6e} own E2={E2b:.6f} rel.diff={abs(E2b-ref['E2'])/ref['E2']:.2e}")
    G, f = PRIMARY; w = f * G
    ref = L.two_state_reference(G, w)
    W = L.JR.two_state_W(G, ref['eps_star'])
    m = L.measures(W, (0, 1))
    print("exact chain check at the primary point (two-state copy at eps*):")
    print(f"  heat={m['heat']:.9f} (closed {ref['heat2']:.9f})  eps={m['eps']:.9e} (eps* {ref['eps_star']:.9e})")
    print(f"  idot_M={m['idot_M']:.9f}  r L(eps*)={L.floor_heat(ref['eps_star']):.9f}")
    print(f"  E={m['E']:.6f}  rho={m['rho']:.6f}  (closed E2 = rho2 = {ref['E2']:.6f})")
    print(f"  bars derived from rho2: HIT needs rho4 >= 0.9*rho2 = {0.9*ref['rho2']:.6f}; s line 0.10 on E2 = {ref['E2']:.6f}")

if __name__ == '__main__':
    main()
