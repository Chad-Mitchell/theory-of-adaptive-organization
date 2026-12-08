"""Reruns theory/design-large-2026-12-08/code and checks the captured outputs cited by its notes."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "theory", "design-large-2026-12-08", "code")
RUNS = [(["test_compact.py"], "test_compact.out"), (["demo.py"], "demo.out"),
        (["compact.py", "service.json", "--width", "1"], "service.out"),
        (["selection_modules.py"], "selection_modules.out")]


def _check(args, out):
    got = subprocess.run([sys.executable, "-B"] + args, cwd=CODE, capture_output=True, text=True, check=True).stdout
    with open(os.path.join(CODE, out)) as f:
        assert got == f.read(), f"{args[0]} output differs from {out}"


def test_compact_checks():
    _check(*RUNS[0])


def test_demo_and_service():
    _check(*RUNS[1])
    _check(*RUNS[2])


def test_selection_modules():
    _check(*RUNS[3])
