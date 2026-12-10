"""Acceptance test 1 (contract): two readers' contracts are compared field by field, and a missing
consequential input gives a conditional or undetermined answer, never a silent default (tools/contract.py)."""
import os
import sys
from fractions import Fraction as F

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import contract as ct  # noqa: E402
import design_solver as ds  # noqa: E402
from design_solver import chance, decide, leaf  # noqa: E402

P = F(1, 100)


def merge_contract(scope="any_in_window"):
    return {"controls": ["reviewer assignment"], "information": {"assignment": ["nothing about the day"]},
            "outside": {"team": "none"}, "comparator": "best_feasible_design",
            "units": {"charge": "reviewer-days", "time": "days"}, "deadline": {"value": 1, "unit": "day"},
            "cap_event": {"scope": scope, "event": "a merge is late", "window": "one day"}, "cap": "1/100",
            "quantifier": "expected_over_stated_distribution"}


def merge_tree(scope):
    """Two merges a day. 'pair': one reviewer handles both, charge 2; on a bad day (prob 1/100) BOTH are late.
    'split': two reviewers, charge 1 in total here (cheaper), each merge late independently with prob 1/100.
    per_item: ruin = a merge chosen uniformly at random is late (the fraction of late merges).
    any_in_window: ruin = any merge late that day."""
    def outcome(l1, l2):
        if scope == "per_item":
            return chance([(F(1, 2), leaf(0, 0, l1)), (F(1, 2), leaf(0, 0, l2))])
        return leaf(0, 0, l1 or l2)
    pair = chance([(P, outcome(1, 1)), (1 - P, outcome(0, 0))])
    split = chance([(P * P, outcome(1, 1)), (P * (1 - P), outcome(1, 0)), ((1 - P) * P, outcome(0, 1)),
                    ((1 - P) * (1 - P), outcome(0, 0))])

    def charged(t, c):
        if "leaf" in t:
            return leaf(c, t["leaf"]["loss"], t["leaf"]["ruin"])
        return {"chance": [[p, charged(x, c)] for p, x in t["chance"]]}
    return decide("design", {"pair": charged(pair, 2), "split": charged(split, 1)})


def decide_merge(c):
    out = ds.solve({"stake": 1, "cap": F(c["cap"]), "lottery": False, "tree": merge_tree(c["cap_event"]["scope"])})
    if out["value"] is None:
        return "infeasible", None
    return dict(out["deterministic"][2])["design"], out["value"]


def test_the_cap_scope_changes_the_design():
    assert ct.conditional(decide_merge, merge_contract("per_item")) == \
        {"status": "determined", "decision": "split", "value": 1}
    assert ct.conditional(decide_merge, merge_contract("any_in_window")) == \
        {"status": "determined", "decision": "pair", "value": 2}
    # "99% of merges on time" is per_item; the joint daily risk of 'split' is 199/10000, not 1/100
    r = ds.solve({"stake": 1, "cap": 1, "lottery": False, "tree": merge_tree("any_in_window")})
    assert sorted(v[2] for v, _ in r["rows"]) == [P, 1 - (1 - P) ** 2]


def test_missing_scope_gives_a_conditional_answer_not_a_default():
    c = merge_contract()
    c["cap_event"] = dict(c["cap_event"], scope="not_stated")
    assert ct.missing(c) == ["cap_event"]
    assert ct.conditional(decide_merge, c) == {"status": "undetermined", "missing": ["cap_event"]}
    cands = {"cap_event": [dict(c["cap_event"], scope=s) for s in ("per_item", "any_in_window")]}
    out = ct.conditional(decide_merge, c, cands)
    assert out["status"] == "conditional"
    assert sorted(d for d, _ in out["by_value"].values()) == ["pair", "split"]


def test_missing_input_that_does_not_matter_is_determined():
    c = merge_contract()
    c["cap"] = "not_stated"
    out = ct.conditional(decide_merge, c, {"cap": ["1/50", "1/20"]})   # loose caps: 'split' either way
    assert out["status"] == "determined" and out["decision"] == "split"
    # but a cap range that reaches 1/100 is consequential
    assert ct.conditional(decide_merge, c, {"cap": ["1/100", "1/20"]})["status"] == "conditional"
    # and a cap below every design's risk is an answer about the CANDIDATE, reported as such
    assert ct.conditional(decide_merge, c, {"cap": ["1/1000"]})["decision"] == "infeasible"


def test_two_readers_diff():
    a = merge_contract("per_item")
    b = merge_contract("any_in_window")
    b["controls"] = ["Reviewer  Assignment", "merge order"]
    out = ct.diff(a, b)
    assert set(out["disagree"]) == {"cap_event", "controls"}
    assert out["disagree"]["controls"] == {"only_a": [], "only_b": ["merge order"]}
    assert ct.diff(a, dict(a))["disagree"] == {}


def test_malformed_contracts_are_refused():
    c = merge_contract()
    del c["deadline"]
    with pytest.raises(ValueError):
        ct.validate(c)
    with pytest.raises(ValueError):
        ct.validate(dict(merge_contract(), quantifier="whatever"))
    with pytest.raises(ValueError):
        ct.validate(dict(merge_contract(), cap="3/2"))


def test_recorded_two_reader_run():
    """The 10 Dec 2026 run on Anthropic's rate-limit case (theory/acceptance-2026-12-10/two_readers/)."""
    import json
    d = os.path.join(os.path.dirname(HERE), "theory", "acceptance-2026-12-10", "two_readers")
    a, b, j = (json.load(open(os.path.join(d, f))) for f in ("reader_a.json", "reader_b.json", "joint.json"))
    out = ct.diff(a, b)
    assert out["agree"] == ["comparator", "deadline", "cap"]
    assert set(out["disagree"]) == {"controls", "information", "outside", "units", "cap_event", "quantifier"}
    assert ct.validate(j) == ["outside", "cap_event", "cap"]
    # with the cap scope missing, any calculation on this contract must be conditional or undetermined
    assert ct.conditional(lambda c: ("x", 0), j)["status"] == "undetermined"
