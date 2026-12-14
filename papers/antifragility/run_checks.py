#!/usr/bin/env python3
"""Run every check script in code/ and lint the manuscript.

Exit code = number of failures (0 means everything passed).
Usage: python3 run_checks.py
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "code")
SCRIPTS = ["lead_reports.py", "parent_prune.py", "exposure_stop.py",
           "code_search.py", "t1_referee.py", "paper_checks.py", "a6_checks.py", "ref1_checks.py"]
BANNED = ["law", "first", "novel", "revolutionary", "quantum", "brain"]

failures = 0
for name in SCRIPTS:
    p = subprocess.run([sys.executable, "-B", name], cwd=CODE,
                       capture_output=True, text=True)
    tail = (p.stdout.strip().splitlines() or [""])[-1]
    print(f"{'ok  ' if p.returncode == 0 else 'FAIL'} {name}: exit {p.returncode}  {tail}")
    if p.returncode != 0:
        failures += 1
        print(p.stdout[-800:], p.stderr[-800:])

# Style lint: banned whole words in the manuscript and bibliography
for fname in ["paper.tex", "refs.bib"]:
    path = os.path.join(HERE, fname)
    if not os.path.exists(path):
        continue
    text = open(path, encoding="utf-8").read()
    for w in BANNED:
        hits = [m.start() for m in re.finditer(r"\b" + w + r"\b", text, re.I)]
        if hits:
            failures += 1
            print(f"FAIL lint: {fname} contains banned word '{w}' x{len(hits)}")
print("failures:", failures)
sys.exit(failures)
