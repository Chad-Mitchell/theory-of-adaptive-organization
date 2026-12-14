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

print("failures:", failures)
sys.exit(failures)
