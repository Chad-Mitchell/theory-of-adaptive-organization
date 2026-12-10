"""Tests for tools/strategic_design.py and the deviation_check fix (9 Dec 2026). Independent checks: brute
force over complete policies with design_solver.deviation_check, obedient_lp.brute_force (vertex
enumeration), and closed forms."""
import os
import random
import sys
from fractions import Fraction as F
from itertools import product

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import design_solver as ds  # noqa: E402
import obedient_lp as ol  # noqa: E402
import strategic_design as sd  # noqa: E402
from design_solver import chance, decide, leaf  # noqa: E402


def stay_enter():
    """A: stay or enter; after entry B blocks or allows. Team costs 0,1,2; A's own costs 1,2,0; B's 0,1,0."""
    t = decide("A", {"stay": leaf(0, 0, 0, {"A": (1, 0), "B": (0, 0)}),
                     "enter": decide("B", {"block": leaf(1, 0, 0, {"A": (2, 0), "B": (1, 0)}),
                                           "allow": leaf(2, 0, 0, {"A": (0, 0), "B": (0, 0)})})})
    return {"stake": 1, "cap": 1, "tree": t}


AG = {"A": "A", "B": "B"}


def test_partial_witness_refused_and_range():
    spec = stay_enter()
    wit = dict(ds.solve(dict(spec, lottery=False))["deterministic"][2])
    assert wit == {"A": "stay"}                      # the team witness omits B's unreached rule
    with pytest.raises(ValueError):
        ds.deviation_check(spec, wit, AG)
    assert ds.deviation_check(spec, {"A": "stay", "B": "block"}, AG)["A"] == 0
    assert ds.deviation_check(spec, {"A": "stay", "B": "allow"}, AG)["A"] == 1
    assert ds.deviation_range(spec, wit, AG)["A"] == (0, 1)
    with pytest.raises(ValueError):
        ds.deviation_check(spec, {"A": "stay", "B": "block"}, {"A": "A"})


def test_noncredible_threat_is_allowed():
    """Documented limit: plan-level obedience accepts B's untested threat to block, although B itself
    prefers to allow once A has entered."""
    spec = stay_enter()
    out = sd.design(spec, AG, "deterministic", ("A", "B"))
    assert out["value"] == 0
    (prof,) = out["x"]
    plans = out["plans"]
    assert dict(plans["B"][int(prof[1])]) == {"B": "block"}


def test_one_seat_reversal():
    """Team costs 0,1, private costs 1,0: followers get 0, a self-interested seat only 1 (Astra aim run)."""
    spec = {"stake": 1, "cap": 1, "tree": decide("s", {"x": leaf(0, 0, 0, {"S": (1, 0)}),
                                                      "y": leaf(1, 0, 0, {"S": (0, 0)})})}
    for dev in ("deterministic", "public", "mediator"):
        assert sd.design(spec, {"s": "S"}, dev, ())["value"] == 0
        assert sd.design(spec, {"s": "S"}, dev, ("S",))["value"] == 1


def _rand_tree(rng, depth, labels, parties):
    if depth == 0:
        acc = {p: (F(rng.randint(0, 3)), F(rng.randint(0, 2), 2)) for p in parties}
        return leaf(F(rng.randint(0, 4), 2), F(rng.randint(0, 2), 2), int(rng.random() < 0.3), acc)
    if rng.random() < 0.3:
        a = F(rng.randint(1, 3), 4)
        return chance([[a, _rand_tree(rng, depth - 1, labels, parties)],
                       [1 - a, _rand_tree(rng, depth - 1, labels, parties)]])
    I = rng.choice(labels)
    return decide(I, {"x": _rand_tree(rng, depth - 1, labels, parties),
                      "y": _rand_tree(rng, depth - 1, labels, parties)})


def _pair_lp(pts, cap):
    best = [j for r, j in pts if r <= cap]
    for (r1, j1), (r2, j2) in product(pts, pts):
        if r1 <= cap < r2:
            t = (cap - r1) / (r2 - r1)
            best.append((1 - t) * j1 + t * j2)
    return min(best) if best else None


