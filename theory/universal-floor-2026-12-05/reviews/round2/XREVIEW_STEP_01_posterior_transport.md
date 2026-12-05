*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 01 exact rate-free fast-channel floor

Hostile referee review of `./TARGET/STEP.md` (round 2, after the fix pass of 5 Dec 16:02 ET).
Repo copy is fresh main. Prior review: `./TARGET/PRIOR_XREVIEW.md`.
Reviewed two-state proof: `./TARGET/SOLVE_full.md` (the file this snapshot has for `../SOLVE_p_astra.md`).
Solver proof note was context only. Lean cited by the step: `TARGET/lean/Transport.lean`, `TARGET/lean/Certificates.lean`, typechecked from `TARGET/lean_work_link`.

Status: complete

## Rating

The revised step stands. For a finite hidden world, finite actions, and a finite stochastic kernel, the infimum of stationary reading-resolved memory heat over finite memories with positive occupation on every used state equals the infimum of the stated finite-atomic transport problem. Both directions were re-derived here: every two-way physical edge maps to an atom whose adjusted costs sum to the true heat, and every positive-mass transport point maps back to a chain whose heat is at most that cost. The column-cone comparison, the weak dual, and the reductions to FLUX-FLOOR (proved-in-model), NETWORK-FLOOR (proved-in-model), and the reviewed binary interior are correct on the scopes below.

It is an infinite linear program over an explicit dictionary. It is not a closed form, not an algorithm, and not a positive price per bit. Under steering the value can be negative (a full-observation sample reached memory heat \(-0.080940\)). It does not close the "Not shown" list in `README.md:18`.

Round-1 mathematical objections are met by the revised text. Nothing in the mathematical statement was found false. Two pointers are not in this snapshot: `../XREVIEW_astra_L149_161.md` and the architecture notes `STEP_04` / `STEP_09`. Their absence does not cut the transport proof. Lean proves four algebraic identities used inside lines 15–19. It does not prove the realizability theorem.

## Claim table

| ID | Lines | Claim | Rating |
|----|-------|-------|--------|
| C1 | 3 | Size-free infimum of stationary reading-resolved memory heat equals this finite-atomic transport problem, for any finite world, finite actions, and any finite stochastic \(w\). Vertices are posteriors and actions; columns and costs are explicit functions of \(w\). | CORRECT |
| C2 | 3 | Arbitrary action-dependent \(L^a\), including nonreversible worlds. No minimax interchange and no continuum ladder. Infinite dictionary, not a closed form or a terminating algorithm. | CORRECT |
| C3 | 5–13 | Program data: \(W_i=q_i L^{a_i}\), loss, \(k\), \(h\), vector balance, empty value \(+\infty\), finite support, positive mass on used endpoints, finite superposition, no massless transit vertices, prescribed-graph labels. | CORRECT |
| C4 | 13 | Total stationary EP adds \(\sum_{i,x\neq x'} m_i q_{ix} L^a_{xx'}\log(L^a_{xx'}/L^a_{x'x})\) when that environment heat is finite. Unidirectional positive world flux makes total EP infinite. Memory heat needs no reversible-world hypothesis. | CORRECT |
| C5 | 15 | Forward map \(v=m_j b\), \(u=m_i c/(m_j b)\): hidden current is \(vk\); true heat is \(vh+v(\mathbf{1}^T k)\log(m_j/m_i)\); that potential sums to 0 because scalar memory current is divergence-free, which uses \(\mathbf{1}^T W_i=0\) together with the vector balance. Joint stationarity is that balance. | CORRECT |
| C6 | 15 | Merge equal \((q,a)\). An internal loop has zero divergence and adjusted heat \(v(w_y\cdot q)(u-1)\log u\ge 0\), so it may be dropped. Reversal \(u\mapsto 1/u\), \(v\mapsto uv\) preserves cost and negates current. | CORRECT |
| C7 | 17 | Converse rates \(c=vu/m_i\), \(b=v/m_j\). Balance and loss survive. \(H(c,b)=Ac\log(c/b)+Bb\log(b/c)\) is a sum of perspectives of \(t\log t\), positively homogeneous, hence subadditive, so merging rate pairs cannot raise cost. No division by \(w\). The two infima agree. | CORRECT |
| C8 | 17 | Domain is stationary distributions, closed-class mixtures allowed. An imposed irreducibility constraint needs the labelled support and a connectivity check in the converse. | CORRECT |
| C9 | 19 | The optimum depends on \(w\) only through the cone of its columns. A columnwise nonnegative combination cannot raise the \(w\)-optimum; equal cones give equal values. \(k\) and \(h\) are linear in the column. Free per-reading rates, not a sensor-refresh theorem. Different cones need not separate one task. | CORRECT |
| C10 | 19 | In two hidden dimensions the extreme rays are the extreme likelihood ratios. In higher dimension an atom moves the whole vector \(w_{\cdot y}\odot(uq_i-q_j)\); independent coordinate-pair decompositions need not be one physical reading. | CORRECT |
| C11 | 21 | If \(k\cdot(\phi_i-\phi_j)\le h\) on allowed atoms, then \(\sum_i m_i W_i\cdot\phi_i\) is a lower bound. A posterior-only potential certifies every graph. Attainment is not claimed. | CORRECT |
| C12 | 23 | Singleton-revealing columns permit full-state rates, hence the exogenous problem equals FLUX-FLOOR, and steering total EP in the full-support class reduces to NETWORK-FLOOR. Both clauses sit under the singleton hypothesis. Not a noisy-sensor theorem. | CORRECT |
| C13 | 23 | In the binary fast-channel setting both directions realize the design class of `SOLVE_full.md`; the reviewed interior evaluates this infimum. The abstract equivalence does not use the endpoint block. | CORRECT |
| C14 | 23, 27 | Those endpoint cases "have a separate review" at `../XREVIEW_astra_L149_161.md` (body cites `:44–46`, fix pass cites `:44–50`). | UNPROVED-BY-REVIEW |
| C15 | 23 | A rate shared across edges is a tie and must not be erased by free atoms or by vertex merging. | CORRECT |
| C16 | 27 | Fix pass: prior review confirms equality of infima, not a closed form, algorithm, or positive memory-heat floor. Binary import is `SOLVE_full.md:32–60,98–145` (also uses `:64–97` between those ranges). | CORRECT |
| C17 | 27 | `atom_traffic` ends at `field_simp`; the Unused `ring` is not in the current sources. The four named lemmas are the formal pieces inside lines 15–19. They are not the realizability theorem. | CORRECT |

