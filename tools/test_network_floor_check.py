"""Reruns theory/network-floor-2026-12-05/network_floor_check.py (converse, achievability, convexity, one-way limit)."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "theory", "network-floor-2026-12-05")


def test_network_floor_check_passes():
    r = subprocess.run([sys.executable, os.path.join(HERE, "network_floor_check.py")], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    assert r.stdout.count("[ok]") == 4 and "RESULT: PASS" in r.stdout
