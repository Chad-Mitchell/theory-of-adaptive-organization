"""Independent finite-state checks of the lower certificates. No fitted models."""
import numpy as np
from scipy.special import expit
from check import setup, fixed, beta

rng=np.random.default_rng(20261205)
worst_edge=worst_repair=worst_total=np.inf
worst_res=0.
for trial in range(500):
    n=int(rng.integers(3,8)); ny=int(rng.integers(2,7))
    w=rng.dirichlet(np.full(ny,.8),size=2)
    if np.ptp(np.log(w[1]/w[0]))<.2:
        w[0]=[.7]+[.3/(ny-1)]*(ny-1)
    a=rng.integers(0,2,n); a[:2]=[0,1]
    kap=rng.uniform(-.95,.95)
    rates=np.exp(rng.uniform(-3.,3.,(ny,n,n)))
    rates[:,np.arange(n),np.arange(n)]=0.
    R=np.zeros((2*n,2*n))
    ix=np.arange(n)
    for x in [0,1]:
        R[x*n+ix[:,None],x*n+ix]=np.tensordot(w[x],rates,axes=1)
        R[x*n+ix,(1-x)*n+ix]=1+kap*(2*(x!=a)-1)
    np.fill_diagonal(R,-R.sum(axis=1))
    A=R.T.copy(); A[-1]=1.
    p=np.linalg.solve(A,np.eye(2*n)[-1]).reshape(2,n)
    ps=p.sum(axis=0); zs=np.log(p[1]/p[0])
    py=w.T@p
    _,mid,S,C=setup(w)
    pot=np.log(ps)+(C-1)*(np.logaddexp(0.,zs)-np.logaddexp(0.,zs+mid))
    pi=p/ps
    H=I=0.
    for s in range(n):
        for t in range(s+1,n):
            f,b=rates[:,s,t],rates[:,t,s]
            jy=py[:,s]*f-py[:,t]*b
            jx=p[:,s]*(w@f)-p[:,t]*(w@b)
            h=jy@np.log(f/b); i=jx@np.log(pi[:,t]/pi[:,s])
            worst_edge=min(worst_edge,h-C*i)
            worst_repair=min(worst_repair,h-C*i-jy.sum()*(pot[t]-pot[s]))
            H+=h; I+=i
    P=ps[a==1].sum()
    M=np.sum((2*a-1)*(p[1]-p[0]))
    phi=(M-kap)*2*np.arctanh(M)
    bound=fixed(w,M,kap,P)
    worst_total=min(worst_total,H-bound)
    worst_res=max(worst_res,abs(p.ravel()@R).max())
    assert H-C*I>=-2e-8 and I>=phi-2e-12 and H>=I-2e-9
assert worst_repair>=-2e-8 and worst_total>=-2e-8
print(f"500 cyclic graphs: min raw edge slack={worst_edge:.6f}; potential-corrected={worst_repair:.6f}")
print(f"min heat minus conditional bound={worst_total:.6f}; max stationarity residual={worst_res:.2g}")

# A marginally balanced BAC edge approaching the sharp local multiplier, with
# unequal memory masses so that cancellation of the mass log is also tested.
w=np.array([[.9,.1],[.3,.7]])
sel,mid,S,C=setup(w)
h=np.log(w[1,sel]/w[0,sel]); z=-mid
for delta in [.1,.01,.001,.0001]:
    ux=expit(z+h); q=expit(z); r=expit(z+delta)
    f=1/(delta*np.sqrt(beta(z,mid,S,1)*ux*(1-ux)))
    g=f-np.array([-1.,1.])
    ps=.37*np.array([1-q,q]); pt=.63*np.array([1-r,r])
    a=f/(ps@w[:,sel]); b=g/(pt@w[:,sel])
    jxy=ps[:,None]*w[:,sel]*a-pt[:,None]*w[:,sel]*b
    heat=jxy.sum(axis=0)@np.log(a/b)
    info=jxy.sum(axis=1)@np.log((pt/pt.sum())/(ps/ps.sum()))
    assert abs(jxy.sum())<1e-10 and heat/info>=C-1e-6
    print(f"local BAC delta={delta:g}: H/I={heat/info:.8f} (C={C:.8f})")
