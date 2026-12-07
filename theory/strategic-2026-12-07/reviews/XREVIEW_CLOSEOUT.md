# XREVIEW — GTAO closeout audit (ITEM.md)

Hostile referee pass. Item: `TARGET/ITEM.md` (closeout audit, 7 December 2026). Code: `TARGET/code/` (prior-item certificates; none are cited by ITEM.md). Lean: `TARGET/lean/` is empty. `TARGET/lean_work_link/GTAO/Strategic/` has no `.lean` files. Priors in `TARGET/prior/` were used only to check claims this item makes about them.

Status: finished

## Outcome

**PASS WITH FIXES.** The 159-row status census, the 56 ledger lines, CORE §9, the selection-band formula, and the inline counterexamples that carry the tight / droppable / missing-converse labels check. Two sentences over-include what is pinned or still open. No labelled claim is false. Nothing in the item is offered as a new proof of CT29, CT31, CT32, ledger-section U3, or a SWARM- or NEST- row.

## Per-claim table

| Claim | Line | Rating |
|---|---|---|
| SUM-counts (96 / 47 / 15 / 1; 16 rows in 9 gaps; 21–38 then 22–40; ranks 1–3 are 8–14) | 7–11, 256–268 | CORRECT |
| SUM-partiii phrase “the miss count … [is] pinned” | 9 | OVERCLAIMED |
| SUM-partiii (band, two timing constants, binomial rule, two-class refutation) | 9, 177–201 | CORRECT |
| SUM-finished | 270–279 | CORRECT |
| U1–U13 | 17–27, 157–158 | CORRECT |
| D1–D16 | 28–40, 159–161 | CORRECT |
| E1–E5 | 41–45 | CORRECT |
| P1–P8 | 46–52, 162 | CORRECT |
| BB1–BB9 | 53–60, 164 | CORRECT |
| BP1–BP8 | 61–67, 163 | CORRECT |
| CA1a–CA1m | 68–77, 166–169 | CORRECT |
| CY1–CY3 | 78–80 | CORRECT |
| SP1–SP7 | 81–87 | CORRECT |
| H1–H13 | 88–99, 165 | CORRECT |
| S1–S18 | 100–111, 167–175 | CORRECT |
| BR1–BR3 | 112–114 | CORRECT |
| SE1–SE5 | 115–119 | CORRECT |
| N1–N5 | 120–123, 170 | CORRECT |
| PG1–PG8 | 124–131 | CORRECT |
| PH1–PH4 | 132–135 | CORRECT |
| TR1–TR10 | 136–145 | CORRECT |
| SL1–SL11 | 146–156 | CORRECT |
| B-sec9 | 206–217 | CORRECT |
| B-readme (four README lines) | 217 | CORRECT |
| B-ledger-56 | 219–244 | CORRECT |
| B-strategic-open, except the parenthetical on line 246 | 246 | CORRECT |
| B-strategic-open parenthetical “(PG3–PG6, PH3–PH4)” | 246 | OVERCLAIMED |
| B-omits | 248 | CORRECT |
| C-ranks | 251–268 | CORRECT |
| CITE-known (LP duality; reversible normalization) | 50, 166 | CORRECT |
| NOVEL | — | CORRECT |
| FRISTON-BEER | — | CORRECT |
| LEAN | — | CORRECT |
| CODE-RERUN | — | CORRECT |

No row is FULLY GENERAL or RESTRICTS THE CLASS inside ITEM.md. Those labels live in the priors. This item’s generality labels are tight-proved, droppable-proved, missing converse, and unclear. They match the witnesses below. None is understated.

## Method

Every Part A row was read. Status counts were parsed, not trusted. Every backticked `file:line` in ITEM.md resolves: 314 repo citations and 79 prior-item citations, no out-of-range line. The 56 OPEN ids were matched to `measurement/CLAIM_MAP_v2.md` and are `open` at the cited lines. Inline arithmetic was recomputed in `xreview_code/witnesses.py`. All thirteen scripts in `TARGET/code/` were rerun; each exited 0. ITEM.md cites no command, so there was nothing cited to mismatch. `TARGET/lean/` is empty, so `lake env lean` was not run. No `sorry` is introduced by this item.

## (a) Claims, with the check

### Census and budget (lines 7–11, 256–268) — CORRECT

