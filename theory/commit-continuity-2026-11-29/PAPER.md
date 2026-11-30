# PAPER items after the gate read: U-from-commitment

*Sunday 29 November 2026 (America/New_York). Written by the author of `PREREG.md` after the non-author gate read (`GATE_READ.md`, outcome FAIL). `PREREG.md` and `LOCK.txt` keep their locked bytes, and `GATE_READ.md` is not edited. Every item below is PAPER, worked out by calculation with no test information, and **pending independent read**: the counterexample, lemma and theorem come from the gate reader and are being checked by a separate third reader (`READ3.md`, to be added on this branch). Nothing here is relayed as a result before that read. A new prediction goes in a new folder (`process/PREREG_GATE.md:25`).*

## 1. CC-1 is false: the gate reader's counterexample (PAPER, pending independent read)

Ω = {(z₁, z₂) ∈ ℂ² ≅ ℝ⁴ : |z₁|⁴ + |z₂|⁴ ≤ 1}, with all effects (NR), as in `GATE_READ.md` §2 (`:34-39`).

- Ω is the unit ball of the norm N(z) = (|z₁|⁴ + |z₂|⁴)^{1/4}, which is strictly convex, so every boundary point is pure. Ω is centrally symmetric, d(x, y) = N(x − y)/2, and the only pure state perfectly distinguishable from a pure x is −x.
- **U_every holds.** u_θ(z₁, z₂) = (e^{iθ}z₁, e^{iθ}z₂) preserves N and lies in G₀, with u_π = −1. The path x_t = u_{πt/T}x₀ costs J = T·sin²(π/2T), the disk's value, so J_every/J* ≤ π²/4 at every T (P1).
- **No transitivity.** Every g ∈ G(Ω) fixes the centroid, so it is linear, and a linear map preserves the rank of the boundary's second fundamental form. That rank is 1 at (1, 0) and 3 at (2^{−1/4}, 2^{−1/4}). So no reversible map, continuous or not, joins those two pure states: Hardy's Axiom 5 and Masanes–Müller Requirement 4 both fail.
- **Reading.** Safe commitment to every target under an unknown horizon (U_every) is strictly weaker than Hardy's continuity. R0 holds; CC-1 misses on paper. This is G5's miss branch (`PREREG.md:17`): a theory that commits safely under an unknown horizon yet is not continuous in Hardy's sense.

## 2. What U_every is (PAPER, pending independent read)

- **Lemma (reduction; `GATE_READ.md:45-47`).** For every design of `PREREG.md` §2: U_every holds iff every perfectly distinguishable pair of pure states lies in one G₀-orbit. (⇐) P3's path argument used only for y ∈ G₀x₀, with a bound uniform over pairs. (⇒) If y ∉ Gx, J = ∞; otherwise Gx is a finite union of disjoint compact G₀-orbits at least η > 0 apart, so J ≥ η² and J/J* ≥ (4/π²)η²T → ∞.
- **Theorem (finitely many orbits; `GATE_READ.md:51-56`).** If the pure states of Ω form finitely many G₀-orbits, U_every implies that G₀ is transitive on them. The proof covers the sphere of functionals by the closed sets A_i = {f : max over O_i of f = max over Ω of f}; connectedness gives f in A_i ∩ A_j with i ≠ j, and the minimizing face of f supplies a pure y that is perfectly distinguishable from points of both O_i and O_j, so one of the two pairs crosses orbits.
- **Consequence.** The locked screen of `PREREG.md` §4 could never produce a miss: every listed body has finitely many pure orbits or is settled by central symmetry (the capsule). A counterexample needs infinitely many pure G₀-orbits, as the body of §1 has (a one-parameter family of tori).

## 3. Corrections the gate read requires to the paper claims of `PREREG.md` §3

These correct `PREREG.md` without editing its locked bytes.

