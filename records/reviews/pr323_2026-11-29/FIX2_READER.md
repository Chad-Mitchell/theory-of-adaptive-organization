*Record copy, added 29 Nov 2026. This is the independent delta reader's file for PR #323 (head f3e8218, outcome PASS). It is unchanged except for these edits: (1) banned words written as allowed words because `tools/banned_words.py` scans added files under `records/reviews/`: "Verdict" written "Result" on source line 5, and the list of banned words on source line 50 replaced by "no banned wording"; (2) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names, the reader's scratch scripts, logs and outputs named below are not in the repository. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

# Independent delta re-read: PR #323 R1 fix and nits

Reader: independent delta reader (did not write the PR, the fix, or the earlier reads). Live head confirmed `f3e82188c5964b75ec62570c9276989d32924c4f` (`gh pr view 323`: state OPEN, MERGEABLE, `headRefOid` matches; `git ls-remote` on `refs/heads/nesting-time-2026-11-28` and `refs/pull/323/head` both match). Previous BLOCK head: `972c98314d8a7a71caec053ec02485eabf665425`. Base is now `main` `c7791b1e3975bf840716b06f5b15ab2186438434`. Fresh clone `pr323-fix2-reader-clone` (deleted after). Diffs read in full: `git diff 972c983 0c44502` and the merge commit `f3e8218` (parents `0c44502` + `c7791b1`). Not merged; branch not edited; nothing pushed or commented.

## Result: PASS

R1 is closed. The three nits are in place and correct. The helper was pushed before the full run (`PREREG_GATE.md:27`, independently confirmed by the GitHub activity API). The merge of `main` is clean. Toy and full reruns are byte-identical to the committed outputs. Premerge at this head: PASS, 98 of 98 jobs.

## R1 (the blocker): closed

`process/PROCESS.md` §2 and `process/VOCABULARY.md:118`: `'law'` only inside the labelled hypothesis sentence (or a prior-art/physics name) for new or maintained text.

- `git diff -U0 972c983 0c44502`: the only lines that contain "law" are the two **deleted** comments, `"""Exact law rho_t...` and `# (i) the tracked law moves...`.
- Those lines at `f3e8218` are `theory/nesting-2026-11-28/checks/time_checks.py:381`, `"""Exact distribution rho_t from rho_0 = pi_0; ...`, and `:524`, `# (i) the tracked distribution moves at most qbar per unit time in total variation`. `rg -i law` on `time_checks.py` at this head: none.
- `git diff -U0 origin/main HEAD` of the whole PR: the only added line that contains "law" is `theory/nesting-2026-11-28/TIME.md:5`, the hypothesis sentence, `The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.` It is byte-identical on every commit of this branch from `c4089f9` through `f3e8218` (sha256 of the line `de8f959b2243dc0b0d2e8997d77686cd1be56e100cff579328844340d75b4fc5`). Allowed.
- The "law" hits in `git diff 0c44502 f3e8218` are all from `main` (Jacobson route, area-law names, the hypothesis sentence already on `main`). They are not from this fix. The other "law"s under `checks/` that the prior re-read left for a later sweep (`concentration_checks.py`, `nest_checks.py`, `nest_lib.py`) remain on `main` and are still not in this PR's hunks versus `main`.

`checks/SHA256SUMS_time` was refreshed with the helper. The hash of `time_checks.py` is `42b1acf665774c46d431df6eb01fcd140ea9156fb0ee988049881a6e2cab3bad` at `13978aa`, at `0c44502`, and at `f3e8218`.

## Nits

**Nit 1, Hajek converse wording.** `TIME.md:94` now ends: "wells of depth at most \(c\) are still left" (was "wells shallower than \(c\)"). Under Hajek 1988 Thm 1, a cup of depth \(d\) is left iff \(\sum e^{-d\gamma_k}=\infty\), which for \(\gamma_k=\log(k+1)/c\) is \(d\le c\). Depth equal to \(c\) is left; the new wording is exact. TIME.md is 190 lines at every commit from `c4089f9` through `f3e8218`; this is a one-line wording change, so the seven ledger anchors (`:42`, `:60`, `:86`, `:102`, `:124`, `:132`, `:144`) still land on the named headings.

**Nit 2, NEST-ESCAPE points at (E1).** At `0c44502` the row is `measurement/CLAIM_MAP_v2.md:1059`; after the merge, at `f3e8218`, it is `:1060`. The phrase is now "under C3, the (E1) condition for Phi(M^{1/2}y), Morse conditions and a unique index-one saddle". Morse conditions are kept. The TIME.md:60 anchor is unchanged and still lands on Theorem T1.

**Nit 3, single-party qbar assertion.** `t4_speed` uses `q_path` (`time_checks.py:346-354`), a single party on the 9-state path `PHI_PATH`, default clock `u=1.0`, neighbours `i±1`, so \(\delta=2\). The check at `:521-523` is now `r["qbar"] <= qbar + 1e-12 and r["qbar"] > clock_sum` with `qbar = 1.0 * 2` and `clock_sum = 1.0`, the same form as the nested check at `:502` (`qmax <= bound + 1e-12 and qmax > sum(clocks)`, clocks 1 and 5, degrees 2 and 2). Observed `qbar=2`, which is `> 1 = \sum u` and equals the per-edge bound (tight on an interior vertex with both edges accepted). The output line is `CHECK T4_qbar_per_edge_clock_bound OK observed_qbar=2 bound=2 clock_sum=1` in both `time_toy.out` and `time_checks.out`. The `1e-12` upper tolerance, the speed-limit `1e-9`, and `T4_bound_bites` (`> 0.1`) are unchanged. This is a consistency check on the already-observed qbar, not a new threshold on a scored test (the file is labelled `CONSISTENCY_CHECK` only; `PREREG_GATE.md` G2).

