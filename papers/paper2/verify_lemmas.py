"""Finite checks of proof ingredients, not a verification of limiting arguments.

The local algebra, recovery and path fixtures adapt the supplied check_A_* and
check_B_* scripts and check_C_identities. They use no runtime track imports.
The nonlinear solver independently assembles the stationary system by degree.
"""
from pathlib import Path
import json
import re
import traceback
import numpy as np

ROOT = Path(__file__).resolve().parent


def symbolic_certificate(report):
    import sympy as s

    def zero(name, expr):
        seq = list(expr) if isinstance(expr, (list, tuple, s.MatrixBase)) else [expr]
        for v in seq:
            assert s.simplify(s.cancel(s.expand(v))) == 0, (name, v)
        report(name, 0, 0, 0)

    u, q, m, b, nu, A, a, c, d, T = s.symbols("u q m b nu A a c d T", positive=True)
    M = s.exp(-u**2/2)
    r = s.Function("r")(q,u)
    zero("OU conjugation and streaming", [
        (s.diff(M*r,u,2)+s.diff(u*M*r,u))/M-s.diff(r,u,2)+u*s.diff(r,u),
        -(u*s.diff(M*r,q)+A*s.diff(M*r,u))/M+u*s.diff(r,q)+A*s.diff(r,u)-A*u*r])
    zero("radial energy and log primitive", [
        ((A/s.sqrt(m)-u/m)*u+1/m)-A*u/s.sqrt(m)+(u*u-1)/m,
        s.diff(a*s.log(a)-a,a)-s.log(a)])
    wp, wm = (1+b)/2, (1-b)/2
    rho = 1-b*b
    zero("refresh, conductance, centered noise",[
        wp*wm-rho/4, wp*(wp*a+wm*c-a)+rho*(a-c)/4,
        wp*(1-b)+wm*(-1-b),wp*(1-b)**2+wm*(-1-b)**2-rho])
    J = (a-c)*s.log(a/c)
    zero("jump entropy Hessian (positive rank one); sensor dual slack", [
        *list(s.hessian(J,(a,c))-(a+c)*s.Matrix([1/a,-1/c])*s.Matrix([[1/a,-1/c]])),
        d*d/(a+c)-2*d*T+(a+c)*T*T-(d-(a+c)*T)**2/(a+c)])
    v, p, k, g, h = s.symbols("v p k g h", real=True)
    zero("marginal posterior streaming/current and variance",[
        p*(1-p)*k-(1-p)*p*k,
        p*(h+g-d)*(1-p)*k-(1-p)*h*p*k-p*(1-p)*k*(g-d),
        p*(v+d)**2+(1-p)*v**2-(v+p*d)**2-p*(1-p)*d*d])
    z = s.log(a/c)
    G = s.Matrix([c,-a])*k/(a+c)*s.Matrix([[s.diff(z,a),s.diff(z,c)]])
    P0 = s.eye(2)-s.ones(2,1)*s.Matrix([[a,c]])/(a+c)
    zero("DG symmetric, degree zero, relative derivative",[
        *list(G-G.T), *list(G*s.Matrix([a,c])), *list(G*s.diag(a,c)-k*P0)])
    vec = lambda n: s.Matrix(s.symbols(n+"0:2"))
    j, tr, tj, gg = map(vec, ["j","tr","tj","g"])
    W = s.diag(wp,wm)
    K = W.inv()*G.T*W*j
    dot = lambda x,y: (x.T*y)[0]
    zero("streaming chain cancellation including Gaussian weight",
         dot(gg,W*(u*j-tj))+dot(K,W*(u*s.Matrix([a,c])-tr))-
         (u*dot(j,W*gg)-dot(tj,W*gg)-dot(j,W*G*tr)))
    Gdot = G.diff(a)*tr[0]+G.diff(c)*tr[1]+G.diff(k)*h
    Kd = W.inv()*(Gdot.T*W*j+G.T*W*tj)
    zero("paired kinetic Hessian term",
         sum(dot(tr+i*tj,W*(G*tr+i*Kd)) for i in [-1,1])/2
         -dot(tr,W*G*tr)-dot(tj,W*G*tj)-dot(j,W*Gdot*tj))

    # Symbolic posterior and arbitrary channel; square roots made rational.
    r0, t0, al = s.symbols("r0 t0 al", positive=True)
    b0=(1-r0**2)/(1+r0**2); sr=2*r0/(1+r0**2)
    t=(1-t0**2)/(1+t0**2); st=2*t0/(1+t0**2)
    idx = [(x,y) for x in [1,-1] for y in [1,-1]]
    px = lambda x:(1+x*t)/2
    wy = lambda x,y:(1+x*y*b0)/2
    B = lambda x:(x-t)/st
    E = lambda x,y:(y-b0*x)/sr
    L = s.Matrix([[1,B(x),E(x,y),B(x)*E(x,y)] for x,y in idx])
    mass = s.diag(*[px(x)*wy(x,y) for x,y in idx])
    P = s.eye(4)-s.Matrix([[px(i)*int(y==j) for i,j in idx] for x,y in idx])
    Pi = s.eye(4)-s.Matrix([[wy(i,j)*int(i==x) for i,j in idx] for x,y in idx])
    def cancel(mat):
        return mat.applyfunc(s.cancel)
    Lc=cancel(L)
    zero("orthonormality",cancel(cancel(Lc.T*mass)*Lc)-s.eye(4))
    c0=b0*st/sr
    Pbasis=s.Matrix([[0,0,0,c0],[0,1,-c0,0],[0,0,0,0],[0,0,0,1]])
    D=s.diag(0,0,1,1)
    zero("both noncommuting projections",cancel(P*Lc-Lc*Pbasis).row_join(cancel(Pi*Lc-Lc*D)))
    zero("one-reading determinant", (1+k)*(1-b0*b0*t*t)/4-
         (2+k)**2*b0*b0*st*st/16-(1+k)*sr*sr/4+k*k*b0*b0*st*st/16)
    U0,UB,H0,HB = U=s.Matrix(s.symbols("U UB H HB"))
    Q=dot(U,(s.eye(4)+k*Pbasis)*(s.eye(4)+al*D)*U)
    zero("ordered quadratic form",Q-U0**2-(1+k)*UB**2-(1+al)*(H0**2+(1+k)*HB**2)
         -k*(1+al)*c0*(U0*HB-UB*H0))
    for block in [(U0,HB),(UB,H0)]:
        zero("block determinant "+str(block), (s.hessian(Q,block)/2).det()-
             (1+al)*(1+k-k*k*(1+al)*c0**2/4))
    beta=(s.sqrt(1+c)+s.sqrt(c))**2
    zero("sharp equality with c=C/(1-t^2); recovery slack", [
        (beta-1)**2-4*beta*c,
        v*d+v*v+c*(v+d)**2-beta*v*d-(s.sqrt(1+c)*v-s.sqrt(c)*d)**2])
    zero("R score and noise energy allocations",[
        rho/(1+al)-rho/(1+al)**2-al*rho/(1+al)**2,
        -v**2+2*v*g-g*g+(v-g)**2])
    mu, Q0, zt, a0, flux = s.symbols("mu Q0 zt a0 flux", positive=True)
    qt=s.sqrt(mu*Q0*a0*zt/flux)
    zero("circle parametrization J/(PQ)=a z'", flux*qt/(mu*Q0)-a0*zt/qt)
    zero("zero-total-current projection and uniqueness jump identity", [
        p*(flux/p)**2+(1-p)*(flux/(1-p))**2-flux**2/(p*(1-p)),
        (a*a-c*c)/2-c*(a-c)-(a-c)**2/2])
    zero("noise dual limiting coefficients and work", [
        ((v+(1-b)*g/(1+al))-(v+(-1-b)*g/(1+al)))*g/(1+al)-2*g*g/(1+al)**2,
        sum((1+b*i)/2*(h+i*g)*(v+(i-b)*g/(1+al)) for i in (1,-1))-
        (h+b*g)*v-rho*g*g/(1+al)])
    gram=s.Matrix([[2/(3*m**2),1/m**s.Rational(3,2)],[1/m**s.Rational(3,2),2/m]])
    zero("free OU scaled Gram determinant",gram.det()-1/(3*m**3))


def endpoints(report):
    from scipy.integrate import quad
    from scipy.special import expit


    # Test log primitive a*phi-P for a smooth monotone family of derivatives.
    def cut(t):
        t=np.clip(t,1e-9,1-1e-9)
        return expit(1/t-1/(1-t))
    levels=[1,5,20,100]
    for z in [-40,-4,0,4,40]:
        def normalized_work(L):
            # v=a exp(-y) converts integral of v phi'(v) / a.
            return quad(lambda y:np.exp(-y)*cut(abs(z-y)/L-1)**2,0,80,
                        points=[x for x in [z-L,z+L,z-2*L,z+2*L] if 0<x<80])[0]
        vals=np.array([normalized_work(L) for L in levels])
        assert vals.min()>=0 and vals.max()<1+1e-10
        assert min(np.diff(vals))>-1e-10 and abs(vals[-1]-1)<1e-10
    report("smooth log clipping: work, sign and monotonicity", 1, 1, 0)
    # Actual compact multiplier, alpha=1, plateau L=2, taper to 3.
    def k(z):
        v=np.sqrt(8/9)*np.cosh(np.clip(z,-3,3)/2)
        return ((np.hypot(1,v)+v)**2-1)*cut(abs(z)-2)
    def posterior(z):
        hi=np.clip(z,-3,3)
        return np.array([quad(lambda s:i*expit(-i*s)*k(s),0,hi,
                              epsabs=1e-11)[0] for i in [1,-1]])
    def grad(z):
        return k(z)*np.array([[np.exp(-z),-1],[-1,np.exp(z)]])
    grid=np.r_[-200.,np.linspace(-4.,4.,201),200.]
    G=np.array([posterior(z) for z in grid])
    p=expit(grid[:,None]*np.array([[1.,-1.]]))
    D=np.array([grad(z) for z in grid])
    assert (p*G).sum(1).min()>-1e-12 and np.linalg.eigvalsh(D).min()>-1e-12
    assert np.max(abs(np.einsum("nij,nj->ni",D,p)))<1e-11
    assert (D[abs(grid)>=3]==0).all()
    h=1e-5
    for z in grid[::8]:
        assert abs((posterior(z+h)-posterior(z-h))/(2*h)-k(z)*np.array([expit(-z),-expit(z)])).max()<2e-7
    prng=np.random.default_rng(209)
    i,j=prng.integers(0,len(p),(2,20000))
    mass=10**prng.uniform(-120,120,(len(i),1))
    mass[::3]=0
    r=p[i]*mass
    g=np.where(mass>0,G[i],0)
    w=np.array([.8,.2])
    odd=p[i]*prng.uniform(-1,1,r.shape)*(mass>0)
    K=np.einsum("nji,nj->ni",D[i],w*odd)/w
    assert np.min(((r-p[j])*(g-G[j])).sum(1)/(1+mass[:,0]))>-1e-10
    norm=lambda x:np.abs(x).sum(1)
    ratio=norm(g+K-G[j])/(norm(r-p[j])+norm(mass*odd)+1e-300)
    # A Lipschitz estimate in the proof: normalize with layer mass at least 1/2,
    # otherwise use sup norms. Sampled suprema are just diagnostics.
    assert ratio.max()<1000 and np.max(abs(K))<1000
    report('compact G: normalized comparison including vacuum', ratio.max(), 0, 1000)

    # Gaussian mean-mode cost in dimensions 1, 4, 80; reflection and Fisher split.
    for d in [1,4,80]:
        n=prng.normal(size=d); n/=np.linalg.norm(n)
        v=prng.normal(size=(500,d))
        R=lambda v:v-2*(v@n)[:,None]*n
        assert np.allclose(R(-v),-R(v)) and np.allclose(R(v)@n,-v@n)
        mult=prng.integers(0,5,(500,d)); mult[:,0]+=(1-mult.sum(1)%2)
        coeff=prng.normal(size=500)
        assert np.sum(mult.sum(1)*coeff**2)>=np.sum(coeff**2)
        a,c=prng.lognormal(size=(2,500,1))
        f,g=prng.normal(size=(2,500,d))
        marg=(a*f+c*g)/(a+c)
        assert np.allclose((a*f*f+c*g*g)-(a+c)*marg**2,a*(f-marg)**2+c*(g-marg)**2)
        # Dimension free Hellinger-to-L1 and even/odd pair decomposition.
        h,hr=prng.lognormal(size=(2,500,d))
        e=(h+hr)/2; o=(h-hr)/2
        assert np.allclose(e*e+o*o,(h*h+hr*hr)/2)
        assert np.allclose(2*e*o,(h*h-hr*hr)/2)
        assert np.abs(h*h-hr*hr).sum()<=np.linalg.norm(h-hr)*np.linalg.norm(h+hr)
    report("specular parity, Hermite coefficient, marginal score variance and Hellinger tests", 1, 1, 0)

    # Weak limit work: centered force-gradient vanishes, free OU transition
    # covariance carries exactly the short-time smoothing scaling used in the text.
    m=.7
    gram=np.array([[2/(3*m*m),m**-1.5],[m**-1.5,2/m]])
    for t in [.1,.001,1e-5,1e-7]:
        ou=lambda s:np.array([-np.sqrt(2)*np.expm1(-t*(1-s)/m)/t,
                               np.sqrt(2/m)*np.exp(-t*(1-s)/m)])
        cov=np.array([[quad(lambda s:ou(s)[i]*ou(s)[j],0,1)[0] for i in (0,1)] for j in (0,1)])
        scaled=np.array([-np.sqrt(m)*np.expm1(-t/m)/t,np.exp(-t/m)])
        assert np.linalg.norm(cov-gram)<10*t and scaled@np.linalg.solve(cov,scaled)<10
    report("free Gaussian covariance and derivative scaling", 1, 1, 0)


