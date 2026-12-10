"""Tests for tools/model_error.py (9 Dec 2026): random perturbations stay inside both brackets; the
sharpness examples; what fails without uniform coverage; the two-world 'cannot tell' witness."""
import os
import random
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import design_solver as ds  # noqa: E402
import model_error as me  # noqa: E402
from design_solver import chance, decide, leaf  # noqa: E402


def _rand(rng, depth, labels):
    if depth == 0:
        return leaf(F(rng.randint(0, 6), 2), F(rng.randint(0, 4), 4), int(rng.random() < 0.4))
    if rng.random() < 0.4:
        a = F(rng.randint(1, 3), 4)
        return chance([[a, _rand(rng, depth - 1, labels)], [1 - a, _rand(rng, depth - 1, labels)]])
    return decide(rng.choice(labels), {"x": _rand(rng, depth - 1, labels), "y": _rand(rng, depth - 1, labels)})


def _perturb(n, rng, bC, eta):
    if "leaf" in n:
        lf = n["leaf"]
        return leaf(lf["charge"] + F(rng.randint(-4, 4), 4) * bC, lf["loss"], lf["ruin"])
    if "chance" in n:
        (p, a), (q, b) = n["chance"]
        p2 = min(max(p + F(rng.randint(-4, 4), 4) * eta, F(0)), F(1))
        return chance([[p2, _perturb(a, rng, bC, eta)], [1 - p2, _perturb(b, rng, bC, eta)]])
    return decide(n["decide"], {k: _perturb(c, rng, bC, eta) for k, c in n["actions"].items()})


def test_random_worlds_inside_brackets():
    rng = random.Random(91209)
    n = 0
    for _ in range(150):
        tree = ds.normalize(_rand(rng, 4, ["A", "B", "C"]))
        for lottery in (False, True):
            spec = {"stake": 1, "cap": F(rng.randint(1, 6), 8), "tree": tree, "lottery": lottery}
            bC, eta = F(1, 8), F(1, 16)
            dJ, dr = me.tv_radii(spec, eta, bC)
            cs, cl = me.cap_shift(spec, dJ, dr), me.clipped(spec, dJ, dr)
            true = dict(spec, tree=ds.normalize(_perturb(tree, rng, bC, eta)))
            v = ds.solve(true).get("value")
            if cs["lower"] is None:
                assert v is None
                continue
            assert cs["lower"] <= cl["lower"]
            if cs["upper"] is not None:
                assert cl["upper"] is not None and cl["upper"] <= cs["upper"]
                assert v is not None and v <= cl["upper"]
                # the witness, replayed in the true world, is safe and within its promise
                c = r = F(0)
                for q, pol in cs["witness"]:
                    vc, vl, vr = ds.evaluate(ds.normalize(true["tree"]), pol)
                    c += q * (vc + vl); r += q * vr
                assert r <= spec["cap"] and c <= cs["upper"]
            if v is not None:
                assert cl["lower"] <= v
            n += 1
    assert n > 200


def _rows_tree(rows):
    """A build choice followed by a ruin coin: rows (J, r)."""
    acts = {}
    for k, (j, r) in enumerate(rows):
        br = [[r, leaf(j, 0, 1)], [1 - r, leaf(j, 0, 0)]]
        acts[f"b{k}"] = chance([b for b in br if b[0] != 0]) if 0 < r < 1 else leaf(j, 0, int(r == 1))
    return decide("build", acts)


def test_sharpness_and_clipping():
    spec = {"stake": 1, "cap": F(1, 2), "tree": _rows_tree([(1, 0), (0, 1)])}
    cs, cl = me.cap_shift(spec, 0, F(1, 4)), me.clipped(spec, 0, F(1, 4))
    assert (cs["lower"], cs["upper"]) == (F(1, 4), F(3, 4))
    assert (cl["lower"], cl["upper"]) == (F(1, 3), F(2, 3))
    # both clipped ends occur in tables inside the intervals
    lo = ds.solve(dict(spec, tree=_rows_tree([(1, 0), (0, F(3, 4))])))["value"]
    hi = ds.solve(dict(spec, tree=_rows_tree([(1, F(1, 4)), (0, 1)])))["value"]
    assert (lo, hi) == (F(1, 3), F(2, 3))
    # shifting every interior row by the same signed error attains the cap-shift ends
    spec2 = {"stake": 1, "cap": F(1, 2), "tree": _rows_tree([(11, F(1, 8)), (5, F(1, 2)), (1, F(7, 8))])}
    b = me.cap_shift(spec2, F(1, 2), F(1, 8))
    lo = ds.solve(dict(spec2, tree=_rows_tree([(F(21, 2), 0), (F(9, 2), F(3, 8)), (F(1, 2), F(3, 4))])))["value"]
    hi = ds.solve(dict(spec2, tree=_rows_tree([(F(23, 2), F(1, 4)), (F(11, 2), F(5, 8)), (F(3, 2), 1)])))["value"]
    assert (b["lower"], b["upper"]) == (lo, hi)


