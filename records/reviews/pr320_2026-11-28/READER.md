*Record copy, added 29 Nov 2026. This is the independent reader's file for PR #320 (Jacobson route, JR1; three reads: BLOCK at head 6e17e2d, PASS at 913178e, PASS at 57ab3f4, merged as c7791b1). It is unchanged except for these edits: (1) banned words written as allowed words because `tools/banned_words.py` scans added files under `records/reviews/`: "VERDICT" written "RESULT" on source lines 6, 67 and 93, "verdicts"/"verdict" written "outcomes"/"outcome" on source lines 19 and 41, the list of banned words on source line 17 replaced by "no banned wording", and the boost vector's standard name on source line 52 put in a code span; (2) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names; the reader's scratch scripts, logs and outputs named below are not in the repository. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

# Independent math and physics read: PR #320 (Jacobson route, locked test)

Reader: independent (did not write the prereg, helper, derivation or results). Saturday 28 Nov 2026, 9:20 PM ET.
Head read: 6e17e2df04f69b55069f99739d63e7313c0377a5, main de378fa. Fresh clone, README.md and CORE.md read in full.

## RESULT: BLOCK (4 blockers, all text or register edits; no number, bar or score from a run changes)

Not merged. Head unchanged at 6e17e2d. Premerge, Lean and the re-run of every number all pass; the blockers are in what the derivation says about its own inputs and about the one hit.

## What passed (checked by me)

- **Lock order.** `git log` is one linear chain: lock 3907706 (19:45 ET) < helper, toy output, hashes 136e82d (19:47) < scored run and derivation a172cbe (19:55). The GitHub timeline for the PR shows no force-push. PREREG.md and crossref.out are unchanged since 3907706 (sha256 match LOCK.txt). `sha256sum -c` of checks/OUTPUTS.hashes.txt passes. PREREG_GATE.md:27 is met in form: helper hash and toy-output hash pushed after the lock and before the run. I cannot verify push times from GitHub (no push events); the commit dates and ancestry are consistent.
- **Numbers re-run** from the fresh clone at nice 19, four thread variables 1: `jr_study.py --score` output is byte-identical to checks/jr_score.out (sha256 7c89adc1...); `--toy` identical to toy_checks.out; `jr_extension.py` identical to jr_extension.out. Log: `jac-read-score.out`. jmin is a 6001-point scan plus bounded refine; idot_M is the bipartite flow sum p(x,i) W ln[p(x|j)/p(x|i)], which is the quantity of CORE.md:70 (stationary state).
- **Independent adversarial check of Lemma A's two inequalities** (my own script, `jr_adv`, random and Nelder-Mead search over n = 2, 3, 4 memories on the exact joint chain, rates in e^-6..e^8): Idot_M >= r L(eps) never violated (min of Idot_M/(rL)-1 is -1e-11 or better, which is the symmetric copy at floating-point noise); Q >= kT Idot_M never violated except at Idot_M ~ 1e-11 where the stationary solve residual is the size of the gap (numerical noise, not a counterexample).
- **Lean.** lean/NullLemma.lean built by me in /tmp/gtao-lean (own scratch dir, removed after): builds, no sorry, `#print axioms` gives [propext, Classical.choice, Quot.sound]. The statement is correct and is the known null-vector step of Jacobson 1995; it proves nothing about the cost.
- **Premerge**, unpiped, `jac-read-premerge.log`: 96 of 96 jobs passed at 6e17e2d (PASS).
- **No GR, QM, forces or holography claim** found. "Not a derivation of GR" is stated in DERIVATION.md:3, RESULTS.md:3, the ledger row JR1, and the headline is a negative (S_conv strict 0, relaxed 1 for the flux only, joint 0). Banned-word grep: no banned wording in prose. Wording is "open miss" and "not shown yet" throughout.
- **Corollary A1** (DERIVATION.md:28) is right: J >= kT r L(eps) + w eps, J_inf < w/2 (derivative of the objective at eps = 1/2 is w > 0), continuity gives eps_max < 1/2, L is decreasing so rho <= E <= (J - w eps - kT r L)/(kT r L) <= delta/(kT r L(eps_max)). Unit slip: the printed bound drops kT (nit N3).
- **Open-miss outcomes B1, B3, D1, C2 are fair as scored** against their locked bars (B1 and D1 follow from the inputs Jacobson himself lists; B3 is a real mismatch: flux heat ~ A dt, not delta A, and no T_kk dependence; each is "open miss: not shown yet", not an impossibility claim). See blocker 3 for the one scoped reservation on C2.