def test_random_trees_against_brute_force():
    rng = random.Random(20261209)
    checked = 0
    while checked < 25:
        labels = ["A1", "A2", "B1", "B2"][: rng.randint(2, 4)]
        tree = _rand_tree(rng, 3, labels, ["A", "B"])
        spec = {"stake": F(3, 2), "cap": F(rng.randint(0, 4), 4), "tree": tree}
        root = ds.normalize(tree)
        sets = ds.infosets(root)
        if len(sets) < 2:
            continue
        ag = {I: I[0] for I in sets}
        names = sorted(sets, key=str)
        w = spec["stake"]; cap = spec["cap"]
        rows, ne_rows = [], []
        for combo in product(*[sorted(sets[I][0]["actions"]) for I in names]):
            pol = dict(zip(names, combo))
            c, d, r = ds.evaluate(root, pol)
            rows.append((r, c + w * d))
            if all(g == 0 for g in ds.deviation_check(spec, pol, ag).values()):
                ne_rows.append((r, c + w * d))
        team_lot = ds.solve(dict(spec, lottery=True))["value"]
        assert sd.design(spec, ag, "mediator", ()).get("value") == team_lot == _pair_lp(rows, cap)
        det = [j for r, j in rows if r <= cap]
        assert sd.design(spec, ag, "deterministic", ()).get("value") == (min(det) if det else None)
        S = tuple(sorted(set(ag.values())))
        det_ne = [j for r, j in ne_rows if r <= cap]
        assert sd.design(spec, ag, "deterministic", S).get("value") == (min(det_ne) if det_ne else None)
        assert sd.design(spec, ag, "public", S).get("value") == (_pair_lp(ne_rows, cap) if ne_rows else None)
        med = sd.design(spec, ag, "mediator", S)
        game, _ = sd.compile_game(spec, ag)
        if len(game["profiles"]) <= 6:      # vertex enumeration is exponential; small tables only
            assert med.get("value") == ol.brute_force(dict(game, strategic=list(S), cap=cap))
        ol.check(dict(game, strategic=list(S), cap=cap), med["x"]) if "x" in med else None
        # ordering
        vals = {(d_, s_): sd.design(spec, ag, d_, s_).get("value")
                for d_ in ("deterministic", "public", "mediator") for s_ in ((), S)}
        big = F(10**9)
        g = {k: (big if v is None else v) for k, v in vals.items()}
        for s_ in ((), S):
            assert g[("mediator", s_)] <= g[("public", s_)] <= g[("deterministic", s_)]
        for d_ in ("deterministic", "public", "mediator"):
            assert g[(d_, ())] <= g[(d_, S)]
        checked += 1


def test_volunteer_mediator_closed_form():
    """n seats, own cost rho to volunteer, own loss 1 if nobody does; the designer pays 1 per volunteer and
    nothing for a lapse. Best obedient mediator: nobody with prob q* = (n-1)rho/(n-rho), else one seat
    uniformly (derivation: a seat told to wait obeys iff P(nobody | wait) <= rho)."""
    for n in (2, 3, 4):
        for rho in (F(1, 10), F(1, 4), F(1, 2), F(3, 4)):
            P = [f"s{i}" for i in range(n)]
            g = ol.game(P, {p: ["go", "wait"] for p in P},
                        J=lambda a: sum(1 for p in P if a[p] == "go"),
                        K=lambda a: {p: (rho if a[p] == "go" else 0) + (1 if all(a[q] == "wait" for q in P) else 0)
                                     for p in P}, strategic=P)
            qs = (n - 1) * rho / (n - rho)
            assert ol.solve(g)["value"] == 1 - qs
            if n == 2:
                assert ol.brute_force(g) == 1 - qs


