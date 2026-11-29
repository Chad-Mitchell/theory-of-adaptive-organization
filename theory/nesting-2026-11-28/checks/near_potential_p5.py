"""Near-potential bound (Candogan, Ozdaglar & Parrilo 2013, GEB 82:66-90, Thm 4.1 and Cor 4.2; Thm 5.1 and Cor 5.2 in arXiv:1107.4386v1) at the P5 case of C1.

Added 29 Nov 2026 after the independent read of NESTING.md; not a locked prediction. The author locked a prediction
before computing (bound covers P5, bound vacuous) in a box scratch file that is not in this repo, so this is
INFO (self-check; prediction locked in box scratch, not committed) for one case. Model: nest_checks.two_level, seed 1105, gamma 3, member strengths x3,
clocks (1,1,1) against (1,20,20), as in NESTING.md:108. Utilities u_a = -beta_a J_a, tau = 1. delta* is the maximum
pairwise difference (COP Def 2.3) to the nearest exact potential game, by linear programming. Route B applies COP
Thm 4.1 to this file's Metropolis chain with alpha = e^delta (min(1, e^x) is 1-Lipschitz in log). Route A is COP
Cor 4.2 for logit dynamics with player-selection probabilities proportional to the clocks, alpha = e^(2 delta).
The per-state bounds of each clock setting around the Gibbs distribution nu are combined into a TV bound
B = 1/2 sum_p min(U_p - L_p, 2(A-1)/(A+1)), A = alpha^(h-1). Run: nice -n 19, thread variables 1.
The last line scores the scratch predictions: L1 bound covers the observed TV, L2 bound vacuous (B >= 0.9), and
L3 delta* in [0.3, 5]; L3 is a miss of that scratch prediction (delta* = 6.50).
"""
import os,sys
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np, itertools
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nest_lib as L
from nest_checks import two_level
rng=np.random.default_rng(1105); gamma=3.0
Phi,FT,Js,om=two_level(rng,scale=1.0)
matched=[gamma/o for o in om]; mism=[matched[0],3*matched[1],3*matched[2]]
mu={r:L.stationary(L.build_chain(Js,mism,[1.0,r,r])[0]) for r in (1.0,20.0)}
obs=L.tv(mu[1.0],mu[20.0]); print("observed TV (reproduced)",obs)
shape=Js[0].shape; N=int(np.prod(shape)); flat=np.arange(N).reshape(shape)
U=[-mism[a]*Js[a] for a in range(3)]   # utilities, tau=1
# LP: variables phi (N), t ; minimize t s.t. |(u_a(q)-u_a(p))-(phi_q-phi_p)|<=t for all unilateral pairs
rows=[];rhs=[]
pairs=[]
for a in range(3):
    for idx in itertools.product(*[range(s) for s in shape]):
        for t2 in range(shape[a]):
            if t2==idx[a]: continue
            q=list(idx); q[a]=t2; q=tuple(q)
            pairs.append((a,flat[idx],flat[q],U[a][q]-U[a][idx]))
for a,p,q,du in pairs:
    r=np.zeros(N+1); r[q]=-1; r[p]=1; r[-1]=-1; rows.append(r); rhs.append(-du)   # du-(phq-php)<=t
    r=np.zeros(N+1); r[q]=1; r[p]=-1; r[-1]=-1; rows.append(r); rhs.append(du)
c=np.zeros(N+1); c[-1]=1
bounds=[(None,None)]*N+[(0,None)]; bounds[0]=(0,0)
res=linprog(c,A_ub=np.array(rows),b_ub=np.array(rhs),bounds=bounds,method='highs')
phi=res.x[:N]; delta=res.x[-1]
chk=max(abs(du-(phi[q]-phi[p])) for a,p,q,du in pairs)
print("delta* (MPD to nearest exact potential game)",delta,"check",chk)
h=N
nu=np.exp(phi-phi.max()); nu/=nu.sum()
def bound(alpha):
    A=alpha**(h-1)
    Up=A*nu/(A*nu+(1-nu)/A); Lp=(nu/A)/(nu/A+A*(1-nu))
    pw=2*(A-1)/(A+1)
    return 0.5*np.minimum(Up-Lp,pw).sum(), A
BB,AB=bound(np.exp(delta)); BA,AA=bound(np.exp(2*delta))
print(f"Route B (Metropolis, Thm 4.1, alpha=e^delta): A=alpha^(h-1)={AB:.3e}  bound B={BB:.4f}")
# sanity: Route B premise holds on the actual chains
for r in (1.0,20.0):
    Q1,_=L.build_chain(Js,mism,[1,r,r])
    Uh=[phi.reshape(shape)]*3
    Qh,_=L.build_chain([-x for x in Uh],[1,1,1],[1,r,r])
    off=(Q1>0)&(~np.eye(N,dtype=bool))
    lr=np.abs(np.log(Q1[off]/Qh[off])).max()
    print(f"  clocks r={r}: max |log rate ratio| G' vs G-hat = {lr:.6f} (<= delta {delta:.6f}: {lr<=delta+1e-9});"
          f" TV(mu_r, nu)={L.tv(mu[r],nu):.4f}")
# Route A: COP logit dynamics on the same game, selection prob prop. to clocks
def logit_P(Ugame,clocks):
    a_=np.array(clocks,float); a_/=a_.sum(); P=np.zeros((N,N))
    for a in range(3):
        for idx in itertools.product(*[range(s) for s in shape]):
            vals=[]; qs=[]
            for t2 in range(shape[a]):
                q=list(idx); q[a]=t2; q=tuple(q); qs.append(flat[q]); vals.append(Ugame[a][q])
            w=np.exp(np.array(vals)-max(vals)); w/=w.sum()
            for qq,ww in zip(qs,w): P[flat[idx],qq]+=a_[a]*ww
    return P
def stat_P(P):
    A=np.vstack([(P.T-np.eye(N)),np.ones(N)]); b=np.zeros(N+1); b[-1]=1
    return np.linalg.lstsq(A,b,rcond=None)[0]
muA={r:stat_P(logit_P(U,[1,r,r])) for r in (1.0,20.0)}
obsA=L.tv(muA[1.0],muA[20.0])
print(f"Route A (COP logit, Cor 4.2, alpha=e^(2delta)): A={AA:.3e} bound={BA:.4f}; observed logit TV={obsA:.4f};"
      f" TV(muA_1,nu)={L.tv(muA[1.0],nu):.4f} TV(muA_20,nu)={L.tv(muA[20.0],nu):.4f}")
# what delta would make the bound informative here
for target in (0.5,obs):
    lo,hi=0.0,delta
    for _ in range(80):
        m=(lo+hi)/2
        if bound(np.exp(m))[0]>target: hi=m
        else: lo=m
    print(f"  Route B: delta needed for B<={target:.4f}: {lo:.5f}  (delta*(h-1) = {lo*(h-1):.4f})")
print("L1 covers B:",BB>=obs," A:",BA>=obsA,"| L2 vacuous(>=0.9) B:",BB>=0.9," A:",BA>=0.9,
      "| informative(<=0.5) B:",BB<=0.5," A:",BA<=0.5,"| L3 delta in [0.3,5]:",0.3<=delta<=5)
