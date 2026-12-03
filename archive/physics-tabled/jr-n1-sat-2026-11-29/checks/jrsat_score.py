"""jrsat_score.py: applies the locked JR-N1-SAT rules (PREREG.md section 3) to jrsat_A.json and jrsat_C.json.
Usage: python3 jrsat_score.py [--toy]   (toy: reads toy_run_A.json / toy_run_C.json; prints the class, applies no bar to a scored point)
Nothing is scored by hand. Reference values are recomputed here from the closed form (jrsat_lib.two_state_reference),
and must equal jrsat_reference.out (printed for comparison)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import argparse, json, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jrsat_lib as L

REPRO_TOL = 1e-6      # G-R tolerance, relative in J
REPRO_MIN = 5         # G-R: random starts per n in {3,4} within REPRO_TOL of that n's optimum
TIE_TOL = 1e-9        # tie set, relative in J
S_LINE = 0.10
RHO_FRAC = 0.9
CONTROL_S = 0.20      # G-C
N2_GATE = 1e-6        # code gate: numeric n=2 J optimum vs closed form, relative

def load(name):
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, name)) as fh:
        return json.load(fh)

def admissible(rs):
    return [r for r in rs if r.get('ok') and np.isfinite(r.get('J', np.inf))]

def arm_summary(d, E2):
    rs = admissible(d['results'])
    if not rs:
        return None    # no admissible design: the caller scores INCONCLUSIVE (D1)
    Jbest = min(r['J'] for r in rs)
    best_n = {n: min((r['J'] for r in rs if r['n'] == n), default=np.inf) for n in (2, 3, 4)}
    rand = [r for r in rs if not r['embedded']]
    Jrand = min((r['J'] for r in rand), default=np.inf)
    repro = {n: sum(1 for r in rand if r['n'] == n and abs(r['J'] - best_n[n]) <= REPRO_TOL * abs(best_n[n])) for n in (3, 4)}
    ties = [r for r in rs if abs(r['J'] - Jbest) <= TIE_TOL * abs(Jbest)]
    for r in ties:
        r['share'] = 1.0 - r['E'] / E2
    return {'Jbest': Jbest, 'best_n': best_n, 'Jrand': Jrand, 'repro': repro, 'ties': ties, 'n_adm': len(rs)}

def cls_of(t, rho2):
    s, rho = t['share'], t['rho']
    if s > S_LINE:
        return 'MISS-LOW'
    if s < -S_LINE:
        return 'MISS-HIGH'
    return 'HIT' if rho >= RHO_FRAC * rho2 else 'MISS-LOW'   # |s| <= 0.10 with rho4 < 0.9 rho2: MISS-LOW, reason "rho < E"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--toy', action='store_true'); a = ap.parse_args()
    pre = 'toy_run_' if a.toy else 'jrsat_'
    A = load(pre + 'A.json'); C = load(pre + 'C.json')
    G = A['results'][0]['G']; f = A['results'][0]['w_over_G']
    ref = L.two_state_reference(G, f * G)
    E2, rho2, J2 = ref['E2'], ref['rho2'], ref['J2']
    print(f"reference (closed form, recomputed): G={G:.0e} w/G={f} eps*={ref['eps_star']:.6e} J2={J2:.9f} E2=rho2={E2:.6f}")
    reasons = []
    for nm, d in (('A', A), ('C', C)):
        if d['interrupted']:
            reasons.append(f"arm {nm} interrupted: {d['reason']}")
    sA = arm_summary(A, E2); sC = arm_summary(C, E2)
    FLOOR_TOL = 1e-6   # code gate 3 (PREREG section 4)
    for nm, d in (('A', A), ('C', C)):
        below = [r for r in admissible(d['results']) if r['E'] < -FLOOR_TOL or r['rho'] < -FLOOR_TOL]
        if below:
            reasons.append(f'code gate 3 failed in arm {nm}: {len(below)} admissible designs below the proved floors (measurement/code)')
        # code gate 3, Lemma A side (D1): rho <= E, and E, rho finite (rho = inf when idot_M <= 0)
        lemma = [r for r in admissible(d['results'])
                 if not (np.isfinite(r['E']) and np.isfinite(r['rho'])) or r['rho'] > r['E'] + FLOOR_TOL]
        if lemma:
            reasons.append(f'code gate 3 failed in arm {nm}: {len(lemma)} admissible designs with rho > E or a non-finite E or rho (measurement/code)')
        nerr = sum(1 for r in d['results'] if r.get('error'))
        print(f"arm {nm}: {len(d['results'])} tasks, {len(admissible(d['results']))} admissible, {nerr} recorded task exceptions (inadmissible, D1)")
    if not a.toy:      # code gate 4: recomputed reference equals jrsat_reference.out to the printed digits
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, 'jrsat_reference.out')) as fh:
            line = next(l for l in fh if l.startswith('PRIMARY:'))
        want = (f"eps*={ref['eps_star']:.6e}", f"J2={J2:.9f}", f"E2={E2:.6f}")
        if not all(t in line for t in want):
            reasons.append('code gate 4 failed: recomputed reference differs from jrsat_reference.out (measurement/code)')
    for nm, sm in (('A', sA), ('C', sC)):
        if sm is None:
            reasons.append(f'arm {nm}: no admissible design')
    if sA is None or sC is None:
        print('CLASS: INCONCLUSIVE (search-limited) -- ' + '; '.join(reasons))
        return
    n2gap = abs(sA['best_n'][2] - J2) / J2
    print(f"code gate (n=2 numeric J vs closed form): rel. gap {n2gap:.2e} (limit {N2_GATE:g})")
    if n2gap > N2_GATE:
        reasons.append('code gate n=2 failed (measurement/code)')
    gr_ok = all(sA['repro'][n] >= REPRO_MIN for n in (3, 4)) and abs(sA['Jrand'] - sA['Jbest']) <= REPRO_TOL * abs(sA['Jbest'])
    print(f"G-R (arm A): random starts within {REPRO_TOL:g} of each n's optimum: n=3 {sA['repro'][3]}, n=4 {sA['repro'][4]} (need >= {REPRO_MIN}); "
          f"best random J {sA['Jrand']:.9f} vs overall {sA['Jbest']:.9f} -> {'pass' if gr_ok else 'FAIL'}")
    if not gr_ok:
        reasons.append('G-R failed')
    sCbest = min(t['share'] for t in sC['ties'])   # strict on a straddling tie set (D1)
    gc_ok = sCbest >= CONTROL_S
    print(f"G-C (arm C, edge cap): s at the J minimum {sCbest:.4f} (need >= {CONTROL_S}) -> {'pass' if gc_ok else 'FAIL'}")
    if not gc_ok:
        reasons.append('G-C failed')
    print(f"arm A tie set ({len(sA['ties'])} designs within {TIE_TOL:g} of J = {sA['Jbest']:.9f}):")
    classes = set()
    for t in sA['ties']:
        c = cls_of(t, rho2); classes.add(c)
        print(f"  n={t['n']} lab={t['lab']} start={t['s']} E4={t['E']:.6f} s={t['share']:.4f} rho4={t['rho']:.6f} "
              f"(0.9 rho2 = {RHO_FRAC*rho2:.6f}) eps={t['eps']:.4e} -> {c}")
    if len(classes) > 1:
        reasons.append(f'tie set spans classes {sorted(classes)}')
    print(f"reported, unscored: rho4 within 20% of 0.081 (DERIVATION.md:122 original line): "
          f"{[abs(t['rho']/0.081-1) <= 0.2 for t in sA['ties']]}")
    if reasons:
        print('CLASS: INCONCLUSIVE (search-limited) -- ' + '; '.join(reasons))
    else:
        print('CLASS: ' + classes.pop())

if __name__ == '__main__':
    main()
