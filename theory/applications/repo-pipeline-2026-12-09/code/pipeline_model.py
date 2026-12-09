#!/usr/bin/env python3
"""The repository's own build-and-review pipeline written as a finite design problem for
tools/design_solver.py (Theorem D, CORE.md:27), carried out exactly, compared with the documented practice,
and swept over the stake w, the cap eps and the estimated inputs.

Run from the repository root:  python3 -B theory/applications/repo-pipeline-2026-12-09/code/pipeline_model.py
Standard library only; exact fractions. It also writes spec_C_w20_eps1-8.json and spec_C_w20_eps1-10.json
(the solver input for a content PR at the base inputs, w=20, legal menu), which
`python3 -B tools/design_solver.py <file>` solves directly.

One run is one pull request. Units: charge in US dollars of prepaid credit (plus an optional price tau per
minute of wall time, base 0); loss d = expected number of misses from this PR that reach Chad (a defined
proxy); ruin = a false or overstated claim reaches main. Inputs and sources: INPUTS below and ../NOTE.md section 2.
"""
from __future__ import annotations

import csv
import json
import os
import statistics
import sys
from fractions import Fraction as F
from itertools import product
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import design_solver as ds  # noqa: E402

DATA = os.path.join(HERE, "..", "data")


def tsv(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f, delimiter="\t"))


# ------------------------------------------------------------------ measured inputs
misses = {m["id"]: m for m in tsv("misses_2026-11-29_to_12-08.tsv")}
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

# observations named by id, each tied to a PR in #351-#366 by the FAILURES row text
W_IDS = ["MERGE-STALL-1"]                      # gate-rule failure at the head of #358
O_IDS = ["CRITICAL-PATH-1", "FRONT-PAGE-2"]    # omission or framing on main from #355 and #356
for i in W_IDS + O_IDS:
    assert i in misses
assert all(misses[i]["defect_class"] == "O" for i in O_IDS) and misses[W_IDS[0]]["caught_by"] == "gate"


def minutes(xs):
    return F(round(statistics.median(xs) / 60))


INPUTS = {
    "freq": {t: F(n_type[t], n_pr) for t in "LTC"},                 # measured shares of #351-#366
    "astra_usd": F(5),       # assumed tariff inside the bracketed range: upper bounds $5.04, $5.44, $2.06; one run $0
    "cheap_usd": F(0),       # bracketed: three grok-4.7 intervals with no credit change (draws on the weekly allowance)
    "tau": F(0),             # assumed: price per wall minute (Chad has priced credits, not minutes)
    "cheap_min": minutes(cheap_s), "astra_min": minutes(astra_s),   # medians of completed runs
    "light_min": F(1),       # estimated: gate.py median 45 s plus two fast lints
    "full_min": minutes(pre_s), "post_min": minutes(post_s),
    "fix_min": minutes(pre_s) + 15,   # one full re-gate (measured median) plus 15 minutes of redrafting (assumed)
    "pW": F(len(W_IDS), n_pr),                                       # observed frequency, 1 in 16
    "pX": {"L": F(0), "T": F(1, n_type["T"] + n_type["C"] + 2), "C": F(1, n_type["T"] + n_type["C"] + 2)},  # 0 observed in 13: 1/(n+2)
    "pE": F(1, n_pr),                                                # observed frequency, 1 in 16 merges
    "pO": {"L": F(0), "T": F(0), "C": F(len(O_IDS), n_type["C"])},   # observed frequency, 2 in 12
    "pF": {"L": (F(1),), "T": (F(1),), "C": (F(1, 2), F(1, 4), F(1, 4))},  # estimated P(0, 1, 2 false claims)
    "q_cheap": F(1, 2),      # rule of succession on 1 catch, 1 miss
    "q_astra": F(2, 3),      # rule of succession on 1 catch, 0 recorded misses
}

LEGAL = {"gate": ("full",), "post": ("inturn",)}            # process/PROCESS.md section 4; tools/merge.sh
EXTENDED = {"gate": ("light", "full"), "post": ("inturn", "skip")}

CURRENT = {  # documented practice (data/prs_351_366.tsv); C is the 8 Dec practice on #359 and #363 (#360 had no astra review)
    "L": {"gate": "full", "post": "inturn", "review": "none"},
    "T": {"gate": "full", "post": "inturn", "review": "none"},
    "C": {"gate": "full", "post": "inturn", "review": "cheap", "esc": ("astra", "astra", "astra")},
}


# ------------------------------------------------------------------ the tree
def binom(k, q):
    return [(F(comb(k, c)) * q**c * (1 - q)**(k - c), c) for c in range(k + 1)]


