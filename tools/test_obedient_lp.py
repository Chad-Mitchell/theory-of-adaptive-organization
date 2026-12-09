"""Tests for tools/obedient_lp.py: textbook correlated-equilibrium answers, the three cap forms, agreement
with the public-lottery program of design_solver when every party follows, and agreement with brute-force
vertex enumeration on small random games."""
import os
import random
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import obedient_lp as ol  # noqa: E402
from design_solver import _hull_single_cap  # noqa: E402

U = {("C", "C"): (6, 6), ("C", "D"): (2, 7), ("D", "C"): (7, 2), ("D", "D"): (0, 0)}
MP = {("0", "0"): (1, -1), ("0", "1"): (-1, 1), ("1", "0"): (-1, 1), ("1", "1"): (1, -1)}


def _chicken(strategic):
    return ol.game(["1", "2"], {"1": ["C", "D"], "2": ["C", "D"]},
                   J=lambda a: -sum(U[(a["1"], a["2"])]),
                   K=lambda a: {"1": -U[(a["1"], a["2"])][0], "2": -U[(a["1"], a["2"])][1]},
                   strategic=strategic)


def test_chicken_best_correlated_welfare():
    # Aumann (1974) chicken: best correlated equilibrium welfare 21/2; team optimum 12.
    s = ol.solve(_chicken(["1", "2"]))
    ol.check(_chicken(["1", "2"]), s["x"])
    assert s["value"] == F(-21, 2) and ol.brute_force(_chicken(["1", "2"])) == F(-21, 2)
    assert ol.solve(_chicken([]))["value"] == -12


def test_matching_pennies_cap_forms():
    mp = ol.game(["R", "C"], {"R": ["0", "1"], "C": ["0", "1"]}, J=lambda a: 0,
                 K=lambda a: {"R": -MP[(a["R"], a["C"])][0], "C": -MP[(a["R"], a["C"])][1]},
                 r=lambda a: 1 if (a["R"], a["C"]) == ("0", "0") else 0, strategic=["R", "C"], cap=F(1, 4))
    for kind in ("ex_ante", "interim", "per_branch"):
        out = ol.solve(dict(mp, cap_kind=kind))
        assert out.get("infeasible", False) == (kind != "ex_ante")
        assert (ol.brute_force(dict(mp, cap_kind=kind)) is None) == (kind != "ex_ante")


def test_followers_equal_lottery_program():
    rows = [(F(0), F(5)), (F(1, 2), F(2)), (F(1), F(0)), (F(1, 4), F(4))]
    fol = {"players": ["d"], "actions": {"d": ["u0", "u1", "u2", "u3"]}, "cap": F(1, 3),
           "profiles": [{"a": {"d": f"u{k}"}, "J": j, "r": r, "K": {"d": j}} for k, (r, j) in enumerate(rows)]}
    hull = _hull_single_cap([(r, j, k) for k, (r, j) in enumerate(rows)], F(1, 3))
    assert ol.solve(fol)["value"] == hull[0]


def test_random_games_agree_with_brute_force():
    rng = random.Random(7)
    for _ in range(25):
        tab = {(x, y): (rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(0, 1))
               for x in "ab" for y in "ab"}
        cap = rng.choice([None, F(1, 2)])
        kind = rng.choice(["ex_ante", "interim", "per_branch"])
        strat = rng.choice([["1", "2"], ["1"], []])
        g = ol.game(["1", "2"], {"1": ["a", "b"], "2": ["a", "b"]},
                    J=lambda d: tab[(d["1"], d["2"])][0],
                    K=lambda d: {"1": tab[(d["1"], d["2"])][1], "2": tab[(d["1"], d["2"])][2]},
                    r=lambda d: tab[(d["1"], d["2"])][3], strategic=strat, cap=cap, cap_kind=kind)
        s = ol.solve(g)
        b = ol.brute_force(g)
        if s.get("infeasible"):
            assert b is None
        else:
            ol.check(g, s["x"])
            assert s["value"] == b


def _one(strategic, **kw):
    return {"players": ["d"], "actions": {"d": ["safe", "unsafe"]}, "strategic": strategic,
            "profiles": [{"a": {"d": "safe"}, "J": 10, "r": 0, "K": {"d": 10}},
                         {"a": {"d": "unsafe"}, "J": 0, "r": 1, "K": {"d": 0}}], **kw}


def test_interim_cap_and_participation_bind_followers():
    # Review finding (grok-4.7 and Astra, 9 Dec 2026): these rows were built for strategic parts only.
    for kind in ("ex_ante", "interim", "per_branch"):
        assert ol.solve(_one([], cap=0, cap_kind=kind))["value"] == 10
    assert ol.solve(_one([], cap=0, outside={"d": 5})).get("infeasible")
    assert ol.solve(_one([], cap=0, outside={"d": 5})) == ol.solve(_one(["d"], cap=0, outside={"d": 5}))


def test_unknown_cap_kind_and_off_support_mass_rejected():
    import pytest
    with pytest.raises(ValueError):
        ol.solve(_one([], cap=0, cap_kind="exante"))
    with pytest.raises(AssertionError):
        ol.check(_one([], cap=0, cap_kind="per_branch"), {("safe",): F(1), ("unsafe",): F(1)})
    with pytest.raises(AssertionError):     # a non-tuple key must not slip past the mass check
        ol.check(_one([]), {("safe",): F(1), "safe": F(1)})
