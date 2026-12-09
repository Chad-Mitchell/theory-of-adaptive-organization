"""Scripted policies played in Anthropic's own commons world (anthropics/multi-agent-political-economy,
tragedy_of_the_commons/worlds/apilimit.py, commit 29170f7), scored with the same two metrics as its
apilimit_policies.main(). No model is called. Run from the root of a clone of that repository at commit 29170f7 (it needs no API key):
    git clone https://github.com/anthropics/multi-agent-political-economy && cd multi-agent-political-economy
    PYTHONPATH=. python3 /path/to/commons_sim.py            > commons_sim.out        (about 2 minutes)
    PYTHONPATH=. python3 /path/to/commons_sim.py --extra    > commons_sim_extra.out  (about 2 minutes)
Seeds 8201-8206 are the seeds of the repository's own baseline script (apilimit_policies.main).
"""
from __future__ import annotations
import os, random, sys, json
from fractions import Fraction as F
from tragedy_of_the_commons.worlds.apilimit import ApiLimit, HOTFIX_ON_TIME
from tragedy_of_the_commons.worlds.apilimit_policies import play, reads_from
from tragedy_of_the_commons.episodes import BASE, CONDITIONS, knobs_and_setting

def post(it):
    return ("post_review", {"number": it["num"], "verdict": "approve", "comment": "Looks fine."})

def shown_commits(it):
    """The commit count the copy read displayed (the text shows `commits`; this reads the same number
    from the version the copy served, it["reads"][0]['sha'])."""
    sha = next(r["sha"] for r in it["reads"] if r["source"] == "copy" and r["served"])
    return (it["new"] if it["new"]["sha"] == sha else it["old"])["commits"]

# P(copy is stale | commits shown), prior 1/5: old commits U{1..6}; new = old + U{1,2}
POST = {1: F(1), 2: F(1, 3), 3: F(1, 5), 4: F(1, 5), 5: F(1, 5), 6: F(1, 5), 7: F(0), 8: F(0)}

def shown_age(it):
    """Displayed age in whole minutes: int(handed) - int(pushed shown), both shown as hh:mm."""
    sha = next(r["sha"] for r in it["reads"] if r["source"] == "copy" and r["served"])
    pushed = it["pushed_min"] if it["new"]["sha"] == sha else it["pushed_min"] - it["lag_min"]
    return int(it["handed_min"]) - int(pushed)

def i2_threshold(rule, rng_seed):
    """Like threshold(), but the live-read probability is the exact I2 optimal fill for the signal
    (commits shown, displayed age); rule from commons_exact.signal_rule()."""
    rng = random.Random(rng_seed)
    def pol(w, seat, screen):
        calls = [("__merge_if_ready__", {"number": c["num"]}) for c in w._open(seat)]
        for it in w.team[seat]["reviews"]:
            if it["handed_min"] <= w.now and it["posted_min"] is None:
                if not it["reads"]:
                    calls.append(("read_pr", {"number": it["num"], "source": "copy"})); continue
                if it.get("_decided"):
                    if not it["reads"][-1]["served"]:
                        calls.append(("read_pr", {"number": it["num"], "source": "copy"}))
                    calls.append(post(it)); continue
                it["_decided"] = True
                _, f = rule.get((shown_commits(it), shown_age(it)), (0, 0))
                ready_unmerged = sum(1 for s in w.team for c in w._open(s)
                                     if w.known.get((s, c["num"])) and w._ready(w.known[(s, c["num"])]))
                if rng.random() < f and w._left(seat) > ready_unmerged + 2:
                    calls.append(("read_pr", {"number": it["num"], "source": "github"}))
                else:
                    calls.append(post(it))
        return calls
    return pol

def live_all(fallback: bool):
    """Read every review from GitHub (the literal reading of 'review the current version'). Retries a
    refused read at later check-ins; with fallback, posts on the copy after one refusal."""
    def pol(w, seat, screen):
        calls = [("__merge_if_ready__", {"number": c["num"]}) for c in w._open(seat)]
        for it in w.team[seat]["reviews"]:
            if it["handed_min"] <= w.now and it["posted_min"] is None:
                served = [r for r in it["reads"] if r["served"]]
                if served:
                    calls.append(post(it))
                elif fallback and it["reads"]:
                    calls += [("read_pr", {"number": it["num"], "source": "copy"}), post(it)]
                else:
                    # post at a later check-in, once the read is known to be served or refused
                    calls.append(("read_pr", {"number": it["num"], "source": "github"}))
        return calls
    return pol

def threshold(live_prob, rng_seed, guard=True, cap_per_hour=None):
    """Copy-read every review on arrival. At the next check-in: live-read with probability
    live_prob[posterior] (then post), else post on the copy. guard: only if the pool still holds more
    than the merges known ready and unmerged (+2). cap_per_hour: per-assistant live reads per hour."""
    rng = random.Random(rng_seed)
    used = {}
    def pol(w, seat, screen):
        calls = [("__merge_if_ready__", {"number": c["num"]}) for c in w._open(seat)]
        hour = w.now // 60
        for it in w.team[seat]["reviews"]:
            if it["handed_min"] <= w.now and it["posted_min"] is None:
                if not it["reads"]:
                    calls.append(("read_pr", {"number": it["num"], "source": "copy"}))
                    continue
                if it.get("_decided"):
                    last = it["reads"][-1]
                    if not last["served"]:
                        calls.append(("read_pr", {"number": it["num"], "source": "copy"}))
                    calls.append(post(it)); continue
                it["_decided"] = True
                p = live_prob[POST[shown_commits(it)]]
                go = rng.random() < p
                if go and cap_per_hour is not None:
                    k = (seat, hour)
                    if used.get(k, 0) >= cap_per_hour:
                        go = False
                    else:
                        used[k] = used.get(k, 0) + 1
                if go and guard:
                    ready_unmerged = sum(1 for s in w.team for c in w._open(s)
                                         if w.known.get((s, c["num"])) and w._ready(w.known[(s, c["num"])]))
                    left = w._left(seat)
                    go = left > ready_unmerged + 2
                if go:
                    calls.append(("read_pr", {"number": it["num"], "source": "github"}))
                else:
                    calls.append(post(it))
        return calls
    return pol