def type_tree(t, P, menu=EXTENDED):
    tau = P["tau"]
    cheap_c = P["cheap_usd"] + tau * P["cheap_min"]
    astra_c = P["astra_usd"] + tau * P["astra_min"]
    fix_c = tau * P["fix_min"]
    K = len(P["pF"][t]) - 1

    def end(g, p, W, X, E, k_left, O, charge):
        ruin = 1 if k_left > 0 else 0
        loss = F(k_left) + O               # each false claim left on main, and each omission, is one miss reaching Chad
        x_left = X if g == "light" else 0  # both gates catch W; only the full gate runs the code and check jobs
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
            return ds.chance([(pr, end(g, p, W, X, E, k0 - c, O, charge + astra_c + (fix_c if c else 0)))
                              for pr, c in binom(k0, P["q_astra"])])

        def cheap_branch():
            br = []
            for pr, c in binom(k, P["q_cheap"]):   # the cheap review reports how many findings it blocks on
                ch = base + cheap_c + (fix_c if c else 0)
                br.append((pr, ds.decide(f"{pre}:after-cheap-{c}", {
                    "stop": end(g, p, W, X, E, k - c, O, ch),
                    "astra": after_astra(k - c, ch)})))
            return ds.chance(br)

        acts = {"none": end(g, p, W, X, E, k, O, base), "astra": after_astra(k, base)}
        acts["cheap"] = cheap_branch()
        return ds.decide(f"{pre}:review", acts)

    def hidden(g, p):
        base = tau * ((P["light_min"] if g == "light" else P["full_min"]) + (P["post_min"] if p == "inturn" else 0))
        pX, pO = P["pX"][t], P["pO"][t]
        out = []
        for (pw, W), (px, X), (pe, E), (pf, k), (po, O) in product(
                [(1 - P["pW"], 0), (P["pW"], 1)], [(1 - pX, 0), (pX, 1)], [(1 - P["pE"], 0), (P["pE"], 1)],
                [(pf, k) for k, pf in enumerate(P["pF"][t])], [(1 - pO, 0), (pO, 1)]):
            pr = pw * px * pe * pf * po
            if pr:
                out.append((pr, review_tree(g, p, W, X, E, k, O, base)))
        return ds.chance(out)

    del K
    return ds.decide(f"{t}:gate", {g: ds.decide(f"{t}|{g}:post", {p: hidden(g, p) for p in menu["post"]})
                                   for g in menu["gate"]})


def spec(t, P, w, eps, lottery=False, menu=EXTENDED):
    return {"stake": w, "cap": eps, "lottery": lottery, "tree": type_tree(t, P, menu)}


def mix_spec(P, w, eps, menu=EXTENDED):
    return {"stake": w, "cap": eps, "lottery": False,
            "tree": ds.chance([(P["freq"][t], type_tree(t, P, menu)) for t in "LTC" if P["freq"][t]])}


# ------------------------------------------------------------------ designs
def all_designs(t, P, menu=EXTENDED):
    K = len(P["pF"][t]) - 1
    for g, p in product(menu["gate"], menu["post"]):
        yield {"gate": g, "post": p, "review": "none"}
        yield {"gate": g, "post": p, "review": "astra"}
        for esc in product(("stop", "astra"), repeat=K + 1):
            yield {"gate": g, "post": p, "review": "cheap", "esc": esc}


def policy_of(t, s, P, menu=EXTENDED):
    K = len(P["pF"][t]) - 1
    pol = {f"{t}:gate": s["gate"]}
    for g in menu["gate"]:
        pol[f"{t}|{g}:post"] = s["post"] if g == s["gate"] else menu["post"][0]
        for p in menu["post"]:
            on = (g, p) == (s["gate"], s["post"])
            pre = f"{t}|{g}|{p}"
            pol[f"{pre}:review"] = s["review"] if on else "none"
            for c in range(K + 1):
                pol[f"{pre}:after-cheap-{c}"] = (s.get("esc") or ("stop",) * (K + 1))[c] if on else "stop"
    return pol


def summarize(t, pol, P):
    K = len(P["pF"][t]) - 1
    g = pol[f"{t}:gate"]; p = pol[f"{t}|{g}:post"]; pre = f"{t}|{g}|{p}"
    s = {"gate": g, "post": p, "review": pol[f"{pre}:review"]}
    if s["review"] == "cheap":
        s["esc"] = tuple(pol.get(f"{pre}:after-cheap-{c}", "stop") for c in range(K + 1))
    return s


