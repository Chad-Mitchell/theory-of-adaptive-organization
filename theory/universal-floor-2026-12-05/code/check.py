"""Mission 9 replay: deterministic finite generators, LPs, causal trees and resource ledgers.
Run with python3 -B; no files, network, optional solver services, or random searches for optima.
"""
import itertools as it
import numpy as np
from math import log2
from scipy.optimize import linprog

rng = np.random.default_rng(20261205)


def gen(r):
    a = np.array(r, dtype=float, copy=True)
    np.fill_diagonal(a, 0)
    a[np.diag_indices_from(a)] = -a.sum(axis=1)
    return a


def stat(g):
    a = g.T.copy()
    a[-1] = 1
    c = np.zeros(len(a))
    c[-1] = 1
    p = np.linalg.solve(a, c)
    assert min(p) > 0 and np.abs(p @ g).max() < 5e-8
    return p


def system(w, L, k):
    X, Y = w.shape
    S = len(L)
    G = np.zeros((X, S, X, S))
    for x, s in it.product(range(X), range(S)):
        G[x,s,:,s] += L[s,x]
        G[x,s,x,:] += w[x] @ k[:,s,:]
    return gen(G.reshape(X*S, X*S))


def center(w):
    X,Y = w.shape
    rows,b = [],[]
    for x,j,y in it.product(range(X),range(X),range(Y)):
        r = np.zeros(X+1)
        r[j] += 1; r[x] -= 1; r[-1] = -1
        rows.append(r); b.append(-np.log(w[x,y]/w[j,y]))
    r = linprog([0]*X+[1], A_ub=rows, b_ub=b,
                bounds=[(0,0)]+[(None,None)]*(X-1)+[(0,None)],method="highs")
    assert r.success
    return r.x[:-1],r.x[-1]


def fast():
    geo, corrected, raw, cyl, nlearn = np.inf, np.inf, np.inf, np.inf, 0
    residual = merge_res = 0.
    for case in range(84):
        X = 3+case%2; Y = X; S = X+case%3
        w = rng.uniform(.03,.4,(X,Y))+np.eye(X)
        w /= w.sum(axis=1)[:,None]
        L = np.array([gen(rng.uniform(.1,2,(X,X))) for _ in range(S)])
        k = rng.lognormal(0,.65,(Y,S,S))
        for y in range(Y):
            k[y,:,y] *= 7
            k[y] = gen(k[y])
        G = system(w,L,k); p = stat(G).reshape(X,S)
        m = p.sum(axis=0); q = p/m
        g,R = center(w); C = 1/np.tanh(R/4)**2
        V = np.log(m)-(C-1)*np.log(np.exp(g) @ q)
        H=I=adjust=0.; div=np.zeros_like(p)
        for i,j in it.combinations(range(S),2):
            for y in range(Y):
                a,b=k[y,i,j],k[y,j,i]
                J=w[:,y]*(p[:,i]*a-p[:,j]*b)
                u=m[i]*a/(m[j]*b); v=m[j]*b
                J2=v*w[:,y]*(u*q[:,i]-q[:,j])
                residual=max(residual,np.max(np.abs(J2-J)))
                div[:,i]+=J2; div[:,j]-=J2
                heat=J.sum()*np.log(a/b)
                flow=J @ np.log(q[:,j]/q[:,i])
                raw=min(raw,heat-C*flow)
                corrected=min(corrected,heat-C*flow-J.sum()*(V[j]-V[i]))
                adjust+=J.sum()*np.log(u); H+=heat; I+=flow
                # Split the rates into two nonproportional parallel mechanisms.
                A=w[:,y]@p[:,i]; B=w[:,y]@p[:,j]
                hs=sum((A*f*a-B*h*b)*np.log(f*a/(h*b)) for f,h in ((.8,.3),(.2,.7)))
                merge_res=max(merge_res,heat-hs)
        source=np.stack([p[:,i]@L[i] for i in range(S)],axis=1)
        residual=max(residual,np.abs(source-div).max(),abs(H-adjust),abs(I+(source*np.log(q)).sum()))
        nlearn += I>0; cyl=min(cyl,H-C*I); geo=min(geo,C)
    assert corrected>-1e-10 and cyl>=0 and residual<1e-11 and merge_res<1e-12
    print(f"fast: 84 cyclic steered designs, positive learning={nlearn}, min C={geo:.6f}, "
          f"min H-CI={cyl:.6f}, min raw/corrected edge={raw:.6f}/{corrected:.6f}, "
          f"max transport residual={residual:.2e}")
    S=np.sinh(np.log(4)/2)
    # Prior-dependent pair obstruction vs equal flux/task feasibility.
    from scipy.integrate import quad
    s,t=.35,.65
    for p0 in (.5,.9,.99):
        z0,z1=np.log(p0/(1-p0))+np.log([(1-t)/(1-s),t/s])
        value=(t-s)*quad(lambda z: np.exp(2*np.arcsinh(np.cosh(z/2)/S)),z0,z1)[0]
        lower=4*(t-s)**2*p0/((1-p0)*S**2)
        assert value>=lower
        print(f"binary prior={p0:g}: fixed-channel well value={value:.6f}, uniform budget lower={lower:.6f}")


