*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 01 posterior transport

Hostile referee review of `TARGET/STEP.md` (finite-atomic fast-channel memory-heat transport).
Repo copy: fresh main `c8bc60e`. No `TARGET/code/` and no shell commands in the step. Identities were re-derived in `xreview_code/` (sympy, mpmath at 40–80 decimals, numpy). Lean typechecked with `lake env lean` from `TARGET/lean_work_link`.

Status: complete

## Rating

The equivalence is correct. For a finite world, finite actions, and a finite stochastic kernel, the infimum of stationary **reading-resolved** memory heat over finite memories with positive occupation equals the infimum of the stated finite-atomic transport problem. Both directions check: every physical edge maps to an atom whose adjusted cost sums to the true heat, and every positive-mass transport point maps back to a chain whose heat is at most that cost. The cone reduction, the weak dual, and the named reductions to FLUX-FLOOR (proved-in-model), NETWORK-FLOOR (proved-in-model), and the reviewed binary fast-channel problem are also correct, on the scopes written below.

This is a variational characterization, an infinite linear program over an explicit dictionary. It is not a closed form, not an algorithm, and not a positive universal price per bit. Under steering the value can be negative. It does not close the "Not shown" list in `README.md:18`.

Nothing in the step was found false. No claim is left with an unclosed proof gap.

## Claim table

| ID | Lines | Claim | Rating |
|----|-------|-------|--------|
| C1 | 3 | Size-free infimum of stationary reading-resolved memory heat equals this finite-atomic transport problem, for any finite world, finite actions, and any finite stochastic \(w\). | CORRECT |
| C2 | 3 | Arbitrary action-dependent \(L^a\), including nonreversible worlds; no minimax interchange and no continuum ladder; infinite dictionary, not a closed form or a terminating algorithm. | CORRECT |
| C3 | 5–13 | Data of the program: \(W_i=q_i L^{a_i}\), loss, \(k\), \(h\), balance, empty value \(+\infty\), finite support, no massless transit vertices, total-EP addendum. | CORRECT |
| C4 | 15 | \(v=m_j b\), \(u=m_i c/(m_j b)\); hidden current \(vk\); true heat \(vh+v(\mathbf{1}^T k)\log(m_j/m_i)\); that potential sums to 0 because \(\mathbf{1}^T W_i=0\); joint stationarity is the vector balance. | CORRECT |
| C5 | 15 | Merge equal \((q,a)\). An internal loop has zero divergence and adjusted heat \(v(w_y\cdot q)(u-1)\log u\ge 0\), so it may be dropped. Reversing (\(u\mapsto 1/u\), \(v\mapsto uv\)) does not raise cost. | CORRECT |
| C6 | 17 | Converse rates \(c=vu/m_i\), \(b=v/m_j\). Balance and loss survive. \(H\) is a sum of perspectives of \(t\log t\), positively homogeneous, hence subadditive, so merging rates cannot raise cost. The two infima agree. No division by \(w\). | CORRECT |
| C7 | 17 | Domain is stationary distributions, closed-class mixtures allowed. An imposed irreducibility constraint needs the labelled support and a connectivity check. | CORRECT |
| C8 | 19 | The optimum depends on \(w\) only through the cone of its columns. A columnwise nonnegative combination cannot raise the \(w\)-optimum; equal cones give equal values. \(k\) and \(h\) are linear in the column. | CORRECT |
| C9 | 19 | Freely adjustable rates, not a sensor-refresh theorem. Different cones need not separate one task. In two hidden dimensions the extreme rays are the extreme likelihood ratios. In higher dimension an atom moves the whole vector, so independent coordinate-pair decompositions need not be one reading. | CORRECT |
| C10 | 21 | If \(k\cdot(\phi_i-\phi_j)\le h\) on allowed atoms, then \(\sum_i m_i W_i\cdot\phi_i\) is a lower bound. A posterior-only potential certifies every graph. Attainment is not claimed. | CORRECT |
| C11 | 23 | Singleton-revealing columns give full-state rates, hence the exogenous problem equals FLUX-FLOOR, and steering total EP in the full-support class reduces to NETWORK-FLOOR. The binary fast-channel design class is that of `SOLVE_p_astra.md`; its reviewed interior evaluates this infimum. The equivalence does not need the unreviewed endpoint extensions. | CORRECT |
| C12 | 23 | A rate shared across edges is a tie and must not be erased by free atoms or by vertex merging. | CORRECT |

