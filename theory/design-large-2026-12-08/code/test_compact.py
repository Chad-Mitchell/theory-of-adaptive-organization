"""PROVED-IN-CLASS checks. Run directly; the explicit tree is constructed only for small n."""
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path
from random import Random
import sys

from compact import design, differences, learn_pairs, load, ordering

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "theory/design-solver-2026-12-08/code"))
import design_solver as ds
from scaling_checks import knapsack_tree


def explicit(spec):
    """Translate the input experiment, without using the compact sums or their differences."""
    def pos(f, x):
        return int("".join(str(x[i]) for i in f["scope"]) or "0", 2)

    def install(x):
        if len(x) < spec["n"]:
            return ds.decide(str(len(x)), {str(b): install(x+(b,)) for b in (0, 1)})
        fee = sum(F(f["rows"][pos(f, x)]) for f in spec.get("setup", []))
        mass, branches = F(0), []
        for f in spec.get("tests", []):
            p = F(f["mass"])
            c, d, h = map(F, f["rows"][pos(f, x)])
            for prob, flag in ((p*h, 1), (p*(1-h), 0)):
                branches.append((prob, ds.leaf(fee+c, d, flag)))
            mass += p
        return ds.chance([*branches, (1-mass, ds.leaf(fee))])
    return install(())


def verify_mix(model, ans, tree=None, stake=1):
    if ans["U"] is None:
        assert not ans["mix"]
        return
    j = r = q = F(0)
    for w, x in ans["mix"]:
        assert w > 0 and len(x) == model.n and set(x) <= {0, 1}
        cost, hit = model.replay(x)
        if tree is not None:
            c, d, rt = ds.evaluate(tree, {str(i): str(v) for i, v in enumerate(x)})
            assert (c+stake*d, rt) == (cost, hit)
        j += w*cost
        r += w*hit
        q += w
    assert q == 1 and j == ans["U"] and r <= model.cap
    assert len(ans["mix"]) <= (2 if model.public else 1)


def random_spec(rng):
    n = rng.randrange(1, 5)
    spec = dict(n=n, stake=F(rng.randrange(4), 2), tests=[], setup=[])
    for i in range(5):
        s = rng.sample(range(n), rng.randrange(min(3, n)+1))
        keys = range(1 << len(s))
        if i < 2:
            spec["setup"].append(dict(scope=s, rows=[F(rng.randrange(-3, 5), 3) for _ in keys]))
        else:
            rows = [[rng.randrange(4), F(rng.randrange(3), 2), F(rng.randrange(4), 3)]
                    for _ in keys]
            spec["tests"].append(dict(scope=s, mass="1/4", rows=rows))
    return spec


def test_trees():
    rng = Random(486)
    count = cut_checks = infeasible = 0
    for _ in range(24):
        spec = random_spec(rng)
        model = load(spec)
        tree = explicit(spec)
        coeff = differences(model)
        for x in product((0, 1), repeat=model.n):
            terms = [v for s, v in coeff.items() if all(x[i] for i in s)]
            assert model.replay(x) == tuple(sum((p[i] for p in terms), F(0)) for i in (0, 1))
        for cap in (0, F(1, 3), 1):
            ref = ds.solve(dict(tree=tree, stake=spec["stake"], cap=cap, lottery=True))
            for public in (False, True):
                model = load(dict(spec, cap=cap, lottery=public))
                expected = ref["value"] if public else (
                    None if ref["deterministic"] is None else ref["deterministic"][0])
                exact = design(model, model.n-1)
                assert exact["L"] == exact["U"] == expected
                assert (exact["status"] == "infeasible") == (expected is None)
                if expected is None:
                    assert exact["lower_risk"] == ref["least_risk"][0] > cap
                    infeasible += 1
                verify_mix(model, exact, tree, spec["stake"])
                count += 1
                for k in (0, 1):
                    a = design(model, k)
                    assert a["width"] <= k and a["width"] == max(map(len, a["separators"]))
                    if a["status"] == "infeasible":
                        assert expected is None and cap < a["lower_risk"] <= ref["least_risk"][0]
                    elif expected is not None:
                        assert a["L"] <= expected
                        assert a["U"] is None or expected <= a["U"]
                    else:
                        assert a["U"] is None
                    verify_mix(model, a, tree, spec["stake"])
                    cut_checks += 1
    print(f"{count} exact tree comparisons ({infeasible} infeasible); "
          f"{cut_checks} reduced-width comparisons, with original tree replay")