def root_forms(report):
    from scipy.special import expit, roots_hermitenorm


    rng=np.random.default_rng(81734)
    b=.6; rho=1-b*b
    sg=np.array([1.,-1.])
    w=(1+b*np.outer(sg,sg))/2  # [y,x]
    def norm2(a):
        return np.sum(a*a,axis=(-2,-1))
    def dot(a,b):
        return np.sum(a*b,axis=-1)
    def taper(r,alpha):
        den=r.sum(-1)
        z=np.log(np.maximum(r[...,0],1e-150)/np.maximum(r[...,1],1e-150))
        t=np.clip((abs(z)-1.3)/2,1e-10,1-1e-10)
        c=rho*np.cosh(np.clip(z,-4,4)/2)**2/(b*b*(1+alpha))
        k=((np.sqrt(1+c)+np.sqrt(c))**2-1)*expit(1/t-1/(1-t))
        p=r[...,0]/np.maximum(den,1e-150)
        # DG=k/(sum r) * outer((1-p,-p),(1-p,-p))/(p*(1-p))
        d=np.stack([1-p,-p],-1)
        return k/np.maximum(den*p*(1-p),1e-150),d
    def dg(e,alpha,v):
        k,d=taper(e**2,alpha)
        return (k*dot(d,v))[...,None]*d
    def kin(e,o,alpha):
        return 4*norm2(o*np.sqrt(w))+4*(w*e*o*dg(e,alpha,e*o)).sum((-2,-1))
    def sensor(e,o,alpha,frozen=False):
        j=2*e*o
        r=e*e if frozen else e*e+o*o
        k,d=taper(r,alpha)
        K=(k*dot(d,w*j))[...,None]*d/w
        delta=lambda t:t[...,0,:]-t[...,1,:]
        return rho*(dot(delta(e),delta(e))+dot(delta(o),delta(o))+
                    dot(delta(j),delta(K))/4)

    N=24000
    alpha=10**rng.uniform(-2,2,(N,1))
    z=rng.uniform(-1.29,1.29,(N,1))
    p=expit(z); e=np.sqrt(np.concatenate([p,1-p],axis=1))[:,None,:]*np.ones((2,2))
    def form(t):
        v=np.broadcast_to(t.reshape(2,2),e.shape)
        return kin(e,v,alpha)+alpha[:,0]*sensor(e,v,alpha,True)
    I=np.eye(4)
    mat=np.stack([(form(t+h)-form(t-h))/4 for t in I for h in I],1).reshape(-1,4,4)
    ev=np.linalg.eigvalsh(mat)
    err=np.max(np.abs(ev[:,:2])/ev[:,3,None])
    assert err<2e-13 and ev[:,2].min()>0
    report('two nulls in physical coordinates (24000 trials)', err, 0, 2e-13)
    e=rng.random((N,2,2))
    e[:,1]*=10**rng.uniform(-12,0,(N,1))
    e[::13,1]=0; e[::7,0,1]=0
    e/=np.sqrt(norm2(e))[:,None,None]
    v=rng.normal(size=e.shape)
    qlow=(kin(e,v,alpha)/norm2(v)).min()
    assert qlow>0
    report('positive kinetic Rayleigh quotient at faces and vacuum', int(qlow > 0), 1, 0)
    ko=e*rng.uniform(-1,1,e.shape)
    for eta in [1.,.1,.01,.001,1e-4]:
        o=ko*eta
        Fr=kin(e,o,alpha)+alpha[:,0]*sensor(e,o,alpha)
        assert np.isfinite(Fr).all()
        minimum=(Fr/norm2(o)).min()
        if eta<.01:
            report(f'negative part of unequal-layer form eta={eta:g}',max(0,-minimum),0,1e-4)
        assert np.isfinite(minimum)
    # Near common e: evaluate the coefficient replacement explicitly.
    e0=rng.uniform(.05,1,(N,1,2))*np.ones((2,2))
    de=rng.uniform(-.5,.5,e0.shape)*e0
    o0=rng.uniform(-.5,.5,e0.shape)*e0
    F0=kin(e0,o0,alpha)+alpha[:,0]*sensor(e0,o0,alpha,True)
    assert np.min(F0/norm2(o0))>-1e-10
    for eta in [.1,.01,.001,.0001]:
        E=e0+eta*de; o=eta*o0
        sep=E[:,0]-E[:,1]
        exact=kin(E,o,alpha)+alpha[:,0]*(sensor(E,o,alpha)-rho*dot(sep,sep))
        ratio=np.max(abs(exact/eta**2-F0)/norm2(o0))
        assert ratio<2000*eta
        report(f'near-diagonal coefficient replacement {eta:g}', ratio, 0, 2000*eta)

    # Pointwise scalar inequalities, log-sum, contraction, and loss transfer.
    a,c=np.exp(rng.uniform(-30,30,(2,N)))
    entropy=(a-c)*np.log(a/c)
    assert np.all(entropy>=4*(np.sqrt(a)-np.sqrt(c))**2*(1-1e-10))
    assert np.all(entropy>=2*(a-c)**2/(a+c)*(1-1e-10))
    assert np.all((a-c)**2/(2*(a+c))<=(np.sqrt(a)-np.sqrt(c))**2*(1+1e-10))
    g=rng.lognormal(size=(N,2,2)); bad=rng.exponential(size=g.shape)
    def l1diff(g):
        return abs((g[:,:,0]-g[:,:,1]).sum(1))
    assert np.all(l1diff(g)>=l1diff(g+bad)-bad.sum((1,2))-1e-12)
    world=(g*np.log(g/g[:,::-1,::-1])).sum((1,2))
    gx=g.sum(1)
    assert np.all(world>=l1diff(g)*abs(np.log(gx[:,0]/gx[:,1]))-1e-12)
    norm=np.linalg.norm
    A=g[:,0]; r=g[:,1]
    assert np.all(norm(A,axis=1)*norm(A/norm(A,axis=1)[:,None]-r/norm(r,axis=1)[:,None],axis=1)
                  <=2*norm(A-r,axis=1)+1e-12)
    report('log-sum, odd square, sensor and Bayes transfer inequalities', 1, 1, 0)

    # Quadrature on a circle x Gaussian. Full law a=1/2, F=0; split by
    # positive smooth mechanical/hidden-state probabilities. A bounded polynomial
    # simplex map has k=3(1-t^2), below the sharp multiplier at alpha=1.
    u,wt=roots_hermitenorm(256)
    u=u[:,None,None,None]; wt=wt[:,None,None,None]/np.sqrt(2*np.pi)
    q=2*np.pi*np.arange(48)[None,:,None,None]/48
    X=sg[None,:]; Y=sg[:,None]; m=.025; nu=1/m
    def integ(v):
        return (v*wt).sum()/q.size
    def test(a,ar):
        r=(a+ar)/2; j=(a-ar)/2; den=r.sum(-1,keepdims=True)
        t=(r*X).sum(-1,keepdims=True)/den
        d=X-t
        return 3*(X*t-t*t/2+d*(d*w*j).sum(-1,keepdims=True)/(den*w))
    def jump(a):
        return nu*((a*w).sum(-2,keepdims=True)-a)+a[...,::-1,::-1]-a
    def D(a,au):
        return integ(w*(au**2/a/m-jump(a)*np.log(a)))
    def split(v):
        return .31+.06*X*np.cos(q)+.035*Y*np.cos(.7*v)+.05*X*Y*np.sin(q)*np.sin(.8*v)
    a=split(u)
    aq=-.06*X*np.sin(q)+.05*X*Y*np.cos(q)*np.sin(.8*u)
    au=-.0245*Y*np.sin(.7*u)+.04*X*Y*np.sin(q)*np.cos(.8*u)
    auu=-.01715*Y*np.cos(.7*u)-.032*X*Y*np.sin(q)*np.sin(.8*u)
    sigma=(auu-u*au)/m-u*aq/np.sqrt(m)+jump(a)
    H=test(a,split(-u))
    step=1e-22
    Hu=test(split(u+1j*step),split(-u-1j*step)).imag/step
    src=integ(w*sigma*H)
    cross=integ(w*(au*Hu/m-jump(a)*H))
    cost=D(a,au)+D(.5-a,-au)
    res=np.array([cross+src,integ(w*u*aq*H),cost+integ(w*sigma*np.log(a/(.5-a)))])
    assert abs(res).max()<1e-11 and cost>0
    assert abs(src)<=np.max(abs(H))*integ(w*abs(sigma))
    for label, value in zip(('sourced certificate', 'streaming integral', 'source log odds'), res):
        report(label, value, 0, 1e-11)
    report('bounded source test / TV envelope',abs(src)/(np.max(abs(H))*integ(w*abs(sigma))),0,1)

    # Gaussian Poincare, moving square root, Taylor and defect cutoff. h=e+o.
    u=u[:,0,0,0]; wt=wt[:,0,0,0]
    def gauss(v):
        return wt@v
    def parts(x,s):
        e=np.stack([1+.35*s*np.cos(.7*x),.55+.24*s*np.cos(x)],1)
        o=s*np.stack([.35*np.sin(x),-.44*np.sin(.8*x)],1)
        return e,o
    def BM(e):
        den=(e*e).sum(1)
        t=(e*e*X).sum(1)/den
        d=e*(X-t[:,None])
        mat=np.diag(w[0])[None]+1.5*(w[0,:,None]+w[0,None,:])*d[:,:,None]*d[:,None,:]/den[:,None,None]
        rootdet=np.sqrt(np.linalg.det(mat))
        return (mat+rootdet[:,None,None]*np.eye(2))/np.sqrt(np.trace(mat,axis1=1,axis2=2)+2*rootdet)[:,None,None]
    act=lambda B,o:np.einsum("nij,nj->ni",B,o)
    def grad(fn):
        return fn(u+step*1j).imag/step
    def H0(x,s):
        e,o=parts(x,s)
        return test((e+o)[:,None,:]**2,(e-o)[:,None,:]**2)[:,0]
    assert abs(gauss(u**2)-1)<1e-12
    for s in [.5,.2,.08,.02]:
        e,o=parts(u,s)
        de,do=[grad(lambda x:parts(x,s)[i]) for i in (0,1)]
        B=BM(e)
        f=act(B,o); df=grad(lambda x:act(BM(parts(x,s)[0]),parts(x,s)[1]))
        err=gauss(dot(df-act(B,do),df-act(B,do)))
        assert gauss(dot(f,f))<=gauss(dot(df,df))+1e-12 and err<2*s**4
        dh=de+do; h=e+o
        full=gauss(((4*dh**2+2*h*dh*grad(lambda x:H0(x,s)))*w[0]).sum(1))
        frozen=4*sum(gauss(dot(act(B,v),act(B,v))) for v in (de,do))
        assert abs(full-frozen)<10*s**3
        delta2=dot(o,o)/dot(e,e)
        # smooth rational odd proxy and literal C1 defect cutoff
        eta=.11
        t=np.clip((delta2-eta**2/4)/(.75*eta**2),0.,1.)
        chi=t*t*(3-2*t)
        dc=6*t*(1-t)*2*(dot(o,do)-delta2*dot(e,de))/(dot(e,e)*.75*eta**2)
        dcut=dc[:,None]*o+chi[:,None]*do
        tail=gauss(dot(o,o)*(delta2>eta**2))
        assert tail<=gauss(dot(dcut,dcut))+1e-12
        report(f'moving square root at {s:g}', err, 0, 2*s**4)
        report(f'kinetic Taylor remainder at {s:g}', full-frozen, 0, 10*s**3)


