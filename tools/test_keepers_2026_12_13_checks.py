"""Runs the check scripts in theory/keepers-2026-12-13/code/."""
import os
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(ROOT, "theory", "keepers-2026-12-13", "code")

SCRIPTS = [
    ("hierarchy_heat_checks.py", ["identity checks:", "ALL HIERARCHY CHECKS PASS"]),
    ("persistence_checks.py", ["ceil(log2(N+1))", "ALL PERSISTENCE CHECKS PASS"]),
    ("coupled_judges_checks.py", ["cut ", "ALL COUPLED JUDGE CHECKS PASS"]),
    ("phase_rhythm_checks.py", ["carrier coefficient", "ALL PHASE CHECKS PASS"]),
]


@pytest.mark.parametrize("script,markers", SCRIPTS)
def test_keepers_2026_12_13_script(script, markers):
    r = subprocess.run([sys.executable, os.path.join(CODE, script)], capture_output=True, text=True, cwd=CODE)
    assert r.returncode == 0, r.stdout + r.stderr
    for m in markers:
        assert m in r.stdout, (m, r.stdout)
