"""Worked specifications for tools/design_solver.py and the known answers they must reproduce.

Run from the repository root: python3 -B theory/design-solver-2026-12-08/code/examples.py
Each spec is written in the solver's general tree format (no instance-specific optimizer).
"""
import os
import sys
from fractions import Fraction as F
from itertools import product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "tools"))
import design_solver as ds  # noqa: E402
from design_solver import chance, decide, leaf, tasks  # noqa: E402


# ---------------------------------------------------------------- 1. two terminals, one late query
# theory/final-form-2026-12-07/ITEM_02_design.md:85-118 and code/design.py. Full (unreduced) menu: every
# truth table on the purchased reads at each store, including constants and complements.
def bit(table, s):
    return (table >> s) & 1


def item02_spec(reduced=False):
    world = range(4)                          # state = 2*X + Y
    fees = {"-": F(0), "X": F(1, 8), "Y": F(1, 4), "XY": F(3, 8)}
    mask = {"-": 0, "X": 2, "Y": 1, "XY": 3}

    def menu(sens):
        m = mask[sens]
        ok = [t for t in range(16) if all(bit(t, x) == bit(t, y) for x in world for y in world if x & m == y & m)]
        if reduced:  # design.py's identification: one per complement pair, constants dropped
            ok = [t for t in ok if t % 2 == 0 and t != 0]
        return [None] + ok

    def sym(t, s):
        return "-" if t is None else bit(t, s)

    def use(build, install, s, site, query, local, hub):
        target = (s >> 1) & 1 if query == "X" else s & 1
        ls = sym(local, s)
        base = (build, site, query, ls)

        def answer(info, extra):
            return decide(("ans",) + info, {a: leaf(install + extra, int(a != target), int(a != target))
                                            for a in (0, 1)})
        acts = {"no": answer(base + ("-",), F(0))}
        if hub is not None:
            acts["fetch"] = answer(base + (sym(hub, s),), F(1, 4))
        return decide(("fetch",) + base, acts)

    def after_build(sens, hub, L, R):
        build = (sens, hub, L, R)
        install = fees[sens] + (F(1, 32) if hub is not None else 0) + F(1, 16) * ((L is not None) + (R is not None))
        return chance([(F(1, 4), chance([(F(1, 2), chance([(F(3, 4), use(build, install, s, site, "X",
                                                                         L if site == "L" else R, hub)),
                                                          (F(1, 4), use(build, install, s, site, "Y",
                                                                        L if site == "L" else R, hub))]))
                                         for site in ("L", "R")])) for s in world])

    tree = decide("sensors", {sens: decide(("hub", sens), {str(h): decide(("L", sens, h), {str(L): decide(
        ("R", sens, h, L), {str(R): after_build(sens, h, L, R) for R in menu(sens)}) for L in menu(sens)})
        for h in menu(sens)}) for sens in fees})
    return {"stake": 1, "cap": F(1, 16), "lottery": True, "tree": tree}


# ---------------------------------------------------------------- 2. same curve, different hardware
# ITEM_02_design.md:122 (counterexample 1): A reads X, B reads Y, unit fee, task guess X, stake 4, cap 1.
def hardware_spec(hw):
    def node(x, y):
        seen = x if hw == "A" else y
        return decide("read", {"blind": decide("guess-blind", {g: leaf(0, int(g != x), 0) for g in (0, 1)}),
                               "read": decide(("guess", seen), {g: leaf(1, int(g != x), 0) for g in (0, 1)})})
    tree = chance([(F(1, 4), node(x, y)) for x in (0, 1) for y in (0, 1)])
    return {"stake": 4, "cap": 1, "lottery": True, "tree": tree}


