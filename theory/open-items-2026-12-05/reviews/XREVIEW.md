*Imported review records (grok-4.7, 5 Dec 2026); wording adapted to the repo vocabulary where needed. Line numbers refer to the files reviewed.*

## Round on §§G, A–F

# Hostile referee review — Synthesis 2 universal floor (solver: astra)

Reviewer: grok. Scope: `./TARGET/NOTE.md` §§A–G, `./TARGET/CORE_patch.md`, `./TARGET/CLAIM_MAP_rows.md`, `./TARGET/code/`, `./TARGET/lean/`, `./TARGET/prereg/`. Base tree: read-only copy of main `ae83f9c`. GOAL.md wins on conflicts with later briefs.

Ratings: CORRECT / WRONG (counterexample) / GAP / KNOWN (cite) / OVERSTATED / UNPROVED-BY-REVIEW.

Spend priority: §G. Independent rerun: `xreview_code/check_g_ab.py` (passed) and the author’s `TARGET/code/{structure,folds,repair,sensors,reuse}.py` (passed). Lean: `lake env lean GTAO/Synthesis2/Structure.lean` from `TARGET/lean_work_link`, exit 0.

## Per-claim table

| ID | Claim | Rating |
|---|---|---|
| G1 | Separate memories attain the centralized optimum under local sufficiency, additive costs, and separable actions/constraints | CORRECT |
| G2 | Coarsest exact tree messages: merge two subtree inputs iff every exterior completion gives the same answer | CORRECT |
| G3 | Cheapest binary tree under separable edge/join prices; 15-tree parity example 6 vs 8 edge bits | CORRECT |
| G4 | Approximation regret ≤ 2B, claimed sharp | CORRECT |
| G5 | Ruin-cap path bound | CORRECT |
| G6 | Counterexamples: shared discount, common hidden signal, parity, complementary layers, common ruin cap, rare query | CORRECT |
| G7 | Recovery of CT34, T7/K12, N64, F1, T42/T44 (partial) | CORRECT |
| A1 | Computable repair policy; 11/16 → 7/16, max fee 1/4 | CORRECT |
| B1 | γ^{−1/2} leading error for a smooth single well | CORRECT |
| B2 | Two-mode counterexample error 1/6 | CORRECT |
| B3 | Finite non-potential settling bound | CORRECT |
| C1 | Late contrast ≤ √(1−v²), attained by a partial read | CORRECT |
| C2 | Pulse-time minimality on the stated hardware menu | CORRECT |
| D1 | Design-ledger conditions | CORRECT |
| D2 | Fixed-fee sensor screen | CORRECT |
| D3 | Entropy count bound under log loss | CORRECT |
| E1 | T47 adoption matches the reduction and is not over-adopted | CORRECT |
| F1 | Preregistration drafts well-formed, not already decided by a short proof | CORRECT |
| L1 | Lean builds and matches the lemmas it is said to certify | CORRECT |
| M1 | CORE patch and claim-map labels match the proofs | CORRECT |

## Notes

### G1 — CORRECT. Sufficient finite DP; classical core credited.
`TARGET/NOTE.md:11–19`. Terminal costs add, each next-record marginal is a local kernel even off policy, and the legal menu is a product, so the centralized value at every legal history is the sum of the local Bellman values. A product of strict local minimizers is the unique optimal action on reached states. Correlated innovations are allowed: expectations of additive continuations use only marginals. `TARGET/code/structure.py:7–13` shares one innovation index across two blocks and keeps the joint value equal to the sum for three stages (rerun: values 17/8, 29/8, 27/8, 39/8).

The algebraic step is `rectangular_min` (`TARGET/lean/Structure.lean:8–11`). The file does not formalize the induction or the kernel hypothesis; the claim map says so. Projection of a centralized policy onto local conditionals preserves each block’s occupancy when the kernel is local, so separate probability caps survive and a cap on the union of failures does not. A deterministic menu need not contain those lotteries.

This is finite-horizon dynamic programming. Static team separation is Radner (1962); nonclassical information can fail (Witsenhausen 1968). The note already says it is not a new optimization principle. The six witnesses in G6 show that dropping any listed hypothesis can change the architecture. That is a set of sharp failures, not a formal necessity theorem for every coupled problem.

