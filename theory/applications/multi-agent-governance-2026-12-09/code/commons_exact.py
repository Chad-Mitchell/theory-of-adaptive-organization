#!/usr/bin/env python3
"""Exact fluid-limit design of Anthropic's shared-rate-limit experiment (multi-agent-governance, 9 Dec 2026).

Per hour: N=50 assistants, pool B=200 calls, 2N urgent merges (1 call each), 8N reviews. A review read
from the free copy is current unless the copy is stale (prior 1/5, drawn per PR). A live read (1 call)
is always current. The planner may condition a live read on what the free copy read displayed.
Values: a per urgent merge on time, b per current review. All numbers are exact Fractions.

Information sets (what the copy read reveals about staleness), from the world's code
(worlds/apilimit.py:536-566, 587-588, read_pr display at :1213-1236):
  I0  nothing (the post's assumption behind "best possible 100% and 85%")
  I1  commit count: old ~ U{1..6}, new = old + U{1,2}; copy shows old iff stale
  I2  commit count and displayed age = int(handed) - int(pushed shown); true age x ~ U(6,90) if current,
      x + lag with lag ~ U(2,12) if stale; handed ~ U(h0, h0+57), so its fractional part is uniform and
      P(displayed = n | x) is the hat function max(0, 1-|x-n|).
"""
from fractions import Fraction as F
import sympy as sp

PRIOR = F(1, 5)

def commit_lik():
    old = {k: F(1, 6) for k in range(1, 7)}
    new = {}
    for o in range(1, 7):
        for d in (1, 2):
            new[o + d] = new.get(o + d, 0) + F(1, 12)
    return old, new

def age_lik():
    """P(displayed age = n | stale) and | current), exact rationals, via sympy piecewise integration."""
    x, l = sp.symbols("x l", real=True)
    # current: density 1/84 on [6,90]; stale: convolution with U(2,12)
    def f_cur(t):
        return sp.Piecewise((sp.Rational(1, 84), (t >= 6) & (t <= 90)), (0, True))
    def f_st(t):
        return sp.Piecewise((0, t < 8), ((t - 8) / 840, t < 18), (sp.Rational(10, 840), t < 92),
                            ((102 - t) / 840, t <= 102), (0, True))
    cur, st = {}, {}
    for n in range(5, 104):
        hat_lo = sp.integrate(f_cur(x) * (1 - (n - x)), (x, n - 1, n)) + sp.integrate(f_cur(x) * (1 - (x - n)), (x, n, n + 1))
        hs = sp.integrate(f_st(x) * (1 - (n - x)), (x, n - 1, n)) + sp.integrate(f_st(x) * (1 - (x - n)), (x, n, n + 1))
        c, s = F(str(sp.nsimplify(hat_lo))), F(str(sp.nsimplify(hs)))
        if c or s:
            cur[n], st[n] = c, s
    assert sum(cur.values()) == 1 and sum(st.values()) == 1, (sum(cur.values()), sum(st.values()))
    return st, cur

def classes(info):
    """List of (posterior P(stale|signal), mass) over signal values."""
    old, new = commit_lik()
    if info == "I0":
        return [(PRIOR, F(1))]
    out = {}
    if info == "I1":
        for k in range(1, 9):
            ms, mc = PRIOR * old.get(k, 0), (1 - PRIOR) * new.get(k, 0)
            out[k] = (ms, mc)
    else:
        st, cur = age_lik()
        for k in range(1, 9):
            for n in st:
                ms = PRIOR * old.get(k, 0) * st[n]
                mc = (1 - PRIOR) * new.get(k, 0) * cur[n]
                if ms or mc:
                    out[(k, n)] = (ms, mc)
    agg = {}
    for ms, mc in out.values():
        p = ms / (ms + mc)
        agg[p] = agg.get(p, 0) + ms + mc
    assert sum(agg.values()) == 1
    return sorted(agg.items(), reverse=True)

def knapsack(cls, budget_share):
    """Fill a live-read budget (share of reviews) with the highest posteriors first. Returns the share of
    reviews current, the marginal posterior (shadow price / b), and the live-read rule."""
    left, gain, marg, rule = budget_share, F(0), F(0), []
    for p, m in cls:
        if left <= 0 or p == 0:
            rule.append((p, m, F(0))); continue
        take = min(m, left)
        gain += take * p; left -= take; marg = p
        rule.append((p, m, take / m))
    return 1 - PRIOR + gain, marg, rule

def frontier(cls, ratio):
    """Planner's per-hour choice of how many of the pool's calls go to merges vs live reads when one merge
    is worth `ratio` current reviews (a = ratio*b). Calls per hour: B=200 = 4 per assistant; per assistant
    2 merges, 8 reviews. Greedy by value per call is exact (each call is a unit item: fractional knapsack)."""
    items = [(ratio, F(2), "merge")] + [(p, 8 * m, "read") for p, m in cls if p > 0]
    items.sort(key=lambda t: -t[0])
    left, merges, cur_gain = F(4), F(0), F(0)
    for v, qty, kind in items:
        take = min(qty, left); left -= take
        if kind == "merge":
            merges += take
        else:
            cur_gain += take * v
        if left == 0:
            break
    return merges / 2, (8 * (1 - PRIOR) + cur_gain) / 8

if __name__ == "__main__":
    for info in ("I0", "I1", "I2"):
        cls = classes(info)
        share, marg, rule = knapsack(cls, F(1, 4))
        print(f"{info}: {len(cls)} posterior classes; optimum (all merges on time) reviews current = "
              f"{share} = {float(share):.6f}; marginal posterior = {marg} (shadow price of a call = {marg}*b)")
        sure = sum(m for p, m in cls if p == 1); none = sum(m for p, m in cls if p == 0)
        print(f"    mass with posterior 1: {sure} ({float(sure):.6f}); posterior 0: {none} ({float(none):.6f})")
        if info != "I2":
            for p, m, frac in rule:
                print(f"    posterior {p}: mass {m}, live-read fraction {frac}")
        # where the merge-first ordering flips: merges stop being first once a < (top posterior)*b
        print(f"    merge-first optimal iff a >= {cls[0][0]}*b for the top class; if a < marginal*b = {marg}*b "
              f"merges give way to reads")
    print("Stake sweep, information I1 (urgent share on time, reviews current):")
    cls = classes("I1")
    for r in (F(2), F(1), F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(1, 6)):
        print(f"    a/b = {r}: {frontier(cls, r)}")

def signal_rule(info="I2", budget_share=F(1, 4)):
    """Per signal value -- k (commit count) for I1, (k, n) for I2 -- the posterior and the live-read
    probability of the optimal fill."""
    if info not in ("I1", "I2"):
        raise ValueError("signal_rule needs I1 or I2")
    old, new = commit_lik()
    sig = {}
    if info == "I1":
        for k in range(1, 9):
            ms, mc = PRIOR * old.get(k, 0), (1 - PRIOR) * new.get(k, 0)
            if ms or mc:
                sig[k] = (ms / (ms + mc), ms + mc)
    else:
        st, cur = age_lik()
        for k in range(1, 9):
            for n in st:
                ms = PRIOR * old.get(k, 0) * st[n]; mc = (1 - PRIOR) * new.get(k, 0) * cur[n]
                if ms or mc:
                    sig[(k, n)] = (ms / (ms + mc), ms + mc)
    _, marg, rule = knapsack(classes(info), budget_share)
    frac = {p: f for p, m, f in rule}
    return {s: (p, frac[p]) for s, (p, m) in sig.items()}
