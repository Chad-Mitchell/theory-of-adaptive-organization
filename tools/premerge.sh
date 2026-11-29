#!/usr/bin/env bash
# premerge.sh: the whole gate, on a fresh clone, at one exact commit (process/PREREG_GATE.md section 2). Writes
# $GTAO_PREMERGE_DIR/<sha>.ok only when every job exits 0 and none says PARTIAL; tools/merge.sh refuses a head
# without that file.
#
#   tools/premerge.sh <PR-number> [--expect <SHA>]
#                                        the PR's live head, its body for the closing-keyword check. GitHub's API
#                                        can lag a push by seconds, so the head is used only once gh pr view agrees
#                                        with the branch ref itself (git ls-remote) and with --expect if given (the
#                                        sha just pushed); until then it waits, and after GTAO_HEAD_WAIT seconds
#                                        (default 180) it stops with exit 2. It never checks a head it has not confirmed.
#   tools/premerge.sh --sha <SHA>        any commit reachable from the remote (for example the new main after a merge)
#
# Jobs: every line of tools/premerge_checks.txt in the commit being checked, plus one pytest per tools/test_*.py,
# run side by side (GTAO_JOBS at a time, default the CPU count), each at nice 19 with one BLAS thread, a fixed
# environment, its own checkout of the commit and its own scratch folder (TMPDIR and pytest's basetemp).
# Reuse: each job runs under strace, and tools/premerge_cache.py (beside this script, never the copy under test)
# stores a passing job's inputs: every path its processes read, listed (names and entry types), ran or found absent,
# each folder a ".." stepped out of, and the #! and ELF interpreters the kernel loaded. A later run reuses that PASS
# only for the same command and environment with every traced input unchanged; otherwise the job runs. The clock,
# randomness and CPU count are not inputs: a job whose result depends on them could reuse a stale PASS.
# A test file with a line starting "# premerge: untraced" (it needs ptrace itself) always runs. GTAO_PREMERGE_CACHE=0,
# a missing strace, or a premerge that is itself traced turns reuse off: every job runs.
# Each run has its own clone in $GTAO_PREMERGE_DIR/runs/<pid> and removes it on exit; a run directory whose
# process is gone is removed by the next run. There is no shared lock and nothing in /tmp. The Lean build holds
# a lock on /tmp/gtao-lean itself (tools/test_lean.py).
#
# Environment: GTAO_REPO_URL, GTAO_PREMERGE_DIR (default ~/.gtao-premerge), GTAO_GH (default gh), GTAO_REPO_SLUG,
# GTAO_JOBS, GTAO_HEAD_WAIT, GTAO_PREMERGE_CACHE (0: run every job), GTAO_PREMERGE_CHECKS (a newline-separated
# list that replaces every job; for tests only).
set -uo pipefail
REPO_URL="${GTAO_REPO_URL:-https://github.com/Chad-Mitchell/theory-of-adaptive-organization.git}"
OKDIR="${GTAO_PREMERGE_DIR:-$HOME/.gtao-premerge}"
GH="${GTAO_GH:-gh}"
SLUG="${GTAO_REPO_SLUG:-Chad-Mitchell/theory-of-adaptive-organization}"
JOBS="${GTAO_JOBS:-$(nproc)}"
HERE="$(cd "$(dirname "$0")" && pwd)"
CACHE="$OKDIR/cache"; USE_CACHE=1
[[ "${GTAO_PREMERGE_CACHE:-1}" == 0 ]] && USE_CACHE=0
command -v strace > /dev/null || USE_CACHE=0
[[ "$(sed -n 's/^TracerPid:[[:space:]]*//p' /proc/self/status)" == 0 ]] || USE_CACHE=0   # strace cannot nest
# Each process used to start about 8 BLAS/OMP threads; several at once oversubscribed the box (THREAD-OVERSUB-1).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PR=""; SHA=""; EXPECT=""
case "${1:-}" in
  --sha) SHA="${2:?--sha needs a commit}";;
  ''|-h|--help) sed -n '2,/^set -uo/p' "$0" | sed '$d'; exit 2;;
  *) PR="$1"; [[ "$PR" =~ ^[0-9]+$ ]] || { echo "premerge: PR must be a number"; exit 2; }
     if [[ -n "${2:-}" ]]; then
       [[ "$2" == --expect && "${3:-}" =~ ^[0-9a-f]{7,40}$ ]] || { echo "premerge: usage: premerge.sh <PR> [--expect <SHA>]"; exit 2; }
       EXPECT="$3"
     fi;;