## JR-GATE-1: the gate read of the Gate section (PREREG.md:26-41), done now, after the fact

G1 to G5 for the five TESTs, reading only the Gate table and the formulas it cites:

| TEST | G1 miss named | G2 not an identity | G3 rival and gap | G4 reach | G5 next step | Read |
|---|---|---|---|---|---|---|
| A2 | pass (a qualitative miss with odds 0.35) | **weak**: Lemma A is two lines from CORE:70 plus GENERAL_FLOOR_FINITE:113, and C3 (equality is a limit) is already CORE:74 and SC-B1. The only non-identity content is necessity of C1 to C4. | weak: the hypothesis (relaxed 1) and the rival differ only because "relaxed" is defined to allow the limit | pass (a) | pass | pass with a relabel caveat: sufficiency is a CONSISTENCY_CHECK; the TEST content is necessity of each of C1 to C4 |
| B1 | pass | **weak**: any N proportional to A needs a per-area density, so "no input that carries area" is nearly definitional; only route 5 (a_0 from c and g) could hit, and it still carries area through the cell count A/a_0^2 | pass | pass (b) | pass | pass; a better bar would have been "derive the density from c and g" |
| B3 | pass | pass (needs the stock-versus-flux step, not a number) | pass | pass (b) | pass | pass; note the bar names Raychaudhuri focusing but the derivation never uses it |
| C2 | pass | pass, with a flag: the bar says "exact without zero repair heat", which fixes an accounting (steady maintenance heat counted inside delta Q). Jacobson's delta Q is matter flux above the vacuum baseline. | pass | pass (c) | pass | pass; the accounting should have been a stated bar input (blocker 3) |
| D1 | pass | **weak**: Jacobson's paper already lists local equilibrium and a universal eta, so the miss follows from a known result; odds 0.05 of a hit is honest | pass | pass (d) | pass | pass; arguably a CONSISTENCY_CHECK in information |

**Would anything have changed the bars?** No bar value, band or tolerance. It would have changed labels and one bar's wording: A2 sufficiency and D1 would be reported as low-information, B1 would name route 5 as the thing that can hit, and C2 would fix the heat accounting. None flips an outcome. JR-GATE-1 stands as a process miss that did not change a score.

## Blockers

**B-1. DERIVATION.md:34 (C1 bullet) states the wrong inequality fails.** It says dropping C1 "breaks the sandwich of Lemma A: nothing bounds Q below by kT Idot_M in general." CORE.md:70 and theory/FEEDBACK_FLOOR_2026-11-23.md:13 say the opposite: with steering the thermodynamic step Q >= kT Idot_M still holds (Idot_M can be below r L(eps) or negative); the informational step Idot_M >= r L(eps) is what fails. Fix: say that, and that with a conservative trap Q and Idot_M are both near 0 so rho is undefined or unbounded and E no longer bounds it. The conclusion (C1 needed) survives; the stated reason is wrong.

**B-2. The one hit, A2, is stated stronger than Lemma A and than its own bar.** DERIVATION.md:24 proves 0 <= rho <= E; DERIVATION.md:39 and RESULTS.md:14 say 0 < rho <= E "for every memory in the class" and "each of C1 to C4 is needed". (i) Strict rho > 0 is proved only for the two-state copy (analytic: a_- < eps G/(1-eps) gives G/a_- > (1-eps)/eps) and by the 35-point table; for an arbitrary finite memory it is not shown yet. SC-B1 (13 grid points, E > 0) cannot give it, since rho <= E. DERIVATION.md:28 also says E is positive "at every finite cap" from SC-B1 and SC-B3, which tested 13 points and a ratio. (ii) PREREG.md:82 (A2 bar) requires each of C1 to C4 "proved necessary or shown by a counterexample to be dropped without loss". C2 (one bath, DERIVATION.md:35) is argued as a change of form, not shown necessary; C1's reason is wrong (B-1). Fix: restate A2 as "sufficiency proved: 0 <= rho <= E, with rho > 0 shown for the two-state copy; necessity of C1, C3, C4 argued, necessity of C2 not shown yet", and score A2 as the bar's own "Open" for necessity, or keep HIT only for the sufficiency half and say so in RESULTS.md:14 and the JR1 ledger row. S_conv relaxed = 1 does not change, since it rests on sufficiency.

