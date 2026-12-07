# XREVIEW — ITEM 4 (terms and cap)

Hostile referee pass on `TARGET/ITEM.md` against Ace item 4, the solver artifacts, and fresh main (`repo/`, e5eb122).

| ID | Claim (ITEM.md) | Rating |
|---|---|---|
| C1 | KNOWN-IN-REPO — two displays, L14 | CORRECT BUT KNOWN |
| C2 | Theorem E — typed accounting, L16–21 | CORRECT |
| C3 | Theorem R — hypotheses A1–A8, L23–32 | CORRECT BUT KNOWN |
| C4 | Conditional five-heading form, L34 | CORRECT |
| C5 | Exact grid diagnostic, L36 | CORRECT BUT KNOWN |
| C6 | Interaction vs nonidentification, L38 | CORRECT |
| C7 | Survival to constrained designs, L42 | CORRECT |
| C8 | Zero-growth boundary, L44 | CORRECT BUT KNOWN |
| C9 | Theorem Pε — finite one-cap dual, L46–52 | CORRECT BUT KNOWN |
| C10 | Two notions of equivalent penalty, L54 | CORRECT BUT KNOWN |
| C11 | Nonconvex menu and dual gap, L56 | CORRECT |
| C12 | Compact convex, no finite price, L56 | CORRECT |
| C13 | Identification of ε, L58 | CORRECT |
| C14 | Numerical check `terms_cap_r2`, L62–67 | CORRECT |
| C15 | Lean `TermsCap.lean`, L69–74 | CORRECT |
| C16 | Ace judgment corrections, L78–79 | CORRECT |

Status: finished

Result: **PASS WITH FIXES**. No labelled claim is false, and the FULLY GENERAL / RESTRICTS THE CLASS labels are scoped by the sentence that carries them. Three citation or command repairs are required before the file:line layer is reliable. They do not change the mathematics.

Independent checks: `xreview_code/check_claims.py` (exact rationals for the grid, the finite dual, the face identity, the exact penalty, and the ε sets; floating-point only for the square-root completion).

---

## Commands the item cites

**Python.** From `TARGET/`, `python3 -B code/terms_cap_r2.py` exits 0. Stdout matches `TARGET/code/terms_cap_r2.out` line for line, including the 320 count (`4^3` score vectors times caps `k/4`, `k=0..4`).

**Lean, as written.** From `TARGET/`, `cd lean_work` fails. There is no `lean_work` directory. The packet link is `TARGET/lean_work_link` → the mission Lean tree. The referee command

`cd TARGET/lean_work_link && lake env lean GTAO/FinalForm/TermsCap.lean`

exits 0. Axiom lines match `TARGET/code/TermsCap.lean.out` exactly: `propext`, `Classical.choice`, `Quot.sound` on `typed_path_sum`, `finite_cap_support`, `mixed_cap_support`. No `sorry` in `TARGET/lean/`. The same command on `Drift.lean` and `Design.lean` also exits 0 with those three axioms only. Those two files are not claims of this item.

---

## C1 — two displays (L14). CORRECT BUT KNOWN

Restated: the frozen display groups holding as `κ I_mem + h K`, then acquisition, links, and staked loss, with no separate effort term in the exogenous model. Ace’s four resource headings plus one scored outcome are a different grouping. `CORE.md` books actual expected charge, actuator included once, and keeps the heat specialization distinct. Do not identify the displays term by term or add a compulsory heat term on top of an already measured charge.

Check: `THEORY.md:25–37` is that display; line 37 holds the outer world at effort `g=0`. `THEORY.md:39` already says R1 does not choose the five terms. `CORE.md:19–31` is the actual-charge ledger, the heat specialization, and T47 (price each physical channel once). `theory/unified-2026-12-05/COMPANION.md:7–24` is the term-by-term split and the statement that the five-term sum is not the heat-plus-stake sum. The “requested grouping” sentence matches Ace item 4, not a repo theorem. Label KNOWN-IN-REPO is accurate.

## C2 — Theorem E (L16–21). CORRECT

Restated: given a finite (or absolutely integrable, or nonnegative countable) list of postings and weights `t_be ≥ 0` with `∑_b t_be = 1`, the four heading totals sum pathwise to the meter total. The score is the sum of their expectations plus `w E ℓ`, and the ruin cap is a separate constraint.

