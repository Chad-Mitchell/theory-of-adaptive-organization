"""Runs tools/selection_gap_checks.py (growth optimum against the cost minimum and the THEORY section 3 band)."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_selection_gap_checks_all_pass():
    r = subprocess.run(
        [sys.executable, os.path.join(ROOT, "tools", "selection_gap_checks.py")],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, r.stdout + r.stderr
    assert "ALL SELECTION-GAP CHECKS PASS" in r.stdout
    assert "FAILS 0" in r.stdout
