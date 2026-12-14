"""The main-paper verifier recomputes every number in papers/main/main.tex."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "code", "main", "verify_main.py")


def test_main_paper_verifier():
    r = subprocess.run([sys.executable, SCRIPT], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "MAIN CHECKS PASS" in r.stdout
