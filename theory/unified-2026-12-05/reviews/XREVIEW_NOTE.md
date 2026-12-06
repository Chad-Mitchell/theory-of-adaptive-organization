*Imported review record (grok-4.7, xhigh, 5 Dec 2026); wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed (pre-placement copies; CORE.md:56 and the T42/BICAUSAL anchors were fixed after it).*

# XREVIEW — hostile referee report

Referee: mathematical physics, stochastic thermodynamics, information theory, convex analysis, decision theory, quantum information, Lean 4.

Scope: `./TARGET/NOTE.md` §§1–7, `./TARGET/PROOF_*.md`, `./TARGET/CORE.md` labels, `./TARGET/CLAIM_MAP_rows.md`, `./TARGET/code/`, `./TARGET/lean/`. Base: fresh main `26c68a1` including `theory/universal-floor-2026-12-05/`.

Rating key: CORRECT / WRONG (counterexample) / GAP (what is missing) / KNOWN (prior art) / OVERSTATED (label stronger than proof) / UNPROVED-BY-REVIEW.

Independent numerics: `xreview_code/indep_checks.py`. Note scripts rerun from `TARGET/` with `python3 -B`. Lean rerun from `TARGET/lean_work_link`: `lake env lean GTAO/Synthesis/Design.lean` and `Onset.lean`. Those sources match `TARGET/lean/` (`diff -q`).

| ID | Claim (short) | Rating | Notes |
|---|---|---|---|
| S1 | Joint frontier / one design rule (NOTE §1) | CORRECT | Elimination and sharpness iff hold. Separated curves can name a nonexistent policy. CT24’s 1/w is loss per budget. |
| S2 | Sensor relevance and redundancy (NOTE §2) | CORRECT | Terminal Bayes value, XOR pair, majority, count bound. Working copy `PROOF_sensor_choice.md:9` is looser than the note on caps. |
| S3 | Learning / repair after a miss (NOTE §3) | CORRECT | Log-score identity is KNOWN and correctly scoped. Repair numbers 0.098 and 0.102. Physical floor matches Proposition RF as quoted. |
| S4 | Substitution of parts (NOTE §4) | CORRECT | Coupling product bound and cap slack. Same-cap continuity fails. Nesting gloss matches NESTING.md:43–48. |
| S5 | Quantum readout bracket (NOTE §5) | CORRECT | kl₂(D‖D₀) ≤ I(X;Y) ≤ χ₂ for one encoding and a fixed adaptive instrument. Holevo and the blind converse are KNOWN. Not a coherent-record price. |
| S6 | Reproduction (NOTE §6) | CORRECT | Scope sentences match the rerun: deterministic examples, four Lean lemmas, standard axioms only. |
| S7 | Onset iff stake exceeds inf k/g; convex first-bit test (NOTE §7) | CORRECT | Single blind baseline and k≥0 are necessary hypotheses and are stated. At w=w_* there is no strict gain. |
| S7b | Two-reads-pay-together; CT4; BLIND-RULE | CORRECT | Parity w_*=4. Family K=b, G=b²/2 has positive derivative at 0 and still wins at b=1 for w>2. CT4 slope and telegraph 8x² rerun. |
| LBL | CORE.md and CLAIM_MAP_rows.md labels match NOTE | GAP | Status words match. CORE.md:56 writes C*′ for the joint slope. T42 and BICAUSAL README line numbers do not contain their anchors. |
| LEAN | Lean theorems: axioms, coverage, no sorry | CORRECT | No sorry. Axioms: propext, Classical.choice, Quot.sound. Coverage is the scalar skeleton the note already admits. |
| CODE | Numerical reruns match claimed outputs | CORRECT | `check.out` and `check_onset.out` match line for line. Qubit inequalities are strict. |

## S1. Joint frontier

NOTE.md:13–16. F_ε(d)=inf{c_u: r_u≤ε, d_u≤d} and