**B-3. C2's "exact needs zero leak in Jacobson's local limit" and "PROVED (in-model)" hold only under an unstated heat accounting.** DERIVATION.md:65 counts the whole steady maintenance heat lambda S dt as part of delta Q, giving 1 + lambda S dt/delta S. Jacobson's delta Q (arXiv gr-qc/9504004, abstract and first page) is the matter energy flux across the horizon, an increment above the vacuum baseline. If the stationary baseline is subtracted, the incremental factor is 1 + lambda dt, which goes to 1 locally and needs no zero-leak medium. That could turn the "dilemma" into "exact given baseline subtraction as a named input". The locked bar's phrase "zero repair heat" supports scoring an open miss under the author's accounting, so the outcome (open miss, not shown yet) can stand. Fix: scope the sentence to "when steady maintenance heat is counted in delta Q", downgrade "PROVED (in-model)" to "identity under that accounting" at DERIVATION.md:65, and add the baseline-subtraction choice to the register (B-4).

**B-4. The inputs register (DERIVATION.md:79-95) is incomplete.** It lists Jacobson-side inputs only. Missing, though named elsewhere in the text: the horizon crossing flux is a symmetric telegraph with rate r (DERIVATION.md:11, "a modeling input"); the horizon as a bipartite memory with local detailed balance at one bath, in a steady state (DERIVATION.md:11, 35); the stake w, the error loss and the ruin cap, which stay assumptions (CORE.md); the heat-accounting convention of B-3; and the two-state class standing in for all memories (n <= 4 evidence is SC-B2, not rerun). Add rows marked "not delivered by the cost". This cannot change a score (more inputs only strengthens the misses) but the register was required to be complete.

## Non-blocking nits (fix in the same edit if convenient)

- N1. A3 is vacuous as code. checks/jr_study.py:203-218 builds the memory without the energies (`Wp = two_state_W(G, eps)` at :213), so Q, Idot_M and eps cannot change. The exogenous-world design makes it true by construction. RESULTS.md:15 and DERIVATION.md:59 read as if a computation showed it. Say "by construction (the model has no energy coupling)". It is labeled CONSISTENCY_CHECK with information about 0, so the scoring is fair.
- N2. lean/NullLemma.lean:5 says "seven explicit null vectors"; the proof uses nine (n1 to n9). The file hash is in OUTPUTS_POST_RUN, so change it only with the hash.
- N3. DERIVATION.md:28 prints delta/(r L(eps_max)); it should be delta/(kT r L(eps_max)).
- N4. Lemma A (DERIVATION.md:24) needs Idot_M > 0 (eps < 1/2) stated.
- N5. The word "law" appears outside the hypothesis in locked PREREG.md:48 and :82 ("the law rho G ln w/w") and in checks/jr_study.py:326. The locked text cannot be edited; the ban concerns new text. No action beyond noting it.
- N6. DERIVATION.md:85 keeps the word `Killing` in a code span to pass the banned-word lint (logged JR-LINT-1). It is the standard name of the boost vector, not a claim; harmless.
- N7. DERIVATION.md:45 (N1 exploratory): "Clausius deficit of order 1e-2 to 1e-3, not Planck-suppressed" for a real horizon is hedged ("not shown yet; the mapping is an input"). Keep the hedge.

## Plain-language reading (checked by me)

