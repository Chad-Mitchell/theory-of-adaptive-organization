# Mission 4 track 1: best heat of an m-state memory reading y = x XOR n (fair telegraph, rate r), equal-rate constraint.
# Controller rates k_y(s->s') depend only on (y, s). Heat s_M = sum_{i, s->s'} p(i) k (theta_ss' - theta_s's).
# Loss = P(a(s) != x) <= D. Analytic adjoint gradients; SLSQP multistart. Results appended to JSONL (resumable).
import numpy as np, json, sys, os, time
from scipy.optimize import minimize
def world(r,e,nu):
    W=np.zeros((4,4))
    for x in range(2):
        for n in range(2):
            i=2*x+n
            W[i,2*(1-x)+n]=r if x==0 else float(os.environ.get('R2',r))
            W[i,2*x+(1-n)]=nu*e if n==0 else nu*(1-e)
    return W
class Prob:
    def __init__(s,r,e,nu,m,act,cap=10.0):
        s.W=world(r,e,nu); s.m=m; s.act=np.array(act); s.cap=cap
        s.Y=np.array([(w//2)^(w%2) for w in range(4)]); s.X=np.array([w//2 for w in range(4)])
        s.pairs=[(a,b) for a in range(m) for b in range(m) if a!=b]; s.np=2*len(s.pairs)
        N=4*m; s.N=N
        s.Qw=np.zeros((N,N))
        for w in range(4):
            for w2 in range(4):
                if s.W[w,w2]>0:
                    for q in range(m): s.Qw[w*m+q,w2*m+q]=s.W[w,w2]
        s.ell=np.array([float(s.act[q]!=s.X[w]) for w in range(4) for q in range(m)])
        # index lists: param idx t=(y,pair) -> list of (i,j) full-state edges
        s.I=[];s.J=[];s.T=[];s.Trev=[]
        P=len(s.pairs)
        for y in range(2):
            for pi,(a,b) in enumerate(s.pairs):
                t=y*P+pi; tr=y*P+s.pairs.index((b,a))
                for w in range(4):
                    if s.Y[w]==y: s.I.append(w*m+a); s.J.append(w*m+b); s.T.append(t); s.Trev.append(tr)
        s.I=np.array(s.I);s.J=np.array(s.J);s.T=np.array(s.T);s.Trev=np.array(s.Trev)
        s._z=None
    def solve(s,z):
        if s._z is not None and np.array_equal(z,s._z): return
        k=np.exp(z); Q=s.Qw.copy(); np.add.at(Q,(s.I,s.J),k[s.T]); Q-=np.diag(Q.sum(1))
        A=Q.T.copy(); A[-1,:]=1; b=np.zeros(s.N); b[-1]=1
        p=np.linalg.solve(A,b); s.p=p; s.Q=Q; s.k=k; s._z=z.copy()
        fl=p[s.I]*k[s.T]; d=z[s.T]-z[s.Trev]
        s.heat=float(fl@d); s.loss=float(p@s.ell)
        s.fl=fl; s.d=d
    def adj(s,g):  # returns d(g.p)/dz via adjoint
        g=g-(s.p@g); A=s.Q.copy(); A[-1,:]=0; A[:, -1]+=0
        # solve Q lam = g with gauge lam[-1]=0 : use lstsq on augmented
        M=np.vstack([s.Q,np.eye(s.N)[-1]]); lam=np.linalg.lstsq(M,np.append(g,0),rcond=None)[0]
        contrib=-s.p[s.I]*s.k[s.T]*(lam[s.J]-lam[s.I])
        out=np.zeros(s.np); np.add.at(out,s.T,contrib); return out
    def f(s,z):
        s.solve(z); return s.heat
    def df(s,z):
        s.solve(z)
        # explicit: d/dz_t of sum fl*d : fl depends on k_T (fl*1 for t==T), d depends +1 for T, -1 for Trev
        ex=np.zeros(s.np); np.add.at(ex,s.T,s.fl*s.d+s.fl); np.add.at(ex,s.Trev,-s.fl)
        gp=np.zeros(s.N); np.add.at(gp,s.I,s.k[s.T]*s.d)
        return ex+s.adj(gp)
    def L(s,z): s.solve(z); return s.loss
    def dL(s,z): s.solve(z); return s.adj(s.ell)
def run(r,e,nu,D,m,act,seed,cap=None,sd=None):
    cap=float(os.environ.get('CAP',10.0)) if cap is None else cap; sd=float(os.environ.get('SD',2.0)) if sd is None else sd
    pr=Prob(r,e,nu,m,act,cap); rng=np.random.default_rng(seed)
    z0=rng.normal(size=pr.np)*sd
    if os.environ.get('START')=='chain':  # integrator chain: y=1 pushes up, y=0 pushes down, small noise; non-neighbour rates tiny
        P=len(pr.pairs); a,b=rng.uniform(0,4),rng.uniform(-4,2)
        for y in range(2):
            for pi,(s1,s2) in enumerate(pr.pairs):
                up=(s2==s1+1); dn=(s2==s1-1)
                v=-cap*0.8
                if up: v=a if y==1 else b
                if dn: v=a if y==0 else b
                z0[y*P+pi]=v+rng.normal()*0.3
    cons=[{'type':'ineq','fun':lambda z: D-pr.L(z),'jac':lambda z: -pr.dL(z)}]
    best=None
    for it in range(3):
        res=minimize(pr.f,z0,jac=pr.df,constraints=cons,bounds=[(-cap,cap)]*pr.np,method='SLSQP',options={'maxiter':3000,'ftol':1e-12})
        z0=res.x
    pr.solve(res.x)
    return dict(heat=pr.heat,loss=pr.loss,ok=bool(res.success) and pr.loss<=D+1e-7,z=list(np.round(res.x,6)),msg=res.message)
if __name__=="__main__":
    # usage: mem.py r e nu D m nstarts out.jsonl [k_list]
    r,e,nu,D=map(float,sys.argv[1:5]); m=int(sys.argv[5]); ns=int(sys.argv[6]); out=sys.argv[7]
    ks=[int(v) for v in sys.argv[8].split(',')] if len(sys.argv)>8 else [m//2]
    done=set()
    if os.path.exists(out):
        for l in open(out):
            d=json.loads(l); done.add((d['nu'],d['m'],d['k'],d['seed']))
    for k in ks:
        act=[0]*(m-k)+[1]*k
        for sd in range(ns):
            if (nu,m,k,sd) in done: continue
            t=time.time(); R=run(r,e,nu,D,m,act,1000*m+sd)
            R.update(nu=nu,m=m,k=k,seed=sd,D=D,e=e,r=r,secs=round(time.time()-t,1))
            with open(out,'a') as fh: fh.write(json.dumps(R)+"\n")
