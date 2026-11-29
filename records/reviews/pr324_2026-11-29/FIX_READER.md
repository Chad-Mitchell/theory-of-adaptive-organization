*Record copy, added 29 Nov 2026. This is the independent reader's delta re-read of PR #324 (head 63c3d82, outcome PASS). It is unchanged except for these edits: (1) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names, and a scratch Lean folder written "a scratch Lean copy (name)", and two names of other folders on that machine dropped from the last line's list of what the reader did not touch; (2) source line 33 (line 35 here) ends with a `banned-ok` marker, because the reader there states the "law" rule; (3) on source line 12 (line 14 here) "the APC1 anchor holds" is written "the anchor of the APC1 row is intact", because `tools/check_claims.py` reads "APC1 ... holds" on an added line as a judgment of the ledger row; the reader's scratch scripts, logs and outputs named below are not in the repository. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

# PR #324 fix re-read (controller-price chain), delta only

*Independent reader (also the reader of 58a8363; not the fix author). Sunday 29 November 2026, about 2:00 AM EST. Live head confirmed: `63c3d823f7f680ceb08275e397739a9d816686ed` (OPEN), which is fix commit `6ce9e3f` plus a merge of main `722c49d`. Fresh clone in `pr324-fx` (deleted after). Nothing edited, pushed or merged.*

## Outcome: PASS

All four required fixes from `pr324-reader.md` landed as specified. The extra changes are accurate. The merge is clean. Ace may merge 63c3d82 with merge.sh.

## The four required fixes
1. **"law".** Now reads `RESULTS.md:39` "scaling exponent \(\beta\)", `DERIVATION.md:15` "model form", and `lean/APC.lean:10` "stated model form". That Lean edit is the file's only change. I recompiled it in a scratch Lean copy (pr324-fix-reader): exit 0, no sorry/admit/native_decide, output byte-identical to `lean/APC.out` (axioms propext, Classical.choice, Quot.sound). **Landed.**
2. **Overreach.** `RESULTS.md:43` now says "falls with \(n\) on the three sparse pairs (slopes −1.04, −1.64, −1.20 …; post-hoc, best-found sets); whether it goes to 0 is not shown yet", and "a finite actuator spacing \(\ell^*(c)\)". CLAIM_MAP APC1 says "three sparse pairs show damping falling with n, post-hoc", and the repeated "at fixed price" is gone. **Landed.**
3. **`RESULTS.md:9`.** The qualifier is in the exact words requested. "bounded in n at fixed price" is still on line 9, so the anchor of the APC1 row is intact. **Landed.**
4. **APC-GATE-1** is appended at the end of `process/FAILURES.md`, with prediction and risk, miss and location (R5, the second time after OSC-GATE-1), cause (the OSC-GATE-1 update did not take) and update (no new rule). **Landed.**

