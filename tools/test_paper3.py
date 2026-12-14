"""Runs code/paper3/verify_paper3.py. Exit 0 of that script is the pass line."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_paper3_checks_pass():
    script = os.path.join(ROOT, "code", "paper3", "verify_paper3.py")
    r = subprocess.run([sys.executable, script], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "paper3 checks passed" in r.stdout
