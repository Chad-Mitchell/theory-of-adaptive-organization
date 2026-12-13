"""Independent benchmark enclosures. Run with python3 -B scratch/check.py."""
from mpmath import iv

iv.dps = 45
I = iv.mpf
M, b, w = I(3)/10, I(3)/5, I(4)/5


def log(x):
    # 2 atanh(t), with absolute bound on the entire omitted tail.
    t = (x-1)/(x+1)
    assert abs(t) < 1
    p, s, i = t, 0, 1
    while abs(p).b > I('1e-27'):
        s += p/i
        p *= t*t
        i += 2
    return 2*(s + I([-1, 1])*abs(p)/(i*(1-t*t)))


def R(t): return iv.sqrt(1-b*b*t*t)
def beta(t): return (R(t)+w)/(R(t)-w)
def z(t): return log((1+t)/(1-t))
def v(t): return (1+1/b+(t-1/b)*w/R(t))/2
def vp(t): return w*(1-t*t)*(1-b*t)/(4*R(t)**3)
def d(t): return w*(R(t)-w)/(2*b*(1+b*t))
def up(t): return w*w*(1-t*t)/(4*(1+b*t)**2)
def B(t): return (z(t)+z(w*t/R(t))+2*w*t*(w+R(t))/(1-t*t))/(b*b)
def F(t): return t*B(t)
def Fp(t): return B(t)+2*t*beta(t)/(1-t*t)
def rem(t): return F(t)-F(M)-Fp(M)*(t-M)


# Endpoints suffice: the two negative critical points of vp and d are
# left of -a. The low reading follows by reflection.
a = M*64/63
assert b*a*a+2*w*w*a-b < 0 and a < b/(1+w*w)
t = I('0.22847')
cs = 9*vp(t)**2/(48*(1+v(t))**2)
assert cs < 9/(16*z(t)**2)
c1 = M*I('0.11427')*iv.sqrt(8*cs*rem(t))/(1+1/d(t))
assert c1 > I('0.0001417')
gap = (R(a)-w)/(b*R(a))
h = z(a)/32
assert h < d(a) and rem(a) < rem(I(0))
slack = M*beta(a)*vp(-a)**2*8*z(a)**3/(12*gap*(d(a)-h))
jens = rem(I(0))+a*(Fp(a)-Fp(M))
A = M*(2*d(-a)+h)/(4*gap*z(M)*up(a)/5)
c2 = (slack+jens)*iv.sqrt(A)*81/64
assert c2 < I('9.138') and A*9**4 < 39307 and slack < I('0.9552')
print("c1(inf), c2, Gamma0:", c1, c2, A*9**4)


def ladder(n, paper=False):
    eta = I(1)/(n*n)
    P = [(1-eta)/2]+[eta/(n-1)]*(n-1)+[(1-eta)/2]

    # x = exp(Z/n). Vertex and midpoint t values are rational in x.
    def t(x, k):
        y = x**k
        return (y-1)/(y+1)

    def loss_eq(x):
        return sum(P[i]*t(x, abs(2*i-n)) for i in range(n+1))-M

    lo, hi = I(1), I(2)
    assert loss_eq(lo) < 0 and loss_eq(hi) > 0
    for _ in range(90):
        mid = (lo+hi)/2
        val = loss_eq(mid)
        if val < 0:
            lo = mid
        else:
            assert val > 0
            hi = mid
    x = I([lo.a, hi.b])
    ts = [t(x, 2*i-n) for i in range(n+1)]
    exits = {y: [I(0)]*(n+1) for y in (1, -1)}
    heat = K = I(0)
    for i, (l, r) in enumerate(zip(ts, ts[1:])):
        K -= P[i]*l
        s = t(x, 2*i+1-n)
        cur = I(0)
        fg = {}
        for y in (1, -1):
            u0, u1 = [(1+(q+y*b)/(1+y*b*q))/2 for q in (l, r)]
            if paper:
                f = 1/(2*log(x)*iv.sqrt(beta(s)*up(y*s)))
            else:
                vy = v(s) if y == 1 else 1-v(-s)
                f = y*(u1-vy)/(u1-u0)
            g = f-y
            assert f > 0 and g > 0
            cur += f*u0-g*u1
            fg[y] = f, g
        assert K > 0 and cur > 0
        scale = K/cur
        for y, (f, g) in fg.items():
            exits[y][i] += 2*scale*f/(P[i]*(1+y*b*l))
            exits[y][i+1] += 2*scale*g/(P[i+1]*(1+y*b*r))
            # The memory mass logs cancel between readings.
            heat += y*scale*log(f*(1+y*b*r)/(g*(1+y*b*l)))
    rates = exits[1]+exits[-1]
    peak = I([max(q.a for q in rates), max(q.b for q in rates)])
    if paper:
        return n*n*(heat-sum(p*F(q) for p, q in zip(P, ts)))
    return peak, heat-F(M)


peak, excess = ladder(2)
assert peak < I('6.88')
print("R2:", peak)
for n in range(3, 15):
    new_peak, new_excess = ladder(n)
    product = excess*iv.sqrt(new_peak)
    assert peak < new_peak and product < I('8.014')
    if n == 3:
        print("first product:", product)
    peak, excess = new_peak, new_excess
assert peak > 39307
print("R14:", peak)
old = ladder(8, paper=True)
assert I('1.25771') < old < I('1.25772')
print("rescaled midpoint 8^2 sum S:", old)
