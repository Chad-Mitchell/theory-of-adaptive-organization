"""Checks for MARKET_AND_CASCADE_NOTES.md: the finite-message trade bound and its matching mechanism through M=20,
and the stopped-birth (Yule-Simon) tail with its per-node-detector contrast and the n=100 values.
Run from anywhere: python3 market_cascade_checks.py"""
from fractions import Fraction as F
import sympy as s

t,L = F(1,4),F(3,4)
g,y = s.symbols("g y")
virt = s.integrate((2*g-1)*(1-g),(g,t,1))
hit = s.integrate(1-g,(g,t,1))
relax = s.integrate(4*(g-t)*(1-g),(g,t,1))
one = 2*(s.integrate((y-t)**2,(y,-t,L))-s.integrate(y**2,(y,-t,0)))
print("cutoff virtual, hit, miss, relaxed bound",virt,hit,1/2-hit,relax)
print("M=1 quantization loss, relaxed miss, actual miss",one,F(7,32)+one,F(1,2))
assert virt==0 and hit==relax==F(9,32) and one==F(5,32)
M = s.symbols('M',positive=True)
excess = 9/(32*(2*M-1)**2)
print("leading constant",s.limit(M**2*excess,M,s.oo))

for M in range(1,21):
    K=M-1
    a=2*L/(2*K+1)
    b = [F(0)]+[t+(i-F(1,2))*a for i in range(1,K+1)]+[F(1)]
    c = [i*a for i in range(K+1)]+[F(1)]
    bid = [F(0)]+[a*(2*i+K)/3 for i in range(1,K+1)]
    ask = bid[1:]+[F(1)]
    mass = V = 0
    def utility(i,j,B,C):
        if bid[i]<ask[j]:
            return 0,0
        price=(bid[i]+ask[j])/2
        return B-price,price-C
    for i in range(M):
        for j in range(M):
            if bid[i]>=ask[j]:
                w = (b[i+1]-b[i])*(c[j+1]-c[j])
                assert min(utility(i,j,b[i],c[j+1]))>=0
                mass+=w
                V+=w*(b[i]+b[i+1]-c[j]-c[j+1]-1)
    assert V==0 and F(1,2)-mass==F(7,32)+F(9,32*(2*M-1)**2)
    # Utilities are affine per action, so endpoint comparisons suffice for all types.
    for i in range(M):
        for B in b[i:i+2]:
            u=[sum((c[j+1]-c[j])*utility(k,j,B,0)[0] for j in range(M)) for k in range(M)]
            assert u[i]==max(u) and u[i]>=0
        for C in c[i:i+2]:
            u=[sum((b[j+1]-b[j])*utility(j,k,0,C)[1] for j in range(M)) for k in range(M)]
            assert u[i]==max(u) and u[i]>=0
    if M<=4:
        print("M, trade, miss",M,mass,F(1,2)-mass)
print("trade check passed through",M)

for ratio in (F(1,2),F(1),F(7,3)):
    global_tail=local_tail=1
    for n in range(1,16):
        mass = global_tail*ratio/(n+ratio)
        assert s.simplify(s.expand_func(ratio*s.gamma(n)*s.gamma(1+ratio)/s.gamma(n+1+ratio))-mass)==0
        assert local_tail==(1/(1+ratio))**(n-1)
        global_tail *= n/(n+ratio)
        local_tail /= 1+ratio
# Tail at n = 100 for the two readings of the old 0.9 figure (section 2 of the note).
for ratio, want in ((s.Rational(10, 9), 0.0063), (s.Integer(1), 0.0100)):
    tail = float(s.gamma(100)*s.gamma(1+ratio)/s.gamma(100+ratio))
    prod = 1.0
    for j in range(1, 100):
        prod *= j/(j+float(ratio))
    assert abs(tail-prod) < 1e-12 and abs(tail-want) < 5e-5, (ratio, tail)
    print("P(N >= 100) at s =", ratio, "is", round(tail, 5))
print("Yule check passed")
