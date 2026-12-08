"""Split Bellman tables and an off-policy error certificate. No joint-state solver."""
from fractions import Fraction as F
from itertools import product


def split(stages, terminal, initial, eta, delta):
    """stages[t][i][s][a] = (cost, {next_state: mass}); initial = local marginals."""
    values = terminal
    regret_radius = eta[-1]
    rules = []
    for t in reversed(range(len(stages))):
        vs, ps = [], []
        regret_radius += eta[t]
        for i, block in enumerate(stages[t]):
            v, p = {}, {}
            nxt = values[i]
            regret_radius += delta[t][i]*(max(nxt.values())-min(nxt.values()))
            for s, menu in block.items():
                v[s], p[s] = min((c + sum(k[z]*nxt[z] for z in k), a)
                                 for a, (c, k) in menu.items())
            vs.append(v)
            ps.append(p)
        values = vs
        rules.append(ps)
    start = sum(p*vs[s] for vs, mu in zip(values, initial) for s, p in mu.items())
    return start, list(reversed(rules)), regret_radius


def test():
    # Two dates, two binary stores. Both receive the SAME flip after writing.
    # Surrogate has flip probability 1/4. Perturbed truth has 3/8 after
    # unlike writes and a joint fee of 1/8 for two writes of one.
    bits = (0, 1)
    states = list(product(bits, repeat=2))
    start = (0, 1)
    term = [{s: F(s != i) for s in bits} for i in bits]
    mu = [{s: F(s == start[i]) for s in bits} for i in bits]
    def cost(s, a):
        return F(s != a, 8)
    stage = [{s: {a: (cost(s, a), {a: F(3, 4), 1-a: F(1, 4)}) for a in bits}
              for s in bits} for _ in bits]
    stages = [stage, stage]
    for perturbed in (False, True):
        e = F(int(perturbed), 8)
        v, rules, radius = split(stages, term, mu, (e, e, 0), ((e, e), (e, e)))

        def replay(first, second):
            def walk(t, s):
                if t == 2:
                    return sum(term[i][s[i]] for i in bits)
                a = first if t == 0 else second[s]
                p = F(1, 4) + e*(a[0] != a[1])
                return (sum(cost(s[i], a[i]) for i in bits) + e*int(a == (1, 1))
                        + (1-p)*walk(t+1, a) + p*walk(t+1, (1-a[0], 1-a[1])))
            return walk(0, start)
        # All central first choices and ALL second-date joint response tables.
        # With first choice fixed, past history is determined by the current record.
        opt = min(replay(a, dict(zip(states, table))) for a in states
                  for table in product(states, repeat=4))
        def joint(t, s):
            return tuple(rules[t][i][s[i]] for i in bits)
        actual = replay(joint(0, start), {s: joint(1, s) for s in states})
        lower = v-radius
        assert lower <= opt <= actual <= v+radius
        if not perturbed:
            assert actual == v == opt
        print(f"perturbed={perturbed}: surrogate={v}, B={radius}, "
              f"brute={opt}, feasible={actual}, [L,U]=[{lower},{actual}]")
    # Two complete marked rows. Both cost scores exact; only risk is perturbed.
    # Tightening the cap can exclude the cheap choice for arbitrarily small error.
    eps, err = F(1, 2), F(1, 1000)
    rows = ((0, eps, eps+err), (10, 0, 0))  # cost, true risk, reference risk
    assert min(c for c, r, _ in rows if r <= eps) == 0
    assert min(c for c, _, r in rows if r <= eps-err) == 10
    print("pure cap boundary: marked risk error=1/1000; tightened cost=10, true best=0")


if __name__ == "__main__":
    test()