def test_private_bounds():
    """Two separate parts must both act or the run is ruined; acting costs 1 each. No common draw: the
    exact private-coin value 2*sqrt(1-eps) is irrational and lies strictly inside the bracket."""
    t = decide("A", {"act": decide("B", {"act": leaf(2, 0, 0), "no": leaf(1, 0, 1)}),
                     "no": decide("B", {"act": leaf(1, 0, 1), "no": leaf(0, 0, 1)})})
    spec = {"stake": 1, "cap": F(1, 2), "tree": t}
    b = sd.design(spec, {"A": "A", "B": "B"}, "private")
    assert (b["lower"], b["upper"], b["exact"]) == (1, 2, False)
    assert 1 < 2 * (0.5 ** 0.5) < 2
    b0 = sd.design(dict(spec, cap=1), {"A": "A", "B": "B"}, "private")
    assert b0["exact"] and b0["value"] == 0


def _vol_tree(rhos):
    """Two seats decide at once (seat 1 does not see seat 0); a volunteer pays rho_i; both lose 1 if nobody
    goes; the designer pays 1 per volunteer."""
    def lf(a0, a1):
        go = [a0 == "go", a1 == "go"]
        nobody = not any(go)
        acc = {f"s{i}": (rhos[i] if go[i] else 0, 1 if nobody else 0) for i in range(2)}
        return leaf(sum(go), 0, 0, acc)
    t = decide("s0", {a0: decide("s1", {a1: lf(a0, a1) for a1 in ("go", "wait")}) for a0 in ("go", "wait")})
    return {"stake": 1, "cap": 1, "tree": t}


def test_devices_separate_end_to_end():
    """Mediator strictly below public (volunteers, rho = 1/2: 2/3 vs 1); public strictly below
    deterministic (a coordination game with a cap: 1 vs 2)."""
    spec = _vol_tree([F(1, 2), F(1, 2)]); ag = {"s0": "s0", "s1": "s1"}; S = ["s0", "s1"]
    assert sd.design(spec, ag, "mediator", S)["value"] == F(2, 3)
    assert sd.design(spec, ag, "public", S)["value"] == 1
    assert sd.design(spec, ag, "deterministic", S)["value"] == 1

    def lf(a, b):
        K = 0 if a == b else 1
        J, r = {("x", "x"): (0, 1), ("y", "y"): (2, 0)}.get((a, b), (5, 1))
        return leaf(J, 0, r, {"A": (K, 0), "B": (K, 0)})
    t = decide("A", {a: decide("B", {b: lf(a, b) for b in "xy"}) for a in "xy"})
    spec = {"stake": 1, "cap": F(1, 2), "tree": t}
    assert sd.design(spec, AG, "deterministic", ["A", "B"])["value"] == 2
    assert sd.design(spec, AG, "public", ["A", "B"])["value"] == 1
    assert sd.design(spec, AG, "mediator", ["A", "B"])["value"] <= 1


def test_heterogeneous_volunteers_beat_uniform_formula():
    """Ratios 1/4 and 3/4: the uniform formula at rho = 1/4 gives 6/7; the exact optimum is 10/13
    (nobody, only seat 0, only seat 1 with 3/13, 1/13, 9/13)."""
    spec = _vol_tree([F(1, 4), F(3, 4)])
    out = sd.design(spec, {"s0": "s0", "s1": "s1"}, "mediator", ["s0", "s1"])
    assert out["value"] == F(10, 13)
    assert 1 - F(1, 4) / (2 - F(1, 4)) == F(6, 7)


def test_public_interim_cap_is_per_profile():
    """Ruin iff the two bits agree; cap 1/2 interim. A public draw shows the whole profile, so a drawn
    agreeing profile has certain ruin: public 1. A mediator tells each only its own bit: 1/2."""
    t = decide("A", {a: decide("B", {b: leaf(0 if a == b else 1, 0, 1 if a == b else 0) for b in "01"})
                     for a in "01"})
    spec = {"stake": 1, "cap": F(1, 2), "tree": t}
    assert sd.design(spec, AG, "public", [], cap_kind="interim")["value"] == 1
    assert sd.design(spec, AG, "mediator", [], cap_kind="interim")["value"] == F(1, 2)
    assert sd.design(spec, AG, "public", [], cap_kind="ex_ante")["value"] == F(1, 2)


