*Record copy, added 29 Nov 2026. This is the independent reader's file for PR #324 (head 58a8363, outcome BLOCK). It is unchanged except for these edits: (1) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names, and a scratch Lean folder written "a scratch Lean copy (name)", and two names of other folders on that machine dropped from the last line's list of what the reader did not touch; the reader's scratch scripts, logs and outputs named below are not in the repository. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

# PR #324 independent math read (controller-price chain)

*Reader: independent (not the author). Sunday 29 November 2026, 1:20 AM EST. Head read and re-confirmed live: `58a8363914e7156aa282fa4c1e109e9a6ade5f78` (OPEN). Fresh clone of `main` `c7791b1` in `pr324-rd` (deleted after). README.md and CORE.md read in full on main. Nothing edited, pushed or merged.*

## Outcome: BLOCK (four small fixes: wording and one process log line; the math holds)

The numbers, lock order, scoring and Lean all check out. Every AC row is scored exactly as locked, and I reproduced each outcome with my own code. The block covers four things: three uses of "law" outside the hypothesis, two post-hoc readings that go past the evidence ("vanishes", "wave-carrying length"), a short answer and ledger anchor that state AC-5 without its weakness, and an unlogged process miss (no independent gate read, which `process/PREREG_GATE.md:23` calls a process miss; it repeats `OSC-GATE-1`). The author can fix all four by rewording or by appending one line. After the fix, a re-read of that commit is enough.

Note for Ace: my premerge run passed 97/97 and wrote `58a8363….ok`. Do **not** merge this head. The fix commit will need its own premerge.

## Required fixes (BLOCK)

