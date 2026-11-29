# DEVIATIONS: what missed or changed against `PREREG.md`

*Saturday 28 November 2026, 19:58 America/New_York. `PREREG.md` (lock `LOCK.sha256`, commit `97e15c5`) is unchanged. The full run of `checks/nest_checks.py` was made from a fresh GitHub clone at `3cdaa8f` (helpers and toy-output hashes in `checks/SHA256SUMS_toy`, pushed and seen with `git ls-remote` first); its output is `checks/nest_checks.out`. Tally: 15 predictions HIT, 1 MISS (P3's slope). Two further locked statements are refined by the run: the "if and only if" in P2 and the shape of P8. Each is stated below with its cause and the fix to the claim. No locked number was changed.*

## D1. P3 slope: open miss (model prediction)

**Locked.** In the non-quadratic example the total variation between the free-energy marginal and the minimum-fold distribution falls as \(\gamma^{-1}\); least-squares slope of \(\log \mathrm{TV}\) on \(\log\gamma\) over \(\gamma\in[8,64]\) in \([-1.3,-0.7]\).

**Result.** Slope \(-0.480\) (full run; \(-0.500\) in the toy run). TV values 0.0337, 0.0243, 0.0174, 0.0124 at \(\gamma = 8, 16, 32, 64\). Miss.

**Cause.** The prediction used the size of the argmin shift (order \(1/\gamma\)), not the size of the density ratio. In the example \(\Phi=u^2/2+k(u)(y-0.7u)^2/2\) the marginal over \(y\) is the minimum-fold density times \(k(u)^{-1/2}\), which is order 1 and varies over the \(\gamma^{-1/2}\) width of the distribution, so \(\mathrm{TV}\sim\gamma^{-1/2}\), slope \(-1/2\). The observed \(-0.48\) is that slope with the finite-range correction. The error is mine, in the predicted exponent, not in the code. This is consistent with `theory/COADAPTATION.md` §8 CA4 (2), which says the correction to the parent's argmin is \(O(1/\beta)\): the argmin and the distribution are different objects.

**Fix to the claim.** `NESTING.md` N3 states the \(\gamma^{-1/2}\) rate, labelled by this run (a numerical rate in one example, not a theorem). The min-fold and the free-energy fold agree exactly for quadratic wells whose Hessian does not depend on the parent's design (P3_LQ, relative difference \(2.4\times10^{-14}\)) and differ at the width scale otherwise. Next testable step: derive the rate for a general smooth \(k(u)\) (Laplace expansion of the marginal), not shown yet.

## D2. P2 "if and only if": the converse half over-claims

**Locked.** The folded parent game is a weighted potential game with potential \(\Phi^*\) *if and only if* \(h_p\) does not depend on the team's state \(y\).

**Result.** (a) HIT (300/300 below \(10^{-12}\)), (b) HIT (300/300 above \(10^{-6}\)). Two refinements found while writing the helper, both in the full-run output: (c) with a common team term \(h_p=\omega_p d(y)+k_p(u_{-p})\) the folded game is a weighted potential with potential \(\Phi^*(u)+d(y^*(u))\), not \(\Phi^*\) (residual \(2.7\times10^{-15}\); \(\Phi^*\) alone fails in 100% of draws); (d) when the team's response does not depend on \(u\), any \(y\)-dependence of \(h_p\) keeps a potential (300/300).

**Cause.** The statement was a sufficient condition written as a characterization. The exact characterization is: the folded game is a weighted potential game iff the game with costs \(\tilde h_p/\omega_p\) (\(\tilde h_p(u)=h_p(u_{-p},y^*(u))\)) is an exact potential game. \(y\)-free \(h_p\), a common \(d(y)\), and a \(u\)-blind team are three cases of it (`NESTING.md` N3, `post_lock_checks.py` C4, 200/200 agreement between the four-cycle test of the folded game and of the reduced game).

**Fix to the claim.** `NESTING.md` states the exact condition and drops "if and only if \(h_p\) is \(y\)-free". P2's two scored outcomes (a), (b) hit as stated.

## D3. P8: the instability band is two-sided

**Locked.** A finite threshold speed ratio exists; the whole is stable above it and unstable below it.

**Result.** HIT as scored (equal speeds unstable; stable at ratios 30 and 100; upper threshold 11.4124 equals the closed form \(\rho_{hi}\) to \(10^{-6}\) relative). The sentence "unstable below it" is wrong for very small ratios: the whole is unstable on \(\rho\in(0.0876242, 11.4124)\) and stable on both sides, the two edges multiply to 1 (product 1 to six digits), by the symmetry \(\rho\leftrightarrow1/\rho\) of the F2 ring.

**Fix to the claim.** `NESTING.md` N5 states the two-sided band (Routh–Hurwitz, \(2\rho^2+(4-c^3)\rho+2>0\) for stability), and the reading "the team must be fast, or slow, enough relative to the parent, and not comparable" replaces "fast enough".

## D4. Checks added after the lock (disclosed)

`checks/post_lock_checks.py` (hash in `checks/SHA256SUMS_post`; the script, its hash and its output all arrived in commit `f1156f6`, so the hash does not precede the run in the commit order; output `checks/post_lock_checks.out`, reproduced from a fresh clone at `f1156f6`) was added after the full run of `nest_checks.py`. It checks claims written in `NESTING.md` that no locked prediction covers: the ancestor–descendant identity \(D_{ad}G_a=D_{ad}G_d\), the fold of a subtree in a top-down hierarchy, the closed form of the share-mismatch gap, the world-as-root identity, and the exact fold criterion. All four are identities of the derivation (CONSISTENCY_CHECK); none was preregistered, and a hit here is information about 0 on the theorem.

## D5. Process notes

- **Toy outputs seen before the helpers were locked.** I ran `nest_checks.py` in toy mode while writing it and read its lines (including the P3 slope, \(-0.50\), and the P8 lower edge) before `SHA256SUMS_toy` was pushed. A toy run is allowed by `process/PREREG_GATE.md:27`; the prediction file was already locked, and no threshold, seed or scored value was changed after seeing a result. One non-scored vector (the inner-level mismatch in P9's context line) was changed to avoid a coincidence. `checks/toy_smoke.out` already carries the scored P3_slope, P8 and P9 values (the toy path is the same code), so the D1 miss was visible before the helper lock. The miss was not fixed in the code, because the code was right and the prediction was not.
- **Files read in pieces.** The tool truncated long outputs, so `README.md` and `CORE.md` (and the other files named in the brief) were read in byte chunks; a few wide table rows were cut with `cut -c` when printed. Nothing in this folder depends on a table cell that was not read in full.
- **Lean file not in the audited build.** `formal/lean/GTAO/Nesting.lean` compiles with `lake env lean` from `/tmp/gtao-lean/formal/lean` and every lemma depends on `propext`, `Classical.choice`, `Quot.sound` and nothing else (`checks/lean_axioms.out`), but it is not imported by `GTAO.lean`, so `AUDIT.json` (2342) is untouched. Registering it there needs the full `tools/check_lean.sh` build and a new audit count; that is the next step for whoever merges.
- **Solver warning.** One `fsolve` call in the nonlinear fold check (P6c) prints a "not making good progress" warning to stderr in the full run; stdout, which the test compares, is unaffected, and the check's tolerance is met with margin (\(-8\times10^{-6}\) against \(10^{-8}\)).


## D6. Corrections after the independent read of PR #321 (28 November 2026, evening)

The independent reader (head `8a19887`, `records/reviews/pr321_2026-11-28/READER.md`) blocked on three false or inconsistent statements inside PROVED or KNOWN items. No bar, seed or scored value changed; the locked run and its outputs are untouched.

- **B1 (N1 gluing).** The text had P and Q swapped against its own proof. Now \(P-Q=c(u)-d(y)\), \(\Phi=P+d(y)=Q+c(u)\); `Nesting.lean` `glue_potential` and `glue_potential_eq` were restated to match (U moves with P, Y moves with Q) and recompiled in `/tmp/gtao-lean`; axioms unchanged (`checks/lean_axioms.out`).
- **B2 (Theorem N item 2).** "Nash and the joint optimum coincide" and "convex in each design gives minimizers" are dropped. The proof gives: every minimizer of \(\Phi\) is a Nash point, and the Nash set does not depend on \(\omega\). Counterexample \((xy-1)^2\). Restated in `NESTING.md` (item 2, the proof, "Two accountings"), the ledger rows NEST-TOPDOWN and NEST-SHARES, and the hall-monitor note R1.
- **B3 (Theorem N item 4).** \(\pi\propto\exp(-\sum_c\gamma_c\Phi_c)\) over the components of the coupling graph; one \(\gamma\) when the graph is connected or the \(\gamma_c\) agree. Restated in `NESTING.md` §0 item 1, item 4 and its proof, item 5's heading, the NEST-TOPDOWN row, and the hall-monitor R1.
- **Non-blocking, fixed:** N7 convexity needs \(g>0\); "no condition grows with depth" is now "no new kind of condition"; N4(a) is under the matched condition; the 19.3% is among candidates already meeting both monotone conditions; D4's hash-order sentence and D5's toy-output sentence are reworded; hall-monitor R2's bound is in \(\beta\)-scaled units and §6 is marked a design outline (P3 is a control; the minimum effect and the factor are placeholders until locked); Jensen's year is given as 2010 in print (vol. 43), 2008 online.
- **Not done:** the reader's literature points (log-linear learning with heterogeneous noise, Gibbs/Markov-random-field nesting, and a line-by-line match of Cui–Shanbhag Proposition 2 and Kulkarni–Shanbhag to cases (i) and (ii)) are not searched or verified yet; the matching in section 9 is by structure. The rate of the minimization fold for a team curvature that is even about the minimum may be \(\gamma^{-1}\); not shown yet.
- **Added scope (the parent, at Chad's request).** Two PROVED (in-model) items beside Theorem N item 2: N2a (jointly convex differentiable potential on convex designs: Nash set = argmin, one point if strictly convex; credit Rosen 1965; counterexample (xy-1)^2) and N2b (the Boltzmann distribution concentrates on the joint optimum as every gamma_c grows; finite bound and continuous statement with compactness or coercivity and a unique minimizer for a point limit; credit Hwang 1980 and Laplace's method). Not predictions; nothing in the lock or any bar changed. Lean: `gibbs_mass_bound` (finite mass bound) added to `Nesting.lean` with the import `Mathlib.Analysis.SpecialFunctions.Exp`; the file is still outside `GTAO.lean`. The continuous convex step (Nash implies stationary implies global minimizer) is not formalized (it needs differentiability). `checks/concentration_checks.py` (hash `checks/SHA256SUMS_conc`) is a CONSISTENCY_CHECK. New ledger rows NEST-NASH-CONVEX and NEST-CONCENTRATE; the ledger's NESTING.md line numbers moved by 4 and 5 (two inserted paragraphs, one table row).
- **New check.** `checks/post_review_checks.py` (hash in `checks/SHA256SUMS_review`, same commit as its output) tests B1 (the corrected roles and the swapped form's failure), B2 (the counterexample and "every minimizer is Nash" in 300 draws) and B3 (a reversible chain whose \(\pi\) is the product, not one \(\gamma\)); it is a CONSISTENCY_CHECK added after the read.

## D7. Follow-up after the merge of PR #321 (28 November 2026, night)

PR #321 was merged after the independent reader's second read (PASS). This follow-up changes wording and adds one clause; no bar, seed, prediction or locked file changes.

- **Status wording.** "Independent read required before merge" is now "independently read (PASS, 28 Nov 2026)" in `NESTING.md` (header and §12), the `NEST-*` ledger rows. The hall-monitor note (header and status) and its `HALL-MONITOR` row say instead that the theorems it applies were independently read in PR #321 (PASS, 28 Nov 2026) and that its rules and readings are INTERPRETATION, not read as a page in their own right.
- **N2b, the reader's two notes.** (i) The continuous statements are stated as conditional on the Boltzmann form (the diffusion stationary distribution of CA-D) and as leaving the finite-menu setting of §1; (ii) the proof of (b) takes a reference measure with full support on \(X_c\). The NEST-CONCENTRATE row says the same.
- **Hwang DOI.** The reader asked for it in `crossref_check.py`. That file is hash-locked in `checks/SHA256SUMS_toy` (the hash check of `tools/check_consistency.py` fails on any edit), so it is unchanged; `checks/crossref_followup.py` imports its list and adds `10.1214/aop/1176994579`. Output `checks/crossref_followup.out`: 18 of 18 resolve (the locked `crossref.out` still reads 17 of 17).
- **`CORE.md`.** One short section, "The chain: co-adaptation, swarms, oversight and nesting", placed after the layer-count paragraph and before the final "Claim statuses" line (corrected after the independent read of #322, finding F1: the first version sat before "Status words" and moved the cited definition `CORE.md:165` to `:178`). It links existing pages with their existing labels and names the open parts as not shown yet; no new claim. Lines 1-169 of main's CORE.md are byte-identical, so `CORE.md:7`, `:15`, `:70`, `:72`, `:102`, `:104`, `:124`, `:149`, `:165` and every other cited line keep their numbers; `CORE.md:7` equals `README.md:7`. Its scope sentence says the potential identity, the Nash set and the matching criterion are statements about costs and rates at one instant, so they apply at every instant, and that whether the strengths stay matched over time is a separate condition; its "not shown yet" list is NESTING.md §10 in full, with the hall monitor's R5 (delay and drift together) attributed to the hall monitor.

## Minimal ledger (process/MISS_LOG_TEMPLATE.md; every miss and hit gets one row)

**Lock reference:** `97e15c58e1d4ebbbfa5ab5e74824a0b2a692d2ad` (PREREG.md, unedited; helpers locked at `3cdaa8f1fe2dbef07900dcb922b292e2e8c2c634`; full run from a fresh clone at that commit).  
**Logged at (ET):** `2026-11-28 20:06 ET`  
**Breach check:** `none` (PREREG.md hash verified by `tools/test_nesting_checks.py`; no threshold, seed or scored value changed after a result was seen; the post-lock checks of D4 are disclosed and unscored)

| prediction_id | locked_prediction (value/band) | outcome | miss (signed size & direction, or HIT + info) | location | stake_x_info | update | breach_check |
|---|---|---|---|---|---|---|---|
| `P1` | top-down hierarchy is a weighted potential; residual < 1e-12 in 300 draws (identity; CONSISTENCY_CHECK) | max cycle residual 4.4e-15, max potential residual 7.1e-15 | HIT (info about 0) | model | low | none | none |
| `P2a` | fold with y-free h_p: residual < 1e-12 in 100% of 300 draws | max residual 2.0e-15, 300/300 | HIT | model | low | none | none |
| `P2b` | fold with y-dependent h_p: residual > 1e-6 in at least 90% of 300 draws | 300/300 above 1e-6 | HIT | model | low | none | none |
| `P2-IFF` | the folded game is a weighted potential iff h_p does not depend on y (stated as a characterization) | common team term and u-blind team are counter-cases (INFO P2c, P2d) | MISS on the converse half (refined, not a scored band) | model | medium | NESTING.md N3a states the exact criterion; D2 | none |
| `P3_identity` | marginal equals free-energy fold to 1e-10 | 1.0e-11 | HIT (identity) | model | low | none | none |
| `P3_three_levels` | three-level chain at matched gamma: TV to Boltzmann < 1e-10 at three clock settings (added in the helper before lock) | 4.4e-12 | HIT | model | low | none | none |
| `P3_slope` | slope of log TV on log gamma in [-1.3,-0.7] over gamma in [8,64] (rate gamma^-1) | -0.480 | MISS: +0.22 above the band edge -0.7; rate is gamma^-1/2 | model | medium | NESTING.md N3b states gamma^-1/2; D1 | none |
| `P3_LQ` | LQ: parent's marginal covariance equals the inverse Schur complement, rel diff < 1e-12 | 2.4e-14 | HIT | model | low | none | none |
| `P4` | detailed balance of averaged chain < 1e-12 at clock ratios 1, 20, 1000 (identity) | 5.7e-14 (full chain), 1.4e-16 (averaged) | HIT (info about 0) | model | low | none | none |
| `P5` | 3x mismatch: TV between clock ratios 1 and 20 > 1e-3; cycle identity to 1e-12 | TV 0.1706; identity 3.6e-15 | HIT (info about 0) | model | low | none | none |
| `P6a` | Schur fold keeps modulus m: no violation in 10,000 draws (tol 1e-9) | 0 violations; fold gains >= 7.4e-3 | HIT | model | low | none | none |
| `P6b` | converse has >= 0.5% counterexamples among candidates | 1010 of 5235 (19.3%) | HIT | model | low | none | none |
| `P6c` | nonlinear fold: no violation (tol 1e-8) | margin 8.1e-6 | HIT | model | low | none | none |
| `P7` | LQ team-block antisymmetric A: Tr(S Sigma)=d exactly; parent marginal differs from Schur^-1 by > 1e-3 in >= 90% of 300 draws | trace dev 3.6e-15; 99% of draws | HIT | model | low | none | none |
| `P8` | finite threshold speed ratio; stable above and unstable below, six ratios | upper threshold 11.4124 (closed form); lower edge 0.0876 also exists | HIT as scored; MISS on 'unstable below it' (band is two-sided) | model | medium | NESTING.md N5 C4 states the two-sided band; D3 | none |
| `P9` | share mismatch: gap > 0 at 2x and 0.5x, 0 aligned, ratio 1.1x/1.05x in [3.2,4.8] | gap 0.489, 0.192; ratio 4.14 | HIT | model | low | none | none |

Root cause of the three model rows: R3 for D1 and D2 (the exponent and the iff were stated from the size of the argmin shift and from the sufficient case, before the helper was run, and not from a derivation of the density ratio and of the exact folded-game criterion); the P8 sentence is the same kind of statement made from the structure of the F2 ring before the closed form was written down. The fix in each case is in the claim (NESTING.md), with the locked line and the first outputs kept.
