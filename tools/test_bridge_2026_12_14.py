"""Runs the formation and interface checks in theory/bridge-2026-12-14/code/bridge/."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(
    ROOT, "theory", "bridge-2026-12-14", "code", "bridge", "formation_interface_checks.py"
)


def test_bridge_checks_pass():
    r = subprocess.run([sys.executable, SCRIPT], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "BRIDGE CHECKS PASS" in r.stdout
    assert "path enumerations that hit the cap 0" in r.stdout
