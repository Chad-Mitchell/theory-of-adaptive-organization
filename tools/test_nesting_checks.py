"""Runs theory/nesting-2026-11-28/checks/nest_checks.py and post_lock_checks.py and compares each output with the
committed .out. Also holds the locks: the PREREG.md hash, the helper hashes pushed before the full run, and the
post-lock script hash. A MISS line in nest_checks.out is a result (see DEVIATIONS.md), not a test failure: the test
asserts the output is the committed one and that the tally is the one DEVIATIONS.md reports."""
import hashlib
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "theory", "nesting-2026-11-28")
CHECKS = os.path.join(FOLDER, "checks")


def _run(script, extra_env=None):
    env = dict(os.environ)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[v] = "1"
    env.pop("NEST_TOY", None)
    return subprocess.run([sys.executable, os.path.join(CHECKS, script)], capture_output=True, text=True, env=env,
                          timeout=900)


def _sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def test_nest_checks_reproduce_committed_output():
    r = _run("nest_checks.py")
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "nest_checks.out"), encoding="utf-8") as f:
        expected = f.read()
    assert r.stdout == expected
    assert "TALLY HIT 15 MISS 1" in r.stdout
    miss = [ln for ln in r.stdout.splitlines() if ln.startswith("PRED") and " MISS " in ln]
    assert len(miss) == 1 and miss[0].startswith("PRED P3_slope MISS"), miss


def test_post_lock_checks_reproduce_committed_output():
    r = _run("post_lock_checks.py")
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "post_lock_checks.out"), encoding="utf-8") as f:
        expected = f.read()
    assert r.stdout == expected
    assert "FAILS 0" in r.stdout


def test_post_review_checks_reproduce_committed_output():
    r = _run("post_review_checks.py")
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "post_review_checks.out"), encoding="utf-8") as f:
        expected = f.read()
    assert r.stdout == expected
    assert "FAILS 0" in r.stdout


def test_concentration_checks_reproduce_committed_output():
    r = _run("concentration_checks.py")
    assert r.returncode == 0, r.stdout + r.stderr
    with open(os.path.join(CHECKS, "concentration_checks.out"), encoding="utf-8") as f:
        expected = f.read()
    assert r.stdout == expected
    assert "FAILS 0" in r.stdout


def test_locks_hold():
    with open(os.path.join(FOLDER, "LOCK.sha256"), encoding="utf-8") as f:
        want, name = f.read().split()
    assert name.endswith("PREREG.md")
    assert _sha(os.path.join(FOLDER, "PREREG.md")) == want
    for sums in ("SHA256SUMS_toy", "SHA256SUMS_post", "SHA256SUMS_review", "SHA256SUMS_conc"):
        with open(os.path.join(CHECKS, sums), encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                digest, fname = line.split()
                assert _sha(os.path.join(CHECKS, fname)) == digest, (sums, fname)