inf_{r_u≤ε}(c_u+w d_u)=inf_{0≤d≤1}{F_ε(d)+w d},

empty infima +∞. Any feasible policy gives a d at which the right side is no larger. A policy approaching F_ε(d) has loss at most d, so its total is at most F_ε(d)+wd plus an arbitrarily small slack. A finite menu attains a witness. An infimum over ever-faster designs need not. That limit is stated.

NOTE.md:19–23. For whatever nonnegative bit booking B is used, c_u≥C(B_u) and d_u≥L(B_u), with C the cheapest cost at bits at least b and L the best loss at bits at most b. The separated infimum is always a lower bound. At w>0 the operational and separated infima agree iff some feasible sequence has C(B_n)+w L(B_n)→V_sep and both slacks c_n−C(B_n) and d_n−L(B_n) go to 0. Necessity: the separated value is sandwiched between V_sep and the operational cost, and the slack sum (c−C)+w(d−L) tends to 0 with both terms nonnegative. Sufficiency: add the slacks. The w=0 exclusion is required, because the loss slack is then invisible. A wider technology only lowers C and L, which weakens the bound.

Witness, the staked form of `theory/universal-floor-2026-12-05/STEP_05_derived_price.md:35`. Irrelevant read costs 1, target read costs 3, Hamming loss, w=8. Totals are 5, 3 and 4. The optimum is 3. Separately C(1)=1 and L(1)=0, putative total 1. Public mixtures tagged in the free history still minimize at 3: cost 3p+q and loss (1−p)/2 give 4−p+q≥3. On those mixtures C(b)=b and L(b)=(1−b)/2 for b in [0,1], and the separated infimum is 1. `code/check.py` asserts the pure pair (1, 3). A 1/50 mixture grid in `indep_checks.py` also minimizes at 3.

NOTE.md:27–33. A feasible u is optimal iff w(d_u−d_v)≤c_v−c_u for every feasible v. That is rearrangement. Ties are allowed. On a jointly attainable convex scalar curve, a point minimizes iff the left slope is ≤0 and the right slope is ≥0. A smooth interior point has w(−d′)=C′. Equality is indifference. On a finite menu with constant fee h and nonincreasing loss decrements, the successive gaps h−w(Δd) are nondecreasing, so the first nonnegative gap is the leftmost optimum. Without diminishing increments the note tells you to compare bundles. The Lagrangian remark is standard KKT, including a binding constraint with a zero multiplier, and the units warning is right: a multiplier on least loss under a budget is loss per currency.

CT24. THEORY.md:474: minimizing mean error subject to a read budget has multiplier λ with λ·w=1 at the matching stake, so λ=1/w. CLAIM_MAP_v2.md:557 records that shadow price and the binding-ruin counterexample to Euler shares. NOTE.md:35 and CORE.md:58 do not promote 1/w to a universal bit price.

`replacement_iff` (Design.lean:11–15) is only this rearrangement. It does not prove the projection or the slope rule. The claim-map lean cell says so.

## S2. Sensors

NOTE.md:39–43. For one exogenous terminal decision, risk-neutral loss, and no intervention effect,

v(h)=min_a E[m_a(h,Y)|h] − E[min_a m_a(h,Y)|h] ≥ 0.

A fixed action is at least the posterior minimum, so the prior minimum is at least the expected posterior minimum. The gap averages to zero iff that same action remains optimal almost everywhere on the supported posteriors. Randomization cannot beat a linear minimum. A strict purchase is exactly wv(h)>c(h) when the fee is the only incremental charge and feasibility is otherwise unchanged. Mutual information about X can be positive at v=0. `zero_value_iff` proves the finite strictly positive-weight case of the gap sentence and nothing else (Design.lean:19–31).

