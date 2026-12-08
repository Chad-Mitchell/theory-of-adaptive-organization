"""Tiny test for tools/meter.py: one log line per wrapped run, fields copied only when the JSON has them."""
import csv
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
METER = os.path.join(HERE, "meter.py")

# Shaped like the saved grok --output-format json of 8 Dec 2026 (token usage, no cost field).
NO_COST = {
    "text": "ok", "stopReason": "end_turn", "sessionId": "s-1",
    "usage": {"input_tokens": 5, "cache_read_input_tokens": 70, "cache_creation_input_tokens": 3,
              "output_tokens": 9, "reasoning_tokens": 4, "total_tokens": 87},
    "num_turns": 2, "modelUsage": {"gpt-6.2-astra": {"modelCalls": 2}}, "duration_ms": 10,
}
WITH_COST = dict(NO_COST, total_cost_usd=0.25, total_cost_usd_ticks=2500000000)


def _run(tmp_path, payload, code=0, label="t"):
    src = tmp_path / "out.json"
    src.write_text(payload if isinstance(payload, str) else json.dumps(payload))
    log = tmp_path / "spend" / "log.tsv"
    p = subprocess.run([sys.executable, METER, "--label", label, "--log", str(log), "--",
                        "sh", "-c", 'cat "$1"; exit "$2"', "sh", str(src), str(code), "-m", "gpt-6.2-astra"],
                       capture_output=True)
    rows = list(csv.DictReader(open(log, encoding="utf-8"), delimiter="\t")) if log.exists() else []
    return p, rows


def test_no_cost_field_is_not_reported(tmp_path):
    p, rows = _run(tmp_path, NO_COST)
    assert p.returncode == 0
    assert json.loads(p.stdout) == NO_COST  # stdout passed through unchanged
    assert len(rows) == 1
    r = rows[0]
    assert r["exit_code"] == "0" and r["label"] == "t" and r["model_arg"] == "gpt-6.2-astra"
    assert r["models_in_output"] == "gpt-6.2-astra" and r["session_id"] == "s-1"
    assert r["total_tokens"] == "87" and r["cache_read_input_tokens"] == "70"
    assert r["total_cost_usd"] == "not_reported" and r["cost_status"] == "not_reported"
    assert r["start"] and r["end"] and float(r["elapsed_s"]) >= 0


def test_cost_copied_when_present_and_exit_code_kept(tmp_path):
    p, rows = _run(tmp_path, WITH_COST, code=7)
    assert p.returncode == 7
    r = rows[0]
    assert r["exit_code"] == "7"
    assert r["total_cost_usd"] == "0.25" and r["total_cost_usd_ticks"] == "2500000000"
    assert r["cost_status"].startswith("reported:")


def test_non_json_output_and_append(tmp_path):
    _, rows = _run(tmp_path, "plain text\n")
    assert len(rows) == 1 and rows[0]["json_parsed"] == "no"
    _, rows = _run(tmp_path, NO_COST)
    assert len(rows) == 2  # second run appends; header written once
