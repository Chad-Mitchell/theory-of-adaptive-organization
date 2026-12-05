"""Independent checker: bipartite Markov jump process (x world, m memory/part).
Generator W[(x',m'),(x,m)] rates; bipartite: only x or only m changes per jump.
Computes stationary p, entropy production of each subsystem (Horowitz-Esposito 2014 split),
information flow l_M = sum over m-jumps J ln p(m'|x)/p(m|x).  Second law per part:
sigma_M = sum_{m-jumps} J ln(w/w_rev) - l_M_flowterm >= 0 (HE14 eq.)."""
import numpy as np
def stationary(W):
    n=W.shape[0]; A=W-np.diag(W.sum(0)); A=np.vstack([A,np.ones(n)]); b=np.zeros(n+1); b[-1]=1
    return np.linalg.lstsq(A,b,rcond=None)[0]
def build(nx,nm,Lx,Lm):
    """Lx[m][x',x] world rates given memory state m (world steered if depends on m);
    Lm[x][m',m] memory rates given world x."""
    N=nx*nm; W=np.zeros((N,N)); idx=lambda x,m: x*nm+m
    for x in range(nx):
        for m in range(nm):
            for x2 in range(nx):
                if x2!=x: W[idx(x2,m),idx(x,m)]=Lx[m][x2,x]
            for m2 in range(nm):
                if m2!=m: W[idx(x,m2),idx(x,m)]=Lm[x][m2,m]
    return W,idx
def analyze(nx,nm,Lx,Lm):
    W,idx=build(nx,nm,Lx,Lm); p=stationary(W).reshape(nx,nm)
    px=p.sum(1); pm=p.sum(0)
    sX=sM=lX=lM=eX=eM=0.0
    for x in range(nx):
        for m in range(nm):
            for m2 in range(nm):
                if m2>m:
                    a=Lm[x][m2,m]*p[x,m]; b=Lm[x][m,m2]*p[x,m2]
                    if a>0 and b>0:
                        J=a-b; sM+=J*np.log(a/b); eM+=J*np.log(Lm[x][m2,m]/Lm[x][m,m2])
                        lM+=J*(np.log(p[x,m2]/px[x])-np.log(p[x,m]/px[x]) - (np.log(pm[m2])-np.log(pm[m])))
            for x2 in range(nx):
                if x2>x:
                    a=Lx[m][x2,x]*p[x,m]; b=Lx[m][x,x2]*p[x2,m]
                    if a>0 and b>0:
                        J=a-b; sX+=J*np.log(a/b); eX+=J*np.log(Lx[m][x2,x]/Lx[m][x,x2])
                        lX+=J*(np.log(p[x2,m]/pm[m])-np.log(p[x,m]/pm[m]) - (np.log(px[x2])-np.log(px[x])))
    return dict(p=p,sigmaX=sX,sigmaM=sM,flowM=lM,flowX=lX,envX=eX,envM=eM)
if __name__=="__main__":
    rng=np.random.default_rng(0); bad=0
    for t in range(2000):
        nx,nm=rng.integers(2,4),rng.integers(2,4)
        Lx=[rng.exponential(size=(nx,nx)) for _ in range(nm)]
        Lm=[rng.exponential(size=(nm,nm))*rng.exponential(5) for _ in range(nx)]
        r=analyze(nx,nm,Lx,Lm)
        # stationarity: flowX + flowM = 0 ; each sigma_i >= flow_i  (HE14)
        ok = abs(r['flowX']+r['flowM'])<1e-8 and abs(r['sigmaM']-(r['envM']-r['flowM']))<1e-8 and r['sigmaM']>-1e-12 and r['sigmaX']>-1e-12
        if not ok: bad+=1
    print("HE14 bipartite checks over 2000 random steered systems, violations:",bad)