def recovery(report):
    import scipy.sparse as sp
    from scipy.sparse.linalg import spsolve
    from scipy.integrate import quad
    from scipy.special import i0e, roots_legendre


    b=.6; rho=1-b*b; M=.3; lam=2*np.arctanh(M)
    def beta(z,alpha):
        x=np.sqrt(rho/(b*b*(1+alpha)))*np.cosh(z/2)
        return (np.sqrt(1+x*x)+x)**2
    def fpost(v,alpha):
        return v*quad(lambda z:beta(z,alpha),0,2*np.arctanh(v),epsabs=1e-13)[0]
    for a,ref in zip([0,.1,1,4,10,100],[1.714907135254740,1.589354,1.019380,.585196,.411582,.242983]):
        H=fpost(M,a)
        assert abs(H-ref)<5e-7
        slope=H/M+2*M*beta(lam,a)/(1-M*M)
        L=2.
        assert quad(lambda z:beta(z,a),0,L)[0]>slope
        z=np.linspace(0,12,12001); v=np.tanh(z/2)
        # Smaller than smooth taper: multiplier simply drops to one outside L.
        from scipy.integrate import cumulative_simpson
        F=v*(cumulative_simpson(beta(np.minimum(z,L),a),x=z,initial=0)-
             (beta(L,a)-1)*np.maximum(z-L,0))
        report(f'taper supporting-line deficit alpha={a}',max(0,-np.min(F-H-slope*(v-M))),0,2e-10)


    nodes,weights=roots_legendre(64)
    def circle(n,ell,N,alpha=1.):
        th=2*np.pi*np.arange(N)/N; dt=2*np.pi/N
        si=np.sin(th); co=np.cos(th)
        z=-ell*co; t=np.tanh(z/2); Q=(1-t*t)/4
        Z=2*np.pi*i0e(n/2)
        mu=np.exp(-n*si**2)/Z
        # Use sin(theta) as integration variable for J/sin(theta).
        y=si[:,None]*(1+nodes)/2
        c=np.sqrt(1-y*y)
        ratio=(np.exp(-n*y*y)*np.tanh(ell*c/2)/c)@(weights/2)/Z
        J=si*ratio
        C=rho/(b*b*(1+alpha))
        a=np.sqrt(C/(C+4*Q))
        qt=np.sqrt(mu*Q*a*ell/ratio)
        P=mu/qt
        px=P[None,:]*(1+np.array([[1.],[-1.]])*t)/2
        def d(v):
            return sum(f*(np.roll(v,-i,axis=-1)-np.roll(v,i,axis=-1))
                       for i,f in [(1,.75),(2,-.15),(3,1/60)])/(dt*qt)
        curr=np.array([J,-J])
        V=curr/px
        A=V+d(np.log(px))
        F0=A.mean(0); f=(A[0]-A[1])/(2*b)
        zp=ell*si/qt
        dq=dt*qt
        assert min(P)>0 and min(qt)>0 and abs(dq@P-1)<1e-12
        assert np.max(abs((V[0]-V[1])-a*zp)/(1+abs(zp)))<1e-12
        assert np.sum(dq*abs(d(J)+P*t))<1e-6
        assert np.sum(dq*abs((px*A-d(px))-curr))<1e-6
        assert abs(dq@(J*zp-P*t*z))<1e-10
        loss=(1-dq@(P*abs(t)))/2
        heat=dq@(P*t*z+(px*V**2).sum(0)+rho/(1+alpha)*P*f**2)
        direct=dq@(J*zp*beta(z,alpha))
        post=dt*(mu*t*z)@(beta(z[:,None]*(nodes+1)/2,alpha)@(weights/2))
        work=np.sum(dq*curr*A)+rho/(1+alpha)*dq@(P*f*f)
        assert max(abs(heat-direct),abs(heat-post),abs(heat-work))<1e-7
        return qt,px,F0,f,V,heat,loss

    for a in [.1,1.,10.]:
        for n in [0,4,16,64,128]:
            *_,heat,loss=circle(n,lam,2048,a)

        assert abs(heat-fpost(M,a))<.01 and abs(loss-.35)<.001
    for n in [8,32,128]:
        *_,heat,loss=circle(n,lam+.5/n,2048)
        report(f'strict recovery n={n}: loss {loss:.9f}, heat {heat:.9f}', int(loss<.35 and heat>fpost(M,1.)), 1, 0)
        assert loss<.35 and heat>fpost(M,1.)

    report('strict circle heat n=128',heat,1.02816,5e-6)
    report('strict circle position loss n=128',loss,.34939,5e-6)
    *_,heat,loss=circle(0,lam,2048)
    report('untilted circle limiting heat',heat,.51081,5e-6)
    report('untilted circle loss',loss,.40351,5e-6)

    # Independent weak stationary solver in physical densities, Hermite truncation
    # and sixth order periodic differences. Finite design, unit alpha.
    def mechanical(m,N=91,H=9):
        qt,px,F0,f,V,target,_=circle(0,lam,N)
        dq=qt*2*np.pi/N
        x=np.array([1,1,-1,-1]); y=np.array([1,-1,1,-1])
        w=(1+b*x*y)/2
        F=F0+y[:,None]*f
        R=V[(x==-1).astype(int)]+(y-b*x)[:,None]*f/2
        S=np.diag(w)@np.equal.outer(x,x)-np.eye(4)
        X=np.eye(4)[::-1]-np.eye(4)
        idx=np.arange(N)
        def roll(i):
            return sp.csr_matrix((1/dq,(idx,(idx+i)%N)),shape=(N,N))
        D=sp.kron(sp.eye(4),sum(c*(roll(i)-roll(-i)) for i,c in [(1,.75),(2,-.15),(3,1/60)]))
        K=sp.kron(S+m*X,sp.eye(N))
        Id=sp.eye(4*N)
        ladder=sp.diags(np.sqrt(m*np.arange(1,H)),-1)
        L=sp.kron(sp.eye(H),K)-sp.kron(sp.diags(np.arange(H,dtype=float)),Id)
        L+=sp.kron(ladder,sp.diags(F.ravel())-D)-sp.kron(ladder.T,D)
        L=L.tolil(); L[0,:]=0; L[0,:4*N]=np.tile(dq,4)
        rhs=np.zeros(H*4*N); rhs[0]=1
        h=spsolve(L.tocsc(),rhs).reshape(H,4,N)
        density=h[0]; flux=h[1]/np.sqrt(m); second=density+np.sqrt(2)*h[2]
        assert density.min()>0 and abs((density@dq).sum()-1)<1e-9
        heat=np.sum(dq*F*flux)
        kinetic=(np.sum(dq*second)-1)/m
        assert abs(heat-kinetic)<5e-8
        def deriv(A):
            return (D@A.ravel()).reshape(4,N)
        # Moment equation and dual lower bound for the sensor entropy.
        res=np.sum(dq*(F*flux-F*F*density-second*deriv(F)-flux*((S+m*X).T@F)))
        assert abs(res)<2e-9
        sign=y[:,None]/w[:,None]
        dual=rho/2*np.sum(dq*(flux*sign*f-second/w[:,None]*f*f/4))
        noise=rho/4*dq@(px.sum(0)*f**2)
        # Upper estimate for score distance from limit via balance, dual and
        # the tangent to world entropy, computed only from the first moments.
        ratio=px/px[::-1]
        world=np.sum(dq*density.reshape(2,2,N).sum(1)*(np.log(ratio)+1-1/ratio))
        score=heat-world-dual+np.sum(dq*(density*R**2-2*flux*R))
        report(f'circle moment residual m={m}',abs(res),0,1e-10)
        if m==3e-5:
            report('finite circle heat m=3e-5',heat,.51076,5e-6)
        return abs(heat-target),abs(dual-noise),abs(score)
    errs=np.array([mechanical(m) for m in [.03,.003,.0003,.00003]])
    assert np.all(errs[-1]<.001) and np.all(errs[-1]<.01*errs[0])
    for label, err in zip(('fixed-circle heat', 'sensor dual allocation', 'velocity score saturation proxy'), errs[-1]):
        report(label, err, 0, .001)


def normal_form(report):
    from numpy.linalg import inv, norm, eigvalsh, solve
    from scipy.linalg import block_diag, expm, eigh, solve_discrete_lyapunov as dlyap
    from numpy.polynomial.legendre import leggauss
    import sympy as sy

    rng = np.random.default_rng(441)
    worst = {}
    limits={}
    def check(key, a, b, tol=2e-7):
        err = norm(a-b)/(1+norm(b))
        worst[key] = max(worst.get(key, 0), float(err))
        assert err < tol, (key,err); limits[key]=tol

    def kl(a,C,b,D):
        l = eigh(C,D,eigvals_only=True)
        return .5*((l-1-np.log(l)).sum()+(a-b)@solve(D,a-b))

    def solve_design(d,nu,alpha,spread):
        # Base position coordinates sqrt(K0)Q; recover the actual reference whitening.
        m = alpha/nu
        eps,h = np.sqrt(m),nu**-.5
        I = np.eye(d); n = 2*d
        k = np.geomspace(1,spread,d)
        L = np.diag(np.sqrt(k)); Z = 0*I
        w = np.array([.8,.2,.2,.8]); pi = w/2
        Q = np.zeros((4,4))
        for i in range(4):
            Q[i,i^1] = alpha*w[i^1]; Q[i,3-i] = m
            Q[i,i] = -Q[i].sum()
        check('reversibility',pi[:,None]*Q,Q.T*pi)
        B = [(I+h*np.diag(rng.normal(size=d))*.04/np.sqrt(d))@L + .09*rng.normal(size=(d,d))/d for y in range(2)]
        a = [rng.normal(size=d)/np.sqrt(d) for y in range(2)]
        A = [np.block([[Z,eps*L],[-eps*B[i%2],-I]]) for i in range(4)]
        f = np.array([np.r_[np.zeros(d),eps*a[i%2]] for i in range(4)])
        noise = block_diag(Z,2*I)
        def op(j):
            blocks = A if j==1 else [np.kron(b,np.eye(n))+np.kron(np.eye(n),b) for b in A]
            return block_diag(*blocks)+np.kron(Q,np.eye(n**j))
        mu = solve(-op(1),f.ravel()).reshape(4,n)
        rhs = np.array([noise+np.outer(v,x)+np.outer(x,v) for x,v in zip(mu,f)])
        T = op(2)
        raw = solve(-T,rhs.ravel()).reshape(4,n,n)
        cov = (raw+raw.transpose(0,2,1))/2-mu[:,:,None]*mu[:,None,:]
        assert eigvalsh(cov).min()>0
        # Check positive map contraction over one fixed step, including soft modes.
        pushed = (expm(T*.7)@cov.ravel()).reshape(4,n,n)
        contraction = max(eigh((p+p.T)/2,c,eigvals_only=True).max() for p,c in zip(pushed,cov))
        assert 0<contraction<1
        heat = (np.trace(np.einsum('i,ijk->jk',pi,raw[:,d:,d:]))-d)/m
        work = sum(pi[i]*(f[i,d:]@mu[i,d:]-eps*np.sum(B[i%2]*raw[i,d:,:d])) for i in range(4))/m
        check('heat-work',heat,work)
        # Independent symmetric centered solve; K_y Q = B_y L Q.
        from balanced import checked
        ref=checked((B[0]@L,B[1]@L,a[0],a[1],m,nu),(I,np.sqrt(k)))
        check('centered vs raw heat',ref['heat_work'],heat)
        lam,O = eigh(inv(L)@cov[0,:d,:d]@inv(L))
        R = np.diag(lam**-.5)@O.T@inv(L); rot = block_diag(R,O.T)
        base = np.r_[mu[0,:d],np.zeros(d)]
        means = (mu-base)@rot.T; cs = rot@cov@rot.T
        Lambda = eps*np.diag(lam**-.5)
        C,J,P = cs[:,:d,:d],cs[:,d:,:d],cs[:,d:,d:]
        c,v = means[:,:d],means[:,d:]
        check('reference',C[0],I)
        price = score = 0.; ratios = np.zeros(3)
        for i in range(4):
            ai = (rot@(A[i]@base+f[i]))[d:]; Bi = -(rot@A[i]@inv(rot))[d:,:d]
            check('z-prime',(rot@A[i]@inv(rot))[:d,d:],Lambda)
            H = inv(C[i]); D = P[i]-J[i]@H@J[i].T
            Rg = np.c_[Z,I]-inv(cs[i])[d:]
            sc = v[i]@v[i]+np.trace(Rg@cs[i]@Rg.T)
            check('regression',sc,v[i]@v[i]+np.trace(J[i]@H@J[i].T+D+inv(D)-2*I))
            score += pi[i]*sc/m
            delta = sum(Q[i,j]*(J[j]-J[i]+np.outer(v[j]-v[i],c[j]-c[i])) for j in range(4))
            check('first',ai-Bi@c[i],v[i]-Q[i]@v)
            check('centered',Bi@C[i]-P[i]@Lambda,-J[i]+delta)
            E = P[i]@Lambda@H-Bi; off = ai-Bi@c[i]-E@c[i]
            check('residual',E,(J[i]-delta)@H)
            if i<2:
                ratios = np.maximum(ratios,[(norm(H-I)+norm(c[i]))/h,norm(P[i]-I)/eps,(norm(E)+norm(off))/eps])
                z = rng.normal(size=d)
                check('normal-form',-Bi@z+ai,-P[i]@Lambda@H@(z-c[i])+E@z+off)
            for j in (i^1,3-i):
                l = eigh(C[j],C[i],eigvals_only=True); dc = c[i]-c[j]
                dij = kl(means[i],cs[i],means[j],cs[j]); price += pi[i]*Q[i,j]*dij/m
                pos = kl(c[i],C[i],c[j],C[j]); assert pos<=dij+1e-9
                check('edge',2*(pos+kl(c[j],C[j],c[i],C[i])),np.sum((l-1)**2/l)+dc@(H+inv(C[j]))@dc)
        check('Gaussian balance',heat,score+price)
        return np.r_[heat,ratios,contraction]


    for d in (1,2,4,6):
        vals = [solve_design(d,nu,alpha,1e8) for nu in (80,1000,20000) for alpha in (.2,1,5)]
        report(f'd={d} max scaled normal form error (H,c,P,E,offset)', np.max(np.array(vals)[:,1:4]), 0, 3)
        report(f'd={d} covariance contraction', int(np.max(np.array(vals)[:,-1])<1), 1, 0)


    # Scaled short Gramian: leading determinant and arbitrary switching.
    x = sy.symbols('x')
    V = sy.Matrix([x,1]); assert sy.integrate(V*V.T,(x,0,1)).det()==sy.Rational(1,12)
    I = np.eye(3); Z=0*I; D0=np.vstack([Z,I]); noise=2*D0@D0.T
    As = [np.block([[Z,I],[-np.diag([1.,7,40])+rng.normal(size=(3,3))*.25,-I]]) for _ in range(3)]
    def step(A,t):
        F = expm(t*np.block([[A,noise],[0*A,-A.T]]))
        M = F[:6,:6]; G = F[:6,6:]@M.T
        return M,(G+G.T)/2
    for l in (.1,.01,.001):
        scale = block_diag(I/l,I)
        vals=[]
        for _ in range(40):
            G=0*noise
            for i,t in zip(rng.integers(3,size=10),rng.dirichlet(np.ones(10))*l):
                M,U=step(As[i],t); G=M@G@M.T+U
            vals.append(eigvalsh(scale@G@scale/l).min())
        assert min(vals)>.1
        report(f'switched scaled Gramian positive l={l}',int(min(vals)>.1),1,0)


    # Periodic switched covariance with uniform random phase: stationary history budget.
    period = list(zip(As,[.4,.25,.45])); M=np.eye(6); G=0*noise; offset=np.zeros(6)
    forces = [D0@rng.normal(size=3) for _ in As]
    for (A,t),f in zip(period,forces):
        F,U=step(A,t); G=F@G@F.T+U; M=F@M; offset=F@offset+solve(A,(F-np.eye(6))@f)
    C=dlyap(M,G); mu=solve(np.eye(6)-M,offset); initial=C.copy(); total=np.zeros(3)
    for (A,t),f in zip(period,forces):
        for x,w in zip(*leggauss(32)):
            F,U=step(A,t*(1+x)/2); Ct=F@C@F.T+U; mt=F@mu+solve(A,(F-np.eye(6))@f)
            H=inv(Ct); R=D0.T-H[3:]; v=mt[3:]; L=np.trace(H[3:,3:])
            check('logdet',np.trace(H@(A@Ct+Ct@A.T+noise)),2*L-6)
            total+=w*t/2*np.array([L-3,v@v+np.trace(R@Ct@R.T),v@v+np.trace(Ct[3:,3:])-3])
        F,U=step(A,t); C=F@C@F.T+U; mu=F@mu+solve(A,(F-np.eye(6))@f)
    check('periodic',C,initial);check('inverse-trace',total[0],0.);check('history score budget',total[1],total[2])


    for label, value in worst.items():
        report('moments: '+label, value, 0, limits[label])