### G2 — CORRECT. Row lower bound is KNOWN and correctly credited.
`TARGET/NOTE.md:23–27`. On a finite rooted tree, full rectangular input support, one upward message per edge, deterministic exact task: two descendant assignments must be separated iff some exterior completion changes the root output. `message_refines_task_rows` (`Structure.lean:13–18`) is that converse and depends on no axioms. `rows_compose` (`:20–24`) is the two-child replacement step: child row labels determine the parent row, so one construction meets every cut’s `ceil(log2(#rows))` bound at once. A zero-error finite randomized protocol has a single good tape, so worst-case width does not fall. Among deterministic refinements the row label minimizes every separable tariff that is monotone under coarsening, entropy included, under the note’s zero extra non-edge cost. Variable-length one-shot coding is correctly not identified with entropy. Partial support and approximate tasks are excluded in the same paragraph.

The partition lower bound is one-way deterministic communication complexity (Kushilevitz & Nisan 1997), as cited. The simultaneous tree construction and the tariff DP are the part checked here.

### G3 — CORRECT. 15 trees, unique optimum 6, crossed pairing 8.
Rooted binary trees on 4 labelled leaves: `(2·4−3)!! = 15`. Task `(x1⊕x2, x3⊕x4)`, one currency unit per edge bit, free joins. Pairing 12/34 has six width-1 edges. Pairing 13/24 has four width-1 leaf edges and two width-2 internal edges. Independent enumeration (`xreview_code/check_g_ab.py`) reproduces the author’s assert: 15 topologies, costs `[6,7,7,7,7,8×10]`, unique winner `(((0,),(1,)),((2,),(3,)))` at 6, cross pairing at 8. Subset DP charges each cut’s task width once. The note does not claim a polynomial algorithm or a unique physical wiring.

### G4 — CORRECT, and 2 is sharp.
`TARGET/NOTE.md:33–35`. Uniform conditional cost error plus per-block total-variation error, weighted by the oscillation of the next local value, is a one-step score error `e_t` (finite alphabet, TV duality with the half-L1 convention). The factored policy and the true optimum each lie within `B=Σ e_t` of the surrogate, so regret is at most `2B`. Tie at surrogate charge 1 with true charges `1±η` has regret `2η`. `surrogate_regret` (`Structure.lean:26–29`) is only that one-shot comparison. Average conditional mutual information is correctly rejected as an off-policy certificate.

### G5 — CORRECT. Same coupling bound as the existing interface slack.
Conditional TV `δ_j` gives path TV at most `Δ=1−∏(1−δ_j)` by sequential maximal coupling; equality is available if the first mismatch is absorbing. Pinsker in bits is `TV≤√(I ln 2 / 2)`. A cost of range `M` moves by at most `MΔ`, and a ruin probability by at most `Δ`. The two-sided cap brackets are already `theory/unified-2026-12-05/NOTE.md:71–75`: `V_Q(ε+Δ)−MΔ ≤ V_P(ε) ≤ V_Q(ε−Δ)+MΔ`. Applying them twice produces the note’s `ε−2Δ` comparator and additive `2MΔ`, when the surrogate separation theorem applies at the tightened cap. Same-cap regret is unavailable; the unified note’s cap-zero example is the reason. The rare-query discontinuity is real: width 1 for every positive query probability, blind error `ε/2` (`structure.py` prints `1/2000` at `ε=1/1000`).

### G6 — CORRECT witnesses. The 7/16 pattern is already in STEP_04.
Rerun of `structure.py` matches the prose.

1. Independent bits, loss 4: blind 4, one local read 3, both local 2. A stipulated shared module at 3/2 is cheaper. Removing the discount restores the local optimum (tie at 2 if the shared price rises to 2).
2. One latent fair bit, free telling: one read serves both guesses at cost 1; isolated controllers pay 2.
3. Parity at fee 1/8: blind 1/2, either singleton 5/8, both reads 1/4. A two-bit subtree has 2 parity rows and 4 index-query rows.
4. Savings 8 only for `{B,C}`, else 5 for any set containing `A`. Unique optimum `{A}` at fee 4 and `{B,C}` at fee 2. `−F` fails submodularity on that pair. Cardinality still rises as the fee falls, so a monotone count is not evidence of a nested family.
5. Unsafe failure 1/4: two unsafe stores fail with probability `1−(3/4)^2=7/16>1/3`; one unsafe store is legal; best deterministic cost is 1, while separate caps would install nothing. The same 7/16 versus cap 1/3 collision is `theory/universal-floor-2026-12-05/STEP_04_causal_network.md:15`.
6. Rare query: see G5.

