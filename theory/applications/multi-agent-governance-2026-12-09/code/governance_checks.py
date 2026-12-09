#!/usr/bin/env python3
"""Checks for theory/applications/multi-agent-governance-2026-12-09 (exact rationals unless marked).
Run from the repository root:  python3 -B theory/applications/multi-agent-governance-2026-12-09/code/governance_checks.py
"""
import math
import os
import sys
from fractions import Fraction as F

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *([".."] * 4)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from obedient_lp import solve, brute_force, game, check  # noqa: E402
from design_solver import _hull_single_cap  # noqa: E402

def show(name, val):
    print(f"{name}: {val}")

def agree(spec, label, brute=True):
    """solve(); and, when brute is set, the same value by vertex enumeration (small programs only)."""
    s = solve(spec)
    if not brute:
        return s
    b = brute_force(spec)
    v = None if s.get("infeasible") else s["value"]
    assert v == b, (label, v, b)
    return s

# ---------------------------------------------------------------- 1. textbook checks of the program
# Chicken (Aumann 1974): payoffs (C,C)=(6,6), (C,D)=(2,7), (D,C)=(7,2), (D,D)=(0,0); costs are minus payoffs.
U = {("C", "C"): (6, 6), ("C", "D"): (2, 7), ("D", "C"): (7, 2), ("D", "D"): (0, 0)}
chick = game(["1", "2"], {"1": ["C", "D"], "2": ["C", "D"]},
             J=lambda a: -sum(U[(a["1"], a["2"])]),
             K=lambda a: {"1": -U[(a["1"], a["2"])][0], "2": -U[(a["1"], a["2"])][1]},
             strategic=["1", "2"])
s = agree(chick, "chicken")
show("1a chicken: best correlated design, welfare", -s["value"])
assert s["value"] == F(-21, 2)
team = agree(dict(chick, strategic=[]), "chicken-team")
show("1b chicken: followers only (team optimum)", -team["value"])
assert team["value"] == -12

# Matching pennies: unique correlated equilibrium is uniform; caps of different kinds (Astra run 1, Q1)
MP = {("0", "0"): (1, -1), ("0", "1"): (-1, 1), ("1", "0"): (-1, 1), ("1", "1"): (1, -1)}
mp = game(["R", "C"], {"R": ["0", "1"], "C": ["0", "1"]}, J=lambda a: 0,
          K=lambda a: {"R": -MP[(a["R"], a["C"])][0], "C": -MP[(a["R"], a["C"])][1]},
          r=lambda a: 1 if (a["R"], a["C"]) == ("0", "0") else 0, strategic=["R", "C"], cap=F(1, 4))
mpJ = dict(mp); mpJ["profiles"] = [dict(q, J=q["r"]) for q in mp["profiles"]]   # minimize risk: unique CE
s = agree(dict(mpJ, cap=None), "mp-minrisk")
show("1c matching pennies: least ex ante risk over correlated designs", s["value"])
assert s["value"] == F(1, 4) and all(p == F(1, 4) for p in s["x"].values())
for kind in ("ex_ante", "interim", "per_branch"):
    out = solve(dict(mp, cap_kind=kind))
    show(f"1d matching pennies, cap 1/4 as {kind}", "infeasible" if out.get("infeasible") else "feasible")
    assert out.get("infeasible", False) == (kind != "ex_ante")
    assert (brute_force(dict(mp, cap_kind=kind)) is None) == (kind != "ex_ante")

# Followers only: the program equals the solver's public-lottery program (CORE.md:29) on the same rows
rows = [(F(0), F(5)), (F(1, 2), F(2)), (F(1), F(0)), (F(1, 4), F(4))]
fol = {"players": ["d"], "actions": {"d": ["u0", "u1", "u2", "u3"]}, "cap": F(1, 3),
       "profiles": [{"a": {"d": f"u{k}"}, "J": j, "r": r, "K": {"d": j}} for k, (r, j) in enumerate(rows)]}
s = agree(fol, "followers")
hull = _hull_single_cap([(r, j, k) for k, (r, j) in enumerate(rows)], F(1, 3))
show("1e followers only vs the solver's lottery program", (s["value"], hull[0]))
assert s["value"] == hull[0]

