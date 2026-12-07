# XREVIEW — Item 04 Endogenous tracking

Hostile referee pass. Fields: game theory, decision theory, information theory, convex analysis, stochastic thermodynamics, Lean 4.

Status: finished

Outcome: **PASS WITH FIXES**

The labelled inequalities, counterexamples, and reproduced numbers check. Two sentences overstate what the displayed evidence says (B1’s “any C”, B2’s “cost sensitivity”), and three line ranges are off. No claim is false as a theorem. No Lean was submitted. Friston and Beer do not appear.

Independent checks: `xreview_code/check_claims.py`. Cited scripts rerun from `TARGET/` with `python3 -B`.

## Per-claim table

| Claim | Lines | Rating | Note |
|---|---|---|---|
| Summary 1 | 3 | CORRECT | T1: α<1 forgets the start with no potential. |
| Summary 2 | 4 | CORRECT | Local time 1/[λ(1−α)]; full TV adds log N. Per member, not per global tick. |
| Summary 3 | 5 | CORRECT | B1. |
| Summary 4 | 6 | CORRECT BUT KNOWN | Uniform distribution and regret 1/2 are F1, `theory/COADAPTATION.md:249`, and `TARGET/prior/ITEM_02_cycling.md:6–7`. |
| Summary 5 | 7 | CORRECT | The four-term ledger (1); init is the transient. |
| Summary 6 | 8 | CORRECT | Cancellation is in the expected potential, as T3 says. |
| Summary 7 | 9 | CORRECT | Uniform scan: ε per global tick gives Nε, not ν/λ. |
| Summary 8 | 10 | CORRECT | B2 local-bit gap. |
| Summary 9 | 11 | CORRECT | D1 slows the rate; B3 cycles the same copy rule. |
| Summary 10 | 12 | CORRECT | T5. |
| K1 | 18 | CORRECT BUT KNOWN | DGJ 2009, DOI 10.1214/08-AAP532, §3.1 Lemma 16. Their R_{i,j} is influence of i on j, the transpose of this C. Lemma 16 is ‖R†‖≤1−(1−μ)/n. Row sums of C contract the max coordinate; column sums of C contract expected Hamming. The warning is right. |
| K2 | 20 | CORRECT BUT KNOWN | Blume, GEB 1993, DOI 10.1006/game.1993.1023. Rate ratio and “only the ratio is used” are `theory/COADAPTATION.md:43–49`; CA1 itself is `:51–55` and `TARGET/prior/ITEM_01_transfer.md:79–81`. Unequal clocks, same edge ratios, different invariant: matching pennies with selection 1/5 has distribution (3,7,7,3)/20, not uniform (`xreview_code/check_claims.py`). |
| K3 | 22–28 | CORRECT BUT KNOWN | arXiv:1002.3474 Theorem 9 and Table/eq. (8): Δ=a−d≥δ=b−c, weights e^{βΔ},1,1,e^{βδ}, mixing Θ(e^{δβ}). arXiv:1212.1884 Theorem 3.4 is exactly 2mn e^{βΔΦ}(log(1/ε)+βΔΦ+n log m). Transcription matches with (N,M,D,δ)↔(n,m,ΔΦ,ε). |
| K4 | 30 | CORRECT BUT KNOWN | arXiv:0812.0198 eq. (1), (3), (4), Theorem 3.1; PNAS 2010 Theorem 3, DOI 10.1073/pnas.1004098107. h_i=ρ deg(i), unit Poisson clocks, heat-bath log-odds 2β(h_i+∑_{j∼i} x_j), τ_+ = exp(2βΓ_*+o(β)) with the e^{−1} quantile. Scope sentence is right: a hitting time, not joint TV or a private-gain bound. |
| K5 | 32–35 | CORRECT BUT KNOWN | CA5 `:117–139`, CA5′ formula `:142` (cited range stops at the header on 141), CA7 `:216–226`, open discrete/non-translation boundary `:299`. Identities match, including the naive drift-multiplier regret being false. |
| K6 | 37 | CORRECT BUT KNOWN | `theory/open-items-2026-12-05/NOTE.md:108–112` (114 is the next header). a=(pη)^d, block drift δ, limsup ≤δ/a. Renaming d→N, δ→b preserves the statement. |
| K7 | 39 | CORRECT BUT KNOWN | arXiv:1602.07415 Theorem 3: t≤[n/(1−α)]log(n/ε) and [(n+ατ\*)/(1−α)]log(n/ε), with E[e^{τ̃/n}|F]≤1+τ\*/n, delays independent of the selection. The hogwild bound is mixing to its own distribution; the paper’s point is that this distribution can be biased for the fresh target. The item says that. |
| T0 | 45–63 | CORRECT | Definitions. Regret is ex post menu excess. Clocks are state-independent. Hidden feasibility is excluded, as stated. RESTRICTS THE CLASS is accurate. |
| T0a | 65 | CORRECT BUT KNOWN | Standard logit path bound. dp_a/dt = −β p_a (u_a−Eu), so (1/2)∑\|dp_a/dt\|=(β/2)E\|u−Eu\|≤β osc(u)/4 by Popoviciu (Var≤osc²/4) or the two-point bound E\|X−EX\|≤osc/2. Integrate. Cap min(1, β d_{ij}/4) and the date-to-date TV ≤β ε_i/4 follow. Continuous remark d_{ij}≤2 L_{ij} s_j is the right factor. Checked on 40 cost pairs: TV stayed ≤ β osc/4 (max ratio 0.91). FULLY GENERAL for finite logit menus: yes. |
| T1 | 67–72 | CORRECT BUT KNOWN | Path coupling: TV along a one-coordinate path ≤∑ C_{ij} 1_{x_j≠y_j}. Same clocks, maximal redraw. q^{k+1}≤(1−p_i)q^k+p_i C q, hence max multiplies by s=1−p(1−α). 1−ε≤e^{−ε} makes ⌈log(l/δ)/(p(1−α))⌉ enough. TV≤min(1, N s^k) and the weighted Lipschitz bound are the coupling inequality. Poisson Dini derivative D^+b≤−λ(1−α)b is correct. Positivity gives uniqueness only at a frozen world; the contraction does not need a Gibbs conditional. Already in DGJ / Dobrushin; labelled corollary, not new. RESTRICTS THE CLASS (α<1, fresh reads): accurate. |
| T2 | 74–86 | CORRECT | Fresh logit: E[J]−min J ≤ H(p)/β ≤ log\|A\|/β by comparing the free energy to a point mass at a minimizer. Regret is a max of pairwise gaps, so one j-switch moves it by ≤d_{ij} and one date moves it by ≤ε_i. One-step drift r^{k+1}−r^k ≤ p_i(H_i−r^k)+∑_{j≠i} p_j d_{ij} u_j^k+ε_i. Summing and dropping r^K≥0 is (1). u_j^k may be the marginal switch probability because d_{ij} is uniform and clocks are state-independent. Poisson transcription matches. The unit warning (Nε versus ν/λ) is right. Not in the repo (TIME.md’s bound is KL lag ≤ν/(8α) for reversible log-Sobolev, a different object). The one-shot entropy comparison is classical; the four-term ledger is the certificate. “New in-class” matches the item’s own non-priority definition. |
| T3 | 88–94 | CORRECT | ΔΦ=ΔJ turns one revision into R_new−R_old. Equal p gives E[ΔΦ]≤p∑(H_i−r_i). Anchor plus one move per site: \|Φ\|≤∑B_i and \|Φ^{k+1}−Φ^k\|≤∑ε_i. Telescope is (2). Physical form 2B̄/(λT) and drift ≤ν/λ, hence ≤ν/[λ(1−α)] with room to spare (C=1), is arithmetic. Common β is not used in (2): heterogeneous β_i work with H_i=log\|A_i\|/β_i. It is used for the frozen-Gibbs sentence ER_i≤H_i. Label is slightly narrow, not false. Not a player-by-player cancellation. |
| T4 | 96–103 | CORRECT | D_□ glues, so it is a metric. One coupled step gives e_{k+1}≤s e_k+b. Coordinate Lipschitz of mean regret is L=N^{−1}∑_i(B_i+∑_j d_{ij}): a j-flip moves R_j by ≤B_j and R_i by ≤d_{ij}. Averaging the geometric series is the displayed factor. Stationary pair coupling: q_i≤∑ C_{ij} q_j+βε_i/4, so b≤βε/[4(1−α)] when α<1. Two margins, and the text says the second is not necessary. α<1 is used and should be in the header; it is visible in the denominators. |
| T5 | 105–107 | CORRECT | E_T≤a R̄+G_a is the definition of G_a. The share certificate R_{T,i}≤R_i/s_i+m_i and a=1/min s_i, G_a=g+∑m_i/N is correct. Separable team cost has g=0. Exact shares rule out m_i and not g at a bad pure local minimum (already the point of `ITEM_01_transfer.md:73–75`). FULLY GENERAL for the comparison: yes. The small-team bound does restrict the class. Pointer `COADAPTATION.md:294–296` only says aligned shares are potential games; the identity is CA1c at `:75–79`. |
| B1 | 112 | CORRECT | Costs 1[x1≠x2] and 1[x1=x2]. Favorable logit u=1/(1+e^{−β}), off-diagonal influence tanh(β/2). At β=log 5, u=5/6, α=2/3, d_{ij}=2, β d/4=(log 5)/2<1, H=log2/log5≈0.4307<1/2. Equal clocks: π uniform, each regret 1/2, reproduced independently. Zero drift, zero transient. This rules out “α<1 and stationarity ⇒ regret ≤ log\|A\|/β”. See fixes: “(b)” is undefined, and “any C” is not the single-point statement. Ingredients are repo F1, not a new stationary distribution. |
| B2 | 114–129 | CORRECT | Φ(m)=J m(N−m)/(N−1) has edge increment equal to follow-minus-leave. Birth-death detailed balance holds. α=(N−1)tanh(βJ/(2(N−1))) is the sum of suprema of adjacent sigmoid jumps (code and `check_claims.py`). Middle mass ≤e^{−cN}/2 with c=3βJ/16−log 2, from Φ≥3JN/16, Z≥2, and 2^N. π(A)≥1/4 for βJ≥8. Exit ≤2t e^{−cN}; t≤e^{cN}/16 leaves E[m/N]≤3/8 against 1/2, including one named bit. Monotone coupling (f increasing) passes the gap to all-leave. Fixed-α family: βJ_N=2(N−1)arctanh(4/(N−1)) gives α=4, βJ_N≥8, J_N→8/β. K3’s D=JN²/[4(N−1)] is the right potential range for an exponential upper bound of the same order. Phenomenon is classical Curie–Weiss / Auletta metastability; the text disclaims a new theory. See fix: the sentence that calls α→βJ/2 “cost sensitivity” is the wrong noun (the cost row sum is 2J). |
| B3 | 131 | CORRECT | `ITEM_01_transfer.md:95` is the fresh single-site versus parallel copy. Stale schedule in `e_delay.py` writes 1,0,1,1,0,1,… and v_k=v_{k−3}; the state has period 6 and does not settle. Deterministic, as labelled. Hayes: kτ<arccos(1/g)/√(g²−1). At g=−2 the threshold is 1.209, matching `COADAPTATION.md:252`. Neutral imaginary root, not a claimed limit cycle. |
| B4 | 133 | CORRECT | Each source moves the child’s Bernoulli by tanh(β/2); the row exceeds 1 iff β>log 3. The script’s β=2 log 3 has row sum 8/5. Union bound: both sources in [0,t/2] and the child in (t/2,t] fails with probability ≤3e^{−λt/2}. Common source redraws plus a maximal child coupling then stick. α<1 is sufficient and not necessary. The script checks the row sum, not the clock bound. |
| D1 | 137–142 | CORRECT | Read of age τ replaces q_j^k by q_j^{k−τ}. The window maximum never rises, and it multiplies by s every τ+1 ticks. Sharper γ=(1−α)/(p^{−1}+τ): the envelope multiplier is ≤1−γ≤e^{−γ} because (1−γ/p)(1−γτ)≥α and e^{γτ}≤1/(1−γτ). Physical time (λ^{−1}+τh)/(1−α). Copy example: α=1/2, p=1/2, τ=1 gives γ=1/6, and `e_delay.py` enforces both envelopes for 25 ticks. Compares two delayed chains. Does not need α(1+cτ)<1. Fixed-lag marginal need not be the fresh distribution: (9,5,5,9)/28 versus (3,1,1,3)/8. |
| D2 | 144–148 | CORRECT | Stale logit controls stale regret by H_i. Current regret of a fixed action moves by ≤τ ε_i across dates and ≤d_{ij} per coordinate that differs. P(j selected in τ ticks)≤min(1,τ p_j), independent of the current selection. Adding that surcharge to H_i and keeping the one-step T2 terms does not double-count. Arbitrary initial snapshots are excluded or charged, as stated. Not in the repo. |
| V1 | 152–164 | CORRECT | Rerun matches. Copy: α=1/2, π=(3,1,1,3)/8, gap 1/4, tick-8 site TV 6561/131072 ≤ (3/4)^8=6561/65536. Pennies: α=2/3, uniform, regrets 1/2, proxy 0.8047, entropy ceiling 0.4307. Drifting path: mean gain 0.247477; ceilings 1.488846, 0.785262, 0.747566. Delay marginal (9,5,5,9)/28. Barrier table rounds match the printed digits (half-follow column is E_0 T_{N/2}). Fixed-α rows print α=4. |
| V2 | 166–172 | CORRECT | u_k e_k − v_k e_{k−1}=1 from the first-step split, detailed balance telescopes to e_k=(∑_{j≤k} w_j)/(w_k u_k). Symmetric tridiagonal is the usual similar matrix. Random-scan heat bath is an average of L²(π) conditional-expectation projections, so the spectrum is in [0,1]; the count chain inherits that. Lifting and the monotone top–bottom coupling force the two gaps to agree. The N=4 full 16×16 symmetrized matrix matches the count gap (script assert). |
| O1–O3 | 183–186 | CORRECT | Honestly open. O1 is not “does contraction imply small gain?” (B1 already says no). O2 does not claim the second margin is sharp, and B4 blocks a universal threshold at row sum 1. O3 does not pretend a calibration was supplied. |
| Addendum | 178–180 | CORRECT | Step 4 is answered by a forgetting test and a gain test, with B1 and B2 as refutations. No learning or population-transfer claim. Cite line 84, not 83–86. |