### G7 — CORRECT, and the partial recoveries are partial.
- **T7/K12.** `theory/THEOREMS.md:181–184` minimizes `Σ ψ(Δ_k)` with `ψ(Δ)=2 sinh(Δ/2)−Δ` and `Σ Δ=L`. Strict convexity gives equal log-widths. The note recovers that conditional clock result and explicitly leaves out necessity, a continuous-spectrum store count, and the withdrawn `L^{2/3}` (`THEOREMS.md:197`).
- **N64.** The from-zero count under nonincreasing decrements is `measurement/CLAIM_MAP_v2.md:506`. §D.3 states the exact prefix test (later increments never repay) and points the spectral work at `theory/LAYER_CONVEXITY.md`. It does not claim to close the open third-mode case.
- **F1.** `theory/axioms/THEOREMS.md:231–240`: submodular `J_0+h|S|` has minimizers closed under union and intersection, and the largest minimizer shrinks as `h` rises (Topkis). The note’s pairwise argument is the same inequality and yields the stronger “every high-fee minimizer sits inside every low-fee minimizer” for this cardinality perturbation. A modular weight check nests. The note refuses to derive the submodular premise from graph separation. §D.2’s submodular value is the other direction; the `{A}` versus `{B,C}` jump shows a monotone count without nested sets.
- **T42/T44/T41/T62.** The note calls these continuous mechanisms consistent with the finite cut, not corollaries of row counting. That matches `theory/unified-2026-12-05/NOTE.md:77`.
- **CT34.** Partial minimization and the strong-convexity perturbation bound are already `formal/lean/GTAO/CT34.lean:17–34`. Temperature matching on a tree remains Theorem N (`theory/nesting-2026-11-28/NESTING.md:39–55`). A scalar child value needs the input in hand before the child moves and no unrepresented output. G2 builds one such message. No inference to non-tree games.

### A1 — CORRECT.
`TARGET/NOTE.md:56–64`. Posteriors: `P(pos)=1/4`, fault given positive `3/4`, given negative `1/4`. At cap `3/16`, the no-read optimum leaves with probability `1/2` and costs `11/16`. Leaving only on the negative report costs `7/16` at risk exactly `3/16`. The break-even fee is `1/4`. Resetting the cap inside each branch costs `9/16`. The ratio sort (saving per unit risk `3` on the negative branch, `1/3` on the positive) exhausts the cap on the negative branch. `repair.py` recomputes the same three numbers from the convex hull. `diagnostic_break_even` (`Structure.lean:31–33`) is only the arithmetic comparison of those two costs. The plan-tree count `A^{(Y^H−1)/(Y−1)}` is a computability bound. One linear cap in the plane needs a vertex or a single edge. Uncalibrated effects and delays are left open.

### B1 — CORRECT. Coefficient checked on the Gaussian location family.
`TARGET/NOTE.md:72–78`. Parent `P_γ∝e^{−γf}`, marginal `Q_γ` carries the extra Laplace factor `a=det(B)^{−1/2}`. With `g=∇log a(u_0)` and parent Hessian `H`, `√γ TV(Q,P) → √(g^T H^{−1} g / (2π))`. Derivation: the centered ratio, scaled by `√γ`, converges to `g·Z` for `Z∼N(0,H^{−1})`; half the mean absolute value of a centered normal is that square root. The cubic term is odd on a centered ball, the quartic remainder is `O(γ^{−1})`, and the annulus beyond `γ^{1/16}` is `exp(−c γ^{1/8})`. If `g=0`, TV is `O(γ^{−1})`, with no claimed nonzero prefactor.

Special case `f=u^2/2`, `a=e^u`: `Q` is `P` shifted by `1/γ`, and `√γ TV → 1/√(2π)`. Exact Gaussian formula: at `γ=32,128,512,2048` the scaled errors are `−5.2e−4, −1.3e−4, −3.2e−5, −8.1e−6`. The author’s box midpoint rule in `folds.py` agrees to the same tolerance `0.002`. The writeup is a compressed Laplace argument: cutoffs and parity are right, and no explicit `γ_0` or constant is exhibited. The limit statement matches the calculation.

### B2 — CORRECT.
Modes with team curvatures `1` and `4`: minimum fold `(1/2,1/2)`, exact weights `∝ B^{−1/2}` so `(2/3,1/3)`, TV `1/6` at every `γ`. `folds.py` asserts the fraction. This rules out a universal rate, including the old `γ^{−1}` prediction. The historical slope `−0.480` is left as a miss (`NESTING.md:91–92`).

