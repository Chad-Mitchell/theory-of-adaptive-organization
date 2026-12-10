#!/usr/bin/env python3
"""One calculation for followers, self-interested parts and parts that may leave (V_eps, CORE.md:9-11).

Plain version: write the situation down once, as the solver's tree with a party named for every
information set and each party's own charge and loss on every leaf. Then the same program answers
"what is the best a team of instruction followers could do?", "what is the best that no self-interested
party wants to break?" and "what if a party can walk away?" - the only things that change are which
parties are checked for incentives and what kind of shared randomness the designer may use.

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
                          profile must itself be a pure Nash point for S (everyone knows what was drawn).
  device "mediator":      a draw over profiles; each party is told only its own plan (Aumann 1974/1987;
                          Myerson 1986; obedience is linear, tools/obedient_lp.py). With S empty this is the
                          public lottery of design_solver (same value), with S = all parties and no cap it is
                          the best (normal-form) correlated equilibrium.
  device "private":       each party draws its own plan with its own coin, independently. For S empty and
                          no cap this equals "deterministic" (an average of plans is never below the best
                          plan). Otherwise this module returns only bounds; see the docstring of
                          private_bounds().

Ordering (PROVED, set inclusions): for any S, V(mediator,S) <= V(public,S) <= V(deterministic,S) and
V(mediator,S) <= V(private,S) <= V(deterministic,S); V(device,S) <= V(device,S') when S is a subset of S'.
V(mediator,S) - V(mediator,{}) is the exact price of the incentive constraints for this table: zero iff
SOME team-optimal lottery is obedient (the LP searches the whole optimal face, not one witness).

What this does NOT cover (each needs its own contract):
  * credibility off the path: obedience is checked ex ante on whole plans; a threat that is never tested
    (reached with probability zero) is not required to be one the threatener would carry out. Subgame-
    perfect or sequential versions are not computed here (test_strategic_design.py::test_noncredible_threat).
  * richer mediation: recommendations revealed move by move (extensive-form correlated equilibrium) or
    reports of private types (communication equilibrium) can do better; the plan-level value here is an
    upper bound for them, not their value (von Stengel & Forges 2008: every normal-form correlated
    equilibrium outcome is an extensive-form one).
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
    parties = sorted(set(agent_of[I] for I in sets), key=str)
    plans = {}
    for p in parties:
        mine = sorted((I for I in sets if agent_of[I] == p), key=str)
        plans[p] = [tuple(zip(mine, c)) for c in product(*[sorted(sets[I][0]["actions"]) for I in mine])]
    st = {p: fr((stakes or {}).get(p, w)) for p in parties}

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
    game, plans = compile_game(spec, agent_of, stakes)
    S = list(strategic)
    bad = [i for i in S if i not in game["players"]]
    if bad:
        raise ValueError(f"unknown parties {bad}")
    eps = fr(spec["cap"]) if spec.get("cap") is not None else None
    base = dict(game, cap=eps, cap_kind=cap_kind)
    if outside:
        base["outside"] = {i: fr(v) for i, v in outside.items()}
    out = {"device": device, "strategic": S, "game": game, "plans": plans}
    if device == "mediator":
        res = obedient_lp.solve(dict(base, strategic=S))
    elif device == "public":
        keep = [q for q in game["profiles"] if pure_nash(game, q, S)]
        res = obedient_lp.solve(dict(base, profiles=keep, strategic=[])) if keep else {"infeasible": True}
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
    """Independent private coins (each party draws its own plan; no common draw). Exact here only for
    followers with no binding cap, where the value equals the deterministic one. Otherwise it returns a
    certified bracket: lower = mediator value (every product distribution is a distribution; and an
    independent Nash point is a correlated equilibrium), upper = deterministic value (a pure plan is a
    product distribution), either side None when that program is infeasible. Closing the bracket is a
    polynomial program (CORE.md:29)."""
    lo = design(spec, agent_of, "mediator", strategic, outside, cap_kind, stakes)
    up = design(spec, agent_of, "deterministic", strategic, outside, cap_kind, stakes)
    lower = lo.get("value"); upper = up.get("value")
    exact = (lower is not None and lower == upper)
    return {"lower": lower, "upper": upper, "exact": exact, "value": upper if exact else None}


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
