"""jrsat_run.py: the locked JR-N1-SAT search. NOT RUN BEFORE THE LOCK AND THE COMMITTED GATE READ.

Usage:  nice -n 19 python3 jrsat_run.py --arm A|C|S [--procs K] [--toy]
  A  scored arm: exit cap, primary point (G, w/G) = (1e4, 1).
  C  positive-control arm (gate G-C): edge cap, same point, same counts.
  S  secondary grid, exit cap, reported and not scored (its interruption does not affect the class).
  --toy  off-grid toy inputs for the launch rule (process/PREREG_GATE.md section 2): G = 50, w/G = 0.5, 3 random starts per
         (n, class); output toy_run_<arm>.json. No scored point is touched in toy mode.
Writes jrsat_<arm>.json (toy: toy_run_<arm>.json) next to this file. Never reads a scored output to decide anything.

Fixed counts (speed-cost PREREG.md:73): random starts per (n, decoder class) n=2: 20, n=3: 150, n=4: 100, plus one embedded
two-state start each (clones of the closed-form copy at the two-state eps*). No adaptive stopping, no extra starts.
Budget (PREREG.md section 5): 18 CPU-hours per arm, summed process CPU time of all workers (SC-B2's "3 hours per arm; 6 worker
processes", speed-cost PREREG.md:75), each worker single-threaded at nice 19. If the summed CPU time passes the budget, or
the run stops for any reason, before every task finishes, the output records interrupted = true and the class is INCONCLUSIVE.
Seeds: np.random.default_rng([20261129, arm_index, point_index, n, class_index, start]), arm_index A=0, C=1, S=2 (toy +10).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import argparse, json, sys, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jrsat_lib as L

MASTER_SEED = 20261129
COUNTS = {2: 20, 3: 150, 4: 100}
NS = (2, 3, 4)
BUDGET_CPU_S = 18 * 3600
PRIMARY = [(1e4, 1.0)]
SECONDARY = [(G, f) for G in (1e2, 1e4, 1e6) for f in (0.3, 1.0, 3.0) if not (G == 1e4 and f == 1.0)]
TOY = [(50.0, 0.5)]
ARM_INDEX = {'A': 0, 'C': 1, 'S': 2}

def points(arm, toy):
    if toy:
        return TOY
    return SECONDARY if arm == 'S' else PRIMARY

def tasks(arm, toy):
    out = []
    for pi, (G, f) in enumerate(points(arm, toy)):
        for n in NS:
            for li, lam in enumerate(L.labelings(n)):
                cnt = 3 if toy else COUNTS[n]
                for s in range(-1, cnt):          # s = -1 is the embedded two-state start
                    out.append((arm, toy, pi, G, f, n, li, lam, s))
    return out

def work(t):
    arm, toy, pi, G, f, n, li, lam, s = t
    c0 = time.process_time()
    cap = 'edge' if arm == 'C' else 'exit'
    w = f * G
    ref = L.two_state_reference(G, w)
    if s < 0:
        z0 = L.embedded_start(n, G, ref['eps_star'], lam)
    else:
        rng = np.random.default_rng([MASTER_SEED, ARM_INDEX[arm] + (10 if toy else 0), pi, n, li, s])
        z0 = L.random_start(n, G, rng, cap)
    out = {'arm': arm, 'pi': pi, 'G': G, 'w_over_G': f, 'n': n, 'lab': list(lam), 's': s, 'embedded': s < 0, 'ok': False}
    try:   # D1: an exception inside one task is recorded and that task finishes inadmissible (ok False); a stop of the arm is still an interruption
        if z0 is not None:
            r = L.solve_J(n, G, w, lam, cap, z0)
            if r is not None:
                r2 = L.solve_J(n, G, w, lam, cap, r['z'])           # one polish pass from the end point
                if r2 is not None and r2['ok'] and (not r['ok'] or r2['J'] < r['J']):
                    r = r2
                out.update({k: (float(v) if k != 'ok' else bool(v)) for k, v in r.items() if k != 'z'})
                out['z'] = [float(v) for v in r['z']]
    except Exception as e:
        out.update({'ok': False, 'error': f'{type(e).__name__}: {e}'[:200]})
    out['cpu_s'] = time.process_time() - c0
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arm', required=True, choices=['A', 'C', 'S'])
    ap.add_argument('--toy', action='store_true')
    ap.add_argument('--procs', type=int, default=6)
    a = ap.parse_args()
    T = tasks(a.arm, a.toy)
    print(f'arm {a.arm}{" (toy)" if a.toy else ""}: {len(T)} tasks, {a.procs} single-thread processes, budget {BUDGET_CPU_S} CPU-s', flush=True)
    t0 = time.time(); res = []; cpu = 0.0; interrupted = False; reason = ''
    pool = Pool(a.procs)
    try:
        for k, r in enumerate(pool.imap_unordered(work, T, chunksize=1)):
            res.append(r); cpu += r['cpu_s']
            if cpu > BUDGET_CPU_S and len(res) < len(T):
                interrupted = True; reason = f'CPU budget passed after {len(res)} of {len(T)} tasks'
                break
            if (k + 1) % 100 == 0:
                print(f'  {k+1}/{len(T)} done, wall {time.time()-t0:.0f}s, cpu {cpu:.0f}s', flush=True)
    except BaseException as e:      # any stop before the fixed counts finish is an interruption
        interrupted = True; reason = f'stopped: {type(e).__name__}'
    finally:
        pool.terminate(); pool.join()
    if len(res) < len(T):
        interrupted = True; reason = reason or f'{len(res)} of {len(T)} tasks finished'
    here = os.path.dirname(os.path.abspath(__file__))
    name = ('toy_run_' if a.toy else 'jrsat_') + a.arm + '.json'
    with open(os.path.join(here, name), 'w') as fh:
        json.dump({'arm': a.arm, 'toy': a.toy, 'n_tasks': len(T), 'n_done': len(res), 'cpu_s': cpu,
                   'wall_s': time.time() - t0, 'interrupted': interrupted, 'reason': reason, 'results': res}, fh)
    print(f'wrote {name}: {len(res)}/{len(T)} results, cpu {cpu:.0f}s, interrupted={interrupted} {reason}')

if __name__ == '__main__':
    main()
