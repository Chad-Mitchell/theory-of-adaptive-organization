"""Runs theory/derivation-map-2026-12-09/checks/derive_checks.py and count_classes.py and compares with the committed output and table."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "theory", "derivation-map-2026-12-09")


def test_derive_checks_reproduce():
    r = subprocess.run([sys.executable, os.path.join(HERE, "checks", "derive_checks.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    with open(os.path.join(HERE, "checks", "derive_checks.out"), encoding="utf-8") as f:
        assert r.stdout == f.read()


def test_map_counts_match_rows():
    r = subprocess.run([sys.executable, os.path.join(HERE, "checks", "count_classes.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    with open(os.path.join(HERE, "MAP.md"), encoding="utf-8") as f:
        page = f.read()
    for line in r.stdout.strip().splitlines():
        if line.strip():
            assert line in page, line
