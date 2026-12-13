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
    return {"controls": ["reviewer assignment"],
            "information": {"designer": {"when": "before the day", "observes": ["nothing about the day"]}},
            "outside": {"team": "none"},
            "comparator": {"kind": "best_feasible_design", "identity": "pair or split"},
            "units": {"charge": "reviewer-days", "staked_loss": "reviewer-days", "time": "days"},
            "deadline": {"value": 1, "unit": "day"},
            "cap_event": {"scope": scope, "event": "a merge is late", "window": "one day"}, "cap": "1/100",
            "quantifier": "expected_over_stated_distribution"}


def merge_tree(scope):
    """Two merges a day. 'pair': one reviewer handles both, charge 2; on a bad day (prob 1/100) BOTH are late.
    'split': two reviewers, charge 1 in total here (cheaper), each merge late independently with prob 1/100.
    pooled_rate: ruin = a merge chosen uniformly at random is late (the fraction of late merges: "99% of
    merges on time"). any_in_window: ruin = any merge late that day. Other scopes are not modelled here and
    are refused, never mapped to one of these."""
    if scope not in ("pooled_rate", "any_in_window"):
        raise ValueError(f"scope {scope!r} is not modelled by this example")

    def outcome(l1, l2):
        if scope == "pooled_rate":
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
    if c["quantifier"] != "expected_over_stated_distribution":
        raise ValueError("this example scores expected values only")
    out = ds.solve({"stake": 1, "cap": F(c["cap"]), "lottery": False, "tree": merge_tree(c["cap_event"]["scope"])})
    if out["value"] is None:
        return "infeasible", None
    return dict(out["deterministic"][2])["design"], out["value"]


def test_the_cap_scope_changes_the_design():
    assert ct.conditional(decide_merge, merge_contract("pooled_rate")) == \
        {"status": "determined", "decision": "split", "value": 1}
    assert ct.conditional(decide_merge, merge_contract("any_in_window")) == \
        {"status": "determined", "decision": "pair", "value": 2}
    # "99% of merges on time" is a pooled rate; the joint daily risk of 'split' is 199/10000, not 1/100
    r = ds.solve({"stake": 1, "cap": 1, "lottery": False, "tree": merge_tree("any_in_window")})
    assert sorted(v[2] for v, _ in r["rows"]) == [P, 1 - (1 - P) ** 2]


def test_missing_scope_gives_a_conditional_answer_not_a_default():
    c = merge_contract()
    c["cap_event"] = dict(c["cap_event"], scope="not_stated")
    assert ct.missing(c) == ["cap_event.scope"]
    assert ct.conditional(decide_merge, c) == {"status": "undetermined", "missing": ["cap_event.scope"]}
    out = ct.conditional(decide_merge, c, {"cap_event.scope": ["pooled_rate", "any_in_window"]}, exhaustive=True)
    assert out["status"] == "conditional" and out["value_varies"]
    assert sorted(d for d, _ in out["by_value"].values()) == ["pair", "split"]


def test_nested_omissions_and_incomplete_candidates():
    """Astra review of #381: a missing window, event or unit is reported as a path; a candidate that leaves
    something unstated is refused; a scope the calculation does not model is refused, not remapped."""
    c = merge_contract()
    c["cap_event"] = dict(c["cap_event"], window="not_stated")
    assert ct.conditional(decide_merge, c)["status"] == "undetermined"
    c2 = merge_contract()
    c2["units"] = dict(c2["units"], staked_loss="not_stated")
    assert ct.missing(c2) == ["units.staked_loss"]
    c3 = merge_contract()
    del c3["cap_event"]["event"]
    with pytest.raises(ValueError):
        ct.validate(c3)
    c4 = merge_contract()
    c4["cap_event"] = dict(c4["cap_event"], scope="not_stated")
    with pytest.raises(ValueError):          # the 'candidate' is itself not stated
        ct.conditional(decide_merge, c4, {"cap_event.scope": ["not_stated"]})
    with pytest.raises(ValueError):          # per_item is not modelled by this calculation
        ct.conditional(decide_merge, c4, {"cap_event.scope": ["per_item"]})


