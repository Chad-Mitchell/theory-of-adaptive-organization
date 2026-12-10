"""Runs the checks behind the 10 Dec 2026 closeout results (MERGE.md M6-M7, ITEM_01_transfer.md deadline membership,
ITEM_05_learning.md X, NESTING.md §13-14, open-items NOTE.md G6). Run at nice 19 in the suite."""
import os
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = [
    ("theory/swarm-2026-11-27/checks/partition_checks.py", "ALL PARTITION CHECKS PASS"),
    ("theory/strategic-2026-12-07/code/m_deadline.py", "ALL DEADLINE CHECKS PASS"),
    ("theory/strategic-2026-12-07/code/l_identify.py", "ALL IDENTIFICATION CHECKS PASS"),
    ("theory/nesting-2026-11-28/checks/overlap_depth_checks.py", "ALL OVERLAP AND DEPTH CHECKS PASS"),
    ("theory/open-items-2026-12-05/code/active_item.py", "ALL ACTIVE-ITEM CHECKS PASS"),
]


@pytest.mark.parametrize("script,marker", SCRIPTS)
def test_closeout_dec10_script(script, marker):
    r = subprocess.run([sys.executable, os.path.join(ROOT, script)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert marker in r.stdout
    assert "REQUIRED FAILS 0" in r.stdout
