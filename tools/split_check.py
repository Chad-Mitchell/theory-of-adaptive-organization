#!/usr/bin/env python3
"""Does a proposed split of a design problem preserve what the advertised result needs? (acceptance test 4)

CORE.md:191 says exact folding must keep the same joint kernel for actions, reports, charges and ruin AND
must preserve feasible deviations. The compact solver checks cost and risk for binary builds
(theory/design-large-2026-12-08/NOTE.md:53-79). This module adds the strategic half: a split that keeps the
team's cost and risk can still change which plans a self-interested party wants to break.

Input: the full problem (a tools/design_solver.py tree with leaf accounts, agent_of: infoset -> party) and
the proposed parts, each (spec_k, agent_of_k) over its own information sets. A profile of the full problem
restricts to one profile per part (each information set belongs to exactly one part). split_check()
enumerates EVERY complete plan profile of the full problem (exact fractions, nothing pruned) and compares:

  information  every information set of the full problem is in exactly one part, with the same action
               labels and the same owner, and the parts have no other information sets. (A part's party
               must not see less or more than it legally sees in the full problem.)
  cost         J = c + w d of the full profile equals the sum of the parts' J.
  risk         the full ruin probability equals the composition rule the split claims: "or_independent"
               (1 - prod(1 - r_k): ruin if any part fails, parts independent) or "sum" (disjoint failure
               events). A joint cap on the whole still needs its own allocation across parts.
  accounts     each party's own cost K_i = c_i + w_i l_i of the full profile equals the sum over parts.
  deviations   each party's best unilateral gain (switching all of its information sets at once, every
               other rule held fixed) in the full problem equals the sum of its best gains in the parts.

If information and accounts hold, deviations hold (a party's plan is a product of its part plans and its
cost adds, so the minimum of the sum is the sum of the minima); the deviation comparison is still computed
directly, so a wrong argument cannot hide a failure. A passing check is exact for the profiles enumerated
(all of them); a failing check returns the first witness profile and party. It is exponential in the number
of information sets: exact, not fast. It checks unilateral deviations only (no coalitions), plan-level
obedience (as tools/strategic_design.py), and one expected-value task.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from design_solver import evaluate, fr, infosets, normalize  # noqa: E402

RISK_RULES = ("or_independent", "sum")


def _graft(node, rest):
    """Attach the tree `rest` below every leaf of `node`, adding charges, losses and accounts; ruin is OR."""
    if "leaf" in node:
        return _shift(rest, node["leaf"])
    if "chance" in node:
        return {"chance": [[p, _graft(c, rest)] for p, c in node["chance"]]}
    return {"decide": node["decide"], "actions": {a: _graft(c, rest) for a, c in node["actions"].items()}}


def _shift(node, base):
    if "leaf" in node:
        lf = node["leaf"]
        acc = {k: (fr(a), fr(b)) for k, (a, b) in base.get("accounts", {}).items()}
        for k, (a, b) in lf.get("accounts", {}).items():
            a0, b0 = acc.get(k, (F(0), F(0)))
            acc[k] = (a0 + fr(a), b0 + fr(b))
        out = {"charge": fr(base["charge"]) + fr(lf["charge"]), "loss": fr(base["loss"]) + fr(lf["loss"]),
               "ruin": int(bool(base["ruin"]) or bool(lf["ruin"]))}
        if acc:
            out["accounts"] = acc
        return {"leaf": out}
    if "chance" in node:
        return {"chance": [[p, _shift(c, base)] for p, c in node["chance"]]}
    return {"decide": node["decide"], "actions": {a: _shift(c, base) for a, c in node["actions"].items()}}


def compose(trees):
    """The independent product of part trees, played one after another, nobody seeing another part's
    history: charges, losses and accounts add, ruin is OR. A split of compose(parts) into parts passes."""
    trees = [normalize(t) for t in trees]
    out = trees[-1]
    for t in reversed(trees[:-1]):
        out = _graft(t, out)
    return out


def _own_cost(root, pol, party, stake):
    def acct(n):
        if "leaf" in n:
            c, l = n["leaf"].get("accounts", {}).get(party, (F(0), F(0)))
            return {"leaf": {"charge": fr(c), "loss": fr(l), "ruin": 0}}
        if "chance" in n:
            return {"chance": [[q, acct(c)] for q, c in n["chance"]]}
        return {"decide": n["decide"], "actions": {a: acct(c) for a, c in n["actions"].items()}}
    c, l, _ = evaluate(acct(root), pol)
    return c + stake * l


def _parties(root, agent_of, sets):
    from strategic_design import account_holders
    return sorted(set(agent_of[I] for I in sets) | account_holders(root), key=str)


def _best_gain(root, sets, pol, agent_of, party, stake):
    mine = sorted((I for I in sets if agent_of[I] == party), key=str)
    now = _own_cost(root, pol, party, stake)
    best = now
    for combo in product(*[sorted(sets[I][0]["actions"], key=repr) for I in mine]):
        alt = dict(pol); alt.update(zip(mine, combo))
        best = min(best, _own_cost(root, alt, party, stake))
    return now - best


def split_check(full_spec, agent_of, parts, risk="or_independent", stakes=None, stop_at_first=True):
    """Returns {"ok": bool, "failures": [{"kind", "detail", "profile", "party"}], "profiles": n}."""
    if risk not in RISK_RULES:
        raise ValueError(f"risk must be one of {RISK_RULES}")
    root = normalize(full_spec["tree"])
    if "tasks" in root:
        raise ValueError("split_check covers one task")
    w = fr(full_spec.get("stake", 1))
    sets = infosets(root)
    missing = sorted((I for I in sets if I not in agent_of), key=str)
    if missing:
        raise ValueError(f"agent_of must name the party of every information set; missing {missing}")
    proots, psets, pw = [], [], []
    for spec_k, ag_k in parts:
        r_k = normalize(spec_k["tree"])
        if "tasks" in r_k:
            raise ValueError("split_check covers one task")
        proots.append(r_k); psets.append(infosets(r_k)); pw.append(fr(spec_k.get("stake", w)))
        if pw[-1] != w:
            raise ValueError("every part must use the full problem's stake (J must be in one currency)")
        for I in psets[-1]:
            if I not in ag_k:
                raise ValueError(f"part agent_of must name the party of {I!r}")
    fails = []

    def fail(kind, detail, pol=None, party=None):
        fails.append({"kind": kind, "detail": detail, "profile": pol, "party": party})

    # information
    owner = {}
    for k, (S_k, (_, ag_k)) in enumerate(zip(psets, parts)):
        for I in S_k:
            if I in owner:
                fail("information", f"information set {I!r} is in parts {owner[I]} and {k}")
            owner[I] = k
            if I not in sets:
                fail("information", f"part {k} has information set {I!r}, which the full problem does not have")
            else:
                if set(S_k[I][0]["actions"]) != set(sets[I][0]["actions"]):
                    fail("information", f"{I!r} offers different actions in part {k}")
                if ag_k[I] != agent_of[I]:
                    fail("information", f"{I!r} belongs to {agent_of[I]!r} in the full problem, {ag_k[I]!r} in part {k}")
    for I in sets:
        if I not in owner:
            fail("information", f"information set {I!r} of the full problem is in no part")
    if fails:
        return {"ok": False, "failures": fails, "profiles": 0}

    parties = _parties(root, agent_of, sets)
    st = {p: fr((stakes or {}).get(p, w)) for p in parties}
    names = sorted(sets, key=str)
    count = 0
    for combo in product(*[sorted(sets[I][0]["actions"], key=repr) for I in names]):
        pol = dict(zip(names, combo))
        count += 1
        c, d, r = evaluate(root, pol)
        sub = [{I: pol[I] for I in S_k} for S_k in psets]
        vals = [evaluate(rk, sk) for rk, sk in zip(proots, sub)]
        J_parts = sum(cc + w * dd for cc, dd, _ in vals)
        if c + w * d != J_parts:
            fail("cost", f"J = {c + w * d} in the full problem, {J_parts} summed over parts", pol)
        rs = [rr for _, _, rr in vals]
        if risk == "sum":
            r_parts = sum(rs)
        else:
            surv = F(1)
            for rr in rs:
                surv *= 1 - rr
            r_parts = 1 - surv
        if r != r_parts:
            fail("risk", f"ruin probability {r} in the full problem, {r_parts} by the rule {risk!r}", pol)
        for p in parties:
            K = _own_cost(root, pol, p, st[p])
            K_parts = sum(_own_cost(rk, sk, p, st[p]) for rk, sk in zip(proots, sub))
            if K != K_parts:
                fail("accounts", f"{p!r} pays {K} in the full problem, {K_parts} summed over parts", pol, p)
            g = _best_gain(root, sets, pol, agent_of, p, st[p])
            g_parts = sum(_best_gain(rk, S_k, sk, parts[k][1], p, st[p])
                          for k, (rk, S_k, sk) in enumerate(zip(proots, psets, sub)))
            if g != g_parts:
                fail("deviations", f"{p!r} gains {g} by deviating in the full problem, {g_parts} summed over "
                     "parts", pol, p)
        if fails and stop_at_first:
            break
    return {"ok": not fails, "failures": fails, "profiles": count}
