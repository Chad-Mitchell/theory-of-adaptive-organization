"""Repeat the audit/t5 seed-1 search with balanced proposals and save designs.
Run python3 -B proxy.py 2 (likewise 3,5); optimizer trajectories may vary by BLAS.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import json
import sys
import numpy as np
from scipy.special import ndtr
from scipy.optimize import minimize
from balanced import moments, checked, PI


def unpack(x,d):
    k = 0
    def mat():
        nonlocal k
        L = np.diag(np.exp(x[k:k+d])); k += d
        O = np.zeros((d, d)); iu = np.triu_indices(d, 1); il = np.tril_indices(d, -1)
        n_ = len(iu[0]); O[iu] = x[k:k+n_]; k += n_; O[il] = x[k:k+n_]; k += n_
        S = np.sqrt(np.exp(x[k-2*n_-d:k-2*n_]))   # scale off-diagonals by sqrt of the diagonal stiffness
        return L + O*np.outer(S, S)
    Kp = mat(); Km = mat(); fp = x[k:k+d]; fm = x[k+d:k+2*d]
    return Kp, Km, fp, fm


def proxy(a):
    d = a['mu'].shape[1]//2
    q = a['mu'][:,:d].reshape(2,2,d)
    means = (2*PI[:2]) @ q
    delta = q-means[:,None,:]
    pooled = PI @ (a['C'][:,:d,:d] + delta.reshape(4,d,1)*delta.reshape(4,1,d)).reshape(4,-1)
    diff = means[0]-means[1]
    return ndtr(-.5*np.sqrt(diff @ np.linalg.solve(pooled.reshape(d,d),diff)))


def design(x,d):
    return (*unpack(x,d), .001, 1000.)


def search(d):
    rng = np.random.default_rng(1)
    nod = d*(d-1)//2
    def objective(x):
        # Guard the numerical range of optimizer proposals. These are search
        # restrictions, not a stability classification or a feasibility test.
        if np.max(abs(x))>100:
            return np.inf
        trial = design(x,d)
        sv = np.linalg.svd(np.array(trial[:2]),compute_uv=False)
        if sv.max()>1.e8 or sv.min()<1.e-3:
            return np.inf
        try:
            a = moments(trial, trial=True)
            s = a['heat_work']
            if s>0 and abs(s-a['heat_kin'])<1e-7*max(1,s):
                return s+300*max(0,proxy(a)-.35)
        except np.linalg.LinAlgError:
            pass
        return np.inf

    results=[]
    for start in range(20):
        for attempt in range(31):
            lk = rng.uniform(0,np.log(1e6),d)
            lr = np.log(10**rng.uniform(4,6))*rng.choice([-1,1],d)*(rng.random(d)<.5)
            sd = .3 if attempt else .5
            x = np.r_[lk,rng.normal(0,sd,2*nod),lk+lr,rng.normal(0,sd,2*nod),rng.normal(0,2,2*d)]
            if np.isfinite(objective(x)):
                break
        else:
            print('no start',d,start,flush=True)
            continue
        r = minimize(objective,x,method='Nelder-Mead',options=dict(maxfev=6000,xatol=1e-7,fatol=1e-10,adaptive=True))
        a = checked(design(r.x,d))
        print(d,start,a['abscissa'],a['heat_work'],proxy(a),a['errors'],flush=True)
        results.append(dict(start=start,attempt=attempt,x=r.x.tolist()))
    with open(f'proxy_{d}.json','w') as f:
        json.dump(results,f,indent=1)


def endpoints(d):
    """Recompute every saved endpoint, including those above the proxy cutoff."""
    from pathlib import Path
    rows = json.loads(Path(__file__).with_name(f'proxy_{d}.json').read_text())
    assert len({r['start'] for r in rows}) == len(rows)
    answers = []
    for row in rows:
        a = checked(design(np.array(row['x']),d))
        assert a['abscissa'] < 0
        answers.append((a['heat_work'],proxy(a),a['gauss_switch'],row['start']))
    return sorted(answers)


def shortlist(d):
    return [r for r in endpoints(d) if r[1]<=.3501]


if __name__=='__main__':
    search(int(sys.argv[1]))