def test_missing_input_that_does_not_matter_and_scenarios():
    c = merge_contract()
    c["cap"] = "not_stated"
    out = ct.conditional(decide_merge, c, {"cap": ["1/50", "1/20"]})   # loose caps: 'split' either way
    assert out["status"] == "same_in_scenarios" and out["decision"] == "split"   # not declared exhaustive
    assert ct.conditional(decide_merge, c, {"cap": ["1/50", "1/20"]}, exhaustive=True)["status"] == "determined"
    assert ct.conditional(decide_merge, c, {"cap": ["1/100", "1/20"]})["status"] == "conditional"
    # one sampled cap below every design's risk says nothing about other caps
    assert ct.conditional(decide_merge, c, {"cap": ["1/1000"]})["status"] == "same_in_scenarios"
    # joint completions: only the listed combinations are tried
    c5 = merge_contract()
    c5["cap"] = "not_stated"
    c5["cap_event"] = dict(c5["cap_event"], scope="not_stated")
    joint = [{"cap": "1/100", "cap_event.scope": "pooled_rate"}, {"cap": "1/50", "cap_event.scope": "any_in_window"}]
    out = ct.conditional(decide_merge, c5, joint, exhaustive=True)
    assert out["status"] == "determined" and out["decision"] == "split" and len(out["by_value"]) == 2


def test_exact_numbers():
    a, b = merge_contract(), merge_contract()
    b["cap"] = "0.01"
    assert ct.diff(a, b)["raw"]["disagree"] == {}       # 1/100 and 0.01 are the same number
    b["cap"] = "1/1000000000000"
    assert ct.diff(dict(a, cap="0"), b)["raw"]["disagree"] != {}  # 0 and 1e-12 differ
    with pytest.raises(ValueError):
        ct.validate(dict(a, cap=0.01))


def test_two_readers_diff():
    a = merge_contract("pooled_rate")
    b = merge_contract("any_in_window")
    b["controls"] = ["Reviewer  Assignment", "merge order"]
    out = ct.diff(a, b)
    assert set(out["raw"]["disagree"]) == {"cap_event", "controls"}
    assert out["raw"]["disagree"]["controls"] == {"only_a": [], "only_b": ["merge order"]}
    assert ct.diff(a, dict(a))["raw"]["disagree"] == {}


def test_malformed_contracts_are_refused():
    c = merge_contract()
    del c["deadline"]
    with pytest.raises(ValueError):
        ct.validate(c)
    with pytest.raises(ValueError):
        ct.validate(dict(merge_contract(), quantifier="whatever"))
    with pytest.raises(ValueError):
        ct.validate(dict(merge_contract(), cap="3/2"))


def test_recorded_two_reader_runs():
    """Two blind runs on Anthropic's rate-limit case (theory/acceptance-2026-12-10/two_readers/). Run 2 uses
    this schema; run 1 used an earlier one (kept raw, not re-validated). Neither pair agreed."""
    import json
    d = os.path.join(os.path.dirname(HERE), "theory", "acceptance-2026-12-10", "two_readers", "run2")
    a, b = (json.load(open(os.path.join(d, f))) for f in ("reader_a.json", "reader_b.json"))
    out = ct.diff(a, b)
    assert out["raw"]["agree"] == ["comparator", "deadline", "quantifier"]
    assert set(out["raw"]["disagree"]) == {"controls", "information", "outside", "units", "cap_event", "cap"}
    assert out["raw"]["disagree"]["cap"] == ("none", "not_stated")          # "no cap" against "the text is silent"
    assert out["raw"]["disagree"]["cap_event"]["scope"] == ("none", "not_stated")
    # with reader b's contract, an answer is undetermined until the cap scope and the cap are supplied
    assert "cap_event.scope" in ct.validate(b) and "cap" in ct.validate(b)
    assert ct.conditional(decide_merge, b)["status"] == "undetermined"


def test_raw_and_normalized_scores_on_recorded_runs():
    import json
    base = os.path.join(os.path.dirname(HERE), "theory", "acceptance-2026-12-10", "two_readers")
    a, b = (json.load(open(os.path.join(base, "run2", f))) for f in ("reader_a.json", "reader_b.json"))
    out = ct.diff(a, b)
    assert out["score"] == {"raw": "3/9", "normalized": "4/9"}
    assert out["normalized"]["agree"] == ["controls", "comparator", "deadline", "quantifier"]
    # enumerated values are never merged: none vs not_stated stays a disagreement
    assert out["normalized"]["disagree"]["cap"] == ("none", "not_stated")


