*Record copy, added 28 Nov 2026. This is the independent reader's file for PR #309. It is unchanged except for these edits, made because `tools/banned_words.py` scans added files under `records/reviews/`: (1) "Verdict" written "Result" on lines 10 and 59; (2) "dead path" written "broken path" on line 13; (3) the list of banned words on line 35 replaced by "no banned wording". Lines 1 and 2 (this header and a blank line) are added. There are no box-path rewrites in this copy. Times are as written in the source.*

# Independent second read: PR #309 (least-action-2026-11-27)

Reader: independent (did not write it). Date: Sat 28 Nov 2026, ~8:30 AM ET.
Head confirmed: 12723b82b725580fe744ce0b5f361c02fd370b2d (matches expected). Base: main f6610917 (#306), which is the merge-base, so the branch is current.
Read first on main: README.md (143 lines) and CORE.md (170 lines), in full. Then the full diff (15 files, +463/-1) and the PR body.
Nothing was posted to GitHub. premerge, pytest and check_figures were not run.

## Result: BLOCKERS (2, both small text fixes; the math holds)

### Blockers
1. **theory/least-action-2026-11-27/RESULTS.md:36: broken path.** It cites `NOTES/rnd-2026-11-26/stepback/TRACKING_FIRST.md:99`. #306 moved that file to `records/notes/rnd-2026-11-26/stepback/TRACKING_FIRST.md`, and line 99 there is the cited row ("A time or dynamics derived from tracking (Caticha-type) ... Deleted"). Fix the path. PREREG.md:15 has the same old path, but it is locked and was correct at its cut commit 52898e7, so leave it.
2. **The real-time oscillator result is never called an open miss, and the ledger row leaves it out.**
   - RESULTS.md:9 and :11 say "NO", but the PR never uses the repo's status word "open miss" (CORE.md:165: a miss with a diagnosis and a next test). This result has both. The diagnosis is the sign: A8 (CORE.md:52) excludes the negative stake, and there is no minimum past tau = pi/omega. The next test is RESULTS.md:51.
   - measurement/CLAIM_MAP_v2.md:962 (LA1): the outcome column reads only "Label RESTATES-KNOWN". That drops the HO outcome from the headline ledger, which governs statuses.
   - Fix: in RESULTS:9/11, name the real-time oscillator bridge (C-HO) an open miss and give its diagnosis and next test. Make LA1's outcome read e.g. "free particle RESTATES-KNOWN; real-time oscillator: open miss (negative stake excluded by A8; no J minimum past tau = pi/omega)".

### Checked and correct
- **Locks and text:** PREREG.md sha256 = e19bc66c... matches LOCK.txt. PREREG.md, gate_read.md and LOCK.txt are unchanged since the lock commit b6ed7d8. CORE.md:7 == README.md:7 == PREREG.md:5, byte for byte (cmp). CORE.md, README.md and THEORY.md are untouched by the PR. Commits are by Chad Mitchell <chad39@gmail.com>, and the order is lock, gate read, checks, Lean.
- **Heat:** for dX = u dt + sqrt(2D) dW, Qdot = gamma E[u^2] + kT E[d_x u] (Sekimoto), with D = kT/gamma. Open loop gives Qdot = gamma u^2. I re-derived this by hand.
- **Units:** every term of J_tau is in J. w is J s^-1 m^-2 (a rate stake, consistent with CORE.md:29). w_tau is J m^-2. S is J s. The time constant M/(2 gamma) is correctly named, so the paths match but the values need that constant.
- **Free particle:**
  - v* = w_tau (x1-x0)/(gamma + w_tau tau): re-derived by hand.
  - It is a strict minimum, with gap (gamma tau + w_tau tau^2)(v-v*)^2. The second variation is int gamma eta'^2 > 0.
  - The limit w_tau -> inf gives the classical straight line. Heat = (2 gamma/M) S_free.
  - The order-of-limits caveat in §2.4 (the minimizer converges, the value diverges at D > 0) is correct and honestly stated. So is the degenerate w_tau = 0 limit.
- **Oscillator:**
  - With a positive stake the Euler–Lagrange equation is gamma x'' = w x, which gives the sinh (Euclidean) path. Midpoints 0.443409 vs 0.569747 were checked by hand.
  - The real-time oscillator needs W = -gamma omega^2 < 0.
  - Second variation eigenvalues gamma (n pi/tau)^2 + W give lambda_1 = +3, +0.2346, -0.1736, -0.75. J(x_cl + s sin(pi t/tau)) = J(x_cl) + s^2 lambda_1 tau/2, so J is unbounded below past the conjugate point. Correct: no minimum exists there, not merely a saddle.
- **Feedback split (§4):** Qdot = gamma mudot^2 + gamma Vdot^2/(4V) - (kT/2) d ln V/dt. I re-derived it by hand (k = (2D - Vdot)/(2V)). The mean and the width decouple, so the information term does not move the mean path.
- **Honesty of RESTATES-KNOWN:** yes. The PR says every step is published: Schmiedl–Seifert 2007, Aurell et al. 2011, Benamou–Brenier 2000, Schilder, Onsager–Machlup and Freidlin–Wentzell, plus Fleming–Mitter and Kappen for the Euclidean link. It says the GTAO information term is idle for the path, and that "what survives" is not a new theorem. All 21 DOIs resolve on Crossref (crossref.out), including Gray–Taylor 2007 "When action is not least".
- **Line cites:** CORE.md:27, 29, 42, 52, 66, 70 and 124, README.md:85, GENERALITY:46, bicausal PREREG:68, INFO_PHYSICS_ATTAINABILITY:127, MASTER_EQUATION:9 and :11, and PROCESS:38-41 all say what they are cited for. The one exception is blocker 1.
- **Wording:** no banned wording. No GR, QM, holography or force claims; RESULTS:11 and :43 explicitly disclaim them. "law" appears as a claim word only in the hypothesis sentence (see N1).
- **Checks:**
  - `checks/la_checks.py` was re-run at nice 19 (46 s). The output is identical to the committed la_checks.out: RESULT PASS.
  - LeastAction.lean sha256 d954688b... matches LeastAction.out. The statements are correct by inspection: Cauchy–Schwarz, the terminal gap via linear_combination, no sorry.
  - The Lean file was not recompiled, per the load instructions.
- **Process:** the LA-TIME-1 FAILURES row is accurate (git times 23:15:26 and 23:15:36 vs the stated 23:19 and 23:20). PROCESS.md counts are 141 to 142, R1 32 to 33, consistent. Table column counts match the neighbouring rows.

### Non-blocking notes
- N1 RESULTS.md:43 says "stationary law" (the probability sense; CORE.md:124 uses the same words). Consider "stationary distribution" so "law" appears only in the hypothesis. PREREG.md:13 is locked, so leave it.
- N2 DERIVATION.md:69 and RESULTS.md:39 call the mean/width decoupling under full-state linear feedback "certainty equivalence (Fleming and Mitter 1982)". It is really exact decoupling. Certainty equivalence proper is the LQG partial-observation result (Simon 1956, Theil 1957). Either relabel it or add that credit.
- N3 PREREG sets X_0 = x0, so V_0 = 0. The terms gamma Vdot^2/(4V) and (kT/2) ln(V0/Vtau) in DERIVATION.md:44 and §4 are then singular at t = 0. Say V_0 > 0, or note the singularity. This does not touch the mean-path claim.
- N4 For full honesty, say in one line that the path-selecting heat gamma u^2 is ordinary drag dissipation of the decision coordinate. CORE's floor kT·Idot_M does not bound it (Idot_M = 0 open loop). RESULTS.md:7 nearly says this already.
- N5 la_checks 2e passes on the analytic lambda_1 sign; the n = 400 grid value is only printed. That is acceptable, since the grid agrees.
- N6 The Lean file sits outside formal/lean, so tools/check_lean.sh does not build it. This is disclosed in DEVIATIONS.md.

### Plain-language result
Minimizing the cost of judgment does reproduce a free particle's straight-line, constant-speed path, but that is already known from physics. It cannot produce a real swinging oscillator, because that would need a negative price, which the theory rules out. That makes the oscillator an open miss for the least-action route.

---

## Recheck of cf16d281 (Sat 28 Nov 2026, ~8:15 AM ET)

Head confirmed: cf16d2819d1f6b553a8e10079efcc3edcfc61b03, one commit on 12723b82, by Chad Mitchell <chad39@gmail.com>. Diff 12723b82..cf16d281 touches only three files: measurement/CLAIM_MAP_v2.md, theory/least-action-2026-11-27/RESULTS.md, and theory/least-action-2026-11-27/DERIVATION.md (11 insertions, 11 deletions). Locked files (PREREG.md, LOCK.txt, gate_read.md), CORE.md, README.md and THEORY.md are untouched. Nothing was posted to GitHub. premerge, pytest and check_figures were not run. The clone was deleted after this recheck.

### Result: PASS

Both blockers are resolved. The non-blocking notes that the author took up are also in place. Nothing new broke.

### Blockers, rechecked
1. **RESULTS.md:36 path.** Now cites `records/notes/rnd-2026-11-26/stepback/TRACKING_FIRST.md:99`. That file exists on this head and line 99 is still the Caticha-type "Deleted" row. PREREG.md:15 was left with the old path, correctly, because it is locked.
2. **Open miss wording, and LA1.**
   - RESULTS.md:9 now reads "Harmonic oscillator: open miss", with the A8 diagnosis and next test `RESULTS.md:51`.
   - RESULTS.md:11 now reads "free particle RESTATES-KNOWN; real-time oscillator: open miss (negative stake excluded by A8; no J minimum past τ=π/ω)", plus the diagnosis and the same next test.
   - RESULTS.md:18 (LA-HO ledger row) now reads "Open miss (criteria (ii) and (iii) of PREREG.md §2): needs W=-γω²<0, excluded by A8; no J minimum past τ=π/ω".
   - CLAIM_MAP_v2.md:962 (LA1): source retargeted from RESULTS.md:17 to RESULTS.md:11. The outcome cell now matches that line: "free particle RESTATES-KNOWN; real-time oscillator: open miss (negative stake excluded by A8; no J minimum past τ=π/ω)".

### Non-blocking notes, rechecked
- N1: RESULTS.md:43 now says "stationary distribution".
- N2: DERIVATION.md:69, RESULTS.md:39 and RESULTS.md:51 now say "exact decoupling". Fleming and Mitter 1982 is still cited at :69 and :39. RESULTS.md:19 still says "certainty equivalence" in the locked_prediction cell, which quotes the PAPER wording; that is the right place to leave it.
- N3: DERIVATION.md:44 and :69 now note that the preregistered start X_0=x_0 sets V_0=0, so the width terms diverge at t=0, and that this does not affect the mean-path claim.
- N4: RESULTS.md:7 now has the drag line: the path-selecting heat is ordinary drag γu², and CORE's floor kT İ_M does not bound it (İ_M=0 in open loop).

### Checks
- `tools/check_claims.py` at nice 19, OMP_NUM_THREADS=1: RESULT PASS (the :11 anchor holds).
- `tools/banned_words.py` at nice 19, OMP_NUM_THREADS=1, after fetching origin/main (f6610917) and deepening enough for a merge-base: RESULT PASS, 0 fails.

### Non-blocking nit (new, not a blocker)
RESULTS.md:11 repeats the diagnosis already on line 9, and the outcome clause starts in lowercase after the bold heading. Fine as an anchor for LA1.

The first-read math and honesty findings are unchanged: the free-particle match still restates known results, and the real-time oscillator is now correctly logged as an open miss.