# ---------------------------------------------------------------- 2. the commons as a game (fluid service)
SKIP2 = os.environ.get("GOV_SKIP_COMMONS") == "1"
def commons(N, m, R, k, a, v, quota=None, price=F(0), strategic=True):
    """N agents; each has m merges (value a each) and R reviews; a live read upgrades a review by v=b/5.
    Pool B = N(m+k). Action: number of live reads l in 0..R (merges always requested). If demand D > B
    every call is served w.p. B/D (MODEL CHOICE: uniform service; the world serves first come). A served
    call is billed `price` (the deviator's billing; same units as a, v)."""
    B = N * (m + k)
    acts = [str(l) for l in range(R + 1)]
    pl = [f"A{i}" for i in range(N)]
    def vals(d):
        ls = [int(d[p]) for p in pl]
        D = N * m + sum(ls)
        phi = min(F(1), F(B, D))
        return {p: phi * (m * a + int(d[p]) * v) - price * phi * (m + int(d[p])) for p in pl}
    spec = game(pl, {p: acts for p in pl}, J=lambda d: -sum(vals(d).values()) - price * 0,
                K=lambda d: {p: -x for p, x in vals(d).items()}, strategic=pl if strategic else [])
    # the designer's cost counts values only; transfers are internal (Astra run 1, Q2)
    for q in spec["profiles"]:
        ls = [int(q["a"][p]) for p in pl]; D = N * m + sum(ls); phi = min(F(1), F(B, D))
        q["J"] = -sum(phi * (m * a + l * v) for l in ls)
    if quota is not None:
        spec["menus"] = {p: [str(l) for l in range(min(R, quota) + 1)] for p in pl}
    return spec

# vertex enumeration on the two-agent instance, simplex only on the three-agent one
for a in [] if SKIP2 else (F(1), F(3), F(4)):
    for kw in ({}, {"quota": 1}, {"price": F(1)}):
        agree(commons(2, 1, 2, 1, a, F(1), **kw), f"N=2 a={a} {kw}")
show("2-pre two-agent commons: simplex = vertex enumeration on 9 cases", True)
N, m, R, k, v = 3, 1, 2, 1, F(1)
thr = F(N * (m + k) - k, m) * v
show("2a small commons (N=3, m=1, R=2, pool 6): obedience threshold a* = (N(m+k)-k)/m * v", thr)
for a in [] if SKIP2 else (F(2), F(4), F(5), F(6), F(10)):
    team = solve(commons(N, m, R, k, a, v, strategic=False))
    ce = agree(commons(N, m, R, k, a, v), f"commons a={a}", brute=False)
    plan = tuple(str(k) for _ in range(N))
    obedient_team = ce["value"] == team["value"]
    show(f"   a={a}: team optimum {-team['value']}, best obedient design {-ce['value']}, gap {ce['value'] - team['value']}",
         "team optimum obedient" if obedient_team else "team optimum NOT obedient")
    assert obedient_team == (a >= thr)
    q = agree(commons(N, m, R, k, a, v, quota=k), f"quota a={a}", brute=False)
    assert q["value"] == team["value"]
    p = agree(commons(N, m, R, k, a, v, price=v), f"price a={a}", brute=False)
    assert p["value"] == team["value"]
show("2b quota of m+k calls each: best obedient design = team optimum at every a tested", True)
show("2c price per served call at the shadow price v = b/5: best obedient design = team optimum at every a tested", True)
# a price far below v does not restore it when a < a*
if not SKIP2:
    low = solve(commons(N, m, R, k, F(2), v, price=v / 10))
    team = solve(commons(N, m, R, k, F(2), v, strategic=False))
    show("2d price v/10 at a=2: gap remains", low["value"] - team["value"])
    assert low["value"] > team["value"]

def fluid_threshold(N, m=2, k=2):
    return F(N * (m + k) - k, m)
for n in (50, 1000, 5000):
    show(f"2e their commons scaled (m=2 merges, k=2 live reads per agent): obedience needs a/v >= ", (n, fluid_threshold(n)))
assert fluid_threshold(50) == 99

