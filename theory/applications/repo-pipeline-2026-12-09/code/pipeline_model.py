#!/usr/bin/env python3
"""The repository's own build-and-review pipeline written as a finite design problem for
tools/design_solver.py (Theorem D, CORE.md:27), solved exactly, compared with the pipeline in use,
and swept over the stake w, the cap eps and every estimated input.

Run from the repository root:  python3 -B theory/applications/repo-pipeline-2026-12-09/code/pipeline_model.py
Standard library only; exact fractions. It also writes spec_C_w20_eps1-8.json and spec_C_w20_eps1-10.json (the solver input for a
content PR at the base inputs, w=20), which `python3 -B tools/design_solver.py <file>` solves directly.

One run is one pull request. Units: charge in US dollars of prepaid credit (plus an optional price
tau per minute of wall time, base 0); loss d = expected number of misses that reach Chad from this PR;
ruin = a false or overstated claim reaches main. Every input and its source is in INPUTS below and in
../NOTE.md section 2.
"""
from __future__ import annotations

import csv
import json
import os
import statistics
import sys
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import design_solver as ds  # noqa: E402

DATA = os.path.join(HERE, "..", "data")


def tsv(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f, delimiter="\t"))


# ------------------------------------------------------------------ measured inputs
misses = tsv("misses_2026-11-29_to_12-08.tsv")
prs = tsv("prs_351_366.tsv")
runs = tsv("review_runs.tsv")
pm = tsv("premerge_runs_2026-12-08.tsv")
gate_s = [int(r["gate_py_s"]) for r in tsv("gate_py_seconds_2026-12-05_to_09.tsv")]

n_pr = len(prs)
n_type = {t: sum(1 for p in prs if p["type"] == t) for t in "LTC"}
cheap_s = sorted(int(r["duration_s"]) for r in runs if r["model"] == "grok-4.7")
astra_s = sorted(int(r["duration_s"]) for r in runs if r["model"] == "gpt-6.2-astra")
pre_s = sorted(int(r["whole_run_s"]) for r in pm if r["log"].startswith("premerge"))
post_s = sorted(int(r["whole_run_s"]) for r in pm if r["log"].startswith("postmerge"))


def minutes(xs):
    return F(round(statistics.median(xs) / 60))


# O-class misses (omission or framing on main) from content PRs in #351-#366: CRITICAL-PATH-1 (#355), FRONT-PAGE-2 (#356)
o_window = [m for m in misses if m["defect_class"] == "O" and m["date"] >= "2026-12-05"]
# gate-rule failures at a PR head in #351-#366: MERGE-STALL-1 (#358)
w_window = [m for m in misses if m["defect_class"] == "W" and m["caught_by"] == "gate" and m["date"] >= "2026-12-05"]

INPUTS = {
    # type frequencies, measured: PRs #351-#366 (data/prs_351_366.tsv)
    "freq": {t: F(n_type[t], n_pr) for t in "LTC"},
    # charges in credit dollars
    "astra_usd": F(5),        # bracketed: $5.04 and $5.44 upper bounds, one run $0 (data/spend_solver_round_2026-12-08.md)
    "cheap_usd": F(0),        # bracketed: four grok-4.7 brackets with no credit change (same file)
    "tau": F(0),              # assumed: price per wall minute (Chad has priced credits, not minutes)
    # wall minutes, measured medians
    "cheap_min": minutes(cheap_s), "astra_min": minutes(astra_s),
    "light_min": F(1),        # gate.py median from premerge records, rounded up to one minute with the two fast lints
    "full_min": minutes(pre_s), "post_min": minutes(post_s),
    "fix_min": minutes(pre_s) + 15,   # one re-run of the full gate (measured) plus 15 minutes of redrafting (assumed)
    # defect rates per PR head
    "pW": F(len(w_window), n_pr),          # measured: 1 gate-rule failure in 16 PRs
    "pX": {"L": F(0), "T": F(1, n_pr + 2), "C": F(1, n_pr + 2)},   # no recorded full-gate-only failure in 16 PRs: 1/(n+2)
    "pE": F(1, n_pr),                      # measured: one environment failure on main (3f34c8b, test_lean, PR #365 body) in 16 merges
    "pO": {"L": F(0), "T": F(0), "C": F(len(o_window), n_type["C"])},   # measured: 2 of 11 content PRs
    "pF": {"L": (F(1), F(0), F(0)), "T": (F(1), F(0), F(0)),
           "C": (F(1, 2), F(1, 4), F(1, 4))},  # estimated: P(0,1,2 false claims); 2 of 3 reviewed 8 Dec content PRs blocked, both with several findings
    # per-claim detection, Laplace (k+1)/(n+2) on tiny samples
    "q_cheap": F(1, 2),   # grok-4.7 on a known false claim: 1 catch (#359 infeasibility), 1 miss (NOTE-ROWCOUNT-1)
    "q_astra": F(2, 3),   # astra on a known false claim: 1 catch (NOTE-ROWCOUNT-1), 0 recorded misses
}

