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
    for n in (2, 3):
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
