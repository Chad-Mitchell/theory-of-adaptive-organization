# Gate read: U-from-commitment (`PREREG.md`, CC-T1, P1–P6)

*Sunday 29 November 2026 (America/New_York). Non-author gate reader, in a separate session that did not write `PREREG.md`. The file was read at branch head `3251671` (`PREREG.md` SHA-256 `8bf7dbdb22def07890ac757974d55554678f220120fcc35ffbcc713095536cb6`, which matches `LOCK.txt`). `README.md` and `CORE.md` were read in full on `main` at `7eb0301`. Also read: `records/notes/rnd-2026-11-26-late/context/WALLS.md` (all of it), `records/notes/rnd-2026-11-26/stepback/SR_B.md` (§0, §3, §8.1–8.3, §11.4), `SELF_HORIZON.md:8-11`, `:73-75`, `theory/PHYSICS_CHAIN_2026-11-23.md` §6, `WORKLOG.md:229` and `records/notes/DECISION-LOG.md:145`, together with every line the prereg cites. Every step below was redone by hand, and the numerical checks were rerun in scratch outside the repo (single thread, `nice -n 19`). `PREREG.md` and `LOCK.txt` are not edited here.*

## Outcome: FAIL (stop before any run)

The outcome of CC-T1 is already fixed on paper, before any computation, so the test fails G2 (`process/PREREG_GATE.md:18`). There are two reasons, and each is enough by itself.

1. **CC-1 is false.** §2 below gives a no-restriction state space that meets U_every at every T with the disk's own constant π²/4. Its reversible group is not transitive on pure states, not even its full group G, let alone G₀. So R0 holds (`PREREG.md:15`), and the "only if" half that CC-T1 tests (`PREREG.md:61-63`) fails. The counterexample comes from this reader, so it needs its own independent read before it is scored. That is the reason this file stops the test rather than scoring it.
2. **The locked screen cannot produce a miss.** §3 below proves CC-1 for every body whose pure states fall into finitely many G₀-orbits. Every listed control body and every body on the F(r, s) grid (`PREREG.md:68-70`) is either of that kind or is settled by central symmetry (S6). So the outcome of every screened body is fixed by a theorem. The screen carries no test information, and a counterexample needs infinitely many orbits.

P1–P6 mostly hold. They are listed in §1 with the fixes they need.

## 1. P1–P6, item by item