def path_estimates(report):
    import sympy as sp
    from numpy.linalg import norm, inv, eigvalsh, solve
    from scipy.linalg import expm, block_diag, cholesky, eigh
    from numpy.polynomial.legendre import leggauss
    rng=np.random.default_rng(8361)
    N=rng.standard_normal
    worst={}
    limits={}
    def error(key,x,y,tol=1e-7):
        e=norm(x-y)/(1+norm(y)); worst[key]=max(float(e),worst.get(key,0)); assert e<tol,(key,e); limits[key]=tol
    def record(key,r,limit=1.000001):
        worst[key]=max(worst.get(key,0),float(r)); assert r<=limit,(key,r); limits[key]=limit
    def sym(d):
        S=N((d,d)); S=S+S.T; return S/norm(S)

    # Exact two-mode Lyapunov identities and positivity via leading principal minors.
    w,A,B=sp.symbols('w A B',positive=True)
    q=2*w**2/(1+2*w**2); C=q*A*B/w; L=q*A**2+C+B**2
    prime=lambda f:sp.diff(f,A)*w*B-sp.diff(f,B)*(w*A+B)
    assert sp.simplify(prime(L)+2*((w*A+B)**2+w**2*B**2)/(1+2*w**2))==0
    assert sp.simplify(prime(C)-q*(B**2-A**2)+C)==0
    for f in (L,-prime(L),prime(L)+2*L,5*B**2/4-prime(C)-L/4):
        M=sp.hessian(f,(A,B))/2
        if f == 5*B**2/4-prime(C)-L/4:
            assert sp.simplify(M.det()-15*w**2/(16*(1+2*w**2)**2))==0
        for p in (M[0,0],M.det()):
            assert all(all(a>=0 for a in sp.Poly(z,w).all_coeffs()) for z in sp.fraction(sp.cancel(p)))


    # Actual conditional Gaussian path, regression at earlier times and Bessel.
    for trial in range(35):
        d=4; I=np.eye(d); Z=0*I; D=np.vstack([Z,I]); noise=2*D@D.T
        F=[np.block([[Z,I],[-np.diag([1.,3,15,60])+N((d,d))*.1,-I]]) for i in range(3)]
        dur=[.3,.6,.4]; starts=np.r_[0.,np.cumsum(dur)]
        S=np.eye(2*d)+.4*sym(2*d); mu=N(2*d); covs=[S]; means=[mu]
        def step(M,t):
            Y=expm(t*np.block([[M,noise],[0*M,-M.T]])); J=Y[:2*d,:2*d];return J,Y[:2*d,2*d:]@J.T
        for M,t in zip(F,dur):
            J,G=step(M,t); covs.append(J@covs[-1]@J.T+G); means.append(J@means[-1])
        terminal=covs[-1]; b=N(2*d); b/=np.sqrt(b@terminal@b+1)
        integral=0; u2=0; K=0
        for j,M in enumerate(F):
            tail=np.eye(2*d)
            for k in range(j+1,3): tail=expm(F[k]*dur[k])@tail
            def proj(t):
                J,G=step(M,t); S=J@covs[j]@J.T+G
                Phi=tail@expm(M*(dur[j]-t)); cross=S@Phi.T
                return cross@b,-solve(S,cross@b),S,Phi
            for x,weight in zip(*leggauss(24)):
                t=dur[j]*(x+1)/2; wt=weight*dur[j]/2
                y,l,S,Phi=proj(t); u=y[d:]; lu=l[d:]
                error('regression',l,-Phi.T@b)
                dt=1e-5; dy=(proj(t+dt)[0]-proj(t-dt)[0])/(2*dt)
                error('conditioning -2',dy,M@y-noise@l)
                R=D.T-inv(S)[d:]; r2=np.trace(R@S@R.T)
                integral+=2*wt*(lu@lu);u2+=wt*(u@u);K+=wt*r2
            y,l,S,Phi=proj(.1); z=expm(M*.1)@means[j]; L=N((2,d)); G=S+np.outer(z,z)
            r=np.sqrt(np.trace(G[d:,d:]+inv(S)[d:,d:]-2*I))
            ap=abs(np.trace(L@G[d:,:d]@L.T))/np.sqrt(np.trace(L@G[:d,:d]@L.T))
            record('slow derivative ratio',ap/(norm(L,2)*r))
        record('Bessel',integral);record('projected U ratio',u2/(2*K+1))

    # Scaled coordinate comparison without explicitly inverting a highly ill-conditioned W.
    for d in (2,5,16,64,160):
        for trial in range(12):
            h=.04; I=np.eye(d); Z=I*0; lo=d//2; l=slice(0,lo); u=slice(lo,None)
            lam=np.geomspace(1e-6,1e6,d); L=np.diag(lam); T=np.diag(lam/np.hypot(1,lam)); G=np.diag(1/np.hypot(1,lam))
            H=I+h*sym(d);P=I+h*sym(d);E=h*N((d,d))/d;c=h*N(d)/np.sqrt(d);f=h*N(d)/np.sqrt(d)
            def forms(H,P):
                W=inv(T@H@T+.5*G@inv(P)@G); X=W@G
                return np.block([[W,X/2],[X.T/2,P]]),np.block([[Z,X/2],[X.T/2,Z]])
            M,V=forms(H,P); H2=I+h*sym(d);P2=I+h*sym(d);M2,V2=forms(H2,P2)
            for label,X in [('metric',M2-M),('virial',V2-V)]:
                record(label+' jump / h',np.max(abs(eigh(X,M,eigvals_only=True)))/h,10)
            ev=eigvalsh(M)
            record('metric comparability upper',ev.max(),4)
            record('metric comparability inverse',1/ev.min(),5)
            flow=np.block([[Z,T@H@L@P],[-np.diag(np.hypot(1,lam)),-I]])
            dM=M@flow+flow.T@M; dV=V@flow+flow.T@V
            record('max positive derivative',eigvalsh(dM).max(),1e-7)
            record('virial PSD residual',eigvalsh(dV+.25*M-1.25*block_diag(Z,P)).max(),1e-7)
            record('reverse Gronwall residual',-eigvalsh(dM+2*M).min(),1e-7)
            # Differentiate the projected functions, not the target dual system.
            z,v,az,au=N((4,d)); dz=L@v; dv=(-P@L@H+E)@z+P@L@H@c-v+f-2*au
            ell=-np.block([[Z,L],[-P@L@H+E,-I]]).T@np.r_[az,au]
            a=az+H@(z-c); b=au+solve(P,v)
            error('dual a',ell[:d]+H@dz,H@L@P@b-E.T@au)
            error('dual b',ell[d:]+solve(P,dv),-L@a-b+2*(I-inv(P))@au+solve(P,E@z+f))
            HH=H[u,u]; PP=P[u,u]; LH=L[u,u]; LL=L[l,l]; R=solve(HH,H[u,l]); J=inv(LH)@inv(PP)
            xi=(z-c)[u]+R@(z-c)[l]; g=R@LL@v[l]; f0=(-v+E@z+f-2*au)[u]-P[u,l]@LL@H[l,:]@(z-c)
            dx=dz[u]+R@dz[l]; U=v[u]; dU=dv[u];error('high equation',dU,-PP@LH@HH@xi+f0)
            error('high energy',dx@HH@xi+U@solve(PP,dU),xi@HH@g+U@solve(PP,f0))
            error('high virial',dx@J@U+xi@J@dU,U@solve(PP,U)-xi@HH@xi+g@J@U+xi@J@f0)
            record('normalized low forcing F',norm(P[u,l]@LL@H[l,:])/h,1.1)
            error('shift jump',(z-c)[u]+solve(H2[u,u],H2[u,l])@(z-c)[l]-xi,(solve(H2[u,u],H2[u,l])-R)@(z-c)[l])
            # IBP, full second moment, trace rather than dimension factor.
            O=np.linalg.qr(N((2*d,2*d)))[0]; S=(O*10**rng.uniform(-3,3,2*d))@O.T
            m=N(d); U2=S[d:,d:]+np.outer(m,m); R=np.c_[Z,I]-inv(S)[d:]
            r=np.sqrt(m@m+np.trace(R@S@R.T));op=eigvalsh(U2).max()
            record('velocity IBP',op/(1+r)**2);record('trace',np.trace(E@U2@E.T)/(op*norm(E)**2))
            error('matrix IBP',S[d:,:]@R.T+np.outer(m,m),U2-I)


    # Uniform velocity observation via an integrated Gramian (soft and high frequencies).
    for w in np.geomspace(1e-7,1e5,50):
        q=2*w*w/(1+2*w*w); M=np.array([[q,q/(2*w)],[q/(2*w),1]])
        F=np.array([[0,w],[-w,-1.]])
        for T in [1,2,10,100]:
            J=expm(T*F)
            # Velocity integral from standard oscillator energy; use quadrature for soft cancellation.
            if w<.1:
                obs=sum(T*v/2*np.outer(b,b) for x,v in zip(*leggauss(80)) for b in [expm(.5*T*(1+x)*F)[1]])
            else: obs=(np.eye(2)-J.T@J)/2
            record('T*terminal energy / velocity integral',eigh(T*J.T@M@J,obs,eigvals_only=True).max(),40)
    # Fixed K,T: test predictable pre-window sum and Poisson grid domination on a toy path.
    rate=1.25; n=100000; count=rng.poisson(rate,n); assert count.max()<4*np.log(n)
    # r at jumps = exp(-age); time integral of intensity*r^2 on each waiting interval.
    gaps=rng.exponential(1/rate,n); a=np.exp(-2*gaps)
    record('compensator MC discrepancy',abs(a.mean()-rate*(1-a.mean())/2),.008)

    # Stress the two absorptions at algebraic equality, including a growing putative supremum.
    for nu in [1e12,1e24,1e48,1e96]:
        h=nu**-.5; e=np.log(nu)*np.sqrt(h); T=4; K=2; CT=np.exp(2*T)
        if e*CT>=.5: continue
        S2,rho2=solve(np.array([[1-CT*e,-CT*e],[-e,1-e]]),[CT*(K+e),K/T+e])
        bound=(K/T+e*(1+2*CT*(K+e)))/(1-e-2*CT*e**2)+1e-12
        record("pre-window absorption ratio",rho2/bound,1)
        assert 0<=rho2<=bound


    for label, value in worst.items():
        report('path: '+label, value, 0, limits[label])