## What the object is

The fast-channel convention cited at `theory/sensor-price-2026-12-05/NOTE.md:13–17` is one memory bath and rates that depend on the memory state and the reading \(y\). The step's heat is the reading-resolved one: for forward rate \(c\) and backward rate \(b\) at a fixed reading,

\[
H=(Ac-Bb)\log(c/b),\qquad A=\sum_x p_{xi}w_{xy},\quad B=\sum_x p_{xj}w_{xy}.
\]

That is the sum over readings of net reading-current times \(\log(c/b)\). It is the heat Mission 9 charges. It is not the Schnakenberg heat of the sensor-eliminated generator. On 12 random nonreversible steered chains with a structural zero in \(w\), resolved heat exceeded lumped-rate heat by between \(0.133\) and \(1.93\). Substituting the lumped rates would be a different, smaller functional. The step does not do that.

Singleton columns are the exception: each reading picks out one hidden state, resolved heat equals ordinary joint-chain memory heat, and the numerical copy agreed to \(0\).

## Per-claim notes

### C1–C3. Program and scope

The design class is exactly the class the proof maps: finite continuous-time memories, reading-gated pairwise rates, positive stationary mass on every used state, loss \(\sum_i m_i q_i\cdot\ell(\cdot,a_i)\le D\), one memory bath, fast kernel \(w\). One-way memory edges are outside the open parameter \(u>0\). A one-way edge with positive net current has infinite affinity, so it does not lower the infimum; a zero-current one-way edge contributes nothing.

The program is linear in the arc weights once each atom \((q,a,q',a',y,u)\) is chosen, and the dictionary of atoms is infinite. "Linear transport" is that measure LP. It is not linear in the tilt \(u\) jointly, and the step says so in the same sentence (`STEP.md:3`, and the measure form at `STEP.md:12`).

Empty feasible set \(=+\infty\) is the right extended value: an uninformative sensor and a loss below the blind loss is a case with no finite design.

Massless transit vertices are excluded from the finite program because the rate map divides by \(m_i\). Finite memories that are merely transient have zero stationary current and can be deleted. A node with zero mass and nonzero current is a limit of fast low-mass states, already inside the infimum, not a finite physical state. The step draws that line explicitly. Finite convex combination preserves positive mass on used endpoints and preserves the linear balance and the loss inequality.

Checked on the telegraph: the blind point \(q=\pi\), no arcs, has cost \(0\) and \(W=\pi L=0\), for every \(w\).

### C4. Forward map

Row-generator convention: \(W_i=q_i L^{a_i}\) and \(\mathbf{1}^T W_i=0\). With \(v=m_j b\) and \(u=m_i c/(m_j b)\),

\[
J_x=w_{xy}(m_i q_{ix}c-m_j q_{jx}b)=v\,k_x,
\]
\[
\sum_x J_x\log(c/b)=vh+v(\mathbf{1}^T k)\log(m_j/m_i).
\]

Both identities are symbolic zeros (sympy, vector form, including a zero channel entry). The potential is a divergence of the scalar memory current. Vector balance plus \(\mathbf{1}^T W_i=0\) removes that divergence, so the potentials sum to zero and \(\sum vh\) equals resolved heat. The phrase "because \(\mathbf{1}^T W_i=0\)" is the conservation step; the balance hypothesis is also used. A scalar flow balanced against a \(W\) that does not sum to zero leaves a nonzero potential (control value \(\log(0.8/0.2)\approx 1.386\)).

Joint stationarity is the master equation. Outflow minus inflow of the memory jumps equals \(m_i W_i\), which cancels the world drift. On 12 random seeds (3 hidden states, 3 memory states, 2 actions, nonreversible \(L^a\), a zero in \(w\)): master residual \(3\cdot 10^{-16}\), \(|J-vk|\le 6\cdot 10^{-17}\), per-edge heat split \(\le 2\cdot 10^{-16}\), balance \(\le 3\cdot 10^{-16}\), \(|\mathrm{potential}|\le 9\cdot 10^{-17}\). An exact mpmath chain (40 decimals, steered, two readings) gave \(|\mathrm{heat}-\mathrm{adjusted}|=0\) and balance \(10^{-41}\).