| item | status | the step, and what was checked |
|---|---|---|
| **P1** (`:47`) | **correct** | The triangle inequality gives Σd_t ≥ d(x₀, y) = 1. Cauchy–Schwarz over at most T non-zero steps gives Σd_t² ≥ 1/T. Staying put is allowed, so J(Ω, T) is nonincreasing in T. The disk bound T·sin²(π/2T) ≤ π²/(4T) was rechecked, and so was its optimality (SR_B §8.3). The bound holds in every state space, because it uses only the fact that d is a metric. The Salamon–Berry 1983 and Nulton et al. 1985 DOIs resolve, and the credit is appropriate. |
| **P2** (`:48`) | **correct for polytopes; gap for non-polytopes; one claim falls outside the setting** | J ≥ d_min is right (SR_B:44: every non-zero step has d_t ≥ d_min, so Σd_t² ≥ d_min·Σd_t ≥ d_min). The constant (4/π²) is right (SR_B:133). *Gap:* "min over pure x₀ and g" is a minimum only when there are finitely many pure states. For a non-polytope with a finite group (`:48`, "non-polytopes whose symmetry group is finite"), the infimum over x₀ can be 0: take x₀ near the mirror of a reflection. The conclusion still holds, but per x₀. Fix one pure x₀ that G does not fix, and let d_min(x₀) = min over the finitely many g x₀ ≠ x₀. If G fixes x₀, its target is unreachable and J = ∞. *Outside the setting:* stabilizer theory with Pauli effects only is not NR (`:32`), and with restricted effects d can fail to be a metric. Either drop that sentence or mark it as outside §2. Calling "the octahedron with all effects" a "stabilizer bit" is loose; it is the octahedron GPT (ROUND10:35). |
| **P3** (`:49`) | **correct** | G(Ω) is closed and bounded, so it is a compact Lie group with finitely many components. In G₀ every element is exp(X) with X bounded in an Ad-invariant norm (maximal tori are conjugate, KNOWN). The speed is bounded uniformly over x₀ in the bounded set Ω. With T equal-time steps, x_t = exp(X/T)x_{t−1}, so J ≤ M²/T and J/J* ≤ M². The proof needs less than it states: it uses transitivity only to write y = g x₀ with g ∈ G₀. That remark is the lemma of §3. |
| **P4** (`:50`) | **correct** | d is the base-norm distance, so it is homogeneous along a segment. T equal steps of length 1/T give Σd_t² = 1/T, which is the P1 floor in every design. The SR_B:550 citation matches (the SR_B §11.4 table row). |
| **P5** (`:51-55`) | **conclusion holds for the readings listed; the reading is not complete, and four steps need fixes** | Checked: under M1, f*/f > 1/(1−δ) ⇔ J − J* > −ln(1−δ)/β. Under M2, it is the ratio cap. J*(2) = ½ is attained by the hexagon (v₀→v₁→v₂; v₂ is a perfectly distinguishable partner). The disk's J(2) = 1, so its regret is ½. For the 10-gon, sup_T [J − 1/T] = 0.382 (the limit, with J = 0.382 from T = 4 on). The rerun here matches SR_B:123-126. Fixes: **(a) target convention.** J* (`:37`) does not say whether it is J_some or J_every. The M1 numbers hold for the some-target rule. Under the every-target rule J*_every(2) is not shown to be ½ (the square, the segment and the octahedron all give 1), and the 10-gon bound fails at T = 2. Say "some-target" in P5, and mark the every-target M1 case as not shown yet. **(b) H-prior is read as an average.** The cap is P(ruin) ≤ ε, a chance constraint over T ~ p, not an expected cost. Read as a chance constraint, any ε > 0 admits a fine enough polygon under every prior, including unbounded ones, because the mass of the tail beyond the polygon's crossover goes to 0. So U is forced only at ε = 0 with full support, which is H-ambiguous again. Under the expectation reading, unbounded-support priors are HYP in SR_B (§11.4, "SR-b2 for unbounded support"). The "iff" in the Reading (`:55`) therefore overclaims for unbounded priors under that reading. **(c) M2 is one point on a dichotomy.** Write log fitness = −ψ(J), so that ruin is ψ(J) − ψ(J*) > b. A finite group, with J ≥ d_min > 0 while J* → 0, is excluded iff ψ(0+) = −∞, that is, iff the best design's fitness grows without bound as its cost goes to 0. M1 (ψ linear) does not exclude it, and M2 (ψ = ln) does. Other maps with ψ(0+) = −∞ also exclude every finite group, and some of them demand more than U. The switch is "fitness unbounded as cost → 0", not throughput as such. **(d) Feasibility.** Under M2 the cap admits only designs with sup_T J/J* ≤ 1/(1−δ). The disk's ratio is 2 at T = 2 and at most π²/4 overall, so the disk is admitted only for δ ≥ ½. For small δ the admitted set may be empty, and then "U is forced" says nothing. Lock δ above the threshold or state the threshold. **(e) Reserve reading.** At T = 1 the condition is J(Ω, 1) ≤ B₀ + c, not B₀. Also, J(Ω, 1) = 1 for every design that reaches a partner in one step. The conclusion stands. |
| **P6** (`:56`) | **correct; KNOWN in substance** | The wording of Masanes–Müller Requirement 4 was checked against arXiv:1004.1483v4. It is "(Symmetry). For every pair of pure states ψ₁, ψ₂ ∈ S there is a reversible transformation G mapping one onto the other". Continuity enters only as the optional strengthening à la Hardy ("if Requirement 4 is strengthened by imposing continuity of the reversible transformations, then CPT is ruled out", introduction and §II). The author's correction of the brief is right. CPT has finite groups, so it fails U (P2), and QT meets U (P3 with PU(N)). The composition is valid. Credit: MM already remark that continuity forces "infinitely-many pure states; this rules out CPT", and their Lemma 6 (transitive G and a connected manifold of pure states ⇒ G₀ transitive) is the closest published step. P6 adds only the ratio reading of that remark. |

