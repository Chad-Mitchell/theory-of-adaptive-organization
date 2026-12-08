"""Binary leaf coordinates, full truth table, fixed-width edge tariffs."""
from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache


def tree_design(n, truth, splits, join_fee, edge_fee):
    full = tuple(range(n))
    project = lambda x, d: tuple(x[i] for i in d)

    @lru_cache(None)
    def labels(d):
        outside = tuple(i for i in full if i not in d)
        grid = {}
        for x, val in truth.items():
            grid.setdefault(project(x, d), {})[project(x, outside)] = val
        columns = list(product(range(2), repeat=len(outside)))
        rows = {u: tuple(row[z] for z in columns) for u, row in grid.items()}
        distinct = {row: i for i, row in enumerate(sorted(set(rows.values())))}
        return {u: distinct[row] for u, row in rows.items()}, (len(distinct)-1).bit_length()

    chosen = {}

    @lru_cache(None)
    def best(d):
        if len(d) == 1:
            return F(0)
        winner = None
        for a, b in splits(d):
            left, right = best(a), best(b)
            if left is None or right is None:
                continue
            c = left+right+join_fee(a, b)+sum(edge_fee(s, d, labels(s)[1]) for s in (a,b))
            if winner is None or c < winner:
                winner, chosen[d] = c, (a, b)
        return winner

    value = best(full)
    if value is None:
        return None, {}
    # Compile local encoders ONLY on the selected topology, with a root decoder.
    code = {}
    def compile_node(d):
        if len(d) == 1:
            code[d] = None, {s: truth[s] if d == full else v for s,v in labels(d)[0].items()}
            return
        a, b = chosen[d]
        compile_node(a)
        compile_node(b)
        enc = {}
        for x in truth:
            inp = labels(a)[0][project(x, a)], labels(b)[0][project(x, b)]
            out = truth[x] if d == full else labels(d)[0][project(x, d)]
            assert enc.setdefault(inp, out) == out
        code[d] = (a, b), enc
    compile_node(full)
    return value, code


def cache(keep, rebuild, counts):
    choices = tuple(k < r*m for k, r, m in zip(keep, rebuild, counts))
    return sum(k if on else r*m for on,k,r,m in zip(choices,keep,rebuild,counts)), choices


def pool(local, delivery, startup):
    # All sites must receive the same exact record. One optional hub.
    use = tuple(e < l for l, e in zip(local, delivery))
    opened = startup+sum(e if on else l for on,l,e in zip(use,local,delivery))
    if sum(local) <= opened:
        return sum(local), (False,)*len(local)
    return opened, use


def test():
    full = tuple(range(4))
    def task(x):
        return (x[0]^x[1], x[2]^x[3])
    truth = {x: task(x) for x in product(range(2), repeat=4)}
    def splits(d):
        # Exactly one orientation of each proper bipartition.
        for size in range(len(d)-1):
            for sub in combinations(d[1:], size):
                a = (d[0],)+sub
                yield a, tuple(i for i in d if i not in a)
    args = (lambda a,b: F(0), lambda s,d,w: F(w))
    opt, code = tree_design(4, truth, splits, *args)
    def run(d, x):
        pair, enc = code[d]
        return enc[(x[d[0]],)] if pair is None else enc[tuple(run(c, x) for c in pair)]
    assert all(run(full, x) == task(x) for x in truth)
    # Brute topologies; independently each parity has one cut bit iff it has
    # at least one contributor below that edge (the two parity bits are separate).
    def all_costs(d):
        if len(d) == 1:
            yield 0
        for a,b in splits(d):
            edge_bits = sum(bool(set(child) & pair) for child in (a,b)
                            for pair in ({0,1},{2,3}))
            for l in all_costs(a):
                for r in all_costs(b):
                    yield l+r+edge_bits
    costs = list(all_costs(full))
    assert len(costs) == 15 and min(costs) == opt == 6
    print(f"tree: brute {len(costs)} trees, min={opt}, split={code[full][0]}, replay 16/16")
    # G2 with a fixed topology is the same API with singleton split lists.
    assert tree_design(4, truth, lambda d: [code[d][0]], *args)[0] == opt
    keep, rebuild, counts = (F(3),)*3, (F(1),)*3, (4,2,2)
    cost, which = cache(keep, rebuild, counts)
    configs = list(product(range(2), repeat=3))
    assert cost == min(sum(3 if b else m for b,m in zip(s,counts)) for s in configs)
    print(f"cache: brute 8 subsets, min={cost}, keep={which}")
    local, delivery, startup = (F(3), F(3), F(1)), (F(1), F(1,2), F(2)), F(2)
    cost, which = pool(local, delivery, startup)
    assert cost == min(startup*any(s)+sum(e if b else l for b,e,l in zip(s,delivery,local))
                       for s in configs)
    print(f"hub: brute 8 subsets, min={cost}, shared sites={which}")


if __name__ == "__main__":
    test()