Check: `∑_b ∑_e t_be a_e = ∑_e a_e` is the column-sum identity. It does not use independence, exogeneity, positivity of heat, or a price per bit. History-dependent debits, including a terminal rebate, are allowed because nothing in the algebra factors the joint distribution. Countable signed postings need absolute convergence; the text says so. `E ∑ C_b = ∑ E C_b` needs each heading integrable, which the RESTRICTS sentence requires. The cap is not derived; “separately” is the right word. A single unsplit terminal posting is a legal trivial partition and does not name a cause.

FULLY GENERAL is right for an exhaustive partition of numbers already in one additive unit. RESTRICTS THE CLASS is right for the physical reading (one nonduplicated meter, one horizon, tags, compatible units, integrability, and no summing of separately taken limsups). Nonnegative weights are stronger than the algebra needs; Lean correctly drops the sign hypothesis. That is a choice of statement, not an underclaim of the FULLY GENERAL sentence, which is about partitions.

Not a prior numbered theorem in the repo. The algebra is the finite-sum partition.

## C3 — Theorem R, A1–A8 (L23–32). CORRECT BUT KNOWN

Restated: R1/R1′ under A1–A8, with each hypothesis marked as restricting the class, and with E not depending on A7.

Check against `theory/REPRESENTATION.md:19–37, 41–64, 84–120` and `theory/ACTING_DERIVATION_2026-11-22.md:21–49`.

- A1, A3: Debreu on a product of at least three essential intervals, common positive scale. The ambient-product warning is right: the preorder is assumed on that product, not recovered by fitting a thin feasible subset. Preferential independence of two factors is not Debreu’s theorem (`REPRESENTATION.md:108`).
- A2, A4: risk-neutral expected currency, unique up to one positive affine map. A strictly increasing non-affine map preserves the argmin on a fixed menu and does not pass inside the expectation (`REPRESENTATION.md:27–33, 127`).
- A5: Lemma P removes a baseline; Lemma C gives `f(x)=p x` on `(0,∞)` from the rational Cauchy equation plus continuity (`REPRESENTATION.md:68–76, 110`). Linearity in duration is not linearity in bits (`REPRESENTATION.md:116`).
- A6: the coordinate is gross stock `I(M_t; X^t)`, finite Shannon or the finite-MI extension, not a uniqueness theorem for the metered resource (`REPRESENTATION.md:57–61`).
- A7 / A7′: exogenous ledger versus an effort coordinate only when effort is an independently ranked factor on the extended product; `b=0` drops that coordinate because the axiom removes it (`ACTING_DERIVATION_2026-11-22.md:21–49`). E’s regrouping uses neither.
- A8: nonnegative prices, and integer concatenation `f(n)=n f(1)` does not give separability of layer count from the interval factors (`REPRESENTATION.md:94, 112`). Both a layer tariff and a stock rent can sit under “keep”, which is how `THEORY.md:27` already groups `κ I_mem + h K`.

Placement nit, not a false sentence: an inessential coordinate has price zero under A1–A7 (`REPRESENTATION.md:90`), before A8. The A8 cell states that fact beside “only A8 gives `p_i≥0`”, which is the part that actually needs A8.

## C4 — conditional five-heading form (L34). CORRECT

Restated: if the non-loss R1/R1′ coordinates are exactly four tagged groups and the loss coordinate carries the affine stake, grouping summands reproduces E’s score once the monetary zero is fixed or booked as a baseline posting. E alone does not produce fixed unit prices. A1–A7 do not name the axes. If rescaling or shifting the zero changes what the reserve pays, the cap has to move with the ledger.

Check: partitioning a finite sum yields the grouped score. The constant `b` is the zero the citation discusses. A charge that depends on earlier events (the volume rebate already allowed in E) is not a fixed `p_i`. Non-canonicity of the names is already `THEORY.md:39`, `REPRESENTATION.md:21–25`, and `CORE.md:11`. The reserve sentence is `REPRESENTATION.md:150–152` (the cited block 123–152 is the surrounding affine-freedom argument). The conditional does not claim that mutual information is itself a posted debit.

## C5 — grid diagnostic (L36). CORRECT BUT KNOWN

Restated: on a full integer box `0≤n_i≤m_i` with every `m_i≥1`, `C(n)=C(0)+∑ f_i(n_i)` with `f_i(0)=0` if and only if every mixed unit difference vanishes. Those `f_i` are unique in that normalization. Constant unit prices need the increments constant along each axis as well. The growth-grid theorem in the repo is the fixed-price special case.

