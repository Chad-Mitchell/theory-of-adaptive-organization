"""Reruns theory/flux-floor-2026-12-04/flux_floor_check.py and compares its output with the committed .out."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "theory", "flux-floor-2026-12-04")


def test_flux_floor_check_passes_and_matches_out():
    r = subprocess.run([sys.executable, os.path.join(HERE, "flux_floor_check.py")], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(HERE, "flux_floor_check.out"), encoding="utf-8") as fh:
        assert r.stdout + r.stderr == fh.read()
    for value in ("8.729469102", "2.026968545", "5.50225", "RESULT: PASS"):
        assert value in r.stdout
