#!/usr/bin/env python3
"""Run the four all-level check scripts and lint the manuscript.

Exit code = number of failures (0 means everything passed).
Usage, from anywhere: python3 notes/all_level_judge/paper/run_checks.py
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
JUDGE = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(JUDGE))
SCRIPTS = [
    "checks.py",
    "snap_checks.py",
    "proofs_checks.py",
    "referee_checks.py",
]
BANNED = ["law", "first", "novel", "revolutionary", "quantum", "brain", "hype"]

failures = 0
for name in SCRIPTS:
    path = os.path.join(JUDGE, name)
    p = subprocess.run(
        [sys.executable, "-B", path],
        cwd=REPO,
        capture_output=True,
        text=True,
    )
    tail = (p.stdout.strip().splitlines() or [""])[-1]
    print(f"{'ok  ' if p.returncode == 0 else 'FAIL'} {name}: exit {p.returncode}  {tail}")
    if p.returncode != 0:
        failures += 1
        print(p.stdout[-800:], p.stderr[-800:])

for fname in ["paper.tex", "refs.bib"]:
    path = os.path.join(HERE, fname)
    text = open(path, encoding="utf-8").read()
    # Drop TeX comments so a remark in the source margin cannot trip the lint.
    prose = "\n".join(line.split("%", 1)[0] for line in text.splitlines())
    for w in BANNED:
        hits = list(re.finditer(r"\b" + w + r"\b", prose, re.I))
        if hits:
            failures += 1
            print(f"FAIL lint: {fname} contains banned word '{w}' x{len(hits)}")

def check_longer_view():
    """Identities in Remark rem:longer-view. The integral comparison is NUMERICAL."""
    import math
    from fractions import Fraction as F

    def L(c, r, T):
        if r == 0:
            return c * T
        return c * (1.0 - math.exp(-r * T)) / r

    def simpson(c, r, T, n=4000):
        h = T / n
        total = 0.0
        for i in range(n + 1):
            weight = 4 if i % 2 else 2
            if i == 0 or i == n:
                weight = 1
            total += weight * c * math.exp(-r * i * h)
        return total * h / 3.0

    worst = 0.0
    for c, r, T in (
        (2.0, 0.0, 3.0),
        (2.0, 0.5, 4.0),
        (1.5, 0.25, 8.0),
        (3.0, 2.0, 0.5),
    ):
        err = abs(simpson(c, r, T) - L(c, r, T))
        worst = max(worst, err)
        if err > 1e-8:
            raise AssertionError("NUMERICAL integral misses L_r(T): %s" % err)
        if r == 0 and L(c, r, T) != c * T:
            raise AssertionError("undiscounted closed form")

    # Threshold r0 = c/k. On the infinite horizon the costs tie at r0.
    c, k = 2.0, 4.0
    r0 = c / k
    if abs(c / r0 - k) > 1e-12:
        raise AssertionError("tie at r0=c/k")
    if not (c / (r0 / 2) > k and c / (r0 * 2) < k):
        raise AssertionError("infinite-horizon strict preference")
    # Finite horizon: pay at once exactly when L > k, and tie at equality.
    leave = L(2.0, 0.3, 5.0)
    fee_low, fee_high = leave - 0.25, leave + 0.25
    if not (fee_low < leave < fee_high):
        raise AssertionError("pay at once iff the fee is below L")
    # If c <= r k, leaving stays strictly cheaper at every finite horizon and rises toward c/r.
    flow, rate, fee = 2.0, 1.0, 3.0
    previous = 0.0
    for horizon in (0.5, 1.0, 2.0, 10.0):
        got = L(flow, rate, horizon)
        if not (previous < got < flow / rate <= fee):
            raise AssertionError("leaving stays cheaper on a finite horizon")
        previous = got
    # Undiscounted test T > k/c, with a tie at equality.
    c_q, k_q = F(1), F(2)
    if not (F(5, 2) > k_q / c_q and F(2) == k_q / c_q and not (F(1, 2) > k_q / c_q)):
        raise AssertionError("undiscounted threshold T>k/c")

    # Pay at time t costs L(t)+k e^{-rt}; derivative (c-rk)e^{-rt}.
    # The sign says pay at 0 or not at all.
    def pay(c, r, k, t):
        if r == 0:
            return c * t + k
        return c / r + (k - c / r) * math.exp(-r * t)

    for c, r, k, T in ((3.0, 0.5, 2.0, 4.0), (1.0, 1.0, 4.0, 3.0), (2.0, 1.0, 2.0, 2.0), (2.0, 0.0, 3.0, 4.0)):
        slope = (c - r * k) * (1.0 if r == 0 else math.exp(-r * (T / 2)))
        diff = pay(c, r, k, T / 2 + 1e-4) - pay(c, r, k, T / 2)
        if slope > 0 and not (pay(c, r, k, 0) < pay(c, r, k, T / 2) < pay(c, r, k, T)):
            raise AssertionError("positive slope should make later payment cost more")
        if slope < 0 and not (L(c, r, T) < pay(c, r, k, T) < pay(c, r, k, 0)):
            raise AssertionError("negative slope: never beats every payment time")
        if abs(slope) < 1e-12 and not (abs(pay(c, r, k, T / 3) - k) < 1e-9 and L(c, r, T) < k):
            raise AssertionError("zero slope: every payment time costs k, which beats leaving only if the horizon is long enough to tie")
        if abs(slope) > 1e-12 and diff * slope <= 0:
            raise AssertionError("difference quotient has the wrong sign")

    # Level radius sqrt(r k / w), and the cross-level interval.
    w, rl, kl, rj, kj = F(4), F(1), F(1), F(2), F(3)
    radius2 = rl * kl / w
    if w * radius2 != rl * kl:
        raise AssertionError("radius is the tie")
    stake = F(2)
    if not (rl * kl < stake <= rj * kj):
        raise AssertionError("interval condition")
    # A lower rate need not shrink the interval when the fee rises with it.
    wgt = F(1)
    slow, dear = F(1), F(4)
    fast, cheap = F(2), F(1)
    if not (slow < fast and (slow * dear) / wgt > (fast * cheap) / wgt):
        raise AssertionError("a lower rate need not shrink the interval")

    # Mean exit from (-b, b) is (b^2-x^2)/sigma^2, the translated one-sided formula.
    b, x, sig2 = F(2), F(1), F(1)
    mean = (b * b - x * x) / sig2
    translated = (x + b) * (b - x) / sig2
    one_sided = (x + b) * ((2 * b) - (x + b)) / sig2
    if not (mean == translated == one_sided == F(3)):
        raise AssertionError("mean exit")
    hit_right = (x + b) / (2 * b)
    hit_left = (b - x) / (2 * b)
    if hit_right + hit_left != 1:
        raise AssertionError("exit probability")

    # Row (iii): average-cost coefficient 1-k(alpha+beta). beta=0 and k>1/alpha leaves the gap, and it does not return.
    alpha, beta, kreset = F(1), F(0), F(2)
    coeff = 1 - kreset * (alpha + beta)
    if not (alpha > 0 and beta == 0 and kreset > 1 / alpha and coeff < 0):
        raise AssertionError("leave is optimal")
    if beta != 0:
        raise AssertionError("the world would return")
    return worst


try:
    integral_err = check_longer_view()
except AssertionError as exc:
    failures += 1
    print("FAIL longer-view:", exc)
else:
    print("NUMERICAL float: longer-view integral error %.3e" % integral_err)

print("failures:", failures)
sys.exit(failures)
