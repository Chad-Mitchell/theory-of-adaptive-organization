"""Deterministic model checks, unrelated to the two proposed tests."""
from fractions import Fraction as F
from math import exp, sqrt, pi
from itertools import product
# f(u)=u²/2, B(u)=exp(-2u); on [-1,1] with Gaussian team on R
# Gibbs marginal differs by factor a(u)=exp(u); integrate midpoints.
for gamma in (32,128,512,2048):
    n=4096
    u=[-1+(2*j+1)/n for j in range(n)]
    p=[exp(-gamma*t*t/2) for t in u]; q=[v*exp(t) for v,t in zip(p,u)]
    sp,sq=sum(p),sum(q); tv=sum(abs(a/sp-b/sq) for a,b in zip(p,q))/2
    c=sqrt(gamma)*tv;print(f'gamma={gamma} TV={tv:.8f} scaled={c:.7f}')
    assert abs(c-1/sqrt(2*pi))<.002
m=[F(1),F(1,2)]; tv=sum(abs(a/sum(m)-F(1,2)) for a in m)/2
assert tv==F(1,6); print('two equal wells, TV=',tv)
# Asynchronous opposing preferences: site 0 likes matching, site 1 mismatching.
X=list(product((0,1),repeat=2))
def kernel(clock,bias):
    out=[]
    for x in X:
        row=[F(0)]*4
        for i,k in enumerate([clock,1-clock]):
            target=x[1] if i==0 else 1-x[0]
            for v in (0,1):
                y=list(x);y[i]=v
                row[X.index(tuple(y))]+=k*(bias if v==target else 1-bias)
        out.append(row)
    return out
P,Q=kernel(F(1,3),F(3,4)),kernel(F(2,3),F(4,5))
product_rows=[[sum(P[i][k]*Q[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
a=(F(1,3)*F(1,5))**2
assert min(row[0] for row in product_rows)>=a
contraction=max(sum(abs(u-v) for u,v in zip(r,s))/2 for r in product_rows for s in product_rows)
assert contraction<=1-a
print('two-update TV coefficient',contraction,'upper bound',1-a)