def history_split(report):
    from scipy.linalg import expm
    from scipy.special import roots_hermitenorm
    from scipy.integrate import quad_vec
    import sympy as sy
    rng=np.random.default_rng(2016)
    stats={}
    limits={}
    def check(key,r,limit=1+1e-9):
        stats[key]=max(stats.get(key,0),float(abs(r))); assert abs(r)<=limit,(key,r); limits[key]=limit
    # First hit including time zero. Kill on a subset; integrate the killed forward law by a block exponential.
    for d in (4,8,24):
        for _ in range(70):
            c=np.exp(rng.uniform(-4,2,(d,d))); c=c+c.T; np.fill_diagonal(c,0)
            pi=np.exp(rng.uniform(-2,2,d));pi/=pi.sum(); Q=c/pi[:,None]/d;Q-=np.diag(Q.sum(1))
            cut=d-2; F=Q[:cut,:cut]; H=expm(np.block([[F,np.eye(cut)],[F*0,F*0]]))
            survive=np.r_[pi[:cut]@H[:cut,:cut],0.,0.]; p=1-survive.sum()
            occ=np.r_[pi[:cut]@H[:cut,cut:],0.,0.];hit=np.r_[np.zeros(cut),pi[cut:]+occ@Q[:,cut:]]
            eta=10**rng.uniform(-5,-.5);good=eta*pi+(1-2*eta)*occ;bad=pi-good
            assert bad.sum()<=eta+p+1e-12 and min(good/pi)>=eta-1e-10
            source=(1-2*eta)*(hit-pi+survive)
            check('Dynkin',np.linalg.norm(good@Q-source,1),1e-9)
            check('TV/(2p)',np.linalg.norm(source,1)/(2*p))
            def diss(a):
                g=a/pi
                return np.sum(c*np.subtract.outer(g,g)*np.subtract.outer(np.log(g),np.log(g)))/(2*d)
            extra=diss(good)+diss(bad)-diss(pi)
            check('jump excess',extra+source@np.log(good/bad),1e-9)
            check('price ratio',extra/(-2*p*np.log(eta)))
    # Irreversible OU example in dimension two: Gaussian base, smooth state-dependent split.
    # Divergence-free rotation relative to base; reversed rotation in forward operator.
    x,w=roots_hermitenorm(160);w/=np.sqrt(2*np.pi);X,Y=np.meshgrid(x,x);weight=np.outer(w,w)
    for eta in [.01,.1,.3]:
        for freq in [.1,.6,1.,1.5]:
            for speed in [0.,7.,1000.]:
                t=freq*(X+.5*Y); A=.5-eta; a=.5+A*np.sin(t)
                src=-A*(1.25*freq**2*np.sin(t)+(t+speed*freq*(-Y+.5*X))*np.cos(t))
                excess=np.sum(weight*1.25*(A*freq*np.cos(t))**2/(a*(1-a)))
                price=-np.sum(weight*src*np.log(a/(1-a)))
                # For vanishingly small eta the log ratio has narrow peaks: adaptive 1D quadrature.
                if abs(price-excess)>1e-7:
                    def terms(u):
                        t=freq*np.sqrt(1.25)*u;a=.5+A*np.sin(t)
                        s=-A*(1.25*freq**2*np.sin(t)+t*np.cos(t))
                        return np.array([1.25*(A*freq*np.cos(t))**2/(a*(1-a)),-s*np.log(a/(1-a))])*np.exp(-u*u/2)/np.sqrt(2*np.pi)
                    excess,price=quad_vec(terms,-12.,12.,epsabs=1e-12,epsrel=1e-12)[0]
                check('diffusion excess',excess-price,1e-7)
    # Exact chain rule for the two diffusion fluxes, arbitrary density, derivative, drift.
    a,p,da,dp,u=sy.symbols('a p da dp u',positive=True)
    def fi(x,dx):return (dx+u*x)**2/x
    assert sy.simplify(fi(a*p,a*dp+p*da)+fi((1-a)*p,(1-a)*dp-p*da)-fi(p,dp)-p*da**2/(a*(1-a)))==0
    for d in [1,2,20,512]:
        for _ in range(250):
            v=rng.normal(size=d);lam=10**rng.uniform(-5,5,d);r2=v@v+lam.sum()
            check('Gaussian fourth ratio',(r2*r2+2*lam@lam+4*(lam*v)@v)/(3*r2*r2))
    # Weighted good mixtures with rare hot component. Direct scores, Poincare, defect tail, Jensen.
    for m in [1e-2,1e-3,1e-5,1e-7]:
        eta=m**.25;delta=2*np.sqrt(m);mu=np.array([delta,-.3*delta,3.])
        prob=np.array([.65-m,.35,m]); g=prob*np.array([1-eta,1-eta,eta]); S=prob@(mu**2)/m
        a=np.exp(x[:,None]*mu-mu**2/2); val=a@g; deriv=a@(g*mu)
        sq=np.sqrt(val);grad=deriv/(2*sq);o=(sq-sq[::-1])/2;e=sq-o
        check('odd Poincare',w@(o*o)/(w@(grad*grad)))
        check('mixture score Jensen',(w@(deriv**2/val))/(g@(mu**2)))
        for z in (.001,.01,.03,.1,.3,.7):
            B=abs(o)>z*e;mass=w@(B*val);energy=w@(B*deriv**2/val)/m
            check('defect probability',mass/((1+z**-2)*(w@(grad*grad))))
            check('NC inequality',energy/(np.sqrt(3*S)*delta*np.sqrt(mass/m)+eta*S))


    for label, value in stats.items():
        report('split: '+label, value, 0, limits[label])


def parity_controls(report):
    import sympy as s
    import mpmath as mp
    from scipy.special import roots_hermitenorm
    from scipy.integrate import quad
    rng=np.random.default_rng(34); N=rng.standard_normal; norm=np.linalg.norm
    b=.6; rho=1-b*b; w=np.array([[.8,.2],[.2,.8]]) # rows y, columns x
    stats={}
    limits={}
    def rec(label,v,limit=1e-8):
        stats[label]=max(stats.get(label,0),float(abs(v)));assert abs(v)<limit,(label,v); limits[label]=limit
    p,k,b0=s.symbols('p k b',positive=True);u=s.Matrix([1-p,-p]);W=s.diag((1+b0)/2,(1-b0)/2)
    D=s.diag(s.sqrt(p),s.sqrt(1-p));A=D*W*(k*u*u.T/(p*(1-p)))*D
    assert s.simplify((W+(A+A.T)/2).det()/W.det()-(1+k-k**2*b0**2*p*(1-p)/(1-b0**2)))==0
    x=s.symbols('x',positive=True);beta=(s.sqrt(1+x)+s.sqrt(x))**2
    assert s.simplify((beta-1)**2-4*x*beta)==0
    # Smooth bounded normalized test k=q(1-q), so G has elementary primitive.
    def G(r):
        t=r[0]/r.sum();return np.array([t-t*t/2,-t*t/2])
    def DG(r):
        v=np.array([r[1],-r[0]])/r.sum();return np.outer(v,v)/r.sum()
    def K(e,o,w):return (DG(e**2+o**2).T@(w*2*e*o))/w
    def B(e,w):
        A=np.diag(e*w)@DG(e**2)@np.diag(e);return np.diag(w)+(A+A.T)/2
    def root(A):
        a,O=np.linalg.eigh(A);return (O*np.sqrt(a))@O.T

    def kinetic(e,o,de,do,w):
        dr=2*(e*de+o*do);dj=2*(e*do+o*de);t=1e-24
        dG=G((e+1j*t*de)**2+(o+1j*t*do)**2).imag/t
        dK=K(e+1j*t*de,o+1j*t*do,w).imag/t
        return 4*w@(de**2+do**2)+(w*dr)@dG+(w*dj)@dK

    def jump(e,o):
        j=2*e*o; ks=[K(a,v,c) for a,v,c in zip(e,o,w)]
        return (j[0]-j[1])@(ks[0]-ks[1])
    for _ in range(1500):
        e=10**rng.uniform(-5,1,2);e=e/norm(e);o=e*rng.uniform(-1,1,2)*10**rng.uniform(-5,0)
        de,do=N((2,2));wy=w[rng.integers(2)];r=e**2+o**2;j=2*e*o;dr,dj=N((2,2));F=N()
        # Hamiltonian parity contraction with arbitrary derivatives and work coefficient.
        val=G(r)@(wy*(-dj+F*j))+K(e,o,wy)@(wy*(-dr+F*r))
        rec('streaming',val-(-dj@(wy*G(r))-j@(wy*(DG(r)@dr))+F*j@(wy*G(r))))
        H=B(e,wy);zero=4*(de@H@de+do@H@do)
        rec('zero kinetic',kinetic(e,0*o,de,do,wy)-zero)
        rec('Taylor Lipschitz quotient',(kinetic(e,o,de,do,wy)-zero)/(norm(o)*(de@de+do@do)),20)
        t=1e-6
        rec('matrix derivative quotient',norm((root(B(e+t*de,wy))-root(B(e-t*de,wy)))@o)/(2*t*norm(o)*norm(de)),5)
        theta=10**rng.uniform(-4,-1);e2=e*(1+theta*rng.uniform(-1,1,2));E=np.stack([e,e2]);O=E*theta*rng.uniform(-1,1,(2,2))
        jj=2*e*O;kk=np.array([(DG(e**2)@(v*y))/y for v,y in zip(jj,w)])
        rec('frozen quotient',(jump(E,O)-(jj[0]-jj[1])@(kk[0]-kk[1]))/(theta*norm(O)**2),50)
        # Separated layer: tiny mass with unrestricted defect, large layer with tiny odd part.
        E[1]*=10**rng.uniform(-10,-2); O[1]=E[1]*rng.uniform(-1,1,2);O[0]=e*rng.uniform(-1,1,2)*.01
        rec('separated absorption',jump(E,O)/(4*norm(E[0]-E[1])**2),1)
        a=(E+O)**2;r=E*E+O*O;delta=a[0]-a[1]
        assert (r[0]-r[1])@(G(r[0])-G(r[1]))>=-1e-12
        assert delta@np.log(a[0]/a[1])+1e-12>=4*norm(np.sqrt(a[0])-np.sqrt(a[1]))**2
        marg=(a*w).sum(0);t=(marg[0]-marg[1])/marg.sum()
        world=np.sum(w*a*np.log(a/a[::-1,::-1]));assert world>=marg.sum()*t*np.log(marg[0]/marg[1])-1e-8
        for m,v,y in zip(E,O,w):
            rec('posterior error ratio',marg.sum()*norm(G(m*m+v*v)+K(m,v,y)-G(marg))/(norm(m*m+v*v-marg)+norm(2*m*v)),50)

    # Test actual sharp k via raw sensor and kinetic forms versus modal representation.
    for _ in range(1200):
        z=rng.uniform(-12,12);alpha=10**rng.uniform(-3,3);t=np.tanh(z/2);p=np.array([1+t,1-t])/2
        e=np.sqrt(p);s0=2*np.prod(e);X=rho/((1+alpha)*b*b*s0*s0);beta=(np.sqrt(1+X)+np.sqrt(X))**2;k=beta-1
        J=DG(p)*k/np.prod(p);P0=np.eye(2)-np.ones((2,1))*p
        rec('relative DG',norm(J@np.diag(p)-k*P0)/beta)
        x=np.array([1.,-1]);BB=(x-t)/s0;EE=(x[:,None]-b*x)/np.sqrt(rho)
        basis=np.stack([np.ones((2,2)),np.broadcast_to(BB,(2,2)),EE,EE*BB]).reshape(4,4)
        rec('orthogonality',norm((basis*(w*p).ravel())@basis.T-np.eye(4)))
        def raw(U):
            j=2*U*p;K=np.array([(J.T@(a*c))/c for a,c in zip(j,w)])
            kinetic=sum((a*c)@J@a for a,c in zip(j,w))+4*np.sum(w*p*U**2)
            sensor=rho/4*(4*norm(e*(U[0]-U[1]))**2+(j[0]-j[1])@(K[0]-K[1]))
            return (kinetic+alpha*sensor)/4
        coeff=N(4);U=(coeff@basis).reshape(2,2);u,v,h,g=coeff
        modal=u*u+beta*v*v+(1+alpha)*(h*h+beta*g*g)+k*(1+alpha)*b*s0/np.sqrt(rho)*(u*g-v*h)
        rec('raw vs blocks',(raw(U)-modal)/(1+beta*(1+alpha)*norm(coeff)**2))
        assert modal>=-1e-9
        cross=k*(1+alpha)*b*s0/np.sqrt(rho)/2
        for null in ([-cross,0,0,1],[0,cross/beta,1,0]):
            rec('sharp null',raw((null@basis).reshape(2,2))/(beta*(1+alpha)*norm(null)**2))
    # Weighted odd Poincare and cutoff on smooth positive even/odd fields.
    u,w0=roots_hermitenorm(240);w0/=np.sqrt(2*np.pi)
    for amp in [.05,.25,.6,.9]:
        e=np.stack([1+.25*np.cos(.4*u),.7+.1*np.cos(.2*u)],1);de=np.stack([-.1*np.sin(.4*u),-.02*np.sin(.2*u)],1)
        o=amp*e*np.sin(.45*u[:,None]);do=amp*(de*np.sin(.45*u[:,None])+.45*e*np.cos(.45*u[:,None]))
        rootB=np.array([root(B(v,w[0])) for v in e]);dt=1e-5
        dB=np.array([(root(B(v+dt*g,w[0]))-root(B(v-dt*g,w[0])))/(2*dt) for v,g in zip(e,de)])
        dot=lambda M,v:np.einsum('ijk,ik->ij',M,v)
        sq=lambda a:w0@(a*a).sum(1)
        rec('weighted Poincare',sq(dot(rootB,o))/sq(dot(rootB,do)+dot(dB,o)),1.000001)
        # C1 cubic cutoff of delta/amp, transition [1/4,1/2].
        V=np.clip(4*abs(np.sin(.45*u))-1,0,1);chi=V**2*(3-2*V)
        dc=6*V*(1-V)*1.8*np.sign(np.sin(.45*u))*np.cos(.45*u)
        rec('cutoff Poincare',sq(chi[:,None]*o)/sq(chi[:,None]*do+dc[:,None]*o),1.01)
    # Truncation and tangent; using an abrupt cutoff for a lower bound on any smooth taper.
    for alpha in [.001,1.,100.]:
        def beta(z):
            a=np.sqrt(rho/(b*b*(1+alpha)))*np.cosh(z/2);return (np.hypot(1,a)+a)**2
        for M in [.01,.3,.8,.99]:
            Z=2*np.arctanh(M);P=quad(beta,0,Z)[0];slope=P+2*M*beta(Z)/(1-M*M);cut=Z
            while quad(beta,0,cut)[0]<slope:cut+=.5
            for t in np.r_[np.linspace(0,1-1e-9,100),M]:
                z=2*np.arctanh(t);V=t*(quad(beta,0,min(cut,z))[0]+max(z-cut,0))
                assert V>=M*P+slope*(t-M)-1e-8

    for label, value in stats.items():
        report('parity: '+label, value, 0, limits[label])


