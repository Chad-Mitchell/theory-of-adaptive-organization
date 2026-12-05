"""Reproduce the numeric comparisons in SOLVE.md. Run from workspace root."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, brentq
from scipy.special import expit

def bsc(e):
    return np.array([[1-e,e],[e,1-e]])

def bac(e0,e1):
    return np.array([[1-e0,e0],[e1,1-e1]])

def binom(n):
    return np.array([[math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)] for p in [.3,.7]])

def setup(w):
    h=np.log(w[1]/w[0])
    sel=[np.argmin(h),np.argmax(h)]
    lo,hi=h[sel]
    return sel,(hi+lo)/2,np.sinh((hi-lo)/4),1/np.tanh((hi-lo)/8)**2

def beta(z,mid,S,sign):
    return np.exp(2*sign*np.arcsinh(np.cosh((z+mid)/2)/S))

def z(t):
    return 2*np.arctanh(t)

def ends(M,kap,P):
    return -kap-(M-kap)/(2*(1-P)),kap+(M-kap)/(2*P)

def fixed(w,M,kap,P):
    _,mid,S,C=setup(w)
    if kap==M:
        return 0.
    t0,t1=ends(M,kap,P)
    if max(abs(t0),abs(t1))>=1:
        return np.inf
    sign=np.sign((M-kap)*(t1-t0))
    return (M-kap)/2*quad(beta,z(t0),z(t1),args=(mid,S,sign),epsabs=2e-13)[0]

def opt(w,M,kap):
    if M==kap:
        return 0.,.5
    pmin=(M-kap)/(2*(1-kap)) if M>kap else (kap-M)/(2*(1+kap))
    res=minimize_scalar(lambda p:fixed(w,M,kap,p),bounds=(pmin,1-pmin),
                        method="bounded",options={"xatol":2e-14})
    assert res.success
    return res.fun,res.x

def corridor(e,D):
    M=1-2*D
    lam=z(M)
    rho=4*e*(1-e)
    def obj(c):
        return M/(1-2*e)**2*(c+rho*M*np.expm1(c)/(D*np.exp(c)-(1-D)))
    return minimize_scalar(obj,bounds=(lam+1e-10,lam+30),method="bounded").fun

def ladder(w,M,kap,P,n):
    # Physical occupancy and rates are used to reconstruct currents and heat.
    sel,mid,S,_=setup(w)
    t0,t1=ends(M,kap,P)
    zs=np.linspace(z(t0),z(t1),n+1)
    eta=.01/n**2
    p=np.full(n+1,eta/(n-1))
    p[0],p[-1]=1-P-eta,P
    zs[0]=z(((1-P)*t0-eta*np.tanh(zs[1:-1]/2).mean())/p[0])
    d=np.full(n+1,-1.); d[-1]=1
    if zs[0]>zs[-1]:
        p,zs,d=p[::-1],zs[::-1],d[::-1]
    q=expit(zs)
    px=np.array([p*(1-q),p*q])
    W=p*(kap*d-(2*q-1))
    K=np.cumsum(W)[:-1]
    h=np.log(w[1,sel]/w[0,sel])
    net1=np.zeros(n+1); net0=np.zeros(n+1)
    H=0.
    for i,di in enumerate(np.diff(zs)):
        u=expit(zs[i]+h)
        j=np.sign(K[i])*np.array([-1.,1.])
        f=1/(di*np.sqrt(beta(zs[i],mid,S,np.sign(K[i]))*u*(1-u)))
        g=f-j
        assert min(g)>0
        a=f/(px[:,i]@w[:,sel])
        b=g/(px[:,i+1]@w[:,sel])
        jxy=px[:,i,None]*w[:,sel]*a-px[:,i+1,None]*w[:,sel]*b
        scale=K[i]/sum(jxy[1])
        assert scale>0
        j0,j1=jxy.sum(axis=1)*scale
        net0[i]-=j0;net0[i+1]+=j0
        net1[i]-=j1;net1[i+1]+=j1
        H+=np.sum(jxy.sum(axis=0)*scale*np.log(a/b))
    resid=max(abs(net0-W).max(),abs(net1+W).max())
    assert abs(sum(p*d*(2*q-1))-M)<1e-13 and resid<1e-10
    return H,resid

def main():
    M=.3
    phi=M*z(M)
    print("case              C          C*Phi_k      heat          P(a=1)")
    for name,w,k in [("BSC",bsc(.2),0),("BAC1",bac(.1,.3),0),
                      ("BAC2",bac(.05,.35),0),("bin3 outputs",binom(2),0),
                      ("bin3 trials",binom(3),0),
                      ("BAC1 steered",bac(.1,.3),-.5),("BSC harvest",bsc(.2),.5)]:
        C=setup(w)[-1]; val,P=opt(w,M,k)
        print(f"{name:15} {C:10.6f} {C*(M-k)*z(M):13.7f} {val:13.9f} {P:12.8f}")
    base=opt(bac(.1,.3),M,0)[0]
    print(f"BAC1 naive transferred heat={base*(M+.5)/M:.9f}, ratios exact/factor={opt(bac(.1,.3),M,-.5)[0]/base:.9f}/{(M+.5)/M:.9f}")
    w=bac(.1,.3)
    for k in [-.5,0.,.2]:
        h_step=1e-5
        N=lambda k:opt(w,M,k)[0]/(M-k)
        fd=(N(k+h_step)-N(k-h_step))/(2*h_step)
        P=opt(w,M,k)[1]; _,t1=ends(M,k,P)
        _,mid,S,_=setup(w)
        T=2*beta(z(t1),mid,S,1)/((1-t1*t1)*P**2)
        der=T*(2*P-1)**2/4
        print(f"BAC1 k={k:+.1f} derivative of heat/current: analytic={der:.8f} finite-difference={fd:.8f}")
        assert abs(der-fd)<2e-7
    heat=opt(bsc(.2),M,0)[0]
    print(f"Phi={phi:.9f}  price={heat/phi:.9f}; finite m=2,4 above by {2.217576-heat:.6f}, {1.760213-heat:.6f}")
    print("linear-response heat/Phi at M=.001:",fixed(bsc(.2),.001,0,.5)/(.001*z(.001)))
    errs=[abs(corridor(e,D)-fixed(bsc(e),1-2*D,0,.5)) for e in [.04,.15,.2,.3,.43] for D in [.12,.25,.35,.47]]
    print("max difference vs independent c minimization (20 cases):",f"{max(errs):.3g}")
    k=.5
    best=minimize_scalar(lambda m:fixed(bsc(.2),m,k,.5),bounds=(M,k),method="bounded")
    val,mstar=min((best.fun,best.x),(fixed(bsc(.2),M,k,.5),M),(0.,k))
    print(f"BSC harvest L<=.35: heat={val:.9f}, M={mstar:.7f}; fixed L=.35 heat={fixed(bsc(.2),M,k,.5):.9f}")
    for name,w,k in [("BSC",bsc(.2),0),("BAC steered",bac(.1,.3),-.5),("harvest",bsc(.2),.5),("k=-1",bac(.05,.35),-1.),("k=+1",bsc(.2),1.)]:
        floor,P=opt(w,M,k)
        for n in [16,64,256]:
            H,r=ladder(w,M,k,P,n)
            print(f"ladder {name:11s} n={n:3d} heat={H:.9f}  gap={H-floor:.3g}  balance={r:.2g}")
            assert H>=floor-1e-10
    for trials in [2,3]:
        e=brentq(lambda e:(1-2*e)*math.log((1-e)/e)-trials*.4*math.log(.7/.3),.001,.499)
        print(f"KL-matched BSC trials={trials} e={e:.8f} heat={fixed(bsc(e),M,0,.5):.6f}")
    # World example away 1 toward 3 = twice the model with kappa=.5
    wphi=2*(1-2*.12-.5)*z(1-2*.12)
    sep=wphi-2*(1-2*.12-.5)*np.log(3)
    print(f"away1/toward3 D=.12: noiseless memory heat={wphi:.6f}, total EP={sep:.6f}")

if __name__=="__main__":
    main()