### B3 — CORRECT. Doeblin, with the tracking sum proved.
`TARGET/NOTE.md:82–86`. A prescribed kernel that, at every state, selects each site with probability `≥p` and then writes a fixed reference with probability `≥η`, puts mass `≥(pη)^d` on the reference profile in `d` steps. Common-atom minorization contracts total variation by `1−a`. For moving frozen stationaries, nonexpansion and `π_t P_t=π_t` give `TV(π_t Q, π_{t+d}) ≤ Σ_{j<d} TV(π_{t+j}, π_{t+j+1})`, hence `e_{t+d}≤(1−a)e_t+Σ δ`. Block drift `≤δ` yields `limsup e≤δ/a`. The bound dies as depth grows or `pη→0`. It does not produce a Boltzmann law, adaptive shares, or a uniform-in-depth rate. The method is the classical Doeblin coupling; the note says so. It is strictly wider than the reversible log-Sobolev bound cited from `theory/nesting-2026-11-28/TIME.md:98–106`. `folds.py` shows one opposing-preference two-step kernel with Dobrushin coefficient `49/90 ≤ 224/225`; that numerical kernel is a contraction witness, not an instance of the state-independent reset.

### C1 — CORRECT. The tradeoff is KNOWN and attained.
`TARGET/NOTE.md:92–97`. State `(I+a z Z+b x X)/2` with `x^2+z^2≤1`. Early success `(1+z v)/2` forces the Z-population total variation to be at least `v`. Kraus images of `X` have trace norm at most `2√(p_s q_s)` (rank-one bound, Cauchy–Schwarz, triangle inequality on `W+W†`). Helstrom then caps later success by `(1+x Σ√(p_s q_s))/2`. Classical fidelity gives `TV^2+(Σ√(pq))^2≤1`, so the later factor is at most `√(1−v^2)`. Lüders operators `√((I±v Z)/2)` map `X` to `√(1−v^2) X/2` on each branch and meet both ends. `reuse.py` enumerates the Born weights for `x=0.8`, `z=0.6` and matches `(1+zv)/2` and `(1+x√(1−v^2))/2` at five contrasts, including the endpoints.

Binary discrimination is Helstrom (1976). The visibility bound is Englert, PRL 77, 2154 (1996). Both are cited. A fresh ancilla inside the instrument is already a Kraus dilation; a pre-correlated ancilla is excluded.

### C2 — CORRECT on the stated menu.
Conditional pointer rotation by `gt` produces those Lüders operators with `v=sin(2gt)` for `gt∈[0,π/4]`, where both amplitudes stay nonnegative. The shortest pulse at fixed `g>0` is `t*=arcsin(v)/(2g)`. With a positive time tariff and flat fees, that duration is the cheapest legal pulse that hits contrast `v`, and it sits on the information-theoretic frontier. `v=0` skips the pulse. A missed deadline is infeasible on this menu. The note leaves open which real menu is cheapest (`NOTE.md:100`).

### D1 — CORRECT.
`TARGET/NOTE.md:104–117`. The local-slope test has no false negatives at a fixed stake exactly when every negative secant forces a negative initial right derivative. A supporting line at zero is a stronger sufficient condition and is weaker than convexity. Prefix stopping is optimal exactly when every later partial sum of increments stays nonnegative. The performance-difference identity is the standard telescoping advantage under the candidate distribution. Sign agreement of linear costs is proportionality on a neighborhood of the origin in the feasible span. The square condition for a weighted potential is Monderer–Shapley, already `NESTING.md:29–35`. A two-state chain with arbitrarily small flip probability keeps its stationary distribution and loses any deadline. Blackwell (1953) is correctly cited as a sufficient garbling test.

### D2 — CORRECT.
With deletion, additive fees, and diminishing returns, a sensor in an optimum has singleton value at least its fee, and the empty bundle is optimal iff no singleton strictly pays. The inequality `F(S)≤Σ F({i})` is what that empty-bundle test uses. It is necessary for the test to survive every nonnegative fee vector: set each fee to `w F({i})`; any bundle above the singleton sum then beats the empty prediction. `sensors.py` shows greedy coverage value `5/2` against optimum `{1,2}` at value `3`. Parity and a no-deletion cap stay outside, as cited.

### D3 — CORRECT.
Under log loss, the saving is `I(T;Y_S|G)≤H(T|G)`. Fees at least `h>0` therefore give `|S|≤⌊w H(T|G)/h⌋` at an optimum, provided buying nothing is feasible. Conditional independence is used only for the singleton screen (Krause & Guestrin 2005), not for the count. The author’s four-bit example has fee `6/5`, bound `3`, and an optimum of size `2`.