def sum_ep(p,G):
    out=0.
    for i,j in it.combinations(range(len(p)),2):
        a,b=p[i]*G[i,j],p[j]*G[j,i]
        if a or b:
            assert a*b>0
            out+=(a-b)*np.log(a/b)
    return out


def refresh():
    w=np.array([[.8,.2],[.35,.65]])
    L=np.array([gen([[0,1.3],[.75,0]]),gen([[0,.8],[1.1,0]])])
    k=np.array([gen([[0,.65],[4.3,0]]),gen([[0,3.8],[.9,0]])])
    p=stat(system(w,L,k)).reshape(2,2)
    fastEP=lag=0.
    for i in range(2):
        a,b=p[0,i]*L[i,0,1],p[1,i]*L[i,1,0]
        fastEP+=(a-b)*np.log(a/b)
        lag+=a*(w[0]@np.log(w[0]/w[1]))+b*(w[1]@np.log(w[1]/w[0]))
    for x,y in it.product(range(2),repeat=2):
        a,b=w[x,y]*p[x,0]*k[y,0,1],w[x,y]*p[x,1]*k[y,1,0]
        fastEP+=(a-b)*np.log(a/b)
    errors=[]
    for nu in (10,100,1000,10000):
        G=np.zeros((2,2,2,2,2,2))
        for x,y,i in it.product(range(2),repeat=3):
            G[x,y,i,1-x,y,i]=L[i,x,1-x]
            G[x,y,i,x,1-y,i]=nu*w[x,1-y]
            G[x,y,i,x,y,1-i]=k[y,i,1-i]
        G=gen(G.reshape(8,8)); total=sum_ep(stat(G),G)
        errors.append(abs(total-fastEP-lag))
    print(f"refresh: fast EP={fastEP:.6f}, added world KL={lag:.6f}, physical limit errors="
          +"/".join(f"{e:.4g}" for e in errors))
    assert errors[-1]<.002 and all(b<a/5 for a,b in zip(errors,errors[1:]))
    for a,b in ((1,1),(1.5,.5)):
        G=gen([[0,a,b],[b,0,a],[a,b,0]])
        assert abs(sum_ep(stat(G),G)-(a-b)*np.log(a/b))<1e-12