Check: necessity is differencing. Conversely, `Δ_j Δ_i C=0` on the full box makes the `i`-increment independent of the other coordinates, because any two sites with the same `n_i` are joined by unit steps that stay in the box. Telescoping from the origin gives `f_i`, and `f_i(t)=C(t e_i)-C(0)`. A cross difference that vanishes only at the origin does not suffice; the text says every available mixed difference. `xreview_code/check_claims.py` rebuilds a nonlinear additive example and rejects a single off-axis interaction.

This rectangle test is classical finite differences, not a new functional equation. The fixed nonnegative price case on mean log offspring, including the refusal to choose the axes, is `theory/one-objective-2026-12-05/NOTE.md:13–17`. RESTRICTS THE CLASS (named axes, full factorial grid, cardinal response) is accurate and is why the collinear device in C6 is not a counterexample to the test.

## C6 — interaction vs nonidentification (L38). CORRECT

Restated: `C(0,0)=0`, `C(1,0)=C(0,1)=C(1,1)=1` has mixed difference `-1`, so no pair of independent read and send functions adds. E still holds if the fee is one posting. Separately, if the only legal points are idle at 0 and the joint action at 1, every split `(a,1-a)` with `0≤a≤1` fits, with no interaction term.

Check: `1-1-1+0=-1`. Joint cost `a+(1-a)=1`. The script prints the same five splits as the item. The two failures are different: the rectangle is not additive; the diagonal menu is additive in infinitely many ways. An extra “shared” coordinate is a convention, not a derived owner. `STEP_05` discusses a different activation-fee jump; it does not contain this pair of examples.

## C7 — survival to a family of caps (L42). CORRECT

Restated: for a measurable ruin event `R`, “survive with probability at least `s`” is `r_u≤1-s`. Minimizing `r` returns `r_*=inf r_u`, not a tolerance `s`. If the infimum is attained, lex (minimum risk, then minimum `J`) is minimum `J` on the cap `r_*`. A cap `r_*+δ` is a further choice. Finite perfect-recall H4 computes `r_*` by immediate-failure mass plus unnormalized live branches, then pastes minimizers.