## Commands cited in ITEM.md

From `TARGET/`, `python3 -B code/e_local.py`, `e_delay.py`, and `e_barrier.py` all exited 0. Printed values match the fractions and the rounded table in V1. No mismatch.

## Lean

`TARGET/lean/` is empty. `TARGET/lean_work_link/GTAO/Strategic/` is empty. ITEM.md states no Lean theorem. Nothing to check for `sorry` or axioms.

## Names, novelty, labels

- Friston, Beer: no matches under `TARGET/`.
- CT29, CT31, CT32, U3, SWARM-*, NEST-*: present in `repo/measurement/CLAIM_MAP_v2.md` (CT29 `:562`, CT31 `:564`, CT32 `:565`, U3 `:694`, SWARM block from `:1035`, NEST via the nesting notes). The item cites CT31, CR1/CR2, CA1–CA7, and the reset estimate as prior work. It does not present them as new.
- TIME.md already proves a reversible KL tracking bound (`theory/nesting-2026-11-28/TIME.md:34–38`). T2/T4 are regret statements and are not that bound.
- FULLY GENERAL: T0a (finite logit) and T5’s comparison lemma are as general as labelled. T5’s share bound is correctly marked as a restriction.
- RESTRICTS THE CLASS: the α<1, fresh-read, exact-potential, equal-clock, bounded-delay, and example restrictions that the proofs use are real. T3’s “common β” is stronger than (2) needs. T4’s header omits α<1; the formulas do not.