# ---------------------------------------------------------------- 3. keep or rebuild (H2 crossover)
# theory/open-items-2026-12-05/NOTE.md:68-76: four uses, query AB or AC with probability 1/2 each;
# keeping a feature costs F + N h = 2 + 4/4 = 3 all-in; rebuilding costs 1 per request. Expected 7, 8, 9.
def cache_spec(force=None):
    def tail(keep, k, cost):
        if k == 4:
            return leaf(cost)
        return chance([(F(1, 2), tail(keep, k + 1, cost + sum(1 for f in q if f not in keep))) for q in ("AB", "AC")])

    def install(i, keep):
        if i == 3:
            return tail(keep, 0, F(3) * len(keep))
        f = "ABC"[i]
        opts = {"keep": install(i + 1, keep + f), "rebuild": install(i + 1, keep)}
        if force is not None:
            opts = {k: v for k, v in opts.items() if (k == "keep") == (f in force)}
        return decide(("keep", f), opts)
    return {"stake": 1, "cap": 1, "lottery": False, "tree": install(0, "")}


# ---------------------------------------------------------------- 4. unannounced tasks, n specialists
# ITEM_02_design.md:43: specialists cost 0 on their own task, 1 on every other; minimax regret 1 - 1/n.
def specialists_spec(n, lottery=True):
    tree = tasks([(f"t{t}", decide("pick", {f"s{i}": leaf(int(i != t)) for i in range(n)})) for t in range(n)])
    return {"stake": 1, "cap": 1, "lottery": lottery, "objective": "worst_regret", "tree": tree}


# ---------------------------------------------------------------- 5. nested hierarchy: choose the tree
# theory/open-items-2026-12-05/NOTE.md:23-27 (TREE-DESIGN): four fair bits, root task (x1^x2, x3^x4),
# one unit per installed edge bit. Pairing 12/34 costs 6; crossing 13/24 costs 8. Here the solver must
# also find the messages: each internal node may send nothing, any one-bit function, or both bits.
# Menu: the three balanced pairings only (the cited recursion ranges over all 15 rooted binary trees).
def hierarchy_spec(only=None):
    pairings = {"12|34": ((0, 1), (2, 3)), "13|24": ((0, 2), (1, 3)), "14|23": ((0, 3), (1, 2))}
    if only:
        pairings = {only: pairings[only]}
    encs = ["none", "both"] + [f"f{t}" for t in range(16)]
    width = {"none": 0, "both": 2, **{f"f{t}": 1 for t in range(16)}}

    def msg(e, a, b):
        if e == "none":
            return "-"
        if e == "both":
            return f"{a}{b}"
        return str(bit(int(e[1:]), 2 * a + b))

    def root(p, e1, e2):
        (i, j), (k, l) = pairings[p]
        cost = 4 + width[e1] + width[e2]
        def state(x):
            target = (x[0] ^ x[1], x[2] ^ x[3])
            m1, m2 = msg(e1, x[i], x[j]), msg(e2, x[k], x[l])
            return decide(("root", p, e1, e2, m1, m2),
                          {f"{a}{b}": leaf(cost, int((a, b) != target), int((a, b) != target))
                           for a in (0, 1) for b in (0, 1)})
        return chance([(F(1, 16), state(x)) for x in product((0, 1), repeat=4)])

    tree = decide("topology", {p: decide(("enc1", p), {e1: decide(("enc2", p, e1), {e2: root(p, e1, e2)
                                                                                     for e2 in encs})
                                                        for e1 in encs}) for p in pairings})
    return {"stake": 1, "cap": 0, "lottery": False, "tree": tree}