def rlabel(s):
    if s["review"] != "cheap":
        return s["review"] + (" only" if s["review"] == "astra" else "")
    on = [c for c, a in enumerate(s["esc"]) if a == "astra"]
    if not on:
        return "cheap only"
    if len(on) == len(s["esc"]):
        return "both"
    return "cheap, astra after " + "/".join(str(c) for c in on) + " findings"


def label(s):
    return f"review={rlabel(s)}; gate={s['gate']}; post-merge={s['post']}"


def ev(t, P, s, menu=EXTENDED):
    root = ds.normalize(type_tree(t, P, menu))
    return tuple(ds.evaluate(root, policy_of(t, s, P, menu), 1)[:3])


def fmt(x):
    return str(x) if x.denominator < 10**6 else f"{float(x):.6f}"


def rows_by_review(t, P, menu):
    """Every distinct (c, d, r) with the designs that attain it."""
    out = {}
    for s in all_designs(t, P, menu):
        out.setdefault(ev(t, P, s, menu), []).append(s)
    return out


def optimum(rows, w, eps):
    feas = [(v[0] + w * v[1], v) for v in rows if v[2] <= eps]
    if not feas:
        return None, []
    j = min(x[0] for x in feas)
    return j, [v for jj, v in feas if jj == j]


def astra_entry(t, P, menu, eps=F(1)):
    """Smallest stake w >= 0 at which a design that ever calls astra attains the optimum (ties count)."""
    rows = rows_by_review(t, P, menu)
    uses = {v: any(s["review"] == "astra" or "astra" in (s.get("esc") or ()) for s in ss) for v, ss in rows.items()}
    feas = [v for v in rows if v[2] <= eps]
    cands = {F(0)}
    for a, b in product(feas, feas):
        if a[1] != b[1]:
            x = (b[0] - a[0]) / (a[1] - b[1])
            if x >= 0:
                cands.add(x)
    for w in sorted(cands) + [F(10**6)]:
        j, best = optimum(feas, w, eps)
        if any(uses[v] for v in best):
            return w, sorted({rlabel(s) for v in best for s in rows[v]
                              if s["review"] == "astra" or "astra" in (s.get("esc") or ())})
    return None, []