### C5. Merge, discard, reverse

If \(q_i=q_j=q\), then \(vh=v(w\cdot q)(u-1)\log u\). The factor \((u-1)\log u\) has second derivative \((u+1)/u^2>0\) and vanishes at \(u=1\), so it is nonnegative for \(u>0\). After the endpoints are identified, the loop contributes \(+vk-vk=0\) to the balance. Dropping it does not raise the transport cost and does not change the loss.

Reversal was an identity, not only an inequality: \(v'k'=-vk\) and \(v'h'=vh\) symbolically.

The adjusted cost is the right one to drop. The true heat of one loop can be negative. On a blind three-state memory (rates independent of \(x\), so every posterior equals \(\pi\)) the direct edge had \(u=1.364\), adjusted heat \(0.059\), true heat \(0.307\). Two other edges had true heat \(0\) and nonzero potentials. The three potentials summed to \(0\) and total adjusted heat equalled total heat (\(10^{-16}\)). Dropping the loops is legal for the transport infimum; it is not the same act as deleting a negative-heat edge from the physical chain.

### C6. Converse and equality of infima

The rate map \(c=vu/m_i\), \(b=v/m_j\) inverts the forward map on each atom (recovery error \(2\cdot 10^{-16}\) on the seed-0 chain). Currents match by the same symbolic identity, so a feasible balance is the master equation of \(p_{xi}=m_i q_{ix}\). Loss is the same linear functional of \(p\).

\(H(c,b)=A\,c\log(c/b)+B\,b\log(b/c)\) is \(A\) times the perspective of \(t\log t\) plus \(B\) times the swapped perspective. For \(A,B\ge 0\) it is convex and positively homogeneous of degree 1 on \((0,\infty)^2\), hence subadditive. Merging rate pairs on the same physical edge therefore cannot raise physical heat. A strict mpmath gap was \(0.0072\). The inequality still holds at \(A=0\) or \(B=0\). Zero entries of \(w\) are multiplied, never inverted.

Directions: the forward image has transport cost equal to heat before loops are dropped, and no greater after. The converse realization has physical heat equal to transport cost when each physical edge carries one atom, and no greater when several atoms are merged by subadditivity (the potentials still telescope globally). The infima agree.

Lean's `merge_rate_pairs` is this subadditivity. It is the weighted form of `FiniteFloor.edge_superadd` (`formal/lean/GTAO/FiniteFloorPairwise.lean:76`), itself the sum of two copies of `log_sum_le` (`:41`). The application to this heat is what the step uses; the lemma typechecks.

### C7. Mixtures and irreducibility

The master equation constrains the occupation measure. A convex combination of stationary occupations of a reducible chain is stationary, and heat and loss are linear in that measure, so closed-class mixtures are inside the program. They do not change the infimum relative to ergodic occupations. The step does not claim that every irreducible constraint has the same infimum: extra connecting edges can cost heat, and merging labelled vertices can destroy a prescribed graph. Both warnings are right. The checked chains were irreducible; the mixture statement is the linearity just cited.

### C8–C9. Cone

\(k=w_{\cdot y}\odot(uq_i-q_j)\) and \(h=(\mathbf{1}^T k)\log u\) are linear in the column. If \(w'=\sum_r d_r w^r\) with \(d_r\ge 0\), the atom of weight \(v\) splits into atoms of weight \(v d_r\) at the same tilt with the same current and the same cost. So every \(w'\)-feasible point produces a \(w\)-feasible point of equal cost, and the \(w\)-infimum is no greater. Equal cones run both ways. Scaling a column by \(\lambda>0\) is reabsorbed into the weight; the optimum depends on the rays. A 3-column split in \(\mathbb{R}^3\) matched to \(10^{-16}\). Nonnegativity is not used in the linearity identity (as the Lean comment says); it is used to keep the split weights nonnegative.

The argument uses free per-reading rates. It is not a statement about a sensor with finite refresh.

Different cones can share a value. The identity cone and the BSC(\(0.2\)) cone are distinct (the coefficient of \(e_0\) on the BSC rays is \((4/3,-1/3)\)), but both admit the blind point of cost \(0\).

In two nonnegative dimensions the cone is a sector and its extreme rays are the extreme slopes \(w_{1y}/w_{0y}\). Four test columns with likelihood ratios \(4.5,1,0.125,3\) were nonnegative combinations of the two extreme ones.