Pruning (NOTE.md:45). Equal conditional means of every action’s loss make v=0. Conditional independence of the whole action-loss vector, including ruin, plus a legal coin that resimulates the discarded read, leaves the joint distribution of actions and outcomes unchanged, so a positive saved charge strictly dominates when the replacement stays feasible. A path cap makes preserved mean loss insufficient. A read that chooses the next look is outside this one-decision test. The sentence that independence of yesterday’s action alone does not suffice has no written witness. It is true: action 0 can have constant loss while action 1’s loss depends on Y and v(h)>0. That is a missing example.

`PROOF_sensor_choice.md:9` says the bundle is dominated “under a slack or unchanged risk constraint.” NOTE.md:45 requires the replacement to remain feasible and separately says a path cap blocks mean-loss pruning. Rate the note, not the looser working copy.

XOR (NOTE.md:49). Errors 1/2, 1/2, 0. At w=1 and 0<c<1/4 the both-read cost 2c beats both smaller bundles, and neither first read has one-step value. This is the two-reads-pay-together example, not a contradiction of v(h).

Majority. Bayes error 3e²(1−e)+e³=3e²−2e³, and the gap to one read is e(1−e)(1−2e)>0 for e in (0,1/2). Two reads with a fair tie have error e. At e=0.1, c=0.01, w=1 the totals are 0.5, 0.11, 0.12, 0.058. With ruin equal to misclassification and cap 0.05, only the three-read deterministic size is feasible in {0,1,2,3}. The code enumerates joints rather than trusting the closed form, and the fraction assert passes.

Count. An unread fair coordinate stays fair, so zero error needs every coordinate when each channel reads one coordinate. If each active sensor costs at least h>0, other charges are nonnegative, loss is at least d_min, and a blind design has total J_0, a minimizer has at most floor((J_0−w d_min)/h) active sensors. A blind charge ≥0 and loss ≥ d_min give J_0≥w d_min, so the floor is not a negative absurdity. Pay-per-use bounds expected uses. Separable jobs split. No orthogonal design theorem is claimed. The Gaussian alignment citation is left as prior art (`theory/HOLOGRAPHIC_MEMORY_2026-11-22.md:74–78,106–110`); that proof was not re-opened.

## S3. After a miss

NOTE.md:57–59. Finite X, correct joint model, unrestricted probabilistic forecasts, natural log, unchanged feasibility. The optimal score against p is H(p)+KL(p‖q), minimized at q=p. The difference of the uninformed and informed minima is I(X;Z|H=h) nats. That identity is KNOWN (Cover & Thomas, 2nd ed., §2.5). It is not the [0,1] blind bound. A label already fixed by the history, or arriving after the deadline, adds no mutual information. Under a wrong model the saving is a prediction. The claim-map sentence matches this and does not say more.

Repair (NOTE.md:61). Extra cost min(k, gp); repair is strict iff gp>k. With a diagnostic, buy iff that value exceeds the expected posterior value by more than the fee. Numbers: p=0.2, g=1, k=0.3, sensitivity = specificity = 0.9. P(Z=1)=0.26. The contingent cost is 0.26·0.3+0.02=0.098. Worth 0.2−0.098=0.102. `check.py` uses rationals and asserts 102/1000. If delay can cause ruin, the note says delay and ruin enter the comparison.

NOTE.md:63. Two worlds, identical observations, next truth certainly 0 or certainly 1. Forecast t has error t in one world and 1−t in the other, so some world has error ≥1/2. Universal recovery under arbitrary structural change fails. That counterexample is real.

Physical repair (NOTE.md:65). The displayed bound is Proposition RF:

mean power ≥ 4 kT Γ[ln 2 − h(e)] − kT S_max/τ,