### E1 — CORRECT. Adoption stays inside the source reduction.
`theory/ACTING_DERIVATION_2026-11-22.md:21–49` already proves: at `b=0`, A7′ drops the effort coordinate and the path distribution is the uncontrolled one before optimization; the sum still needs R1’s product hypotheses, A8 for signs, and an extra separability assumption for the integer layer count. `TARGET/NOTE.md:119–125` and `TARGET/CORE_patch.md:11–15` adopt that controlled scoring convention, refuse a drift-derived sixth term, and leave the cubic ordering as a grid observation (`ACTING_DERIVATION_2026-11-22.md:159–177`, `ACTING_MEMORY` not the basis). `THEORY.md` is untouched. The editorial question at `CORE.md:199` is the right target. This does not price a general nonlinear gain.

### F1 — CORRECT as drafts. Neither primary is a short proof.
Gate text is `process/PREREG_GATE.md:13–21`. Both drafts have G1–G5, a miss band, a rival that disagrees by more than the stated resolution, a reach line, and different hit and miss actions. Both say they are unlocked.

- Boundary (`TARGET/prereg/boundary-radius-next/PREREG.md`). The old integer pair is `(2,2)` on 31 and 61 sites; the smooth ratio `2.067863694520` is a different statistic (`theory/BOUNDARY_SUFFICIENCY_2026-11-22.md:21,133–137`). The second moment `2t` is the walk identity at `BOUNDARY_SUFFICIENCY_2026-11-22.md:129` and does not fix the 5% shell (that is why the integer ratio missed). Predicting `(2,3)` at times 1 and 4 on 121 sites is an extrapolation of the old smooth radius `1.468…×2`, not a closed form. Computing it is a 121-site validated Schur complement, which is not a short proof. Integer and smooth scores cannot rescue each other.
- Acting (`TARGET/prereg/acting-floor-next/PREREG.md`). `C(1/2)=5` and `inf C=4.966383544211` match `theory/ACTING_MEMORY_2026-11-22.md:110,136`. The gap `5−F_0=0.033616…` already exceeds `0.030`, and `A(1/2)/16>0`, so the frozen fraction `r=1/2` lies outside the hit band. On the menu `{0.35,0.40,0.45,0.50,0.55}` the population excesses at `θ=16` are about `0.145, 0.042, 0.016, 0.045, 0.115`. One menu point sits in `(0,0.030]` and four sit outside, so a finite selector can hit or miss. Binomial noise on 4096 draws at `ψ(0.45)≈0.23` is several hundredths of a cost unit, comparable to those gaps. `J*≥inf C` is correctly demoted to a diagnostic. The oracle band `≤0.030` is a one-dimensional minimization and must stay a diagnostic, which the draft says.

Process lock steps (helper hashes, gate read, push before the run) are still outstanding. The drafts say that.

### L1 — CORRECT for the six lemmas. They are not the headline proofs.
`Structure.lean` builds. Axioms are `propext`, `Classical.choice`, `Quot.sound`, except `message_refines_task_rows` and `rows_compose`, which use none. The claim-map lean column matches this narrow scope: product minimum, row refinement, one-shot `2e` regret, the fee comparison `7/16+fee<11/16`, and transitivity of the last sensor inequality. No Bellman induction, bit-width count, hull recursion, Laplace expansion, or qubit instrument is formalized.

### M1 — CORRECT on status, scope, and Lean columns. Three line anchors are off by 1–2.
`TARGET/CLAIM_MAP_rows.md` labels STRUCTURE-LOCAL, TREE-RECORD, TREE-DESIGN, STRUCTURE-GAP, REPAIR-MENU, NEST-FOLD-RATE, NEST-RESET-MIX, Q-REUSE, SENSOR-FEES, and ACTING-CONTROLLED as proved-in-class, and the two misses as open. That matches the note. The Lean caveats match L1. NEST-NONMONOTONE, NEST-TIMEVARY, and NEST-TIME-OPEN stay open and only add the reset qualification.

`CORE_patch.md:7` states the sufficient architecture theorem, the 6-versus-8 example, the `2B` regret, and the shared-discount / parity / common-reserve failures, and it refuses a geometric-layer rule. The T47 paragraph does not adopt the cubic ordering. The nesting paragraph states the `γ^{−1/2}` coefficient, the flat-gradient `O(γ^{−1})` bound, the mode gap, and the Doeblin tracking bound, and it keeps the remaining open list (`NOTE.md:86–88`, `NESTING.md:174–180`).

