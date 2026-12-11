#!/usr/bin/env python3
"""Ace's independent brute force of the MG partition claims (10 Dec 2026), kept as run: 300 random instances,
n = 3..6, seed 1. Prints the violation counts {sub, struct, core}; all zero when it passes. The gate runs the
tidier partition_checks.py in this folder, which repeats these checks with a different seed."""
import itertools, random, math
import numpy as np
from scipy.optimize import linprog
def parts(s):
    s=list(s)
    if not s: yield []; return
    f=s[0]
    for p in parts(s[1:]):
        for i in range(len(p)):
            yield p[:i]+[[f]+p[i]]+p[i+1:]
        yield [[f]]+p
def run(trials=300,seed=1):
    R=random.Random(seed); bad={'sub':0,'struct':0,'core':0}
    for t in range(trials):
        n=R.randint(3,6); w=[R.choice([R.uniform(1e-4,1),R.uniform(0,10),R.expovariate(1)]) for _ in range(n)]
        k=1; d=R.uniform(0,0.6)
        c=lambda S: k*math.sqrt(w[S[0]]) if len(S)==1 else k*math.sqrt(sum(w[i] for i in S))+d*len(S)
        N=range(n); subs=[S for r in range(1,n+1) for S in itertools.combinations(N,r)]
        cost={S:c(S) for S in subs}
        v={}
        for S in subs: v[S]=min(sum(cost[tuple(sorted(B))] for B in p) for p in parts(S))
        v[()]=0
        # submodularity of v
        for S in subs:
            for T in subs:
                U=tuple(sorted(set(S)|set(T))); I=tuple(sorted(set(S)&set(T)))
                if v[S]+v[T] < v[U]+v[I]-1e-9: bad['sub']+=1; break
        allp=list(parts(N)); pc=[sum(cost[tuple(sorted(B))] for B in p) for p in allp]
        best=min(pc)
        # structure: cheapest value equals best of top-m clubs or singletons
        order=sorted(N,key=lambda i:-w[i]); cand=[sum(cost[(i,)] for i in N)]
        for m in range(2,n+1):
            club=tuple(sorted(order[:m])); cand.append(cost[club]+sum(cost[(i,)] for i in N if i not in club))
        if abs(min(cand)-best)>1e-9: bad['struct']+=1
        # core-supportability of each partition
        A=[[1.0 if i in S else 0.0 for i in N] for S in subs]; b=[cost[S] for S in subs]
        for p,val in zip(allp,pc):
            Aeq=[[1.0 if i in B else 0.0 for i in N] for B in p]; beq=[cost[tuple(sorted(B))] for B in p]
            r=linprog(np.zeros(n),A_ub=A,b_ub=b,A_eq=Aeq,b_eq=beq,bounds=[(None,None)]*n,method='highs')
            ok=r.status==0; cheapest=val<=best+1e-9
            if ok!=cheapest: bad['core']+=1
    return bad
print(run())
