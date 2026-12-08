"""Exact finite checks for SELECTION_MODULES.md; run with python3 -B."""
from fractions import Fraction as F
from itertools import combinations, product


def cube(n):
    return product((0, 1), repeat=n)


def flip(x, i):
    return x[:i] + (1-x[i],) + x[i+1:]


def metrics(n, cost, base):
    """Best single-flip gain fraction and maximum heat-bath influence row sum."""
    j = {x: cost(x) for x in cube(n)}
    v = min(j.values())
    theta = min(F(max([0] + [e-j[flip(x, i)] for i in range(n)]), e-v)
                for x, e in j.items() if e > v)
    rows = []
    for i in range(n):
        p = {x: 1 / (1 + F(base)**(j[flip(x, i)]-e)) for x, e in j.items() if not x[i]}
        rows.append(sum(max(abs(p[x]-p[flip(x, k)]) for x in p) for k in range(n) if k != i))
    return theta, max(rows)


def matchings(sites):
    if not sites:
        yield ()
        return
    i, *others = sites
    for j in others:
        for rest in matchings([v for v in others if v != j]):
            yield ((i, j),) + rest


def recover(n, cost):
    sites, pairs, trials = list(range(n)), [], 0
    while sites:
        i = sites.pop(0)
        candidates = sites[:]
        while len(candidates) > 1:
            mid = (len(candidates)+1)//2
            pool = candidates[:mid]
            x = tuple(int(v in pool) for v in range(n))
            candidates = pool if cost(x) < cost(flip(x, i)) else candidates[mid:]
            trials += 1
        j, = candidates
        sites.remove(j)
        pairs.append((i, j))
    return tuple(pairs), trials


def pairing_check():
    n = 6
    counts = []
    for pairs in matchings(range(n)):
        def cost(x):
            return sum(x[i] == x[j] for i, j in pairs)
        found, trials = recover(n, cost)
        assert found == pairs and metrics(n, cost, 2) == (F(1, 3), F(1, 3))
        counts.append(trials)
        weights = {x: F(1, 2**cost(x)) for x in cube(n)}
        for i, j in combinations(range(n), 2):
            equal = sum(w for x, w in weights.items() if x[i] == x[j])/sum(weights.values())
            assert equal == (F(1, 3) if (i, j) in pairs else F(1, 2))
    assert max(counts) == 5
    print(f"matching: recovered {len(counts)}/{len(counts)}; at most {max(counts)} contests; "
          f"any-hit bound at rho=1/100: {1-F(99, 100)**max(counts)}")


def context_check():
    d, t = 3, 2
    n = d+2
    schedules = list(product(combinations(cube(d), t), (0, 1)))
    for s, b in product(cube(d), (0, 1)):
        def cost(x):
            return 2*n*sum(x) + int(x[:d] == s)*x[d+b]
        theta, alpha = metrics(n, cost, 2)
        assert theta >= F(2*n-1, 2*n*n+1) and alpha <= F(n-1, 1+2**(2*n-1)) < 1
        assert cost((0,)*n) == 0
        correct = 0
        for contexts, label in schedules:
            probes = (z+(1-label, label) for z in contexts)
            signal = any(cost(x) != 2*n*sum(x) for x in probes)
            correct += (label if signal else 1-label) == b
        success = F(correct, len(schedules))
        assert success == F(1, 2)+F(t, 2**(d+1)) < F(2, 3)
    print(f"hidden context: both inequalities hold in {2**(d+1)} worlds; "
          f"sharp success at {t} trials = {success}")


def wiring_check():
    def decode(x, direct):
        return (x[0],) + tuple(x[i] if d else x[i]^x[0] for i, d in enumerate(direct, 1))
    linked, split = (0, 0), (1, 1)
    for wires, expected in ((linked, (0, F(6, 5))), (split, (F(1, 3), 0))):
        assert metrics(3, lambda x: sum(decode(x, wires)), 4) == expected

    def charge(wires, upkeep):
        prev, amount = (0, 0, 0), F(0)
        for bit in (1, 1, 0, 0):
            x, = [x for x in cube(3) if decode(x, wires) == (bit, 0, 0)]
            amount += sum(a != b for a, b in zip(prev, x)) + upkeep*sum(wires)
            prev = x
        return amount
    for c, winner in ((F(1, 4), split), (F(3, 4), linked)):
        costs = {w: charge(w, c) for w in cube(2)}
        assert [w for w in costs if costs[w] == min(costs.values())] == [winner]
        for w in costs:
            for i in range(2):
                if not w[i]:
                    assert costs[w]-costs[flip(w, i)] == 2-4*c
    print("wiring: (theta, alpha) linked (0, 6/5), direct (1/3, 0); "
          "per-leaf savings at two upkeep prices: +1, -1")


if __name__ == "__main__":
    pairing_check()
    context_check()
    wiring_check()