entropy in nats. Source: `archive/physics-tabled/RECORD_REPAIR_FLOOR_2026-11-23.md:57–84`, class RF (vanished fair bit, symmetric unmodifiable rates ≥Γ, one bath, conditional error ≤e<1/2 on the whole horizon, finite corrector, no outside copy). The note correctly refuses attainability and refuses to treat the bound as a forecast-repair rule. Forgetting of a finite fully leaky irreducible record is RF-forget in that source. Loss of the uniform 4Γ factor when a cooperative gap closes is RF-general. Lean coverage is only `L_ge_four_entropy` at `formal/lean/GTAO/RepairFloor.lean:216` and `cube_tensorization` at `formal/lean/GTAO/RepairTensor.lean:162`. The log-sum and tensorization steps were not re-derived in this review. The quotation matches.

The antifragility and learning-rate paragraphs (NOTE.md:67) stay OPEN / MIXED and cite the existing notes. They do not claim a generic response to a miss.

## S4. Interfaces

NOTE.md:71–73. Finite schedule, common exterior menu, common initial distribution, serial joint transcript. On every common legal prefix the next output kernels are at most δ_i apart in total variation, and every other mechanism agrees. Σ_z min(P(z),Q(z))=1−TV ≥ 1−δ_i, so a maximal coupling disagrees with probability ≤δ_i. Shared controller coins keep the next intervention identical on a matching prefix. Iteration gives P(agreement through the deadline) ≥ ∏(1−δ_i), with or without feedback. Path TV is at most Δ=1−∏(1−δ_i) ≤ Σ δ_i. A cost of range M that is a function of the external path moves its expectation by at most MΔ. Ruin is the indicator case. `check.py` attains Δ=1−0.9·0.8=0.28 against the union bound 0.30, and ruin shift equals TV when any nonzero transcript is ruin.

NOTE.md:75. V_Q(ε+Δ)−MΔ ≤ V_P(ε) ≤ V_Q(ε−Δ)+MΔ, with +∞ for an empty set and a negative cap read as infeasible. A P-feasible policy is Q-feasible at the relaxed cap, and the objective moves by at most MΔ. The other direction transfers a Q-policy that meets the tighter cap. At Δ=0 the external distributions agree. The cap-zero pair with failure probabilities 0 and δ>0 has TV δ and is not continuous in feasibility. Unbounded costs and hidden menus are excluded. Interior costs have to be exported or matched. Those hypotheses are sufficient.

`prefix_agreement` (Design.lean:35–42) is the induction “product of the q’s ≤ a_n” given a_0=1, q≥0, and a_n q_n ≤ a_{n+1}. It assumes the one-step coupling inequality. NOTE.md:101 says that.

Spatial glosses. T42, T41, T44 and T62 are not re-proved, and the note does not claim they follow by differentiating a bit price. The nesting sentence matches Theorem N item 4: the chain is reversible iff βω is matched on every coupled ancestor–descendant pair (`theory/nesting-2026-11-28/NESTING.md:43–48`). The fractal and infinite-level paragraphs stay OPEN (NOTE.md:81). Countably many levels are not given a limit policy by a finite-prefix bound; that points at `theory/universal-floor-2026-12-05/STEP_08_measurable_and_infinite_limits.md:9–16`, which is the right boundary.

## S5. Quantum readout

NOTE.md:85–93. Finite classical label, one finite-dimensional encoding, no other label-dependent input, fixed adaptive instrument, classical transcript, loss in [0,1], mean D at most the best no-read mean D_0. In bits,

kl₂(D ‖ D_0) ≤ I(X;Y) ≤ χ₂ = S₂(ρ̄) − Σ p_x S₂(ρ_x).

Lower bound. Keep the action kernel and replace Y by an independent draw from its marginal. That is a legal blind randomization, with mean loss D_Q ≥ D_0. The KL between the true distribution and this product distribution on (X,Y,action) equals I(X;Y), because the kernel cancels. Push the bounded loss through a coin whose heads probability is the realized loss. Data processing gives kl₂(D ‖ D_Q). For D ≤ D_0 ≤ D_Q, q ↦ kl₂(D‖q) is nondecreasing: ∂kl/∂q = (q−D)/(q(1−q)). Therefore kl₂(D‖D_0) ≤ I(X;Y). This is the Bernoulli reduction already in `theory/universal-floor-2026-12-05/STEP_05_derived_price.md:23` and STEP_04. It counts information about X that reaches the transcript.

