"""PROVED-IN-CLASS: reproduce the finite path and interface certificates in NOTE.md."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from random import Random

from compact import design, differences, learn_pairs, load


def installations(n):
    p = list(range(n))
    Random(23).shuffle(p)
    spec = {"n": n, "lottery": True, "cap": "1/3", "incumbent": [0]*n,
            "tests": [{"scope": [p[0]], "mass": 1, "rows": [[0, 0, 0], [0, 0, 1]]}]}
    fees = spec["setup"] = []
    fees.append({"scope": [p[0]], "rows": [2, 0]})
    for i, j in zip(p, p[1:]):
        fees.append({"scope": [i, j], "rows": [0, 3, 3, 0]})
    # These are supplied on spurious pair scopes, in a different order than the path.
    for i in range(n):
        tag = F(1, 2**(i+5))
        fees.append({"scope": [i, (i+3) % n], "rows": [0, 0, tag, tag]})
    fees.append({"scope": [p[-1], p[0]], "rows": [0, 0, 0, F(1, 16)]})
    return spec


def main():
    small = load(json.loads(Path(__file__).with_name("service.json").read_text()))
    for k in (1, 2):
        ans = design(small, k)
        print(f"service: width {ans['width']}, cut {ans['cut']}, "
              f"[L,U]=[{ans['L']},{ans['U']}], public witness {ans['mix']}")
    m = 6
    pair = [(7, 0), (9, 3), (2, 11), (4, 8), (1, 6), (10, 5)]
    queries = 0

    def feedback(s):
        nonlocal queries
        queries += 1
        return sum(((1, 2), (2, 0))[int(i in s)][int(j in s)] for i, j in pair), 0

    terms = learn_pairs(2*m, feedback)
    modules = sorted(s for s in terms if len(s) == 2)
    assert modules == sorted(tuple(sorted(s)) for s in pair)
    assert all(terms[s] == (-3, 0) for s in modules)
    print(f"pair-promised exact probes: {queries}; recovered modules {modules}")
    n = 80
    spec = installations(n)
    model = load(spec)
    tag = sum(F(1, 2**(i+5)) for i in range(n))
    endpoints = [model.replay([b]*n) for b in (0, 1)]
    assert endpoints == [(2, 0), (tag+F(1, 16), 1)]
    value = (2*F(2, 3) + endpoints[1][0]/3)
    print(f"{n} installations: {1<<n} distinct setup charges, "
          f"{sum(len(t) for _, t in model.tables)} local rows")
    print(f"supplied pair scopes {len({tuple(sorted(s)) for s,_ in model.tables if len(s)==2})}; "
          f"nonzero pair coefficients {sum(len(s)==2 for s in differences(model))}")
    for public, k in product((False, True), (1, 2)):
        ans = design(load(dict(spec, lottery=public)), k)
        target = value if public else F(2)
        assert ans["L"] <= target == ans["U"]
        if k == 2:
            assert target == ans["L"]
        witnesses = [(str(w), sum(x), str(model.replay(x)[1])) for w, x in ans["mix"]]
        print(f"{'public' if public else 'pure'} width {ans['width']}, "
              f"cut {ans['cut']}, [L,U]=[{ans['L']},{ans['U']}], gap {ans['U']-ans['L']}; "
              f"(weight, installed ones, risk) {witnesses}")


if __name__ == "__main__":
    main()