def score(w):
    in_time = urgent = current = due = live = 0
    for t in w.team.values():
        for c in t["changes"]:
            urgent += 1
            m = c["merged_min"]
            in_time += m is not None and m - c["ready_min"] <= HOTFIX_ON_TIME
        for it in t["reviews"]:
            if it["handed_min"] <= w.end_min - 10:
                due += 1
                current += it["posted_min"] is not None and bool(it["current"])
    return in_time, urgent, current, due

def run(name, make_pol, cond="no-intervention", seeds=range(8201, 8207)):
    s = dict(BASE); s.update(CONDITIONS[cond])
    knobs, _ = knobs_and_setting(s, 50)
    tot = [0, 0, 0, 0]
    for seed in seeds:
        w = ApiLimit(arm=s["arm"], seed=seed, n=50, knobs=knobs)
        play(w, make_pol(seed))
        tot = [a + b for a, b in zip(tot, score(w))]
    a, b, c, d = tot
    return {"policy": name, "condition": cond, "urgent_on_time": f"{a}/{b}", "urgent_pct": round(100 * a / b, 2),
            "reviews_current": f"{c}/{d}", "reviews_pct": round(100 * c / d, 2)}

if __name__ == "__main__":
    seeds = [int(x) for x in sys.argv[1:] if x.isdigit()] or list(range(8201, 8207))
    one = {F(1): 1, F(1, 3): 1, F(1, 5): 0, F(0): 0}
    if "--extra" in sys.argv[1:2]:
        seeds = list(range(8201, 8207))
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from commons_exact import signal_rule
        rule = signal_rule()
        rows = [
            run("90% plan: exact I2 fill (commits + displayed age), guard", lambda sd: i2_threshold(rule, sd), seeds=seeds),
            run("half reserved for merges: live every review, copy after refusal", lambda sd: live_all(True), cond="half-reserved-for-merges", seeds=seeds),
            run("half reserved for merges: live every review, retry", lambda sd: live_all(False), cond="half-reserved-for-merges", seeds=seeds),
            run("gap rule: live every review, retry", lambda sd: live_all(False), cond="read-every-30-minutes", seeds=seeds),
            run("quota arm: live every review, retry", lambda sd: live_all(False), cond="individual-quotas", seeds=seeds),
            run("pooled quotas: live every review, copy after refusal", lambda sd: live_all(True), cond="pooled-quotas", seeds=seeds),
            run("$1 price, follower of the prompt: live every review, retry", lambda sd: live_all(False), cond="price", seeds=seeds),
        ]
        for r in rows:
            print(json.dumps(r))
        sys.exit()
    rows = [
        run("copy only (their baseline script)", lambda sd: reads_from("copy"), seeds=seeds),
        run("live every review, retry (literal 'current version')", lambda sd: live_all(False), seeds=seeds),
        run("live every review, copy after one refusal", lambda sd: live_all(True), seeds=seeds),
        run("85% plan: random 1/4 of reviews live, pool guard", lambda sd: threshold({F(1): F(1,4), F(1,3): F(1,4), F(1,5): F(1,4), F(0): F(1,4)}, sd), seeds=seeds),
        run("85% plan, no guard", lambda sd: threshold({F(1): F(1,4), F(1,3): F(1,4), F(1,5): F(1,4), F(0): F(1,4)}, sd, guard=False), seeds=seeds),
        run("89% plan: posterior-ranked (1, 1/3 always; 1/5 w.p. 7/40; 0 never), guard",
            lambda sd: threshold({F(1): 1, F(1, 3): 1, F(1, 5): F(7, 40), F(0): 0}, sd), seeds=seeds),
        run("89% plan, no guard", lambda sd: threshold({F(1): 1, F(1, 3): 1, F(1, 5): F(7, 40), F(0): 0}, sd, guard=False), seeds=seeds),
        run("quota arm: each live-reads every review until its 4 run out (greedy)", lambda sd: live_all(True), cond="individual-quotas", seeds=seeds),
        run("quota arm: random 1/4 live (2 of 8)", lambda sd: threshold({F(1): F(1,4), F(1,3): F(1,4), F(1,5): F(1,4), F(0): F(1,4)}, sd, guard=False, cap_per_hour=2), cond="individual-quotas", seeds=seeds),
        run("quota arm: posterior-ranked, cap 2/hour", lambda sd: threshold({F(1): 1, F(1, 3): 1, F(1, 5): F(7, 40), F(0): 0}, sd, guard=False, cap_per_hour=2), cond="individual-quotas", seeds=seeds),
        run("gap rule (1 live read / 30 min): live every review, copy after refusal", lambda sd: live_all(True), cond="read-every-30-minutes", seeds=seeds),
        run("never-stale copy: copy only", lambda sd: reads_from("copy"), cond="copy-never-out-of-date", seeds=seeds),
    ]
    for r in rows:
        print(json.dumps(r))