Parsed statuses: tight-proved 96, droppable-proved 47, missing converse 15, unclear 1. Sum 159. The 15 missing-converse rows are BB7, CA1j, CY2, SP6, H12, S12, PG4, PG6, PH4, TR6, TR7, TR9, SL10, SL11, H13. The one unclear row is S11. Those 16 are exactly the nine Part C ranks. Run bounds: minima 1+4+3+2+3+3+2+2+1 = 21, maxima 2+7+5+4+5+5+3+4+3 = 38, plus 1–2 review runs gives 22–40. Ranks 1–3 are 8–14. The arithmetic in the summary matches the table.

### Part (iii) (lines 9, 177–201) — CORRECT, except line 9’s “miss count”

`THEORY.md:48` sets ε = 10/(σ Nₑ). `THEORY.md:55` sets the band to {𝒟 : J(𝒟) ≤ (1+ε+δ_meas) J*}. `THEORY.md:50` sets T_red by the factor 1−1/e and requires 10 T_red. `THEORY.md:57` and `CORE.md:150` reject when the upper Bin(n, 1−c) tail is below α, and refute the cross-scale bet on refutations in two classes. One miss at c = 0.999 and n = 10 has probability 1−0.999^10 ≈ 0.00996, which is the “about 1%” in `THEORY.md:57`. Independent Bernoullis with success probabilities ≤ 1−c are stochastically dominated by Bin(n, 1−c), so the same critical function has type I error at most the boundary size. Cities, nations, global economies, and the biosphere are excluded at `THEORY.md:47` and `CORE.md:146`.

Line 9 says the miss count is pinned. The integer m is the observation. What is pinned is the rule that turns an outcome into a miss (band, omitted charge, unexplained nonresponse, CT41). Line 201 says that correctly. Line 9 does not.

### U, D, E, P, BB, BP — CORRECT

Witnesses recomputed or read against CORE and `ITEM_04_terms_cap.md`:

- U3: identical flags, union 1/2; independent flags, union 3/4.
- U8: w = −1 and loss limits in [0,1] push the frontier to −1 while the realized score stays 0. Pairwise subtraction does not use the sign (`NOTE.md` as cited).
- U11: `CORE.md:13` is the free-option claim. Charging every old plan 1 for an unused port raises the optimum by 1.
- D8: two independent fair bits put mass 1/4 on 01 and on 10.
- D12: `CORE.md:29–31` already says one cap uses at most two rows and several constraints need not. Costs (0,0,1) with two caps 1/3 have unique optimum (1/3,1/3,1/3).
- D16: a persistent fair bit is supported on {00,11}; fresh fair bits disagree with probability 1/2.
- E1: sz = z for every z iff s = 1.
- E3: conditional means of X on {X=1} and of 1−X on {X=0} sum to 2, while the common-plan expectations sum to 1.
- E5: read-OR-send fees (0,1,1,1) have mixed difference −1. `CORE.md:122` states the same grid test.
- P3: J ≥ 1−√r at cap 0. Any finite λ fails λr ≥ √r for small r. Same counterexample at `ITEM_04_terms_cap.md:62`.
- P4: pure feasible value at cap 1/2 is 3/2. At λ = 2 the three penalized values are 1, 3/2, 1, so the dual is 1.
- P6–P7: the same λ = 2 makes the unsafe endpoint’s hinge cost 1, equal to the mixed feasible value. M > λ charges that endpoint extra.
- P5: one multiplier per inequality is the dual of a finite LP. A single scalar is the one-constraint case. Droppable, and the two-row conclusion stops at D12.
- BB3: the guarded example is the one `ITEM_05_generality.md` points at; cap-filtering the blind class is not the legal comparator (`CORE.md:39`).
- BB7: `STEP_08_measurable_and_infinite_limits.md:7` is the finite standard-Borel schedule. Lines 9–16 interchange monotone cost and ruin, not KL. Missing converse is the right label. The Part C warning not to reuse that prefix theorem as a bit converse is right.
- BB9: both constant guesses of Bern(1/4) have mean loss 1/2 under losses 2 and 2/3. h₂(1/4) ≈ 0.811 < 1 = kl₂(0‖1/2). Means in [0,1] do not license the formula.
- BP6–BP8: a bit at price 1/n has inf c/B = 0 with no free device; an unattainable larger ratio is a valid but non-sharp price. Matches the stated split between BP6 (tight) and BP8 (droppable).

CA1k’s “KNOWN detailed balance” sentence is the standard one: a summable strictly positive reversible measure on a nonexplosive irreducible chain normalizes to a stationary probability. Finite state space is not required for that sentence. CA1g correctly keeps normalization as its own tight hypothesis (flat potential on ℤ).