Anchor slips, if the landing file is this `NOTE.md` byte for byte: SENSOR-FEES is cited at line 107 while “Sensors — SENSOR-FEES” is line 108; the radius draft anchor is cited at line 129 while “DRAFT PREREGISTRATIONS, UNRUN” is line 127; the CORE first-memory and sensor appendices cite 106 and 107 instead of 107 and 108. The sentences those rows add are the theorems above, not different claims.

## What this does not close
The universal price per bit for an arbitrary adaptive system is not a theorem in this note. The proved boundary is: local records match a centralized legal history when sufficiency, additivity, and rectangular constraints hold; an exact one-way tree has a coarsest message and, under separable tariffs, an exact topology DP; ignoring a coupling costs at most `2B`, sharp; joint ruin needs slack; one smooth well has the Laplace total-variation rate; a uniform reset gives a non-potential block contraction; one qubit has the Englert frontier on the stated meter. README’s open list — non-tree games, adaptive shares, overlapping teams, a real swarm, a general non-potential marginal, continuous menus outside the stated classes — stays open, and the note says so.

**Outcome:** No claim is wrong. §§G–E hold in the classes written, with classical cores credited, and they bound the universal floor rather than derive one price per bit. Lean certifies six lemmas. Both preregistrations can be locked and neither primary is already fixed by a short proof.

Status: done

## Round on §H

# Hostile referee review — Synthesis 2 §H (solver: astra)

Reviewer: grok. Scope: `./TARGET/NOTE.md` §H only, §H rows in `./TARGET/CLAIM_MAP_rows.md` (TASK-MIX, TASK-REUSE), §H text in `./TARGET/CORE_patch.md`. §§G, A–F already rated CORRECT in `./TARGET/XREVIEW_SYNTH2.md`; checked here only for contradiction. Base tree: read-only copy of main `ae83f9c`. GOAL.md wins on conflicts with later briefs.

Ratings: CORRECT / WRONG (counterexample) / GAP / KNOWN (cite) / OVERSTATED / UNPROVED-BY-REVIEW.

## Per-claim table

| ID | Claim | Rating |
|---|---|---|
| H1 | TASK-MIX: with a specified hidden-task distribution, BLIND-BITS and the design rule apply to the mixture; the baseline is the best blind policy with the same cues and timing | CORRECT |
| H1a | Path-KL bound \(B_\pi\ge\mathrm{kl}_2(d_\pi\Vert D_0)\) for \(d_\pi<D_0\), bits across cuts not \(H(T)\) | KNOWN |
| H1b | Exact risk-constrained projection \(\inf(E C+wd)=\inf_d[F_\epsilon(d)+wd]\) on the same menu | KNOWN |
| H1c | Counterexamples to a known-task-average comparator and to reading \(I(T;M)\) as the floor | CORRECT |
| H2 | TASK-REUSE: on full Cartesian support, two snapshots share an exact record iff every later query agrees; coarsest record is the common refinement | CORRECT |
| H2a | Separable fees: retain feature \(j\) strictly iff \(K_j<r_j n_j\) | CORRECT |
| H2b | Counterexample to “retain every reusable feature”: A-only 7, rebuild 8, full record 9 | CORRECT |
| H2c | Link to §G2 and to Lehman & Stanley UFR; locked UFR-P1 unedited and not implied | CORRECT |
| CH | CORE §H inserts match the proofs and do not contradict §§A–G | CORRECT |
| MH | CLAIM_MAP rows TASK-MIX and TASK-REUSE match scope, Lean, and status | CORRECT |
| LH | `UnknownTasks.lean` builds and matches the lemmas it is said to certify | CORRECT |
| NH | `unknown_tasks.py` rerun matches the saved output | CORRECT |

## Notes

### H1 — CORRECT. Mixture baseline is the right reading of BLIND-BITS.
`TARGET/NOTE.md:56–66`. Draw a finite task jointly with the world, put it in the latent state, and let each port’s free information \(G_j\) contain only what that receiver has actually been told. A query announced after the write sits in the decoder’s \(G\), not in the encoder’s. STEP_04 already allows action-dependent later kernels and forbids imposing a ruin cap on the synthetic blind distribution. One blind policy is scored on the mixture loss, so \(D_0\) is Bayes risk under the task distribution. The average of the known-task blind risks is a different number; H1c is the witness. A cap on the mixture is not a cap inside every task. Nothing here contradicts §G2’s cut floor or the unified separation of \(D_0\) from the risk-feasible baseline.