Upper bound. χ₂ = Σ p_x D₂(ρ_x ‖ ρ̄). Completely positive trace-nonincreasing branches that sum to a trace-preserving instrument compose along each leaf to effects E_y = T_y^*(1) with Σ E_y = 1, including legal stopping. The transcript is one measurement of the initial ensemble. Quantum data processing is Holevo’s bound (Holevo 1973; Lindblad 1975). Repeated probes of that same encoding do not reset the Holevo budget. A fresh encoding, a label-dependent ancilla, or a new world interaction leaves the hypothesis. Orthogonal fair encodings with an ideal read meet at one bit: D=0, D_0=1/2, kl₂(0‖1/2)=1=χ₂. Nonorthogonal encodings need not attain χ. The note says both.

Independent recomputation of `code/check.py`’s protocol (equiprobable |0⟩ and |+⟩, weak Z weights 0.8/0.2, then Z or X on the post-measurement vector):

D=0.27500000, kl₂=0.15145182, I=0.19203974, χ₂=0.60087604.

Both inequalities are strict, and each label’s transcript mass is 1/2. Holevo is the binary entropy of the eigenvalue (1+1/√2)/2 of the average state. The code asserts `<=`. The note’s “two strict inequalities” is what the numbers do. This is one example, as NOTE.md:99 says.

Not proved, and marked open at NOTE.md:95 and CORE.md:204: an arbitrary quantum loss, a coherent final record, a disturbance/readout price, a pointer basis, and a jointly metered instrument-plus-reuse schedule. The 0.017070 nat figure is the archived miss at `archive/physics-tabled/RECORD_RATIO_REFRAMES_2026-11-24.md:85`, below the locked 0.05 bar. It is not a new calculation. RC3 is not given a new status. The claim-map row says Holevo and quantum data processing are known. That label matches the proof.

## S6 and S7. Onset

NOTE.md:105–109, the statement under the closest scrutiny. One blind policy is best among blind policies at every stake considered, with charge c_0 and loss d_0. Competitors have incremental charge k_u=c_u−c_0≥0 and gain g_u=d_0−d_u, and meet the same cap. w_*=inf_{g_u>0} k_u/g_u, and the infimum of the empty set is +∞. Memory strictly beats that blind policy iff w>w_*.

The gap in the objective is k−wg. If g≤0 and k≥0 and w≥0, the gap is nonnegative. If g>0, the gap is negative iff k/g<w. Such a ratio exists iff w exceeds the infimum, attained or not. At w=w_* every ratio is ≥ w_*, so there is no strict gain. A realized ratio ties. A sequence that only approaches w_* need not tie. If no blind policy is risk-feasible, this comparison does not apply; the note says memory may then be compulsory. A common rescaling of the currency preserves the comparison. An independent tariff change need not. The ledger lower bound C*(g(d))+wd can fail to beat blind, which rules a design out, but beating blind in that relaxation does not rule a design in. The one-dollar irrelevant bit is the obstruction (NOTE.md:111).

The single-baseline hypothesis is necessary. Blind pairs (c,d)=(0,1) and (4,0), informed pair (1, 0.4): the informed total 1+0.4w is strictly below min(w, 4) only for 5/3<w<15/2. At the endpoints it ties a different blind policy. `check_onset.py` checks stakes 1, 2 and 8 (no, yes, no). The independent scan sits on that open interval.

