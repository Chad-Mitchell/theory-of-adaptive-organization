"""Reversible binary credibility family: count law, full gap, first passage.

mpmath, 80 decimal digits; no sampling. Times are attempted GLOBAL revisions.
"""
from math import comb

import mpmath as mp


def fmt(x):
    return mp.nstr(x, 12)


def run(n, beta):
    assert n % 4 == 0
    j = mp.mpf(1)
    B = mp.mpf(beta)*j
    f = [1/(1+mp.exp(B*(1-mp.mpf(2)*k/(n-1)))) for k in range(n)]
    alpha = (n-1)*max(y-x for x, y in zip(f, f[1:]))
    assert mp.almosteq(alpha, (n-1)*mp.tanh(B/(2*(n-1))))
    w = [comb(n, k)*mp.exp(-B*k*(n-k)/(n-1)) for k in range(n+1)]
    pi = [v/sum(w) for v in w]
    up = [(n-k)*f[k]/n if k < n else 0 for k in range(n+1)]
    down = [k*(1-f[k-1])/n if k else 0 for k in range(n+1)]
    S = mp.matrix(n+1)
    for k in range(n+1):
        S[k, k] = 1-up[k]-down[k]
        if k < n:
            assert mp.almosteq(pi[k]*up[k], pi[k+1]*down[k+1])
            S[k, k+1] = S[k+1, k] = mp.sqrt(up[k]*down[k+1])
    eig = mp.eigsy(S, eigvals_only=True)
    gap = 1-eig[n-1]
    assert abs(eig[n]-1) < mp.mpf("1e-70") and gap > 0

    # Exact first-passage identity. e_k = E_k time to hit k+1;
    # up[k]*e_k-down[k]*e_(k-1)=1, including the reflecting endpoint.
    e = [sum(w[:k+1])/(w[k]*up[k]) for k in range(n)]
    h = [sum(e[k:]) for k in range(n+1)]  # targets all-follow
    for k in range(n):
        rhs = 1+(1-up[k]-down[k])*h[k]+up[k]*h[k+1]
        if k:
            rhs += down[k]*h[k-1]
        assert abs(rhs-h[k]) < mp.mpf("1e-55")*max(1, h[k])
    if beta >= 8:
        b = n//4
        c = 3*B/16-mp.log(2)
        assert sum(pi[b:n-b+1]) <= mp.exp(-c*n)/2
        assert sum(pi[:b]) >= mp.mpf(1)/4
    if alpha < 1:
        assert gap >= (1-alpha)/n-mp.mpf("1e-70")
    if n == 4:
        # Independent check on the full microstate matrix (not just counts).
        full = mp.matrix(2**n)
        for x in range(2**n):
            for i in range(n):
                y = x ^ (1 << i)
                k = (x & ~(1 << i)).bit_count()
                flip = (1-f[k] if (x >> i) & 1 else f[k])/n
                full[x, x] += 1/mp.mpf(n)-flip
                full[x, y] += flip
        for x in range(2**n):
            for y in range(x):
                z = mp.sqrt(full[x, y]*full[y, x])
                full[x, y] = full[y, x] = z
        assert mp.almosteq(1-mp.eigsy(full, eigvals_only=True)[2**n-2], gap)
        print("  count law k=0..4:", " ".join(map(fmt, pi)))
    print(f"{n:2d} {beta:2d}", *(fmt(x) for x in
          (alpha, pi[n//2], gap, sum(e[:n//4]), sum(e[:n//2]), h[0])))


if __name__ == "__main__":
    mp.mp.dps = 80
    print(" N beta alpha pi[N/2] full-gap/tick E0(T_N/4) E0(T_N/2) E0(T_N)")
    for b, sizes in [(1, [4, 8]), (8, [4, 8, 12, 16, 24]), (12, [8, 16])]:
        for n in sizes:
            run(n, b)
    for n in (8, 16, 24):
        B = 2*(n-1)*mp.atanh(mp.mpf(4)/(n-1))
        f = [1/(1+mp.exp(B*(1-mp.mpf(2)*k/(n-1)))) for k in range(n)]
        a = (n-1)*max(y-x for x, y in zip(f, f[1:]))
        assert mp.almosteq(a, 4) and B >= 8
        print("fixed-row variant: N", n, "beta*J", fmt(B), "direct alpha", fmt(a))