### H1a — KNOWN. The inequality is STEP_04, and the monotonicity direction is the one the bound needs.
`theory/universal-floor-2026-12-05/STEP_04_causal_network.md:3–9`, already formalized for positive interior losses in `formal/lean/GTAO/Universal/BlindConverse.lean`. Chain rule: replacing each paid kernel by \(P(V_j\mid G_j)\) leaves \(\mathrm{KL}_2(P_\pi\Vert Q)=B_\pi\). The appended coin and data processing give \(B_\pi\ge\mathrm{kl}_2(d_\pi\Vert E_Q\ell)\). For \(q>p\), \(\partial\mathrm{kl}(p\Vert q)/\partial q=(q-p)/(q(1-q))>0\), so \(E_Q\ell\ge D_0>d_\pi\) raises the second argument and \(\mathrm{kl}_2(d_\pi\Vert E_Q\ell)\ge\mathrm{kl}_2(d_\pi\Vert D_0)\). The note does not claim a new KL inequality. The sum is directed information across the cuts, not \(H(T)\) and not \(I(T;M)\). Endpoint coins are the STEP_04 limit argument; this file does not re-formalize them.

### H1b — KNOWN. Same infimum identity as the design rule.
`theory/unified-2026-12-05/NOTE.md:13–17`. For \(w\ge 0\), substituting \(d=d_\pi\) gives \(\inf_\pi(EC+wd_\pi)\ge\inf_d[F_\epsilon(d)+wd]\). A charge-approaching sequence with loss at most \(d\) gives the other side, because \(w d_\pi\le w d\). Empty infima are infinite. The identity is an equality of infima, not a claim that a minimizer is attained. H1 applies it on the mixture menu and says the technology curve at the bit lower bound is only a necessary charge. That matches the unified ledger caveat.

### H1c — CORRECT. Both comparators fail on a two-line example.
Fair \(T\), BSC crossover \(1/4\): blind mixture error \(1/2\), informed error \(1/4\), delivered information \(1-h_2(1/4)=\mathrm{kl}_2(1/4\Vert 1/2)\). Each known task has a blind error of 0, and the average of those errors is 0, so the “use zero unless you beat blind” rule would publish a zero floor. Independent fair \(X,T\), target \(X\oplus T\), store \(M=X\): \(I(T;M)=0\). Revealing \(T\) at decoding gives error 0 and the cut still carried one bit of \(X\), and \(\mathrm{kl}_2(0\Vert 1/2)=1\). Never revealing \(T\) leaves error \(1/2\).