# ---------------------------------------------------------------- 6. agents sharing a record (pooling)
# CORE.md:61 (pool): a shared record pays when it supplies the decisions in time for less total cost,
# including links, than separate copies. Two agents; each is asked, independently with probability 1/2, to
# report a shared fair driver X (stake 4 per error, so guessing blind costs 2 in expectation). Options: a private read at each agent (a each), or one
# shared read (b) that an asked agent may fetch at link price l per use. Separate copies cost 2a; the
# shared store costs b + l (expected one fetch). The solver must find the switch at l = 2a - b = 1/2.
def pooling_spec(a, b, l):
    def agent(name, arch, x):
        acts = {"guess": decide((name, arch, "blind"), {g: leaf(0, int(g != x)) for g in (0, 1)})}
        if arch == "private":
            acts = {"guess": decide((name, arch, "own", x), {g: leaf(0, int(g != x)) for g in (0, 1)})}
        if arch == "shared":
            acts["fetch"] = decide((name, arch, "fetched", x), {g: leaf(l, int(g != x)) for g in (0, 1)})
        return decide((name, arch, "act"), acts)

    def world(arch, setup):
        def pair(x, asked):
            parts = [agent(n, arch, x) for n, q in zip(("A1", "A2"), asked) if q]
            node = leaf(setup)
            for p in reversed(parts):  # sequential composition: charges of each agent's leaf add
                node = _seq(p, node)
            return node
        return chance([(F(1, 2), chance([(F(1, 4), pair(x, asked)) for asked in product((0, 1), repeat=2)]))
                       for x in (0, 1)])
    tree = decide("architecture", {"none": world("none", 0), "private": world("private", 2 * a),
                                   "shared": world("shared", b)})
    return {"stake": 4, "cap": 1, "lottery": False, "tree": tree}


def _seq(first, then):
    """Append the subtree `then` below every leaf of `first`, adding charges, losses and ruin flags."""
    if "leaf" in first:
        lf = first["leaf"]
        def add(n):
            if "leaf" in n:
                m = n["leaf"]
                return leaf(lf["charge"] + m["charge"], lf["loss"] + m["loss"], max(lf["ruin"], m["ruin"]))
            if "chance" in n:
                return chance([(p, add(c)) for p, c in n["chance"]])
            return decide(n["decide"], {k: add(c) for k, c in n["actions"].items()})
        return add(then)
    if "chance" in first:
        return chance([(p, _seq(c, then)) for p, c in first["chance"]])
    return decide(first["decide"], {k: _seq(c, then) for k, c in first["actions"].items()})


# ---------------------------------------------------------------- 7. a small swarm with a fixed-rule rival
# CORE.md:85 (swarm), CORE.md:87 (STRAT-BR: a best reply to a rival whose full rule is specified is Theorem D
# on the world containing it). A patch is good with probability 1/2. Each of three foragers sees an
# independent private cue that matches the patch with probability 3/4 and chooses go/stay. Going costs 1/4
# to the goer. The team loss is 1 when a good patch is lost (nobody went, or the rival took it) and 0
# otherwise. A rival
# with a SPECIFIED rule takes a good patch first with probability 1/4 if exactly one forager goes, 0 if two or
# more go (crowding deters it). Team objective: total going charges + loss (stake 1). Per-member accounts
# (for deviation_check): own going charge, own share of the loss of the patch (1/3 each).
def swarm_spec():
    names = ("f1", "f2", "f3")

    def outcome(good, gos):
        k = sum(gos)
        charge = F(k, 4)
        acc = {}
        if not good:
            return chance([(1, leaf(charge, 0, 0, {n: (F(g, 4), F(0)) for n, g in zip(names, gos)}))])
        if k == 0:
            return leaf(charge, 1, 1, {n: (F(0), F(1, 3)) for n in names})
        steal = F(1, 4) if k == 1 else F(0)
        lost = leaf(charge, 1, 1, {n: (F(g, 4), F(1, 3)) for n, g in zip(names, gos)})
        won = leaf(charge, 0, 0, {n: (F(g, 4), F(0)) for n, g in zip(names, gos)})
        return chance([(steal, lost), (1 - steal, won)])

    def members(good, cues, i, gos):
        if i == 3:
            return outcome(good, gos)
        return decide((names[i], cues[i]), {"go": members(good, cues, i + 1, gos + (1,)),
                                            "stay": members(good, cues, i + 1, gos + (0,))})

    def cue_draws(good):
        branches = []
        for cues in product((0, 1), repeat=3):
            p = F(1)
            for c in cues:
                p *= F(3, 4) if c == good else F(1, 4)
            branches.append((p, members(good, cues, 0, ())))
        return chance(branches)
    tree = chance([(F(1, 2), cue_draws(g)) for g in (0, 1)])
    return {"stake": 1, "cap": 1, "lottery": False, "tree": tree}


