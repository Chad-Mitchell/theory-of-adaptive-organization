"""post_run_speed_diag.py: POST-RUN diagnostic, not part of the lock and not scoring (RESULTS.md, speed finding).
Replays a fixed sample of arm A tasks with the locked code path (jrsat_run.work, unchanged) while recording each
SLSQP call's exit status, iteration count and function evaluations, and checks that the replay reproduces the
committed jrsat_A.json J exactly. Changes no class. Sample: every embedded start, plus every 10th random start for n = 3, 4."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jrsat_lib as L
import jrsat_run as R

CALLS = []
_orig = L.minimize
def _rec(*a, **k):
    res = _orig(*a, **k)
    CALLS.append({'status': int(res.status), 'nit': int(res.nit), 'nfev': int(res.nfev), 'msg': str(res.message)})
    return res
L.minimize = _rec

here = os.path.dirname(os.path.abspath(__file__))
done = {(r['n'], tuple(r['lab']), r['s']): r for r in json.load(open(os.path.join(here, 'jrsat_A.json')))['results']}
T = [t for t in R.tasks('A', False) if t[5] in (3, 4) and (t[8] < 0 or t[8] % 10 == 0)]
rows = []
for t in T:
    k0 = len(CALLS); c0 = time.process_time()
    out = R.work(t)
    calls = CALLS[k0:]
    ref = done[(t[5], tuple(t[7]), t[8])]
    rows.append((t[5], tuple(t[7]), t[8], calls, out.get('J'), ref.get('J'), out['ok'], time.process_time() - c0))
print(f'sample: {len(rows)} arm A tasks (n = 3, 4; embedded plus every 10th random start)')
same = sum(1 for r in rows if r[4] == r[5])
print(f'replay J equals committed jrsat_A.json J exactly: {same} of {len(rows)}')
for n in (3, 4):
    rs = [r for r in rows if r[0] == n]
    for which, idx in (('first solve', 0), ('polish', 1)):
        cs = [r[3][idx] for r in rs if len(r[3]) > idx]
        st = collections.Counter((c['status'], c['msg']) for c in cs)
        nit = sorted(c['nit'] for c in cs)
        print(f'n={n} {which}: {len(cs)} calls; status counts {dict(st)}; nit min/median/max {nit[0]}/{nit[len(nit)//2]}/{nit[-1]}; '
              f'nfev median {sorted(c["nfev"] for c in cs)[len(cs)//2]}')
    cpu = sorted(r[7] for r in rs)
    print(f'n={n} CPU per task (both calls) min/median/max {cpu[0]:.2f}/{cpu[len(cpu)//2]:.2f}/{cpu[-1]:.2f} s')
hit_iter = [r for r in rows if any(c['status'] == 9 for c in r[3])]
print(f'tasks with an SLSQP call stopped at maxiter (status 9): {len(hit_iter)}')