## Proof notes (short)

**T0a.** Interpolate costs. The score of the logit is centered, so the TV speed is (β/2)E\|u−Eu\|. A r.v. in an interval of length R has E\|X−EX\|≤R/2.

**T1.** Disagreement of the updated site is at most the TV of the two kernels. Triangle inequality along flips gives the matrix [diag(1−p)+diag(p)C]. The ∞-norm of that matrix is s when every row sum of C is ≤α and p_i≥p.

**T2.** Conditional on selecting i, E[R_i(new)]≤H_i at the pre-update costs. Every other branch adds at most d_{ij} on a real switch. The date change adds ≤ε_i. Rearrange, sum k=0..K−1, divide by K p_i.

**T3.** Same identity summed against the potential: the cross terms are the potential’s own telescoping boundary, at most 2∑B_i, not a sum of d_{ij} u_j.

**B1.** At equal clocks the chain on four states preserves the uniform measure (direct solve). Regret of the matcher is the stationary mismatch probability.

**B2.** Stationary path measure dominates π(A) times the conditional path measure. Hitting N/4 requires a visit to that count. Union bound and Φ(N/4)=3JN²/(16(N−1))≥3JN/16.

**D1.** The induction step only reads coordinates inside the current window of length τ+1. After τ+1 steps the window contains only contracted slices.

## Fixes required

1. **B2, the sentence after the tanh limit.** α→βJ/2 is the total variation influence. The cost row sum is ∑_j d_{ij}=2J, already computed on that line. Do not call the tanh limit cost sensitivity.
2. **B1, “the inequality proposed in (b)” and “fails for any C”.** (b) is not defined in ITEM.md or CONSULT.md. At β=log 5 one has r/H=log5/(2 log 2)≈1.161, so this point rules out a pure noise floor and rules out C·H only for C below that ratio. Every finite C fails only by letting β→∞, where ER_i stays 1/2, H=log2/β→0, and the true α=tanh(β/2) stays <1. The proxy β d_{ij}/4=β/2 exceeds 1 once β>2, so it does not protect that family. Write the quantifiers.
3. **Line ranges.** CA5′’s formula is `theory/COADAPTATION.md:142`. The endogenous-tracking row is `CONSULT.md:84` (lines 83–86 are steps 3–6). The share identity cited from T5 is `theory/COADAPTATION.md:75–79`; lines 294–296 only name the class.
