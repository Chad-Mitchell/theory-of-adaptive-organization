"""Tests for tools/miss.py: one format, one place, a root cause on every row."""
import os
import shutil
import sys
import tempfile

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import miss  # noqa: E402

ROOT = miss.ROOT


def _tree():
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "process"))
    shutil.copy(os.path.join(ROOT, miss.FAILURES), os.path.join(d, miss.FAILURES))
    return d


ROW = dict(id="ZZ-TEST", prediction="p", outcome="o", miss="m", cause="R2: a rule kept in memory")


def test_real_ids_are_read_including_annotated_ids():
    ids = miss.existing_ids(ROOT)
    assert "FORGE-GATE-1" in ids and "NOTTESTED-13M" in ids


def test_row_lands_after_the_last_ledger_row_with_ten_columns():
    d = _tree()
    try:
        miss.log(d, [dict(ROW, date="2026-11-27")])
        L = open(os.path.join(d, miss.FAILURES), encoding="utf-8").read().split("\n")
        i = next(i for i, l in enumerate(L) if "`ZZ-TEST`" in l)
        assert L[i].count(" | ") == 9 and L[i - 1].startswith("| 20")
    finally:
        shutil.rmtree(d)


@pytest.mark.parametrize("bad,msg", [
    (dict(cause="no code"), "R1 to R7"),
    (dict(id="FORGE-GATE-1"), "already used"),
    (dict(id="bad id"), "upper case"),
    (dict(stake="huge"), "stake"),
    (dict(stake="medium"), "three-item block"),
    (dict(location="model"), "DEVIATIONS"),
    (dict(miss=""), "missing miss"),
])
def test_bad_rows_write_nothing(bad, msg):
    d = _tree()
    try:
        before = open(os.path.join(d, miss.FAILURES), encoding="utf-8").read()
        with pytest.raises(miss.MissError, match=msg):
            miss.log(d, [dict(ROW, id="ZZ-OK"), dict(ROW, **bad)])
        assert open(os.path.join(d, miss.FAILURES), encoding="utf-8").read() == before
    finally:
        shutil.rmtree(d)


def test_pipe_in_a_cell_is_escaped():
    assert "a \\| b" in miss.failures_line(miss.validate(dict(ROW, outcome="a | b"), set()))


def test_medium_entry_adds_its_block_at_the_end():
    d = _tree()
    try:
        miss.log(d, [dict(ROW, stake="medium", date="2026-11-27", block=["a", "b", "c"])])
        t = open(os.path.join(d, miss.FAILURES), encoding="utf-8").read()
        assert t.rstrip().endswith("3. **Update.** c") and "### 2026-11-27 `ZZ-TEST` (medium)" in t
    finally:
        shutil.rmtree(d)


def test_model_miss_goes_to_an_existing_test_folder_deviations():
    d = _tree()
    try:
        with pytest.raises(miss.MissError, match="existing test folder"):
            miss.log(d, [dict(ROW, location="model", deviations="tests/X/DEVIATIONS.md")])
        os.makedirs(os.path.join(d, "tests", "X"))
        miss.log(d, [dict(ROW, location="model", deviations="tests/X/DEVIATIONS.md")])
        t = open(os.path.join(d, "tests/X/DEVIATIONS.md"), encoding="utf-8").read()
        assert "| `ZZ-TEST` |" in t and "R2" in t
        assert "ZZ-TEST" in miss.existing_ids(d)
    finally:
        shutil.rmtree(d)