CURRENT = {  # what was run in #351-#366 (data/prs_351_366.tsv)
    "L": {"gate": "full", "post": "inturn", "review": "none"},
    "T": {"gate": "full", "post": "inturn", "review": "none"},
    "C": {"gate": "full", "post": "inturn", "review": "cheap", "esc_pass": "astra", "esc_block": "astra"},
}


# ------------------------------------------------------------------ the tree
def binom(k, q):
    """P(c of k independent defects caught), c = 0..k."""
    from math import comb
    return [(F(comb(k, c)) * q**c * (1 - q)**(k - c), c) for c in range(k + 1)]


def type_tree(t, P):
    tau = P["tau"]
    cheap_c = P["cheap_usd"] + tau * P["cheap_min"]
    astra_c = P["astra_usd"] + tau * P["astra_min"]
    fix_c = tau * P["fix_min"]

    def end(g, p, W, X, E, k_left, O, charge):
        loss = F(0)
        ruin = 1 if k_left > 0 else 0
        loss += k_left                     # each false claim on main is a miss that reaches Chad
        loss += O                          # omission or framing: no stage in the menu reads for it
        # both gates catch W (rule checks are deterministic); only the full gate runs the code and check jobs
        x_left = X if g == "light" else 0
        on_main = x_left + E
        if p == "inturn":
            charge += fix_c * on_main      # caught on main in the same turn: a fix, no miss reaches Chad
        else:
            loss += on_main
        charge += fix_c * (W + (X if g == "full" else 0))   # caught before merge: one fix each
        return ds.leaf(charge, loss, ruin)

    def review_tree(g, p, W, X, E, k, O, base):
        pre = f"{t}|{g}|{p}"

        def after_astra(k0, charge):
            if k0 == 0:
                return end(g, p, W, X, E, 0, O, charge + astra_c)
            br = [(pr, end(g, p, W, X, E, k0 - c, O, charge + astra_c + (fix_c if c else 0))) for pr, c in binom(k0, P["q_astra"])]
            return ds.chance(br)

        def cheap_branch():
            br = []
            for pr, c in binom(k, P["q_cheap"]):
                res = "block" if c else "pass"
                ch = base + cheap_c + (fix_c if c else 0)
                br.append((pr, ds.decide(f"{pre}:after-cheap-{res}", {
                    "stop": end(g, p, W, X, E, k - c, O, ch),
                    "astra": after_astra(k - c, ch)})))
            return ds.chance(br)

        return ds.decide(f"{pre}:review", {
            "none": end(g, p, W, X, E, k, O, base),
            "astra": after_astra(k, base),
            "cheap": cheap_branch()})

    def hidden(g, p):
        base = tau * ((P["light_min"] if g == "light" else P["full_min"]) + (P["post_min"] if p == "inturn" else 0))
        pX, pO = P["pX"][t], P["pO"][t]
        f0, f1, f2 = P["pF"][t]
        out = []
        for (pw, W), (px, X), (pe, E), (pf, k), (po, O) in product(
                [(1 - P["pW"], 0), (P["pW"], 1)], [(1 - pX, 0), (pX, 1)], [(1 - P["pE"], 0), (P["pE"], 1)],
                [(f0, 0), (f1, 1), (f2, 2)], [(1 - pO, 0), (pO, 1)]):
            pr = pw * px * pe * pf * po
            if pr:
                out.append((pr, review_tree(g, p, W, X, E, k, O, base)))
        return ds.chance(out)

    return ds.decide(f"{t}:gate", {g: ds.decide(f"{t}|{g}:post", {p: hidden(g, p) for p in ("inturn", "skip")})
                                   for g in ("light", "full")})


