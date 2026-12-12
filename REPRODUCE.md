# Reproduce the checks

One launcher runs the checks that already exist. It adds none. Run everything from a clone of this repository with Python 3.13 (`pip install -r requirements.txt` installs the versions under which the checks pass).

| What you want | Command | Time |
|---|---|---|
| The fast checks: text, locks, hypothesis sentence, claim statuses, claim index | `tools/check_all.sh` | a few minutes |
| Everything the merge gate runs, including the Lean build | `tools/check_all.sh --full` | tens of minutes on one CPU |
| The Lean proofs alone | `python3 -m pytest -q tools/test_lean.py` | longer on a first build (Mathlib cache) |
| One theorem file's own tests | `python3 -m pytest -q tools/test_<name>.py` | seconds to minutes |
| The maintainer's gate on a fresh clone of a PR or commit | `tools/premerge.sh <PR>` or `tools/premerge.sh --sha <SHA>` | needs `gh` and network access |

## What each step checks

- **Text and locks.** `tools/gate.py`, `tools/verify_locks.py`, `tools/check_consistency.py`, `tools/facts.py --check`, `tools/check_figures.py` and `tools/check_post_links.py` are the lines of [`tools/premerge_checks.txt`](tools/premerge_checks.txt), the merge gate's own list. They check that [`CORE.md`](CORE.md)`:7` and [`README.md`](README.md)`:7` are the same hypothesis sentence, that every hash lock verifies and `THEORY.md` is unchanged, that each preregistration was committed before the results beside it, that statuses and counts match their sources, and that the registered figures rebuild.
- **Claims.** `tools/check_claims.py` checks the headline ledger in [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md). `tools/gen_claim_index.py --check` fails when the generated [claim index](measurement/CLAIM_INDEX.md) no longer matches that ledger. Rewrite the index with `python3 tools/gen_claim_index.py`; never edit it by hand.
- **Tests behind stated claims** (`--full`). `python3 -m pytest -q tools` runs one test file per result, among them the selection solver behind [the unified theorem](theory/UNIFIED_THEOREM.md) and the Lean build.
- **Lean.** [`tools/test_lean.py`](tools/test_lean.py) builds `formal/lean/` in a dedicated checkout at `/tmp/gtao-lean` (set `GTAO_LEAN_DIR` to move it; the Mathlib cache takes several GB), rejects `sorry`, `axiom` and similar tokens, and checks the audit's declaration count against [`formal/lean/AUDIT.json`](formal/lean/AUDIT.json). Without Lean it fails with "Lean NOT checked"; it never passes without building. Do not run `lake` in an ordinary clone. What Lean covers is in [`formal/lean/README.md`](formal/lean/README.md).

## Worked examples with their own commands

- Finite design solver: `python3 -B theory/design-solver-2026-12-08/code/examples.py` and `python3 -m pytest -q tools/test_design_solver.py` ([note](theory/design-solver-2026-12-08/NOTE.md)).
- Compact solver for large builds: [reproduction steps](theory/design-large-2026-12-08/NOTE.md#evidence-and-reproduction).
- Earlier checks and the repository guide: [`theory/unified-2026-12-05/READING_NOTES.md`](theory/unified-2026-12-05/READING_NOTES.md#how-to-check-it).

## Not part of the accepted evidence

Anything under `archive/` is history. Scripts under `records/` reproduce the frozen results beside them; they are not run by the gate and may need extra packages (see `requirements.txt`). A check that is not in this file or in `tools/premerge_checks.txt` is exploratory.
