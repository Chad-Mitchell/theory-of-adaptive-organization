"""Fresh-channel scope of the noisy-sensor premium in theory/UNIFIED_THEOREM.md.

The finite-refresh XOR sensor has a positive marginal binary-symmetric channel, and an
explicit two-state memory holds Hamming loss 0.35 at heat about 0.818, below the
fast-channel floor 9 Phi_X(0.35) = 1.671.... Paper 1 already separates the two models
(papers/paper1/NOISY_SENSOR_PAPER.tex, the nu = r benchmark). This test only re-evaluates
that memory. It does not change Paper 1.
"""
import math


# Log-parameter vector from Paper 1's reproducibility check, nu = r = 1, e = 0.2.
# Only the off-diagonal entries are rates; the diagonal is unused and is left at 0
# so the large positive log-parameters are never exponentiated.
_OFF = (
    1.0977275245757792,
    2.359645202679197,
    2.490493122100456,
    1.1643835107547431,
)


def _rates():
    a, b, c, d = (math.exp(x) for x in _OFF)
    kp = ((0.0, a), (b, 0.0))
    km = ((0.0, c), (d, 0.0))
    return kp, km


def _generator(kp, km, r=1.0, nu=1.0, e=0.2):
    """Eight-state chain: latent (x, n) times a two-state memory. y = x * (1 - 2n)."""
    # latent index: (x, n) in (+1,0), (+1,1), (-1,0), (-1,1)
    latent = ((1, 0), (1, 1), (-1, 0), (-1, 1))
    y_of = [x * (1 - 2 * n) for x, n in latent]
    n = 8

    def idx(i, s):
        return 4 * s + i

    g = [[0.0] * n for _ in range(n)]
    for s in range(2):
        for i, (x, bit) in enumerate(latent):
            src = idx(i, s)
            for j, (x2, bit2) in enumerate(latent):
                if i == j:
                    continue
                rate = 0.0
                if bit2 == bit and x2 == -x:
                    rate = r
                elif x2 == x and bit2 != bit:
                    rate = nu * e if bit == 0 else nu * (1.0 - e)
                if rate:
                    g[src][idx(j, s)] += rate
            k = kp if y_of[i] == 1 else km
            for t in range(2):
                if t != s and k[s][t] > 0.0:
                    g[src][idx(i, t)] += k[s][t]
    for i in range(n):
        g[i][i] = -sum(g[i])
    return g, y_of, [x for x, _ in latent]


def _stationary(g):
    n = len(g)
    m = [[g[col][row] for col in range(n)] + [0.0] for row in range(n)]
    m[-1] = [1.0] * n + [1.0]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[pivot] = m[pivot], m[col]
        div = m[col][col]
        if div == 0.0:
            raise RuntimeError("singular generator")
        for j in range(col, n + 1):
            m[col][j] /= div
        for row in range(n):
            if row == col:
                continue
            factor = m[row][col]
            for j in range(col, n + 1):
                m[row][j] -= factor * m[col][j]
    p = [max(0.0, m[i][n]) for i in range(n)]
    z = sum(p)
    return [x / z for x in p]


def _evaluate():
    kp, km = _rates()
    g, y_of, x_of = _generator(kp, km)
    p = _stationary(g)
    heat = 0.0
    for s in range(2):
        for t in range(2):
            if s == t:
                continue
            for i in range(4):
                k = kp if y_of[i] == 1 else km
                if k[s][t] > 0.0:
                    heat += p[4 * s + i] * k[s][t] * math.log(k[s][t] / k[t][s])
    loss = 0.0
    joint = [0.0] * 4
    for s in range(2):
        ps = sum(p[4 * s + i] for i in range(4))
        px = sum(p[4 * s + i] for i in range(4) if x_of[i] == 1)
        loss += min(px, ps - px)
        for i in range(4):
            joint[i] += p[4 * s + i]
    return heat, loss, joint


def test_finite_xor_marginal_is_positive_and_heat_is_below_the_fast_floor():
    heat, loss, joint = _evaluate()
    # Marginal of Y given X. y = x when n = 0, so crossover is P(N = 1).
    p_x1 = joint[0] + joint[1]
    p_xm = joint[2] + joint[3]
    row_x1 = (joint[0] / p_x1, joint[1] / p_x1)       # P(y = +1 | x = +1), P(y = -1 | x = +1)
    row_xm = (joint[3] / p_xm, joint[2] / p_xm)       # P(y = +1 | x = -1), P(y = -1 | x = -1)
    assert all(v > 0.05 for v in row_x1 + row_xm)
    # Rows are not proportional: a positive marginal channel, not an uninformative one.
    assert abs(row_x1[0] / row_xm[0] - row_x1[1] / row_xm[1]) > 1.0
    assert abs(row_x1[1] - 0.2) < 1e-9

    d = 0.35
    phi = (1.0 - 2.0 * d) * math.log((1.0 - d) / d)
    fast_floor = 9.0 * phi
    assert abs(phi - 0.1857117625) < 1e-9
    assert abs(fast_floor - 1.6714058627) < 1e-9
    assert loss <= 0.35
    assert abs(heat - 0.8183151594) < 1e-6
    # Below the fast-channel premium read off the marginal, and above the full-read floor.
    assert phi < heat < fast_floor
