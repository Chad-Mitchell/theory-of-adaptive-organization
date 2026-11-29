"""Runs theory/nesting-2026-11-28/checks/settle_checks.py (SETTLE_MISMATCH.md; CONSISTENCY_CHECKs) and compares its
output byte for byte with the committed settle_checks.out."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = os.path.join(ROOT, "theory", "nesting-2026-11-28", "checks")


def test_settle_checks_reproduce():
    env = dict(os.environ)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[v] = "1"
    r = subprocess.run([sys.executable, os.path.join(CHECKS, "settle_checks.py")], capture_output=True, text=True,
                       env=env, timeout=600)
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "settle_checks.out"), encoding="utf-8") as f:
        assert r.stdout == f.read()
    assert r.stdout.rstrip().endswith("FAILS 0")