def nonlinear_algebra(report):
    from scipy.special import expit
    b, rho = .6, .64
    rng = np.random.default_rng(200612)
    errors = []
    # Evaluate parity jump bilinear forms in physical layers.
    for _ in range(2000):
        alpha = 10**rng.uniform(-2,2)
        z = rng.uniform(-5,5)
        p = np.array([expit(z),expit(-z)])
        t = p[0]-p[1]
        r = np.sqrt(rho/(b*b*(1+alpha)))*np.cosh(z/2)
        k = (np.hypot(1,r)+r)**2-1
        w = np.array([[.8,.2],[.2,.8]])
        DG = k*(np.diag(1/p)-1)
        U = rng.normal(size=(2,2))
        j = 2*p[:,None]*U
        K = (DG.T@(w*j))/w
        kinetic = np.sum(p[:,None]*w*U*(U+DG@(p[:,None]*U)))
        jump = rho/4*(np.sum(p*(U[:,0]-U[:,1])**2)
                      +(j[:,0]-j[:,1])@(K[:,0]-K[:,1])/4)
        X = np.array([1,-1])[:,None]
        B = (X-t)/np.sqrt(1-t*t)
        E = (X.T-b*X)/np.sqrt(rho)
        u0,uB,h0,hB = [np.sum(p[:,None]*w*U*a) for a in (1,B,E,B*E)]
        Q = ((u0+np.sqrt((1+alpha)*(1+k))*hB)**2
             +(np.sqrt(1+k)*uB-np.sqrt(1+alpha)*h0)**2)
        h = rng.uniform(-.999,.999)
        x = rng.choice([-1,1])
        ratio = np.array([(1+h)/(1+b*x),(1-h)/(1-b*x)])
        jumpN = rho/4*(ratio[0]-ratio[1])*np.log(ratio[0]/ratio[1])
        errors.append([abs(kinetic+alpha*jump-Q)/(1+Q),
                       abs(jumpN-(h-b*x)*(np.arctanh(h)-np.arctanh(b*x))),
                       abs(p.prod()*k*k/(1+k)-rho/(b*b*(1+alpha)))])

    # Paired kinetic form with dr=dj. Complex-step derivative of DG.
    W = np.diag([.8,.2])
    r = np.array([.5,.5])
    j = np.array([-.4,.4])
    def DG(r):
        v = np.sqrt(rho/(2*b*b))*np.cosh(np.log(r[0]/r[1])/2)
        k = (np.sqrt(1+v*v)+v)**2-1
        return k*(np.diag(1/r)-1/r.sum())
    mat = 2*W@np.diag(1/(r+j))+W@DG(r)+DG(r).T@W
    mat += np.column_stack([(DG(r+1j*1e-20*v).imag.T@W@j)/1e-20 for v in np.eye(2)])
    mat = (mat+mat.T)/2
    assert mat[1,1]<0 and np.max(errors)<1e-9


    for label, error in zip(('raw two squares', 'sensor log identity', 'sharp cost root'), np.max(errors,axis=0)):
        report(label,error,0,1e-10)
    report('local kinetic failure from complex derivatives',np.linalg.eigvalsh(mat)[0],-1.273583605519178,1e-12)
    report('local diagonal 4/9 - (4/25) k(0)',mat[1,1],4/9-4/25*((np.sqrt(17/9)+np.sqrt(8/9))**2-1),1e-12)


def uncapped(report):
    import sympy as sy
    rng = np.random.default_rng(907)
    x = np.array([1.,-1.]); w = (.5+.3*np.outer(x,x))
    worst = np.zeros(6)
    for _ in range(3000):
        e = np.exp(rng.uniform(-8, 5, (2,2)))
        o = e*rng.uniform(-1,1,(2,2))
        j = 2*e*o; r = e**2+o**2
        O = np.sqrt((w*o**2).sum(axis=1))
        R = r.sum(1); v = x-(r@x/R)[:,None]
        K = v*((w*j*v).sum(1)/R)[:,None]/w
        l = np.argmax(R)
        jump = abs((j[0]-j[1])@(K[0]-K[1]))
        bound = 20*np.sqrt(5)*O[l]*np.linalg.norm(e[0]-e[1])+40*O.sum()*np.linalg.norm(o[0]-o[1])
        p = r[0]/R[0]; a,b = rng.normal(size=(2,2)); u=v[0]; y=w[0]
        def dg(z):
            d=x-x@z/z.sum()
            return np.outer(d,d)/z.sum()
        hess = -np.ones(2)*(u@a)*(u@b)-u*(a.sum()*(u@b)+b.sum()*(u@a))
        observed = (dg(p+1e-23j*a).imag@b)/1e-23
        norm = lambda z: np.sqrt((y*z*z/p).sum())
        cost = abs((y*j[0]/R[0])@hess)/(norm(a)*norm(b))
        eig = np.linalg.eigvalsh(np.diag(np.sqrt(p*y))@dg(p)@np.diag(np.sqrt(p/y)) +
                                np.diag(np.sqrt(p/y))@dg(p)@np.diag(np.sqrt(p*y)))[0]/2
        worst = np.maximum(worst, [abs(K).max(), (abs(K).max(1)*np.sqrt(R)/O).max(),jump/bound,
                                   np.linalg.norm(observed-hess),cost,-eig])
    for key,val,lim in zip(('K bound','K root bound','sensor difference ratio','Hessian formula','Hessian cost','negative eigenvalue'),
                            worst,[5,20,1,1e-11,9,.125]):
        report('uncapped '+key,val,0,lim)
    report('sensor constant vs 14',np.sqrt(.64*(2000+3200))/8,0,14)
    a,x,y = sy.symbols('a x y',positive=True)
    theta=1/(10+7*a)
    assert sy.simplify((1-10*theta)*x*x+y*y-14*a*theta*x*y-(1-10*theta)*(x-y)**2-10*theta*y*y)==0
    report('uncapped AM-GM slack, all positive sqrt(lambda)', 0,0,0)


def reference_counterexamples(report):
    from scipy.linalg import block_diag, expm
    for nu in (100,10000,1000000):
        m=1/nu; h=np.sqrt(m); w=np.array([.8,.2,.2,.8]); y=np.array([1.,-1.,1.,-1.])
        Q=np.zeros((4,4))
        for i in range(4):
            Q[i,i^1]=w[i^1]; Q[i,3-i]=m; Q[i,i]=-Q[i].sum()
        # Solve conditional ordinary mean equations in Q and V jointly.
        L=Q/m
        mean=np.linalg.solve(np.block([[L,np.eye(4)],[np.eye(4),np.eye(4)-m*L]]),np.r_[np.zeros(4),y])[:4]
        report(f'wrong reference XQ nu={nu}',(.5*w*[1,1,-1,-1])@mean,.6/(3+4*m),1e-10)
        assert min(mean[:2])-max(mean[2:])>.36 and abs(mean[0]-mean[1])<h
        # Solve independent fast covariance equations in (nu Q,u).
        F=[np.array([[0,1/h],[-(1+i*h)/h,-1]]) for i in y]
        G=block_diag(*(np.kron(A,np.eye(2))+np.kron(np.eye(2),A) for A in F))+np.kron(Q,np.eye(4))
        assert max(np.linalg.eigvals(G).real)<0
        cov=np.linalg.solve(-G,np.tile([0,0,0,2],4)).reshape(4,2,2)
        heat=(w@cov[:,1,1]/2-1)/m
        jump=.25*w@(cov[:,0,0]*(Q@(1+y*h)))/m
        from balanced import heats
        ref=heats(np.array([[nu**2*(1+h)]]),np.array([[nu**2*(1-h)]]),
                  np.zeros(1),np.zeros(1),m,nu)
        report(f'stiff balanced heat nu={nu}',ref['heat_work'],heat,2e-8)
        report(f'stiff energy jump heat nu={nu}',heat,jump,2e-8)
        report(f'bounded heat nu={nu}',heat,0,1)
        assert heat>0 and np.max(abs(cov[:,0,0]-1))<2*h
        B=(1+y*h)*np.sqrt(cov[0,0,0])/h
        report(f'false B = Lambda + O(epsilon): coefficient separation nu={nu}',B[0]-B[1],2,2*h)
        omega=np.sqrt((1+h)/h**2-.25)
        closed=np.exp(-.25)*(np.eye(2)*np.cos(.5*omega)+(F[0]+.5*np.eye(2))*np.sin(.5*omega)/omega)
        report('damped frozen propagator',np.linalg.norm(closed-expm(.5*F[0])),0,1e-10)


def high_precision_and_field(report):
    import mpmath as mp
    import sympy as s
    from scipy.special import ndtr
    with mp.workdps(75):
        M = mp.mpf('.3')
        limit = 2*mp.atanh(M)
        def integral(alpha):
            t = mp.sqrt(mp.mpf(16)/(9*(1+alpha)))
            def beta(z):
                x = t*mp.cosh(z/2)
                return (mp.hypot(1, x)+x)**2
            return M*mp.quad(beta, [0, limit])

        phi, h0, h1 = M*limit, integral(0), integral(1)
        tex = (ROOT/'paper2.tex').read_text()
        # Closed-form targets; ellipses in the text denote prefixes, not rounding.
        for name, value, digits, target in [
            (r'\Phi', phi, 15, '0.18571176252186702928444040943664166255045496455350377838'),
            ('H_0', h0, 15, '1.71490713525474018955976282089084795535031123958906623091'),
            ('H_1', h1, 19, '1.01938003360191441580139010844827914458522566176805773299'),
        ]:
            prefix = target[:digits+2]
            assert name + '(0.35)=' + prefix + r'\ldots' in tex, (name, prefix)
            report(f'{name}(0.35) {mp.nstr(value, 55)} absolute error',
                   float(abs(value-mp.mpf(target))), 0, 1e-56)
        report('jump/full ratio', float(h0/phi), 9.23, .005)
    m=s.symbols('m',positive=True); f=s.Rational(11,2)
    A=s.Matrix([[0,0,1,0],[0,0,0,1],[-36/m,0,-1/m,24/m],[0,-10000/m,-24/m,-1/m]])
    g=s.Matrix([0,0,f/m,0]); h=lambda z:(z*s.eye(4)-A).inv()*g
    c=(9*h(2)+16*h(2+1/m))/25; Q=g*c.T+c*g.T
    lyap=s.kronecker_product(A,s.eye(4))+s.kronecker_product(s.eye(4),A)
    T=s.cancel(-(lyap.inv()[0,:]*Q.vec())[0]); mu=s.cancel(6*s.Rational(3,5)*h(2)[0])
    assert T.subs(m,0)==s.Rational(564162863,63959428000)
    assert mu.subs(m,0)==s.Rational(165033,318650)
    assert s.cancel(f*c[2]).subs(m,0)==s.Rational(58814591,92408500)
    for mass, bound in [(0,.30823),(s.Rational(1,100000),.30825)]:
        mean=float(mu.subs(m,mass)); var=36*float(T.subs(m,mass))-mean**2
        loss=ndtr(-mean)+var/np.sqrt(8*np.pi*np.e)
        report(f'magnetic rational moments: sign loss upper bound m={mass}',loss,0,bound)
        if mass: report('finite sign loss rounding',loss,.3082493683,5e-11)
    B,z,v,w,k,F,m=s.symbols('B z v w k F m',real=True)
    rot=s.Matrix([[0,B],[-B,0]])
    a=s.symbols('a',positive=True); inv=(a*s.eye(2)-rot).inv()
    assert (inv+inv.T-2*a*s.eye(2)/(a*a+B*B)).applyfunc(s.simplify)==s.zeros(2)
    dv=F-v+B*w; dw=-k*s.tanh(z)-w-B*v
    assert s.simplify(w+(dw-B*dv)/(1+B*B)+(k*s.tanh(z)+B*F)/(1+B*B))==0
    assert s.simplify((1+B**2)/(1+B**2)**2-1/(1+B**2))==0
    report('rotation block, corrected transverse drift and diffusion',0,0,0)
    rng=np.random.default_rng(152)
    for d in (2,5,40):
        B=rng.normal(size=(d,d)); B=B-B.T; A=2*np.eye(d)-B; f=rng.normal(size=d)
        c=np.linalg.solve(A,f)
        report('magnetic centered signal adjoint',np.linalg.solve(A.T,c)@f,c@c,1e-12)
        assert (4+np.linalg.norm(B,2)**2)*(c@c)>=f@f-1e-12