def spec(t, P, w, eps, lottery=False):
    return {"stake": w, "cap": eps, "lottery": lottery, "tree": type_tree(t, P)}


def mix_spec(P, w, eps, lottery=False):
    return {"stake": w, "cap": eps, "lottery": lottery,
            "tree": ds.chance([(P["freq"][t], type_tree(t, P)) for t in "LTC" if P["freq"][t]])}


# ------------------------------------------------------------------ reading a policy
def summarize(t, pol):
    g = pol.get(f"{t}:gate"); p = pol.get(f"{t}|{g}:post")
    pre = f"{t}|{g}|{p}"
    r = pol.get(f"{pre}:review")
    s = {"gate": g, "post": p, "review": r}
    if r == "cheap":
        s["esc_pass"] = pol.get(f"{pre}:after-cheap-pass")
        s["esc_block"] = pol.get(f"{pre}:after-cheap-block")
    return s


def label(s):
    r = s["review"]
    if r == "cheap":
        e = (s["esc_pass"], s["esc_block"])
        r = {("astra", "astra"): "both", ("stop", "stop"): "cheap only",
             ("astra", "stop"): "cheap, astra if it passes", ("stop", "astra"): "cheap, astra if it blocks"}[e]
    return f"review={r}; gate={s['gate']}; post-merge={s['post']}"


def policy_of(t, s):
    pol = {}
    for g in ("light", "full"):
        pol[f"{t}:gate"] = s["gate"]
        for p in ("inturn", "skip"):
            pol[f"{t}|{g}:post"] = s["post"] if g == s["gate"] else "inturn"
            pre = f"{t}|{g}|{p}"
            pol[f"{pre}:review"] = s["review"] if (g, p) == (s["gate"], s["post"]) else "none"
            pol[f"{pre}:after-cheap-pass"] = s.get("esc_pass", "stop") if (g, p) == (s["gate"], s["post"]) else "stop"
            pol[f"{pre}:after-cheap-block"] = s.get("esc_block", "stop") if (g, p) == (s["gate"], s["post"]) else "stop"
    return pol


def all_designs(t):
    for g, p in product(("light", "full"), ("inturn", "skip")):
        yield {"gate": g, "post": p, "review": "none"}
        yield {"gate": g, "post": p, "review": "astra"}
        for a, b in product(("stop", "astra"), repeat=2):
            yield {"gate": g, "post": p, "review": "cheap", "esc_pass": a, "esc_block": b}


def ev(t, P, s):
    root = ds.normalize(type_tree(t, P))
    c, d, r = ds.evaluate(root, policy_of(t, s), 1)[:3]
    return c, d, r


def fmt(x):
    return str(x) if x.denominator < 10**6 else f"{float(x):.6f}"


