#!/usr/bin/env python3
"""A calculation for followers, self-interested parts and parts that may leave (V_eps, CORE.md:9-11).

Plain version: write the situation down once, as the solver's tree with a party named for every
information set and each party's own charge and loss on every leaf. Then the same table and objective, with different rows switched on, answer
"what is the best a team of instruction followers could do?", "what is the best that no self-interested
party wants to break?" and "what if a party can walk away?" - the only things that change are which
parties are checked for incentives (obedience), which parties have an outside option (participation) and
what kind of shared randomness the designer may use.

compile_game(spec, agent_of) turns the tree into the full table of plan profiles. A party's plan is a
complete rule: an action at EVERY one of its information sets, reached or not. Nothing is pruned: a
profile that is bad for the team stays in the table, because a self-interested party may switch to it
(the team solver's rows drop dominated rows, design_solver.py:110-126, which is right for the team and
wrong for incentives). Each profile carries the designer's J = c + w d and ruin probability r (from
design_solver.evaluate, the same path weighting as Theorem D) and every party's own cost
K_i = c_i + w_i d_i from the leaf accounts.

design(spec, agent_of, device, strategic, outside, cap_kind) then solves

    V(device, S) = min E_x[J]  s.t.  ruin cap on x;  x in the device's set;  no party in S gains by
                   deviating, given what the device tells it;  E_x[K_i] <= O_i for parties with an
                   outside option O_i.

  device "deterministic": x is one profile. With S nonempty: the best pure Nash point (for S) meeting the cap.
  device "public":        a common draw over profiles that every party sees. With S nonempty each drawn
                          profile must itself be a pure Nash point for S (everyone knows what was drawn);
                          an interim cap then holds profile by profile (everyone sees the whole draw).
  device "mediator":      a draw over profiles; each party is told only its own plan (Aumann 1974/1987;
                          Myerson 1986; obedience is linear, tools/obedient_lp.py). With S empty, no outside
                          options and an ex ante (or no) cap this is the public lottery of design_solver
                          (same value); with S = all parties, no cap and no outside options it is the best
                          (normal-form) correlated equilibrium.
  device "private":       each party draws one complete plan with its own coin, independently, before play
                          (a mixed plan; no common draw). For S empty, no cap and no outside options this
                          equals "deterministic" (an average of plans is never below the best plan); an outside
                          option can make a coin strictly better. Otherwise this module returns a bracket;
                          see private_bounds(). Coins flipped afresh at each visit differ from this when a
                          party can visit one information set twice on a path (ITEM_02_design.md:45).

Ordering (PROVED, set inclusions): for any S, V(mediator,S) <= V(public,S) <= V(deterministic,S) and
V(mediator,S) <= V(private,S) <= V(deterministic,S); V(device,S) <= V(device,S') when S is a subset of S'.
With the same cap kind and outside options on both sides, V(mediator,S) - V(mediator,{}) is the exact
price of the incentive constraints for this table when V(mediator,{}) is finite: zero iff SOME
team-optimal lottery is obedient (the LP searches the whole optimal face, not one witness).

Contract details. The cap limits the recommended design, not what a deviator may switch to: a party may
deviate to a plan that breaks the cap (personal caps on deviations are not modelled). Participation is
a weak inequality E_x[K_i] <= O_i, fixed in advance; the swarm rule's stay test (strictly better than
leaving, over renewal schedules) is a different question. A party with no account on a leaf has own cost
0 there. Parties are the owners of information sets plus every party named in a leaf account; any other
name in strategic, outside or stakes is an error. One expected-value task; scalar cap only.

What this does NOT cover (each needs its own contract):
  * credibility off the path: obedience is checked ex ante on whole plans; a threat that is never tested
    (reached with probability zero) is not required to be one the threatener would carry out. Subgame-
    perfect or sequential versions are not computed here (test_strategic_design.py::test_noncredible_threat_is_allowed).
  * richer mediation: recommendations revealed move by move (extensive-form correlated equilibrium) can
    do better; when every party has perfect recall the plan-level value here is an upper bound for it,
    not its value (von Stengel & Forges 2008, who assume perfect recall: every normal-form correlated
    equilibrium outcome is an extensive-form one). Type reports are not modelled.
  * expressible but not automatic: an exit is an ordinary tree branch (then checked like any deviation),
    and the worst obedient value is the same program with J negated.
  * coalitions, equilibrium selection (which obedient point is reached), learning, and the cost of
    building the institution. "Every equilibrium does this" is a different (max) question.
  * size: the table has prod_i |plans_i| rows; it is exact, not fast.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_solver import evaluate, fr, infosets, normalize  # noqa: E402
import obedient_lp  # noqa: E402

DEVICES = ("deterministic", "public", "mediator", "private")


def compile_game(spec, agent_of, stakes=None):
    """Full plan-profile table (obedient_lp format) and the plan labels. agent_of: infoset -> party for
    every information set. stakes: optional {party: w_i} for K_i = c_i + w_i l_i (default: the spec stake)."""
    root = normalize(spec["tree"])
    if "tasks" in root:
        raise ValueError("compile_game covers one task")
    sets = infosets(root)
    missing = sorted((I for I in sets if I not in agent_of), key=str)
    if missing:
        raise ValueError(f"agent_of must name the party of every information set; missing {missing}")
    w = fr(spec.get("stake", 1))
    if isinstance(spec.get("cap"), dict):
        raise ValueError("compile_game takes a scalar cap")
    parties = sorted(set(agent_of[I] for I in sets) | account_holders(root), key=str)
    plans = {}
    for p in parties:
        mine = sorted((I for I in sets if agent_of[I] == p), key=str)
        plans[p] = [tuple(zip(mine, c)) for c in product(*[sorted(sets[I][0]["actions"], key=repr)
                                                            for I in mine])]
    st = {p: fr((stakes or {}).get(p, w)) for p in parties}
    if any(v < 0 for v in st.values()):
        raise ValueError("own stakes must be nonnegative (the row pruning assumes it)")

    def acct(n, p):
        if "leaf" in n:
            c, l = n["leaf"].get("accounts", {}).get(p, (F(0), F(0)))
            return {"leaf": {"charge": c, "loss": l, "ruin": 0}}
        if "chance" in n:
            return {"chance": [[q, acct(c, p)] for q, c in n["chance"]]}
        return {"decide": n["decide"], "actions": {a: acct(c, p) for a, c in n["actions"].items()}}
    subs = {p: acct(root, p) for p in parties}
    profiles = []
    for combo in product(*[range(len(plans[p])) for p in parties]):
        pol = {}
        for p, k in zip(parties, combo):
            pol.update(dict(plans[p][k]))
        c, d, r = evaluate(root, pol)
        K = {}
        for p in parties:
            cc, ll, _ = evaluate(subs[p], pol)
            K[p] = cc + st[p] * ll
        profiles.append({"a": {p: str(k) for p, k in zip(parties, combo)}, "J": c + w * d, "r": r, "K": K})
    game = {"players": parties, "actions": {p: [str(k) for k in range(len(plans[p]))] for p in parties},
            "profiles": profiles}
    return game, plans


def account_holders(n, out=None):
    """Every party named in a leaf account."""
    out = set() if out is None else out
    if "leaf" in n:
        out.update(n["leaf"].get("accounts", {}).keys())
    elif "chance" in n:
        for _, c in n["chance"]:
            account_holders(c, out)
    else:
        for c in n["actions"].values():
            account_holders(c, out)
    return out


def _key(game, q):
    return tuple(q["a"][i] for i in game["players"])


def pure_nash(game, q, S):
    """True iff no party in S lowers its own cost by switching plan alone at profile q."""
    P = game["players"]
    idx = {_key(game, z): z for z in game["profiles"]}
    for i in S:
        pos = P.index(i)
        for s2 in game["actions"][i]:
            alt = list(_key(game, q)); alt[pos] = s2
            if idx[tuple(alt)]["K"][i] < q["K"][i]:
                return False
    return True


def design(spec, agent_of, device="mediator", strategic=(), outside=None, cap_kind="ex_ante", stakes=None):
    """V(device, strategic) with an optional {party: outside cost}. Returns {"value", "x"} with x a
    distribution over plan profiles (keys: tuples of plan indices in game["players"] order), or
    {"infeasible": True}; "private" returns {"lower", "upper"} (see private_bounds)."""
    if device not in DEVICES:
        raise ValueError(f"device must be one of {DEVICES}")
    if cap_kind not in ("ex_ante", "interim", "per_branch"):
        raise ValueError(f"unknown cap_kind {cap_kind!r}")
    if spec.get("objective", "expected") != "expected":
        raise ValueError("strategic design covers the expected-value objective only")
    game, plans = compile_game(spec, agent_of, stakes)
    S = list(strategic)
    bad = [i for i in list(S) + list(outside or {}) + list(stakes or {}) if i not in game["players"]]
    if bad:
        raise ValueError(f"unknown parties {bad}")
    eps = fr(spec["cap"]) if spec.get("cap") is not None else None
    if cap_kind == "interim" and not any(len(game["actions"][i]) > 1 for i in game["players"]):
        cap_kind = "ex_ante"                  # nothing to condition on: interim = ex ante
    base = dict(game, cap=eps, cap_kind=cap_kind)
    if outside:
        base["outside"] = {i: fr(v) for i, v in outside.items()}
    out = {"device": device, "strategic": S, "game": game, "plans": plans}
    if device == "mediator":
        res = obedient_lp.solve(dict(base, strategic=S))
    elif device == "public":
        keep = [q for q in game["profiles"] if pure_nash(game, q, S)]
        if eps is not None and cap_kind in ("interim", "per_branch"):
            keep = [q for q in keep if q["r"] <= eps]   # everyone sees the drawn profile
        pub = dict(base, profiles=keep, strategic=[])
        if cap_kind in ("interim", "per_branch"):
            pub["cap_kind"] = "ex_ante"
        res = obedient_lp.solve(pub) if keep else {"infeasible": True}
    elif device == "deterministic":
        feas = [q for q in game["profiles"] if (eps is None or q["r"] <= eps) and pure_nash(game, q, S)
                and all(q["K"][i] <= v for i, v in base.get("outside", {}).items())]
        if feas:
            q = min(feas, key=lambda z: z["J"])
            res = {"value": q["J"], "x": {_key(game, q): F(1)}}
        else:
            res = {"infeasible": True}
    else:
        res = private_bounds(spec, agent_of, S, outside, cap_kind, stakes)
    out.update(res)
    return out


def private_bounds(spec, agent_of, strategic=(), outside=None, cap_kind="ex_ante", stakes=None):
    """Independent mixed plans (each party draws one complete plan with its own coin; no common draw).
    Certified bracket: lower = mediator value (a product of mixed plans is a distribution over profiles,
    and an independent equilibrium is a correlated one), upper = deterministic value (a pure plan is a
    product). Certificates: equal ends give the exact value; an infeasible mediator program means the
    private one is infeasible too; when at most one party has a choice, every distribution is a product,
    so the mediator value is exact. Otherwise the value is a polynomial program (CORE.md:29), not computed
    by this helper (theory/final-form-2026-12-07/ITEM_02_design.md:45)."""
    S = list(strategic)
    lo = design(spec, agent_of, "mediator", S, outside, cap_kind, stakes)
    up = design(spec, agent_of, "deterministic", S, outside, cap_kind, stakes)
    lower = lo.get("value"); upper = up.get("value")
    if lo.get("infeasible"):
        return {"lower": None, "upper": None, "exact": True, "infeasible": True, "value": None}
    choosers = [i for i in lo["game"]["players"] if len(lo["game"]["actions"][i]) > 1]
    if len(choosers) <= 1:
        return {"lower": lower, "upper": lower, "exact": True, "value": lower}
    if upper is not None and lower > upper:
        raise AssertionError("bracket crossed: mediator above deterministic")
    exact = (lower is not None and lower == upper)
    if not exact and lower is not None and (spec.get("cap") is None or cap_kind == "ex_ante") and _is_product(lo):
        # the mediator's witness is already independent coins: it is a mixed Nash point for S, with the same
        # expected cost and risk, so the lower bound is attained by private coins
        return {"lower": lower, "upper": lower, "exact": True, "value": lower}
    return {"lower": lower, "upper": upper, "exact": exact, "value": upper if exact else None}


def _is_product(res):
    """True when the optimal mediator distribution x over plan-profile keys is the product of its marginals."""
    x = {k: v for k, v in res.get("x", {}).items() if v}
    if not x:
        return False
    n = len(next(iter(x)))
    marg = [dict() for _ in range(n)]
    for k, v in x.items():
        for i in range(n):
            marg[i][k[i]] = marg[i].get(k[i], F(0)) + v
    for k in product(*[list(m) for m in marg]):
        pr = F(1)
        for i in range(n):
            pr *= marg[i][k[i]]
        if x.get(k, F(0)) != pr:
            return False
    return True


def ladder(spec, agent_of, cap_kind="ex_ante", outside=None):
    """All device values for followers (S empty) and for all parties self-interested."""
    game, _ = compile_game(spec, agent_of)
    rows = {}
    for S in ((), tuple(game["players"])):
        for dev in ("deterministic", "public", "mediator"):
            rows[(dev, S)] = design(spec, agent_of, dev, S, outside, cap_kind).get("value")
    return rows


if __name__ == "__main__":
    import json
    spec = json.load(open(sys.argv[1]))
    agent_of = spec.pop("agent_of")
    for (dev, S), v in ladder(spec, agent_of).items():
        print(f"{dev:13s} strategic={list(S)}: {v}")
