*Record copy, added 29 Nov 2026. This is the independent changed-lines re-read of PR #328 (Q-RECORD price; head 21b3c2c, outcome PASS). It is unchanged except for these edits: (1) banned words written as allowed words because `tools/banned_words.py` scans added files under `records/reviews/`: the list of banned words on source line 26 replaced by "no banned wording"; (2) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names; the reader's scratch scripts, logs and outputs named below are not in the repository. `/tmp/gtao-lean` is kept, as in the pr320/pr321 records. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

PASS

# Changed-lines re-check: PR #328, head 21b3c2c (on f920a13)

*29 Nov 2026, 9:1x AM (America/New_York). Reader: Grok Bot executor. I did not write the fix commit. I read a fresh clone of `pull/328/head` at `21b3c2c8806b17a3cc4b1f2f13276019004a6fdb` in `pr328-recheck`, which is now deleted. I checked only the lines `git diff f920a13 21b3c2c` touches. The request file, `qrecord-price-recheck-request.md`, served as a pointer only. Nothing was edited, pushed or merged.*

## The six findings of `pr328-reread.md`

1. **Status (was BLOCK): fixed.** QREC-ADD now reads `proved-in-model` at `measurement/CLAIM_MAP_v2.md:934`. The same status appears at `README.md:85` ("ledger QREC-ADD, proved-in-model"), at `RESULTS.md:10` ("PROVED (in-model); the quantum \(I_{\min}\) case KNOWN") and at `RESULTS.md:50` (the heading). KNOWN now covers only the quantum I_min case, which matches CORE:165 and the RC1 precedent.
2. **Scope (was BLOCK): fixed.** `README.md:85` now says "in every composite of the setting (every effect allowed for \(I_{\min}\); product states and marginal maps for \(I_{\max}\))". Those are the conditions I derived in the re-read, and each is put on the half that needs it.
3. **DLT scope: fixed.** `RESULTS.md:57`, `:121` and the QREC-ADD text now say "Wootters' chain-rule argument, given in DLT 2002 §VII-A for LOCC measurements on separable states; the global-measurement case for any states is the same argument". This matches quant-ph/0103098 §VII-A, which I read during the re-read.
4. **Lean: fixed.**
   - In `CopyAdditivity.lean:50-68`, `chain_bound` now concludes `I12 ≤ c1 + c2` and `chain_bound_ge` concludes `c1 + c2 ≤ I12`, from `I1 ≤ c1` (resp. `≥`) and `I2 w ≤ c2` (resp. `≥`) over a probability vector.
   - The proof steps are unchanged except that `c` becomes `c2` in the sum. The docstrings match.
   - `formal/lean/README.md:645` now says "(`c1` and `c2`) … `c1 + c2`".
   - `AUDIT.json` is not changed, so it still reads 2395. The declaration count is unchanged too, because no declaration was added or removed.
   - The type-check comes from the premerge log, not my own run (see below).
5. **Deviation note: fixed.** `RESULTS.md:150` now names §0 bullets 2, 4 and 6, which are the bullets the diff changed.
6. **FAILURES: fixed, and the file stays append-only.** The only hunk is `@@ -420,0 +421,4`, which appends a dated "correction to `QREC-NEXT-1`" at `process/FAILURES.md:428-430`. Rows 423-426 are byte-unchanged. The correction names the first independent read of #328 (finding B1) as the public source and contains no box path. It keeps R3 and gives the reason in one clause.

## Other checks

- **Diff hunks.** Each file has exactly the hunks listed: README:85; CLAIM_MAP:934; RESULTS:10, :50, :57, :121, :150; formal/lean/README:645; CopyAdditivity:50-68; FAILURES:421-424. README has a single one-line hunk, so its lines 1-129 are not shifted.
- **CORE.md, THEORY.md and PREREG.md.** None of them is in the diff against f920a13, and CORE.md and THEORY.md show no diff against the base 5445d61. `sha256sum -c PREREG.sha256` returns OK.
- **README:7.** It equals CORE:7 byte for byte (`cmp`), both at the head and in the test merge with main.
- **Banned words.** The added lines contain no banned wording.
- **Premerge.** `qrecord-premerge-328-3.log` shows "98 of 98 jobs passed", "RESULT: PASS at 21b3c2c8806b17a3cc4b1f2f13276019004a6fdb", and `tools/test_lean.py` PASS. That test builds in /tmp/gtao-lean at the head, runs the forbidden-token scan and the axiom audit, and checks the count against `audit_count`.
- **Axioms.** I did not re-run `#print axioms` this time. /tmp/gtao-lean was at 7046db1 and the premerge runs for #332 and #333 were using it, so I left it alone. The change only renames a variable in the same proof, and before the change all six theorems showed [propext, Classical.choice, Quot.sound]. The premerge axiom audit passing at this head covers the rest.
- **Merge with main.** In my local clone, `git merge --no-commit --no-ff origin/main` with main at b01ad1696a6f… went through cleanly: README.md and CLAIM_MAP_v2.md auto-merged with no conflicts. In the merged tree, README:7 equals CORE:7, the Q-RECORD row is still at README:85 and QREC-ADD is still at CLAIM_MAP:934. I aborted the merge afterwards.

## Remaining issues

None found that block. One note for whoever merges: QREC-ADD and its sibling rows still say "self-check; independent read pending". I left that for the author or the merger to update after the reads, as the earlier rows did.

PASS
