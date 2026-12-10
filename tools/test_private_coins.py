"""Tests for tools/private_coins.py: brackets contain the exact (possibly irrational) values; no cap means
deterministic; perfect recall means the sequence-form value; a repeated rule breaks the ordering."""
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


def _inside_sqrt(out, shift, square, tol):
    """lower <= sqrt(square) - shift <= upper, checked exactly by squaring; gap within tol."""
    lo, up = out["lower"] + shift, out["upper"] + shift
    return lo >= 0 and lo * lo <= square <= up * up and out["upper"] - out["lower"] <= tol


def test_both_must_act_irrational():
    s = _both(F(1, 2)); tol = F(1, 10**4)
    out = solve_private(s, tol=tol)
    assert out["converged"] and _inside_sqrt(out, 0, 2, tol)          # 2 sqrt(1/2) = sqrt 2
    lot = ds.solve(dict(s, lottery=True))
    assert lot["value"] == 1 and lot["deterministic"][0] == 2       # public 1 < private 1.414 < pure 2


def test_two_switches():
    t = decide("left", {"off": decide("right", {"off": leaf(1, 0, 0), "on": leaf(1, 0, 1)}),
                        "on": decide("right", {"off": leaf(1, 0, 1), "on": leaf(0, 0, 1)})})
    s = {"stake": 1, "cap": F(1, 2), "tree": t}; tol = F(1, 10**4)
    out = solve_private(s, tol=tol)
    assert _inside_sqrt(out, F(1, 2), 2, tol)
    w = out["witness"]
    J = F(0); R = F(0)
    for a, pa in w["left"].items():          # replay the ceiling witness exactly
        for b, pb in w["right"].items():
            J += pa * pb * (0 if (a, b) == ("on", "on") else 1); R += pa * pb * (0 if (a, b) == ("off", "off") else 1)
    assert R <= F(1, 2) and J == out["upper"]


def test_cap_zero_or_slack_is_deterministic_and_recall_is_sequence_form():
    out = solve_private(_both(F(0)))                 # cap zero: both must act, as without coins
    assert out["lower"] == out["upper"] == 2
    out = solve_private(_both(F(1)))                 # no binding cap: nobody acts, as without coins
    assert out["lower"] == out["upper"] == 0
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
    assert out["lower"] <= F(5, 9) <= out["upper"] and out["upper"] - out["lower"] <= tol


def _risk(c, rho):
    rho = F(rho)
    return chance([[rho, leaf(c, 0, 1)], [1 - rho, leaf(c, 0, 0)]]) if 0 < rho < 1 else leaf(c, 0, int(rho))


def test_ceiling_converges_on_a_thin_feasible_wedge():
    """Review of #377: p flipped twice (ruin 1/3, 0, 2/3 for 0, 1, 2 heads) or q flipped twice (charge =
    heads, ruin 1, 1, 255/256), each with chance 1/2, cap 11/18: cost q, feasible iff |p - 1/3| <= q/16.
    The optimum 0 is approached by strictly feasible points; pure best-bound search never found one."""
    def two(lbl, f):
        return decide(lbl, {h1: decide(lbl, {h2: f(h1 + h2) for h2 in (0, 1)}) for h1 in (0, 1)})
    t = chance([[F(1, 2), two("p", lambda h: _risk(0, [F(1, 3), 0, F(2, 3)][h]))],
                [F(1, 2), two("q", lambda h: _risk(h, [1, 1, F(255, 256)][h]))]])
    out = solve_private({"stake": 1, "cap": F(11, 18), "tree": t}, tol=F(1, 100), max_nodes=4000)
    assert out["converged"] and out["lower"] == 0 and out["upper"] is not None and out["upper"] <= F(1, 100)


def test_infeasible_and_convergence_flags():
    t = decide("g", {h1: decide("g", {h2: leaf(0, 0, int(h1 == h2)) for h2 in "01"}) for h1 in "01"})
    out = solve_private({"stake": 1, "cap": F(1, 4), "tree": t})   # risk p^2 + (1-p)^2 >= 1/2
    assert out["infeasible"] and out["upper"] is None
    out = solve_private(_both(F(1, 2)), tol=F(1, 4), max_nodes=1)
    assert out["converged"] == (out["upper"] - out["lower"] <= F(1, 4))


def test_isolated_feasible_point_is_unknown_not_infeasible():
    """One coin flipped twice (a repeated label), ruin 1/3, 0, 2/3 for 0, 1, 2 heads, cap 2/9: feasible only
    at p = 1/3, which a dyadic search does not hit. The result must say 'unknown', not 'infeasible'."""
    def two_flips(rho):
        return {"h": {"h": _risk(0, rho[2]), "t": _risk(0, rho[1])}, "t": {"h": _risk(0, rho[1]), "t": _risk(0, rho[0])}}
    r = two_flips((F(1, 3), F(0), F(2, 3)))
    t = decide("c", {a: decide("c", {b: r[a][b] for b in ("h", "t")}) for a in ("h", "t")})
    out = solve_private({"stake": 1, "cap": F(2, 9), "tree": t}, tol=F(1, 100), max_nodes=800)
    assert not out["infeasible"] and out["status"] == "unknown"
    assert out["upper"] is None and out["witness"] is None


def test_objective_other_than_expected_is_refused():
    import pytest
    with pytest.raises(ValueError):
        solve_private({"stake": 1, "cap": 1, "objective": "worst_regret", "tree": leaf(7, 0, 0)})