def xor():
    peak=-np.inf; minheat=np.inf; violated=[]
    e=.2; r=1.; X,Y=4,2
    f=np.array([0,1,1,0]); W=np.eye(2)[f]; pi=np.array([1-e,e,1-e,e])/2
    for case in range(64):
        nu=(.1,.5,1,5,50,500,5000,10)[case%8]
        S=2+case%5; k=rng.lognormal(0,.65,(Y,S,S))
        K=np.zeros((4,4))
        for x,n in it.product(range(2),repeat=2):
            z=2*x+n; K[z,2*(1-x)+n]=r; K[z,2*x+1-n]=nu*(e if n==0 else 1-e)
        K=gen(K)
        for y in range(Y):
            k[y,:,y]*=8
            k[y]=gen(k[y])
        p=stat(system(W,np.repeat(K[None,:,:],S,axis=0),k)).reshape(X,S)
        def F(q):
            u=q@K
            return -u@np.log(q/pi), -u@np.log((q@W/(pi@W))[f])
        ef,ey=np.sum([p[:,i].sum()*np.array(F(p[:,i]/p[:,i].sum())) for i in range(S)],axis=0)
        H=sum((p[:,i]*k[f,i,j]-p[:,j]*k[f,j,i])@np.log(k[f,i,j]/k[f,j,i]) for i,j in it.combinations(range(S),2))
        err=np.minimum(p[:2].sum(axis=0),p[2:].sum(axis=0)).sum()
        phi=(1-2*err)*np.log((1-err)/err)
        minheat=min(minheat,H-phi); peak=max(peak,ef-ey)
        assert ef<=ey+1e-10 and H>=ef-1e-10 and ef>=phi-1e-10
        ref=np.kron([.35,.65],[1-e,e]); a,b=F(ref); violated.append(a-b)
    assert min(violated)>0
    print(f"XOR: 64 finite generators, max E(F-Fy)={peak:.6f}, min H-Phi={minheat:.6f}; "
          f"excluded full-read face at u=.65: F-Fy={min(violated):.6f}")


def causal():
    # Two local ports with action feedback after the first read.
    laws={}
    for x,v,z,t in it.product(range(2),repeat=4):
        initial=.45 if x else .55
        kv=(.79 if x==v else .21)
        target=(.8 if z==(x^v) else .2)
        kt=(.87 if t==z else .13)
        laws[x,v,z,t]=initial*kv*target*kt
    pv=[sum(p for (_,v,_,_),p in laws.items() if v==i) for i in (0,1)]
    pt=[[sum(p for (_,v,_,t),p in laws.items() if (v,t)==(i,j))/pv[i] for j in (0,1)] for i in (0,1)]
    kl=bits=0.
    for (x,v,z,t),p in laws.items():
        q=(.45 if x else .55)*pv[v]*(.8 if z==(x^v) else .2)*pt[v][t]
        kl+=p*log2(p/q)
        bits+=p*(log2((.79 if x==v else .21)/pv[v])+log2((.87 if t==z else .13)/pt[v][t]))
    assert abs(kl-bits)<1e-12
    D=.2; d0=.5; gain=D*log2(D/d0)+(1-D)*log2((1-D)/(1-d0))
    assert abs(gain-(1+D*log2(D)+(1-D)*log2(1-D)))<1e-14
    print(f"causal feedback: path KL={kl:.9f} bits, port sum={bits:.9f}; fair BSC tight={gain:.9f} bits")
    vals=[]
    for d in (.5,.375,.25,.125,0):
        row=[]
        for c in ([0,1,2],[0,1,3]):
            lp=linprog(c,A_eq=[[1,1,1]],b_eq=[1],A_ub=[[.5,.25,0]],b_ub=[d],method="highs")
            assert lp.success
            row.append(float(lp.fun))
        b=2-4*d
        assert np.allclose(row,[b,b+max(0,b-1)])
        vals.append(tuple(row))
    print("tariff LP (minutes,dollars) at D=.5,.375,.25,.125,0:",vals)
    assert 1/4 < 1/3 < 1-(3/4)**2


if __name__=="__main__":
    fast(); refresh(); xor(); causal(); print("PASS")
