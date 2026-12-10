#!/usr/bin/env python3
"""Does a proposed split of a design problem preserve what the advertised result needs? (acceptance test 4)

CORE.md:191 says exact folding must keep the same joint kernel for actions, reports, charges and ruin AND
must preserve feasible deviations (the same joint kernel for actions, reports, time, charges and ruin). The compact solver checks cost and risk for binary builds
(theory/design-large-2026-12-08/NOTE.md:53-79). This module adds the strategic half: a split that keeps the
team's cost and risk can still change which plans a self-interested party wants to break.

Input: the full problem (a tools/design_solver.py tree with leaf accounts, agent_of: infoset -> party) and
the proposed parts, each (spec_k, agent_of_k) over its own information sets. A profile of the full problem
restricts to one profile per part (each information set belongs to exactly one part). split_check()
enumerates EVERY complete plan profile of the full problem (exact fractions, nothing pruned) and compares:

  information  every information set of the full problem is in exactly one part, with the same action
               labels and the same owner, and the parts have no other information sets (a diagnostic:
               names alone do not fix who observes what).
  kernel       with accounts removed, the full tree is IDENTICAL to the parts played one after another,
               nobody seeing another part's history (compose(), in the given order or any reordering):
               the same chance laws, menus, timing, charges, losses and ruin flags on every path. This is
               what fixes legal information and the joint kernel (CORE.md:191); equal expected scores
               alone do not (a fair charge of 0 or 2 has the same mean as a constant 1). Problems whose
               parts interleave in time must be written in this sequential form to be checked.
  path accounts each leaf's private accounts equal the sum of the matching part leaves' accounts.
  cost         J = c + w d of the full profile equals the sum of the parts' J.
  risk         the full ruin probability equals the composition rule the split claims: "or_independent"
               (1 - prod(1 - r_k): ruin if any part fails, parts independent) or "sum" (disjoint failure
               events). A joint cap on the whole still needs its own allocation across parts.
  accounts     each party's own cost K_i = c_i + w_i l_i of the full profile equals the sum over parts.
  deviations   each party's best unilateral gain (switching all of its information sets at once, every
               other rule held fixed) in the full problem equals the sum of its best gains in the parts.

If kernel and accounts hold, deviations hold for pure plan profiles: a party's alternatives are the
Cartesian product of its part plans, its cost adds across parts at EVERY profile (alternatives included),
so each unilateral gain adds and the best gain is the sum of the best part gains. The deviation comparison
is still computed directly, so a wrong argument cannot hide a failure. This does NOT carry over to mediated
(correlated) recommendations: a party that obeys in each part separately may gain when its recommendation
in one part tells it something about another part; obedience there must condition on the party's whole
recommendation (run tools/strategic_design.py on the full problem). Cap allocation across parts is not
checked: a joint cap on the whole needs its own split of the risk budget.

Failures carry "kind" and "detail"; "profile" is set for cost, risk, accounts and deviations, "party" for
accounts and deviations; information and kernel failures carry neither. Exponential in the number of
information sets: exact, not fast. Unilateral deviations only (no coalitions); one expected-value task.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction as F
from itertools import permutations, product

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


def _strip(n):
    """The tree without private accounts, with exact numbers (for structural comparison)."""
    if "leaf" in n:
        lf = n["leaf"]
        return ("leaf", fr(lf["charge"]), fr(lf["loss"]), int(lf["ruin"]))
    if "chance" in n:
        return ("chance", tuple((fr(p), _strip(c)) for p, c in n["chance"]))
    return ("decide", n["decide"], tuple(sorted((a, _strip(c)) for a, c in n["actions"].items())))


def _accts(lf):
    return {k: (fr(a), fr(b)) for k, (a, b) in lf.get("accounts", {}).items() if (fr(a), fr(b)) != (0, 0)}


def _account_paths_differ(a, b, path=()):
    """First path on which two structurally identical trees carry different leaf accounts (None if none)."""
    if "leaf" in a:
        return None if _accts(a["leaf"]) == _accts(b["leaf"]) else path
    if "chance" in a:
        for k, ((_, ca), (_, cb)) in enumerate(zip(a["chance"], b["chance"])):
            r = _account_paths_differ(ca, cb, path + (k,))
            if r is not None:
                return r
        return None
    for act in a["actions"]:
        r = _account_paths_differ(a["actions"][act], b["actions"][act], path + ((a["decide"], act),))
        if r is not None:
            return r
    return None


def compose(trees):
    """The independent product of part trees, played one after another, nobody seeing another part's
    history: charges, losses and accounts add, ruin is OR. A split of compose(parts) into parts passes when
    the parts' information-set names are disjoint (a name shared by two parts becomes one set: one action
    forced in both, and split_check reports an information failure)."""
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
    parts = list(parts)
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
        proots.append(r_k); psets.append(infosets(r_k)); pw.append(fr(spec_k.get("stake", 1)))
        if pw[-1] != w:
            raise ValueError("unsupported: every part must state the full problem's stake (one currency for J); "
                             f"part {len(pw) - 1} has {pw[-1]}, the full problem {w}")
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

    # kernel: the full tree without accounts must be the sequential product of the parts
    bare = _strip(root)
    orders = list(permutations(range(len(proots)))) if len(proots) <= 4 else [tuple(range(len(proots)))]
    match = None
    for order in orders:
        comp = compose([proots[k] for k in order])
        if _strip(comp) == bare:
            match = comp
            break
    if match is None:
        fail("kernel", "with accounts removed, the full tree is not the parts played one after another "
             "(chance laws, menus, timing, charges, losses or ruin differ on some path, or a part's choice "
             "can see another part's history)")
        if stop_at_first:
            return {"ok": False, "failures": fails, "profiles": 0}
    bad_path = _account_paths_differ(root, match) if match is not None else None
    if bad_path is not None:
        fail("accounts", f"leaf accounts differ from the sum of the parts' accounts on path {bad_path}")
        if stop_at_first:
            return {"ok": False, "failures": fails, "profiles": 0}

    from strategic_design import account_holders
    parties = sorted(set(_parties(root, agent_of, sets)) | set().union(*[account_holders(rk) for rk in proots]),
                     key=str)
    unknown = sorted(set(stakes or {}) - set(parties), key=str)
    if unknown:
        raise ValueError(f"stakes name unknown parties {unknown}")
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