def test_prior_case():
    v, h = (3, 4, 5, 6), [F(i, 5) for i in (2, 3, 4, 5)]
    cap = F(7, 20)
    spec = dict(n=4, cap=cap, tests=[dict(scope=[i], mass="1/4",
                rows=[[4*value, 0, 0], [0, 0, hit]]) for i, (value, hit) in enumerate(zip(v, h))])
    ref = ds.solve(dict(tree=knapsack_tree(v, h), cap=cap))
    pure = design(load(spec), 0)
    public = design(load(dict(spec, lottery=True)), 0)
    assert pure["U"] == pure["L"] == ref["deterministic"][0]
    assert public["U"] == public["L"] == ref["value"] < pure["U"]
    print(f"existing four-item tree: pure {pure['U']}, public {public['U']}")


def test_structure():
    # Opposite terms cancel even across reversed scopes. Risk alone keeps an edge.
    spec = dict(n=3, setup=[dict(scope=[0, 1], rows=[1, 2, 3, 5]),
                            dict(scope=[1, 0], rows=[0, -2, -1, -4])],
                tests=[dict(mass=1, scope=[2, 0], rows=[[0, 0, 0]]*3+[[0, 0, 1]])])
    m = load(spec)
    co = differences(m)
    assert co == {(): (1, 0), (0, 2): (0, 1)}
    assert learn_pairs(3, lambda s: m.replay([int(i in s) for i in range(3)])) == co
    # A pure three-way interaction is invisible at these probes.
    assert learn_pairs(3, lambda s: (int(len(s) == 3), 0)) == {}
    # Independently check the weighted forest criterion against all edge subsets.
    es = list(combinations(range(5), 2))
    fees = [9, 2, 5, 1, 8, 3, 7, 5, 4, 6]
    m = load(dict(n=5, setup=[dict(scope=e, rows=[0, 0, 0, f]) for e, f in zip(es, fees)]))
    ans = design(m, 1)
    weights = []
    for mask in product((0, 1), repeat=len(es)):
        subset = [e for b, e in zip(mask, es) if b]
        labels = list(range(5))
        for i, j in subset:
            left, right = labels[i], labels[j]
            if left == right:
                break
            labels = [left if v == right else v for v in labels]
        else:
            weights.append(sum(b*f for b, f in zip(mask, fees)))
    assert sum(f for e, f in zip(es, fees) if e not in ans["cut"]) == max(weights)
    # The supplied star-center-first order is wide; leaf peeling needs only one neighbor.
    star = [(0, i) for i in range(1, 8)]
    assert ordering(8, star, 1, range(8)) is None and ordering(8, star, 1)
    print("mixed differences, risk-only edge, probe limitation, maximum-weight forest: OK")


def test_risk():
    delta = F(1, 10**20)
    spec = dict(n=2, cap=0, tests=[dict(scope=[0, 1], mass=1,
                rows=[[0, 0, 0]]*3+[[0, 0, delta]])],
                setup=[dict(scope=[i], rows=[1, 0]) for i in (0, 1)])
    a = design(load(spec), 0)
    assert a["status"] == "no upper witness" and a["L"] == 0
    m = load(dict(spec, lottery=True, cap=delta/2, incumbent=[0, 1]))
    a = design(m, 0)
    assert a["L"] == 0 and a["U"] == F(1, 2)
    verify_mix(m, a)
    assert design(m, 1)["L"] == a["U"]
    m = load(dict(n=2, tests=[dict(scope=[], mass=1, rows=[[0, 1, "1/8"]])], cap=0))
    a = design(m, 0)
    assert a["status"] == "infeasible" and a["lower_risk"] == F(1, 8)
    # Empty experiment, zero-mass tests, inactive sites and slack cap.
    m = load(dict(n=3, tests=[dict(scope=[2], mass=0, rows=[[1, 1, 1]]*2)]))
    a = design(m, 0)
    assert a["L"] == a["U"] == 0
    assert len(a["mix"][0][1]) == 3
    print("binding/empty/slack caps, unsafe optimistic plan, public repair: OK")