def test_coverage_of_untried_plans_is_needed():
    """Two safe builds modeled at 90 and 100 truly cost 90 and 0: the deployed plan is exact, yet the
    'lower bound' 90 is false because the untried plan's error was not bounded."""
    model = {"stake": 1, "cap": 0, "tree": _rows_tree([(90, 0), (100, 0)])}
    true = dict(model, tree=_rows_tree([(90, 0), (0, 0)]))
    assert me.cap_shift(model, 0, 0)["lower"] == 90 and ds.solve(true)["value"] == 0


def test_inner_infeasible_is_unknown_not_no():
    spec = {"stake": 1, "cap": F(1, 8), "tree": _rows_tree([(1, F(1, 4)), (0, 1)])}
    out = me.cap_shift(spec, 0, F(1, 8))
    assert out["upper"] is None and out["lower"] is not None and "unknown" in out["status"]


def test_cannot_tell_two_worlds():
    """theory/strategic-2026-12-07/code/l_witness.py: cap 1/4; baseline (1/2, 1/4) in both worlds; each
    specialist is cheap and safe only in its own world; the read is unsafe in both."""
    cap = F(1, 4)

    def world(rows):
        return _rows_tree(rows)
    left = world([(F(1, 2), cap), (0, cap), (1, 1), (1, 1)])
    right = world([(F(1, 2), cap), (1, 1), (0, cap), (1, 1)])
    out = me.cant_tell([("left", left, cap), ("right", right, cap)], eta=0)
    assert out["least_excess"] == F(1, 2) and "different plans" in out["status"]
    out = me.cant_tell([("left", left, cap), ("right", right, cap)], eta=F(1, 2))
    assert out["status"] == "common decision within eta"
    # identical safe optimum in both worlds: no data needed
    same = world([(F(1, 2), cap), (0, cap), (1, 1), (1, 1)])
    assert me.cant_tell([("a", left, cap), ("b", same, cap)])["least_excess"] == 0


def test_witness_is_complete_where_the_model_puts_no_mass():
    """The model gives a branch probability 0; the true world gives it 1/16 and it holds its own decision.
    The returned witness must name an action there; replayed in the true world it keeps the true cap."""
    def tree(z):
        return chance([[1 - z, decide("a", {"x": leaf(0, 0, 0), "y": leaf(1, 0, 0)})],
                       [z, decide("z", {"x": leaf(0, 0, 1), "y": leaf(5, 0, 0)})]])
    model, true = {"stake": 1, "cap": F(1, 2), "tree": tree(F(0))}, ds.normalize(tree(F(1, 16)))
    dJ, dr = F(5, 16), F(1, 16)                        # covers every plan: |cost change| <= 5/16, ruin <= 1/16
    out = me.cap_shift(model, dJ, dr)
    (q, pol), = out["witness"]
    assert "z" in pol
    c, d, r = ds.evaluate(true, pol)
    assert r <= F(1, 2) and c + d <= out["upper"]


def test_inputs_outside_the_contract_are_refused():
    import pytest
    two = {"stake": 1, "cap": 1, "objective": "worst_cost",
           "tree": {"tasks": [["a", leaf(2, 0, 0)], ["b", leaf(9, 0, 0)]]}}
    for f in (me.cap_shift, me.clipped):
        with pytest.raises(ValueError):
            f(two, 0, 0)
    one = {"stake": 1, "cap": 1, "tree": leaf(0, 0, 0)}
    with pytest.raises(ValueError):
        me.clipped(one, -1, 0)
    with pytest.raises(ValueError):
        me.tv_radii(one, 2)
    with pytest.raises(ValueError):
        me.cant_tell([("w", leaf(0, 0, 1), 0), ("w", leaf(1, 0, 0), 1)])
    # cap 1: every plan is truly safe, even a surely ruined one
    out = me.cap_shift({"stake": 1, "cap": 1, "tree": leaf(0, 0, 1)}, 0, F(1, 10))
    assert out["status"] == "bracket" and out["upper"] == 0


def test_cant_tell_reports_a_world_with_no_safe_plan():
    out = me.cant_tell([("u", leaf(0, 0, 1), 0), ("s", leaf(1, 0, 0), 1)])
    assert out["status"] == "a world has no safe plan" and out["worlds"] == ["u"]
