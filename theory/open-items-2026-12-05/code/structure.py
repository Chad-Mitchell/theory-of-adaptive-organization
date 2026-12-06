"""Finite witnesses and exhaustive Bellman/row checks; no preregistered tests."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod
bits=(0,1); X=list(product(bits,repeat=2))
# A correlated joint innovation: equal uniforms, but each marginal is local.
def nxt(s,a,k): return int(k<(1+(2*s if a==0 else 0)))
def fee(i,s,a): return Q(a*(1+i),4)+s
V={x:Q(2*x[0]+x[1]) for x in X}; v=[{s:Q((2-i)*s) for s in bits} for i in bits]
for t in range(3):
    V={x:min(sum(fee(i,x[i],a[i]) for i in bits)+sum(V[tuple(nxt(x[i],a[i],k) for i in bits)] for k in range(4))/4 for a in X) for x in X}
    v=[{s:min(fee(i,s,a)+sum(v[i][nxt(s,a,k)] for k in range(4))/4 for a in bits) for s in bits} for i in bits]
    assert all(V[x]==sum(v[i][x[i]] for i in bits) for x in X)
print('central vs separate, 3 stages:',{x:str(V[x]) for x in X})

def risk(law,read,task):
    groups={}
    for x in law:
        k=tuple(x[i] for i in read); y=task(x); g=groups.setdefault(k,[0,0]); g[y]+=1
    return Q(sum(min(g) for g in groups.values()),len(law))
menus=[(),(0,),(1,),(0,1)]
def cost(law,r):return len(r)+4*sum(risk(law,r,lambda x:x[i]) for i in bits)
assert [cost(X,r) for r in menus]==[4,3,3,2]
assert Q(3,2)<cost(X,(0,1)); corr=[(0,0),(1,1)]
assert min(cost(corr,r) for r in menus)==1
isolated=sum(min(Q(len(r))+4*risk(corr,r,lambda x:x[i]) for r in [(),(i,)]) for i in bits);assert isolated==2
par=[Q(len(r),8)+risk(X,r,lambda x:x[0]^x[1]) for r in menus]
assert par==[Q(1,2),Q(5,8),Q(5,8),Q(1,4)]
rows=lambda f:{tuple(f(x,z) for z in bits) for x in X}
assert len(rows(lambda x,z:x[0]^x[1]^z))==2 and len(rows(lambda x,z:x[z]))==4
# Verify exact tree row counts by checking all deterministic binary encoders.
for f,K in [(lambda x,z:x[0]^x[1]^z,2),(lambda x,z:x[z],4)]:
    for k in range(1,5):
        ok=any(all(code[i]!=code[j] or all(f(X[i],z)==f(X[j],z) for z in bits) for i,j in combinations(range(4),2)) for code in product(range(k),repeat=4))
        assert ok==(k>=K)
print('independent: 4,3,2 vs shared 3/2; common source: 1 vs 2; parity bills:',*[str(n) for n in par],'; row counts 2,4')
sets=[frozenset(c) for k in range(4) for c in combinations('ABC',k)]
def F(S):return 8 if set('BC')<=S else 5 if 'A' in S else 0
def opts(h):return [S for S in sets if F(S)-h*len(S)==max(F(T)-h*len(T) for T in sets)]
assert opts(4)==[frozenset('A')] and opts(2)==[frozenset('BC')]
assert -F(frozenset('A'))-F(frozenset('BC')) < -F(frozenset('ABC'))-F(frozenset())
risk_cost=[(1-Q(3,4)**(2-k),k) for k in range(3)];assert risk_cost[0][0]==Q(7,16) and min(k for r,k in risk_cost if r<=Q(1,3))==1
eta=Q(1,7);assert (1+eta)-(1-eta)==2*eta
errors=[Q(1,10),Q(1,5)];lost=sum(prod(1-x for x in errors[:i])*d for i,d in enumerate(errors));assert lost==1-prod(1-x for x in errors)
print('layer switch A -> BC; unsafe pair 7/16; optimal safe installs 1; tie regret',2*eta,'; marked TV',lost)

# Joint choice of topology and separator widths for a two-output task.
from functools import cache
ids=tuple(range(4))
@cache
def width(D):
    E=tuple(i for i in ids if i not in D); rows=set()
    for u in product(bits,repeat=len(D)):
        row=[]
        for v in product(bits,repeat=len(E)):
            x=dict(zip(D+E,u+v)); row.append((x[0]^x[1],x[2]^x[3]))
        rows.add(tuple(row))
    return (len(rows)-1).bit_length()
def splits(D):
    for k in range(1,len(D)):
        for A in combinations(D,k):
            if D[0] in A: yield A,tuple(i for i in D if i not in A)
@cache
def best(D):
    if len(D)==1:return 0
    return min(best(A)+best(B)+width(A)+width(B) for A,B in splits(D))
def trees(D):
    if len(D)==1:yield (D,0);return
    for A,B in splits(D):
        for ta,ca in trees(A):
            for tb,cb in trees(B):yield ((ta,tb),ca+cb+width(A)+width(B))
alltrees=list(trees(ids)); winners=[tree for tree,c in alltrees if c==best(ids)]
assert len(alltrees)==15 and best(ids)==min(c for _,c in alltrees)==6
assert winners==[(((0,),(1,)),((2,),(3,)))]
cross=(((0,),(2,)),((1,),(3,)));assert dict(alltrees)[cross]==8
print('binary topologies:',len(alltrees),'unique cheapest pairing 01/23:',best(ids),'cross pairing 02/13:',dict(alltrees)[cross])

# Arbitrarily rare request: one bit for exactness, small change in mean loss.
eps=Q(1,1000); rare_rows={(0,x) for x in bits}; only_null={(0,) for x in bits}
blind_error=sum(Q(1,2)*eps for x in bits if x==1)
assert (len(rare_rows),len(only_null),blind_error)==(2,1,Q(1,2000))
print('rare query: positive/zero query widths 1/0; blind error',blind_error)