def nonlinear_winners(report):
    from scipy import sparse as sp
    from scipy.sparse.linalg import spsolve
    from scipy.special import gammaln

    def force(q, y, family, nu, shape, A):
        k, B, c, w = shape
        t = k*q
        if family == "barrier":
            return k*(2*(B+y*c)*np.sin(2*t)+y*A*np.cos(t))
        a = k*w/np.sqrt(nu)
        if family == "gate":
            # sharp potential step in addition to the broad tilt
            z = np.sin(t)/a
            return k*(2*B*np.sin(2*t)+y*np.cos(t)*(A+c/a/np.cosh(z)**2))
        # Periodic polygonal approximation of the common force plus
        # a broad triangle and a narrow triangular pulse of alternating sign.
        tri = lambda z: (2/np.pi)*np.arcsin(np.sin(z))
        d = np.abs(t)
        peak = np.maximum(1-d/a, 0)-np.maximum(1-(np.pi-d)/a, 0)
        return k*(2*B*tri(2*t)+y*(A*tri(t+np.pi/2)+c/a*peak))


    def solve(family, nu, shape, tilt):
        # Degree-major ordering; replace a redundant row by total mass.
        N=221; H=21; k=shape[0]; dx=2*np.pi/(k*N); q=dx*np.arange(N)-np.pi/k
        x=np.array([1,1,-1,-1]); y=np.array([1,-1,1,-1]); weights=(1+.6*x*y)/2
        forces=np.array([force(q,i,family,nu,shape,tilt) for i in y])
        jump=nu*(np.diag(weights)@np.equal.outer(x,x)-np.eye(4))+np.eye(4)[::-1]-np.eye(4)
        def roll(i):
            return sp.csr_matrix(np.roll(np.eye(N),i,axis=1))
        grad=(8*(roll(1)-roll(-1))-roll(2)+roll(-2))/(12*dx)
        D=sp.kron(sp.eye(4),grad)
        ladder=sp.diags(np.sqrt(nu*np.arange(1,H)),-1)
        G=sp.kron(sp.eye(H),sp.kron(jump,sp.eye(N)))-sp.kron(sp.diags(nu*np.arange(H,dtype=float)),sp.eye(4*N))
        G+=sp.kron(ladder,sp.diags(forces.ravel())-D)-sp.kron(ladder.T,D)
        system=G.tolil(); system[0,:]=0; system[0,:4*N]=dx
        rhs=np.zeros(H*4*N); rhs[0]=1
        raw=spsolve(system.tocsc(),rhs)
        assert np.max(abs(G@raw))<1e-8
        p=raw.reshape(H,4,N)
        heat=dx*np.sqrt(nu)*np.sum(forces*p[1]); kinetic=dx*nu*np.sqrt(2)*p[2].sum()
        assert abs(heat-kinetic)<1e-9 and np.max(abs(p[-1]))<1e-4*np.max(p[0])
        u=np.linspace(-7,7,561)
        basis=np.polynomial.hermite_e.hermevander(u,H-1)*np.exp(-gammaln(1+np.arange(H))/2)
        joint=(basis@raw.reshape(H,-1)).reshape(len(u),4,N)
        joint*=np.exp(-u[:,None,None]**2/2)*dx*(u[1]-u[0])/np.sqrt(2*np.pi)
        assert -np.minimum(joint,0).sum()<1e-7
        loss=np.minimum(joint[:,:2].sum(axis=1),joint[:,2:].sum(axis=1)).sum()
        T=np.cos(k*q)*(.6+.3*np.sin(2*k*q))**2
        terms=forces*p[0]*T+(p[0]+np.sqrt(2)*p[2])*(grad@T)-(2+2/nu)*np.sqrt(nu)*p[1]*T
        report(f'{family} {nu} weighted weak test',dx*np.sum((y-.6*x)[:,None]*terms),0,1e-9)
        return heat,loss

    folder=ROOT
    def data(tag):
        return [json.loads(line) for line in (folder/f'check_C_{tag}.jsonl').read_text().splitlines()]
    targets={('gate',100):(1.3760,.34945),('gate',300):(1.3244,.34945),
             ('polygon',100):(1.3033,.34952),('polygon',300):(1.2278,.34952),
             ('barrier',100):(1.4713,.34945),('barrier',300):(1.4153,.34945)}
    def records(tag):
        entries = data(tag)
        groups = {tuple(key): rows for key, rows in entries}
        assert len(entries) == len(groups) and groups.keys() == targets.keys()
        return groups

    screen, refined = records('screen'), records('refined')
    for row in data('cross'):
        key=tuple(row['key']); goal=targets.pop(key)
        rows = screen[key]
        if key[0]!='barrier': assert {r['shape'][3] for r in rows}=={.65,1.,1.45}
        screened = [r for r in rows if r['status']=='screen']
        passed = [r for r in refined[key] if r['status']=='pass']
        assert [len(rows), len(screened), len(refined[key]), len(passed)] == [
            row[k] for k in ('nshape','screened','refined','passed')]
        assert all(r['coarse']['grid']==[73,8,4] for r in screened)
        for candidate in refined[key]:
            assert any(all(r[k]==candidate[k] for k in ('shape','A','coarse')) for r in screened)
            # Odd grid with at least five cells per pulse width, even for nonwinners.
            k, _, _, width = candidate['shape']
            n = max(221, int(np.ceil(10*np.pi*np.sqrt(key[1])/(k*width)))) if width else 221
            n += 1 - n % 2
            assert candidate['mid']['grid'] == [2*int(.65*n/2)+1, 14, 4]
            assert candidate['fine']['grid'] == [n, 20, 4]
        best=min(passed,key=lambda r:r['fine']['heat_work'])
        assert best['fine']==row['original'] and best['fine']['grid']==[221,20,4]
        assert row['agree'] is True
        assert (best['shape'],best['A']) == (row['shape'],row['A'])
        heat,loss=solve(*key,best['shape'],best['A'])
        assert abs(heat-best['fine']['heat_work'])<1e-9 and abs(loss-best['fine']['loss_qu'])<1e-9
        report(f'{key} best heat',heat,goal[0],.00005)
        report(f'{key} full-state loss',loss,goal[1],.000005)
        assert heat>1.0193800336 and loss<.35
        # Secondary solutions are archived comparisons, not additional solves.
        for grid, spec in [('Fourier',[137,14,0]), ('fd6',[401,22,6])]:
            o=row[grid]
            assert o['grid']==spec
            assert o['neg4']<1e-7 and o['tail']<1e-4 and o['residual']<1e-7 and abs(o['heat_work']-o['heat_kin'])<1e-7
            assert abs(heat-o['heat_work'])<.00034 and abs(loss-o['loss_qu'])<.000017
        report(f'{key} saved grid and parameter matches', 1, 1, 0)
    assert not targets


def nonlinear_bounds(report):
    from scipy.linalg import expm
    from scipy.integrate import quad
    from scipy.special import xlogy
    import sympy as s
    rng=np.random.default_rng(915)
    def kl(p,q): return np.sum(xlogy(p,p/q))
    for _ in range(250):
        # Frozen-kernel information loss, common predictor and Hellinger estimates.
        p=rng.exponential(size=(2,7)); p/=p.sum()
        K=rng.random((7,5)); K/=K.sum(1,keepdims=True)
        q=p@K; a=p/p.sum(0); c=q/q.sum(0)
        mi=lambda p:kl(p,np.outer(p.sum(1),p.sum(0)))
        joint=p[:,:,None]*K
        expected=(joint*np.log(a[:,:,None]/c[:,None,:])).sum()
        assert abs(mi(p)-mi(q)-expected)<1e-12
        hel=(np.sqrt(a[:,:,None])-np.sqrt(c[:,None,:]))**2
        assert (hel*joint.sum(0)).sum()<=expected+1e-12
        for i,j in [(0,3),(1,5)]:
            overlap=np.minimum(K[i],K[j]).sum()
            assert overlap*((np.sqrt(a[:,i])-np.sqrt(a[:,j]))**2).sum()<=2*np.sum(hel[:,[i,j]]*K[[i,j]])+1e-12
        ref=rng.random(p.shape);ref/=ref.sum()
        v=rng.uniform(-1,1,p.shape)
        diff=(v*(a-ref/ref.sum(0))).sum(0)
        assert p.sum(0)@(diff*diff)<=16*np.sum((np.sqrt(p)-np.sqrt(ref))**2)
        score=rng.normal(size=7); prior=p.sum(0); post=(prior*score)@K/q.sum(0)
        assert abs((prior*score)@(K@post)-q.sum(0)@(post**2))<1e-12
        # Pullback Fisher estimate and posterior pair averaging.
        dK=rng.normal(size=K.shape); dK-=dK.mean(1,keepdims=True)
        assert prior@((dK@post)**2)<=np.max(np.sum(dK**2/K,axis=1))*(q.sum(0)@(post**2))+1e-12
        mix=(prior[:,None]*K)/q.sum(0)
        assert ((np.sqrt(a)@mix)**2<=a@mix+1e-14).all()
    report('frozen information, overlap, Hellinger transfer and pullback Fisher',1,1,0)
    kernels=[lambda t:1-np.exp(-t),lambda t:np.exp(-t)]
    gram=np.array([[quad(lambda t:f(t)*g(t),0,1)[0] for g in kernels] for f in kernels])
    report('free overlap Gram determinant',np.linalg.det(gram),(1-np.exp(-2))/2-(1-np.exp(-1))**2,1e-14)
    assert 1/32+1/32+2/32<1/4 and 1-2/4==.5
    # Hidden eigenvalue in fast time, including world flips.
    for m in [.01,.001,.0001]:
        w=np.array([.8,.2,.2,.8]); zeta=np.array([.4,-1.6,1.6,-.4])
        rates=np.diag(w)@np.equal.outer([1,1,-1,-1],[1,1,-1,-1])-np.eye(4)+m*(np.eye(4)[::-1]-np.eye(4))
        assert np.allclose(rates.T@zeta,-(1+2*m)*zeta)
        assert np.min(np.diag(expm(rates)))>=np.exp(-.8-m)
        assert 2.**(-np.ceil(3*np.log2(1/m)))<=m**3
        assert abs(m*(m**-.5)**2-1)<1e-12
    r,j,L,m,T,R=s.symbols('r j L m T R',positive=True)
    assert s.summation(2**(-j),(j,0,s.oo))==2 and s.summation(j*2**(-j),(j,0,s.oo))==2
    assert s.simplify(r**-2*s.sqrt((r/2)**-4)-4*r**-4)==0
    assert s.simplify(r**4*s.sqrt(r**-4)/r-r)==0
    assert s.simplify(s.diff(r/s.sqrt(1+r*r),r)-(1+r*r)**s.Rational(-3,2))==0
    report('logarithmic shell contraction, RMS exponent 4, b0=r^4 and bounded velocity derivative',1,1,0)
    assert s.simplify((s.sqrt(m)*R/s.sqrt(2))**2/2-m*R**2/4)==0
    assert s.simplify(T*(R/s.sqrt(2))**2/4-T*R**2/8)==0
    assert s.simplify((L+2*m)**2/L-L-4*m-4*m*m/L)==0
    report('stopped entropy 1/4, transfer Pinsker 1/8, joint sensor and kinetic charge',1,1,0)
    # Quadratic heat Poisson test in a scalar damped spring with additive perturbation.
    from scipy.linalg import solve_continuous_lyapunov as lyap
    for k in (1,30,2500):
        mass=.03; eps=np.sqrt(mass); A=np.array([[0,1/eps],[-k/eps,-1/mass]])
        B=A.copy(); B[1,0]-=.3/eps
        cost=np.diag([0,1/mass]); P=lyap(A.T,-cost); S=lyap(B,-2*cost)
        report('Poisson heat transfer',np.trace(cost@S)-1/mass,2*np.trace(P@(B-A)@S),1e-10)