C14 is the only unchecked claim. It is bibliographic. The transport proof does not depend on it.

## First-round objections

| # | Prior objection (`PRIOR_XREVIEW.md`) | Revised step | Status |
|---|--------------------------------------|--------------|--------|
| O1 | L8–14. Equality of the two infima, not a closed form, algorithm, or positive memory-heat floor. Steering can make the value negative. Does not close `README.md:18`. | L3 already denies a closed form and an algorithm. L27 cites the prior rating and repeats the non-claims. | Answered. Negative heat rechecked: full-observation minimum \(-0.080940\) over 40 draws. |
| O2 | L128. Do not read the NETWORK-FLOOR sentence as a noisy-sensor theorem. | L23 is unchanged. The singleton-column quantifier still governs both clauses. `theory/network-floor-2026-12-05/NOTE.md:24` (outside the step's cite `:5–16`) is the sensor caveat. | Answered only by that scope. The false reading remains available to a careless cite. It is not what the sentence says. |
| O3 | L130. The binary endpoint block (solve `:149–161`) was unreviewed and is not needed for the equivalence. | L23 and L27 restrict the import to the interior and say the equivalence does not need the endpoints. | Answered for the dependency. The new sentence that a separate review now exists is O4. |
| O4 | — (new in the fix pass) | `../XREVIEW_astra_L149_161.md` | Not in this snapshot. Line range in the body (`:44–46`) and the fix pass (`:44–50`) cannot be compared. UNPROVED-BY-REVIEW. |
| O5 | L142–143. Unused `ring` after `field_simp`, with an unused-tactic warning. | L27: local `Transport.lean:28–31` ends at `field_simp`. | Answered. Both copies are identical and have no trailing `ring`. `lake env lean` exited 0 with no linter warning. |
| O6 | L144–154. Lean does not prove realizability, reversal, loop deletion, equality of infima, the cone comparison, or the dual bound. | L27: the named lemmas support pieces of lines 15–19, not the realizability theorem. | Answered. Exact coverage is below. |

## What was re-derived

Reading-resolved heat on one oriented edge at one reading, with forward rate \(c\) and backward rate \(b\), is
\[
H=(Ac-Bb)\log(c/b),\qquad A=\sum_x p_{xi}w_{xy},\quad B=\sum_x p_{xj}w_{xy}.
\]
That is the fast-channel convention at `theory/sensor-price-2026-12-05/NOTE.md:13–17`: one memory bath, rates that depend on the memory state and on \(y\), no sensor bath. It is not the Schnakenberg heat of the sensor-eliminated generator. On one noisy chain the resolved heat was \(0.016020\) and the lumped-rate heat was \(0.006912\).

Row-generator convention: \(W_i=q_i L^{a_i}\) and \(\sum_x W_{ix}=0\) for any rate matrix, reversible or not. With \(v=m_j b\) and \(u=m_i c/(m_j b)\),
\[
J_x=w_{xy}(m_i q_{ix}c-m_j q_{jx}b)=v k_x,
\]
\[
\Bigl(\sum_x J_x\Bigr)\log(c/b)=vh+v(\mathbf{1}^T k)\log(m_j/m_i).
\]
Both identities are symbolic zeros, including a structural zero of \(w\). The potential is the divergence of the scalar memory current against \(\log m\). Vector balance plus \(\sum_x W_{ix}=0\) removes it, so \(\sum vh\) equals resolved heat. An unbalanced arc with the same masses leaves potential \(\log(0.8/0.2)=1.386294\). The phrase "because \(\mathbf{1}^T W_i=0\)" is the conservation step; the balance sentence immediately before it is also required.

Reversal is an identity: \(v'k'=-vk\) and \(v'h'=vh\). If \(q_i=q_j=q\), then \(vh=v(w\cdot q)(u-1)\log u\). The factor \((u-1)\log u\) vanishes at \(u=1\), has derivative \(0\) there, and second derivative \((u+1)/u^2>0\), so it is nonnegative for \(u>0\). With \(w\ge 0\) and \(q\in\Delta(X)\), the loop's adjusted heat is nonnegative and its divergence after the endpoints are identified is zero. Dropping it does not raise the transport cost.

\(H\) is \(A\) times the perspective of \(t\log t\) plus \(B\) times the swapped perspective. For \(A,B\ge 0\) it is convex and positively homogeneous of degree 1 on \((0,\infty)^2\), hence subadditive. The same inequality is `merge_rate_pairs`, from `FiniteFloor.log_sum_le` (`formal/lean/GTAO/FiniteFloorPairwise.lean:41`) applied twice, which is the weighted form of `edge_superadd` (`:76`). Merging rate pairs on one physical edge therefore cannot raise physical heat. A strict mpmath gap was \(1.38429\). The inequality still holds at \(A=0\). It is equality when every pair shares the rate ratio. Zero entries of \(w\) are multiplied, never inverted. The rate map divides by \(m_i\), \(m_j\), and \(b\), all positive on a used two-way edge.

Directions. The forward image has transport cost equal to heat before loops are dropped, and no greater after. The converse realization has physical heat equal to transport cost when each physical edge carries one atom, and no greater when several atoms are merged, because the atom potentials still telescope. The infima agree. One-way memory edges are outside \(u>0\). Positive flux at infinite affinity does not lower the infimum; zero flux adds nothing.

The master equation constrains the occupation. Heat and loss are linear in that occupation at fixed rates, so closed-class mixtures are inside the program and do not change the infimum. An irreducibility constraint is an extra restriction: the converse has to keep the labelled vertices and the chain on those vertices has to be checked. The step does not claim the restricted infimum is the same.

Cone. \(k=w_{\cdot y}\odot(uq_i-q_j)\) and \(h=(\mathbf{1}^T k)\log u\) are linear in the column, symbolically, with no sign hypothesis. If \(w'_y=\sum_r d_r w_{\cdot r}\) and \(d_r\ge 0\), an atom of weight \(v\) splits into atoms of weight \(v d_r\) at the same tilt with the same current and the same cost. Every \(w'\)-feasible point produces a \(w\)-feasible point of equal cost, so the \(w\)-infimum is no greater. Equal cones run both ways. Scaling a column by \(\lambda>0\) is absorbed into the weight: \((v/\lambda)h(\lambda w)=vh\). The argument uses a free rate on each reading. It is not a finite-refresh statement.

Different cones can share a value. The identity columns and the BSC(\(0.2\)) columns are distinct: the coefficient of \(e_0\) on the BSC rays requires a negative weight (\(a=-4b\)). Both admit the blind point \(q=\pi\), no arcs, cost \(0\), whenever the loss cap allows it.

In two nonnegative dimensions the cone is a sector and its extreme rays are the extreme slopes \(w_{1y}/w_{0y}\). Exactly,
\[
(1,1)=\tfrac45(1,\tfrac18)+\tfrac15(1,\tfrac92),\qquad
(1,3)=\tfrac{12}{35}(1,\tfrac18)+\tfrac{23}{35}(1,\tfrac92).
\]
The two-state fact that only extreme readings are needed is already in `SOLVE_full.md:4` and `:156`. The cone statement is the same redundancy for the transport value in every finite dimension, not the corridor conjecture at `theory/sensor-price-2026-12-05/NOTE.md:30` (R10, marked numerical there).

In higher dimension the same split says only extreme rays are needed. A different shortcut fails. For \(q=(1/2,3/10,1/5)\) and \(q'=(1/5,3/10,1/2)\), the sign of \(uq-q'\) only takes the patterns \((-,-,-)\), \((+,-,-)\), \((+,+,-)\), \((+,+,+)\). The current \((1,-1,1)\) is therefore not one reading at any tilt. It is the sum of a \(\{0,1\}\)-supported atom at tilt \(0.7\) and a \(\{2\}\)-supported atom at tilt \(3\).

Dual. Multiply \(k\cdot(\phi_i-\phi_j)\le h\) by \(v\ge 0\) and sum. Balance turns the left side into \(\sum_i m_i W_i\cdot\phi_i\). On a 12th-seed-style random chain the telescope residual was \(3.37\times 10^{-16}\). A feasible scaling gave bound \(0.001544\) against cost \(0.628183\). The gap is allowed: attainment is not claimed. A potential that depends on the posterior only does not use vertex labels, so it certifies every graph on those posteriors.

Named reductions, under singleton-revealing columns only. Each reading is supported on one hidden state, so a state-dependent rate is realized by putting it on that state's private reading, and resolved heat equals ordinary memory-edge heat. Exogenous full observation is FLUX-FLOOR (`theory/flux-floor-2026-12-04/NOTE.md:5`): irreducible finite world, one bath, local detailed balance, memory does not steer, infimum \(\min F\). This step identifies the transport value with that physical infimum. It does not re-prove FLUX-FLOOR. The cited statement assumes irreducibility; the step's sentence does not repeat it.

Steering, total EP, full support, and only after that same full-state reduction. On one steered full-observation chain, memory heat \(0.730889\), world medium heat \(-0.409010\), total EP \(0.321879\). The same total equals fixed-channel EP \(S_F=0.156535\) plus memory EP \(0.165344\). World medium heat need not be positive; the sum is the steady total EP. A one-way 3-cycle with reverse rates \(10^{-2},10^{-6},10^{-10}\) had forward flux staying near \(0.313\) and world heat \(4.247,\ 12.931,\ 21.572\). A two-state one-way edge cannot keep positive stationary flux; the step's hypothesis is the positive flux, and that case is infinite. NETWORK-FLOOR (`theory/network-floor-2026-12-05/NOTE.md:5–16`) is this minimization once designable rates may depend on the whole state. Singleton columns put the problem in that class. With a noisy sensor they do not: indistinguishable states share rates, and \(\Psi\) is only a lower bound (`NOTE.md:24`).

Binary class. `SOLVE_full.md:164–166` is exactly reading-resolved rates, one \(k_{y,st}\) for both hidden states, balance, and resolved heat \(\sum F\log(k/k_{\mathrm{rev}})\). That is this step's design class at \(|X|=2\). The interior at `:32–60` and `:98–145` (the convexity and non-attainment argument at `:64–97` sits between the two cites) evaluates the size-free infimum for a finite positive informative channel, positive flip rates, \(|\kappa|<1\), and finite distinct likelihood-ratio extremes. The endpoint block `:147–161` is not used in the equivalence. The closed form was recomputed independently:
\[
\Psi_{\rm cont}(0.2,0.35)=1.71490713525474018955976282089084795535,
\]
which matches the published truncation `1.71490713525`. This review did not re-prove corridor optimality. A feasible BSC design (loss \(0.280769\le 0.35\)) had resolved heat \(8.073729\), above that number. The solver's two-posterior tilt LP (`TARGET/code/check_limits.py`) returned optimum \(2.21915956\), equal to the realized physical heat, and above the same number. Both are consistent with an infimum, not a check that the infimum has been reached by those dictionaries.

Architecture. Free atoms assign an independent rate to each pair (edge, reading). A single local rate shared by two edges is a smaller set. Vertex merging identifies states a tied architecture still distinguishes. The warning is a constraint for later network steps. `STEP_09_physical_hierarchy.md` and `STEP_04_causal_network.md` are not in this snapshot; the boundary does not depend on opening them.

## Lean

`cd TARGET/lean_work_link && lake env lean GTAO/Universal/Transport.lean` and the same command on `GTAO/Universal/Certificates.lean` both exited 0. No unused-tactic warning. `diff -q` found `TARGET/lean/Transport.lean` identical to the lake copy, and the same for `Certificates.lean`. The current `atom_traffic` proof is the single tactic `field_simp` (`Transport.lean:31`).

`#print axioms` on every theorem in the two cited files returned only
`[propext, Classical.choice, Quot.sound]`.
No `sorryAx` and no extra axiom.

| Theorem | Lines | Covers in `STEP.md` |
|---------|-------|---------------------|
| `merge_rate_pairs` | `Transport.lean:9–26` | Line 17 only: merging positive rate pairs cannot raise \(H\). Not vertex merging on line 15, not the converse rate map, not equality of the infima. |
| `atom_traffic` | `Transport.lean:28–31` | Line 15, one real component of "the hidden-state current is exactly \(vk\)", assuming \(m_i,m_j\neq 0\). Not the heat split, not the potential, not stationarity. |
| `split_column` | `Transport.lean:35–40` | Line 19, one real factor of "\(k\) and \(h\) are linear in the column." No nonnegativity hypothesis. Not "the \(w\)-optimum is no greater," and not "equal cones give equality." |
| `cancel_potential` | `Certificates.lean:37–46` | Line 15, \(\sum_{i,k} j_{ik}(g_k-g_i)=0\) given scalar balance. The shape of the mass-potential step after balance is known. Not the derivation of that balance from \(\mathbf{1}^T W_i=0\). Not the dual inequality on line 21. |
| `path_chain` | `Transport.lean:44–60` | No line. |
| `tariff_converse` | `Certificates.lean:13–17` | No line. |
| `tariff_witnesses` | `Certificates.lean:22–24` | No line. |
| `no_constant_exchange` | `Certificates.lean:26–28` | No line. |
| `aggregate_price` | `Certificates.lean:31–35` | No line. |
| `tilt_square` | `Certificates.lean:50–52` | No line. |
| `tilt_variance` | `Certificates.lean:55–70` | No line. |

`Gap.lean`, `BlindConverse.lean`, and `TwoBitPrice.lean` are not cited by `STEP.md`. They were not reviewed. Their sources match the lake copies.

## Novelty

Searched the snapshot for the transport dictionary, reading-resolved atoms, and the column cone. No prior proof of this equivalence. Related, and not this theorem:

- FLUX-FLOOR and NETWORK-FLOOR, full observation, cited above.
- Sensor-note R9–R10, a continuum corridor program. Extreme-output optimality is marked numerical there.
- `SOLVE_full.md`, the binary evaluation of the same infimum on \(|X|=2\).

The unweighted log-sum inequality used inside `merge_rate_pairs` is already `formal/lean/GTAO/FiniteFloorPairwise.lean:41` and `:76`. The application to this reading-resolved heat is what the step uses.

## What this step does not do

It does not give a scalar price per bit, a currency conversion, a nesting or swarm theorem, or a bound that stays positive once the memory steers the world. The dual is only a sufficient certificate. The binary number is inherited from the reviewed interior, not re-solved here. Higher-dimensional fast-channel floors are an infinite explicit LP, not a number. `README.md:18` stays open: no positive memory-heat floor under steering, no proved lower bound above the full-read floor for every noisy sensor, and no derived currency above the cell.

## Checks

- `xreview_code/check_step01.py` — exit 0, `FAILS none`. Symbolic current, heat split, zero channel entry, reversal, loop sign, cone linearity, ray scaling, world-heat pairing. Twelve random nonreversible steered chains with a structural zero in \(w\): current, balance, heat-versus-adjusted, potential, rate recovery, and master residual all \(\le 4.4\times 10^{-16}\). One mpmath chain at 40 decimals: heat minus adjusted \(=0\), balance \(5.7\times 10^{-42}\). Subadditivity, including \(A=0\) and a strict gap. Blind point. Negative steered heat. EP split. One-way cycle. Resolved versus lumped. 2D ray arithmetic. 3D sign obstruction. Dual telescope and a loose certificate.
- `TARGET/code/check.py` — exit 0. `max transport residual=7.11e-15` on 84 steered designs. The rest of that script (binary wells, refresh, XOR, causal feedback, tariff LP) is not a claim of `STEP.md`.
- `TARGET/code/check_limits.py` — exit 0. Atomic LP optimum \(2.21915956\) equals realized physical heat.
- `TARGET/code/check_fixpass.py` — exit 0. Its continuous-sensor and menu numbers are not stated in `STEP.md`. No mismatch with the step.
- Lean typecheck and `#print axioms` — exit 0, standard axioms only.

`STEP.md` itself lists no shell command. The three scripts above are the code sitting in `TARGET/code/`.
