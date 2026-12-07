"""F1: build rates from costs, solve global balance and measure traffic. Stdlib."""
from decimal import Decimal as D, getcontext
from itertools import product

getcontext().prec = 70
states = list(product(range(2), repeat=2))
ring = [states.index(s) for s in [(0, 0), (0, 1), (1, 1), (1, 0)]]


def cost(s, i):
    return int((s[0] != s[1]) if i == 0 else (s[0] == s[1]))


def stationary(q):
    # First three columns of pi Q = 0, plus normalization.
    aug = [[q[j][i] for j in range(4)] + [D(0)] for i in range(3)]
    aug.append([D(1)] * 5)
    for k in range(4):
        j = max(range(k, 4), key=lambda j: abs(aug[j][k]))
        aug[k], aug[j] = aug[j], aug[k]
        aug[k] = [v / aug[k][k] for v in aug[k]]
        for i in range(4):
            if i != k:
                w = aug[i][k]
                aug[i] = [x - w*y for x, y in zip(aug[i], aug[k])]
    pi = [row[-1] for row in aug]
    assert max(abs(sum(pi[j]*q[j][i] for j in range(4))) for i in range(4)) < D('1e-60')
    return pi


def run(beta, rule):
    q = [[D(0) for _ in states] for _ in states]
    for j, s in enumerate(states):
        for i in range(2):
            y = list(s)
            y[i] ^= 1
            k = states.index(tuple(y))
            delta = cost(y, i) - cost(s, i)
            if rule == 'Moran':
                # Inverse relative fitness exp(alpha * cost increase).
                r_inv = (beta * delta / 9).exp()
                q[j][k] = 1 / sum(r_inv**k for k in range(10))
            else:
                q[j][k] = 1 / (1 + (beta*delta).exp())
        q[j][j] = -sum(q[j])
    pi = stationary(q)
    edges = list(zip(ring, ring[1:] + ring[:1]))
    current = [pi[j]*q[j][k] - pi[k]*q[k][j] for j, k in edges]
    affinity = sum((q[j][k]/q[k][j]).ln() for j, k in edges)
    sigma = sum(I*((pi[j]*q[j][k])/(pi[k]*q[k][j])).ln()
                for I, (j, k) in zip(current, edges))
    regret = [sum(pi[j]*cost(s, i) for j, s in enumerate(states)) for i in range(2)]
    tol = D('1e-60')
    assert max(abs(x-D('.25')) for x in pi) < tol
    assert max(current)-min(current) < tol and min(current) > 0
    assert abs(affinity-4*beta) < tol and abs(sigma-4*beta*current[0]) < tol
    assert all(abs(r-D('.5')) < tol for r in regret)
    print(f'{rule:9} {beta:3} {affinity:6.1f} {current[0]:.9f} {sigma:12.9f} {regret[0]:.3f},{regret[1]:.3f}')
    return current[0]


if __name__ == '__main__':
    print('rule       beta A(loop) edge current         EPR regrets')
    for b, quoted in zip((1, 5, 20), ('.025', '.106', '.223')):
        assert run(D(b), 'Moran').quantize(D('.001')) == D(quoted)
        run(D(b), 'heat-bath')
