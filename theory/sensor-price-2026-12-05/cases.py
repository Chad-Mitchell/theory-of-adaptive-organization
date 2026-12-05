# Benchmark cases (r=1). Each returns dict(H=[...per action or single], w, xof, K).
import numpy as np
from math import comb
W2=np.array([[-1.,1.],[1.,-1.]])
def bsc(e): return dict(H=[W2],w=np.array([[1-e,e],[e,1-e]]),xof=[0,1],K=2)
def bac(e0,e1):   # Y = X xor N, P(N=1|x)=e_x
    return dict(H=[W2],w=np.array([[1-e0,e0],[e1,1-e1]]),xof=[0,1],K=2)
def binom(k,p0,p1):
    w=np.array([[comb(k-1,j)*p**j*(1-p)**(k-1-j) for j in range(k)] for p in (p0,p1)]); return dict(H=[W2],w=w,xof=[0,1],K=2)
def steer(e,kap):  # action a: world flips toward a at 1+kap, away at 1-kap
    H=[]
    for a in (0,1):
        h=np.zeros((2,2)); h[1-a,a]=1+kap; h[a,1-a]=1-kap; np.fill_diagonal(h,-h.sum(1)); H.append(h)
    return dict(H=H,w=np.array([[1-e,e],[e,1-e]]),xof=[0,1],K=2)
def three(e):
    h=np.ones((3,3))-np.eye(3); np.fill_diagonal(h,-2); w=np.full((3,3),e/2); np.fill_diagonal(w,1-e); return dict(H=[h],w=w,xof=[0,1,2],K=3)
def count(k,l0,l1):  # finite-rate counter on Z_k, contexts c=(x,y), x flips at rate 1 (y unchanged)
    C=2*k; h=np.zeros((C,C)); xof=[]; w=np.zeros((C,k))
    for x in (0,1):
        for y in range(k):
            c=x*k+y; xof.append(x); w[c,y]=1
            h[c,(1-x)*k+y]+=1; h[c,x*k+(y+1)%k]+=(l0,l1)[x]
    np.fill_diagonal(h,-h.sum(1)); return dict(H=[h],w=w,xof=xof,K=2)
def rho2(w):  # chi-square / maximal-correlation^2 for fair binary X and fast channel rows w[0],w[1]
    w=np.asarray(w,float); pb=(w[0]+w[1])/2; return float((((w[1]-w[0])**2)/(4*pb)).sum())
CASES={'bsc2':(bsc(.2),.35),'bsc3':(bsc(.3),.35),'bac13':(bac(.1,.3),.35),'bac0535':(bac(.05,.35),.35),
       'bin3':(binom(3,.3,.7),.35),'steer-':(steer(.2,-.5),.35),'steer+':(steer(.2,.5),.2),'three':(three(.2),.5),'count':(count(3,5.,15.),.35)}
