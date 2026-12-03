"""jr_extension.py: EXPLORATORY, written after the scored run, not a locked bar and not scored.
How the Clausius deficit rho of the J-minimizing two-state copy behaves at fixed fraction f of the derived capacity as the speed ratio G = g/r grows to very large values.
Uses jr_study.py (same directory). Closed form only; no search beyond the 1-D J minimization."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jr_study as J

def at_fraction(G, f):
    w = J.w_frac(G, f)
    e, _ = J.jmin(G, w)
    return w, e, J.rho_of(G, e), J.frac_cap(G, e)

def main():
    print("exploratory extension (not scored): rho at the J minimum when it sits at fraction f of the derived capacity")
    print("G, f, w/G, eps*G, rho, rho*ln(G)")
    for G in (1e2, 1e4, 1e8, 1e16, 1e32, 1e61):
        for f in (0.5, 0.9, 0.99):
            w, e, rho, fr = at_fraction(G, f)
            print(f"G={G:.0e} f={f}: w/G={w / G:.4g} eps*G={e * G:.4g} rho={rho:.5g} rho*ln(G)={rho * np.log(G):.4g} (frac check {fr:.4f})")
    print("fixed stake ratio w/G = 0.1, 1, 10: rho and fraction")
    for G in (1e4, 1e8, 1e16, 1e32, 1e61):
        for x in (0.1, 1.0, 10.0):
            e, _ = J.jmin(G, x * G)
            print(f"G={G:.0e} w/G={x}: eps*G={e * G:.4g} rho={J.rho_of(G, e):.5g} frac={J.frac_cap(G, e):.4f}")

if __name__ == "__main__":
    main()