### H2 — CORRECT. One-cut §G2, query on the exterior.
`TARGET/NOTE.md:70`. Full Cartesian support, exact \(f_t(x)\), no later look at \(x\). Shared deterministic record implies equal answers, otherwise the disclosed query has no legal output. The tuple of answers is sufficient and is the common refinement; duplicate rows are one symbol. Fixed width \(\lceil\log_2(\#\text{rows})\rceil\) is the G2 width, not a claim about every other cost. Partial support, approximate loss, or a query that stays hidden are excluded in the same paragraph. This does not contradict G2 or G5.

### H2a — CORRECT. Separable rent-or-buy; classical comparison, hypotheses stated.
Expected cost \(\sum_{j\in S}K_j+\sum_{j\notin S}r_j n_j\) with \(n_j=\sum_k P(j\in S_{T_k})\), by linearity, so the queries need not be iid. The cache does not change their distribution, rebuilds are discarded, and there is no joint discount, cross-inference, or late install. The sum separates, so every optimum keeps \(j\) when \(K_j<r_j n_j\), drops it when \(K_j>r_j n_j\), and may do either at equality. Constant \(p_j\) rewrites the strict case as \(N(r_j p_j-h_j)>F_j\). Nonpositive net saving per use and \(F_j\ge 0\) never satisfies that. A switch tariff is correctly named as a different meter, not given a phantom formula. G5’s complementary bundle is outside this menu.

### H2b — CORRECT. Arithmetic of the eight subsets.
Four uses, query AB or AC with probability \(1/2\), \(F_j=2\), \(h_j=1/4\), \(r_j=1\). Then \(K_j=3\) and \((n_A,n_B,n_C)=(4,2,2)\). Keep A: \(3+2+2=7\). Keep nothing: \(8\). Keep ABC: \(9\). Only A has \(3<r_j n_j\). The same three totals occur on every AB/AC sequence, because exactly one of B or C is missing whenever A is kept. The eight answer rows are a separate meter: \(((A,B),(A,C))\) separates all \(2^3\) snapshots, so the one-write record is 3 bits, not two disjoint 2-bit copies.

### H2c — CORRECT. UFR is cited as a different object, and UFR-P1 is not touched.
Lehman and Stanley’s “encode each regularity once, keep independent factors separate” is `archive/applications/UFR_FORGETTING_2026-11-24.md:13`, inside the cited `:9–23`. The repository’s own disclaimer that this is not a neural forgetting theorem is `:117–125`. UFR-P1 (`:33–36`, outcome and hit rule `:55–69`) is an unrun rank-versus-forgetting prediction. §H does not edit that block, does not run it, and the cache threshold does not imply it. Lines `:84–86` and `:103–108` are adjacent open gaps, not extra theorems.

### CH — CORRECT. The two inserts do not add a claim §H does not prove, and they do not fight §§A–G.
`TARGET/CORE_patch.md:9` keeps the mixture-versus-best-blind comparator, the finite causal scope, and the fact that a late query informs the decoder only. `TARGET/CORE_patch.md:13` keeps the Cartesian iff, then the separable example 7, 8, 9, and the disclaimer that this is not neural forgetting. The tariff \(F_j=2\), \(h_j=1/4\), \(r_j=1\) is left to the note; the citation `NOTE.md:68–74` contains it. §G2 already separates fixed-width row counts from other costs, and §G5’s joint discount sits outside the “separate fees” sentence. No conflict with the repair, fold, sensor, or acting paragraphs.

### MH — CORRECT. Both rows match the note.
TASK-MIX is `proved-in-model` / GENERAL, the same generality as BLIND-BITS: finite causal, no Gaussian or linear step, conditions stated in the row (`TARGET/CLAIM_MAP_rows.md:11`). Anchor line 58 is the theorem. Lean is correctly `not-formalized`. TASK-REUSE is WORKED-CLASS-ONLY (`:12`). “Retains the common query-row partition” means the record refines that partition, which is the iff proved in the note; finer records still retain it. “Strictly when” is the strict crossover, not a claim about ties. The Lean cell names the two theorems that exist and does not pretend they are the probabilistic menu proof.

### LH — CORRECT. Build exit 0. The two theorems are exactly as narrow as the row says.
`lake env lean GTAO/Synthesis2/UnknownTasks.lean` from `TARGET/lean_work_link`, exit 0. The work-link file matches `TARGET/lean/UnknownTasks.lean`. `late_query_decoder_iff` is decoder existence iff equal codes imply equal answers for every query, assuming the code is surjective onto the attained alphabet. Axioms: `[Classical.choice]`. It does not prove bit-width minimality. `cache_payback_iff` is \(F+Nh<N(pr)\Leftrightarrow F<N(pr-h)\) over all reals. Axioms: `[propext, Classical.choice, Quot.sound]`. Neither theorem is the path-KL bound.

### NH — CORRECT. Author script and an independent recomputation agree.
Rerun of `TARGET/code/unknown_tasks.py` prints the saved `unknown_tasks.out` verbatim: errors \(1/4,1/2,0\), mutual information \(0.188721876\) bits, XOR errors \(1/2,0\), 8 rows, caches 7, 8, 9. `xreview_code/check_h.py` recomputes \(1-h_2(1/4)=\mathrm{kl}_2(1/4\Vert 1/2)\), \(\mathrm{kl}_2(0\Vert 1/2)=1\), the sign of \(\partial\mathrm{kl}/\partial q\), all eight costs (unique minimum A at 7; AB and AC at 8; B and C at 9; BC at 10), the crossover algebra, and the design-rule identity on the menu \((C,d)\in\{(0,1),(4,0),(1,0.4)\}\).

## What this does not close
Finite causal schedules and the named cache menu only. No joint discount, no approximate task, no partial support, no switch tariff formula, and no identification of UFR-P1 with either theorem. The bit inequality and the cost–loss projection were already proved elsewhere; §H applies them.

Spend: none. Local Lean and Python only.

Outcome: §H stands. The bit floor and the cost–loss projection are known results, applied to the right mixture baseline; the late-query record, the separable cache rule, the 7/8/9 counterexample, the CORE sentences, and the claim-map rows are correct and do not contradict §§A–G.

Status: done