# ---------------------------------------------------------------- 3. the many-parties results inside the program
# CT31 / CA1c (CORE.md:78): J = C + W L, K_i = s_i C + w_i L; aligned s_i = w_i/W gives K_i = (w_i/W) J.
LOSS = [F(1), F(1, 2), F(1, 5)]
def shared(shares, stakes, risk=None, cap=None, ruin_price=F(0)):
    pl = ["P", "Q"]; W = sum(stakes.values())
    nh = lambda d: sum(d[p] == "hi" for p in pl)
    C = lambda d: 2 * nh(d)
    r = (lambda d: risk[nh(d)]) if risk else (lambda d: 0)
    return game(pl, {p: ["lo", "hi"] for p in pl}, J=lambda d: C(d) + W * LOSS[nh(d)],
                K=lambda d: {p: shares[p] * (C(d) + ruin_price * r(d)) + stakes[p] * LOSS[nh(d)] for p in pl},
                r=r, strategic=pl, cap=cap)
stakes = {"P": F(2), "Q": F(8)}; Wt = F(10)
al = {p: stakes[p] / Wt for p in stakes}
ce, team = agree(shared(al, stakes), "aligned"), solve(dict(shared(al, stakes), strategic=[]))
show("3a CT31/CA1c: aligned shares, gap (best obedient - team optimum)", ce["value"] - team["value"])
assert ce["value"] == team["value"]
ce2 = agree(shared({"P": F(1, 2), "Q": F(1, 2)}, stakes), "equal")
show("3b equal shares, unequal stakes: gap", ce2["value"] - team["value"])
assert ce2["value"] > team["value"]
# With a ruin cap: the capped team optimum is a lottery supported on minimizers of J + lam r
# (Theorem P-eps, CORE.md:124-128). Shares of J alone vs shares of J + lam r (the priced ruin term,
# SWARM_RULE.md:15).
risk = [F(0), F(0), F(1)]
for eps in (F(1, 2),):
    base = shared(al, stakes, risk=risk, cap=eps)
    tc = solve(dict(base, strategic=[]))
    pts = [(q["r"], q["J"], n) for n, q in enumerate(base["profiles"])]
    lam = _hull_single_cap(pts, eps)[2]
    c_plain = agree(base, "capped plain")
    c_priced = agree(shared(al, stakes, risk=risk, cap=eps, ruin_price=lam * Wt / Wt), "capped priced")
    # ruin_price enters each part as s_i * lam * r, i.e. the stake share of the priced ruin term
    show(f"3c ruin cap {eps}: supporting price lambda", lam)
    show("   capped team optimum", tc["value"])
    show("   shares of J only: best obedient design meeting the cap",
         "none (no obedient distribution meets the cap)" if c_plain.get("infeasible") else c_plain["value"] - tc["value"])
    show("   gap with shares of J + lambda r", c_priced["value"] - tc["value"])
    assert c_priced["value"] == tc["value"]

# Swarm stay condition (CORE.md:85; SWARM_RULE.md:44) as the participation constraint.
# Telegraph class r(u) = (1 - e^{-2u})/2, Phi = 1/4: J_i(T) - w r_inf = (lam s c - w (1 - e^{-2T})/4)/T.
# FLOAT (exponentials): over a T grid, some recommended schedule beats leaving iff lam s c < w Phi.
ok = True
for x in [i / 100 for i in range(1, 60)]:        # x = lam s c / w
    best = min(x / T + 0.5 - (1 - math.exp(-2 * T)) / (4 * T) for T in [j / 10 for j in range(1, 2000)])
    stay = best < 0.5
    ok &= (stay == (x < 0.25 - 1e-3)) or abs(x - 0.25) < 0.02
show("4a stay iff lam s c < w Phi (participation vs leaving), telegraph class, float grid away from "
     "|x - 1/4| < 0.02 (numerical agreement, not a proof)", ok)
assert ok