def test_rule_check():
    import json
    base = os.path.join(os.path.dirname(HERE), "theory", "acceptance-2026-12-10", "two_readers", "run2")
    a = json.load(open(os.path.join(base, "reader_a.json")))
    b = json.load(open(os.path.join(base, "reader_b.json")))
    ra = ct.rule_check(a)
    assert [r["rule"] for r in ra] == ["R3", "R1", "R1", "R1"]
    assert ct.rule_check(b) == []


def test_wording_tolerance_does_not_merge_enums():
    a = merge_contract("pooled_rate")
    b = merge_contract("any_in_window")
    out = ct.diff(a, b)
    assert "cap_event" in out["normalized"]["disagree"]
    a2 = dict(a, quantifier="expected_over_stated_distribution")
    b2 = dict(a, quantifier="worst_case_over_stated_set")
    assert "quantifier" in ct.diff(a2, b2)["normalized"]["disagree"]
    # plural party keys and not_stated vs [not_stated]
    x = dict(a, outside={"agents": "none"})
    y = dict(a, outside={"agent": "none"})
    assert "outside" not in ct.diff(x, y)["normalized"]["disagree"]


def test_run3_scores():
    import json
    base = os.path.join(os.path.dirname(HERE), "theory", "acceptance-2026-12-10", "two_readers", "run3")
    a, b = (json.load(open(os.path.join(base, f))) for f in ("reader_a.json", "reader_b.json"))
    out = ct.diff(a, b)
    # Archived CONTRACT.md records normalized 6/9 from the comparator that ignored content-word
    # containment. The same raw files, under containment, score 5/9: controls no longer agree.
    assert out["score"] == {"raw": "5/9", "normalized": "5/9"}
    assert set(out["normalized"]["disagree"]) == {"controls", "information", "outside", "units"}
    assert out["normalized"]["disagree"]["controls"]["only_a"] == ["written_instruction", "price_per_request"]
    assert out["normalized"]["disagree"]["controls"]["only_b"] == ["rate_limit_instruction", "charge_per_request"]
    assert ct.rule_check(a) == [] and ct.rule_check(b) == []      # no R1/R3 flag; R2 is not checkable here
    assert set(out["normalized"]["disagree"]["outside"]) == {"team"}
    assert out["normalized"]["disagree"]["units"] == {"charge": ("dollars", "dollars per api call")}


def test_normalized_comparison_rejects_opposite_and_unrelated_strings():
    assert ct._similar("always on", "always off") is False
    assert ct._similar("truck availability", "email address") is False
    a = dict(merge_contract(), controls=["always on"], comparator={"kind": "named_baseline", "identity": "truck availability"})
    b = dict(merge_contract(), controls=["always off"], comparator={"kind": "named_baseline", "identity": "email address"})
    out = ct.diff(a, b)
    assert "controls" in out["normalized"]["disagree"]
    assert "comparator" in out["normalized"]["disagree"]
    # containment of an extra word, and a declared equivalence, still agree; a rate still does not
    assert ct._similar("reviewer assignment", "the reviewer assignment") is True
    assert ct._similar("written instruction", "rate limit guidance") is True
    assert ct._similar("dollars", "dollars per API call") is False


def test_units_rates_and_deadline_numbers_are_not_merged():
    a = merge_contract()
    b = dict(a, units=dict(a["units"], charge="reviewer-days per request"))
    assert "units" in ct.diff(a, b)["normalized"]["disagree"]
    c = dict(a, deadline={"value": "1", "unit": "day"})
    d = dict(a, deadline={"value": "1/10", "unit": "day"})
    assert "deadline" in ct.diff(c, d)["normalized"]["disagree"]
    assert [r["rule"] for r in ct.rule_check(dict(a, units=dict(a["units"], time="days per item")))] == ["R3"]


def test_extra_control_is_not_absorbed():
    a = dict(merge_contract(), controls=["reviewer assignment"])
    b = dict(merge_contract(), controls=["reviewer assignment", "merge order"])
    assert "controls" in ct.diff(a, b)["normalized"]["disagree"]