### CA1, cycles, split, hierarchy — CORRECT

- CA1a: `theory/COADAPTATION.md:57` already says matching pennies is uniform and not reversible. Convergence in distribution is not the detailed-balance side of CA1.
- CA1b: `theory/COADAPTATION.md:49` already says any rule with the same ratio, including logit and Metropolis, gives the same stationary distribution. The Moran derivation is not needed for the iff. Frequency-dependent fixation is outside CA-B (`COADAPTATION.md:39`). Droppable, not a new mechanism theorem.
- CA1e: unilateral rates 1 and an extra 00→11 at rate 2, reverse at 1. State 00 has out-rate 4 and in-rate 3, so the uniform distribution is not stationary. Unilateral ratios still match Ψ = 0.
- CA1h: `COADAPTATION.md:59` is the square residual (βᵢωᵢ−βⱼωⱼ) times the mixed difference. Equality is idle on a zero mixed difference. The hypothesis cannot be dropped on a nonzero one.
- CA1i: two-point costs 0,1 give mean 1/(1+e^β), not 1/(2β).
- CA1j / S12: `RESULTS.md:87` and `CLAIM_MAP_v2.md:1031` (SEL-EXCESS, status open) already say the Laplace limit is proved and a finite-β bound is not. The audit does not call the limit false.
- CY1: multiplying every rate by 10 multiplies currents by 10 and leaves log-ratio affinities fixed. `ITEM_02_cycling.md:39–48`.
- CY2: `ITEM_02_cycling.md:63–71` is the c<1 heat-bath bound; lines 82–93 send the harmonic sup-norm to 0 with TV to 1; line 142 says the local-norm-only claim is refuted. The path bound does not need c and does pay in path length. Missing converse, not a false sufficiency theorem. `c_bounds.py` reproduces TV ≥ 0.9499 at m = 10000 with ε < 0.020.
- CY3: a nonstrategic charge M times another player’s bit leaves rates fixed and moves the cost gap linearly in M. Same surcharge in `c_bounds.py`.
- SP5: 1−(3/4)² = 7/16 > 1/3.
- SP7: a tie at surrogate cost 1 with true costs 1±η loses 2η. Same arithmetic at `NOTE.md:33`.
- H4: lengths 1,2,3,3 at probabilities 7/8, 1/16, 1/32, 1/32 have mean 19/16. Four labels still need two fixed bits.
- H11: `theory/unified-2026-12-05/NOTE.md:71–72` sets Δ = 1−∏(1−δᵢ) and bounds path TV by Δ.
- H13: full support is the construction at `NOTE.md:23–25`. H2’s promise x=y needs no wire while the full table separates every exterior. Pairwise “no common distinguishing completion” is not transitive: if v is supported only at exterior 1 and agrees there with both u and w, while u and w disagree at exterior 0, then u merges with v and v with w, but u does not merge with w. No necessary-and-sufficient promised-tree test is stated in the cited notes. Missing converse is accurate.
- H12: `NOTE.md:81` leaves repeated scale changes open. The two-well TV 1/6 and the unit-per-level infinite sum are separations, not a converse.

### Selection S1–S18 — CORRECT

- S8: `RESULTS.md:12` and `:54` put a growth winner 0.03 above J* against ε = 0.01. SG1 is the premium bound (`RESULTS.md:19`). Shared ruin sends log growth to −∞ (`RESULTS.md:62`).
- S9: `COADAPTATION.md:47` is β = α(N−1), not σ Nₑ. Droppable down to the edge-ratio form, as CA1b–d.
- S10: a global rate factor η preserves π and sends the probability of no jump by a fixed H to 1.
- S11: the formulas are pinned and the class inputs are not. Unclear is the right label, not a hidden numerical theorem.
- S14: `RESULTS.md:91`, q = |x|⁴, mean d/(4β). For J = Σ xᵢ⁴ the Gamma calculation gives the same constant.
- S15: ∫ x e^{−βx} dx / ∫ e^{−βx} dx = 1/β on [0,∞).
- S16: under x² e^{−β x²} dx, E[x²] = E[x⁴]/E[x²] = 3/(2β) by Gaussian moments. Positivity of a continuous density at the minimizer is what SG3(c) uses; a pointwise value without continuity does not fix the local mass.
- S17: equal depth and equal dimension. Each well’s Gaussian excess tends to d/2 independently of its Hessian, because (1/2) zᵀ H z has mean d/2 under the matching Gaussian. Adding numerators and denominators preserves the limit. The limit need not pick one design.
- S18: cost 1 on an infinite-volume exterior makes every Gibbs normalizer infinite. A local Hessian does not define the expectation.
- S13: swapping fecundities 1 and 2 reverses the long-run order with costs held fixed. Positive share at finite H is `ITEM_03_population.md:130`.