# Lindahl / externality transfers (SWARM-LINDAHL, CORE.md:78): with unequal loss curves, the transfer
# p_i = J + lam r - K_i (+ any h_i(a_-i)) makes the team optimum obedient (Astra run 1, Q2).
pl = ["P", "Q"]
g = {"P": [F(4), F(3), F(1)], "Q": [F(9), F(2), F(1)]}
nh = lambda d: sum(d[p] == "hi" for p in pl)
het = game(pl, {p: ["lo", "hi"] for p in pl}, J=lambda d: 2 * nh(d) + g["P"][nh(d)] + g["Q"][nh(d)],
           K=lambda d: {p: (2 if d[p] == "hi" else 0) + g[p][nh(d)] for p in pl}, strategic=pl)
t_het = solve(dict(het, strategic=[]))
c_het = agree(het, "hetero own-cost")
for q in het["profiles"]:
    q["p"] = {p: q["J"] - q["K"][p] for p in pl}
c_tr = agree(het, "hetero transfers")
show("5a unequal loss curves: gap with own costs only", c_het["value"] - t_het["value"])
show("5b gap with externality transfers p_i = J - K_i", c_tr["value"] - t_het["value"])
assert c_tr["value"] == t_het["value"]

# Clarke pivot and Green-Laffont (SWARM-STAKES, SWARM-NOBALANCE, CORE.md:78) as linear programs in the
# transfers. Two parts, private stakes w_i in a finite set, a shared layer costing C built iff the
# reported stakes cover it (efficient). Dominant-strategy truthfulness is linear in transfers t_i(report).
def gl_lp(types, C, balance, ir=False):
    """Feasibility of DSIC transfers for the efficient rule; balance: transfers sum to the cost C*build
    at every report profile (budget balance). Returns True if feasible."""
    from design_solver import lp_min
    prof = [(x, y) for x in types for y in types]
    build = {pr: int(pr[0] + pr[1] >= C) for pr in prof}
    # variables: t_i(pr) = tp - tm for i in 0,1 (free sign), then slacks for each IC inequality
    nv = 4 * len(prof); A, b = [], []
    def var(i, pr, sign):
        return 4 * prof.index(pr) + 2 * i + (0 if sign > 0 else 1)
    ics = []
    for i in (0, 1):
        for wi in types:
            for wh in types:
                if wh == wi:
                    continue
                for wo in types:
                    tr = (wi, wo) if i == 0 else (wo, wi)
                    lie = (wh, wo) if i == 0 else (wo, wh)
                    # truth: wi*build(tr) - t_i(tr) >= wi*build(lie) - t_i(lie)
                    row = [F(0)] * nv
                    row[var(i, tr, 1)] += 1; row[var(i, tr, -1)] -= 1
                    row[var(i, lie, 1)] -= 1; row[var(i, lie, -1)] += 1
                    ics.append((row, F(wi) * (build[tr] - build[lie])))   # row . t <= rhs
            if ir:
                for wo in types:
                    tr = (wi, wo) if i == 0 else (wo, wi)
                    row = [F(0)] * nv
                    row[var(i, tr, 1)] += 1; row[var(i, tr, -1)] -= 1
                    ics.append((row, F(wi) * build[tr]))   # ex post: wi*build - t_i >= 0
    m = len(ics)
    for k, (row, rhs) in enumerate(ics):
        A.append(row + [F(1) if j == k else F(0) for j in range(m)]); b.append(rhs)
    if balance:
        for pr in prof:
            row = [F(0)] * (nv + m)
            for i in (0, 1):
                row[var(i, pr, 1)] = F(1); row[var(i, pr, -1)] = F(-1)
            A.append(row); b.append(F(C * build[pr]))
    # bound the variables so the LP is bounded
    for j in range(nv):
        row = [F(0)] * (nv + m + nv); row[j] = F(1); row[nv + m + j] = F(1)
        A.append(row); b.append(F(1000))
    A = [r + [F(0)] * (nv + m + nv - len(r)) for r in A]
    return lp_min([F(0)] * (nv + m + nv), A, b) is not None
types = [1, 3]
show("6a two stake levels {1,3}, layer cost 4: DSIC efficient transfers exist", gl_lp(types, 4, False))
show("6b ... and also budget-balanced (Green-Laffont would say no on a rich domain)", gl_lp(types, 4, True))
# explicit witness: split the cost equally when built
for (x, y) in [(1, 1), (1, 3), (3, 1), (3, 3)]:
    pass