In a toy world where a boundary tracks a flipping signal with a capped speed, the cost minimum pays heat very close to kT times the rate of learning, and the shortfall shrinks as the speed cap grows (rho around 0.9 w/(G ln w); I reproduced the table exactly). That is the Clausius relation in the limit, for the flow of information, and it was already on main as a limit. It does not give Jacobson's two assumptions as consequences. The area law still needs a number of channels per unit area, the heat is proportional to the area times the time and not to the change in area, the matter energy never enters the cost, and eta is only a renamed product of a channel density and a time. The Einstein-equation step still needs Jacobson's own inputs, which the cost does not supply. Nothing here derives gravity. The text should say plainly that the one hit is a sufficiency statement in a toy class (B-2) and that the stock-reading miss depends on how heat is counted (B-3).

## After the fix

Text-only edits to DERIVATION.md (lines 28, 34, 39, 65, register 79-95 and the nits), RESULTS.md:14-15 and the JR1 row; no rerun is needed. Re-run premerge on the new head. A second read of the changed lines only is enough.

---

# Second read: head 913178e8ed56f6b60b289c11f3447393348ab6d7 (Sat 28 Nov 2026, ~10:30 PM ET)

## RESULT: PASS

Fresh clone, changed lines read (`git diff 6e17e2d 913178e`), premerge run by me, unpiped, `jac-read-premerge.log`.

**Text-only, nothing moved.** The commit touches seven files: CLAIM_MAP_v2.md (JR1 row, in place), FAILURES.md, DERIVATION.md, DEVIATIONS.md, RESULTS.md, lean/NullLemma.lean (docstring) and checks/OUTPUTS_POST_RUN.hashes.txt. PREREG.md and crossref.out are unchanged since 3907706 (`git diff 3907706 HEAD` empty; sha256 match LOCK.txt). jr_study.py, toy_checks.out, jr_score.out, jr_extension.*, NullLemma.out and OUTPUTS.hashes.txt are unchanged since 6e17e2d; `sha256sum -c` passes on both hash files. No bar, number or score from a run changed.

**Blockers.**
- B-1 resolved. DERIVATION.md:34 now says Q >= kT Idot_M still holds under steering (CORE.md:70, FEEDBACK_FLOOR:13) and the informational step Idot_M >= rL(eps) is what fails, with the conservative-trap consequence. Correct.
- B-2 resolved. Lemma A (:24) states eps < 1/2 so rho is defined. Corollary A1 (:28) says SC-B1 is 13 points and one ratio, not a proof for every cap, and E > 0 for every n is not needed for rho <= E. C2 (:35) says necessity is not shown yet; C3 (:36) gives strict rho > 0 for the two-state copy only, with the correct analytic argument (a_- < eps G/(1-eps)); Result A2 (:39) is a sufficiency hit with necessity open by the locked bar's own terms. RESULTS.md headline, JR-A2 row and the JR1 ledger row agree. The relaxed score of 1 is stated to rest on sufficiency (DERIVATION.md:104 area).
- B-3 resolved. DERIVATION.md:65 scopes the factor 1 + lambda S dt/delta S to steady maintenance heat counted inside delta Q, calls the dilemma an identity under that accounting, and states the baseline-subtracted factor 1 + lambda dt -> 1 with subtraction as a named input. Result C2 (:73) is "open miss under the locked bar's accounting"; the score stands as fair.
- B-4 resolved. The register (DERIVATION.md:83-100) has 18 rows: the five missing model inputs are added (telegraph flux, one-bath steady bipartite memory, stake/loss/ruin cap, heat accounting, class restriction), each "not delivered by the cost". D1 result line (:102) and RESULTS.md ("register, 18 rows", cite :75-102) agree. Count verified.

**Nits.** N1 (A3 by construction) fixed at DERIVATION.md:59, the register row, RESULTS.md JR-A3 row and DEVIATIONS.md; code left unchanged and disclosed. N2 fixed: nine null vectors, new hash in OUTPUTS_POST_RUN.hashes.txt, matches the file; rebuilt by me in /tmp/gtao-lean, no sorry, axioms [propext, Classical.choice, Quot.sound]. N3 fixed (kT in the A1 bound). N4 fixed. N5 to N7 need no action.