**Is P5's three-way reading complete?** No. Besides (b) and (c) above, it misses these readings:
- **Committed rival (invasion).** Ruin means being outgrown by a resident design that is itself committed, not by the oracle best at each T. Under M2 with an ambiguous horizon, a disk invader ruins every finite-group resident, so finite groups are excluded with no J* and no feasibility threshold. Under M1, a fine polygon survives any rival with bounded b. The dichotomy is the same, and the reading does not need J*.
- **Per-tick (power) cap.** Ruin means one tick costs more than a budget p. A finite group with d_min > √p cannot move at all. An ambiguous p excludes every finite group, just as an ambiguous T does, so the input can land on scale ambiguity instead of horizon ambiguity.
- **The per-window chance constraint of CT25 (`THEORY.md:186`).** That line already names two kinds of ruin, and P5 uses only the Lundberg kind.

None of these readings forces U from the cap alone, so the W13 conclusion of P5 (`WALLS.md:81-84`, "the input moves") stands. With them added, the clean statement is this: **U is forced iff the cap must hold over an unbounded set of scales with no weighting (an ambiguous horizon, or ε = 0 with full support, or an ambiguous per-tick budget) and ψ(0+) = −∞.**

## 2. CC-1 is false: a counterexample

Take Ω = {(z₁, z₂) ∈ ℂ² ≅ ℝ⁴ : |z₁|⁴ + |z₂|⁴ ≤ 1}, the unit ball of N(z) = ‖(|z₁|, |z₂|)‖₄. Give it all effects (NR).

- **It is a design under §2.** N is a norm: it is homogeneous, and the triangle inequality holds because ℓ₄ is monotone on non-negative entries. So Ω is compact and convex with dimension 4. It is strictly convex: equality in N(z + w) = N(z) + N(w) forces equal moduli vectors (ℓ₄ is strictly convex) and equal phases, so z = w. Every boundary point is pure.
- **Distance and partners.** Ω is centrally symmetric, so its effects are (1 + φ)/2 with ‖φ‖* ≤ 1. Then d(x, y) = N(x − y)/2. By strict convexity, the only pure state at d = 1 from a pure x is −x. A rerun here (Nelder–Mead from 20 starts, for each of 30 random x) found the maximizer within 1.1e-7 of −x every time.
- **U_every holds.** The map u_θ(z₁, z₂) = (e^{iθ}z₁, e^{iθ}z₂) is linear and preserves N, and θ ↦ u_θ is a path in G₀ with u_π = −1. The path x_t = u_{πt/T} x₀ has d_t = N((e^{iπ/T} − 1)x_{t−1})/2 = sin(π/2T), so J = T·sin²(π/2T), the disk's value. With J* ≥ 1/T (P1), J_every/J* ≤ π²/4 at every T for every pure x₀ and its only target. Rerun at T = 1, 2, 3, 10, 100: J = T·sin²(π/2T) to 1e-6.
- **No transitivity.** Any g ∈ G(Ω) fixes the centroid 0, so it is linear. The boundary is the level set F = 1 of the polynomial F = (a₁² + b₁²)² + (a₂² + b₂²)², with ∇F ≠ 0 on it. A linear map preserves the rank of the second fundamental form. That rank is 1 at x = (1, 0), with eigenvalues of the tangential Hessian (0, 0, 4). It is 3 at y = (2^{−1/4}, 2^{−1/4}), with eigenvalues (2.83, 2.83, 8.49), checked symbolically. So no reversible transformation of any kind maps x to y. Hardy's Axiom 5 fails, and so does plain transitivity (MM Requirement 4). The pure states form a one-parameter family of G₀-orbits (tori, with circles at the ends).

So U_every does not imply Hardy's continuity, and it does not imply transitivity either. CC-1 misses. G5's miss branch (`PREREG.md:17`) applies: "a theory that commits safely under an unknown horizon yet is not continuous in Hardy's sense". This reader has not searched the literature for this body. The construction is elementary, and a short search found no GPT paper that uses it.