def eq_split_ok(types, C):
    bd = lambda a, b: int(a + b >= C)
    for wi in types:
        for wo in types:
            truth = wi * bd(wi, wo) - F(C, 2) * bd(wi, wo)
            for wh in types:
                assert truth >= wi * bd(wh, wo) - F(C, 2) * bd(wh, wo)
    return True
show("6b' witness: equal split of C when built is truthful, efficient and balanced on {1,3}", eq_split_ok([1, 3], 4))
show("6b'' with ex post participation as well (no part worse off than without the layer)", gl_lp(types, 4, True, ir=True))
types3 = [1, 2, 3]
show("6c three stake levels {1,2,3}, cost 4: DSIC + budget balance feasible", gl_lp(types3, 4, True))

# SWARM-CRED (CORE.md:85): credibility coupling. Following is worth w(Phi0 + Phi1 * [other follows]);
# it costs lam s c. In the band w Phi0 <= lam s c < w (Phi0 + Phi1) both all-follow and all-leave are Nash.
def cred(cost, w=F(1), P0=F(1, 10), P1=F(3, 10)):
    pl = ["P", "Q"]
    oth = {"P": "Q", "Q": "P"}
    K = lambda d: {p: (cost - w * (P0 + P1 * (d[oth[p]] == "f")) if d[p] == "f" else F(0)) for p in pl}
    return game(pl, {p: ["f", "l"] for p in pl}, J=lambda d: sum(K(d).values()), K=K, strategic=pl)
def pure_nash(spec):
    pl = spec["players"]; out = []
    for q in spec["profiles"]:
        ok = True
        for p in pl:
            for alt in spec["actions"][p]:
                z = next(y for y in spec["profiles"] if all(y["a"][j] == (alt if j == p else q["a"][j]) for j in pl))
                if z["K"][p] < q["K"][p]:
                    ok = False
        if ok:
            out.append("".join(q["a"][p] for p in pl))
    return out
for cost in (F(1, 20), F(1, 5), F(1, 2)):
    sp = cred(cost)
    best = agree(sp, f"cred {cost}")
    show(f"7a credibility coupling, lam s c = {cost}: pure Nash points {pure_nash(sp)}; best obedient design",
         {"".join(a): str(p) for a, p in best["x"].items()})

# ---------------------------------------------------------------- 7b. which constraints bind (bridge reading)
# For CT31, Lindahl-type transfers and CRED: evaluate every obedience row of the strategic program at
# the FOLLOWERS' (team) optimum. All rows hold  <=>  the obedience constraints do not change the value.
from obedient_lp import _rows  # noqa: E402
def obedience_slack(spec):
    team_sol = solve(dict(spec, strategic=[], cap=None))
    prof, rows = _rows(dict(spec, cap=None))
    P = spec["players"]
    vec = [team_sol["x"].get(tuple(q["a"][i] for i in P), F(0)) for q in prof]
    le = [(row, rhs) for row, sense, rhs in rows if sense == "<="]
    sl = [rhs - sum(a * v for a, v in zip(row, vec)) for row, rhs in le]
    pos = [x for x in sl if x > 0]
    return min(sl), (min(pos) if pos else None)
show("7b CT31 (aligned shares, 3a): (min obedience slack at team optimum, least strictly positive slack)",
     obedience_slack(shared(al, stakes)))
assert obedience_slack(shared(al, stakes))[0] >= 0
show("7b equal shares (3b): same (negative = a row violated at this optimum)", obedience_slack(shared({"P": F(1, 2), "Q": F(1, 2)}, stakes)))
assert obedience_slack(shared({"P": F(1, 2), "Q": F(1, 2)}, stakes))[0] < 0
show("7b externality transfers (5b): same", obedience_slack(het))
assert obedience_slack(het)[0] >= 0
for cost in (F(1, 20), F(1, 5), F(3, 10), F(1, 2)):
    sl = obedience_slack(cred(cost))
    show(f"7b CRED, lam s c = {cost}: same", sl)
    assert sl[0] >= 0
