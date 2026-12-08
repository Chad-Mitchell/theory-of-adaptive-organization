"""Descent with an externally justified gain fraction, not an optimality oracle."""
from fractions import Fraction as F
from itertools import product


def descend(x, cost, neighbors, theta, tolerance):
    assert 0 < theta <= 1 and tolerance >= 0
    c, moves = cost(x), 0
    while True:
        b, y = min(((cost(y), y) for y in neighbors(x)), default=(c, x))
        gain = max(F(0), c-b)
        lower = c-gain/theta
        if c-lower <= tolerance:
            return x, lower, c, moves
        x, c, moves = y, b, moves+1


def heat_steps(n, alpha, delta):
    """Exact sufficient tick count from T1 for rational inputs."""
    assert 0 <= alpha < 1 and 0 < delta < 1 and n >= 1
    rate = 1-(1-F(alpha))/n
    bound, ticks = F(n), 0
    while bound > delta:
        bound *= rate
        ticks += 1
    return ticks


def heat_check():
    # Enumerate four states and propagate every start, with beta = log(4).
    states = list(product((0, 1), repeat=2))
    energy = lambda a, b: 2*(a+b)+a*b
    weight = {x: F(1, 4**energy(*x)) for x in states}
    pi = {x: w/sum(weight.values()) for x,w in weight.items()}
    P = {}
    for x in states:
        row = dict.fromkeys(states, F(0))
        for i in range(2):
            fiber = [y for y in states if y[1-i] == x[1-i]]
            z = sum(weight[y] for y in fiber)
            for y in fiber:
                row[y] += weight[y]/(2*z)
        P[x] = row
    alpha = F(1, 1+4**2)-F(1, 1+4**3)  # binary TV; only one other site
    delta, eta = F(1,16), 2
    k = heat_steps(2, alpha, delta)
    for start in states:
        p = {x: F(x == start) for x in states}
        for _ in range(k):
            p = {y: sum(p[x]*P[x][y] for x in states) for y in states}
        assert sum(abs(p[x]-pi[x]) for x in states)/2 <= delta
        assert sum(p[x] for x in states if energy(*x) > eta) <= delta+F(4,4**eta)
    print(f"heat bath: alpha={alpha}, ticks={k}; all four starts pass TV <= {delta}, "
          f"Pr(excess > 2) <= {delta+F(4,4**eta)}")


def test():
    weights = (F(1,4), F(1), F(7,4), F(3,2))
    n = len(weights)
    cube = list(product((0,1), repeat=n))
    def flips(x):
        return [x[:i]+(1-x[i],)+x[i+1:] for i in range(len(x))]
    def cost(x):
        return sum(w*b for w,b in zip(weights, x))
    theta = F(1,n)  # largest occupied weight >= sum of occupied weights / n
    true = min(map(cost, cube))
    for tol in (F(1), F(0)):
        x, l, u, moves = descend((1,)*n, cost, flips, theta, tol)
        assert l <= true <= u and u-l <= tol
        print(f"tolerance={tol}: moves={moves}, [L,U]=[{l},{u}], brute={true}")
    # Hidden zero: successive adaptive all-one replies fix the query path.
    # Four distinct probes, one final unprobed guess attain the counting bound.
    q = 4
    hits = sum(z in cube[:q] or z == cube[q] for z in cube)
    assert F(hits,len(cube)) == F(q+1, 2**n)
    print(f"hidden zero: 4 probes plus one guess succeed on {hits}/{len(cube)} targets")
    heat_check()


if __name__ == "__main__":
    test()