First-bit test (NOTE.md:113), proved in class. b=0 is blind. One jointly achievable frontier supplies K(b) and G(b), both zero at 0, and no other policy improves the value. If f=K−wG is convex, strict gain exists iff f′₊(0)<0. For a convex function vanishing at 0, f(b)/b is nondecreasing and its infimum is the right derivative. Convex nondecreasing K and concave nondecreasing G are enough to get that convexity. Finite slopes turn the test into w G′₊(0)>K′₊(0). Write K=C*−C*(0) only when that technology curve is jointly achievable for this task. A zero derivative allows a flat tie and does not give a strict gain. A negative derivative is still sufficient without convexity, and then not necessary. Infinite derivatives are to be read as secants. If G is concave and nondecreasing with G(0)=G′₊(0)=0, every secant is ≤0, so G is identically zero.

Two counterexamples, both checked.

Parity menu (NOTE.md:49 and :115): no read, either single fair bit, or both, one unit per read. Gains 0, 0, 1/2. Then w_*=2/(1/2)=4, and the first read never helps. With free public mixing of the whole bundle, probability ε of both reads still has ratio 4. The infinitesimal purchase is a chance of the pair, not a useful singleton. `check_onset.py`: no strict gain at 3.9 or 4, strict gain at 4.1.

Nonconvex family (NOTE.md:115). Tag selects the target with probability b², the distractor with probability b−b², or silence with probability 1−b. Those sum to 1. Expected charge is b. Expected Hamming loss falls by b²/2. Then f(b)=b−w b²/2 has f′₊(0)=1 for every w, so the first-bit test does not fire, but f(1)=1−w/2<0 for w>2. Stake 3: b=1/1000 has positive net cost, b=1 has negative net cost. `check_onset.py` checks this in rationals. Convexity is doing real work.

CT4 (NOTE.md:117). G(b)=a² Var(X) (1−2^{−2b}) is the Gaussian AR(1) squared-error reduction from a rate-distortion memory of b bits about the current state: blind MSE is Var, informed MSE is Var − a² Var(1−2^{−2b}). G′(0)=2 ln 2 · a² Var. The strict test is κ < 2 w ln 2 · a² Var(X). THEORY.md:279 and CLAIM_MAP_v2.md:525 are that sentence at unit stake: κ < 2 ln 2 · a² · Var. Numerical slope at a=0.5 and Var=2 is 0.69314718, matching `check_onset.out`. The test governs the convex predictive-information lower bound, and it governs operational memory when that bound is tight. The claim-map addition that a profitable package need not contain a useful first read is the parity fact, not a rewrite of the Gaussian threshold.

BLIND-RULE (NOTE.md:119–121), using FLUX-FLOOR rather than replacing it. K(x)=kT min {F(q): loss saved ≥ x} is convex, K(0)=0, and fast full reads approach it (`theory/flux-floor-2026-12-04/NOTE.md:5–9`). For convex K vanishing at 0, w_*=inf_{x>0} K(x)/x = K′₊(0). The posterior cost

Σ_{i≠j} π_i L_{ij} [f_i log(f_i/f_j) − f_i + f_j], f=ν/π,

is nonnegative (it is π_j times u ln u − u + 1 on each edge ratio) and zero only at the prior when the chain is irreducible. Averaging over actions with likelihood f_x=q_x(a)/m(a) cancels Σ_a (q_j(a)−q_i(a)) and returns F(q)=Σ π_x L_{xy} KL(q_x‖q_y). That is the identity the note uses.

Tied distinct blind actions: move an equal mixture by order t toward the cheaper action in each state. The statewise loss gap has mean zero and is not identically zero, so expected loss saved is order t. Binary KL between rows at distance t is order t². Hence w_*=0. Unique best blind action: any posterior that changes the Bayes action stays off a neighborhood of the prior; the cost is lower semicontinuous and positive on that set; gain is bounded; the ratio is bounded away from zero. If nothing improves the loss, w_*=∞. This is flux-note Result 2, including the known unique-versus-tied dichotomy for mutual-information costs (Azrieli 2021, credited there). It is not a criterion for arbitrary partial sensors. The flux note itself is still a self-check with one unreviewed author proof. This page inherits that limit. It does not hide it (NOTE.md:119, “the repo’s prior result”).