def test_contract_edges():
    # a party with no decision but an account and an outside option is checked
    t = decide("A", {"only": leaf(0, 0, 0, {"A": (0, 0), "B": (2, 0)})})
    spec = {"stake": 1, "cap": 1, "tree": t}
    for dev in ("deterministic", "public", "mediator"):
        assert sd.design(spec, {"A": "A"}, dev, [], outside={"B": 1}).get("infeasible")
    with pytest.raises(ValueError):
        sd.design(spec, {"A": "A"}, "mediator", [], outside={"Bee": 1})
    # interim cap with no choice at all: certain ruin, cap 0 is infeasible
    spec0 = {"stake": 1, "cap": 0, "tree": chance([[F(1), leaf(0, 0, 1)]])}
    for dev in ("deterministic", "public", "mediator"):
        assert sd.design(spec0, {}, dev, [], cap_kind="interim").get("infeasible")
    # one chooser: the mediator value is exact (an iterator is accepted); an outside option makes a
    # coin strictly better than any pure plan
    t = decide("A", {"a": leaf(0, 0, 0, {"A": (2, 0)}), "b": leaf(2, 0, 0, {"A": (0, 0)})})
    spec = {"stake": 1, "cap": 1, "tree": t}
    b = sd.private_bounds(spec, {"A": "A"}, iter(["A"]))
    assert b["exact"] and b["value"] == 2
    b = sd.private_bounds(spec, {"A": "A"}, [], outside={"A": 1})
    assert b["exact"] and b["value"] == 1
    assert sd.design(spec, {"A": "A"}, "deterministic", [], outside={"A": 1})["value"] == 2
    # mixed action labels; per-party stakes agree between solver and checker; negative stakes refused
    t = decide("A", {0: leaf(1, 0, 0, {"A": (0, 1)}), "stop": leaf(0, 0, 0, {"A": (1, 0)})})
    spec = {"stake": 0, "cap": 1, "tree": t}
    out = sd.design(spec, {"A": "A"}, "deterministic", ["A"], stakes={"A": 2})
    plan = dict(out["plans"]["A"][int(next(iter(out["x"]))[0])])
    assert plan == {"A": "stop"}
    assert ds.deviation_check(spec, plan, {"A": "A"}, stakes={"A": 2}) == {"A": 0}
    with pytest.raises(ValueError):
        ds.deviation_check(spec, plan, {"A": "A"}, stakes={"A": -1})
    # an own reached entry left out is refused; the range covers its completions
    t = decide("A", {"x": leaf(0, 0, 0, {"A": (0, 0)}), "y": leaf(0, 0, 0, {"A": (1, 0)})})
    spec = {"stake": 1, "cap": 1, "tree": t}
    with pytest.raises(ValueError):
        ds.deviation_check(spec, {}, {"A": "A"})
    assert ds.deviation_range(spec, {}, {"A": "A"})["A"] == (0, 1)


def test_deviation_check_validates_actions_and_stakes():
    """Review of 9 Dec 2026: an entry whose action is not on the menu, an unknown information set or a
    misspelled stake key is refused, and a party that only holds an account has gain 0."""
    spec = stay_enter()
    with pytest.raises(ValueError):
        ds.deviation_check(spec, {"A": "stay", "B": "bogus"}, AG)
    with pytest.raises(ValueError):
        ds.deviation_check(spec, {"A": "stay", "B": "block", "Z": "x"}, AG)
    with pytest.raises(ValueError):
        ds.deviation_range(spec, {"A": "stay", "B": "bogus"}, AG)
    with pytest.raises(ValueError):
        ds.deviation_check(spec, {"A": "stay", "B": "block"}, AG, stakes={"AA": 1})
    t = decide("A", {"x": leaf(0, 0, 0, {"A": (1, 0), "P": (5, 0)}), "y": leaf(1, 0, 0, {"A": (0, 0), "P": (0, 0)})})
    g = ds.deviation_check({"stake": 1, "cap": 1, "tree": t}, {"A": "x"}, {"A": "A"})
    assert g == {"A": 1, "P": 0}                      # P has an account but no move
    r = ds.deviation_range({"stake": 1, "cap": 1, "tree": t}, {}, {"A": "A"})
    assert r["P"] == (0, 0)