In higher dimension the same cone statement still says that only extreme rays are needed, via the split above. What fails is a different shortcut: decomposing coordinate pairs independently. For \(q=(1/2,3/10,1/5)\) and \(q'=(1/5,3/10,1/2)\) the sign of \(uq-q'\) only takes the patterns \((-,-,-)\), \((+,-,-)\), \((+,+,-)\), \((+,+,+)\). The current \((1,-1,1)\) is therefore not one reading at any tilt. It is the sum of a \(\{0,1\}\)-supported atom at tilt \(0.7\) and a \(\{2\}\)-supported atom at tilt \(3\). Those are two readings, not a coordinatewise rewriting of one column. Same-tilt splits remain linear images of one column.

### C10. Weak dual

Multiply \(k\cdot(\phi_i-\phi_j)\le h\) by \(v\ge 0\) and sum. The left side is \(\sum_i\phi_i\cdot(m_i W_i)\) by the balance. On the seed-0 flow a random potential telescoped to \(2\cdot 10^{-16}\); after scaling into the dual cone the bound was \(0.014\) against cost \(1.313\). A posterior-only rule \(\phi_i=\psi(q_i)\) does not depend on vertex labels, so any graph whose atoms are pairs of posteriors is certified. No dual attainment is claimed, and none was tested. A loose potential is not a duality gap.

### C11. Named reductions

Singleton-revealing columns: each reading is supported on one hidden state, so the effective rate \(R(x)=\sum_y w(y|x)\,c(y)\) can match any state-dependent rate by putting that rate on the private reading. The sensor tie is then vacuous.

Exogenous case. The feasible full-read memories are those of FLUX-FLOOR (`theory/flux-floor-2026-12-04/NOTE.md:5`): one bath, local detailed balance, memory does not steer, infimum of memory heat equals \(\min F\) with \(F(q)=\sum_{x\neq y}\pi_x L_{xy}\mathrm{KL}(q_x\|q_y)\). The new equivalence identifies the transport value with that infimum. Numerical support, not a re-proof of FLUX-FLOOR: on the symmetric telegraph copy, resolved heat equalled Schnakenberg heat and the transport cost (at \(\Lambda=10\), both \(1.59409737\)); heat stayed above \(F\) of the induced channel. On 20 random full-read exogenous worlds, \(\min(\mathrm{heat}-F)=0.054\). A fast equilibrating copy at fixed target error \(0.2\) had gaps \(0.201, 0.089, 0.021, 0.0045, 0.00112\) as the speed went \(5\to 2000\), against \(\Phi=(1-2\varepsilon)\log((1-\varepsilon)/\varepsilon)=0.831777\). A one-sided copy with only the forward rate sent to infinity drives the error to \(0\); its absolute excess need not fall. That schedule is not the FLUX-FLOOR attainment.

Steering, total EP, full support, and only after the same full-state-rate reduction. Stationary total entropy production equals memory bath heat plus world bath heat. The world term

\[
\sum_{i,x\neq x'}m_i q_{ix}L^a_{xx'}\log\frac{L^a_{xx'}}{L^a_{x'x}}
\]

equals the pairwise medium heat \(\sum_{x<x'}(p_x L_{xx'}-p_{x'}L_{x'x})\log(L_{xx'}/L_{x'x})\) whenever both rates are positive (sympy, and a numerical difference of \(0\)). A unidirectional cycle with positive flux makes the logarithm infinite. Memory heat does not use that ratio: the nonreversible steered trials above kept a finite memory identity.

On one steered full-observation chain: memory heat \(-0.087615\), world heat \(0.191409\), total \(0.103794\), fixed-channel EP \(S_F=0.041138\), memory EP \(0.062656\ge 0\), and total \(=S_F+\) memory EP. Negative memory heat under feedback is the known boundary (`CORE.md:80`). NETWORK-FLOOR (`theory/network-floor-2026-12-05/NOTE.md:5–16`) is the minimization of total EP once designable rates may depend on the whole state and support is full. Singleton columns put the problem in that class, so the minimization reduces to that program.

The other reading is false and is not the one the sentence supports. The "hence" is attached to "singleton-revealing columns permit full-state rates." Dropping that hypothesis would contradict the sensor caveat at `theory/network-floor-2026-12-05/NOTE.md:24`: with a noisy sensor, indistinguishable states share rates, and \(\Psi\) is only a lower bound. Do not cite C11 as a noisy-sensor theorem.

