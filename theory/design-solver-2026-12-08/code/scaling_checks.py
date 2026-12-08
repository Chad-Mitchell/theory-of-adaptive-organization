"""Executable checks for the scaling results in theory/design-solver-2026-12-08/NOTE.md.

Run from the repository root: python3 -B theory/design-solver-2026-12-08/code/scaling_checks.py
S1: satisfiability -> team design tree (value 0 iff satisfiable), checked against brute force.
S2: perfect recall + public lottery -> sequence-form LP equals the enumerated program (1).
S3: knapsack -> perfect-recall design with a cap and no lottery.
S5: one-set-at-a-time improvement stops at a person-by-person optimum; the gap is unbounded.
"""
import os
import random
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools"))
import design_solver as ds  # noqa: E402
from design_solver import chance, decide, leaf  # noqa: E402


def sat_tree(clauses):
    """Chance picks a clause uniformly; its literals are queried in order at information sets named by
    the VARIABLE only (the part answering for x_v cannot tell which clause asked). Loss 1 iff the clause
    is unsatisfied. Size linear in the formula; binary actions; 0-1 loss, a uniform clause draw, no charge tariff or binding cap."""
    def clause_node(lits):
        if not lits:
            return leaf(0, 1, 1)
        v, sign = abs(lits[0]), lits[0] > 0
        return decide(f"x{v}", {"T": leaf(0, 0, 0) if sign else clause_node(lits[1:]),
                                "F": clause_node(lits[1:]) if sign else leaf(0, 0, 0)})
    m = len(clauses)
    return chance([(F(1, m), clause_node(list(c))) for c in clauses])


def satisfiable(clauses, n):
    return any(all(any((x[abs(l) - 1] if l > 0 else not x[abs(l) - 1]) for l in c) for c in clauses)
               for x in product((False, True), repeat=n))


def knapsack_tree(values, weights):
    """Branch i (probability 1/n): drop item i at charge n*v_i, or keep it and face ruin with probability
    w_i. Expected charge = sum of dropped values; expected risk = (1/n) sum of kept weights."""
    n = len(values)
    return chance([(F(1, n), decide(f"item{i}", {"drop": leaf(n * v, 0, 0),
                                                 "keep": chance([(w, leaf(0, 0, 1)), (1 - w, leaf(0, 0, 0))])}))
                   for i, (v, w) in enumerate(zip(values, weights))])


def random_pr_tree(rng, depth, seq=()):
    """A random tree with perfect recall: information sets are named by the designer's own history plus
    one coarse cue drawn by chance, so equal names imply equal sequences."""
    if depth == 0 or rng.random() < 0.2:
        return leaf(F(rng.randint(0, 6), 4), F(rng.randint(0, 2), 2), rng.random() < 0.35)
    if rng.random() < 0.5:
        k = rng.randint(2, 3)
        ws = [rng.randint(1, 3) for _ in range(k)]
        cue = rng.randint(0, 1)
        return chance([(F(x, sum(ws)), random_pr_tree(rng, depth - 1, seq + (("cue", i % 2 if cue else 0),)))
                       for i, x in enumerate(ws)])
    I = ("I",) + seq
    return decide(I, {a: random_pr_tree(rng, depth - 1, seq + ((I, a),)) for a in ("a", "b")})


def main():
    rng = random.Random(8122026)
    # S1
    agree = sat_count = 0
    for _ in range(200):
        n = rng.randint(2, 4)
        clauses = [tuple(rng.choice((1, -1)) * rng.randint(1, n) for _ in range(rng.randint(1, 3)))
                   for _ in range(rng.randint(2, 6))]
        s = ds.solve({"stake": 1, "cap": 1, "lottery": False, "tree": sat_tree(clauses)})
        sat = satisfiable(clauses, n)
        assert (s["value"] == 0) == sat
        agree += 1; sat_count += sat
    print(f"S1 team design vs satisfiability: {agree}/200 random formulas agree ({sat_count} satisfiable)")
    # S2
    checked = 0
    while checked < 60:
        tree = random_pr_tree(rng, 4)
        root = ds.normalize(tree)
        if not ds.infosets(root) or ds._breakers_all(root, set()):
            continue
        for cap in (F(0), F(1, 5), F(1, 2)):
            spec = {"stake": F(2), "cap": cap, "lottery": True, "tree": tree}
            assert ds.sequence_form_value(spec) == ds.solve(spec)["value"]
        checked += 1
    print(f"S2 sequence-form LP equals enumerated program (1) on {checked} random perfect-recall trees x 3 caps")
    # S3
    vals, wts = [3, 4, 5, 6], [F(2, 5), F(3, 5), F(4, 5), F(1)]
    eps = F(1, 4) * F(7, 5)                       # total kept weight at most 7/5
    det = ds.solve({"stake": 1, "cap": eps, "lottery": False, "tree": knapsack_tree(vals, wts)})
    lot = ds.solve({"stake": 1, "cap": eps, "lottery": True, "tree": knapsack_tree(vals, wts)})
    best_keep = max(sum(v for v, k in zip(vals, ks) if k) for ks in product((0, 1), repeat=4)
                    if sum(w for w, k in zip(wts, ks) if k) <= F(7, 5))
    assert det["value"] == sum(vals) - best_keep
    print(f"S3 knapsack (capacity 7/5): deterministic optimum {det['value']} = total {sum(vals)} - best kept "
          f"value {best_keep}; with a public lottery {lot['value']}")
    # S5
    for M in (1, 10, 1000):
        tree = decide("A", {a: decide(("B",), {b: leaf(0 if (a, b) == ("y", "y") else (M if a == b else M + 1))
                                              for b in ("x", "y")}) for a in ("x", "y")})
        spec = {"stake": 1, "cap": 1, "lottery": False, "tree": tree}
        j, r, pol = ds.coordinate_descent(spec, policy={"A": "x", ("B",): "x"})
        assert j == M and ds.solve(spec)["value"] == 0
    print("S5 coordination: one-at-a-time exact improvement from (x,x) stays at cost M for M = 1, 10, 1000; "
          "the team optimum costs 0")


if __name__ == "__main__":
    main()
