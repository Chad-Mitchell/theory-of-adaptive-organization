"""Additional finite witnesses for Steps 01, 05, 08 and 09. No writes."""
import numpy as np
from math import log, log2
from scipy.linalg import expm
from scipy.optimize import linprog, minimize_scalar


def posterior_lp():
    # BSC, two fixed posteriors, observed loss .35 and unit flip rates.
    W=np.array([[.8,.2],[.2,.8]])
    qs=np.array([[.65,.35],[.35,.65]])
    m=np.array([.5,.5]); L=np.array([[-1.,1.],[1.,-1.]])
    tilts=np.exp(np.linspace(-4,4,65)); rows=[]; h=[]; data=[]
    for y in range(2):
        for u in tilts:
            k=W[:,y]*(u*qs[0]-qs[1]); rows.append(k); h.append(k.sum()*np.log(u)); data.append((y,u))
    lp=linprog(h,A_eq=np.array(rows).T,b_eq=m[0]*qs[0]@L,method="highs")
    assert lp.success
    a=np.zeros(2); b=np.zeros(2)
    for (y,u),v in zip(data,lp.x):
        a[y]+=v*u/m[0]; b[y]+=v/m[1]
    J=W*((m[0]*qs[0])[:,None]*a-(m[1]*qs[1])[:,None]*b)
    realized=J.sum(axis=0)@np.log(a/b)
    assert np.abs(J.sum(axis=1)-m[0]*qs[0]@L).max()<1e-12
    assert realized<=lp.fun+1e-9 and realized>=1.71490713
    print(f"atomic LP: 130 columns, optimum over dictionary={lp.fun:.8f}, realized physical heat={realized:.8f}")


def more():
    # BSC with asymmetric metered input costs. Compare conditional priors with p*.
    def H(p):return -p*log2(p)-(1-p)*log2(1-p)
    def ratio(p):return (H(.1+.8*p)-H(.1))/(1+2*p)
    opt=minimize_scalar(lambda p:-ratio(p),bounds=(0,1),method="bounded",
                        options={"xatol":1e-13})
    assert max(ratio(p) for p in np.linspace(0,1,1001))<=-opt.fun+1e-12
    print(f"priced BSC: maximizing prior={opt.x:.8f}, derived units/bit={-1/opt.fun:.8f}")
    # Continuous fast sensor: w0=2y, w1=2(1-y) wrt uniform on [0,1];
    # piecewise constant forward rate 1 or 3 integrates to finite-cell traffic.
    from scipy.integrate import quad
    vals=np.array([quad(lambda y: density(y)*(1 if y<.5 else 3),0,1,points=[.5])[0]
                   for density in (lambda y:2*y, lambda y:2*(1-y))])
    assert np.allclose(vals,[2.5,1.5])
    f=np.array([.4,.15,.25,.3]); g=np.array([.22,.33,.13,.1])
    ep=lambda x,y:(x-y)@np.log(x/y)
    hidden=0.; groups=[[0,1],[2,3]]
    for ix in groups:
        F,G=f[ix].sum(),g[ix].sum(); p,q=f[ix]/F,g[ix]/G
        hidden+=F*(p@np.log(p/q))+G*(q@np.log(q/p))
    coarse=ep(np.array([f[ix].sum() for ix in groups]),np.array([g[ix].sum() for ix in groups]))
    assert abs(ep(f,g)-coarse-hidden)<1e-14
    # Full absorbing chain and killed matrix via separate representations.
    Q=np.array([[-1.2,1,.2],[.3,-1.1,.8],[0,0,0]])
    killed=1-expm(2*Q[:2,:2])[0].sum()
    assert abs(killed-expm(2*Q)[0,2])<1e-14
    print(f"measurable sensor rates={vals.tolist()}; EP full/coarse/hidden={ep(f,g):.8f}/{coarse:.8f}/{hidden:.8f}; ruin by h=2: {killed:.8f}")
    # A common compact action interval; uniform tail <=2^-n.
    # All levels share their chosen action x; loss at level n is 2^-n (x-target_n)^2.
    for n in (4,8,16,32):
        w=2.**-np.arange(1,n+1); target=np.arange(n)%2
        x=w@target/w.sum()
        val=w@((x-target)**2)
        assert 0<=2/9-val<=2**(-n)+1e-15
    print(f"compact nested prefix (n=32): {val:.10f}, exact limit={2/9:.10f}")


if __name__=="__main__":
    posterior_lp();more();print("PASS")
