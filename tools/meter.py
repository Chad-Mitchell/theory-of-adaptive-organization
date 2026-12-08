#!/usr/bin/env python3
"""Per-run cost meter: wrap a model run and append one line per run to a log outside the repo.

    python3 tools/meter.py [--label NAME] [--log PATH] -- grok -p "..." -m MODEL --output-format json

What it records (one TSV row per run, default log ~/.gtao-spend/log.tsv; override with --log or
$GTAO_SPEND_LOG):
  * start and end wall-clock time (local time with UTC offset), elapsed seconds, the command's exit code;
  * the model named by -m/--model on the command line, and the model keys of `modelUsage` in the output;
  * the session id, stop reason, num_turns, duration_ms, and the token counts in `usage`
    (input_tokens, cache_read_input_tokens, cache_creation_input_tokens, output_tokens,
    reasoning_tokens, total_tokens), copied as the JSON output reports them.

What it cannot record: a credit or money figure. The grok CLI (2.0.9) documents `total_cost_usd`,
`total_cost_usd_ticks` and `modelUsage.*.costUSD` in its headless JSON, but says they "appear only when
the server reported a complete cost" and that pool/OAuth paths often omit them. None of the saved grok
JSON outputs of 8 Dec 2026 checked here (astra gpt-6.2-astra and grok-4.7 runs) contained any cost field,
and `grok usage <session>` for those sessions reported none either. So this meter copies a cost field
only when the output actually has it, and otherwise writes the literal `not_reported` (never 0, never an
estimate). Credit balances are not in the CLI output; they come from the subscription-usage report.

The wrapped command's stdout is passed through unchanged, so it can still be redirected to a file.
Its stderr is passed through too. The meter itself never fails the run: if logging fails it says so on
stderr and exits with the command's exit code.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time

COLUMNS = [
    "start", "end", "elapsed_s", "label", "exit_code", "model_arg", "models_in_output",
    "session_id", "stop_reason", "num_turns", "duration_ms",
    "input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens",
    "output_tokens", "reasoning_tokens", "total_tokens",
    "total_cost_usd", "total_cost_usd_ticks", "cost_status", "json_parsed", "command",
]
NOT_REPORTED = "not_reported"
USAGE_KEYS = ["input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens",
              "output_tokens", "reasoning_tokens", "total_tokens"]


def default_log():
    return os.environ.get("GTAO_SPEND_LOG") or os.path.join(os.path.expanduser("~"), ".gtao-spend", "log.tsv")


def model_arg(cmd):
    for i, a in enumerate(cmd):
        if a in ("-m", "--model") and i + 1 < len(cmd):
            return cmd[i + 1]
        if a.startswith("--model="):
            return a.split("=", 1)[1]
    return ""


def parse_json(text):
    """Return the result object from stdout, or None. Accepts one object, or the last JSON object line."""
    text = text.strip()
    if not text:
        return None
    try:
        obj = json.loads(text)
        return obj if isinstance(obj, dict) else None
    except ValueError:
        pass
    for line in reversed(text.splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                obj = json.loads(line)
                if isinstance(obj, dict):
                    return obj
            except ValueError:
                continue
    return None


def _clean(v):
    s = "" if v is None else str(v)
    return s.replace("\t", " ").replace("\n", " ").replace("\r", " ")


def row_from(obj, cmd, start, end, elapsed, exit_code, label):
    row = {c: "" for c in COLUMNS}
    row.update(start=start, end=end, elapsed_s="%.3f" % elapsed, label=label,
               exit_code=str(exit_code), model_arg=model_arg(cmd), command=" ".join(cmd))
    if obj is None:
        row["json_parsed"] = "no"
        row["cost_status"] = NOT_REPORTED
        for k in ("total_cost_usd", "total_cost_usd_ticks"):
            row[k] = NOT_REPORTED
        return {k: _clean(v) for k, v in row.items()}
    row["json_parsed"] = "yes"
    row["session_id"] = obj.get("sessionId", obj.get("session_id", ""))
    row["stop_reason"] = obj.get("stopReason", "")
    for k in ("num_turns", "duration_ms"):
        if k in obj:
            row[k] = obj[k]
    usage = obj.get("usage") if isinstance(obj.get("usage"), dict) else {}
    for k in USAGE_KEYS:
        if k in usage:
            row[k] = usage[k]
    mu = obj.get("modelUsage") if isinstance(obj.get("modelUsage"), dict) else {}
    row["models_in_output"] = ",".join(mu.keys())
    costs = []
    if "total_cost_usd" in obj:
        row["total_cost_usd"] = obj["total_cost_usd"]
        costs.append("total_cost_usd")
    else:
        row["total_cost_usd"] = NOT_REPORTED
    if "total_cost_usd_ticks" in obj:
        row["total_cost_usd_ticks"] = obj["total_cost_usd_ticks"]
        costs.append("total_cost_usd_ticks")
    else:
        row["total_cost_usd_ticks"] = NOT_REPORTED
    if not costs and any(isinstance(v, dict) and "costUSD" in v for v in mu.values()):
        costs.append("modelUsage.costUSD")
    if costs:
        partial = obj.get("cost_is_partial") is True or obj.get("usage_is_incomplete") is True
        row["cost_status"] = ("partial:" if partial else "reported:") + ",".join(costs)
    else:
        row["cost_status"] = NOT_REPORTED
    return {k: _clean(v) for k, v in row.items()}


def append_row(path, row):
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    new = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", encoding="utf-8") as f:
        if new:
            f.write("\t".join(COLUMNS) + "\n")
        f.write("\t".join(row[c] for c in COLUMNS) + "\n")


def now_iso():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Wrap a model run and log one line with its timing, exit code and reported usage.")
    ap.add_argument("--label", default="", help="short name for the run")
    ap.add_argument("--log", default=default_log(), help="TSV log path (default ~/.gtao-spend/log.tsv)")
    ap.add_argument("cmd", nargs=argparse.REMAINDER, help="-- followed by the command to run")
    args = ap.parse_args(argv)
    cmd = args.cmd[1:] if args.cmd and args.cmd[0] == "--" else args.cmd
    if not cmd:
        ap.error("give the command after --")
    start, t0 = now_iso(), time.monotonic()
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE)
        out, code = proc.stdout, proc.returncode
    except FileNotFoundError:
        out, code = b"", 127
        print("meter: command not found: %s" % cmd[0], file=sys.stderr)
    elapsed = time.monotonic() - t0
    end = now_iso()
    sys.stdout.buffer.write(out)
    sys.stdout.buffer.flush()
    obj = parse_json(out.decode("utf-8", errors="replace"))
    row = row_from(obj, cmd, start, end, elapsed, code, args.label)
    try:
        append_row(args.log, row)
        print("meter: logged to %s (exit %s, cost %s)" % (args.log, code, row["cost_status"]), file=sys.stderr)
    except OSError as e:
        print("meter: could not write log %s: %s" % (args.log, e), file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
