# Symmetric 2-state machine on the fair fixture, reduced chain on (n, c=[a==x]).
# a==y iff (c==1,n==0) or (c==0,n==1). Memory flips c at rate alpha if a!=y (toward y), beta if a==y (away).
import numpy as np
from scipy.optimize import minimize
def stats(alpha,beta,r,e,nu):
    S=[(n,c) for n in (0,1) for c in (0,1)]; Q=np.zeros((4,4))
    for i,(n,c) in enumerate(S):
        Q[i,S.index((n,1-c))]+=r                      # x-flip
        Q[i,S.index((1-n,c))]+=nu*e if n==0 else nu*(1-e)  # n-flip
        ay=(c==1 and n==0) or (c==0 and n==1)
        Q[i,S.index((n,1-c))]+= beta if ay else alpha  # memory flip
    Q-=np.diag(Q.sum(1)); A=Q.T.copy(); A[-1]=1; b=np.zeros(4); b[-1]=1; p=np.linalg.solve(A,b)
    Pay=sum(p[i] for i,(n,c) in enumerate(S) if (c==1 and n==0) or (c==0 and n==1))
    heat=(alpha*(1-Pay)-beta*Pay)*np.log(alpha/beta); loss=sum(p[i] for i,(n,c) in enumerate(S) if c==0)
    return heat,loss
def best2(r,e,nu,D,starts=20,seed=0):
    rng=np.random.default_rng(seed); best=np.inf; arg=None
    for _ in range(starts):
        z0=rng.normal(size=2)*2
        R=minimize(lambda z: stats(np.exp(z[0]),np.exp(z[1]),r,e,nu)[0],z0,method='SLSQP',constraints=[{'type':'ineq','fun':lambda z: D-stats(np.exp(z[0]),np.exp(z[1]),r,e,nu)[1]}],bounds=[(-14,14)]*2,options={'ftol':1e-13,'maxiter':500})
        h,l=stats(np.exp(R.x[0]),np.exp(R.x[1]),r,e,nu)
        if l<=D+1e-8 and h<best: best,arg=h,np.exp(R.x)
    return best,arg
if __name__=="__main__":
    print(stats(9.89802,2.63268,1,.2,5))
    print(best2(1,.2,5,.35)); print(best2(1,.2,.5,.35))