# Lindahl needs an interior optimum (audit N09). Corner instance: public quantity F = f_P + f_Q, f in {0,1},
# unit cost 6, losses g_P = 1, 1/2, 1/4 and g_Q = 1, 1/4, 1/16 at F = 0, 1, 2. The team optimum is F = 0.
gP, gQ = [F(1), F(1, 2), F(1, 4)], [F(1), F(1, 4), F(1, 16)]
def corner(sP):
    sh = {"P": sP, "Q": 1 - sP}
    Fq = lambda d: int(d["P"]) + int(d["Q"])
    return game(["P", "Q"], {"P": ["0", "1"], "Q": ["0", "1"]},
                J=lambda d: 6 * Fq(d) + gP[Fq(d)] + gQ[Fq(d)],
                K=lambda d: {"P": sh["P"] * 6 * Fq(d) + gP[Fq(d)], "Q": sh["Q"] * 6 * Fq(d) + gQ[Fq(d)]},
                strategic=["P", "Q"])
# P obeys "0" iff 6 s_P + 1/2 >= 1, Q iff 6 (1 - s_P) + 1/4 >= 1: every s_P in [1/12, 7/8] aligns.
for sP in (F(0), F(1, 12), F(1, 2), F(7, 8), F(1)):
    sl = obedience_slack(corner(sP))[0]
    show(f"7c corner (F* = 0), share of P = {sP}: min obedience slack (negative = this team optimum is not obedient)", sl)
    assert (sl >= 0) == (F(1, 12) <= sP <= F(7, 8))

# ---------------------------------------------------------------- 8. rulebooks as complete plans (Theorem U, CORE.md:5,13)
# Three candidate rules. Per period: each kept rule charges 1 (reading it, context); A and B are
# complements (together they save 6 units of staked loss, alone nothing); C duplicates A's half
# (C alone saves 3; with B it saves 3; A and C together are no better than A alone and conflict, +1).
from itertools import combinations as _comb
RULES = "ABC"
def V(book):
    book = set(book)
    charge = len(book) + (1 if {"A", "C"} <= book else 0)
    saved = (6 if {"A", "B"} <= book else 0) + (3 if "C" in book and not {"A", "B"} <= book else 0)
    return charge - saved          # V = c + w d up to a constant (d measured as loss not saved)
books = [frozenset(s) for k in range(4) for s in _comb(RULES, k)]
best = min(books, key=V)
show("8a complete-plan optimum over all 8 rulebooks", (sorted(best), V(best)))
def greedy_delete(book):
    book = set(book)
    while True:
        cand = [r for r in book if V(book - {r}) < V(book)]
        if not cand:
            return book
        book.remove(sorted(cand, key=lambda r: V(book - {r}))[0])
def greedy_add(book):
    book = set(book)
    while True:
        cand = [r for r in RULES if r not in book and V(book | {r}) < V(book)]
        if not cand:
            return book
        book.add(sorted(cand, key=lambda r: V(book | {r}))[0])
g = greedy_add(set())
show("8b add one rule at a time from empty (keep if it pays alone)", (sorted(g), V(g)))
assert V(g) > V(best)
gd = greedy_delete(set(RULES))
show("8c delete one rule at a time from the full book", (sorted(gd), V(gd)))
# finest additive modules (theory/design-large-2026-12-08/NOTE.md:43): mixed differences of V
def a_S(S):
    return sum((-1) ** (len(S) - len(B)) * V(B) for k in range(len(S) + 1) for B in _comb(S, k))
mods = {"".join(S): a_S(S) for k in (2, 3) for S in _comb(RULES, k) if a_S(S) != 0}
show("8d nonzero interactions (mixed differences) among rules", mods)
assert mods   # interacting: a one-rule-at-a-time test is not exact here
# A pair that greedy deletion keeps: X and Y each charge 1 and conflict for 2 more; together they save
# 7/2 of loss, apart nothing. Removing either alone raises V; removing both lowers it.
def V2(book):
    book = set(book)
    return len(book) + (2 if {"X", "Y"} <= book else 0) - (F(7, 2) if {"X", "Y"} <= book else 0)
show("8e V({X,Y}), V({X}), V({Y}), V({})", (V2("XY"), V2("X"), V2("Y"), V2("")))
assert V2("X") > V2("XY") and V2("Y") > V2("XY") and V2("") < V2("XY")
