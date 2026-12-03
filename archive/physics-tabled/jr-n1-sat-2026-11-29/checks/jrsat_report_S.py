"""jrsat_report_S.py: POST-RUN report of arm S (PREREG section 3, "Reported, not scored"). Not on the scored path,
applies no bar and changes no class. For each secondary point: the J minimum over admissible designs, its s = 1 - E/E2
and rho4 against the closed-form two-state reference (tie set 1e-9 relative, as the scorer), the best J per n, and
admissible counts. Then the least-squares slope of rho4 against 1/ln G at each w/G over the arm S points."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jrsat_lib as L
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, 'jrsat_S.json')))
print(f"arm S: {len(d['results'])} tasks, interrupted={d['interrupted']} {d['reason']}, cpu {d['cpu_s']:.0f}s")
pts = sorted({(r['G'], r['w_over_G']) for r in d['results']})
fit = {}
for G, f in pts:
    ref = L.two_state_reference(G, f * G)
    rs = [r for r in d['results'] if r['G'] == G and r['w_over_G'] == f]
    adm = [r for r in rs if r.get('ok') and np.isfinite(r.get('J', np.inf))]
    nerr = sum(1 for r in rs if r.get('error'))
    Jb = min(r['J'] for r in adm)
    ties = [r for r in adm if abs(r['J'] - Jb) <= 1e-9 * abs(Jb)]
    s = [1 - r['E'] / ref['E2'] for r in ties]; rho = [r['rho'] for r in ties]
    gap = {n: (min((r['J'] for r in adm if r['n'] == n), default=np.inf) - ref['J2']) / ref['J2'] for n in (2, 3, 4)}
    print(f"G={G:.0e} w/G={f}: adm {len(adm)}/{len(rs)}, exceptions {nerr}; J2={ref['J2']:.9f} E2=rho2={ref['E2']:.6f}; "
          f"J min {Jb:.9f}; tie set {len(ties)} (n {sorted({r['n'] for r in ties})}); s in [{min(s):.2e}, {max(s):.2e}]; "
          f"rho4 in [{min(rho):.6f}, {max(rho):.6f}] (0.9 rho2 {0.9*ref['E2']:.6f}); best-J gap to J2 by n: "
          + ", ".join(f"n={n} {gap[n]:+.2e}" for n in (2, 3, 4)))
    fit.setdefault(f, []).append((1 / np.log(G), float(np.mean(rho))))
for f, xy in sorted(fit.items()):
    x, y = np.array(xy).T
    if len(x) >= 2:
        sl, ic = np.polyfit(x, y, 1)
        print(f"w/G={f}: rho4 vs 1/ln G over arm S points (G = {', '.join(f'{np.exp(1/v):.0e}' for v in x)}): slope {sl:.4f}, intercept {ic:.4f}")
