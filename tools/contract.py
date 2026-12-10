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
Three schema rules (10 Dec 2026):
  R1  "none" only where the text states there is no limit. "none" vs "not_stated" for the cap, the cap-event
      scope or window is still a DISAGREEMENT (it is not resolved here; the readers may hold different readings).
      Every "none" is listed by rule_check() for confirmation against the text.
  R2  An outside option means leaving the system: a part's option not to take part in it (as in the swarm
      stay test). An action available inside the system is not an outside option; if no exit is described,
      write "none" for that party, or "not_stated" if unclear.
  R3  units.time is the deadline's unit.
  Rule violations that can be seen in a contract alone are reported by rule_check(): units.time differing
  from the deadline's unit, and every use of "none" (to be confirmed: is there a text statement of no limit?).

Scores. diff() reports two agreement scores over the nine fields:
  raw         literal: free text equal after case, spacing and underscore normalization, numbers exact
  normalized  wording-tolerant: two free-text values agree when one reader's set of content words contains
              the other's (after a fixed list of synonyms and stop words), or when they belong to one declared
              equivalence class (EQUIV, fixed in this file before reader run 3 but AFTER seeing runs 1 and 2: it
      contains the one wording pair of run 2, "written instruction" / "rate limit guidance"). Listed comparisons of
              "outside" options are compared by party after singular/plural key normalization.
              Enumerated values (comparator kind, cap scope, quantifier, cap "none" vs "not_stated") are never
              merged: the normalized score cannot hide a difference in meaning carried by an enum.
  A list-valued field (controls, information) is normalized by matching items one to one; both scores are
  computed for it the same way as for text.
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


STOP = frozenset("a an the of to for in on at by with and or its their is are be that which this each "
                 "per from as it they them where".split())
SYNONYM = {"pr": "pull request", "dollars": "dollar", "usd": "dollar", "hours": "hour", "minutes": "minute", "hrs": "hour",
           "prs": "pr", "agents": "agent", "teams": "team", "requests": "request", "reads": "read",
           "fixes": "fix", "quotas": "quota", "instructions": "instruction", "simulated": "simulated"}
# Declared equivalence classes of free-text phrases (fixed before reader run 3, 10 Dec 2026).
EQUIV = (
    frozenset({"written instruction", "rate limit guidance", "written instruction on the rate limit"}),
)


def _tokens(t):
    import re
    words = re.findall(r"[a-z0-9]+", " ".join(t.lower().replace("_", " ").replace("-", " ").split()))
    out = set()
    for w in words:
        if w in STOP:
            continue
        out.update(SYNONYM.get(w, w).split())
    return frozenset(out)


def _equiv_class(t):
    n = " ".join(t.lower().replace("_", " ").split())
    for k, cls in enumerate(EQUIV):
        if n in cls:
            return ("equiv", k)
    return None


def _canon(t):
    ex = _equiv_class(t)
    if ex is not None:
        cls = sorted(EQUIV[ex[1]])
        return cls[0]
    return t


def _similar(x, y):
    """Wording-tolerant equality of two free-text strings."""
    if _norm(x) == _norm(y):
        return True
    ex, ey = _equiv_class(x), _equiv_class(y)
    if ex is not None and ex == ey:
        return True
    x, y = _canon(x), _canon(y)
    tx, ty = _tokens(x), _tokens(y)
    return bool(tx) and bool(ty) and (tx <= ty or ty <= tx)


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
    """Literal comparison (old behaviour). None if equal after normalization; else a description."""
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


ENUM_PATHS = ("comparator.kind", "cap_event.scope", "quantifier", "cap")


def _plural_key(k):
    k = " ".join(str(k).lower().replace("_", " ").split())
    return {"agents": "agent", "teams": "team", "designers": "designer", "parties": "party"}.get(k, k)


def _items(v):
    if v == NS:
        return []
    if isinstance(v, str):
        return [v]
    if isinstance(v, list):
        return [x for x in v if x != NS]
    return [v]