Check: `P(R^c)=1-P(R)` uses no controller. FULLY GENERAL for that identity is right. If `r_*` is attained then `{r≤r_*}=`{r=r_*`}, so the lex set equals the constrained argmin. A script check on a four-policy menu gives both values equal to 1 at `r_*=0`. RESTRICTS THE CLASS (which ranking, which legal continuations, attainment, tie-breaking on the other axis) is right and not understated.

The Bellman step is the usual one. Immediate ruin and later ruin are disjoint. If `K^s(h'|h,a)` is the joint probability of surviving and moving to `h'`, not the conditional probability given survival, then

`Q(h,a)=p(h,a)+∑_{h'} K^s(h'|h,a) R^*(h')`

is the ruin probability of action `a` followed by an optimal continuation, and a finite action set attains the minimum. Pasting those actions attains `r_*`. Conditioning away the failure mass and forgetting to multiply back by the survival probability would undercount. “Unnormalized” is the correct warning.

Citation defect, required fix: `context/PARKED_H3_H4.md` is not in this repo. `theory/open-items-2026-12-05/NOTE.md:80–88` is the normalized Bayes repair recursion for pairs `(risk, cost)`, with report weights `q_y`. It is not the unnormalized live-branch formula. The formula is written in prior Item 1, lines 77–81, which this packet says is reviewed separately.

## C8 — zero-growth boundary (L44). CORRECT BUT KNOWN

Restated: if `W≥0` vanishes on ruin and `E log^+ W<∞`, then `P(ruin)>0` implies `E log W=-∞` in the extended reals. If zero occurs only on ruin and some zero-ruin design has finite log expectation, growth maximization throws out positive-risk designs, may still rank the safe ones by growth rather than currency, and need not produce a positive `ε`. Do not push the positive-multiplier ergodic proof across zero.

Check: truncate at `-M` on `{W=0}` and on the far negative tail. The truncated variables decrease to the extended logarithm and are dominated on the positive side by the integrable `log^+`. Their expectations are `≤ E log^+ W - M P(W=0) → -∞`. So the extended expectation is `-∞`, not an `∞-∞` indeterminate. Without `E log^+ W<∞` the integral is undefined; the hypothesis is necessary and is the right tightening of the repo sentence.

`theory/GROWTH_BRIDGE.md:234` already records the `-∞` conclusion and that it is a cap at zero, not a free `ε∈(0,1)` with a risk-neutral ranking on the survivors. Line 262 says the cap is an input. `theory/one-objective-2026-12-05/NOTE.md:7` assumes strictly positive multipliers and integrable logs. The citation range `224–232` stops at the first bullet of that discussion. The operative sentences are 233 (choosing `ε` is an extra act) and 234 (`W=0` sends the log expectation to `-∞`). RESTRICTS THE CLASS (the zero factor is extinction of the scored entity, not one failed leg of a live portfolio) is right: `log` of a sum does not go to `-∞` when a single summand does.

Designs whose positive part is nonintegrable are outside the extended ordering rather than ranked at `-∞`. Under the paragraph’s hypothesis they are not counterexamples. A safe design with finite log expectation still beats every positive-risk design to which the truncation lemma applies, and an undefined objective is not a maximizer.

## C9 — Theorem Pε (L46–52). CORRECT BUT KNOWN

Restated: on a nonempty finite list of rows with finite `J_i, r_i`, and free ex ante mixtures, every feasible cap has

`V = min_{r(q)≤ε} J(q) = max_{λ≥0} min_i {J_i+λ(r_i-ε)}`,

with a finite attaining `λ`, including at `ε=min_i r_i`. Optimal lotteries are exactly the feasible ones supported on minimizing penalized rows and complementary to `λ`. A binding cap can have `λ=0`. Units are currency per unit of ruin probability.

Check, in the order of the proof.

Weak duality: for feasible `q` and `λ≥0`, `min_i θ_i ≤ J(q)+λ(r(q)-ε)≤J(q)`, so the dual is at most `V`.

The simplex slice is compact and `J` is linear, so `V` is attained when the slice is nonempty.

Rows with `r_i=ε` are feasible, hence `J_i≥V`. Rows with `r_l<ε` give nonnegative upper bounds `(J_l-V)/(ε-r_l)`. Rows with `r_h>ε` give lower bounds `(V-J_h)/(r_h-ε)`. The two-point mixture with weights `(ε-r_l)/(r_h-r_l)` on `h` and `(r_h-ε)/(r_h-r_l)` on `l` sits on the cap, so its cost is at least `V`, which rearranges into lower bound `≤` upper bound. Therefore `λ* = max{0} ∪ {lower bounds}` is finite, clears every upper bound, and is zero when there is no row above the cap. Every penalized row is then at least `V`. Weak duality forces the inner minimum to equal `V`.

At `ε=min r_i` there is no strictly safe row. Upper bounds are vacuous and every lower bound has a positive denominator, so `λ*` is still finite. Strict feasibility is not used. Script: rows `(0,5)` and `(1,0)` at cap 0 give `V=5`, `λ=5`. Rows `(0,1)` and `(1,1)` at cap 0 give `V=1`, `λ=0`, so a binding cap need not have a positive price.

Slack identity: if `min_i θ_i=V`, then for every lottery

`J(q)-V = E_q[θ_i-V] + λ(ε-r(q))`.

Both summands are nonnegative on the feasible set, and they vanish together exactly on the stated face. Checked on every weight in `{0,1,2,3,4}` (normalized) for scores in `{0,1,2}^3` and caps `{0,1/2,1}`: no failure. The identity does not need the constructed `λ` to be the only maximizer. For every dual maximizer the same algebra applies, and a larger multiplier is kept honest by complementary slackness. Example: cap 0, rows `(0,1),(1,0)`, every `λ≥1` is dual optimal; `λ>1` makes the unsafe row strictly penalized, and `λ=1` ties it but complementary slackness still forces risk 0.

The feasible set of a linear objective with one inequality on the simplex has a vertex with at most two positive weights, so pair crossings plus feasible pures exhaust the primal. That is why the item’s vertex program is complete for this theorem. Script: the constructed dual matched that vertex value on the item’s 320 programs and on 200 further random rational menus, including endpoints. No upper-bound violation.

RESTRICTS THE CLASS (finite row hull, affine expectations, ex ante cap, implementable mixing, no switching fee) is the right boundary. C11 and C12 show each drop matters.

This is linear-programming strong duality on a polyhedron, which does not need Slater. Standard reference: Bertsimas and Tsitsiklis, *Introduction to Linear Optimization*, Theorem 4.4. The repo’s nearby text is weaker and assumes regularity: `theory/unified-2026-12-05/NOTE.md:33` (a binding multiplier need not be strictly positive; units need not be currency per bit) and `theory/REPRESENTATION.md:333–337` (CT22 uses `θ'≠0`). The item says “compare”, and that word is accurate. The endpoint construction is not those paragraphs.

## C10 — exact penalty (L54). CORRECT BUT KNOWN

Restated: a supporting price `λ r` can leave infeasible rows inside the penalized argmin. The hinge `J(q)+M(r(q)-ε)_+` has exactly the constrained minimizers once `M>λ`, if a supporting inequality and a primal optimum exist. No single finite `M` works for every technology.

Check: row support extends by affinity to every lottery, which is what `mixed_cap_support` formalizes. For `r(q)>ε`,

`J(q)+M(r-ε) ≥ V - λ(r-ε) + M(r-ε) = V+(M-λ)(r-ε) > V`.

Feasible scores are unchanged. At `M=λ` the infeasible endpoint of `(0,2),(1,0)` at cap 0 still scores `V`. Script confirms `M=λ` ties and `M=λ+1` lifts it. For the family `(0,1+K),(1,0)` at cap 0, `λ=1+K`, so any fixed `M` fails once `K≥M`.

FULLY GENERAL under the stated hypothesis is right: finiteness is not used, and C12 is the case where no finite supporting `λ` exists, so the hypothesis does not apply. The exact-penalty threshold `M>λ` is classical (Bertsekas, *Nonlinear Programming*, exact penalty functions; Han and Mangasarian, Math. Programming 17, 1979).

## C11 — nonconvex menu (L56). CORRECT

Restated: pure rows `(0,2),(1/2,3/2),(1,0)` at cap `1/2`. The middle row is the unique pure optimum at cost `3/2`. No `λ` makes it the minimizer of `J+λ r`, because that would need `λ≤1` and `λ≥3`. With public mixing, half of each endpoint costs 1. At `λ=2` both endpoints minimize the penalized score, including the infeasible one. The dual value is 1, strictly below the pure primal `3/2`.

Check: `3/2 + λ/2 < 2` gives `λ<1`; `3/2 + λ/2 < λ` gives `λ>3`. Mixture weight `1/2` has risk `1/2` and cost `1`. The linear program’s unique optimum is that mixture: any positive weight on the middle row raises cost above 1 (rederived from `J=2-0.5 q_b-2 q_c` subject to `0.5 q_b+q_c≤1/2`). At `λ=2`, `J+λ(r-ε)` equals 1 on both endpoints and `3/2` on the middle, so the inner minimum is 1. The printed “penalized endpoints=2,2” is `J+λ r`, which is the same argmin shifted by `λε=1`. Both normalizations tie. They do not contradict the dual value 1.

The pure problem and its Lagrangian dual have a gap because the feasible set of pure rows is not the convex hull. The mixed primal meets the dual. “Lost tie” is the right name for the infeasible endpoint remaining penalized-optimal.

## C12 — convex, no finite multiplier (L56). CORRECT

Restated: the set `0≤r≤1`, `1-√r ≤ J ≤ 1`, cap `r≤0`. The minimum is 1, attained at the origin. Every finite `λ≥0` has some feasible point of the uncapped set whose penalized cost is below 1. The dual approaches 1 and never attains it.

Check: `1-√r` is convex, so the region above it and below 1 is compact and convex. At cap 0 the only point is `(0,1)`. On the lower boundary,

`1 - √r + λ r = 1 - 1/(4λ) + λ (√r - 1/(2λ))^2`

for `λ≥1/2`, by completing the square. The infimum is `1-1/(4λ)<1`. As `λ→∞` it approaches 1. For every finite `λ`, `r<1/λ^2` gives `λ r < √r`. Script: absolute error against `1-1/(4λ)` is about `10^{-16}` on a grid of `λ`, and the `λ=1000` infimum is still below 1. The right derivative of `V(ε)=1-√ε` at 0 is `-∞`, so no finite subgradient exists. Convexity alone does not give the finite endpoint multiplier of C9. Boyd and Vandenberghe, *Convex Optimization*, §5.2.3, is the constraint-qualification backdrop; this square-root set is a concrete witness, and the algebra checks.

## C13 — what is identified about ε (L58). CORRECT

Restated: if `u` minimizes `J` on a known menu, the compatible caps in `[0,1]` are exactly those with `r_u≤ε` and with every strictly cheaper legal design at risk `>ε`. Ties may stay. Pure menu `(0,1),(1/2,0)`: the safe choice forces `0≤ε<1/2`; the cheap choice forces `1/2≤ε≤1`. Mixtures can pin a strictly trading point, and they do not pin the unconstrained cheap optimum.

Check: the set equality is feasibility plus the definition of a minimizer. Script on the pure menu, caps `k/20`: safe optimum on `{0,1/20,...,9/20}`, cheap optimum on `{1/2,...,1}`. With mixtures of `(0,1)` and `(1/2,0)`, any `ε>0` admits a small weight on the cheap row that is feasible and strictly cheaper, so the safe pure choice survives only at `ε=0`. The item does not claim the pure interval survives mixing; it says the inference may be sharper on a strictly trading frontier. For the midpoint of `(0,2)` and `(1,0)`, cheaper designs are exactly the mixtures with risk in `(1/2,1]`, so the only compatible cap is `ε=1/2`. The unconstrained cheap end of `(0,1),(1/2,0)` remains optimal for the whole interval `[1/2,1]`, because nothing is cheaper. Same scores, different caps. A survival target or an external mandate can select one; the observed risk does not.

The negative conclusion is already the OPEN line `theory/one-objective-2026-12-05/NOTE.md:17` and `theory/GROWTH_BRIDGE.md:262`. The set description and the two pure intervals are the definition, checked numerically.

## C14 — numerical check (L62–67). CORRECT

Rerun matches the saved stdout. See the command section. The vertex program is the right finite check for C9–C11, not a substitute for the proof. It does not sample C12.

## C15 — Lean (L69–74). CORRECT

`typed_path_sum` is the finite column-sum identity, signed weights allowed. `finite_cap_support` builds `λ` as the max of zero and the above-cap ratios, assuming the safe-row inequalities and the cleared cross inequalities; the arithmetic matches the rearrangement in C9. `mixed_cap_support` pushes a row inequality onto every `q≥0` with mass 1, which is the step C10 uses on infeasible mixtures. The file does not claim simplex attainment, derivation of the cross inequalities from feasibility, or the face characterization. The item says those stay in the prose. That division is accurate. Axioms and exit code: command section. No `sorry`.

## C16 — where Ace’s judgment changes (L78–79). CORRECT

Ace item 4 asks for a canonical keep/obtain/share/act/loss decomposition under stated representation axioms, or a proof of what cannot be derived, and asks what of the cap comes from survival and what stays an input.

Point 1: canonical attribution does not follow. C6’s rectangle blocks independent read and send charges. C6’s joint device has a segment of nonnegative splits. R1 takes the coordinate list as an input (`REPRESENTATION.md:21`). A7 leaves a separate world-control lever out of the exogenous display. Ace’s sentence already allows a negative result; the required change in the final form is to state that negative result rather than a canonical decomposition. The counterexamples support the change.

Point 2: H4, read as minimum ruin probability, supplies `r_*` and therefore the feasibility endpoint of the cap. A chance constraint on a currency score, a linear supporting price, and `E log W=-∞` on extinction are three different maps. C11 separates the first two on a nonconvex menu. C8 separates the third from any positive `ε`. None of the three returns an interior acceptable cap. `theory/one-objective-2026-12-05/NOTE.md:17` stays OPEN. Deduction of that cap from persistence alone is refuted by the pure-menu interval in C13 and by the gap between `r_*` and a slack tolerance in C7.

---

## Fixes required

1. Replace the H4 citations at ITEM.md line 42. `context/PARKED_H3_H4.md` is not in the repo. `theory/open-items-2026-12-05/NOTE.md:80–88` is the normalized repair dynamic program, not the unnormalized live-branch recursion. State that recursion here, or cite a repo line that actually contains it.
2. Change the Lean command at line 69 from `cd lean_work` to `cd lean_work_link` (the path that exists in this packet). The axiom transcript itself matches a successful run.
3. Move the growth-bridge citation at line 44 from `224–232` to `230–234` (and keep `262–267`). Lines 233–234 are the sentences that separate an imposed threshold, and a zero factor, from a derived positive cap.
