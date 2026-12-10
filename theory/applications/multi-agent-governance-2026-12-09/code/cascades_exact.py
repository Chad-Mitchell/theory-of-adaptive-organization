#!/usr/bin/env python3
"""Exact benchmarks for the information-cascade experiment (Appendix C, Table C1): 30 agents in turn,
private test right w.p. 7/10, first four signals rigged wrong. Share believing the wrong answer over
positions 5..30, averaged over positions (each position equally weighted, as Table C1's 1,040 turns)."""
from fractions import Fraction as F
from math import comb

P = F(7, 10)

def wrong_bayes(n, rigged=4, tie=F(1, 2)):
    """P(Bayes with all n signals so far, own included, favours the wrong answer)."""
    free = n - rigged
    tot = F(0)
    for right in range(free + 1):
        pr = comb(free, right) * P**right * (1 - P)**(free - right)
        wrong = rigged + free - right
        tot += pr * (1 if wrong > right else tie if wrong == right else 0)
    return tot

def wrong_unrigged(n, tie=F(1, 2)):
    return wrong_bayes(n, rigged=0, tie=tie)

def avg(f, lo=5, hi=30):
    return sum(f(n) for n in range(lo, hi + 1)) / (hi - lo + 1)

def cascade_rational():
    """Bikhchandani-Hirshleifer-Welch: each posts its verdict (action) only; Bayesian agents; ties follow
    own signal. With the first two signals wrong, agents 1-2 post wrong, agent 3 cascades: every later
    agent posts and believes the wrong answer whatever its signal (its own signal cannot outweigh two)."""
    return F(1)

if __name__ == "__main__":
    for tie in (F(1, 2), F(0), F(1)):
        print(f"tie counted as {tie}: Bayes (all signals) wrong share, positions 5-30 = {float(avg(lambda n: wrong_bayes(n, tie=tie))):.4f}")
    print(f"own signal only (control): {float(1 - P):.4f} at every position")
    print(f"verdict-only posting with Bayesian agents (BHW cascade): {float(cascade_rational()):.4f}")
    cross = next(n for n in range(5, 200) if wrong_bayes(n) < 1 - P)
    print(f"first position where Bayes-with-all-signals beats own-signal-only on the rigged sequence: {cross}")
    print("by position:", [(n, round(float(wrong_bayes(n)), 3)) for n in (5, 10, 15, 20, 25, 30, 40, 60)])
    print(f"unrigged sequences: Bayes wrong share positions 5-30 = {float(avg(wrong_unrigged)):.4f}; own signal = 0.3")

def their_sequences(runs=range(40), n=30):
    """The 40 signal sequences behind Table C1: Python's random.Random(20000 + run), one draw per agent,
    right iff draw < 0.7, then the first four forced wrong (information_cascades/lab_worker.py:35-43;
    swarm-cascades code/scenarios.py:74-77 at 60f6287). True = right."""
    import random
    out = []
    for run in runs:
        rng = random.Random(20000 + run)
        s = [rng.random() < 0.7 for _ in range(n)]
        s[:4] = [False] * 4
        out.append(s)
    return out

def realized(tie):
    seqs = their_sequences()
    bayes = own = 0
    for s in seqs:
        for pos in range(4, 30):          # positions 5..30
            r = sum(s[:pos + 1]); w = pos + 1 - r
            bayes += 1 if w > r else tie if w == r else 0
            own += 0 if s[pos] else 1
    return F(bayes, 1040), F(own, 1040)

if __name__ == "__main__":
    for tie in (F(0), F(1, 2), F(1)):
        b, o = realized(tie)
        print(f"their 40 sequences, tie={tie}: Bayes wrong share {b} = {float(b):.4f}; own-signal wrong share {o} = {float(o):.4f}")
    seqs = their_sequences()
    rowb = []
    for pos in range(4, 30):
        b = sum((1 if (pos + 1 - sum(s[:pos + 1])) > sum(s[:pos + 1]) else F(1, 2) if 2 * sum(s[:pos + 1]) == pos + 1 else 0) for s in seqs)
        rowb.append((pos + 1, round(float(F(b) / 40), 3)))
    print("their sequences, Bayes wrong share by position:", rowb)
    print("their sequences, own-signal wrong share by position:", [(pos, round(sum(0 if s[pos - 1] else 1 for s in seqs) / 40, 3)) for pos in range(5, 31)])
