"""Runs the check scripts in theory/keepers-2026-12-12/code/ (cross-scale antifragility, classical vs quantum tracking,
market and cascade notes). Each script exits 0 and prints its pass line."""
import os
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.join(ROOT, "theory", "keepers-2026-12-12", "code")

SCRIPTS = [
    ("exposure_plan_checks.py", ["exposure plan checks passed"]),
    ("layers_checks.py", ["heterogeneous vertex interpolation passed", "layers check passed"]),
    ("t43_certificate.py", ["T43 check passed"]),
    ("market_cascade_checks.py", ["trade check passed through 20", "Yule check passed"]),
    ("tracking_floor_checks.py", ["FAILS 0", "ALL TRACKING CHECKS PASS"]),
    ("anisotropic_qubit_check.py", ["FAILS 0", "ALL ANISOTROPIC QUBIT CHECKS PASS"]),
    ("qubit_beats_QR_check.py", ["FAILS 0", "ALL QUBIT BEATS Q_R CHECKS PASS"]),
]


@pytest.mark.parametrize("script,markers", SCRIPTS)
def test_keepers_script_passes(script, markers):
    r = subprocess.run([sys.executable, os.path.join(CODE, script)], capture_output=True, text=True, cwd=CODE)
    assert r.returncode == 0, r.stdout + r.stderr
    for m in markers:
        assert m in r.stdout, (m, r.stdout)