Telegraph, Hamming, error 1/2−x. Heat kT γ (1−2ε) ln((1−ε)/ε) equals kT γ · 2x ln((1+2x)/(1−2x)). At kT γ=1, heat/x² → 8, so every w>0 has a sufficiently small x with heat < w x. `check_onset.py` uses x=w/16 as a witness, not as an optimizer. Stock b=1−h₂(1/2−x) satisfies b/x² → 2/ln 2, so heat per stock bit tends to 4 ln 2 while loss saved per stock bit has infinite right derivative. Independent limits: heat/x² = 8.00000011 at x=10^{-4}, and K/b = 2.77258874 against 4 ln 2. Squared-error threshold 2γ kT is flux-note Result 3 (their symbol for the flip rate is r). OU threshold kT a/v is the existing worked-class statement. Neither is an observation-port tariff. The small-w Hamming gain w²/(32 kT γ) in CORE.md:106 matches minimizing 8 kT γ x² − w x.

`onset_iff` (Onset.lean:9–22): if every gain is positive and t is a real greatest lower bound of the cost/gain ratios, then some alternative has cost < w·gain iff t<w. The empty menu, the extended value +∞, the derivative test, and the heat floor are not in the file. NOTE.md:123 says that. The proof uses `IsGLB` in both directions and does not `sorry`.

## Labels

CORE status words match the note.

- Design rule, PROVED: CORE.md:54, citing NOTE.md:11–31. This is the pairwise test and F_ε, not a claim that every organization can be searched.
- Onset PROVED, local slope PROVED-IN-CLASS: CORE.md:56. Parity and the tied telegraph are named.
- Marginal price PROVED-IN-CLASS: CORE.md:58.
- Sensors PROVED-IN-CLASS, and the “buy only non-redundant sensors” reading is marked as not following: CORE.md:145.
- Miss and repair PROVED-IN-CLASS / OPEN: CORE.md:200.
- Interface PROVED-IN-CLASS / OPEN, product bound and cap slack: CORE.md:202.
- Quantum records OPEN; only the classical bracket is PROVED-IN-CLASS: CORE.md:204.
- HYP-METERED is a conjecture and is not a replacement of the hypothesis sentence: CORE.md:9. The claim-map row says the same.

Symbol collision. CORE.md:56 writes the finite-slope test as w G′₊(0) > C*′₊(0). NOTE.md:113 uses K′₊(0), and allows K=C*−C*(0) only when the technology curve is jointly achievable. CORE.md:80 defines C* as the least charge for at least b counted bits, which is exactly the curve that can be separated from the loss. The next clause in CORE.md:56 says an unattainable projection needs the global comparison, so the inequality is not actually licensed for a separated C*. The symbol is still the wrong one. Fix it to the joint charge before the draft is treated as aligned. This is why LBL is GAP rather than CORRECT. It is not a false status word.

New claim-map rows match the proofs, and their lean cells are narrower than their plain cells:

- UNIFIED-DESIGN, NOTE.md:19, pairwise Lean only. Scope GENERAL fits the ledger’s definition: no Gaussian step, hypotheses stated. The plain cell’s “common recovery sequence” is the w>0 iff.
- UNIFIED-ONSET, NOTE.md:105. The plain cell includes the convex slope and the useless-first-read caveat. Lean is `onset_iff` only.
- SENSOR-RELEVANCE, NOTE.md:39. “Zero improvement iff one optimal action remains optimal on the support” matches §2. `zero_value_iff` is the finite step.
- MISS-VALUE, NOTE.md:57. Conditional MI, binary repair comparison, and the non-identification sentence. Not formalized.
- INTERFACE-SLACK, NOTE.md:71. Product bound, range-scaled cost, no same-cap equivalence. Lean is the product induction only.
- Q-READOUT, NOTE.md:85. The sandwich, adaptive protocol included, not a coherent price. Not formalized.
- HYP-METERED, CORE.md:9, conjecture. HYP is left as a hypothesis. CLAIM_MAP_rows.md:39 leaves N28 open. That matches CORE.md:110–112.

