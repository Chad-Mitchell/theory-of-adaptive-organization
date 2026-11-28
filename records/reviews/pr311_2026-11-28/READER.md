*Record copy, added 28 Nov 2026. This is the independent reader's file for PR #311. It is unchanged except for these edits: (1) box paths written `<local>/...` (the scrub convention of `process/LOCK_ERRATA.md`) on lines 5, 18, 28, 78, 89 and 100; (2) "verdict" written "result" on lines 7 and 9, because `tools/banned_words.py` scans added files under `records/reviews/`. Lines 1 and 2 (this header and a blank line) are added. The reader's scratch scripts and logs named below are not in the repository.*

# Independent second read: PR #311 (speed cost of the telegraph floor)

Reader: independent executor (not the author). Head read: `20f0b2d73f7b6942c8d8cfc1a1a2528931dd53f4`, folder `theory/speed-cost-2026-11-27/`. Fresh clone `<local>/pr311-review` (deleted after this file was written). Date: 28 Nov 2026, about 9:05 AM ET.

## Final result (recheck of `c015c57`, 28 Nov 2026, about 9:15 AM ET): **PASS**

The F1–F8 text is in and accurate, the merge with main dropped no row, locked files and CORE/README/THEORY are untouched, and the five check tools pass. Original result on `20f0b2d` (PASS, conditional on F1–F4; F5–F8 advisory) is kept below. Recheck details are at the end of this file.

No bar, hash, lock, or CORE/README/THEORY byte changed or is affected by any fix. Every number that scores a bar reproduces. The one factual error is a prose range in `RESULTS.md:14`, and the SCT1 row cites that line as its source, so it must be fixed before merge.

## What I did (all compute at nice 19, OMP/OPENBLAS/MKL/NUMEXPR threads = 1)