## 3. What U_every is: a lemma, and the theorem that fixes the screen

**Lemma (reduction).** For every design meeting §2: U_every holds iff every perfectly distinguishable pair of pure states lies in one G₀-orbit.
- (⇐) This is P3's argument used only for y ∈ G₀x₀. The bound is uniform over pairs.
- (⇒) Suppose d(x, y) = 1 and y ∉ G₀x. If y ∉ Gx, y is unreachable and J = ∞. Otherwise Gx is a finite union of disjoint compact G₀-orbits at least η > 0 apart. Any path leaves G₀x in one step of length at least η, so J ≥ η² and J/J* ≥ (4/π²)η²T → ∞.

This makes CC-T1 a question of convex geometry with no cost content. It also makes the second clause of step 3 (`:72`, "within-orbit targets are reached by G₀ paths of bounded length") automatic.

**Theorem (finitely many orbits).** If the pure states of Ω form finitely many G₀-orbits O₁, …, O_m, then U_every ⇒ m = 1 (G₀ is transitive), so CC-1 holds for Ω.

*Proof.*
- If dim Ω = 1, the two endpoints are distinguishable, and G₀ is trivial.
- If dim Ω = n ≥ 2, let A_i = {f ∈ S^{n−1} : max_{O_i} f = max_Ω f}. Each A_i is closed. Each is non-empty, because every pure state has a supporting functional. Together they cover the connected sphere S^{n−1}. So for m ≥ 2, some f lies in A_i ∩ A_j with i ≠ j.
- The effect e = (f − min f)/(max f − min f) equals 1 at a point of O_i and at a point of O_j, and equals 0 at some pure y ∈ O_k. One of the two pairs crosses orbits, and the Lemma then gives a miss of U_every. ∎

This settles every body in the locked screen without sampling:
- S1–S3 have one orbit and meet U.
- S4, S5, S7, and every F(r, s) with two or more pure orbits, fail U_every.
- S6 (the capsule) has infinitely many orbits, but it is centrally symmetric with partner −x on the opposite cap. That is a different G₀-orbit, so S6 fails U_every.

So the grid of `:70` cannot hold a counterexample. Also, a stated two-orbit structure does not hold at every grid point. For example, at r = 1 and s ≥ 1 the circles C₁ and C₂ are not extreme, so the body has one orbit.

## 4. CC-T1 design (G1–G5) and the screen

- **G1 (bars).** The hit and miss bars are unambiguous, binary, and settled by a proof read. They were locked before computation, since no script exists on the branch. "Neither" has no stopping rule (when the attempt ends), which is minor. **Pass as written.**
- **G2 (not an identity).** **Stop.** A short proof decides the statement (§2), which is the case `process/FAILURES.md:434` says to try first. The screen's outcome is fixed by §3.
- **G3 (rival).** R0 is named and binary (`:15`). §2 says R0 holds. **Pass as written.**
- **G4 and G5.** Reach and next step are stated. G5's miss branch now applies. **Pass as written.**
- **The screen's refutation rule** (`:71`) is sound in exact arithmetic: a cross-orbit pair in a minimizing face is a real distinguishable pair, and the Lemma above confirms it. But "exact support-function evaluation on 720 points per circle orbit" is sampling, not exact evaluation. Near a tie between two orbits' support values it can report a false refutation, which would hide a candidate. Closed forms exist (h_{C₁}(f) = |f₁₂|, h_{rC₂}(f) = r|f₃₄|, h_{sT}(f) = s(|f₁₂| + |f₃₄|)). "Sampling alone can't produce a miss" (`:72`) is sound. Sampling can, however, produce a false "fails U". This is moot given §3.
- **Order.** In `:89-94`, the gate read comes before PROOF.md, PROOF.md before the screen output, and the toy hashes before the screen. The order holds as written.
- **Budget.** Under 0.05 CPU-hours, single thread, nice 19 (`:76`). Adequate.
- **Physics-chain order.** `PHYSICS_CHAIN_2026-11-23.md` §6 item 4 says each rung starts only after the one before it has a logged outcome, and its item 5 records that rung 2 has none. The prereg does not say where this rung sits. Add one line to `DEVIATIONS.md`.

