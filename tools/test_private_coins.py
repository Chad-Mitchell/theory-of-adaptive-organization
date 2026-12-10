"""Tests for tools/private_coins.py: brackets contain the exact (possibly irrational) values; no cap means
deterministic; perfect recall means the sequence-form value; a repeated rule breaks the ordering."""
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import design_solver as ds  # noqa: E402
from design_solver import chance, decide, leaf  # noqa: E402
from private_coins import solve_private  # noqa: E402


def _both(eps):
    t = decide("A", {"act": decide("B", {"act": leaf(2, 0, 0), "no": leaf(1, 0, 1)}),
                     "no": decide("B", {"act": leaf(1, 0, 1), "no": leaf(0, 0, 1)})})
    return {"stake": 1, "cap": eps, "tree": t}


def _inside(out, x, tol):
    return float(out["lower"]) - 1e-12 <= x <= float(out["upper"]) + 1e-12 and out["upper"] - out["lower"] <= tol


def test_both_must_act_irrational():
    s = _both(F(1, 2)); tol = F(1, 10**4)
    out = solve_private(s, tol=tol)
    assert out["converged"] and _inside(out, 2 * math.sqrt(0.5), tol)
    lot = ds.solve(dict(s, lottery=True))
    assert lot["value"] == 1 and lot["deterministic"][0] == 2       # public 1 < private 1.414 < pure 2


def test_two_switches():
    t = decide("left", {"off": decide("right", {"off": leaf(1, 0, 0), "on": leaf(1, 0, 1)}),
                        "on": decide("right", {"off": leaf(1, 0, 1), "on": leaf(0, 0, 1)})})
    s = {"stake": 1, "cap": F(1, 2), "tree": t}; tol = F(1, 10**4)
    out = solve_private(s, tol=tol)
    assert _inside(out, math.sqrt(2) - 0.5, tol)
    w = out["witness"]
    J = F(0); R = F(0)
    for a, pa in w["left"].items():          # replay the ceiling witness exactly
        for b, pb in w["right"].items():
            J += pa * pb * (0 if (a, b) == ("on", "on") else 1); R += pa * pb * (0 if (a, b) == ("off", "off") else 1)
    assert R <= F(1, 2) and J == out["upper"]


def test_no_cap_is_deterministic_and_recall_is_sequence_form():
    out = solve_private(_both(F(0)))
    assert out["lower"] == out["upper"] == 2
    t = chance([[F(1, 2), decide("x0", {"a": leaf(1, 0, 0), "b": leaf(0, 1, 1)})],
                [F(1, 2), decide("x1", {"a": leaf(2, 0, 0), "b": leaf(0, 0, 1)})]])
    s = {"stake": 1, "cap": F(1, 3), "tree": t}
    out = solve_private(s, tol=F(1, 10**5))
    assert out["lower"] == out["upper"] == ds.sequence_form_value(s) == F(5, 6)


def test_shared_rule_beats_public_lottery():
    t = decide("g", {"0": decide("g", {"0": leaf(1, 0, 0), "1": leaf(0, 0, 0)}),
                     "1": decide("g", {"0": leaf(0, 0, 0), "1": leaf(1, 0, 0)})})
    s = {"stake": 1, "cap": 1, "tree": t}
    out = solve_private(s, tol=F(1, 10**4))
    assert out["upper"] == F(1, 2) and out["lower"] <= F(1, 2)
    assert ds.solve(dict(s, lottery=True))["value"] == 1


def test_anonymous_volunteers():
    """Three seats share one rule, one round; loss 1 unless exactly one acts: best p = 1/3, loss 5/9."""
    def rec(k, acted):
        if k == 3:
            return leaf(0, 0 if acted == 1 else 1, 0)
        return decide("seat", {"go": rec(k + 1, acted + 1), "wait": rec(k + 1, acted)})
    tol = F(1, 10**4)
    out = solve_private({"stake": 1, "cap": 1, "tree": rec(0, 0)}, tol=tol)
    assert _inside(out, 5 / 9, tol)
