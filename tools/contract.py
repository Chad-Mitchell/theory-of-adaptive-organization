#!/usr/bin/env python3
"""The design contract and the two-reader check (acceptance test 1).

Before any calculation, a case description has to be turned into the inputs the theory needs (README.md:17;
CORE.md:189). This module fixes what those inputs are, compares two readers' contracts field by field, and
turns a missing input into a conditional or undetermined answer instead of a silent default.

A contract is a dict with exactly these fields. "not_stated" is allowed for any leaf value and means the
case description does not determine it; every such leaf is reported by missing() as a path.

  controls      list of the variables the designer can set (short identifiers)
  information   {choice point: {"when": text, "observes": [what it observes when it chooses]}}
                (the designer is a choice point too: choosing a quota before or after seeing demand differs)
  outside       {party: its outside option, or "none"}
  comparator    {"kind": one of COMPARATORS, "identity": which baseline or menu, as text}
  units         {"charge": unit, "staked_loss": unit, "time": unit}
  deadline      {"value": exact number, "unit": text}
  cap_event     {"scope": one of SCOPES, "event": text, "window": text or "none"}
  cap           an exact number in [0, 1] (int, Fraction or a string such as "1/100" or "0.01"), or "none"
  quantifier    one of QUANTIFIERS: how a design is scored over the RESPONSES of the parts and the world
                (a stated environment frequency, such as "stale 20% of the time", does not settle it)

Numbers are exact: floats are refused, and "1/100" and "0.01" compare equal. Enumerated fields carry the
meaning that changes answers ("99% of merges on time" is a per_item scope; "at most 1% chance of any late
merge in a day" is any_in_window; they differ when failures cluster on one day: tools/test_contract.py).
Free text is compared after normalization (case, spacing, underscores); a wording difference is reported
as a disagreement for the readers to settle against the case text.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product

FIELDS = ("controls", "information", "outside", "comparator", "units", "deadline", "cap_event", "cap",
          "quantifier")
COMPARATORS = ("best_feasible_design", "named_baseline", "status_quo")
SCOPES = ("per_item", "pooled_rate", "any_in_window", "ever_by_horizon", "none")
QUANTIFIERS = ("expected_over_stated_distribution", "worst_case_over_stated_set")
NS = "not_stated"
SHAPES = {"comparator": ("kind", "identity"), "units": ("charge", "staked_loss", "time"),
          "deadline": ("value", "unit"), "cap_event": ("scope", "event", "window")}


def exact(x):
    if isinstance(x, float):
        raise ValueError(f"floats are refused (write an exact number such as '1/100'): {x!r}")
    if isinstance(x, bool):
        raise ValueError("a number is required")
    return F(x)


def _norm(x):
    if isinstance(x, str):
        try:
            return exact(x.strip())
        except (ValueError, ZeroDivisionError):
            return " ".join(x.lower().replace("_", " ").split())
    if isinstance(x, (int, F)) and not isinstance(x, bool):
        return F(x)
    if isinstance(x, float):
        raise ValueError(f"floats are refused: {x!r}")
    if isinstance(x, (list, tuple, set)):
        return frozenset(_norm(v) for v in x)
    if isinstance(x, dict):
        return tuple(sorted(((_norm(k), _norm(v)) for k, v in x.items()), key=repr))
    if x is None:
        return "none"
    return x


def validate(c):
    """Raise ValueError on a malformed contract; return missing(c)."""
    for f in FIELDS:
        if f not in c:
            raise ValueError(f"missing field {f!r} (write 'not_stated' if the case does not determine it)")
    extra = set(c) - set(FIELDS)
    if extra:
        raise ValueError(f"unknown fields {sorted(extra)}")
    for f, keys in SHAPES.items():
        v = c[f]
        if v == NS:
            continue
        if not isinstance(v, dict) or set(v) != set(keys):
            raise ValueError(f"{f} must be 'not_stated' or a dict with exactly the keys {keys}")
    if c["comparator"] != NS and c["comparator"]["kind"] not in COMPARATORS + (NS,):
        raise ValueError(f"comparator kind must be one of {COMPARATORS} or not_stated")
    if c["cap_event"] != NS and c["cap_event"]["scope"] not in SCOPES + (NS,):
        raise ValueError(f"cap_event scope must be one of {SCOPES} or not_stated")
    if c["quantifier"] not in QUANTIFIERS + (NS,):
        raise ValueError(f"quantifier must be one of {QUANTIFIERS} or not_stated")
    if c["deadline"] != NS and c["deadline"]["value"] != NS:
        exact(c["deadline"]["value"])
    if c["cap"] not in (NS, "none") and not (0 <= exact(c["cap"]) <= 1):
        raise ValueError("cap must lie in [0, 1]")
    info = c["information"]
    if info != NS:
        if not isinstance(info, dict):
            raise ValueError("information must be 'not_stated' or {choice: {'when', 'observes'}}")
        for k, v in info.items():
            if v != NS and (not isinstance(v, dict) or set(v) != {"when", "observes"}):
                raise ValueError(f"information[{k!r}] must have exactly the keys 'when' and 'observes'")
    return missing(c)


def missing(c):
    """Every path whose value is not_stated (top-level fields, nested keys, list items)."""
    out = []

    def walk(v, path):
        if v == NS:
            out.append(path)
        elif isinstance(v, dict):
            for k in v:
                walk(v[k], f"{path}.{k}")
        elif isinstance(v, list):
            if NS in v:
                out.append(path)
    for f in FIELDS:
        walk(c.get(f, NS), f)
    return out


def _set(c, path, value):
    parts = path.split(".")
    out = dict(c)
    if len(parts) == 1:
        out[parts[0]] = value
        return out
    out[parts[0]] = _set(c[parts[0]], ".".join(parts[1:]), value)
    return out


def _diff(x, y):
    """None if equal after normalization; otherwise a nested description of the difference."""
    if _norm(x) == _norm(y):
        return None
    if isinstance(x, list) and isinstance(y, list):
        nx, ny = {_norm(v) for v in x}, {_norm(v) for v in y}
        return {"only_a": sorted(nx - ny, key=repr), "only_b": sorted(ny - nx, key=repr)}
    if isinstance(x, dict) and isinstance(y, dict):
        mx = {_norm(k): v for k, v in x.items()}
        my = {_norm(k): v for k, v in y.items()}
        out = {}
        for k in sorted(set(mx) | set(my), key=repr):
            if k not in mx or k not in my:
                out[k] = (_norm(mx[k]) if k in mx else "absent", _norm(my[k]) if k in my else "absent")
            else:
                d = _diff(mx[k], my[k])
                if d is not None:
                    out[k] = d
        return out
    return (x, y)


def diff(a, b):
    """Field-by-field comparison of two readers' contracts: {"agree": [fields], "disagree": {field: detail}}.
    Lists are compared as sets after normalization (what only one reader has); maps key by key, recursively."""
    validate(a); validate(b)
    agree, dis = [], {}
    for f in FIELDS:
        d = _diff(a[f], b[f])
        if d is None:
            agree.append(f)
        else:
            dis[f] = d
    return {"agree": agree, "disagree": dis}


def conditional(decide_fn, c, candidates=None, exhaustive=False):
    """Answer a design question without defaulting a missing input.

    decide_fn(contract) -> (decision, value) on a complete contract; it must refuse (ValueError) a value it
    does not model rather than map it to another.
    candidates: either {path: [values]} (every combination is tried) or a list of {path: value} joint
    completions (only those are tried: use this when fields constrain each other).
    exhaustive: True only when the candidates are every value the case leaves possible.
    Returns one of
      {"status": "determined", "decision", "value"}       nothing missing
      {"status": "determined", "decision", "by_value"}    exhaustive candidates, one decision for all
      {"status": "same_in_scenarios", ...}                 one decision for every candidate tried, but the
                                                           candidates were not declared exhaustive
      {"status": "conditional", "by_value"}                the decision depends on the missing input
      {"status": "undetermined", "missing": [...]}         a missing path has no candidate: no answer, and
                                                           NOT an answer of "infeasible" or "no".
    "value_varies" says whether the value changes across candidates even when the decision does not."""
    miss = validate(c)
    if not miss:
        d, v = decide_fn(c)
        return {"status": "determined", "decision": d, "value": v}
    if isinstance(candidates, list):
        completions = candidates
        covered = set().union(*[set(x) for x in completions]) if completions else set()
        open_ = [p for p in miss if p not in covered]
    else:
        candidates = candidates or {}
        open_ = [p for p in miss if not candidates.get(p)]
        completions = [dict(zip(miss, combo)) for combo in product(*[candidates[p] for p in miss])] \
            if not open_ else []
    if open_:
        return {"status": "undetermined", "missing": open_}
    by = {}
    for comp in completions:
        filled = c
        for p, v in comp.items():
            filled = _set(filled, p, v)
        left = validate(filled)
        if left:
            raise ValueError(f"candidate {comp!r} leaves {left} not stated: candidates must be complete")
        by[tuple((p, repr(comp[p])) for p in sorted(comp))] = decide_fn(filled)
    decisions = {repr(d) for d, _ in by.values()}
    values = {repr(v) for _, v in by.values()}
    out = {"by_value": by, "value_varies": len(values) > 1}
    if len(decisions) > 1:
        return dict(out, status="conditional")
    d = next(iter(by.values()))[0]
    return dict(out, status="determined" if exhaustive else "same_in_scenarios", decision=d)