def table_paths(report):
    from histories import paths
    tex=(ROOT/'paper2.tex').read_text()
    labels=re.findall(r'\\label\{([^}]+)\}',tex)
    refs=re.findall(r'\\(?:eq)?ref\{([^}]+)\}',tex)
    assert len(labels)==len(set(labels)) and set(refs)<=set(labels)
    assert tex.count(r'\begin{theorem}')==4 and tex.count(r'\begin{removal}')==1
    assert r'\appendix' not in tex and r'app:audit' not in tex
    for family in 'ADEF':
        table=[line for line in tex.splitlines() if line.startswith(family+' & ')]
        assert len(table)==3
        for level,row in enumerate(table,2):
            cells=[s.strip() for s in row.rstrip('\\').split('&')]
            a,spread,one,avg,se,burn,correction=paths(family,level)
            tag=f'{family} nu={10**level}'
            assert int(cells[1])==a['mu'].shape[1]//2 and cells[2]=='$10^{%d}$'%level
            e=int(np.floor(np.log10(spread)))
            assert cells[3]==(r'$%.1f\times10^{%d}$'%(spread/10**e,e) if e else '1.0')
            for key in ('heat_kin','heat_work','rhs31'):
                report(tag+' '+key,a[key],float(cells[4]),.00005)
            report(tag+' rotation and balance',max(a['errors']),0,1.e-8)
            ratio,trace,score,op=one
            for i,(value,digits) in enumerate([(trace,4),(score,3),(op,3),(ratio,4)],5):
                assert cells[i]==f'{value:.{digits}f}',(tag,i,cells[i],value)
            assert len(cells)==10 and cells[9]==r'$%.3f\pm%.3f$'%(avg,se)
            print(f'{tag}: trace {trace:.7g}, sampled maxima {score:.7g}, {op:.7g}, '
                  f'R4 {ratio:.7g}, integrated {ratio+correction:.7g}, mean {avg:.7g} SE {se:.7g}')
            report(tag+' paired burn difference',burn,0,1.e-6)
            if family=='F' and level==4:
                report('F integrated seed 1',ratio+correction,1.0247,.00005)
                report('F kinetic score',a['gauss_kin'],1.5310584441,1.e-8)
                report('F switching',a['gauss_switch'],5.8557044891,1.e-8)


def switched_census(report):
    from designs import census, history_design
    from balanced import heats
    rows=census()
    assert len(rows)==171 and min(abs(a['abscissa']) for _,a in rows)>1.e-4
    assert sum(a['frozen']>=0 for _,a in rows)==0
    valid=[a for _,a in rows if a['abscissa']<0]
    report('stable',len(valid),62,0)
    report('unstable',sum(a['abscissa']>0 for _,a in rows),109,0)
    assert all(a['heat_kin']>0 and a['gauss_switch']>=0 for a in valid)
    for i,name in enumerate(('work','identity (12)','rotation')):
        report('worst scaled stress '+name,max(a['errors'][i] for a in valid),0,[1.e-11,1.e-11,1.e-8][i])
    high=[a for tag,a in rows if 'ratio' in tag and a['abscissa']<0]
    assert len(high)==8
    report('minimum high-ratio heat',min(a['heat_kin'] for a in high),1620.997,.0005)
    report('minimum high-ratio switching',min(a['gauss_switch'] for a in high),541.960,.0005)
    h=heats(np.array([[-.1]]),np.array([[4.]]),np.ones(1),-np.ones(1),.01,100.)
    assert h['frozen']>0
    report('unstable frozen: switched abscissa',h['abscissa'],-.02182201869,1.e-10)
    report('unstable frozen: heat',h['heat_kin'],2.22621147,5.e-9)
    for family,target in [('B',[111.5086485,1231.5264165,12771.1833684]),
                          ('C',[3375.4374495,261806.0872427,24195475.02012])]:
        for nu,want in zip([100,1000,10000],target):
            a=history_design(family,nu)[2]
            report(f'auxiliary {family} nu={nu}',a['heat_kin'],want,1.e-9*want)


def proposal_replay(report):
    """Replay the seed-1 start screen only, without optimizing or writing files."""
    from balanced import moments
    from proxy import design, proxy

    def admissible(x, d):
        if np.max(abs(x)) > 100:
            return False
        trial = design(x, d)
        sv = np.linalg.svd(np.array(trial[:2]), compute_uv=False)
        if sv.max() > 1e8 or sv.min() < 1e-3:
            return False
        try:
            a = moments(trial, trial=True)
            heat = a['heat_work']
            return (heat > 0 and abs(heat-a['heat_kin']) < 1e-7*max(1, heat)
                    and np.isfinite(heat + 300*max(0, proxy(a)-.35)))
        except np.linalg.LinAlgError:
            return False

    for d in (2, 3, 5):
        rng = np.random.default_rng(1)
        accepted = {}
        for start in range(20):
            for attempt in range(31):
                lk = rng.uniform(0, np.log(1e6), d)
                lr = np.log(10**rng.uniform(4, 6))*rng.choice([-1, 1], d)*(rng.random(d) < .5)
                sd = .3 if attempt else .5
                x = np.r_[lk, rng.normal(0, sd, d*(d-1)), lk+lr,
                          rng.normal(0, sd, d*(d-1)), rng.normal(0, 2, 2*d)]
                if admissible(x, d):
                    accepted[start] = attempt
                    break
        saved = json.loads((ROOT/f'proxy_{d}.json').read_text())
        assert len(saved) == len(accepted)
        assert accepted == {row['start']: row['attempt'] for row in saved}
        exhausted = sorted(set(range(20)) - accepted.keys())
        assert exhausted == ([6, 15] if d == 5 else [])
        report(f'proposal replay d={d}: first admissible indices; exhausted {exhausted}',
               len(accepted), 18 if d == 5 else 20, 0)


def searches_and_plots(report):
    from proxy import endpoints
    from figure_data import plot_data
    for d,n,count,heat in [(2,20,20,1.7606),(3,20,20,1.7648),(5,18,17,4.2248)]:
        rows=endpoints(d)
        short=[r for r in rows if r[1]<=.3501]
        assert len(rows)==n and len(short)==count
        print(f'd={d}: {count}/{n} pass proxy, best (heat, proxy, switching, start):',*short[0])
        report(f'proxy endpoint minimum d={d}',short[0][0],heat,.00005)
    p=plot_data()
    # Independent fixed-node quadrature over the complete plotted meshes.
    nodes,w=np.polynomial.legendre.leggauss(40)
    l=np.log(.65/.35)
    def curve(a,B):
        C=(.64/.36)*(1+a)/((1+a)**2+B**2)
        x=np.sqrt(np.atleast_1d(C)[:,None])*np.cosh((nodes+1)*l/4)
        return .15*l*((np.hypot(1,x)+x)**2 @ w)
    assert np.array_equal(p['dots'],[1,5,24,100])
    assert np.array_equal(p['caps'],np.logspace(-2,3,200))
    assert np.array_equal(p['alpha'],np.logspace(-2,2,161))
    for k,y in [('H',curve(p['alpha'],0)),('H0',curve(0,0)),('Phi',.3*l),
                ('L',.3*l+.18/(10+7*np.sqrt(p['alpha']))),('curve',curve(1,p['caps'])),
                ('zero',curve(1,0)),('values',curve(1,p['dots'])),
                ('example',.63977667051193),('limit',58814591/92408500)]:
        report('plot data '+k,np.max(abs(p[k]-y)),0,1.e-12)
    report('plot proxy marker',p['proxy'],1.7606,.00005)


def uniform_estimates(report):
    # Large-dimensional diagonal spectra, independently rotated and rescaled.
    # The two relative errors are controlled by the SAME symmetrized KL.
    rng=np.random.default_rng(1105)
    for d in (1,11,100,512):
        O=np.linalg.qr(rng.normal(size=(d,d)))[0]
        for h in (1.,.1,.001):
            z=rng.uniform(-1,1,d)*h/np.sqrt(d)
            eig=np.exp(z)
            rel=(O*eig)@O.T
            inverse=np.linalg.inv(rel)
            twice_sum=np.sum(np.expm1(z)-z+np.expm1(-z)+z)
            trace=np.trace(rel+inverse-2*np.eye(d))
            assert abs(trace-twice_sum)<1e-10
            for mat in (rel,inverse):
                assert np.linalg.norm(mat-np.eye(d))**2<=np.e*twice_sum+1e-12
            # Conditional u=v+Jz+xi, z whitened and xi covariance rel.
            v=rng.normal(size=d)*h/np.sqrt(d); J=rng.normal(size=(d,d))*h/d
            P=rel+J@J.T; U=P+np.outer(v,v)
            R2=v@v+np.sum(J*J)+twice_sum
            assert abs(R2-np.trace(U+inverse-2*np.eye(d)))<1e-10
            assert np.linalg.eigvalsh(U)[-1]<=(1+np.sqrt(R2))**2+1e-12
            assert np.linalg.norm(P-np.eye(d))<=np.sqrt(np.e*R2)+R2+1e-12
        report(f'KL, two Frobenius bounds, regression, velocity second moment d={d}',1,1,0)

    # Frozen unit-variance OU with nonstationary reference N(a,1) and
    # N(t,1) evolving under drift -u. Compute the signed source integral
    # directly, including its sign, not by using the KL derivative.
    from numpy.polynomial.hermite_e import hermegauss
    u,w=hermegauss(80); w/=np.sqrt(2*np.pi)
    for a in (-.9,.17,.6):
        for tau in (0,.25,1):
            t=a*np.exp(-tau); y=a+u
            ratio=np.exp((t-a)*y+(a*a-t*t)/2)
            source=-a*u
            lhs=-(t-a)*t+(t-a)**2
            report(f'frozen KL derivative + Fisher a={a}, tau={tau}',lhs,w@((ratio-1)*source),1e-13)

    # The logarithmic mean J, cutoff test constants, and smoothed sensor cost.
    b=.6; rho=1-b*b
    p=np.linspace(-.9999999,.9999999,10001); delta=p-b
    J=delta/(np.arctanh(p)-np.arctanh(b))
    assert np.min(J)>0 and np.max(J)<=1
    report('logarithmic mean Lipschitz quotient at the two channel means',np.max(abs((J-rho)/delta)),0,2)
    for r in (2.,4.,8.,16.):
        # C-infinity bump with compact support; angular factors are trivial in d=1.
        g=1-(u/r)**2; g1=np.where(g>0,g,1.)
        bump=np.where(g>0,np.exp(1-1/g1),0.)
        v=u*bump; dv=bump*(1-2*(u/r)**2/g1**2)
        v/=w@dv; dv/=w@dv
        assert abs(w@dv-1)<1e-12
        err=max(abs(w@(dv*dv)-1),abs(w@(v*v)-1))
        if r==16: report('compact odd test c_v and e_v near one',err,0,.001)
    for m in (.01,.0001,1e-6):
        # A shrinking shell on a circle: an O(m) set need not have an O(m) collar.
        flight=np.sqrt(m); r=.2; j=10; radii=2.**(-np.arange(1,j+1))
        heights=rng.uniform(0,1,1000); K=rng.normal(size=1000)/flight
        shells=(radii[:,None]<heights)&(heights<2*radii[:,None])
        assert np.all(shells.sum(0)<=1) and m*np.sum(shells*K**2)<=m*(K@K)+1e-10
        q=np.arange(2000)*m/2000; R=q+flight*rng.uniform(-1,1,len(q))
        q2=R+flight*rng.uniform(-1,1,len(q))
        assert np.max(np.maximum(-q2,q2-m))<=2*flight
        assert m+4*flight>m and abs(m*(1/flight)**2-1)<1e-12
        # Localized velocity bound for a shifted Gaussian on each fiber.
        shift=rng.normal(size=1000); l=np.maximum(K,0)
        assert l@(1+shift**2)<=2*l.sum()+l.max()*(shift@shift)
    report('localized second moment, shell sum, two-flight localization and rare distortion',1,1,0)

    for line in (ROOT/'check_C_screen.jsonl').read_text().splitlines():
        (family,nu),rows=json.loads(line)
        if family in ('polygon','gate'):
            assert {row['shape'][3] for row in rows}=={.65,1.,1.45}
    report('nonlinear widths in bundled screen',1,1,0)


def run_checks(report):
    """Keep reporting other independent suites after a failed assertion."""
    if not __debug__:
        report('assertions enabled (remove -O)', 0, 1, 0)
        return
    for test in (
        symbolic_certificate,
        endpoints,
        root_forms,
        recovery,
        normal_form,
        path_estimates,
        history_split,
        parity_controls,
        nonlinear_algebra,
        uncapped,
        reference_counterexamples,
        high_precision_and_field,
        nonlinear_winners,
        nonlinear_bounds,
        switched_census,
        table_paths,
        proposal_replay,
        searches_and_plots,
        uniform_estimates,
    ):
        try:
            test(report)
        except Exception:
            traceback.print_exc()
            report(test.__name__, 0, 1, 0)
        else:
            report(test.__name__+' suite', 1, 1, 0)
