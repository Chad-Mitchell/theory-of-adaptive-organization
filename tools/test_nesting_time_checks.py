"""Runs theory/nesting-2026-11-28/checks/time_checks.py (TIME.md, T1-T4; CONSISTENCY_CHECKs) in toy and full mode and
compares each output with the committed .out; checks the hashes in checks/SHA256SUMS_time."""
import hashlib
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = os.path.join(ROOT, "theory", "nesting-2026-11-28", "checks")


def _run(*args):
    env = dict(os.environ)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[v] = "1"
    return subprocess.run([sys.executable, os.path.join(CHECKS, "time_checks.py"), *args], capture_output=True,
                          text=True, env=env, timeout=900)


def _sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def test_time_checks_toy_reproduces():
    r = _run("toy")
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "time_toy.out"), encoding="utf-8") as f:
        assert r.stdout == f.read()


def test_time_checks_full_reproduces():
    r = _run()
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "time_checks.out"), encoding="utf-8") as f:
        assert r.stdout == f.read()
    assert r.stdout.rstrip().endswith("FAILS 0")


def test_time_hashes_hold():
    with open(os.path.join(CHECKS, "SHA256SUMS_time"), encoding="utf-8") as f:
        for line in f:
            if line.strip():
                digest, fname = line.split()
                assert _sha(os.path.join(CHECKS, fname)) == digest, fname
