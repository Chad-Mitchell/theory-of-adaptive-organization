#!/usr/bin/env bash
# premerge.sh: the whole gate, on a fresh clone, at one exact commit (process/PREREG_GATE.md section 2). Writes
# $GTAO_PREMERGE_DIR/<sha>.ok only when every job exits 0 and none says PARTIAL; tools/merge.sh refuses a head
# without that file.
#
#   tools/premerge.sh <PR-number>        the PR's live head (gh pr view), its body for the closing-keyword check
#   tools/premerge.sh --sha <SHA>        any commit reachable from the remote (for example the new main after a merge)
#
# Jobs: every line of tools/premerge_checks.txt in the commit being checked, plus one pytest per tools/test_*.py,
# run side by side (GTAO_JOBS at a time, default the CPU count), each at nice 19 with one BLAS thread.
# Each run has its own clone in $GTAO_PREMERGE_DIR/runs/<pid> and removes it on exit; a run directory whose
# process is gone is removed by the next run. There is no shared lock and nothing in /tmp. The Lean build holds
# a lock on /tmp/gtao-lean itself (tools/test_lean.py).
#
# Environment: GTAO_REPO_URL, GTAO_PREMERGE_DIR (default ~/.gtao-premerge), GTAO_GH (default gh), GTAO_REPO_SLUG,
# GTAO_JOBS, GTAO_PREMERGE_CHECKS (a newline-separated list that replaces every job; for tests only).
set -uo pipefail
REPO_URL="${GTAO_REPO_URL:-https://github.com/Chad-Mitchell/theory-of-adaptive-organization.git}"
OKDIR="${GTAO_PREMERGE_DIR:-$HOME/.gtao-premerge}"
GH="${GTAO_GH:-gh}"
SLUG="${GTAO_REPO_SLUG:-Chad-Mitchell/theory-of-adaptive-organization}"
JOBS="${GTAO_JOBS:-$(nproc)}"
# Each process used to start about 8 BLAS/OMP threads; several at once oversubscribed the box (THREAD-OVERSUB-1).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PR=""; SHA=""
case "${1:-}" in
  --sha) SHA="${2:?--sha needs a commit}";;
  ''|-h|--help) sed -n 2,17p "$0"; exit 2;;
  *) PR="$1"; [[ "$PR" =~ ^[0-9]+$ ]] || { echo "premerge: PR must be a number"; exit 2; };;
esac
RUNS="$OKDIR/runs"; mkdir -p "$RUNS"
for d in "$RUNS"/*; do [[ -d "$d" && ! -d "/proc/${d##*/}" ]] && rm -rf "$d"; done   # runs whose process is gone
WORK="$RUNS/$$"; rm -rf "$WORK"; mkdir -p "$WORK"
set -m   # each job gets its own process group, so an interrupt can stop the whole job tree
# SIGKILL of this script cannot reap those groups safely (a stale pgid could already be reused).
trap 'for p in $(jobs -p); do kill -TERM -- "-$p" 2>/dev/null; done; rm -rf "$WORK"' EXIT
trap 'exit 130' INT; trap 'exit 143' TERM; trap 'exit 129' HUP
if [[ -n "$PR" ]]; then
  SHA="$("$GH" pr view "$PR" -R "$SLUG" --json headRefOid -q .headRefOid)" || { echo "premerge: cannot read the head of #$PR"; exit 2; }
  "$GH" pr view "$PR" -R "$SLUG" --json body -q .body > "$WORK/body.md" || exit 2
fi
[[ "$SHA" =~ ^[0-9a-f]{7,40}$ ]] || { echo "premerge: bad commit '$SHA'"; exit 2; }
git clone -q "$REPO_URL" "$WORK/repo" || exit 2
cd "$WORK/repo" || exit 2
if [[ -n "$PR" ]]; then git fetch -q origin "pull/$PR/head" 2>/dev/null || true; fi
git checkout -q --detach "$SHA" 2>/dev/null || { git fetch -q origin "$SHA" && git checkout -q --detach "$SHA"; } || {
  echo "premerge: $SHA not found"; exit 2; }
SHA="$(git rev-parse HEAD)"
echo "premerge: $SHA${PR:+ (#$PR)} on a fresh clone, $JOBS jobs at a time"
CHECKS=(); NAMES=()
if [[ -n "${GTAO_PREMERGE_CHECKS:-}" ]]; then
  mapfile -t CHECKS <<< "$GTAO_PREMERGE_CHECKS"; NAMES=("${CHECKS[@]}")
else
  PRARGS=""; [[ -n "$PR" ]] && PRARGS="--pr $PR --body-file $WORK/body.md"
  [[ -f tools/premerge_checks.txt ]] || { echo "premerge: $SHA has no tools/premerge_checks.txt"; exit 2; }
  while IFS= read -r line; do
    [[ -z "${line// }" || "$line" == \#* ]] && continue
    CHECKS+=("${line//\$PRARGS/$PRARGS}"); NAMES+=("$line")
  done < tools/premerge_checks.txt
  shopt -s nullglob
  for t in tools/test_*.py; do
    CHECKS+=("python3 -m pytest -q -p no:cacheprovider --basetemp $WORK/pt/${t##*/} $t"); NAMES+=("pytest $t")
  done
fi
mkdir -p "$WORK/out" "$WORK/pt"
for i in "${!CHECKS[@]}"; do
  c="${CHECKS[$i]}"; [[ -z "$c" ]] && continue
  while (( $(jobs -rp | wc -l) >= JOBS )); do wait -n; done
  ( nice -n 19 bash -c "$c" > "$WORK/out/$i" 2>&1; echo $? > "$WORK/out/$i.rc" ) &
done
wait
FAILED=0; LOG="$WORK/log.txt"; : > "$LOG"; n=0
for i in "${!CHECKS[@]}"; do
  [[ -z "${CHECKS[$i]}" ]] && continue
  n=$((n + 1)); rc="$(cat "$WORK/out/$i.rc" 2>/dev/null || echo 99)"; status=PASS
  if [[ "$rc" != 0 ]]; then status="FAIL (exit $rc)"; FAILED=1
  elif grep -q "RESULT: PARTIAL" "$WORK/out/$i"; then status="FAIL (PARTIAL)"; FAILED=1; fi
  printf '%-90s %s\n' "${NAMES[$i]}" "$status" | tee -a "$LOG"
  if [[ "$status" != PASS ]]; then echo "    $ ${CHECKS[$i]}"; tail -n 25 "$WORK/out/$i" | sed 's/^/    /'; fi
done
echo "premerge: $(grep -c ' PASS$' "$LOG") of $n jobs passed"
if (( FAILED )); then
  echo "premerge: RESULT: FAIL at $SHA (no .ok written)"; exit 1
fi
# Complete or absent: written beside the target and renamed only now, with the job count in the header so merge.sh
# can tell a whole file from a cut one.
{ echo "sha $SHA"; echo "pr ${PR:-none}"; echo "date $(date -Iseconds)"; echo "checks $(wc -l < "$LOG" | tr -d ' ')"; cat "$LOG"; } > "$OKDIR/.$SHA.$$.tmp" \
  && mv "$OKDIR/.$SHA.$$.tmp" "$OKDIR/$SHA.ok"
echo "premerge: RESULT: PASS at $SHA; wrote $OKDIR/$SHA.ok"
