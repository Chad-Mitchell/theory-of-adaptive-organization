# General continuum (n->inf) corridor program for a binary world + fast channel w[x,y] (my derivation, generalising M7 A §3.2-3.3):
# tilted channel P'_x(y)=w_xy s_y/d_x, d_x=sum_y w_xy s_y; alpha_x=E_{P'_x}[beta] (drift toward E1), B_x=E_{P'_x}[beta^2].
# From E0 (entry scale lam):  R_x = lam d_x h(alpha_x),  Q_x = lam d_x [ (B_x/alpha_x)(h(alpha_x)-1) + alpha_x ],  h(a)=a e^a/(e^a-1)
# From E1 (entry scale lam'): same with alpha -> -alpha.  4-state chain (x,E); world flips with rates W^E (steering allowed).
import numpy as np, sys, json; sys.path.insert(0,'.')
from scipy.optimize import minimize
from cases import CASES
def h(a): a=np.where(np.abs(a)<1e-9,1e-9,a); return a*np.exp(a)/np.expm1(a)
def evalp(theta,cs):
    w=cs['w']; nY=w.shape[1]; s=np.exp(theta[:nY]); beta=theta[nY:2*nY]; lam,lam2=np.exp(theta[2*nY:2*nY+2])
    d=w@s; P=w*s/d[:,None]; al=P@beta; B=P@(beta**2)
    R0=lam*d*h(al); Q0=lam*d*((B/al)*(h(al)-1)+al)
    R1=lam2*d*h(-al); Q1=lam2*d*((B/(-al))*(h(-al)-1)-al)
    H=cs['H']; HE=[H[0],H[0]] if len(H)==1 else H
    # states (x,E): idx 2*E+x
    G=np.zeros((4,4))
    for E in (0,1):
        for x in (0,1):
            i=2*E+x; G[i,2*E+(1-x)]=HE[E][x,1-x]
            if E==0: G[i,2+x]=R0[x]
            else: G[i,x]=R1[x]
    np.fill_diagonal(G,-G.sum(1)); A=G.T.copy(); A[-1]=1; b=np.zeros(4); b[-1]=1; p=np.linalg.solve(A,b)
    heat=p[0]*Q0[0]+p[1]*Q0[1]+p[2]*Q1[0]+p[3]*Q1[1]; loss=p[1]+p[2]; return heat,loss
def solve(cs,D,starts=40,seed=0):
    nY=cs['w'].shape[1]; rng=np.random.default_rng(seed); best=None
    for k in range(starts):
        t0=np.concatenate([rng.normal(0,1,nY),rng.normal(0,2,nY),rng.normal(0,1,2)])
        cons=[{'type':'ineq','fun':lambda t: D-evalp(t,cs)[1]}]
        try:
            R=minimize(lambda t: evalp(t,cs)[0],t0,constraints=cons,method='SLSQP',options={'maxiter':2000,'ftol':1e-15})
            hh,ll=evalp(R.x,cs)
        except Exception: continue
        if np.isfinite(hh) and ll<=D+1e-8 and hh>0 and (best is None or hh<best[0]): best=(hh,ll,R.x)
    return best
if __name__=="__main__":
    import warnings; warnings.filterwarnings('ignore')
    for name in sys.argv[1:]:
        cs,D=CASES[name]; b=solve(cs,D)
        cbv=[json.loads(l) for l in open('res/cb_%s.jsonl'%name)] if __import__('os').path.exists('res/cb_%s.jsonl'%name) else []
        print('%-8s reduced=%.7f loss=%.6f theta=%s | cb: %s'%(name,b[0],b[1],np.round(b[2],4).tolist(),[(c['n'],round(c['heat'],6)) for c in cbv]),flush=True)
