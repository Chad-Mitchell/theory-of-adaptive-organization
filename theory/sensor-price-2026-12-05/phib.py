# Exact-to-discretization Phi^B for fair telegraph x (rate r), XOR noise n (P(n=1)=e, refresh nu), y=x^n.
# Filter: c=P(n=0|y-history)=sigmoid(u). Between y-jumps du/dt=gamma=nu(1-2e). At a y-jump u -> phi(u).
# Filter-seen jump hazard Lam(u)=c(r+nu e)+(1-c)(r+nu(1-e)). Stationary density h(u) by finite volumes.
# Calibration: P(n=0|u)=c(u). Decision rule g(u)=P(a=y|u). c0=E[g|n=0], c1=1-E[g|n=1] (prob action correct).
# Phi^B = min G(c0,c1) s.t. loss=(1-e)(1-c0)+e(1-c1)<=D, G = sum over world edges of p(w) rate KL(q_w||q_w').
import numpy as np, sys, scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy.optimize import minimize
def density(r,e,nu,du,umax=None):
    g=nu*(1-2*e); lo=np.log(r/(nu*e)); hi=np.log(nu*(1-e)/r); umin=min(lo,hi)-1e-9
    lam0=r+nu*e
    if umax is None: umax=max(lo,hi)+40*g/lam0
    n=int(np.ceil((umax-umin)/du)); u=umin+(np.arange(n)+0.5)*du
    c=1/(1+np.exp(-u)); Lam=c*(r+nu*e)+(1-c)*(r+nu*(1-e))
    up=np.log((c*r+(1-c)*nu*(1-e))/(c*nu*e+(1-c)*r))
    rows=[];cols=[];vals=[]
    i=np.arange(n)
    # drift
    rows+=list(i[:-1]);cols+=list(i[:-1]+1);vals+=[g/du]*(n-1)
    # jumps with linear interpolation
    x=(up-umin)/du-0.5; j0=np.clip(np.floor(x).astype(int),0,n-1); w1=np.clip(x-j0,0,1); j1=np.clip(j0+1,0,n-1)
    rows+=list(i);cols+=list(j0);vals+=list(Lam*(1-w1))
    rows+=list(i);cols+=list(j1);vals+=list(Lam*w1)
    Q=sp.csr_matrix((vals,(rows,cols)),shape=(n,n)); Q=Q-sp.diags(np.asarray(Q.sum(1)).ravel())
    A=Q.T.tolil(); A[0,:]=np.ones(n); b=np.zeros(n); b[0]=1
    h=spl.spsolve(A.tocsc(),b)
    return u,c,h
def KLb(a,b): return a*np.log(a/b)+(1-a)*np.log((1-a)/(1-b))
def G(c0,c1,r,e,nu):
    # w=(x,n); q(a=x|x,n)=c_n. x-flip edge keeps n: KL(Bern(c_n)||Bern(1-c_n)); n-flip: KL(c0||c1) and back
    return (1-e)*r*KLb(c0,1-c0)+e*r*KLb(c1,1-c1)+(1-e)*nu*e*KLb(c0,c1)+e*nu*(1-e)*KLb(c1,c0)
def phiB(r,e,nu,D,du):
    u,c,h=density(r,e,nu,du); h=np.maximum(h,0); h/=h.sum()
    p0=(h*c).sum(); f0=h*c/p0; f1=h*(1-c)/(1-p0)
    # ROC: thresholds on u (g=1 for u>t). c0=E[g|n=0], E[g|n=1]
    P0=np.cumsum(f0[::-1])[::-1]; P1=np.cumsum(f1[::-1])[::-1]
    # achievable region: convex hull of ROC points (P0(t),P1(t)) and their mirror (1-P0,1-P1). minimize G over hull with loss<=D
    pts=np.vstack([np.c_[P0,P1],np.c_[1-P0,1-P1],[[0,0],[1,1]]])
    # c0=E[g|0], c1=1-E[g|1]; loss=(1-e)(1-c0)+e(1-c1)
    best=(np.inf,None)
    # parametrize hull boundary by threshold + mixing; since G is convex, optimum lies on segment from ROC point to interior; brute: optimize over 2D with hull membership via ROC upper/lower envelope
    from scipy.spatial import ConvexHull
    H=ConvexHull(pts); Aeq=H.equations
    def obj(v): return G(np.clip(v[0],1e-12,1-1e-12),np.clip(v[1],1e-12,1-1e-12),r,e,nu)
    cons=[{'type':'ineq','fun':lambda v: -(Aeq[:,:2]@np.array([v[0],1-v[1]])+Aeq[:,2])},
          {'type':'ineq','fun':lambda v: D-((1-e)*(1-v[0])+e*(1-v[1]))}]
    for s0 in [(0.65,0.65),(0.8,0.5),(0.9,0.3),(0.7,0.6),(0.99,0.05)]:
        res=minimize(obj,s0,constraints=cons,method='SLSQP',bounds=[(1e-9,1-1e-9)]*2,options={'ftol':1e-15,'maxiter':1000})
        if min(cons[0]['fun'](res.x))>-1e-9 and cons[1]['fun'](res.x)>-1e-9 and res.fun<best[0]: best=(res.fun,res.x)
    # is the full-read point inside the hull?
    cx=1-D; inside=bool(np.all(Aeq[:,:2]@np.array([cx,1-cx])+Aeq[:,2]<=1e-12))
    # Bayes-snapshot discrimination of n: max over t of P0-P1
    return best, inside, float(np.max(P0-P1)), float(p0)
if __name__=="__main__":
    r,e,D=1.0,0.2,0.35
    for nu in [float(v) for v in sys.argv[1].split(',')]:
        for du in [float(v) for v in sys.argv[2].split(',')]:
            (v,x),ins,ks,p0=phiB(r,e,nu,D,du)
            PhiX=G(1-D,1-D,r,e,nu)
            print(f"nu={nu} du={du}: Phi^B={v:.6f} at (c0,c1)=({x[0]:.5f},{x[1]:.5f}); Phi_X={PhiX:.6f}; full-read point in filter set: {ins}; KS(n|filter)={ks:.4f}; P(n=0) check={p0:.5f}",flush=True)