1. Read README.md (143 lines) and CORE.md (170 lines) in full on main `b73db4c`. Every file in the PR was read: PREREG, LOCK.txt, OUTPUTS.sha256, DEVIATIONS, gate_read, RESULTS, FINDINGS (all 199 lines), sc_lib, sc_run, sc_run_reduced, sc_score, paper_two_state, toy_checks and their outputs, findings_checks/*, and the CLAIM_MAP_v2 diff. The merge base is `f6610917` and the PR touches only the folder plus one line of `measurement/CLAIM_MAP_v2.md` (GitHub's file list agrees). `git diff main pr311` looks larger only because main moved on with #308; that is not part of the PR.
2. Byte identity: `cmp` of CORE.md, README.md and THEORY.md between `pr311` and main `b73db4c` is IDENTICAL. README:7 equals CORE:7, and PREREG.md:5 equals CORE:7 byte for byte.
3. Hashes: `sha256sum -c LOCK.txt` is 11 of 11 OK. `sha256sum -c OUTPUTS.sha256` is 6 of 6 OK. PREREG sha `dbc70a9a...aa272` equals line 1 of LOCK.txt and the one quoted at RESULTS.md:3.
4. Recomputation (`<local>/reviews/recompute311.py`) from `sc_A.json` and `sc_B.json`, independent of sc_score.py:
   - All 2,912 arm-A and 672 arm-B records: heat, error and cap violation recomputed from the stored z. All consistent. 2,874 of 2,912 admissible in arm A (n=2: 1 not ok, n=3: 31, n=4: 6), 659 of 672 in arm B.
   - Task counts match the reduced plan: per point 21 (n=2) + 151 (n=3) + 52 (n=4) = 224. 13 × 224 = 2,912 and 3 × 224 = 672.
   - **B1 HIT.** Minimum best excess is 0.0015746800 at (1000, 0.3), 7.87 times τ = 2e-4. Largest is 0.660964 at (5, 0.2).
   - **B2 HIT.** Qfrac = 0 at all 13 points. No n=3 or n=4 design has heat below the n=2 best.
   - **B3 HIT.** E(100)/E(1000) = 10.9255, 10.3810, 10.1378, 10.0606 at ε = 0.05, 0.1, 0.2, 0.3. These equal the PAPER ratios in `paper_two_state.out` and lie inside [8, 12.5].
   - **B4 HIT.** Share removed is 0.5632 at (20, 0.1), 0.5386 at (5, 0.3) and 0.5104 at (100, 0.1). E = 0.232487, 0.162301, 0.101557 at n = 2, 3, 4 at (20, 0.1).
   - The n=2 numeric optimum equals the closed form within 2e-9 relative everywhere (code gate 1 passes). PAPER table in PREREG section 2 matches `paper_two_state.out` to all printed digits.
   - Search-quality counts in RESULTS.md:21 all match: n=2 20-21 of 21, n=3 7-143 of 151, n=4 1-49 of 52. `search-limited` is at exactly the two points named, (1000, 0.2) with 2 and (1000, 0.3) with 1. Arm B: n=4 12-14 of 52, n=3 63-75 of 151.
5. Rule tools on the PR head: `tools/banned_words.py` PASS, `tools/check_claims.py` PASS, `tools/check_consistency.py` PASS (0 FAIL). A grep of the folder for banned words, "theory of everything", GR/QM/holography/forces claims finds only quoted or negated uses (DEVIATIONS:7 quotes "killed"; FINDINGS:183 says nothing here derives gravity, quantum mechanics or forces). "Law" appears only inside the hypothesis line.
6. **Independent search with my own code and seeds** (`<local>/reviews/indep/indep_search.py`; output `<local>/reviews/indep/all.out`): n=3 and n=4, both decoder classes, SLSQP, exit cap, error ≤ ε0.
   - Points: (5, 0.2), (20, 0.1), (1000, 0.3), (1000, 0.2), (100, 0.3). Starts: 40 to 150 at n=3 and 5 to 40 per class at n=4.
   - No design came out below the closed-form two-state excess. Smallest gaps are about +2e-8 at n=3 and +1e-7 to +6e-6 at n=4.
   - At (1000, 0.3) and (1000, 0.2) my n=4 best is again above the two-state value by about 3e-6 in E (0.001580 and 0.002170 against 0.001575 and 0.002167), the same pattern the author flags as `search-limited`.
   - This is corroboration, not proof, and it is the same one-sided kind of evidence. It also shows the 3e-6 n=4 shortfall is a search effect (see F1).

## Provenance and DEVIATIONS

- GitHub branch activity (`gh api .../activity`) gives push times in ET:
  - `4dabe1e` (lock) was a branch creation at 11:42:39 PM on 27 Nov.
  - `8847a97` (gate read) was pushed at 11:42:51 PM.
  - `d6c3d87` (hash fix) was pushed at 11:43:03 PM.
  - `3f0d4a4` (n=4 cut, reduced runner) was pushed at 12:17:32 AM on 28 Nov.
  - `20f0b2d` (results) was pushed at 8:53:01 AM. The PR was opened at 8:53:11 AM.
  - So the lock was pushed before any run, and the n=4 reduction was pushed about 8.6 hours before the scored result file existed. The run took 28,646 s from about 12:20 AM, so results landed near 8:17 AM. The reduction predates any scored result, as claimed.
- `LOCK.txt` still verifies, so the locked `sc_run.py` is unedited and the reduction is applied only by importing it and patching `COUNTS[4]` (`sc_run_reduced.py:79`). The start seeds are the first 25 of the locked sequence: `range(-1, cnt)` with the same `default_rng([seed, arm, pi, n, li, s])` (`sc_run.py:25,37`). The embedded start is kept. I rate the 100-to-25 cut **acceptable**:
  - It is logged before the run, changes no bar, tolerance or scoring rule, and its effect (a weaker n=4 search, hence more `search-limited` flags) is disclosed in DEVIATIONS:6 and RESULTS.md:21.
  - The consequence is that the n=4 evidence is thin. That is correctly scoped at RESULTS.md:21 and in the SCT1 row, and Qfrac = 0 at n=4 is "none found", not "none exists".
- The pre-lock leak (a toy table on the scored grid, read) is disclosed in DEVIATIONS:3 and PREREG:93, with B4 relabeled CONSISTENCY_CHECK and B2 odds restated. Acceptable. The gate read is same-agent. This is disclosed in `gate_read.md:3`, PREREG:96 and CLAIM_MAP ("gate read same-agent"). `process/PREREG_GATE.md:23` says "a separate reviewer", so this is a process shortfall that is honestly labeled, not hidden. This read is retrospective and does not change that.

## Scoping judgment: honest, with two overstatements (F2, F3)

- Honest and adequate:
  - RESULTS.md:7 says the search is one-sided and covers n ≤ 4 jump memories in a toy class.
  - RESULTS.md:21 flags the two `search-limited` points and states that n=4 did not even reach the embedded two-state design there.
  - RESULTS.md:27 says n ≥ 5 and continuous state are not shown, and that the exit cap is an assumption.
  - PREREG:78-87 lists all assumptions, and PREREG:13 records the reader's two-pole diffusion counterexample, so no wall is assumed general.
  - FINDINGS D1 and D2 are correctly scoped to the one-pole family and to a chain with geometric-mean step rate ν. I checked the new D2 hard-cap statement: ln(K/(K−v)) at v/K = 0.5 is 0.693, against 2·asinh(0.25) = 0.495. The D1 closed form J*(5) = 6.440169 checks by hand. `derive.out` shows J* minus the claimed form = 0.
  - The "0.16% to 66%" excess is the exact closed form for the symmetric copy (PAPER), not a search result. The search claim is only that nothing found beats it.
- The strict excess of the two-state copy at a finite rate is correctly classed as already on main (GENERAL_FORM_PHYSICS:66, which says "a finite affinity pays the excess"). The new content is the exit-capped comparison against n=3 and n=4. The ledger and RESULTS say so.

## SCT1 row (`measurement/CLAIM_MAP_v2.md:962`): accurate, one advisory add

Checked against the data: 0.16% and 66%, the 13 points, "scaling as 1/g", share removed 0, 51% to 56% at n=4 under the edge cap, 20/21 to 21/21 at n=2, and n=4 `search-limited` with 1/52 and 2/52 are all correct. Status "estimated", scope WORKED-CLASS-ONLY, and the "independent review pending" and "gate read same-agent" wording are consistent with the repo's definitions. `check_claims.py` passes. Its source cell `RESULTS.md:14` is the SC-B2 line (see F1). Advisory F5 below.

## Required fixes (text only)

**F1. `RESULTS.md:14` (SC-B2 outcome cell) states a wrong range and a wrong cause.** The cell says the best n=3 and n=4 heats exceed the two-state heat "by 1.2e-10 to 6.0e-8 relative ... which is the 1e-9-rate numerical floor". That range is true for n=3 only. For n=4 the relative gaps run from 1.3e-8 to 3.2e-6. They exceed 1e-7 at 6 of 13 points: 1.7e-7, 1.9e-7, 4.4e-7, 4.1e-7, plus 3.2e-6 at (1000, 0.2) and 2.5e-6 at (1000, 0.3). The PREREG assumption-3 floor is about 1e-7 (PREREG:82). The two largest are the `search-limited` points, and my independent run shows the same ~3e-6 shortfall. Replace the clause with: "n=3: 1.2e-10 to 6.0e-8 relative; n=4: 1.3e-8 to 3.2e-6 relative, the largest (2.5e-6, 3.2e-6) at the two `search-limited` points, which is search shortfall, not the 1e-9 rate floor; all within the code-gate tolerance 1e-5". This keeps Qfrac = 0 and B2 HIT unchanged.

**F2. `RESULTS.md:7`, "The outcome is Y of `PREREG.md` section 3: B1, B2 and B3 hit."** Outcome Y is defined by B1 and B2 only (PREREG:51); B3 and B4 are CONSISTENCY_CHECKs (PREREG:21-22,57-58). Change to "B1 and B2 (the TESTs) hit; B3 and B4 (CONSISTENCY_CHECKs) also hit." This also fits the PR title and any summary of "B1-B3 HIT". Say B1 and B2 are the tests when summarizing.

**F3. `RESULTS.md:26`, item (iii): "a per-edge cap does not give a speed cost at all".** This overstates what was shown. At n=4 the edge-cap excess is still 0.1016 against 0.2325 at (20, 0.1), and nothing beyond n=4 was run (RESULTS.md:16 itself says "not extrapolated"). Replace with "a per-edge cap does not bound total speed, because redundant states multiply it; excess falls from 0.232 (n=2) to 0.102 (n=4) at (20, 0.1) and was not run past n=4".

**F4. `DEVIATIONS.md:3,4,5,6` carry timestamps that disagree with git and GitHub push times.** The entries stamped 11:45 PM and 11:50 PM "(before the lock)" and 11:58 PM sit in commits made and pushed at 11:42 PM and 11:43 PM. The 12:20 AM entry sits in a commit pushed at 12:17:32 AM. The substance and ordering are right, but the stamps are not the real times. The file is append-only, so append line 8: "28 Nov 2026 (timestamp correction, no fact changed). Commit and push times (ET): lock `4dabe1e` 11:42:38 PM and pushed 11:42:39 PM; gate read `8847a97` 11:42:50 PM; hash fix `d6c3d87` 11:43:02 PM; n=4 reduction `3f0d4a4` 12:17:31 AM, pushed 12:17:32 AM. The clock times in entries 1-4 were the author's estimates and are earlier or later than these by 3 to 15 minutes." Do not edit the earlier lines.

## Advisory (non-blocking)

- **F5. `measurement/CLAIM_MAP_v2.md:962` (SCT1) and the same cell of `RESULTS.md:14`.** Add "n >= 5 and continuous-state memories not searched" next to "n <= 4 states". Today the row says n ≤ 4 and one-sided, which is enough, but an explicit exclusion is cheap. After this review merges, change "independent review pending" to point at `records/reviews/` as the repo does for other rows.
- **F6. `DEVIATIONS.md:6`.** The cut is justified by PREREG:75's 3-hour CPU cap, yet arm A took 28,646 s wall (about 8 h; RESULTS.md:3 reports it). `sc_A.log` shows one gap of about 19,500 s (5,965 s to 25,453 s, between tasks 2200 and 2300) that the files do not explain. Wall clock under load is not CPU time, but one appended clause would stop a reader from thinking the cap held: "the reduced arm A also exceeded the 3 h wall figure (7.96 h at load 30 to 65); CPU time was not logged".
- **F7. `sc_run_reduced.py` is a helper on the scored path but is not in `LOCK.txt` and was not toy-run before use** (PREREG_GATE.md:25 launch rule). It only patches `COUNTS[4]` and re-runs the locked `work()`, and its hash is in OUTPUTS.sha256. The task counts (2,912 and 672) match the plan. Add one DEVIATIONS line saying it was added after the lock, was not toy-checked, and that the task count was checked against the plan. If the repo reads that rule strictly, log it in `process/FAILURES.md`.
- **F8. `FINDINGS.md:27`** still says "Next discriminating test: the bounded-activity telegraph floor (§5)", but the test has run. Change to "Run: `PREREG.md` / `RESULTS.md` in this folder (outcome Y within n ≤ 4, one-sided; the diffusion class is not tested)". `FINDINGS.md:50` and `:153` cite `<local>/proofs-gtao/MEMO.md`, and `PREREG.md:13` cites `<local>/rev-comp-gtao/REVIEW.md`, both outside the repo. PREREG says "outside the repo", but FINDINGS does not; add "(not in repo)". `findings_checks/derive.py` and `derive.out` still call the D2 step rate `k` where FINDINGS now calls it ν (cosmetic; the scripts are not locked).

## Not shown by this read, and not claimed

No proof that nothing better than the two-state copy exists at any n or for continuous memories. No review of the earlier "independent read of FINDINGS" beyond spot checks: ten citation lines checked (CORE:27/42/74/76/91/108/138, THEORY:30-36/182/295), the D1 and D2 algebra checks above, and the Crossref list, which is present and consistent with the DOIs shown. No Lean. Nothing pushed, merged or posted.


---

## Recheck of `c015c57a73b1cad226f20129f32cfb51db284201` (28 Nov 2026, about 9:15 AM ET)

Fresh clone `<local>/pr311-recheck` (deleted after this section was written). Head is the stated merge: parents `a6db4f1` (F1–F8 fix, 9:07:37 AM ET) and `b73db4c` (main, #308). Nothing was pushed, merged or posted. Compute and checks ran at nice 19 with OMP/OPENBLAS/MKL/NUMEXPR threads = 1.

### F1–F8: each is fixed accurately

- **F1 (`RESULTS.md:14`).** The SC-B2 cell now splits the ranges: n=3 is 1.2e-10 to 6.0e-8 relative; n=4 is 1.3e-8 to 3.2e-6 relative, with the largest (2.5e-6, 3.2e-6) at the two `search-limited` points, named as search shortfall rather than the 1e-9 rate floor, and all within the 1e-5 code-gate tolerance. Qfrac = 0 and B2 HIT are unchanged. The HIT cell also now says n ≥ 5 and continuous-state memories were not searched.
- **F2 (`RESULTS.md:7`).** Now: "B1 and B2 (the TESTs) hit; B3 and B4 (CONSISTENCY_CHECKs) also hit." Outcome Y is no longer said to include B3.
- **F3 (`RESULTS.md:26` (iii)).** Now: "a per-edge cap does not bound total speed, because redundant states multiply it; excess falls from 0.232 (n=2) to 0.102 (n=4) at (20, 0.1) and was not run past n=4." That matches the data. Leftover wording, not a miss: the B4 ledger cell (`RESULTS.md:16`) and the SCT1 row still say "a per-edge cap is not a speed cap", but both already qualify it (B4: "not extrapolated beyond n=4"; SCT1: "51% to 56% of the excess at n = 4").
- **F4 (`DEVIATIONS.md`).** Earlier lines are unedited. A new append-only line gives the commit and push times I recorded (lock `4dabe1e` 11:42:38 PM ET, pushed 11:42:39 PM; gate read, hash fix, and n=4 reduction likewise) and says the earlier stamps were estimates off by 3 to 15 minutes.
- **F5 (SCT1).** The row now includes "n >= 5 and continuous-state memories not searched" next to "n <= 4 states". "independent review pending" is correctly left as is until this review is on main.
- **F6.** A new DEVIATIONS line records that the reduced arm A exceeded the 3 h wall figure (7.96 h at load 30 to 65), that CPU time was not logged, and the 19,500 s gap in `sc_A.log` between tasks 2200 and 2300.
- **F7.** A new DEVIATIONS line records that `sc_run_reduced.py` is not in `LOCK.txt`, was added after the lock, was not toy-checked, that the task counts 2,912 and 672 match the plan, and that its hash is in `OUTPUTS.sha256`. The same facts are logged in `process/FAILURES.md` as `SPEED-TOY-1` (R5, process, low).
- **F8 (`FINDINGS.md`).** Line 27 now reads "Run: `PREREG.md` / `RESULTS.md` in this folder (outcome Y within n ≤ 4, one-sided; the diffusion class is not tested)." The two `<local>/proofs-gtao/MEMO.md` cites are marked "(not in repo)". `PREREG.md` was correctly left untouched. The `derive.py` symbol `k` versus ν was advisory and cosmetic and is unchanged.

Nothing in the fix overclaims a bar or widens a scope. The fix commit touches only CLAIM_MAP_v2.md, FAILURES.md, PROCESS.md, DEVIATIONS.md, FINDINGS.md and RESULTS.md (12 insertions, 8 deletions).

### Merge resolution

`git merge-tree` shows the only conflicts were `process/FAILURES.md` and `process/PROCESS.md`, as stated.

- FAILURES.md table IDs: main `b73db4c` had 146 unique rows, the branch `a6db4f1` had 142 (including `SPEED-TOY-1`), the merge has 147 unique rows and no duplicates. Nothing from main is missing; nothing from the branch is missing. The five rows main added and the branch lacked (`LEAN-SKIP-1`, `LOCK-PARSE-1`, `ORPHAN-PREMERGE-1`, `PREMERGE-OK-1`, `TIMEOUT-UNDER-LOAD-1`) are all present, as is `SPEED-TOY-1`. 146 + 1 = 147.
- PROCESS.md differs from main only in the `<!-- gen:misses -->` block: 147 rows, R1 32, R2 37, R3 20, R4 15, R5 17, R6 6, R7 18, no code 32. That is main's 146 / R5 16 plus the one new R5 row. `python3 tools/facts.py` reports the generated blocks in use match (RESULT: PASS).

### Locked files and CORE / README / THEORY

- `cmp` of CORE.md, README.md and THEORY.md against main `b73db4c` is identical. README:7 equals CORE:7.
- `git diff 20f0b2d HEAD` is empty for PREREG.md, LOCK.txt, OUTPUTS.sha256 and every file under `checks/` (including the scored JSON, logs, locked scripts and `sc_run_reduced.py`).
- `sha256sum -c LOCK.txt` is 11 of 11 OK. `sha256sum -c OUTPUTS.sha256` is 6 of 6 OK.

### Check tools (nice 19, four thread variables = 1)

- `tools/banned_words.py`: PASS (0 FAIL).
- `tools/verify_locks.py`: PASS (844 OK; 13 scrub-only; 2 declared changed after the lock; 4 unverifiable; 35 raw data never committed).
- `tools/check_claims.py`: PASS.
- `tools/check_consistency.py`: PASS (0 FAIL; the usual soft length warnings on THEORY.md and README.md).
- `tools/check_pending.py`: PASS (WARN only: reviewed-but-unmerged forks older than 24 h, unrelated to this PR).
