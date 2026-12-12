"""Checks for CROSS_SCALE_ANTIFRAGILITY.md: exact enumerations of the vacancy model (factor-of-two bound,
heterogeneous exposures, pairwise-independent counterexample), the lottery formula against a grid LP, and the
priced three-level example. Run from anywhere: python3 layers_checks.py"""
from fractions import Fraction as F
from itertools import product
from math import exp, log
from scipy.optimize import brentq, linprog
import numpy as np
import sympy as sy

def f(n,p):
    return 1-2*(1-p)**n+(1-2*p)**n

def dp(n,p):
    return 2*n*((1-p)**(n-1)-(1-2*p)**(n-1))

for n in range(2,7):
    for p in [F(1,10),F(1,3),F(1,2)]:
        for rho in [F(0),F(2,5),F(1)]:
            hit = risk = deaths = corr = 0
            prob = {1:p, -1:p, 0:1-2*p}
            for x in product(prob, repeat=n):
                m = 1-rho
                for z in x:
                    m *= prob[z]
                if len(set(x))==1:
                    m += rho*prob[x[0]]
                hit += m*(1 in x and -1 in x)
                risk += m*(x.count(-1)==n)
                deaths += m*x.count(-1)
                corr += m*x[0]*x[1]
            assert (risk,hit,deaths,corr)==(rho*p+(1-rho)*p**n,(1-rho)*f(n,p),n*p,2*p*rho)
            assert hit <= (1-rho)*n*p/2
            if rho==0:
                assert (hit==n*p/2)==(n in (2,3) and p==F(1,2))
                if p==F(1,2) and n==2:
                    print("iid pair: mixed, risk, deaths", hit, risk, deaths)
print("opposed pair: mixed, risk, deaths",1,0,1)

# In the heterogeneous iid-sign model, the convex hull of exposure vertices
# bounds all policies. Test that a pure vector attains the cap LP.
for n in range(3,11):
    for price in (F(1,1000),F(1,8),F(1,4),F(1,2),F(2,3)):
        v = [0]+[1-F(1,2**(m-1))-price*m/2 for m in range(1,n+1)]
        for u in (F(0),F(1,3),F(1)):
            prob = u/2**n
            lower = max(v[:-1])
            if v[-1]>lower:
                assert lower==v[-2]>0
                ps = [F(1,2)]*(n-1)+[u/2]
            else:
                m = v.index(lower)
                ps = [F(1,2)]*m+[F(0)]*(n-m)
            none_pos = none_active = risk = F(1)
            for pi in ps:
                none_pos *= 1-pi
                none_active *= 1-2*pi
                risk *= pi
            value = 1-2*none_pos+none_active-price*sum(ps)
            assert risk<=prob and value==lower+u*max(0,v[-1]-lower)
print("heterogeneous vertex interpolation passed")

# Pairwise independence with different three-way interactions.
for residue in [0,1]:
    rows = [x for x in product((-1,0,1),repeat=3) if sum(x)%3==residue]
    for i in range(3):
        assert len({(x[i],x[i-1]) for x in rows})==len(rows)==9
    mixed = F(sum(1 in x and -1 in x for x in rows),len(rows))
    ruin = F(rows.count((-1,)*3),len(rows))
    print("residue",residue,"mixed",mixed,"risk",ruin,"saving (k=1/2,A=1)",mixed-F(1,2))

q0 = brentq(lambda q: exp(q)-1-2*q,1,2)
print("large-n critical load, return per unit cost coefficient, reciprocal",
      q0,(1-exp(-q0))**2/q0,q0/(1-exp(-q0))**2)

# Nontrivial cap: supporting-line construction vs. separate grid LP.
n,k,A,rho = 6,0.24,1.,0.04
R = lambda p: rho*p+(1-rho)*p**n
Rp = lambda p: rho+(1-rho)*n*p**(n-1)
G = lambda p: A*f(n,p)-n*k*p
Gp = lambda p: A*dp(n,p)-n*k
u = 2**(1/(n-2))
infl = (u-1)/(2*u-1)
b = brentq(Gp,infl,.5)
a = brentq(lambda p: Gp(p)*R(p)-G(p)*Rp(p),.001,b)
on = brentq(G,.0001,b)
print("activation, inflection, tangent, peak",on,infl,a,b,"R(a), R(b)",R(a),R(b))
grid = np.linspace(0,.5,5001)
for cap in [R(on)/2, (R(a)+R(b))/2,2*R(b)]:
    cutoff = min(.5,brentq(lambda p:R(p)-cap,0,1))
    pure = max(0,G(min(cutoff,b)))
    mixed = cap*G(a)/R(a) if cap<R(a) else pure
    ans = linprog(-G(grid),A_ub=[R(grid)],b_ub=[cap],A_eq=[np.ones_like(grid)],b_eq=[1],
                  method="highs",options={"dual_feasibility_tolerance":1e-10})
    assert ans.success and abs(mixed+ans.fun)<1e-6
    print("cap, pure, lottery, grid LP",cap,pure,mixed,-ans.fun)

# Simple pure/lottery reversal and equal variance counterexample
p = F(1,8)
assert 2*p*p-2*F(1,4)*p<0
print("pair: cap, pure, lottery",p*p,0,(p*p/F(1,4))*(F(1,2)-F(1,4)))

# Nested system: enumerate every shock to confirm the fold, differentiate separately.
x,y = sy.symbols("p q")
D = 2*x**2
r = x*x+(1-x*x)*y
e = y*D
L = x/5+r/2+2*(1-(1-y)*D)
T = 2*L+2*r+100*(1-2*r*e)
point = {x:sy.Rational(1,4),y:sy.Rational(1,4)}
for label,expr in [("r",r),("e",e),("top risk",r*r),("top hit",2*r*e),("middle",L),("top",T)]:
    print(label, "value, dp, dq",*(term.subs(point) for term in (expr,expr.diff(x),expr.diff(y))))
print("middle relative to p=0", (L-L.subs(x,0)).subs(point))
assert r.subs(point)<sy.Rational(1,3) and (r*r).subs(point)<sy.Rational(1,10)
assert L.diff(x).subs(point)<0<L.diff(y).subs(point) and T.diff(y).subs(point)<0
def group(a,b,z):
    dead = a==b==-1 or z==-1
    copied = a*b==-1 and not dead
    return (dead, copied and z==1, F((a==-1)+(b==-1),10)+F(dead,2)+2*(not copied))
risk = total = 0
for row in product((-1,0,1), repeat=6):
    d1,e1,l1 = group(*row[:3])
    d2,e2,l2 = group(*row[3:])
    pr = F(2**row.count(0),4**6)
    total += pr*(l1+l2+d1+d2+100*(not (d1 and e2 or d2 and e1)))
    risk += pr*(d1 and d2)
assert total == T.subs(point) and risk == (r*r).subs(point)
print("layers check passed")
