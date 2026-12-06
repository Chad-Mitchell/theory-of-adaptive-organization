"""Exact addressed-entry journal toy; no OPH code, simulated universe or heat meter."""
from fractions import Fraction
from itertools import product


N = 6
WS = 210
PAIRS = N * (N - 1)


def forward(ties):
    # A stored origin is a symbolic variable, so copying it is exact for all loads.
    held = [{i} for i in range(N)]
    histories = []
    parents = {}
    charge = 0
    for r in range(1, 4):
        updated = [set(items) for items in held]
        for i in range(N):
            slots = ((i + 1) % N, (i - 1) % N)
            parents[r, i] = {(r - 1, i)}
            for origin in sorted((held[slots[0]] | held[slots[1]]) - held[i]):
                eligible = [s for s in slots if origin in held[s]]
                if len(eligible) == 2:
                    assert r == 3 and origin == (i + 3) % N
                sender = eligible[ties[i]] if len(eligible) == 2 else eligible[0]
                histories.append((r, i, origin, sender))
                parents[r, i].add((r - 1, sender))  # credited, not all consulted slots
                updated[i].add(origin)
                charge += 1
        held = updated
    assert all(items == set(range(N)) for items in held)
    graph = frozenset((p, child) for child, ps in parents.items() for p in ps)
    # All edges join adjacent layers, hence are covers of the generated partial order.
    profile = tuple(sorted(sum(p == (2, i) for p, _ in graph) for i in range(N)))
    return tuple(histories), graph, charge, profile


def main():
    # Missing entries have prior (1/7,5/7,1/7): candidate loss is Bayes error.
    p = (Fraction(1, 7), Fraction(5, 7), Fraction(1, 7))
    risks = [1 - mass for mass in p]
    blind_per_query = min(risks)
    # Lower bound for ANY value-independent uncoded schedule with k deliveries
    # to distinct remote (receiver,origin) slots, even if it wastes extra sends.
    lower = [k + WS * blind_per_query * (PAIRS - k) / PAIRS for k in range(PAIRS + 1)]
    histories, graphs, scores = set(), set(), set()
    for ties in product(range(2), repeat=N):
        history, graph, charge, _ = forward(ties)
        histories.add(history)
        graphs.add(graph)
        scores.add(charge)  # all queries answered exactly
    low, flip = forward((0,) * N), forward((1,) + (0,) * (N - 1))
    assert min(lower) == 30 and min(lower[:-1]) == 31
    assert len(histories) == len(graphs) == 64 and scores == {min(lower)}
    assert low[3] != flip[3]
    print(f"blind error={blind_per_query}; optimum={min(lower)}; incomplete J >= {min(lower[:-1])}")
    print(f"full journals={len(histories)}; credited orders={len(graphs)}; distinct J={sorted(scores)}")
    print(f"version-2 cover outdegrees: {low[3]} vs {flip[3]}")


if __name__ == "__main__":
    main()