def main():
    out = {}
    s = ds.solve(item02_spec())
    (q1, (v1, _)), (q2, (v2, _)) = s["mix"]
    print(f"[1] ITEM_02 instance, full menu: infosets={s['n_infosets']} rows={len(s['rows'])} "
          f"enumerated={len(s['enumerated_infosets'])}")
    print(f"    best deterministic J={s['deterministic'][0]}; lottery J={s['value']}; lambda={s['lambda']}")
    print(f"    branches: q={q1} (c,d,r)={tuple(map(str, v1))}; q={q2} (c,d,r)={tuple(map(str, v2))}")
    print(f"    certificate: every row has c + d + {s['lambda']}(r - 1/16) >= {s['value']}")
    out["item02"] = s
    for hw in ("A", "B"):
        t = ds.solve(hardware_spec(hw))
        print(f"[2] hardware {hw}: minimum {t['value']}")
        out["hw" + hw] = t
    c = ds.solve(cache_spec())
    keep = sorted(f for (I, a) in c["deterministic"][2] if isinstance(I, tuple) and I[0] == "keep" and a == "keep" for f in I[1])
    alts = {k: ds.solve(cache_spec(force=k))["value"] for k in ("", "A", "ABC")}
    print(f"[3] keep or rebuild: optimum {c['value']} keeping {''.join(keep)}; rebuild all {alts['']}, "
          f"keep A {alts['A']}, keep all {alts['ABC']}")
    out["cache"] = (c, alts)
    for n in (2, 3, 4):
        r = ds.solve(specialists_spec(n))
        d = ds.solve(specialists_spec(n, lottery=False))
        print(f"[4] {n} specialists: minimax regret lottery {r['value']} "
              f"(weights {sorted(str(q) for q, _ in r['mix'])}); deterministic {d['value']}")
        out[f"spec{n}"] = (r, d)
    h = ds.solve(hierarchy_spec())
    top = dict((I, a) for I, a in h["deterministic"][2] if I == "topology")
    cross = ds.solve(hierarchy_spec("13|24"))["value"]
    print(f"[5] hierarchy: least exact cost {h['value']} with topology {top['topology']}; "
          f"forced 13|24: {cross}")
    out["hier"] = (h, cross)
    for a, b, l in [(F(3, 8), F(1, 4), F(1, 4)), (F(3, 8), F(1, 4), F(1, 2)), (F(3, 8), F(1, 4), F(5, 8))]:
        p = ds.solve(pooling_spec(a, b, l))
        arch = dict((I, x) for I, x in p["deterministic"][2] if I == "architecture")["architecture"]
        print(f"[6] pooling a={a} b={b} l={l}: separate copies 2a={2*a}, shared b+l={b+l}; "
              f"optimum {p['value']} via {arch}")
        out[f"pool{l}"] = (p, arch)
    sw = ds.solve(swarm_spec())
    pol = dict(sw["deterministic"][2])
    gains = ds.deviation_check(swarm_spec(), pol, {I: I[0] for I in pol})
    print(f"[7] swarm with rival: team optimum {sw['value']}; policy "
          f"{ {f'{k[0]}|cue{k[1]}': v for k, v in sorted(pol.items())} }")
    print(f"    best unilateral gain on own account: { {k: str(v) for k, v in gains.items()} }")
    out["swarm"] = (sw, gains)
    hs = hierarchy_spec()
    lb = ds.relaxation_lower_bound({**hs, "lambdas": [0, 1, 10, 100]})
    j, r, _ = ds.coordinate_descent(hs)
    print(f"[8] hierarchy bounds: full-information relaxation lower bound {lb} (exact optimum {h['value']}); "
          f"one-set-at-a-time descent from the default start stops at J={j}, risk={r} (cap 0)")
    out["bounds"] = (lb, j, r)
    return out


if __name__ == "__main__":
    main()