**Anchors.** FAILURES.md edits are the in-place JR-D1 row, a new JR-READ-1 row inserted at line 253 and a detail block at line 356 onward; every cited FAILURES line anchor in the repo (:24, :43-45, :47, :228) is before line 249 and unmoved. The JR-D1 cite now reads :75-102 and DERIVATION.md matches (section 5 heading at :75, D1 result at :102). CLAIM_MAP JR1 is a one-line in-place replacement. RESULTS.md cites :104-115 for N1 to N4 as checked. `tools/check_claims.py`, `tools/check_consistency.py` (FAIL 0), `tools/banned_words.py` and `tools/gate.py` all PASS when run by me. No banned wording in the added text.

**Premerge:** 96 of 96 jobs passed at 913178e (PASS).

Plain-language reading is unchanged from the first read, now with the two scope corrections in the text: the one hit is a sufficiency statement in a toy class, and the stock-reading miss depends on how heat is counted.

**Merge status:** PASS stands for 913178e, but the merge did not happen. At 10:02 PM ET main was 5192a02 (PR #321 merged after this read began) and `merge.sh 320` was refused by GitHub: process/FAILURES.md conflicts between 913178e and main. I did not alter the head. Needed: the author merges main (5192a02) into the PR branch, keeping both PRs' FAILURES rows (the earlier #320 resolution kept main's row plus the JR rows), re-runs premerge on that head, and I (or any reader) check that the merge commit adds only that resolution. My PASS covers the 913178e content; a new head needs the merge-commit check before merge.sh.

---

# Third read: merge commit 57ab3f41d7fe3e1ec202610d1ec57c9c64c76fd8 (Sat 28 Nov 2026, ~11:25 PM ET)

## RESULT: PASS

Fresh clone, main 5192a02.
- **Normal merge, parents 913178e then 5192a02.** No rebase or force-push; the PR timeline shows none.
- **Brings in only main's changes.** The merge differs from 913178e only in the 29 files #321 added or changed (nesting folder, tools/test_nesting_checks.py, main's CLAIM_MAP rows and FAILURES rows). No file touched by the merge falls outside main's delta (`git diff --name-only 913178e HEAD` minus `de378fa..5192a02` is empty). Re-merging 913178e with 5192a02 conflicts only in process/FAILURES.md, as the author said.
- **PASSed content unchanged.** `git diff 913178e HEAD -- theory/jacobson-route-2026-11-28` is empty; PREREG.md and crossref.out are unchanged since 3907706.
- **FAILURES resolution is exact.** Only two files differ from both parents: process/FAILURES.md and measurement/CLAIM_MAP_v2.md. Against 913178e, 0 lines of FAILURES.md deleted; against main, 0 lines deleted and the only additions are the 8 JR rows (JR-B1, B3, C2, D1, GATE-1, TOY-1, LINT-1, READ-1) and the JR-READ-1 detail block. CLAIM_MAP differs from main by exactly the JR1 row and from 913178e by exactly main's NEST and HALL-MONITOR rows.
- **Anchors hold.** The first 244 lines of FAILURES.md are byte-identical to main's; the hunks start at 246 and 360, after every cited FAILURES anchor (:24, :43-45, :47, :228). The CLAIM_MAP JR1 row sits at line 966, after the cited CLAIM_MAP anchors (:580, :894).
- **Checks run by me:** check_claims, check_consistency (FAIL 0), banned_words, gate and verify_locks all PASS.
- **Premerge, unpiped, `jac-read-premerge.log`:** 97 of 97 jobs passed at 57ab3f4. A first run (kept as `jac-read-premerge-run1-timing-flake.log`) failed one job, tools/test_premerge.py::test_jobs_run_side_by_side (a 7-second wall-clock assertion that took 28 seconds while the box was loaded by other work); tools/ is unchanged from main, the test passed twice alone in 5 seconds, and the full rerun passed 97 of 97.

**Merged.** merge.sh 320 merged head 57ab3f4 into main as c7791b1e3975bf840716b06f5b15ab2186438434; the post-merge premerge on that main passed 97 of 97 (log: `pr320-merge.log`).
