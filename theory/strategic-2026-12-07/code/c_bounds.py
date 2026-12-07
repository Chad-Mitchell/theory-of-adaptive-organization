"""Exact stationary solves and TV bounds for full-menu heat baths. Stdlib."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product

getcontext().prec = 60


def fmt(x):
    return f'{D(x.numerator)/D(x.denominator):.9f}'


def tv(p, q):
    return sum(abs(a-b) for a, b in zip(p, q))/2


def normalize(v):
    z = sum(v)
    return [x/z for x in v]


def build(m, weight):
    states = list(product(range(m), repeat=2))
    n = len(states)
    p = [[F(0)]*n for _ in states]
    for k, s in enumerate(states):
        for i in range(2):
            fiber = [j for j, t in enumerate(states) if t[1-i] == s[1-i]]
            probs = normalize([weight(i, states[j]) for j in fiber])
            for j, prob in zip(fiber, probs):
                p[k][j] += prob/2
        assert sum(p[k]) == 1
    return states, p


def stationary(p):
    n = len(p)
    a = [[p[j][i] - (j == i) for j in range(n)] + [F(0)] for i in range(n-1)]
    a.append([F(1)]*(n+1))
    for k in range(n):
        j = next(j for j in range(k, n) if a[j][k])
        a[k], a[j] = a[j], a[k]
        a[k] = [v/a[k][k] for v in a[k]]
        for i in range(n):
            if i != k and a[i][k]:
                w = a[i][k]
                a[i] = [x-w*y for x, y in zip(a[i], a[k])]
    pi = [row[-1] for row in a]
    assert min(pi) > 0 and sum(pi) == 1
    assert all(sum(pi[j]*p[j][i] for j in range(n)) == pi[i] for i in range(n))
    return pi


def weak_influence():
    r = F(11, 10)

    def base(s):
        return F(1, 2) if s == (1, 1) else F(1)

    def weight(i, s):
        sign = 1 if s[0] == s[1] else -1
        return base(s)*r**(-sign if i == 0 else sign)

    states, p = build(2, weight)
    pi, mu = stationary(p), normalize(list(map(base, states)))
    c, local_error = F(0), F(0)
    for i in range(2):
        cond = []
        for rival in range(2):
            fiber = [s for s in states if s[1-i] == rival]
            ref = normalize(list(map(base, fiber)))
            real = normalize([weight(i, s) for s in fiber])
            cond.append(ref)
            local_error = max(local_error, tv(ref, real))
        c = max(c, tv(*cond))
    delta = (r-1)/(r+1)   # tanh(epsilon_i/4); epsilon_i = 2 log(r)
    bound = 2*delta/(1-c)
    t = tv(pi, mu)
    density = [x/y for x, y in zip(pi, mu)]
    assert max(density)/min(density) <= r**6  # simple path length at most 3
    assert c == F(1, 6) and local_error <= delta and 0 < t <= bound == F(4, 35)
    print(f'weak influence: c={c}, TV={t} ({fmt(t)}), bound={bound} ({fmt(bound)})')
    shift = sum(pi[k]-mu[k] for k, s in enumerate(states) if s[0] == 1)
    assert shift == F(4505169, 375609316)
    print(f'party-2 surcharge M times row bit: extra expected-cost difference = M * {shift}')


def finite_path():
    m = 4
    r = F(3, 2)  # exp(a)
    high_weight = F(1, (2*m)**8)
    path = [(0, 0)]
    for j in range(1, m):
        path += [(j, j-1), (j, j)]

    def base(s):
        return F(1) if s in path else high_weight

    def sign(s):
        x, y = s
        return int(x == y) - int(x == (y+1) % m)

    def weight(i, s):
        return base(s)*r**(-sign(s) if i == 0 else sign(s))

    states, p = build(m, weight)
    mu, pi = normalize(list(map(base, states))), stationary(p)
    for s in states:
        # Unit-edge divergence of the declared harmonic component, in units of a.
        assert sum((1 if i == 0 else -1)*(sign(t)-sign(s))
                   for i in range(2) for t in states if s[1-i] == t[1-i]) == 0
    eta = m*high_weight*r**2
    assert sum(pi[k] for k, s in enumerate(states) if s not in path) <= eta
    idx = list(map(states.index, path))
    for j, k in zip(idx, idx[1:]):
        assert p[j][k]/p[k][j] == r**2
        assert abs(pi[j]*p[j][k]-pi[k]*p[k][j]) <= eta
    t = tv(pi, mu)
    assert 0 < t < 1 and pi[idx[-1]] > pi[idx[0]]
    print(f'finite staircase m={m}: exact solve, TV={fmt(t)}, last-state mass={fmt(pi[idx[-1]])}')


def large_certificate(s):
    # Rational lower bound on TV of the finite chain, not a stationary solve.
    m, k = s**4, s**3
    r, length = 1+F(1, s*s), 2*m-2
    eta = F(m, (2*m)**8)*r**2
    outside = eta + (length+1)*(r**(-2*k) + 4*length*eta/(1-eta))
    lower = 1-outside-F(k, length+1)
    assert lower > F(94, 100)
    eps = 2*(D(r.numerator)/D(r.denominator)).ln()
    print(f'finite staircase m={m}: epsilon={eps:.9f}, certified TV >= {fmt(lower)} (rounded)')


if __name__ == '__main__':
    weak_influence()
    finite_path()
    large_certificate(10)
    large_certificate(20)