def test_design_validates_settings_and_stakes():
    spec = stay_enter()
    with pytest.raises(ValueError):
        sd.design(spec, AG, "deterministic", (), cap_kind="typo")
    with pytest.raises(ValueError):
        sd.design(dict(spec, objective="worst_regret"), AG, "mediator", ())
    with pytest.raises(ValueError):
        sd.design(spec, AG, "mediator", (), stakes={"A": -1})


def test_private_value_exact_when_mediator_witness_is_independent():
    """Matching pennies with constant designer cost 1: the optimal mediator distribution is two independent
    fair coins, so the private value is exact (1), not just a bracket."""
    t = decide("A", {a: decide("B", {b: leaf(1, 0, 0, {"A": (0 if a == b else 1, 0), "B": (1 if a == b else 0, 0)})
                                     for b in ("h", "t")}) for a in ("h", "t")})
    spec = {"stake": 1, "cap": 1, "tree": t}
    out = sd.design(spec, AG, "private", ("A", "B"))
    assert out["exact"] and out["value"] == 1


def aligned_coordination():
    """Acceptance test 3: an aligned game with a bad strict equilibrium. Two parties choose a or b without
    seeing each other. Team charge 0 at (a, a), 2 at (b, b), 4 on a mismatch; each party pays half of
    every charge (aligned shares, CORE.md:78; with no cap, every private cost is half the team cost)."""
    J = {("a", "a"): 0, ("b", "b"): 2, ("a", "b"): 4, ("b", "a"): 4}

    def lf(x, y):
        c = F(J[(x, y)])
        return leaf(c, 0, 0, {"P": (c / 2, 0), "Q": (c / 2, 0)})
    t = decide("p", {x: decide("q", {y: lf(x, y) for y in "ab"}) for x in "ab"})
    return {"stake": 1, "cap": None, "tree": t}


def test_aligned_game_with_bad_strict_equilibrium():
    spec, ag = aligned_coordination(), {"p": "P", "q": "Q"}
    team = sd.design(spec, ag, "mediator", ())["value"]
    selfish = sd.design(spec, ag, "mediator", ("P", "Q"))
    assert team == selfish["value"] == 0                  # aligned shares: the incentive gap is zero
    assert sd.design(spec, ag, "deterministic", ("P", "Q"))["value"] == 0
    game, plans = sd.compile_game(spec, ag)
    nash = [q for q in game["profiles"] if sd.pure_nash(game, q, ["P", "Q"])]
    assert sorted(q["J"] for q in nash) == [0, 2]         # (a, a) and the bad (b, b)
    bad = [q for q in nash if q["J"] == 2][0]
    # (b, b) is STRICT: each party loses 1 by switching alone (own cost 2 instead of 1)
    idx = {tuple(q["a"][i] for i in game["players"]): q for q in game["profiles"]}
    for pos, i in enumerate(game["players"]):
        for s2 in game["actions"][i]:
            alt = [bad["a"][j] for j in game["players"]]
            if s2 == alt[pos]:
                continue
            alt[pos] = s2
            assert idx[tuple(alt)]["K"][i] > bad["K"][i]
    # worst obedient (correlated) value: the same program with J negated (strategic_design.py:62-63)
    neg = dict(game, profiles=[dict(q, J=-q["J"]) for q in game["profiles"]], strategic=["P", "Q"], cap=None)
    res = ol.solve(neg)
    worst = -res["value"]
    assert worst == F(8, 3)                               # the mixed equilibrium (1/3 on a each) is worse still
    x = res["x"]
    assert x == {("0", "0"): F(1, 9), ("0", "1"): F(2, 9), ("1", "0"): F(2, 9), ("1", "1"): F(4, 9)}
    assert ol.check(dict(game, strategic=["P", "Q"], cap=None), x)    # obedient under the true costs
    # so "the team optimum is an equilibrium" holds and "every equilibrium implements it" is false: the
    # LP's zero gap certifies the best obedient point only (README.md:15 "worse such points can remain")
