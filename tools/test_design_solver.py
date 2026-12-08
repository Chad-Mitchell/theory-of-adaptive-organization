"""Tests for tools/design_solver.py: known answers in the repo, and agreement with brute force over every
complete deterministic policy on random finite trees, including team information that breaks recall."""
import itertools
import os
import random
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "theory", "design-solver-2026-12-08", "code"))
import design_solver as ds  # noqa: E402
import examples as ex  # noqa: E402


def test_item02_full_menu_reproduces_design_out():
    # theory/final-form-2026-12-07/code/design.out: best deterministic 19/32, lottery 31/64,
    # branches (19/32, 0, 0) and (1/4, 1/8, 1/8) at q = 1/2, certificate slope 11/4 (= 1 + lambda).
    s = ds.solve(ex.item02_spec())
    assert s["deterministic"][0] == F(19, 32)
    assert s["value"] == F(31, 64) and s["lambda"] == F(7, 4)
    rows = sorted((q, v) for q, (v, _) in s["mix"])
    assert rows == [(F(1, 2), (F(1, 4), F(1, 8), F(1, 8))), (F(1, 2), (F(19, 32), F(0), F(0)))]
    assert s["enumerated_infosets"] == []


def test_item02_reduced_menu_agrees():
    s = ds.solve(ex.item02_spec(reduced=True))
    assert s["value"] == F(31, 64) and s["deterministic"][0] == F(19, 32)


def test_infeasibility_certificate():
    tree = ds.chance([(F(1, 2), ds.leaf(0, 0, 1)),
                      (F(1, 2), ds.decide("x", {"a": ds.leaf(0, 0, 1), "b": ds.leaf(1, 0, 0)}))])
    s = ds.solve({"stake": 1, "cap": F(1, 3), "lottery": True, "tree": tree})
    assert s["value"] is None and s["infeasible"]["least_risk"] == F(1, 2)


def test_same_curve_different_hardware():
    assert ds.solve(ex.hardware_spec("A"))["value"] == 1      # ITEM_02_design.md:122
    assert ds.solve(ex.hardware_spec("B"))["value"] == 2


def test_cache_crossover_7_8_9():
    c = ds.solve(ex.cache_spec())                               # open-items NOTE.md:74
    assert c["value"] == 7
    assert [ds.solve(ex.cache_spec(force=k))["value"] for k in ("", "A", "ABC")] == [8, 7, 9]


def test_specialists_minimax_regret():
    for n in (2, 3, 4):                                         # ITEM_02_design.md:43
        r = ds.solve(ex.specialists_spec(n))
        assert r["value"] == 1 - F(1, n)
        assert sorted(q for q, _ in r["mix"]) == [F(1, n)] * n
        assert ds.solve(ex.specialists_spec(n, lottery=False))["value"] == 1


def test_hierarchy_pairing_6_vs_8():
    h = ds.solve(ex.hierarchy_spec())                           # open-items NOTE.md:27
    assert h["value"] == 6 and dict(h["deterministic"][2])["topology"] == "12|34"
    assert ds.solve(ex.hierarchy_spec("13|24"))["value"] == 8


def test_pooling_threshold():
    a, b = F(3, 8), F(1, 4)
    arch = {}
    for l in (F(1, 4), F(1, 2), F(5, 8)):
        p = ds.solve(ex.pooling_spec(a, b, l))
        assert p["value"] == min(2 * a, b + l)
        arch[l] = dict(p["deterministic"][2])["architecture"]
    assert arch[F(1, 4)] == "shared" and arch[F(5, 8)] == "private"


def test_swarm_team_optimum_not_self_enforcing():
    sw = ds.solve(ex.swarm_spec())
    pol = dict(sw["deterministic"][2])
    gains = ds.deviation_check(ex.swarm_spec(), pol, {I: I[0] for I in pol})
    assert sw["value"] == F(21, 64)
    assert max(gains.values()) > 0


def _random_tree(rng, depth, team_sets):
    if depth == 0 or rng.random() < 0.15:
        return ds.leaf(F(rng.randint(0, 6), 4), F(rng.randint(0, 3), 2), rng.random() < 0.3)
    if rng.random() < 0.45:
        k = rng.randint(2, 3)
        ws = [rng.randint(1, 4) for _ in range(k)]
        return ds.chance([(F(x, sum(ws)), _random_tree(rng, depth - 1, team_sets)) for x in ws])
    I = rng.choice(team_sets)   # names reused across the tree: arbitrary, often recall-breaking, information
    return ds.decide(I, {a: _random_tree(rng, depth - 1, team_sets) for a in ("a", "b")})


def _pair_lp(pts, cap):
    best = [j for r, j in pts if r <= cap]
    for r1, j1 in pts:
        for r2, j2 in pts:
            if r1 < cap < r2:
                q = (r2 - cap) / (r2 - r1)
                best.append(q * j1 + (1 - q) * j2)
    return min(best) if best else None