## Extra changes checked
- **N1** (`RESULTS.md:14,39`): \(c^{-0.68}\) (least squares −0.676), with −0.69 named as the end-point slope. Matches my number.
- **N2** (`RESULTS.md:35`): every number matches my artifacts in `pr324-reader-artifacts`. n=16: 83.9950 at (2,3,5,7,9,11,14,15) vs 84.1866 (+0.228%), and 7505.848 at (1,4,6,9,11,14,15) vs 7557.906 (+0.694%). n=24 w=100 m=6: 35657.989 vs 35813.505 (−0.434%). n=48 w=100 m=13: 62451.764 vs 62759.528 (−0.490%), and m=12: 72821.364 vs 72932.321 (−0.152%). The ζ* move from 0.04356 to 0.04896 and the slope move from −0.395 to −0.555 match, and so does the AC-2 margin (10369.6 > 10^4, about 3.7%). The list of sets not improved omits n=24 w=1 m=14, which I also checked (no improvement). That omission is harmless. These numbers are clearly labelled as found by the reader, not locked.
- **N3** (DERIVATION D4): states the lock's 1/ℓ* (`PREREG.md:72`) against the step's ℓ*^{-2}, with the data fit −0.68/0.344 ≈ −1.97, post-hoc. Lock not edited. Accurate.
- **N4** (DERIVATION D3): "the rest (zero shape ⇒ uncontrollable ⇒ J=+∞, and the converse) is by hand". Accurate.
- **"cannot see" → "do not see"** at `RESULTS.md:15`. Done.
- **AC-7b filter**: `RESULTS.md:15` and DEVIATIONS item 3 are accurate. My scoring both ways gave the same 8 pairs and median −0.0025, and the hashed scorer is untouched.
- **Line numbers.** The author corrected two of my citations: AC-7b is `PREREG.md:67` and Outcome S is `PREREG.md:72`. Verified on the file; they are right, and my earlier :73 and :81 were wrong.
- **Read-status updates.** `RESULTS.md:3` and the APC1 read cell say the first read returned BLOCK and a re-read is pending. They are accurate as of the fix commit. After this PASS they are one step stale: optional to update after merge, not a blocker.
- **Prior art.** All five resolve and are described accurately.
  - Dhingra, Jovanović, Luo, CDC 2014, 10.1109/CDC.2014.7040017 (Crossref).
  - Zare, Mohammadi, Dhingra, Georgiou, Jovanović, IEEE TAC 65(8) 2020, 10.1109/TAC.2019.2948268.
  - Münz, Pfister, Wolfrum, IEEE TAC 59(11) 2014, 10.1109/TAC.2014.2351673.
  - arXiv:2505.15640 (Truhar, Veselić, May 2025). Its abstract says the optimal damper position is independent of n, as RESULTS says.
  - arXiv:2606.17748 (Tambača, Truhar, June 2026).
- **APC-LAW-1**: accurate. "(reader B4 there, fixed in 972c983)" is right in substance: #323's B4 was the "law" slip, and the #323 re-read (R1) found two leftovers in a script that were fixed afterwards. Saying a check is "pending, separate PR" is fine. Whether that check should exempt "prior-art or physics names" is already the rule at `process/VOCABULARY.md:118` and `process/PROCESS.md:39`, so it adds no new exemption.

## DERIVATION:11 "its power-law form": acceptable (my call)
The rule as written in the repo (`process/VOCABULARY.md:118`, `process/PROCESS.md:39`) is "law" only in the hypothesis sentence or in a prior-art or physics name. "Power law" is the standard mathematical name for the functional form \(\ell^*\propto c^{\beta}\). It does not call GTAO or any result a law, and main already uses it in governance text (`process/VOCABULARY.md:92`, "power-law costs"). The #323 and #324 blocks were for "law" used as a word for a probability distribution or a model, which is different. Not a blocker. Optional, for zero ambiguity: "its form as a power of the price". <!-- banned-ok: the reader states the "law" rule and why "power law" meets it -->

## Merge commit 63c3d82
- Parents: 6ce9e3f and 722c49d (= origin/main). No rebase, no force.
- `git diff origin/main 63c3d82` adds lines only (1703 insertions, 0 deletions). It touches the PR folder, one CLAIM_MAP line (APC1, after main's last ledger row at hunk @@1063, before claim-rules) and 35 FAILURES lines.
- FAILURES: main's 379 lines are an exact byte prefix of the merged file.
- CORE.md, README.md and THEORY.md equal main. CORE:7 == README:7, byte-identical.
- Locked files untouched: `git diff 58a8363 63c3d82` on PREREG.md, LOCK.txt and checks/ is empty. The PREREG sha256 is still `7b06592a…304b`, and OUTPUTS and RUN hashes all verify.
- No "law" in the PR folder outside the hypothesis line and "power-law" (above).

## Premerge
The author's log `pr324-fix-premerge-63c3d82.log` shows 98 of 98 PASS at 63c3d82 with no FAIL or PARTIAL, and `63c3d823f7f680ceb08275e397739a9d816686ed.ok` exists (01:51 EST). Nothing looked off, so I did not re-run it.

## Housekeeping
I deleted my clone `pr324-fx`. My Lean copy is in a scratch Lean copy (pr324-fix-reader). I did not touch `gtao-premerge.lock`, other workers' dirs.