esac
RUNS="$OKDIR/runs"; mkdir -p "$RUNS"
for d in "$RUNS"/*; do [[ -d "$d" && ! -d "/proc/${d##*/}" ]] && rm -rf "$d"; done   # runs whose process is gone
WORK="$RUNS/$$"; rm -rf "$WORK"; mkdir -p "$WORK"
set -m   # each job gets its own process group, so an interrupt can stop the whole job tree
# SIGKILL of this script cannot reap those groups safely (a stale pgid could already be reused).
trap 'for p in $(jobs -p); do kill -TERM -- "-$p" 2>/dev/null; done; rm -rf "$WORK"' EXIT
trap 'exit 130' INT; trap 'exit 143' TERM; trap 'exit 129' HUP
if [[ -n "$PR" ]]; then
  # The head is confirmed, never assumed (#334, 29 Nov 2026: a run started seconds after a push checked the
  # previous head): gh's headRefOid must equal the branch ref on the remote, and --expect when given.
  WAITMAX="${GTAO_HEAD_WAIT:-180}"; t0=$SECONDS
  while :; do
    SHA="$("$GH" pr view "$PR" -R "$SLUG" --json headRefOid -q .headRefOid)" || { echo "premerge: cannot read the head of #$PR"; exit 2; }
    BR="$("$GH" pr view "$PR" -R "$SLUG" --json headRefName -q .headRefName)" || { echo "premerge: cannot read the branch of #$PR"; exit 2; }
    REF="$(git ls-remote "$REPO_URL" "refs/heads/$BR" | cut -f1)"
    [[ -n "$REF" ]] || REF="$(git ls-remote "$REPO_URL" "refs/pull/$PR/head" | cut -f1)"
    [[ -n "$REF" ]] || { echo "premerge: cannot read the branch $BR of #$PR from $REPO_URL"; exit 2; }
    if [[ "$SHA" == "$REF" && ( -z "$EXPECT" || "$SHA" == "$EXPECT"* ) ]]; then break; fi
    if (( SECONDS - t0 >= WAITMAX )); then
      echo "premerge: REFUSED. Stale head: GitHub says #$PR is at $SHA, the branch $BR is at $REF${EXPECT:+, expected $EXPECT}; still different after ${WAITMAX}s. Nothing was checked."
      exit 2
    fi
    echo "premerge: waiting for #$PR's head to settle (gh $SHA, branch $REF${EXPECT:+, expected $EXPECT})"; sleep 2
  done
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
CHECKS=(); NAMES=(); declare -A UNTRACED=()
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
    CHECKS+=("python3 -m pytest -q -p no:cacheprovider --basetemp $WORK/job/${#CHECKS[@]}/pt $t"); NAMES+=("pytest $t")
    grep -q '^# premerge: untraced' "$t" && UNTRACED[$((${#CHECKS[@]} - 1))]=1
  done
fi
mkdir -p "$WORK/out" "$WORK/trace"
# Each job sees only these variables (so a reused PASS was earned in the same environment) and its own scratch.
ENVV=(); for v in PATH HOME USER LOGNAME LANG LC_ALL TZ OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS \
  NUMEXPR_NUM_THREADS GTAO_LEAN_DIR GIT_CONFIG_COUNT GIT_CONFIG_KEY_0 GIT_CONFIG_VALUE_0; do
  [[ -n "${!v+x}" ]] && ENVV+=("$v=${!v}"); done
ENVV+=(PYTHONDONTWRITEBYTECODE=1)
JOBSFILE="$WORK/jobs.jsonl"; : > "$JOBSFILE"
jobline() {   # one JSON line per job for tools/premerge_cache.py
  python3 -c 'import json,sys; a=sys.argv; e=dict(x.split("=",1) for x in a[10:])
print(json.dumps(dict(i=int(a[1]),name=a[2],cmd=a[3],repo=a[4],tree=a[5],work=a[6],job=a[7],out=a[8],trace=a[9] or None,env=e)))' "$@"
}
for i in "${!CHECKS[@]}"; do
  [[ -z "${CHECKS[$i]}" ]] && continue
  mkdir -p "$WORK/job/$i/scratch"
  tr="$WORK/trace/$i/t"; [[ "$USE_CACHE" == 1 && -z "${UNTRACED[$i]:-}" ]] || tr=""
  jobline "$i" "${NAMES[$i]}" "${CHECKS[$i]}" "$WORK/repo" "$WORK/job/$i/tree" "$WORK" "$WORK/job/$i" "$WORK/out/$i" "$tr" \
    "${ENVV[@]}" "TMPDIR=$WORK/job/$i/scratch" >> "$JOBSFILE"
done
if [[ "$USE_CACHE" == 1 ]]; then
  python3 "$HERE/premerge_cache.py" lookup "$CACHE" "$JOBSFILE" || echo "premerge: cache lookup failed; every job runs"
fi
declare -A HIT=()   # decided here, before any job runs; a job cannot add to it
for i in "${!CHECKS[@]}"; do
  [[ -f "$WORK/out/$i.hit" ]] && HIT[$i]="$(python3 -c 'import json,sys; h=json.load(open(sys.argv[1])); print("%s from %s" % (h["entry"], h["sha"][:7]))' "$WORK/out/$i.hit")"
done
T0=$(date +%s)
for i in "${!CHECKS[@]}"; do
  c="${CHECKS[$i]}"; [[ -z "$c" ]] && continue
  [[ -n "${HIT[$i]:-}" ]] && continue
  while (( $(jobs -rp | wc -l) >= JOBS )); do wait -n; done
  ST=(); [[ "$USE_CACHE" == 1 && -z "${UNTRACED[$i]:-}" ]] && mkdir -p "$WORK/trace/$i" && \
    ST=(strace -ff -xx -y -s 8192 --seccomp-bpf -qq -o "$WORK/trace/$i/t" \
        -e trace=%file,%process,%network,getdents,getdents64,fchdir,flistxattr,fgetxattr,io_uring_setup,io_uring_enter,io_uring_register)
  # Each job runs in its own checkout of $SHA (objects shared with the reference clone, which no job touches), so
  # no job sees another's writes and the cache can read every tree path's starting state in the reference.
  ( { git clone -q --shared --no-checkout "$WORK/repo" "$WORK/job/$i/tree" &&
      git -C "$WORK/job/$i/tree" fetch -q "$WORK/repo" "+refs/remotes/origin/*:refs/remotes/origin/*" &&
      git -C "$WORK/job/$i/tree" checkout -q --detach "$SHA"; } > "$WORK/out/$i" 2>&1 \
      || { echo "premerge: could not make the job's checkout" >> "$WORK/out/$i"; echo 98 > "$WORK/out/$i.rc"; exit; }
    cd "$WORK/job/$i/tree" || exit
    date +%s%N > "$WORK/out/$i.start"; s=$SECONDS
    nice -n 19 env -i "${ENVV[@]}" "TMPDIR=$WORK/job/$i/scratch" "${ST[@]}" bash -c "$c" < /dev/null > "$WORK/out/$i" 2>&1
    echo $? > "$WORK/out/$i.rc"; echo $((SECONDS - s)) > "$WORK/out/$i.sec"
    cd "$WORK" && rm -rf "$WORK/job/$i/tree" ) &
done
wait
FAILED=0; LOG="$WORK/log.txt"; : > "$LOG"; n=0; reused=0
for i in "${!CHECKS[@]}"; do
  [[ -z "${CHECKS[$i]}" ]] && continue
  n=$((n + 1)); rc="$(cat "$WORK/out/$i.rc" 2>/dev/null || echo 99)"; status=PASS; name="${NAMES[$i]}"
  if [[ -n "${HIT[$i]:-}" ]]; then
    reused=$((reused + 1)); name="$name [reused ${HIT[$i]}]"
  elif [[ "$rc" != 0 ]]; then status="FAIL (exit $rc)"; FAILED=1
  elif grep -q "RESULT: PARTIAL" "$WORK/out/$i"; then status="FAIL (PARTIAL)"; FAILED=1
  else name="$name [$(cat "$WORK/out/$i.sec" 2>/dev/null)s]"; fi
  printf '%-90s %s\n' "$name" "$status" | tee -a "$LOG"
  if [[ "$status" != PASS ]]; then echo "    $ ${CHECKS[$i]}"; tail -n 25 "$WORK/out/$i" | sed 's/^/    /'; fi
done
echo "premerge: $(grep -c ' PASS$' "$LOG") of $n jobs passed ($reused reused, $((n - reused)) run; jobs took $(( $(date +%s) - T0 )) s, whole run $SECONDS s)"
if [[ "$USE_CACHE" == 1 ]]; then   # store the traced passes; a failure here never changes the result
  python3 - "$JOBSFILE" "${!HIT[@]}" > "$WORK/jobs.done.jsonl" <<'PY' || true
import json, os, sys
hits = set(int(x) for x in sys.argv[2:])
for l in open(sys.argv[1]):
    j = json.loads(l); o = j["out"]
    if j["i"] in hits:
        continue
    j["rc"] = int(open(o + ".rc").read().strip() or 99) if os.path.exists(o + ".rc") else 99
    j["partial"] = os.path.exists(o) and "RESULT: PARTIAL" in open(o, errors="replace").read()
    j["start_ns"] = int(open(o + ".start").read()) if os.path.exists(o + ".start") else 0
    j["seconds"] = int(open(o + ".sec").read()) if os.path.exists(o + ".sec") else None
    print(json.dumps(j))
PY
  GTAO_CACHE_SHA="$SHA" GTAO_CACHE_PR="${PR:-none}" python3 "$HERE/premerge_cache.py" record "$CACHE" "$WORK/jobs.done.jsonl" \
    > "$WORK/cache.log" 2>&1 || echo "premerge: cache record failed (result unchanged)"
  tail -n 1 "$WORK/cache.log"; grep -c 'not stored' "$WORK/cache.log" | sed 's/^/premerge cache: jobs not stored: /'
  cp "$WORK/cache.log" "$OKDIR/cache-$SHA.log" 2>/dev/null || true
fi
if (( FAILED )); then
  echo "premerge: RESULT: FAIL at $SHA (no .ok written)"; exit 1
fi
# Complete or absent: written beside the target and renamed only now, with the job count in the header so merge.sh
# can tell a whole file from a cut one.
{ echo "sha $SHA"; echo "pr ${PR:-none}"; echo "date $(date -Iseconds)"; echo "checks $(wc -l < "$LOG" | tr -d ' ')"; echo "reused $reused"; cat "$LOG"; } > "$OKDIR/.$SHA.$$.tmp" \
  && mv "$OKDIR/.$SHA.$$.tmp" "$OKDIR/$SHA.ok"
echo "premerge: RESULT: PASS at $SHA; wrote $OKDIR/$SHA.ok"