def test_random_trees_match_brute_force():
    rng = random.Random(20261208)
    checked = broke = 0
    while checked < 150:
        tree = _random_tree(rng, 4, [f"I{i}" for i in range(rng.randint(2, 5))])
        if "decide" not in str(tree):
            continue
        root = ds.normalize(tree)
        rows, enum = ds.all_rows(root)
        broke += bool(enum)
        brute = ds.brute_rows(root)
        assert sorted(v for v, _ in rows) == sorted(v for v, _ in brute)
        for v, wit in rows:   # every witness implements its row
            pol = dict(wit)
            full = {I: pol.get(I, next(iter(n[0]["actions"]))) for I, n in ds.infosets(root).items()}
            assert ds.evaluate(root, full) == v
        w = F(3, 2)
        for cap in (F(0), F(1, 4), F(1, 2), F(1)):
            det = [v[0] + w * v[1] for v, _ in brute if v[2] <= cap]
            assert ds.solve({"stake": w, "cap": cap, "lottery": False, "tree": tree})["value"] == \
                (min(det) if det else None)
            pts = [(v[2], v[0] + w * v[1]) for v, _ in brute]
            assert ds.solve({"stake": w, "cap": cap, "lottery": True, "tree": tree})["value"] == _pair_lp(pts, cap)
        checked += 1
    assert broke >= 20   # the recall-breaking (team) path was exercised


def test_robust_lp_against_grid_lotteries():
    rng = random.Random(7)
    for _ in range(25):
        n = rng.randint(2, 3)
        tree = ds.tasks([(f"t{t}", ds.decide("pick", {f"s{i}": ds.leaf(F(rng.randint(0, 8), 4))
                                                       for i in range(4)})) for t in range(n)])
        s = ds.solve({"stake": 1, "cap": 1, "lottery": True, "objective": "worst_cost", "tree": tree})
        rows = [v for v, _ in s["rows"]]
        mixval = max(sum(q * v[3 * t] for q, (v, _) in s["mix"]) for t in range(n))
        assert mixval == s["value"] and sum(q for q, _ in s["mix"]) == 1
        grid = 12
        for ws in itertools.product(range(grid + 1), repeat=len(rows)):
            if sum(ws) == grid:
                assert max(sum(F(x, grid) * v[3 * t] for x, v in zip(ws, rows)) for t in range(n)) >= s["value"]


def test_bounds_bracket_the_optimum():
    spec = ex.hierarchy_spec()
    exact = ds.solve(spec)["value"]
    j, r, _ = ds.coordinate_descent(spec)
    # one-set-at-a-time exact improvement from the default start stops at a person-by-person optimum that
    # still errs (risk 3/4 > cap 0): encoders and the root decoder must change together
    assert (r > spec["cap"]) or (j >= exact)
    assert r == F(3, 4)
    assert ds.relaxation_lower_bound({**spec, "lambdas": [0, 1, 10]}) <= exact


def _two_task_family():
    return ds.tasks([("t1", ds.decide("I", {"a": ds.leaf(0, 0, 0), "b": ds.leaf(4, 0, 1)})),
                     ("t2", ds.decide("I", {"a": ds.leaf(4, 0, 1), "b": ds.leaf(0, 0, 0)}))])


def test_family_infeasibility_lottery_farkas():
    # review B1: marginal least risks (0, 0) sit under the caps, yet no lottery meets both caps 2/5
    s = ds.solve({"stake": 1, "cap": {"t1": F(2, 5), "t2": F(2, 5)}, "lottery": True,
                  "objective": "worst_cost", "tree": _two_task_family()})
    inf = s["infeasible"]
    assert s["value"] is None and inf["least_risk_per_task"] == [0, 0]
    mu = inf["farkas_multiplier"]
    assert mu == {"t1": F(1, 2), "t2": F(1, 2)} and inf["margin"] == F(1, 10)


def test_family_infeasibility_deterministic_cap0():
    s = ds.solve({"stake": 1, "cap": {"t1": 0, "t2": 0}, "lottery": False,
                  "objective": "worst_cost", "tree": _two_task_family()})
    assert s["value"] is None
    assert sorted(s["infeasible"]["violated_task_per_row"]) == ["t1", "t2"]


def test_negative_stake_refused():
    import pytest
    with pytest.raises(ValueError):
        ds.solve({"stake": -1, "cap": 1, "lottery": False,
                  "tree": ds.decide("x", {"hi": ds.leaf(0, 10, 0), "lo": ds.leaf(0, 0, 0)})})


def test_frontier_can_be_exponential_with_recall():
    # Perfect recall, zero risk, path denominator n: the expected charge encodes the choice set, so all
    # 2**n (charge, loss, risk) rows are nondominated (found by the design-large review, astra2).
    n = 7
    tree = ds.chance([(F(1, n), ds.decide(str(i), {"A": ds.leaf(2**i, 0), "B": ds.leaf(0, 2**i)}))
                      for i in range(n)])
    out = ds.solve(dict(tree=tree, cap=0))
    assert not out["enumerated_infosets"] and len(out["rows"]) == 2**n
    assert out["value"] == F(2**n - 1, n)


def test_farkas_caps_negative_margin():
    # A feasible system (risk 0 under cap 2) has a negative minimax margin below -1; the helper must still return it.
    mu, margin = ds._farkas_caps([[F(0)]], [F(2)])
    assert mu == [1] and margin == -2