1. **"law" outside the hypothesis** (same class as the #323 block):
   - `theory/actuator-price-chain-2026-11-28/RESULTS.md:39`: change "the scaling law \(\beta\)" to "the scaling exponent \(\beta\)".
   - `theory/actuator-price-chain-2026-11-28/DERIVATION.md:15`: change "the model law is assumed, not derived" to "the model form is assumed, not derived".
   - `theory/actuator-price-chain-2026-11-28/lean/APC.lean:10` (comment): change "(a stated model law," to "(a stated model form,". This is a comment only. Re-run Lean after the edit; `APC.out` should not change.
2. **Post-hoc readings that overreach**, `RESULTS.md:43`:
   - Change "Under a read price that grows with \(n\) the damping vanishes with \(n\) on the sparse pairs" to "Under a read price that grows with \(n\) the damping falls with \(n\) on the three sparse pairs (slopes −1.04, −1.64, −1.20 over \(n=24..48\); post-hoc, best-found sets); whether it goes to 0 is not shown yet". Three points per pair on best-found sets do not show vanishing. My better set at \(n=24\) (below) moves one arm-U sparse slope by 0.16, so these slopes carry error of that size.
   - Change "a medium with a finite wave-carrying length \(\ell^*(c)\)" to "a finite actuator spacing \(\ell^*(c)\)". No wave transport was computed. At the quoted point (\(c=10^3\), \(w=100\)) the spacing is 1.71 stores, which is close to dense.
   - `measurement/CLAIM_MAP_v2.md`, row APC1: change "three sparse pairs suggest vanishing, post-hoc" to "three sparse pairs show damping falling with n, post-hoc". In the same row, "at fixed price the damping stays bounded in n at fixed price" repeats itself; drop the first "at fixed price".
3. **The short answer states the weak hit as plain fact**, `RESULTS.md:9`. After "the damping stays bounded in n at fixed price", add "(AC-5, a locked hit that is weak: dense prices dominate the median; at sparse prices alone, on best-found sets, not shown yet)". Keep the phrase "bounded in n at fixed price" on line 9, because the APC1 anchor cites it.
4. **Unlogged process miss: the gate read.** `PREREG_GATE.md:23` says that a run which skipped the independent gate check "says so in its RESULTS.md; that is a process miss". `RESULTS.md:3` says so, but `process/FAILURES.md` has no row for it. This repeats `OSC-GATE-1` (FAILURES.md:241), whose update said the next prereg would commit a `gate_read*.md` before RESULTS. This folder has none. Fix: append an `APC-GATE-1` (medium) entry at the end of `process/FAILURES.md`. Prediction/risk: the G1 to G5 gate needs a separate reader before the run. Miss: a same-agent pass only, no `gate_read*.md`, and the second time after OSC-GATE-1. Cause: the update to OSC-GATE-1 did not take. Update: no new rule, and the next prereg commits its gate read before the run. Append only; no anchors move.

## Rederivation table

| Claim | Where | My check (own code, nice 19, four thread variables 1) | Status |
|---|---|---|---|
| \(J_{\mathrm{LQ}}=\sigma^2\mathrm{tr}P_{yy}\) | PREREG §1 | Riccati (scipy), Hamiltonian ordered-Schur and closed-loop Lyapunov at n=6 S={1,4,6}, n=4 S={1}, n=10 S={2,5,9}, n=14 S={1,4,6,9,11,14}, both w: agree to ≤6e-12 rel | OK |
| All-store closed form | AC-1, PREREG:62 | By hand: per mode \(p_{12}=\sqrt{\lambda^2+w}-\lambda\), \(p_{22}=\sqrt{2p_{12}}\), so \(J=\sum_j p_{22}\). Numeric agreement ~1e-16 at n=4,6,48 | OK |
| Integer stabilizability test | D3 | PBH: eigenvalues \(\pm i\omega_j\) are distinct, and a left eigenvector against \(B\) gives \(v^{(j)}_k\). The test is exact. n=3 S={2} is uncontrollable | OK |
| Exhaustive \(J^*(m)\), n=10,12,14 | `checks/run/exh_*` | My full enumeration: identical J and identical argmin sets at every m, both w | OK |
| AC-8 miss | RESULTS:30,35 | n=14, m=6: search +0.292% (w=1), +1.484% (w=100); optimum (1,4,6,9,11,14) at both w | Confirmed |
| Search error at n=16 (new) | — | My exhaustive n=16: the locked search misses at w=1 m=8 (+0.228%, best (2,3,5,7,9,11,14,15)) and w=100 m=7 (+0.694%, best (1,4,6,9,11,14,15)). No n=16 bar changes (AC-2 and AC-7a m*(16) are unchanged) | New info |
| Re-score n≥16 sets | hs tables | All 208 best-found sets re-solved by my code: identical J | OK |
| Beat best-found (n≥16) | AC-8 caveat | Iterated local search with pair shifts. n=24 w=100 m=6: (3,7,10,15,18,22) J=35657.98872 vs 35813.5053 (−0.434%). n=48 w=100 m=13: (3,7,9,14,17,21,24,28,31,35,40,42,46) J=62451.76433 vs 62759.52803 (−0.490%). n=48 w=100 m=12: J=72821.36398 vs 72932.32086 (−0.152%). Not improved: n=24 w=1 m=3,4,7,9; n=24 w=100 m=9,14; n=48 w=1 m=6 | Search error ≥0.49% at n=48 |
| m*(c), AC-2..AC-9, ζ* | `apc_results.out` | My own scorer reproduces every listed m*, C4/C5 set, slope, median, fraction and S* | OK |
| AC-2 miss (+1 at n=48, w=100) | RESULTS:11,23 | With my better m=12 and m=13 sets: J(12)−J(13)=10369.6 > c=10^4, so m*=13 still. The margin is 3.7% of c, and both values are upper bounds. The miss stands on the best known sets but is fragile | Stands, fragile |
| Better n=24 set's effect | AC-5 post-hoc | m*(c) unchanged at every grid price. S* at c=1e4 changes, ζ*(24) goes from 0.04356 to 0.04896, and the w=100 sparse slope goes from −0.395 to −0.555. The locked AC-5 median is unchanged (BOUNDED) | Locked outcome unchanged |
| ζ* ∝ c^{−0.69} | RESULTS:14,39 | Least squares over the five points c=10..10^3 gives −0.676; −0.69 is the two-endpoint slope | Minor (N1) |
| β=0.344 (w=1) | RESULTS:14 | 0.3443 | OK |
| Spacing 1.71/1.68/1.71, ζ*=0.1818 | RESULTS:12 | Reproduced | OK |

## Lock order (`PREREG_GATE.md:27`)
- `PREREG.md` sha256 = `7b06592a…304b` = LOCK.txt. `git diff a6f918c HEAD -- PREREG.md` is empty.
- Branch activity (GitHub, times in EST): branch created at 63d079f at 19:35:39 EST; 1f1afe8 (helpers, toy output, `OUTPUTS.hashes.txt`) pushed at 19:38:22 EST; f832e7b at 20:19 EST; merge f51bdb5 at 00:10 EST; 58a8363 (run outputs) at 00:12 EST.
- `OUTPUTS.hashes.txt`: 7/7 verify. `RUN.hashes.txt`: 46/46 verify. The helpers are unchanged since 1f1afe8.
- I re-ran the toy at nice 19 in a scratch copy. The output is byte-identical to `apc_toy.out` (sha `e3b3fd62…`, which matches the locked hash).
- Run timing: log times add up to about 3.25 h (56+195+945+10503 s; DEVIATIONS 2(c) says "about four hours", trivial). The scorer stdout ends at 22:53 EST, so the run started at about 19:38 to 19:40 EST, at or just after the helper push. That fits the launch rule. I could not confirm the fresh-clone step directly (the run dir is gone), but nothing contradicts it.
- The merge of main (c7791b1 via f51bdb5) touches no file in this folder.
- DERIVATION.md was edited after the run (58a8363, two wording lines, no content change). It is not a locked file.

## Scoring as locked
All ten rows are scored exactly as locked. AC-5 is a locked HIT, and RESULTS labels it weak with the 8/13 and 12/15 dense counts. That disclosure is adequate in the bullet (RESULTS:13) but missing from the short answer (fix 3). The AC-7 and sparse-only readings are labelled post-hoc and are not counted. Outcome MIXED is correct: AC-4 is NOT SCOREABLE, so Outcome S is not met.
One discrepancy, no effect: the lock's AC-7b filter is "m*(24)≥3" (PREREG:73), but `apc_score.py` (`ac7`) also requires m*(32), m*(48)≥3. I scored it both ways: the same 8 pairs and the same median (−0.0025). Optional: record it in DEVIATIONS.

## Non-blocking notes
- N1. `RESULTS.md:14,39`: write "\(c^{-0.68}\) (least squares, five points)" or say that −0.69 is the endpoint slope.
- N2. `RESULTS.md:35` and FAILURES `APC-SEARCH-1` say the search error at n≥16 is "not shown yet". It is now partly shown: at least 0.69% at n=16 (exhaustive) and at least 0.49% at n=48 (my better sets). The AC-2 +1 miss sits within about 3.7% of its threshold. Worth adding.
- N3. DERIVATION D4 (`DERIVATION.md:15`) says the band-top ζ* is of order ℓ*^{-2}, but the lock's Outcome S says "of order 1/ℓ*" (PREREG:81). The data fit ℓ^{-2} (−0.68/0.344 ≈ −1.97). Say so in DERIVATION. It is post-hoc, so do not touch PREREG.
- N4. D3 (`DERIVATION.md:13`): Lean proves only that the shape is zero under divisibility. "Zero shape ⇒ uncontrollable ⇒ J=∞" and the converse are both by hand. Say "the rest is by hand".
- N5. Pricing: c as the display's h per unit of count (`CORE.md:33-35`), and a as A (`CORE.md:42`), are stated as assumptions (PREREG:44-47). `CORE.md:40-43` keeps them outside the heat floor, and S-INFO (no information heat) is stated as a limit (PREREG:47,100; DERIVATION:25; RESULTS:49). This is faithful. Optional: one sentence in RESULTS "What it says" repeating S-INFO.
- N6. NEXT-STEP-STALE-1 is a record only. The fix lands in #322, and osc `RESULTS.md:90` is not edited here. Accurate. APC-FILTER-1, APC-BARS-1 and APC-GRID-1 are accurate and sized right.

## Prior art
"Largely known" is fair. The odds of being new (about 0.05) are if anything generous. These are missed and should be credited at `RESULTS.md:39`:
- Dhingra, Jovanović and Luo 2014, CDC, doi 10.1109/CDC.2014.7040017. Adds a per-actuator sparsity price (row-sparse K) to the H2/LQR cost, with an example on a 20-mass spring chain. This is close to arm U.
- Zare, Mohammadi, Dhingra, Georgiou and Jovanović 2020, IEEE TAC 65(8), doi 10.1109/TAC.2019.2948268 (actuator selection by proximal methods).
- Münz, Pfister and Wolfrum 2014, IEEE TAC 59(11), doi 10.1109/TAC.2014.2351673 (H2/H∞ placement with an ℓ0 count).
- Damper placement on n-mass chains: arXiv:2505.15640, "Damping optimization of discrete mechanical systems – rod/string model". It finds a single-damper optimal position independent of n, which is close to the n-independence reading. Also arXiv:2606.17748, "Optimal placement and tuning of pointwise dampers for vibrating strings via a Lyapunov framework".
Suggest odds of about 0.03 for items 2 and 3.

## Lean
`lean/APC.lean` compiled in a scratch Lean copy (pr324-reader) with `lake env lean` from `formal/lean` (nice 19, thread vars 1). Exit 0, no `sorry`, `admit` or `native_decide`. Axioms: `propext`, `Classical.choice`, `Quot.sound` for all four lemmas, identical to `lean/APC.out`. The file proves what D1 to D4 say and nothing more: monotone infimum, argmin antitone in the price, a sine node under divisibility, and the cell minimizer for an assumed \(A\ell^2+c/\ell\). The sparse Riccati cost is not claimed.

## Housekeeping
- `CORE.md:7` and `README.md:7` are byte-identical on main and on the PR head. CORE, README and THEORY are untouched by the PR.
- CLAIM_MAP: one row (APC1) appended at the end of the headline ledger, before `claim-rules`. No anchor shifted. Its anchor `RESULTS.md:9` "bounded in n at fixed price" is present. Dependency TW1 exists (CLAIM_MAP:963).
- FAILURES: append only, five entries, no deletions.
- Banned words: none added (premerge `check_consistency` PASS). The "law" items in fix 1 and "cannot" at RESULTS.md:15 are outside that lint. Optional: change "cannot see" to "do not see".
- Premerge, run by me unpiped: 97 of 97 jobs passed at 58a8363 (log `pr324-reader-premerge.log`).
- Reader artifacts: `pr324-reader-artifacts` (my scorer, exhaustive n=16 tables, improvement runs, Lean and toy outputs).
- I deleted my clone and scratch dir `pr324-rd`. I left a scratch Lean copy (pr324-reader) (my Lean copy only). I did not touch `gtao-premerge.lock`, other workers' dirs.
