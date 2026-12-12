"""Conditional-path quadrature for Table 3. Seeds 1--8, ordinary burn 3.
The seed-1 checks also compare right quadrature with a Lyapunov integral and prepend three units of past.
"""
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov
from balanced import PI, dynamics
from designs import history_design

DURATIONS = {'A':(40,20,6),'D':(30,10,3),'E':(30,10,3),'F':(20,6,2)}


def chain(i, span, rng, R):
    """Holds in fast time, using audit/t2's RNG order (one uniform per jump)."""
    cumulative = (R/R.sum(axis=1)[:,None]).cumsum(1)
    means = 1/R.sum(axis=1)
    elapsed = 0.
    labels, durations = [], []
    while elapsed < span:
        labels.append(i)
        dt = rng.exponential(means[i])
        durations.append(dt)
        elapsed += dt
        i = cumulative[i].searchsorted(rng.random())
    return np.array(labels), np.array(durations)


class Propagator:
    def __init__(self,A,g):
        n = len(A); Q = np.zeros_like(A)
        Q[n//2:,n//2:] = 2*np.eye(n//2)
        self.center = np.linalg.solve(A,-g)
        self.C = solve_continuous_lyapunov(A,-Q)
        self.C = (self.C+self.C.T)/2
        self.H = solve_continuous_lyapunov(A.T,-Q/2)
        assert np.max(abs(A.T@self.H+self.H@A+Q/2))<1e-10
        assert np.linalg.norm(self.center[n//2:])<1e-12
        self.lam, self.V = np.linalg.eig(A)
        self.inv = np.linalg.inv(self.V)
        for h in (.001,1.,10.):
            assert np.max(abs(self.phi(np.array([h]))[0]-expm(h*A)))<1.e-10

    def phi(self,dt):
        return ((self.V * np.exp(np.outer(dt,self.lam))[:,None,:]) @ self.inv).real


def propagate(start, labels, dt, flows, nsub):
    # Evolve once per hold. Sample its interior afterwards by batched congruence.
    mu, C = start
    n = len(mu)
    readings = np.array([0,1,1,0])[labels]
    steps = np.empty((len(dt),n,n))
    for k,flow in enumerate(flows):
        steps[readings==k] = flow.phi(dt[readings==k])
    means = np.empty((len(dt),n)); covs = np.empty_like(steps)
    for i,(P,k) in enumerate(zip(steps,readings)):
        flow = flows[k]
        means[i],covs[i] = mu,C
        mu = P @ (mu-flow.center) + flow.center
        C = P @ (C-flow.C) @ P.T + flow.C
    if nsub == -1:
        # For Z centered on the frozen equilibrium mean, d E[Z' H Z]/dt
        # = -E|u|^2 + 2 tr H_uu. Sum boundary differences before rounding.
        d = n//2
        v = np.vstack((means,mu))
        S = np.concatenate((covs,C[None]))
        total = .5*(np.linalg.slogdet(C)[1]-np.linalg.slogdet(start[1])[1])
        for k,flow in enumerate(flows):
            z = v-flow.center
            energy = np.sum((z@flow.H)*z,axis=1)+np.einsum('nij,ij->n',S,flow.H)
            select = readings==k
            total += (2*np.trace(flow.H[d:,d:])-d)*dt[select].sum()-np.diff(energy)[select].sum()
        return total
    if not nsub:
        return mu,C
    out_mu = np.empty((len(dt),nsub,n)); out_C = np.empty((len(dt),nsub,n,n))
    for k,flow in enumerate(flows):
        mask = readings==k
        P = flow.phi(np.outer(dt[mask],np.arange(1,nsub+1)/nsub).ravel()).reshape(-1,nsub,n,n)
        out_mu[mask] = (P @ (means[mask]-flow.center)[:,None,:,None])[...,0]+flow.center
        out_C[mask] = P @ (covs[mask]-flow.C)[:,None] @ P.swapaxes(-1,-2)+flow.C
    return out_mu.reshape(-1,n),out_C.reshape(-1,n,n)


def sample(seed,nu,duration,a,flows,R,nsub=4,extend=False):
    rng = np.random.default_rng(seed)
    i = rng.choice(4,p=PI)
    labels,dt = chain(i,(duration+3)*nu,rng,R)
    moment = lambda j: (a['mu'][j],a['C'][j])
    start = moment(i)
    if extend:
        # Reversibility gives the conditional past given i at -3. Reuse the
        # identical forward path to isolate sensitivity to initialization.
        past,lag = chain(i,3*nu,np.random.default_rng(100+seed),R)
        lag[-1] = 3*nu-lag[:-1].sum()
        start = propagate(moment(past[-1]),past[::-1],lag[::-1],flows,0)
    ends = dt.cumsum()-3*nu
    j = ends.searchsorted(0.)
    start = propagate(start,labels[:j],dt[:j],flows,0)
    dt = dt[j:]
    if nsub == -1:
        # Integrate over the full window; clip the first and last holds exactly.
        start = propagate(start,labels[j:j+1],dt[:1]-ends[j],flows,0)
        spans = np.diff(np.r_[0.,ends[j:-1],duration*nu])
        return propagate(start,labels[j:],spans,flows,-1)/(duration*a['heat_kin'])
    mu,C = propagate(start,labels[j:],dt,flows,nsub)
    t = (ends[j:,None]-np.outer(dt,np.arange(nsub-1,-1,-1)/nsub)).ravel()
    # Retain complete right endpoints as in the original audit. Do not
    # include a partial last panel evaluated beyond the observation window.
    keep = (t>0)&(t<=duration*nu)
    w = np.minimum(t,np.repeat(dt/nsub,nsub))[keep]
    w /= w.sum()
    d = mu.shape[-1]//2
    u = mu[keep,d:]; C = C[keep]
    tri = np.trace(np.linalg.inv(C)[:,d:,d:],axis1=1,axis2=2)
    uu = C[:,d:,d:]+u[:,:,None]*u[:,None,:]
    r2 = tri + np.trace(uu,axis1=1,axis2=2) - 2*d
    op = np.linalg.eigvalsh(uu)[:,-1]
    assert r2.min()>-1.e-11 and np.all(op<=(1+np.sqrt(r2.clip(min=0)))**2+1.e-10)
    first = t[keep]<=nu
    return np.array([w@r2*nu/a['heat_kin'],w@tri,np.sqrt(r2[first].max()),op[first].max()])


def paths(name,level):
    nu = 10**level
    design,frame,a = history_design(name,nu)
    A,g,R,_,_ = dynamics(*design,frame=frame)
    flows = [Propagator(A[i],g[i]) for i in range(2)]
    args = (nu,DURATIONS[name][level-2],a,flows,R)
    one = sample(1,*args)
    ratios = np.array([sample(i,*args,nsub=-1) for i in range(1,9)])
    burn = abs(sample(1,*args,nsub=-1,extend=True)-ratios[0])
    mesh = ratios[0]-one[0]
    eig = abs(np.linalg.eigvals(design[0]))
    spread = eig.max()/eig.min()
    return a,spread,one,ratios.mean(),ratios.std(ddof=1)/np.sqrt(8),burn,mesh


if __name__=='__main__':
    for name in DURATIONS:
        for level in range(2,5):
            a,spread,one,avg,se,burn,mesh = paths(name,level)
            print(name,level,a['heat_kin'],spread,*one,avg,se,burn,mesh,flush=True)