### Nash, security, population, tracking, learning — CORRECT

- N2: `ITEM_01_transfer.md:55–62` and `t_transfer.py`. Row risk 1/2 + pq/2 ≤ 1/2 forces pq = 0; column risk (1−p)q ≤ 1/2. Row cost 1−p. At q = 0 the unique row reply is p = 1, where column’s unique reply is q = 1. At q > 0 row must take p = 0, where column’s unique reply is q = 0. Every slice contains action 0. The row correspondence is closed and not lower hemicontinuous at q = 0. Debreu’s repair (continuous, nonempty, compact, convex values; own-quasiconvex continuous cost) is the right sufficient package; this item does not claim to have proved it. Lower hemicontinuity is not necessary in every game, as the row says.
- N1 is droppable because fixed simplices are stronger than that package. N4’s shared matrix [[2,3],[3,1]] has a strict Nash at cost 2 and a team minimum at cost 1.
- N5: Tarski’s real-closed-field decision procedure applies to the sentence written at `ITEM_01_transfer.md:64–70`. An approximation oracle does not decide a tight cap (D6). The label droppable-proved means rational data are stronger than needed, not that the decision procedure creates an equilibrium.
- BR1 matches the copier at `ITEM_01_transfer.md:28`: freeze b = 0 and action 1 looks safe and cheaper; the rule b = a makes action 1 cost 1 and ruin for sure. Unique reply is 0.
- SE1: columns (cost, risk) = (1,0) and (0,1) at cap 1/2. The worst-cost column is safe and the other is not.
- SE3: pure matching gives min max = 1 and max min = 0.
- SE4: A = [[0,−1],[1,0]] is skew. Column restricted to action 2 lets row guarantee −1.
- PG1: cost 1+a(1−2m). At fictitious m = 1, action 1 costs 0. At actual m = 0, action 0 costs 1 and action 1 costs 2.
- PG3: weight 2/3 on one fair bit. The aggregate exceeds 3/5 with probability 1/2. The deterministic mean 1/2 does not. Heavy-role saving 1/3 is `p_reserve.py`.
- PG6: (3) in `ITEM_03_population.md:91–95` contains S_H = Σ_t (1+2a)^t and the repair term HB a/σ. Not uniform in H. A contracting kernel is not shown to need fixed H. Missing converse.
- PG8: weight e/(σ+e) and bound 2j + W e/(σ+e) are equation (2) there.
- PH1 / PH3: odd N, R = 1/2 − m_N, limit 0. Finite hit 1/2, limit hit 1, including equality. `p_reserve.py` prints this for N = 1,3,9,31,101. Recovery R₂ = R₁+1 has terminal hit 0 and positive finite first-hit probability.
- PH4: a private fallback does not move a purely shared reserve. No structural criterion for every binding shared cap is given. Missing converse.
- TR6: β = ln 5 gives tanh(β/2) = (5−1)/(5+1) = 2/3. Stationary matching-pennies gain 1/2 > ln 2 / ln 5 ≈ 0.4307. `e_local.py` prints both. Contraction does not delete the switch term. It does not forbid every cancellation outside T3’s equal-clock potential. Missing converse matches `ITEM_04_tracking.md:184`.
- TR7: T4 pays one margin for stationary sensitivity and one for lag, and says the second is not proved necessary (`ITEM_04_tracking.md:103,185`).
- TR3: one bit redrawn with probability p stays biased by (1−p)^k / 2. No uniform tick bound as p → 0.
- SL3: K independent episodes at risk ε have lifetime hit probability 1−(1−ε)^K.
- SL7: `ITEM_05_learning.md:66–68`. Diagnostic affinity ≥ 1−1/(16K), KL > 1 in nats, worst expected excess ≥ √K/16. `l_rare.py` at K = 64 prints KL ≈ 2.773 > 1, affinity ≈ 0.9990 = 1−1/1024, and excess ≥ 1/2 = √64/16. Bounded likelihood ratios are a sufficient calibration there, not a hypothesis of X.
- SL10: `ITEM_05_learning.md:74` is R_K ≤ Δ min{K, D⌈K/T⌉+S(2T+D)}, so the displayed expression without the min is still an upper bound. No matching lower bound is claimed. `l_bounds.py` prints the cross-safe numbers and does not assert optimality.

