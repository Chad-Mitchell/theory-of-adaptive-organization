#!/usr/bin/env python3
"""The design contract and the two-reader check (acceptance test 1).

Before any calculation, a case description has to be turned into the inputs the theory needs (README.md:17;
CORE.md:189). This module fixes what those inputs are, compares two readers' contracts field by field, and
turns a missing consequential input into a conditional or undetermined answer instead of a silent default.

A contract is a dict with these fields (every one is required; "not_stated" is an allowed value and means
the case description does not determine it):

  controls      list of the variables the designer can set (short identifiers)
  information   {choice point: [what it observes when it chooses]}
  outside       {party: its outside option, or "none"}
  comparator    one of COMPARATORS: what a design is scored against
  units         {quantity: unit}: the currency of charges and of the staked loss, and the time unit
  deadline      {"value": number, "unit": text} or "not_stated"
  cap_event     {"scope": one of SCOPES, "event": text, "window": text or "none"}
  cap           a number in [0, 1], "none" (no ruin cap), or "not_stated"
  quantifier    one of QUANTIFIERS: how the design is scored over the world's responses

Enumerated fields carry the meaning that changes answers (for example "99% of merges on time" is a
per_item scope; "at most 1% chance of any late merge in a day" is any_in_window; the two differ when
failures cluster on one day: tools/test_contract.py). Free-text parts are compared after normalization
(case, spacing); a disagreement there is reported for the readers to resolve against the case text.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product

FIELDS = ("controls", "information", "outside", "comparator", "units", "deadline", "cap_event", "cap",
          "quantifier")
COMPARATORS = ("best_feasible_design", "named_baseline", "status_quo", "not_stated")
SCOPES = ("per_item", "any_in_window", "ever_by_horizon", "none", "not_stated")
QUANTIFIERS = ("expected_over_stated_distribution", "worst_case_over_stated_set", "not_stated")
NS = "not_stated"


def _norm(x):
    if isinstance(x, str):
        return " ".join(x.lower().replace("_", " ").split())
    if isinstance(x, bool):
        return x
    if isinstance(x, (int, float, F)):
        return F(x) if not isinstance(x, float) else F(x).limit_denominator(10**9)
    if isinstance(x, (list, tuple, set)):
        return frozenset(_norm(v) for v in x)
    if isinstance(x, dict):
        return tuple(sorted(((_norm(k), _norm(v)) for k, v in x.items()), key=repr))
    if x is None:
        return "none"
    raise TypeError(f"unsupported value {x!r}")


def validate(c):
    """Raise ValueError on a malformed contract; return the list of fields that are not stated."""
    for f in FIELDS:
        if f not in c:
            raise ValueError(f"missing field {f!r} (write 'not_stated' if the case does not determine it)")
    extra = set(c) - set(FIELDS)
    if extra:
        raise ValueError(f"unknown fields {sorted(extra)}")
    if c["comparator"] not in COMPARATORS:
        raise ValueError(f"comparator must be one of {COMPARATORS}")
    if c["quantifier"] not in QUANTIFIERS:
        raise ValueError(f"quantifier must be one of {QUANTIFIERS}")
    ce = c["cap_event"]
    if ce != NS:
        if not isinstance(ce, dict) or ce.get("scope") not in SCOPES:
            raise ValueError(f"cap_event needs a scope in {SCOPES}")
    cap = c["cap"]
    if cap not in (NS, "none"):
        if not (0 <= F(cap) <= 1):
            raise ValueError("cap must lie in [0, 1]")
    return missing(c)


def missing(c):
    out = []
    for f in FIELDS:
        v = c.get(f, NS)
        if v == NS or (f == "cap_event" and isinstance(v, dict) and v.get("scope") == NS):
            out.append(f)
    return out


def diff(a, b):
    """Field-by-field comparison of two readers' contracts. Returns {"agree": [...], "disagree": {field:
    detail}}; lists and dicts are compared as sets after normalization, with what only one reader has."""
    validate(a); validate(b)
    agree, dis = [], {}
    for f in FIELDS:
        x, y = a[f], b[f]
        if _norm(x) == _norm(y):
            agree.append(f)
            continue
        if isinstance(x, list) and isinstance(y, list):
            nx, ny = {_norm(v) for v in x}, {_norm(v) for v in y}
            dis[f] = {"only_a": sorted(nx - ny), "only_b": sorted(ny - nx)}
        elif isinstance(x, dict) and isinstance(y, dict):
            keys = sorted(set(map(_norm, x)) | set(map(_norm, y)))
            mx = {_norm(k): _norm(v) for k, v in x.items()}
            my = {_norm(k): _norm(v) for k, v in y.items()}
            dis[f] = {k: (mx.get(k, "absent"), my.get(k, "absent")) for k in keys if mx.get(k) != my.get(k)}
        else:
            dis[f] = (x, y)
    return {"agree": agree, "disagree": dis}


def conditional(decide_fn, c, candidates=None):
    """Answer a design question without defaulting a missing input.

    decide_fn(contract) -> (decision, value): the design calculation on a complete contract.
    candidates: {field: [values the case leaves possible]} for fields that are not stated.
    Returns one of
      {"status": "determined", "decision", "value"}           every field stated
      {"status": "determined", "decision", "by_value"}        some field missing, every candidate gives the
                                                              same decision (the missing input does not matter)
      {"status": "conditional", "by_value": {...}}            the decision depends on the missing input
      {"status": "undetermined", "missing": [...]}              a missing field has no candidate set: no answer,
                                                              and NOT an answer of "infeasible" or "no"."""
    miss = validate(c)
    if not miss:
        d, v = decide_fn(c)
        return {"status": "determined", "decision": d, "value": v}
    candidates = candidates or {}
    open_ = [f for f in miss if f not in candidates or not candidates[f]]
    if open_:
        return {"status": "undetermined", "missing": open_}
    by = {}
    for combo in product(*[candidates[f] for f in miss]):
        filled = dict(c)
        filled.update(zip(miss, combo))
        validate(filled)
        key = tuple((f, repr(v)) for f, v in zip(miss, combo))
        by[key] = decide_fn(filled)
    decisions = {repr(d) for d, _ in by.values()}
    if len(decisions) == 1:
        return {"status": "determined", "decision": next(iter(by.values()))[0], "by_value": by}
    return {"status": "conditional", "by_value": by}