def _ndiff(x, y, path):
    """Normalized comparison. Returns None if equal under the wording-tolerant rules."""
    if path in ENUM_PATHS or not isinstance(x, (str, list, dict)) or not isinstance(y, (str, list, dict)):
        return None if _norm(x) == _norm(y) else (x, y)
    if isinstance(x, str) and isinstance(y, str):
        return None if _similar(x, y) else (x, y)
    if path == "information" or path.endswith(".observes") or isinstance(x, list) or isinstance(y, list):
        pass
    if isinstance(x, dict) and isinstance(y, dict):
        mx = {_plural_key(k): v for k, v in x.items()}
        my = {_plural_key(k): v for k, v in y.items()}
        out = {}
        for k in sorted(set(mx) | set(my)):
            if k not in mx or k not in my:
                vx = mx.get(k, "absent"); vy = my.get(k, "absent")
                if _items(vx) == [] and _items(vy) == [] and vx != "absent" and vy != "absent":
                    continue                      # not_stated vs [not_stated]
                out[k] = (vx, vy)
            else:
                d = _ndiff(mx[k], my[k], f"{path}.{k}")
                if d is not None:
                    out[k] = d
        return out or None
    # list against list, or list against string, compared as sets of items. Items that one reader merges
    # and the other splits are joined before matching (contiguous groups of a reader's items).
    xs, ys = _items(x), _items(y)
    if not xs and not ys:
        return None                                # both not stated
    if all(isinstance(v, str) for v in xs + ys):
        only_a, only_b = _grouped_unmatched(xs, ys)
        if not only_a and not only_b:
            return None
        return {"only_a": only_a, "only_b": only_b}
    return None if _norm(x) == _norm(y) else (x, y)


def _groups(xs):
    xs = [_canon(x) for x in xs]
    return [(" ".join(xs[i:j]), frozenset(range(i, j))) for i in range(len(xs)) for j in range(i + 1, len(xs) + 1)]


def _grouped_unmatched(xs, ys):
    """Match contiguous groups of xs to contiguous groups of ys by _similar, largest groups first, groups
    disjoint; return the items of each side left unmatched."""
    gx, gy = _groups(xs), _groups(ys)
    cands = [(len(mx) + len(my), i, j) for i, (tx, mx) in enumerate(gx) for j, (ty, my) in enumerate(gy)
             if _similar(tx, ty)]
    used_x, used_y = set(), set()
    for _, i, j in sorted(cands, key=lambda c: (-c[0], c[1], c[2])):
        mx, my = gx[i][1], gy[j][1]
        if mx & used_x or my & used_y:
            continue
        used_x |= mx; used_y |= my
    return [x for i, x in enumerate(xs) if i not in used_x], [y for j, y in enumerate(ys) if j not in used_y]


def diff(a, b):
    """Field-by-field comparison of two readers' contracts, before any reconciliation. Returns
    {"raw": {"agree", "disagree"}, "normalized": {"agree", "disagree"}, "score": {"raw": "k/9",
    "normalized": "k/9"}}. raw: literal (case, spacing, underscores; exact numbers). normalized:
    wording-tolerant (see the module docstring); enumerated values are never merged."""
    validate(a); validate(b)
    raw_a, raw_d, n_a, n_d = [], {}, [], {}
    for f in FIELDS:
        d = _diff(a[f], b[f])
        (raw_a.append(f) if d is None else raw_d.__setitem__(f, d))
        d = _ndiff(a[f], b[f], f)
        (n_a.append(f) if d is None else n_d.__setitem__(f, d))
    return {"raw": {"agree": raw_a, "disagree": raw_d}, "normalized": {"agree": n_a, "disagree": n_d},
            "score": {"raw": f"{len(raw_a)}/9", "normalized": f"{len(n_a)}/9"}}


def rule_check(c):
    """Uses of the three schema rules that a contract alone can flag: [{"rule", "path", "detail"}].
    R3: units.time must equal the deadline's unit. R1: every "none" for the cap, cap-event scope or window
    is listed for confirmation against the text (the tool cannot read the text). R2 cannot be checked from
    the contract alone: an inside-system action named as an outside option needs the case text."""
    out = []
    dl = c.get("deadline")
    un = c.get("units")
    if isinstance(dl, dict) and isinstance(un, dict) and dl.get("unit") != NS and un.get("time") != NS:
        if _norm(dl["unit"]) != _norm(un["time"]) and not _similar(str(dl["unit"]), str(un["time"])):
            out.append({"rule": "R3", "path": "units.time",
                        "detail": f"units.time {un['time']!r} differs from the deadline's unit {dl['unit']!r}"})
    if c.get("cap") == "none":
        out.append({"rule": "R1", "path": "cap", "detail": "'none': confirm the text states there is no limit"})
    ce = c.get("cap_event")
    if isinstance(ce, dict):
        for k in ("scope", "window"):
            if ce.get(k) == "none":
                out.append({"rule": "R1", "path": f"cap_event.{k}",
                            "detail": "'none': confirm the text states there is no limit"})
    return out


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