Line 246’s sentence that the transfer’s shared-ruin question is closed inside the D0 class, with gain O(N^{−1/2}) and a separate hit modulus O(N^{−1/4}) under a linear margin, matches (3) and (5) of `ITEM_03_population.md:91–114`. Incumbent feasibility is still a separate check (`:88`). The parenthetical that follows is not.

### Part B — CORRECT, except one parenthetical

`CORE.md:189–192` and `:196–197` are the six bullets the audit disposes. The integers 2.067863694520, 4.998066177768, and 4.966383544211 are the printed values in `BOUNDARY_SUFFICIENCY_2026-11-22.md:21,137` and `ACTING_MEMORY_2026-11-22.md:110,132`. They are historical misses, not new work packages. `MISS-RADIUS-NEXT` and `MISS-ACTING-FLOOR` are open at `CLAIM_MAP_v2.md:1124–1125`.

README lines 69, 70, 79, and 84 are CL11, CX2-SETTLE, T11, and UFR-GAPS. Those are the four lines at `CLOSEOUT_INPUTS.md:16–19`. The audit’s reading of each matches the cell: device price still open; synchronous copying can cycle while CA1 is only detailed balance; componentwise negative drift is not unconditional ruin; edit and cue costs are not an identity for every representation (`ITEM_03_dynamic.md:75–79`).

All 56 supplied OPEN ids are present, at the cited lines, with status `open`. Dispositions that call them secondary, historical, or process do not relabel the ledger. SEL-EXCESS at line 1031 is the real finite-β gap; the audit does not close it.

Line 246 says `ITEM_03_population.md:152` retains extensions “(PG3–PG6, PH3–PH4)”. Line 152 names unstable paid ports, binding shared caps, and a limit that keeps a macroscopic participant, and it says the threshold-blind replacement is refuted rather than open. In this item’s own table that is PG4, PH4, the open major-player extension past the PG3 counterexample, and PG6 (no uniform-in-H theorem). PG5 is droppable-proved. PH3 is tight-proved. PG3’s negligibility hypothesis is tight-proved. The range PG3–PG6, PH3–PH4 overstates the open set. Part C rank 2 does not make that mistake.

§9 does not isolate BB7, SP6, H13, S8, S11, S12, CY2, TR6–TR9, PG4, PG6, PH4, SL10, or SL11. The non-gaps D6, P3, BB3, and N2 are real and are not CORE §9 bullets.

### Part C — CORRECT

The nine routes are the sixteen open hypothesis rows, without widening the comparator. Rank 4’s warning not to rename N as Nₑ matches S9. Rank 9’s warning not to cite the prefix theorem as a KL converse matches BB7 and `STEP_08:9–16`.

### Citations, novelty, names, Lean, code

- KNOWN finite LP duality: nonnegative multipliers, one per inequality, not one price for an unnamed aggregate. No false author or year is attached.
- KNOWN detailed balance: as in CA1k. No false author or year.
- Debreu is named as the repair, not given a wrong year. The prior’s 1952 PNAS citation is not restated here.
- The item’s U1–U13 are hypothesis rows of Theorem U (`ITEM_01_unifier.md`). They are not ledger section U. CT29, CT31, and CT32 are cited as existing (`CLAIM_MAP_v2.md:908–910` and the transfer prior). SWARM- and NEST- rows are cited as open ledger lines, not as new theorems.
- No occurrence of Friston or Beer under `TARGET/`.
- No Lean file to check. The item does not claim a new machine-checked proof. LEAN-SCOPE is correctly called process (`CLAIM_MAP_v2.md:927`).
- Cited commands in ITEM.md: none. Rerun of `TARGET/code/*.py`: all thirteen exited 0. Outputs used above agree with the rows that restate them (cap game has no equilibrium; staircase TV stays order one as ε → 0; odd-N hit stays 1/2; pennies gain 1/2 above ln2/ln5; rare-tag excess √K/16).

## Fixes required

1. Line 246. Replace “(PG3–PG6, PH3–PH4)” with the open remainder actually left by `ITEM_03_population.md:152` and by this item’s own table: unstable ports (PG4), horizon not uniform in H (PG6), binding shared cap (PH4), and a limit that retains a named major player. Leave PG3, PG5, and PH3 on their present ratings.
2. Line 9. Replace “the miss count” with “how a miss is counted”, as line 201 already says. Do not describe the observed integer m as pinned.