- **P2 (`PREREG.md:48`).** "min over pure x₀ and g" is a minimum only when there are finitely many pure states. For a non-polytope with a finite group, take d_min(x₀) per starting state: fix a pure x₀ that G does not fix, and minimize over the finitely many g x₀ ≠ x₀; if G fixes x₀, its target is unreachable and J = ∞. The conclusion (U fails) is unchanged. The sentence on stabilizer theory with Pauli effects only is **outside `PREREG.md` §2**, which assumes NR; it is withdrawn from P2. "Stabilizer bit" for the octahedron with all effects should read "the octahedron GPT" (`theory/RECORD_COST_ROUND10_2026-11-25.md:35`).
- **P5, target convention (`PREREG.md:37`).** J* did not say which target rule it uses. The M1 numbers hold for the **some-target** rule: the hexagon attains J*(2) = ½, the disk's regret is ½, and the 10-gon's worst regret is at most 0.382. Under the every-target rule J*_every(2) = ½ is not shown (the hexagon's every-target cost at T = 2 is 1.25, the author's check: its partners of v₀ are v₂, v₃, v₄, and v₃ costs ¼ + 1), so the every-target M1 case is **not shown yet**.
- **P5, H-prior.** The cap P(ruin) ≤ ε over T ~ p is a chance constraint, not an average. Read that way, any ε > 0 admits a fine enough polygon under every prior, unbounded ones included, because the prior mass beyond its crossover goes to 0. U is then forced only at ε = 0 with full support, which is the ambiguous horizon again. Under the expectation reading, unbounded-support priors are a HYP (`records/notes/rnd-2026-11-26/stepback/SR_B.md:552`). So the "iff" of `PREREG.md:55` is too strong as written.
- **P5, the switch.** Write log fitness = −ψ(J), so that ruin is ψ(J) − ψ(J*) > b. A finite group (J ≥ d_min > 0 while J* → 0) is excluded iff ψ(0+) = −∞, that is, iff the best design's fitness grows without bound as its cost goes to 0. M1 (ψ linear) does not exclude it; M2 (ψ = ln) does; other maps with ψ(0+) = −∞ also exclude it, and some demand more than U. The condition is ψ(0+) = −∞, not "throughput" as such.
- **P5, feasibility of M2.** The cap admits only designs with sup_T J/J* ≤ 1/(1 − δ). The disk's ratio is 2 at T = 2, so the disk is admitted only for δ ≥ ½. For small δ the admitted set may be empty, and "U is forced" then says nothing; δ must be stated above that threshold.
- **P5, reserve reading.** At T = 1 the condition is J(Ω, 1) ≤ B₀ + c, not J(Ω, 1) ≤ B₀. The conclusion (it cannot force U) stands.
- **P5, readings missed.** Four readings of the cap were not listed:
  1. the **chance-constraint** reading of the H-prior (above);
  2. **invasion by a committed rival** (ruin means being outgrown by a resident design that is itself committed, not by the best design at each T): under ψ = ln and an ambiguous horizon a disk invader ruins every finite-group resident, with no J* and no feasibility threshold; under M1 a fine polygon survives;
  3. a **per-tick (power) budget**: ruin when one tick costs more than p; an ambiguous p excludes every finite group just as an ambiguous T does, so the input can land on scale ambiguity instead of horizon ambiguity;
  4. the **per-window chance constraint of CT25** (`THEORY.md:186`), the second kind of ruin that line names; P5 used only the Lundberg kind.
  None of these gives U from the cap alone, so P5's reading "the input moves" (WALLS W13, `records/notes/rnd-2026-11-26-late/context/WALLS.md:81-84`) stands. The corrected statement: **U is forced iff the cap must hold over an unbounded set of scales with no weighting (an ambiguous horizon, ε = 0 with full support, or an ambiguous per-tick budget) and ψ(0+) = −∞.**
- **Citation.** The group rule of `theory/qm-selection-2026-11-26/PREREG.md` is at `:24` (row P4), not `:27` (`DEVIATIONS.md`).
- **Credits.**
  - P2 is standard: a polytope has a finite reversible group, which is incompatible with continuity (Hardy 2001, arXiv:quant-ph/0101012; Gross, Müller, Colbeck and Dahlsten 2010, doi 10.1103/PhysRevLett.104.080402; Masanes and Müller 2011, doi 10.1088/1367-2630/13/6/063001, introduction).
  - P6 is Masanes and Müller's introductory remark (continuity rules out classical probability theory) plus their Lemma 6 (if the pure states form a connected manifold and G is transitive on them, the largest connected subgroup is transitive too; arXiv:1004.1483v4). P6 adds only the ratio reading.
  - Context for §2: Galley and Masanes 2021, "How dynamics constrains probabilities in general probabilistic theories", Quantum 5:457, doi 10.22331/q-2021-05-21-457 (Crossref-checked 29 Nov 2026).
  - What may be new: the ratio framing (SR_B; the anytime-algorithm template) and the reduction Lemma of §2. The gate reader's short search found no published form; "not found" is not "new".
- **Physics-chain placement.** This rung is not among the four of `theory/PHYSICS_CHAIN_2026-11-23.md` §6 item 4 and was started while rung 2 has no logged outcome (`:117`); recorded in `DEVIATIONS.md`, with no README or PHYSICS_CHAIN edit in this PR.

## 4. Where the author agrees or differs with the gate read

Checked by the author against `GATE_READ.md`, line by line:

- **Counterexample (§1).** Agree. Rechecked: N is a strictly convex norm; in a centrally symmetric body d(x, y) = N(x − y)/2, so d = 1 between pure states forces equality in the triangle inequality and hence y = −x; the phase path gives J = T·sin²(π/2T) exactly. The tangential Hessian rank of F = (a₁² + b₁²)² + (a₂² + b₂²)² was recomputed symbolically: 1 at (1, 0, 0, 0) and 3 at (2^{−1/4}, 0, 2^{−1/4}, 0). Affine maps preserve that rank.
- **Lemma and Theorem (§2).** Agree. In the Theorem, the step "two closed non-empty sets covering a connected sphere must meet" also covers the case where one A_i is the whole sphere.
- **P5 corrections.** Agree with all six, including the reserve slip (B₀ + c), which was the author's error. The hexagon's every-target cost at T = 2 (1.25) is the author's own check, added to support the "not shown yet".
- **One small difference.** The gate read says that with restricted effects "d can fail to be a metric". For stabilizer theory with Pauli effects the effects are tomographically complete, so d is a metric there. The point that matters, that this case is outside NR and so outside `PREREG.md` §2, is right, and the sentence is withdrawn on that ground.
- **Open questions the gate read leaves** (`GATE_READ.md:110`), not locked here: what U_every together with finitely many pure orbits and local tomography allows, and whether the §1 body survives Masanes–Müller Requirements 1–3 under composition. Either would go in a new folder with its own lock.