COST-CURVE’s added sentence, that independently projected curves need not prescribe the same policy, is NOTE.md:19–25. It does not change B8. CT4’s new plain text still says the threshold is the convex lower bound and is operational when tight, with the Gaussian as that tight case. The package sentence is parity, not a new Gaussian formula.

Two README pointers in the refreshed rows do not contain their anchors:

- T42 is sourced at README.md:37. That line is the display J = Q̇ + w E[ℓ]. The anchor “one shared memory is cheaper” is README.md:59. The live ledger already cites README.md:59.
- BICAUSAL is sourced at README.md:76. That line is “The real-world test.” The BICAUSAL entry is README.md:97.

CORE line numbers that were checked against `TARGET/CORE.md` do land: T40 at line 15 (“the physical cost display in §1 is the adopted one”), heat rows at line 82, T60 at line 84 (“one direction only”), T41 at line 120 (“scales with the volume”), T44 at line 122 (“Screening needs a local precision”), FOUR at line 157. Unchanged and still accurate: T62 at `theory/AREA_LAW_PROBE_2026-11-23.md:15` (tracked flux scales with area), SWARM-RULE at `theory/swarm/SWARM_RULE.md:15`, HYP at THEORY.md:41, NEST-TOPDOWN at NESTING.md:39, CT4’s table anchor at THEORY.md:528.

## Lean and code

No `sorry` in `TARGET/lean/`. Re-elaboration:

- `GTAO.Synthesis.replacement_iff` depends on propext, Classical.choice, Quot.sound. Covers NOTE.md:27–30.
- `zero_value_iff`, same axioms. Covers the finite positive-support step in NOTE.md:43.
- `prefix_agreement`, same axioms. Covers the product induction in NOTE.md:73, given the one-step inequality.
- `onset_iff`, same axioms. Covers NOTE.md:107–109 for a real GLB on strictly positive gains.

`python3 -B code/check.py` reproduced `code/check.out:1–6`. `python3 -B code/check_onset.py` reproduced `code/check_onset.out:1–7`. The independent script agrees on the projection gap 3>1, the baseline window, XOR, majority totals, repair worth 0.102, the CT4 slope, telegraph 8x² and 4 ln 2, the nonconvex stake-3 sign change, the strict qubit sandwich, and interface TV 0.28.

## Boundary of the review

The note does not derive one price per bit for every adaptive system. It proves when a joint menu, a separated bit curve, a terminal sensor, a log-score update, a finite interface, one quantum encoding, and a memory-versus-blind comparison can be substituted. Charge and stake still have to be priced in one ledger. A blind comparator that violates the cap is still not the operational baseline. HYP-METERED is a conjecture. Cells, colonies, brains, and firms are not measured.

Not re-derived, and not given a new rating: the internal proofs of FLUX-FLOOR, the log-sum and tensorization steps inside Proposition RF, the Gaussian alignment argument, and the original T41, T42, T44 and T62 proofs. The sentences NOTE uses were checked against those statements and were not found contradicted.

No external spend was made from this review.

Status: done

Rating: NOTE §§1–7 are correct in the classes they state; onset is the strict inequality w>inf k/g under one blind baseline, the convex first-bit test is necessary and sufficient only inside that class, and parity plus K=b, G=b²/2 show why; CT4 and BLIND-RULE come back as slopes of bounds the repo already had; the quantum claim is the classical transcript between binary KL and Holevo for one encoding; Lean is four scalar lemmas with no sorry; the ledger patch matches those labels except CORE.md:56’s C* symbol and the T42 and BICAUSAL README line numbers.
