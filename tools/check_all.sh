#!/usr/bin/env bash
# check_all.sh: one launcher for the checks that already exist. It adds none.
#   tools/check_all.sh            quick: the fast checks (about a minute, no Lean)
#   tools/check_all.sh --full     quick, then `python3 -m pytest -q tools`, which includes the Lean build
# Run it from anywhere; it changes into the repo root. Exit 0 = every step passed.
# The quick steps are the lines of tools/premerge_checks.txt (the merge gate's own list, without a PR body) plus the
# claim check and the generated claim index. The full step is the rest of the gate, one pytest over every tools/test_*.py.
# The Lean build runs only in the dedicated checkout /tmp/gtao-lean (tools/test_lean.py keeps it on this commit and
# compares the audit count with formal/lean/AUDIT.json); do not run lake in an ordinary clone.
set -uo pipefail
cd "$(dirname "$0")/.."
MODE=quick
case "${1:-}" in
  "" | --quick) ;;
  --full) MODE=full ;;
  *) echo "usage: tools/check_all.sh [--quick|--full]"; exit 2 ;;
esac
FAILED=()
run() {
  echo "== $*"
  if ! "$@"; then FAILED+=("$*"); fi
}
while IFS= read -r line; do
  [[ -z "$line" || "$line" == \#* ]] && continue
  cmd="${line//\$PRARGS/}"
  # shellcheck disable=SC2086
  run $cmd
done < tools/premerge_checks.txt
run python3 tools/check_claims.py
run python3 tools/gen_claim_index.py --check
if [[ "$MODE" == full ]]; then
  run python3 -m pytest -q tools
fi
echo
if [[ ${#FAILED[@]} -gt 0 ]]; then
  echo "check_all: FAILED (${#FAILED[@]}):"
  printf '  %s\n' "${FAILED[@]}"
  exit 1
fi
echo "check_all: OK ($MODE)"