# ------------------------------------------------------------------ main
def main():
    P = INPUTS
    print("== inputs (exact)")
    print(f"PRs #351-#366: {n_pr}; types L/T/C = {n_type['L']}/{n_type['T']}/{n_type['C']}")
    print(f"wall medians (min): cheap {P['cheap_min']} (n={len(cheap_s)}), astra {P['astra_min']} (n={len(astra_s)}), "
          f"full gate {P['full_min']} (n={len(pre_s)}), post-merge {P['post_min']} (n={len(post_s)}), gate.py median {statistics.median(gate_s)} s (n={len(gate_s)})")
    print(f"pW={P['pW']} pX(T,C)={P['pX']['C']} pE={P['pE']} pO(C)={P['pO']['C']} pF(C)={tuple(map(str, P['pF']['C']))} "
          f"q_cheap={P['q_cheap']} q_astra={P['q_astra']} astra=${P['astra_usd']} cheap=${P['cheap_usd']} tau={P['tau']}")
    st = {}
    for m in misses.values():
        st[m["stage"]] = st.get(m["stage"], 0) + 1
    reached = [m for m in misses.values() if m["stage"] == "pr" and m["reached"] != "none"]
    print("logged misses 29 Nov-8 Dec by stage:", dict(sorted(st.items())), "| PR-stage reached main, public or Chad:", len(reached),
          "| F-coded among those:", sum(1 for m in reached if m["defect_class"] == "F"))

    print("\n== check: solver rows equal brute-force evaluation of every design (extended and legal menus)")
    for menu_name, menu in (("extended", EXTENDED), ("legal", LEGAL)):
        for t in "LTC":
            out = ds.solve(spec(t, P, 10, 1, menu=menu))
            brute = list(rows_by_review(t, P, menu))
            bvecs = sorted(v for v, _ in ds.prune([(v, ()) for v in brute]))
            assert bvecs == sorted(tuple(v) for v, _ in out["rows"]), (menu_name, t)
            print(f"{menu_name} {t}: {len(list(all_designs(t, P, menu)))} designs, {len(out['rows'])} nondominated rows, "
                  f"{out['n_infosets']} information sets, recall-breaking sets enumerated: {len(out['enumerated_infosets'])}; brute force agrees")

    for name, eps in (("spec_C_w20_eps1-8.json", F(1, 8)), ("spec_C_w20_eps1-10.json", F(1, 10))):
        with open(os.path.join(HERE, name), "w") as f:
            json.dump(spec("C", P, 20, eps, True, LEGAL), f, default=str, indent=0)

    print("\n== content PR (C), legal menu: every distinct review design (c $, d misses/PR, r P/PR)")
    rowsC = rows_by_review("C", P, LEGAL)
    nd = {v for v, _ in ds.prune([(v, ()) for v in rowsC])}
    for v, ss in sorted(rowsC.items(), key=lambda x: (x[0][2], x[0][0])):
        print(f"   c={fmt(v[0])} d={fmt(v[1])} r={fmt(v[2])} {'nondominated' if v in nd else 'dominated   '} "
              + " | ".join(sorted({rlabel(s) for s in ss})))
    cur = ev("C", P, CURRENT["C"], LEGAL)
    print(f"current (documented 8 Dec practice, both): c={fmt(cur[0])} d={fmt(cur[1])} r={fmt(cur[2])}")

    print("\n== content PR (C), legal menu: optimal review by cap interval and stake (exact break-evens)")
    ndl = sorted(nd, key=lambda v: v[2])
    caps = sorted({v[2] for v in ndl}) + [F(1)]
    for lo, hi in zip(caps, caps[1:]):
        feas = [v for v in ndl if v[2] <= lo]
        ws = {F(0)}
        for a, b in product(feas, feas):
            if a[1] != b[1]:
                x = (b[0] - a[0]) / (a[1] - b[1])
                if x > 0:
                    ws.add(x)
        ws = sorted(ws)
        seq, prev = [], None
        for i, w in enumerate(ws):
            probe = (w + ws[i + 1]) / 2 if i + 1 < len(ws) else w + 1
            j, best = optimum(feas, probe, lo)
            names = " = ".join(sorted({rlabel(s) for v in best for s in rowsC[v]}))
            if names != prev:
                seq.append(f"{names} from w={fmt(w)}")
                prev = names
        print(f"eps in [{lo}, {hi}" + ("]" if hi == 1 else ")") + ": " + "; ".join(seq))
    print(f"eps < {caps[0]}: INFEASIBLE (least achievable risk {caps[0]}, also with a lottery)")

    print("\n== solver spot checks (legal menu, deterministic): C at (w, eps)")
    for w, eps in [(10, F(21, 100)), (10, F(1, 4)), (20, F(1, 8)), (30, F(1)), (5, F(1))]:
        out = ds.solve(spec("C", P, w, eps, menu=LEGAL))
        d = out.get("deterministic")
        print(f"w={w} eps={eps}: " + (f"J={fmt(d[0])} [{label(summarize('C', dict(d[2]), P))}]" if d else
                                       f"INFEASIBLE, least risk {out['least_risk'][0]}"))

    print("\n== content PR (C), legal menu, free public lottery over designs (one coin per PR), w=20")
    for eps in [F(1, 4), F(1, 8), F(1, 10)]:
        out = ds.solve(spec("C", P, 20, eps, True, LEGAL))
        if out["value"] is None:
            print(f"eps={eps}: INFEASIBLE, least risk {fmt(out['infeasible']['least_risk'])}")
            continue
        det = out["deterministic"][0] if out.get("deterministic") else None
        parts = [f"q={q} [{rlabel(summarize('C', dict(wit), P))}] r={fmt(v[2])}" for q, (v, wit) in out["mix"]]
        print(f"eps={eps}: V={fmt(out['value'])} (best deterministic {fmt(det) if det is not None else 'none'}), "
              f"supporting price lambda={fmt(out['lambda'])}; " + " | ".join(parts))

    print("\n== L and T PRs: legal menu optimum, and the extended menu (rule changes) by tau")
    for t in "LT":
        v = ev(t, P, CURRENT[t], LEGAL)
        print(f"{t} legal: current [no review] attains (c,d,r)=({fmt(v[0])},{fmt(v[1])},{fmt(v[2])}) at tau=0, the least possible value")
        for tau in [F(0), F(1, 20), F(1, 4)]:
            P2 = dict(P, tau=tau)
            rows = rows_by_review(t, P2, EXTENDED)
            line = []
            for w in [0, 1, 5, 20, 100]:
                j, best = optimum(list(rows), w, F(1))
                gp = sorted({(s["gate"], s["post"]) for v in best for s in rows[v] if s["review"] == "none"})
                line.append(f"w={w}: J={fmt(j)} no-review designs at the optimum={gp}")
            print(f"{t} extended tau={tau}: " + "; ".join(line))

    print("\n== whole mix, one cap on a random PR (types at their shares), legal menu, w=20")
    for eps in [F(1, 4), F(1, 10), F(1, 20)]:
        out = ds.solve(mix_spec(P, 20, eps, LEGAL))
        d = out.get("deterministic")
        print(f"eps={eps}: " + (f"J={fmt(d[0])} r={fmt(d[1][2])}; C [{rlabel(summarize('C', dict(d[2]), P))}]" if d else
                                 f"INFEASIBLE, least risk {fmt(out['least_risk'][0])}"))

    print("\n== sensitivity, one input at a time (C, legal menu, cap slack): least risk; first stake where astra attains the optimum (ties count)")
    cases = [("base", {})]
    cases += [(f"q_cheap={q}", {"q_cheap": q}) for q in (F(1, 4), F(3, 4))]
    cases += [(f"q_astra={q}", {"q_astra": q}) for q in (F(1, 2), F(9, 10))]
    cases += [("pF=(3/4,1/8,1/8)", {"pF": dict(P["pF"], C=(F(3, 4), F(1, 8), F(1, 8)))}),
              ("pF=(1/4,3/8,3/8)", {"pF": dict(P["pF"], C=(F(1, 4), F(3, 8), F(3, 8)))}),
              ("pF=(1/2,1/4,1/8,1/8) ceiling 3", {"pF": dict(P["pF"], C=(F(1, 2), F(1, 4), F(1, 8), F(1, 8)))}),
              ("astra=$0", {"astra_usd": F(0)}), ("astra=$2", {"astra_usd": F(2)}), ("astra=$11/2", {"astra_usd": F(11, 2)}),
              ("cheap=$1", {"cheap_usd": F(1)}), ("tau=1/20 $/min", {"tau": F(1, 20)}), ("tau=1/4 $/min", {"tau": F(1, 4)})]
    for name, ch in cases:
        P2 = dict(P, **ch)
        lr = ds.solve(spec("C", P2, 0, 1, menu=LEGAL))["least_risk"][0]
        w, labs = astra_entry("C", P2, LEGAL)
        print(f"{name}: least risk {fmt(lr)}; astra at the optimum from w={fmt(w) if w is not None else 'never'} as {labs}")

    P3 = dict(P, pF=dict(P["pF"], C=(F(1, 2), F(1, 4), F(1, 8), F(1, 8))))
    for w in (20, 100):
        j, best = optimum(list(rows_by_review("C", P3, LEGAL)), w, F(1))
        print(f"ceiling 3, w={w}, eps slack: optimum " + " = ".join(sorted({rlabel(s) for v in best for s in rows_by_review('C', P3, LEGAL)[v]})) + f" J={fmt(j)}")

    print("\n== joint sweep (C, legal menu): pF x q_cheap x q_astra, 27 corners")
    met = []
    lrs = []
    for pf, qc, qa in product([(F(3, 4), F(1, 8), F(1, 8)), (F(1, 2), F(1, 4), F(1, 4)), (F(1, 4), F(3, 8), F(3, 8))],
                              [F(1, 4), F(1, 2), F(3, 4)], [F(1, 2), F(2, 3), F(9, 10)]):
        P2 = dict(P, pF=dict(P["pF"], C=pf), q_cheap=qc, q_astra=qa)
        lr = ds.solve(spec("C", P2, 0, 1, menu=LEGAL))["least_risk"][0]
        lrs.append(lr)
        if lr <= F(1, 100):
            met.append((tuple(map(str, pf)), str(qc), str(qa), fmt(lr)))
    print(f"least achievable risk ranges from {fmt(min(lrs))} to {fmt(max(lrs))}; corners meeting 1/100: {met}")

    print("\n== per-claim catch rates that meet eps=1/100 with both reviews, base pF")
    lo, hi = 0.5, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        q = F(mid).limit_denominator(10**9)
        r = ev("C", dict(P, q_cheap=q, q_astra=q), CURRENT["C"], LEGAL)[2]
        lo, hi = (lo, mid) if r <= F(1, 100) else (mid, hi)
    print(f"equal rates: threshold about {hi:.4f}")
    for qc, qa in [(F(1, 2), F(49, 50)), (F(3, 4), F(9, 10)), (F(9, 10), F(9, 10))]:
        r = ev("C", dict(P, q_cheap=qc, q_astra=qa), CURRENT["C"], LEGAL)[2]
        print(f"q_cheap={qc} q_astra={qa}: r={fmt(r)} {'meets' if r <= F(1, 100) else 'misses'} 1/100")

    print("\n== record check, not a calibration: F-coded misses on main dated 5-8 Dec in the ledger reading:",
          sum(1 for m in misses.values() if m["defect_class"] == "F" and m["reached"] != "none" and m["date"] >= "2026-12-05"))


if __name__ == "__main__":
    main()