# ------------------------------------------------------------------ main
def main():
    P = INPUTS
    print("== inputs (exact)")
    print(f"PRs #351-#366: {n_pr}; types L/T/C = {n_type['L']}/{n_type['T']}/{n_type['C']}")
    print(f"wall medians (min): cheap {P['cheap_min']} (n={len(cheap_s)}), astra {P['astra_min']} (n={len(astra_s)}), "
          f"full gate {P['full_min']} (n={len(pre_s)}), post-merge {P['post_min']} (n={len(post_s)}), gate.py median {statistics.median(gate_s)} s (n={len(gate_s)})")
    print(f"pW={P['pW']} pX(C)={P['pX']['C']} pE={P['pE']} pO(C)={P['pO']['C']} pF(C)={tuple(map(str, P['pF']['C']))} "
          f"q_cheap={P['q_cheap']} q_astra={P['q_astra']} astra=${P['astra_usd']} cheap=${P['cheap_usd']} tau={P['tau']}")
    stages = {}
    for m in misses:
        stages.setdefault(m["stage"], 0); stages[m["stage"]] += 1
    print("logged misses 29 Nov-8 Dec by stage:", dict(sorted(stages.items())),
          "| PR-stage reached main or Chad:", sum(1 for m in misses if m["stage"] == "pr" and m["reached"] != "none"),
          "| of those false claims (ruin type):", sum(1 for m in misses if m["stage"] == "pr" and m["reached"] != "none" and m["defect_class"] == "F"))

    # cross-check the solver against brute force over all 24 deterministic designs per type
    print("\n== check: solver rows equal brute-force evaluation of every design")
    for t in "LTC":
        sp = spec(t, P, 10, 1)
        out = ds.solve(sp)
        brute = {}
        for s in all_designs(t):
            c, d, r = ev(t, P, s)
            brute[(c, d, r)] = s
        bvecs = [v for v, _ in ds.prune([(v, ()) for v in brute])]
        svecs = sorted(tuple(v) for v, _ in out["rows"])
        assert sorted(bvecs) == svecs, (t, bvecs, svecs)
        print(f"{t}: {len(out['rows'])} nondominated rows from {out['n_infosets']} information sets; brute force agrees; "
              f"recall-breaking sets enumerated: {len(out['enumerated_infosets'])}")

    for name, eps in (("spec_C_w20_eps1-8.json", F(1, 8)), ("spec_C_w20_eps1-10.json", F(1, 10))):
        with open(os.path.join(HERE, name), "w") as f:
            json.dump(spec("C", P, 20, eps, True), f, default=str, indent=0)

    print("\n== every design, base inputs (charge $, loss misses/PR, ruin P/PR)")
    for t in "LTC":
        cur = CURRENT[t]
        c0, d0, r0 = ev(t, P, cur)
        print(f"{t} current [{label(cur)}]: c={fmt(c0)} d={fmt(d0)} r={fmt(r0)}")
        if t == "C":
            seen = set()
            for s in all_designs(t):
                if s["gate"] != "full" or s["post"] != "inturn":
                    continue
                c, d, r = ev(t, P, s)
                if (c, d, r) in seen:
                    continue
                seen.add((c, d, r))
                print(f"   [{label(s)}]: c={fmt(c)} d={fmt(d)} r={fmt(r)}")

    W = [0, 1, 2, 5, 10, 20, 30, 50, 100, 500]
    EPS = [F(1), F(1, 4), F(1, 8), F(1, 10), F(1, 20), F(1, 50), F(1, 100)]
    print("\n== content PR (C): best deterministic design by stake w ($ per miss reaching Chad) and cap eps (P false claim on main per PR)")
    print("   least achievable risk over the whole menu:", fmt(ds.solve(spec("C", P, 0, 1))["least_risk"][0]))
    for eps in EPS:
        line = []
        for w in W:
            out = ds.solve(spec("C", P, w, eps))
            if out.get("deterministic") is None:
                line.append(f"w={w}: INFEASIBLE")
                continue
            j, v, wit = out["deterministic"]
            s = summarize("C", dict(wit))
            short = {"none": "none", "astra": "astra"}.get(s["review"]) or \
                {("astra", "astra"): "both", ("stop", "stop"): "cheap", ("astra", "stop"): "cheap>astra|pass",
                 ("stop", "astra"): "cheap>astra|block"}[(s["esc_pass"], s["esc_block"])]
            line.append(f"w={w}: {short} J={fmt(j)}")
        print(f"eps={eps}: " + "; ".join(line))

    print("\n== content PR (C) with a free public lottery over designs (one coin per PR), w=20")
    for eps in [F(1, 4), F(1, 8), F(1, 10), F(1, 20)]:
        out = ds.solve(spec("C", P, 20, eps, True))
        if out["value"] is None:
            print(f"eps={eps}: INFEASIBLE, least risk {fmt(out['infeasible']['least_risk'])}")
            continue
        parts = [f"q={q} {label(summarize('C', dict(wit)))} r={fmt(v[2])}" for q, (v, wit) in out["mix"]]
        print(f"eps={eps}: V={fmt(out['value'])}, supporting price lambda={fmt(out['lambda'])}; " + " | ".join(parts))

    print("\n== log-row (L) and tooling (T) PRs: best design by w (no false-claim risk in the model, so eps does not bind)")
    for t in "LT":
        for tau in [F(0), F(1, 20), F(1, 4)]:
            P2 = dict(P, tau=tau)
            line = []
            for w in [0, 1, 5, 20, 100]:
                out = ds.solve(spec(t, P2, w, 1))
                j, v, wit = out["deterministic"]
                ties = [s for s in all_designs(t) if (lambda e: e[0] + w * e[1])(ev(t, P2, s)) == j]
                gates = sorted({(s["gate"], s["post"]) for s in ties if s["review"] == "none"})
                line.append(f"w={w}: J={fmt(j)} ties(review none)={gates}")
            print(f"{t} tau={tau}: " + "; ".join(line))

    print("\n== whole mix, one cap on a random PR (L, T, C at their window frequencies), w=20")
    for eps in [F(1, 4), F(1, 10), F(1, 20), F(1, 50), F(1, 100)]:
        out = ds.solve(mix_spec(P, 20, eps))
        if out.get("deterministic") is None:
            print(f"eps={eps}: INFEASIBLE, least risk {fmt(out['least_risk'][0])}")
            continue
        j, v, wit = out["deterministic"]
        print(f"eps={eps}: J={fmt(j)} r={fmt(v[2])}; C: {label(summarize('C', dict(wit)))}")

    print("\n== sensitivity (content PR): least achievable risk, and the stake at which astra first enters (eps slack)")
    def entry(P2):
        lr = ds.solve(spec("C", P2, 0, 1))["least_risk"][0]
        wstar = None
        for w in range(0, 501):
            j, v, wit = ds.solve(spec("C", P2, w, 1))["deterministic"]
            s = summarize("C", dict(wit))
            if s["review"] == "astra" or s.get("esc_pass") == "astra" or s.get("esc_block") == "astra":
                wstar = (w, label(s)); break
        return lr, wstar
    cases = [("base", {})]
    for q in [F(1, 4), F(3, 4)]:
        cases.append((f"q_cheap={q}", {"q_cheap": q}))
    for q in [F(1, 2), F(9, 10)]:
        cases.append((f"q_astra={q}", {"q_astra": q}))
    cases += [("pF=(3/4,1/8,1/8)", {"pF": dict(P["pF"], C=(F(3, 4), F(1, 8), F(1, 8)))}),
              ("pF=(1/4,3/8,3/8)", {"pF": dict(P["pF"], C=(F(1, 4), F(3, 8), F(3, 8)))}),
              ("astra=$11/2", {"astra_usd": F(11, 2)}), ("astra=$0", {"astra_usd": F(0)}),
              ("cheap=$1", {"cheap_usd": F(1)}), ("tau=1/20 $/min", {"tau": F(1, 20)}), ("tau=1/4 $/min", {"tau": F(1, 4)})]
    for name, ch in cases:
        lr, wstar = entry(dict(P, **ch))
        print(f"{name}: least risk {fmt(lr)}; astra enters at w={wstar[0] if wstar else '>500'}"
              + (f" as [{wstar[1]}]" if wstar else ""))

    print("\n== calibration: the current content-PR design against the 11 content PRs #351-#363")
    r = ev("C", P, CURRENT["C"])[2]
    print(f"model P(no false claim reaches main in 11 PRs) = (1 - {r})^11 = {float((1 - r)**11):.3f}; "
          "logged false claims on main from these PRs so far: 0 (data/misses_2026-11-29_to_12-08.tsv)")

    print("\n== what per-claim detection would meet eps=1/100 on a content PR with both reviews (q_cheap=q_astra=q)")
    for q in [F(3, 4), F(9, 10), F(19, 20), F(99, 100)]:
        r = ev("C", dict(P, q_cheap=q, q_astra=q), CURRENT["C"])[2]
        print(f"q={q}: r={fmt(r)} {'meets' if r <= F(1, 100) else 'misses'} 1/100")


if __name__ == "__main__":
    main()