def test_format():
    good = json.loads(Path(__file__).with_name("service.json").read_text())
    for fields in (dict(stake=0.1), dict(cap="3/2"), dict(lottery=1), dict(order=[0, 0, 2]),
                   dict(incumbent=[0, 1]), dict(setup=[dict(scope=[1, 1], rows=[0]*4)]),
                   dict(tests=[dict(mass=2, scope=[], rows=[[0, 0, 0]])]),
                   dict(tests=[dict(mass=1, scope=[], rows=[[0, 0, 2]])]),
                   dict(setup=[dict(scope=[0], rows=[0])]), dict(private=True)):
        try:
            load(dict(good, **fields))
        except ValueError:
            continue
        raise AssertionError(fields)
    print("input validation: OK")


def test_stability():
    from stability import stable_spec

    team = [dict(scope=[0, 1], rows=[1, 3, 3, 0])]
    aligned = design(load(stable_spec(2, team, [team, team])), 1)
    own = [[dict(scope=[i], rows=[0, 1])] for i in (0, 1)]
    selfish = design(load(stable_spec(2, team, own)), 1)
    assert aligned["L"] == aligned["U"] == 0 and aligned["mix"][0][1] == (1, 1)
    assert selfish["L"] == selfish["U"] == 1 and selfish["mix"][0][1] == (0, 0)
    opposed = [[dict(scope=[0, 1], rows=t)] for t in ([0, 1, 1, 0], [1, 0, 0, 1])]
    absent = design(load(stable_spec(2, team, opposed)), 1)
    assert absent["status"] == "infeasible" and absent["lower_risk"] == F(1, 2)
    print("best stable pure team cost: aligned 0, private 1; opposed: no stable pure profile")


def test_frontier():
    n = 7
    tree = ds.chance([(F(1, n), ds.decide(str(i), {"A": ds.leaf(2**i, 0),
                                                   "B": ds.leaf(0, 2**i)})) for i in range(n)])
    out = ds.solve(dict(tree=tree, cap=0))
    assert not out["enumerated_infosets"] and len(out["rows"]) == 2**n
    assert out["least_risk"] == [0] and out["value"] == F(2**n-1, n)
    print(f"perfect recall, zero risk: {len(out['rows'])} nondominated triples for {n} sites")


def test_order_limits():
    edges = list(product(range(3), range(3, 6))) + [(1, 2)]
    assert ordering(6, edges, 3) is None
    order, bags = ordering(6, edges, 3, [3, 4, 5, 0, 1, 2])
    assert [len(b) for b in bags] == [3, 3, 3, 2, 1, 0]
    fees = [dict(scope=[], rows=[1]), dict(scope=[1], rows=[0, 1])]
    fees += [dict(scope=[i], rows=[0, "-1/2"]) for i in (0, 2)]
    fees += [dict(scope=s, rows=[0, 0, 0, f]) for s, f in [([0, 2], 1), ([0, 1], 2), ([1, 2], 2)]]
    model = load(dict(n=3, setup=fees))
    a = design(model, 1)
    assert a["cut"] == [(0, 2)] and a["U"] == 1
    other = design(load(dict(n=3, setup=fees[:-1])), 1)
    assert model.replay(other["mix"][0][1])[0] == design(model, 2)["U"] == F(1, 2)
    print("order heuristic misses width 3; smallest residual need not give smallest regret: OK")


def test_prices():
    rng = Random(621)
    checked = 0
    for _ in range(12):
        spec = random_spec(rng)
        for cap in (F(1, 4), F(1, 2), F(1)):
            m = load(dict(spec, lottery=True, cap=cap))
            coeff = differences(m)
            for k in (0, 1, m.n-1):
                a = design(m, k)
                if a["status"] == "infeasible":
                    continue
                p = a["lower_price"]
                (lj, _), (lr, _) = a["residual"]
                assert p >= 0
                penalties = []
                for x in product((0, 1), repeat=m.n):
                    j, r = m.replay(x)
                    for s in a["cut"]:
                        if all(x[i] for i in s):
                            j -= coeff[s][0]
                            r -= coeff[s][1]
                    penalties.append(lj+j+p*(r+lr-cap))
                assert min(penalties) == a["L"]
                checked += 1
    print(f"{checked} public lower-bound prices independently checked against all small builds")


if __name__ == "__main__":
    test_trees()
    test_prior_case()
    test_structure()
    test_risk()
    test_format()
    test_stability()
    test_frontier()
    test_order_limits()
    test_prices()