## `PREREG_GATE.md:27` (helper before full)

| SHA | Author time (America/New_York) | Push (GitHub activity API) | Contents |
|---|---|---|---|
| `13978aa8162a61621e06dfb06f8a2872c650b996` | 00:13:23 EST | 00:13:24 EST (`before=972c983`, `after=13978aa`) | Helper only: `time_checks.py`, `time_toy.out`, `SHA256SUMS_time` |
| `0c44502f907c974a2514a80ce3ee7eba6bf720cf` | 00:15:52 EST | 00:15:54 EST (`before=13978aa`, `after=0c44502`) | Full `time_checks.out` plus the two prose nits. Does not touch the helper (blobs of the three helper files are identical to `13978aa` and to `f3e8218`) |
| `f3e82188c5964b75ec62570c9276989d32924c4f` | 00:15:58 EST | 00:16:38 EST (`before=0c44502`, `after=f3e8218`) | `Merge branch 'main' into nesting-time-2026-11-28` (`c7791b1`) |

The helper was on the remote for about two and a half minutes before the full-run commit was created. Order and contents match the rule. No rebase or force-push: `972c983`, `13978aa` and `0c44502` remain ancestors; the activity events are fast-forward pushes plus the merge.

## Merge of `main` (`f3e8218`)

Parents: `0c44502` and `c7791b1`. No conflict markers. The merge brings in the Jacobson route already on `main` (CLAIM_MAP row JR1 inserted at `:966`; FAILURES JR-* rows already on `main`).

- **CORE.md, README.md, THEORY.md** are blob-identical to `origin/main` (`f1308178…`, `2e387936…`, `487bce62…`). `CORE.md:7` equals `README.md:7` byte-for-byte: `**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**` No cited CORE line shifted (CORE is untouched).
- **FAILURES is append-only versus `main`.** `git diff origin/main -- process/FAILURES.md` is six insertions: the `STATIONARY-SCOPE-2` table row after the last row on `main` (now `:257`; it was `:249` at `0c44502`, as the prior re-read predicted) and the three-line block at the end (`:376-379`). Lines 1–254 of FAILURES are identical to `main`. Cited anchors are unshifted on `main`, `0c44502` and `f3e8218`: `:24` (REPO-CURRENT-1; `CLAIM_MAP_v2.md:956` still points here), `:43` (REPO-CURRENT-2 block), `:47` (the blank line cited by `FAILURES.md:162`), `:222` (PIN-SCOPE-1, also cited in the new row), `:228` (PR302-READER-1).
- **CLAIM_MAP versus `main`:** seven rows appended after `HALL-MONITOR-RECIPROCITY` (`:1058` on `main` and at HEAD). No earlier row on `main` moves. The one-line merge insertion versus `0c44502` is JR1 at `:966`, already on `main`.

`NESTING.md` is unchanged since `972c983` (the two in-place edits at `:104` and `:177` are the already-reviewed PR text).

## Banned-word wording in the changed lines

In the added lines of `972c983..0c44502`: no banned wording, no "solved" or "can't", "theory of everything", or claims of GR, QM or holography. The only "only" in that diff is the pre-existing status word `WORKED-CLASS-ONLY` on the NEST-ESCAPE row (the row was edited for the (E1) phrase; that status word was already there). In the PR versus `main`, "only" also appears in the already-reviewed `STATIONARY-SCOPE-2` quotation of the miss ("Stationary behavior only") and in the `CONSISTENCY_CHECK only` header of `time_checks.py`.

## What I re-ran (`nice 19`, `OMP/OPENBLAS/MKL/NUMEXPR=1`)

At `f3e8218`, from the fresh clone, outputs written under `pr323-fix2-reader-artifacts` (the clone was not edited).

- `time_checks.py toy` (00:36:52–00:36:55 EST): byte-identical to committed `checks/time_toy.out`. sha256 `cc1eaec55157db088825a88cc4a1b5c0c72a9718b9f3d9fa8fc94ed4c847768b`. `FAILS 0`.
- Full `time_checks.py` (00:37:00–00:37:57 EST): byte-identical to committed `checks/time_checks.out`. sha256 `4bdeddb964db4e57d85ccbfbd4efa1d7bc93ea94bf1d4e7a112334ce05b6e9de`. `FAILS 0`. The T4 line is `observed_qbar=2 bound=2 clock_sum=1`.
- `sha256sum -c checks/SHA256SUMS_time` passes (`time_checks.py` and `time_toy.out`).
- Versus `972c983`, each `.out` file differs by exactly that one T4 output field (`clock_sum=1`); every other line is unchanged.

**Premerge, run by me, unpiped:** `tools/premerge.sh 323` at `f3e8218`, 00:38:21–00:52:56 EST, **PASS, 98 of 98 jobs**. It wrote `f3e82188c5964b75ec62570c9276989d32924c4f.ok` (header: `sha f3e8218…`, `pr 323`, `date 2026-11-29T00:52:56-05:00`, `checks 98`). Log: `pr323-fix2-reader-premerge-f3e8218.log`. I did not pipe the script to `head` and I did not delete `gtao-premerge.lock` (a leftover from 28 Nov, 12:03 EST; the current `premerge.sh` does not use it). Premerge's `tools/test_nesting_time_checks.py` is a second independent toy and full run of `time_checks.py` against the committed outputs; it passed. Lean was not recompiled by me outside premerge; this fix does not touch Lean. I did not start a Lean build outside `gtao-lean`.

## Non-blocking

None that I would ask to change before merge. `clock_sum = 1.0` is written as a literal rather than taken from `q_path`'s `u`; it matches the default and the comment, and the output is consistent.
