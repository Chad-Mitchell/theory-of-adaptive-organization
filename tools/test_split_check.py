"""Acceptance test 4 (structure): a split must preserve cost, risk, legal information AND private
deviations (tools/split_check.py; CORE.md:191)."""
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import split_check as sc  # noqa: E402
import strategic_design as sd  # noqa: E402
from design_solver import chance, decide, leaf  # noqa: E402


def part_a():
    """A alone: x costs the team 0 and A 0; y costs the team 1 and A 1; a 1/4 chance of ruin after y."""
    return {"stake": 1, "tree": decide("a", {"x": leaf(0, 0, 0, {"A": (0, 0)}),
                                              "y": chance([("1/4", leaf(1, 0, 1, {"A": (1, 0)})),
                                                           ("3/4", leaf(1, 0, 0, {"A": (1, 0)}))])})}


def part_b():
    """B alone: u costs the team 2 and B 1; v costs the team 0 and B 0; a 1/2 chance of ruin after u."""
    return {"stake": 1, "tree": decide("b", {"u": chance([("1/2", leaf(2, 0, 1, {"B": (1, 0)})),
                                                           ("1/2", leaf(2, 0, 0, {"B": (1, 0)}))]),
                                              "v": leaf(0, 0, 0, {"B": (0, 0)})})}


PARTS = [(part_a(), {"a": "A"}), (part_b(), {"b": "B"})]
AG = {"a": "A", "b": "B"}


def test_exact_product_passes():
    full = {"stake": 1, "tree": sc.compose([part_a()["tree"], part_b()["tree"]])}
    out = sc.split_check(full, AG, PARTS)
    assert out["ok"] and out["profiles"] == 4
    # risk is not additive: (y, u) fails with 1 - (3/4)(1/2) = 5/8, not 1/4 + 1/2
    assert sc.split_check(full, AG, PARTS, risk="sum")["failures"][0]["kind"] == "risk"


def _coupled_full(bonus):
    """Same team charges and ruin as the product, but A's own account carries an extra `bonus` at (x, v):
    B's choice v makes x expensive for A personally (a side payment, an externality the team ledger nets
    out). Team cost and risk split exactly; A's private incentives do not."""
    t = sc.compose([part_a()["tree"], part_b()["tree"]])
    # walk to the (x, v) leaf and add the bonus to A's account
    xv = t["actions"]["x"]["actions"]["v"]["leaf"]
    c, l = xv["accounts"]["A"]
    xv["accounts"]["A"] = (c + F(bonus), l)
    return {"stake": 1, "tree": t}


def test_private_coupling_breaks_the_split():
    full = _coupled_full(2)
    out = sc.split_check(full, AG, PARTS, stop_at_first=False)
    kinds = {f["kind"] for f in out["failures"]}
    assert kinds == {"accounts", "deviations"}           # cost and risk still split exactly
    dev = [f for f in out["failures"] if f["kind"] == "deviations"]
    assert any(f["party"] == "A" and f["profile"] == {"a": "x", "b": "v"} for f in dev)
    # the consequence: the parts say (x, v) is a pure Nash point; in the full problem A breaks it
    gx = sd.compile_game(full, AG)[0]
    prof = [q for q in gx["profiles"] if q["a"] == {"A": "0", "B": "1"}][0]   # plan 0 = x, plan 1 = v
    assert not sd.pure_nash(gx, prof, ["A", "B"])
    for spec_k, ag_k in PARTS:
        g, _ = sd.compile_game(spec_k, ag_k)
        best = min(g["profiles"], key=lambda q: q["J"])
        assert sd.pure_nash(g, best, g["players"])
    # team values agree: the split is right for followers and wrong for self-interested parties
    fv = sd.design(full, AG, "deterministic", ())["value"]
    assert fv == sum(sd.design(s, a, "deterministic", ())["value"] for s, a in PARTS) == 0
    assert sd.design(full, AG, "deterministic", ("A", "B"))["value"] == 1


def test_information_mismatch_is_caught():
    """In the full problem B sees A's move (two information sets); the split gives B one blind set."""
    pb = part_b()["tree"]
    full_tree = decide("a", {
        "x": sc._shift(dict(pb, decide="b|x"), {"charge": 0, "loss": 0, "ruin": 0, "accounts": {"A": (0, 0)}}),
        "y": sc._shift(dict(pb, decide="b|y"), {"charge": 1, "loss": 0, "ruin": 0, "accounts": {"A": (1, 0)}})})
    full = {"stake": 1, "tree": full_tree}
    out = sc.split_check(full, {"a": "A", "b|x": "B", "b|y": "B"}, PARTS)
    assert not out["ok"] and out["failures"][0]["kind"] == "information"


def test_team_cost_coupling_is_caught():
    """A shared setup discount when both pick the cheap option: cost does not add."""
    t = sc.compose([part_a()["tree"], part_b()["tree"]])
    t["actions"]["x"]["actions"]["v"]["leaf"]["charge"] = F(-1)
    out = sc.split_check({"stake": 1, "tree": t}, AG, PARTS)
    assert out["failures"][0]["kind"] == "cost"