Binary fast channel. Both maps of this step, restricted to \(|X|=2\) and a fast kernel, run over finite stationary memories with reading-resolved rates. That is the design class of `mission9/SOLVE_p_astra.md`. The path `../SOLVE_p_astra.md` does not resolve inside this main snapshot; the text is the mission-9 solve. Its reviewed interior (finite likelihood-ratio extremes, \(|\kappa|<1\), positive occupation; `mission9/RATING.md` items 1–4, covering the solve through the ladder at its lines 125–145) therefore evaluates this infimum on that domain. The unreviewed block (zero cells, uninformative channel, \(|\kappa|=1\); solve lines 149–161) is not required for the abstract equivalence. This review did not recompute the binary number \(1.71490713525\).

### C12. Architecture boundary

Free atoms assign an independent rate to each triple (edge, reading). A single local rate shared by two edges, or a rate tied to a hidden neighbor, is a smaller set. Vertex merging identifies states that a tied architecture still distinguishes. The warning is a constraint for later network steps, not a claim that the unconstrained theorem already prices those ties.

## Lean

`TARGET/lean/Transport.lean` and `TARGET/lean/Certificates.lean` both typecheck under

`cd TARGET/lean_work_link && lake env lean <file>`

including when the files are the `TARGET/lean/` copies. `atom_traffic` is closed by `field_simp`; the following `ring` is never executed (linter warning). The lake copy of `Transport.lean` differs only by deletion of that unused tactic.

What is formalized:

- `merge_rate_pairs`: the rate-merge inequality of C6, from the repo log-sum lemma.
- `atom_traffic`: the scalar current identity of C4.
- `split_column`: linearity of the column split, without nonnegativity.
- `cancel_potential` in `Certificates.lean`: a scalar divergence cancellation. It is the shape of the potential step, not the vector balance against \(L^a\).
- `tariff_converse`, `tariff_witnesses`, `no_constant_exchange`: the two-bit minute/dollar obstruction from `TARGET/ASTRA_FRAMING.md`, not a claim of `STEP.md`. The arithmetic is correct and is not this transport theorem.
- `aggregate_price`, `tilt_square`, `tilt_variance`: not used by `STEP.md`. They typecheck under the hypotheses written on them.
- `path_chain`: the KL chain rule on a positive finite kernel. It typechecks. It is not an ingredient of the transport proof.

Not formalized, and not claimed as formalized (`Certificates.lean` says the interpolation, realizability, and information chain rule are not Lean theorems here): the master-equation equivalence, reversal, loop deletion, equality of the two infima, the cone comparison of optima, and the dual bound. Those were checked in algebra and numerics above. `GTAO/Universal/Gap.lean` is in the lake tree and is not part of `TARGET/lean/` or of `STEP.md`; it was not reviewed.

## Novelty

Searched the snapshot for the transport dictionary, reading-resolved atoms, and the column cone. No prior proof of this equivalence. Related, and not the same theorem:

- FLUX-FLOOR and NETWORK-FLOOR, full observation, cited above.
- Sensor-note R9–R10 (`theory/sensor-price-2026-12-05/NOTE.md:29–30`): a continuum corridor program. "Only the extreme outputs are used" is marked numerical there. C8–C9 is an exact redundancy result for the transport value, not that corridor claim.
- Mission 9: the binary evaluation of the same infimum, already reviewed, not a higher-dimensional closed form.

## What this step does not do

It does not give a scalar price per bit, a currency conversion, a nesting or swarm theorem, or a bound that stays positive once the memory steers the world. The dual is only a sufficient certificate. The binary closed form is inherited from the reviewed Mission 9 interior, not re-solved here. Higher-dimensional fast-channel floors are now an infinite explicit LP, not a number.

## Checks

- `xreview_code/check_transport.py` — exit 0. Symbolic edge, reversal, subadditivity, 12-seed round trip, mpmath chain, copy, 20 full-read worlds.
- `xreview_code/check_followup.py` — exit 0. Missing 3D sign pattern, fast attainment, equal-posterior loop, steered EP accounting.
- Lean typecheck — exit 0, unused-tactic warning on `atom_traffic` only.