## 5. Literature and citations

- **DOIs.** All 14 DOIs in `PREREG.md` resolve on Crossref with matching titles, authors and years (checked 29 Nov 2026). The arXiv records 0911.0695, quant-ph/0101012 and 1004.1483 resolve with matching titles.
- **Hardy's Axiom 5.** The quotation is exact (arXiv quant-ph/0101012), and so is "dropping 'continuous' leaves classical probability theory".
- **Wrong line cited.** The group rule of `theory/qm-selection-2026-11-26/PREREG.md` is at `:24` (row P4), not `:27`, which is row P7, the Jordan class (`PREREG.md:32`).
- **Prior art to credit.**
  - P2: a polytope has a finite reversible group, which is incompatible with continuity. This is standard (Hardy 2001; Gross et al. 2010's polytope picture; MM 2011 introduction).
  - P6: this is MM's remark plus their Lemma 6.
  - Context for §3: Galley and Masanes 2021, *How dynamics constrains probabilities in general probabilistic theories*, Quantum 5:457, doi 10.22331/q-2021-05-21-457 (a dynamical structure is the pure states with the group action).
  - What is new here is the ratio framing (SR_B; the anytime template, `:85`) and the reduction Lemma of §3. The reduction is elementary, and no published form was found in a short search.

## 6. Repository rules (checked at `3251671`)

- **Files changed.** The diff against `main` touches only the three new files in this folder.
- **Protected text.** `CORE.md:7` and `README.md:7` are unchanged, and no cited CORE line moved. README is untouched (153 lines), and so are `THEORY.md` and `process/FAILURES.md`.
- **Lock.** The `LOCK.txt` hash equals `sha256sum PREREG.md`.
- **Banned words.** None appear in the folder.
- **Tools.** `tools/gate.py` PASS (0 FAIL). `tools/verify_locks.py` PASS. `tools/check_consistency.py` PASS (0 FAIL). `tools/banned_words.py` PASS (0 FAIL). Run before this file was added.

## 7. Required fixes (the author's to make; any change to `PREREG.md` means a new lock, and a new prediction goes in a new folder, `process/PREREG_GATE.md:25`)

1. Do not run CC-T1. Log the stop in `DEVIATIONS.md`, and record that CC-1 is decided on paper by §2, pending an independent read of §2 by someone other than this reader. If the read passes, score CC-1 as a paper miss (R0 holds) with a ledger line. Do not score it as a TEST result.
2. Record the reduction Lemma and the finite-orbit Theorem of §3 as PAPER items, after their own independent read. If any screen is kept, it must use bodies with infinitely many pure G₀-orbits, closed-form support functions and a stated tie tolerance.
3. P2: use a per-x₀ d_min for non-polytopes, and drop the restricted-effect stabilizer sentence or mark it as outside §2.
4. Fix J*'s target convention (`:37`). State that P5's M1 bound is for the some-target rule, and mark the every-target case as not shown yet.
5. P5:
   - Read H-prior as a chance constraint.
   - Cite SR_B §11.4 (unbounded support is HYP) under the expectation reading, and narrow the "iff" of `:55`.
   - Replace "throughput type (M2)" with the condition ψ(0+) = −∞.
   - State the M2 feasibility threshold (δ ≥ ½ for the disk).
   - Correct the reserve condition to J(Ω, 1) ≤ B₀ + c.
   - Either list the committed-rival, per-tick and CT25 readings or drop "among the three readings" as if it were complete.
6. Change the citation `qm-selection PREREG.md:27` to `:24`.
7. Add the prior-art credits of §5, and the physics-chain deviation line of §4.
8. A next test, if one is wanted, goes in a new folder. One open question this read leaves is "U_every plus finitely many pure orbits plus composition (local tomography) ⇒ which theories?". Another is whether the §2 body survives composition rules (MM Requirements 1–3). Neither is locked here.
