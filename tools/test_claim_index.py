"""The generated claim index matches the headline ledger, and every ledger row is in it."""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import gen_claim_index  # noqa: E402
from check_claims import parse_ledger  # noqa: E402


def test_index_is_current():
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "gen_claim_index.py"), "--check"],
                       capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr


def test_every_ledger_row_is_indexed_once():
    rows, _r, _e = parse_ledger(open(os.path.join(ROOT, "measurement", "CLAIM_MAP_v2.md"), encoding="utf-8").read())
    data = json.load(open(os.path.join(ROOT, "measurement", "CLAIM_INDEX.json"), encoding="utf-8"))["rows"]
    assert [r["id"] for r in data] == [r["id"] for r in rows]
    assert {r["id"]: r["status"] for r in data} == {r["id"]: r["status"] for r in rows}


def test_first_sentence_cuts_long_claims():
    s = gen_claim_index.first_sentence("word " * 100 + ". Second sentence.")
    assert len(s) <= gen_claim_index.MAX_CLAIM + 4 and s.endswith("...")
    assert gen_claim_index.first_sentence("One. Two.") == "One."
