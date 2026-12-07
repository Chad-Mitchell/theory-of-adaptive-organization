"""Exact random-scan checks for T1–T4, B1 and B4. Run with python3."""
from fractions import Fraction as F
from itertools import product

import mpmath as mp


def step(states, kernel):
    idx = {x: j for j, x in enumerate(states)}
    P = [[F(0) for _ in states] for _ in states]
    for row, x in zip(P, states):
        for y, prob in kernel(x):
            row[idx[y]] += prob
        assert sum(row) == 1
    return P


def act(mu, P):
    return [sum(a*b for a, b in zip(mu, col)) for col in zip(*P)]


def stationary(P):
    """Solve (I-P^T)pi=0 with normalization. Also handles transient states."""
    n = len(P)
    a = [[F(i == j)-P[j][i] for j in range(n)] + [F(0)] for i in range(n)]
    a[-1] = [F(1)]*(n+1)
    for j in range(n):
        i = next(i for i in range(j, n) if a[i][j])
        a[j], a[i] = a[i], a[j]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                z = a[i][j]
                a[i] = [x-z*y for x, y in zip(a[i], a[j])]
    mu = [row[-1] for row in a]
    assert min(mu) >= 0 and sum(mu) == 1 and act(mu, P) == mu
    return mu


def answers(weights, x, i):
    w = [weights[x[:i]+(v,)+x[i+1:]] for v in (0, 1)]
    return w[1]/sum(w)


def scan(states, prob1):
    def kernel(x):
        for i in range(len(x)):
            u = prob1(x, i)
            for v, z in ((0, 1-u), (1, u)):
                yield x[:i]+(v,)+x[i+1:], z/len(x)
    return step(states, kernel)


def influence(states, prob1):
    n = len(states[0])
    return [[max(abs(prob1(x, i)-prob1(x[:j]+(1-x[j],)+x[j+1:], i))
                 for x in states) if i != j else F(0)
             for j in range(n)] for i in range(n)]


def m(x):
    x = F(x)
    return mp.mpf(x.numerator)/x.denominator


def show(x):
    return mp.nstr(x, 12)


def main():
    mp.mp.dps = 60
    S = list(product((0, 1), repeat=2))

    def copy(x, i):
        return F(3, 4) if x[1-i] else F(1, 4)

    P = scan(S, copy)
    pi = stationary(P)
    C = influence(S, copy)
    assert pi == [F(3, 8), F(1, 8), F(1, 8), F(3, 8)]
    # Verify a full exact two-bit eigensystem (the last vector is centered).
    vecs = [(1, [1]*4), (F(3, 4), [-1, 0, 0, 1]),
            (F(1, 4), [0, -1, 1, 0]), (0, [1, -3, -3, 1])]
    for e, v in vecs:
        assert [sum(a*b for a, b in zip(row, v)) for row in P] == [e*b for b in v]
    mu = [1, 0, 0, 0]
    for _ in range(8):
        mu = act(mu, P)
    site_err = abs(sum(mu[j] for j, x in enumerate(S) if x[0])-F(1, 2))
    joint_err = sum(abs(a-b) for a, b in zip(mu, pi))/2
    s = 1-(1-max(map(sum, C)))/2
    assert site_err <= s**8 and joint_err <= 2*s**8
    print("copy: C =", C, "pi(00,01,10,11) =", *pi, "full gap/tick = 1/4")
    print("tick 8: site TV", site_err, "<=", s**8, "; joint TV", joint_err, "<=", 2*s**8)

    def pennies(x, i):
        good = x[1-i] ^ i
        return F(5, 6) if good else F(1, 6)

    pi = stationary(scan(S, pennies))
    alpha = max(map(sum, influence(S, pennies)))
    regrets = [sum(w*(x[i] != (x[1-i] ^ i)) for w, x in zip(pi, S)) for i in (0, 1)]
    assert pi == [F(1, 4)]*4 and alpha == F(2, 3) and regrets == [F(1, 2)]*2
    assert mp.log(5)/2 < 1 and mp.log(2)/mp.log(5) < m(regrets[0])
    print("pennies: alpha", alpha, "pi =", *pi, "private gains =", *regrets,
          "fresh-draw gains = 1/6; cost proxy =", show(mp.log(5)/2),
          "; entropy ceiling =", show(mp.log(2)/mp.log(5)))

    def parity(x, i):
        return F(1, 2) if i < 2 else F(1+8*(x[0] ^ x[1]), 10)

    S3 = list(product((0, 1), repeat=3))
    C3 = influence(S3, parity)
    assert list(map(sum, C3)) == [0, 0, F(8, 5)]
    print("feed-forward: row sums", *map(sum, C3), "pi =", *stationary(scan(S3, parity)))

    # Nonstationary exact propagation. The common potential is defined by
    # 3^(-Phi) = (3 for agreement else 1) * field^(number of 1 bits).
    beta = mp.log(3)
    fields = [F(1), F(17, 16)]
    W = [{x: F(3 if x[0] == x[1] else 1)*z**sum(x) for x in S} for z in fields]
    Ps = [scan(S, lambda x, i: answers(w, x, i)) for w in W]
    pis = [stationary(P) for P in Ps]
    alphas = [max(map(sum, influence(S, lambda x, i: answers(w, x, i)))) for w in W]
    a = max(alphas)
    assert all(pi == [w[x]/sum(w.values()) for x in S] for w, pi in zip(W, pis))
    def reg(w, x, i):
        other = x[:i]+(1-x[i],)+x[i+1:]
        return mp.log(m(max(w[x], w[other])/w[x]))/beta
    mu = [F(1), F(0), F(0), F(0)]
    T = 96
    mean_r = frozen_r = turnover = mp.mpf(0)
    for k in range(T):
        f = (k//4) % 2
        w = W[f]
        r = [sum(reg(w, x, i) for i in (0, 1))/2 for x in S]
        mean_r += sum(m(u)*v for u, v in zip(mu, r))/T
        frozen_r += sum(m(u)*v for u, v in zip(pis[f], r))/T
        for i in (0, 1):
            turnover += sum(m(u)*m(abs(x[i]-answers(w, x, i))) for x, u in zip(S, mu))/(2*T)
        mu = act(mu, Ps[f])
    eps = mp.log(m(fields[1]))/beta
    B = 1+eps
    H = mp.log(2)/beta
    p = m(F(1, 2))
    # d_ij=2 for this common price vector. Initial regret at 00 is zero.
    F1 = H+eps/p+2*turnover
    F2 = H+2*B/(T*p)+eps/p
    L = B+2
    F4 = frozen_r+L*(1/(T*p*(1-m(a)))+beta*eps/(4*p*(1-m(a))**2))
    assert mean_r <= min(F1, F2, F4)
    print("drifting potential: ticks", T, "alpha", a, "eps/tick", show(eps),
          "actual mean gain", show(mean_r), "frozen mean", show(frozen_r))
    print("ceilings (1),(2),T4 =", *(show(x) for x in (F1, F2, F4)))


if __name__ == "__main__":
    main()
