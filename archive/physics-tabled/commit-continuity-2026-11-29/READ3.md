# Third read: the gate reader's counterexample, Lemma and Theorem (`GATE_READ.md` §2–§3)

*Sunday 29 November 2026, about 11:40 PM ET (America/New_York). Independent third reader, in a separate session that wrote neither `PREREG.md` nor `GATE_READ.md`. Read at branch head `0cdac1e`. `README.md` and `CORE.md` were read on this clone; the lines used are `README.md:111` (row RECORD-COST-U), `CORE.md:27` (the cost and the ruin cap), `:44`, `:136`, `:155`, `:165`. Also read: `PREREG.md` in full, `GATE_READ.md` in full, `records/notes/rnd-2026-11-26-late/WORKLOG.md:229`, `records/notes/DECISION-LOG.md:145` (D23, the SR-b decision), `records/notes/rnd-2026-11-26/stepback/SR_B.md:541-553` (§11.4 labels) and `theory/RECORD_COST_ROUND10_2026-11-25.md:145-150` (the cost of §14). Every step below was redone by hand. A short symbolic and numerical check ran in scratch outside the repo (single thread, `nice -n 19`, under a CPU-second). `PREREG.md`, `LOCK.txt` and `GATE_READ.md` are not edited here.*

## Outcome

| claim | status | one line |
|---|---|---|
| (A) counterexample (`GATE_READ.md:32-41`) | **correct** | Every step holds. The full symmetry group is G = (O(2) × O(2)) ⋊ Z₂, so the pure states fall into infinitely many G-orbits, and every pair (x, −x) has the same cheap path. It meets the miss bar of `PREREG.md:13` and the step-3 bar of `PREREG.md:72`. |
| (B) reduction Lemma (`GATE_READ.md:45-49`) | **correct** | Two steps are left implicit. Both hold, and both are written out below. |
| (C) finite-orbit Theorem (`GATE_READ.md:51-63`) | **correct** | The connectedness step needs the number of orbits to be finite, and the statement assumes it. The screen consequences (S1–S7, the F(r, s) grid) were rechecked and hold. |

So I agree with the gate reader's stop (`GATE_READ.md:5-10`): CC-1 (`PREREG.md:61`) is false, and the locked screen (`PREREG.md:67-72`) carries no test information. One new item, beyond what I was asked to check, is in §4: CC-1 *holds* in every dimension up to 3, so the counterexample has the smallest possible dimension. §5 flags one thing about the cost model that the prereg should state.

## 1. (A) The counterexample

Ω = {(z₁, z₂) ∈ ℂ² ≅ ℝ⁴ : |z₁|⁴ + |z₂|⁴ ≤ 1}, the unit ball of N(z) = (|z₁|⁴ + |z₂|⁴)^{1/4}, with every affine map Ω → [0, 1] an effect (NR, `PREREG.md:32`).

- **It is a design.** N(z + w) = ‖(|z₁ + w₁|, |z₂ + w₂|)‖₄ ≤ ‖(|z₁| + |w₁|, |z₂| + |w₂|)‖₄ ≤ N(z) + N(w), using the fact that ℓ₄ is monotone on non-negative vectors and then Minkowski's inequality. N(cz) = |c|N(z) for complex c. So Ω is compact and convex, it has dimension 4, and it has the perfectly distinguishable pair (1, 0), (−1, 0). **Correct.**
- **It is strictly convex.** Take N(z) = N(w) = 1 and N(z + w) = 2. Then both inequalities above are equalities. Equality in Minkowski for ℓ₄ (with 1 < p < ∞) forces the modulus vectors to be proportional, hence equal. Equality in |zᵢ + wᵢ| = |zᵢ| + |wᵢ| forces equal phases wherever the modulus is non-zero. So z = w. Every boundary point is therefore extreme, that is, pure. **Correct.**
- **Distance and partners.** Every g ∈ G(Ω) fixes the centroid 0, because it preserves Ω and so has |det| = 1. Effects are e = a + φ with φ linear. Their range on Ω is [a − h(φ), a + h(φ)], where h is the dual norm N*, so NR allows exactly the effects with h(φ) ≤ min(a, 1 − a). Then d(x, y) = sup over N*(φ) ≤ ½ of φ(x − y) = N(x − y)/2. For pure x and y, N(x − y) = 2 iff x and −y are unit vectors whose midpoint is a unit vector, which by strict convexity means −y = x. So the only target of x is −x (`PREREG.md:35-36`). **Correct.**
- **U_every holds.** u_θ(z) = e^{iθ}z is real-linear and preserves N. θ ∈ [0, π] is a path from 1 to −1 in G, so every u_θ is in G₀. The RO path (`PREREG.md:34`) x_t = u_{π/T} x_{t−1} has d_t = N((e^{iπ/T} − 1)x_{t−1})/2 = |e^{iπ/T} − 1|/2 = sin(π/2T) at every step, from every pure x₀. So J_every(Ω, T) ≤ T·sin²(π/2T), the disk's value, uniformly over x₀ and its only target. P1 (`PREREG.md:47`) gives J*(T) ≥ 1/T, so J_every/J* ≤ T²·sin²(π/2T) < π²/4 at every T. This holds whichever target rule J* uses, which settles the J* convention flagged at `GATE_READ.md:22` for this body. Rerun: over 50 random pure x₀ at T = 1, 2, 3, 10, 100, J matches T·sin²(π/2T) to within 7e-16, and the ratio bound T²sin² reaches 2.467 at T = 100, below π²/4 ≈ 2.4674. **Correct.**
- **The cost model matches.** It uses J = Σ d(x_{t−1}, x_t)² with each step an element of G(Ω) (`PREREG.md:34-35`), J_every as the sup over pure x₀ and every admissible y (`:36`), and U as sup_T J/J* < ∞ (`:38`). The gate read adds nothing to these and changes none of them. **Matches.** (The dimension price that `:35` omits is discussed in §5. It does not change (A) under the locked definition.)
- **No transitivity.** The boundary is F = 1 with F = (a₁² + b₁²)² + (a₂² + b₂²)². Since F is homogeneous of degree 4, ∇F·z = 4 on the boundary, so ∇F ≠ 0 and the boundary is smooth. The tangential Hessian of F, computed symbolically here, has eigenvalues (0, 0, 4) at (1, 0). At (2^{−1/4}, 2^{−1/4}) its full Hessian is diag(6√2, 2√2, 6√2, 2√2), with tangential eigenvalues (2√2, 2√2, 6√2) ≈ (2.83, 2.83, 8.49). These match `GATE_READ.md:39`. The rank of the second fundamental form is invariant under linear bijections: near a boundary point, the boundary is the graph of a function over the tangent plane, and a linear map changes the Hessian of that function at the point by a congruence plus a positive factor. So no element of G maps rank 1 to rank 3. **Correct.**
- **The full group (asked).** Along the boundary curve r₁⁴ + r₂⁴ = 1, the rank is 3 whenever r₁, r₂ > 0 (rechecked at seven points, including 1e-3 from each end) and drops to 1 only where r₁ = 0 or r₂ = 0. So the rank-1 set is C₁ ∪ C₂, the unit circles of the two complex coordinate planes P₁ and P₂. Any g ∈ G is linear and permutes the two components C₁ and C₂. Since Pᵢ = span Cᵢ, g either preserves P₁ and P₂ or swaps them, and on each plane it preserves the unit circle. Hence g = A ⊕ B or (A ⊕ B)∘swap with A, B ∈ O(2), and all of these preserve N. **G(Ω) = (O(2) × O(2)) ⋊ Z₂ and G₀ = SO(2) × SO(2) = U(1) × U(1).** The pure G₀-orbits are the tori |z₁| = r₁, |z₂| = r₂ with r₁⁴ + r₂⁴ = 1, plus the circles C₁ and C₂ at the ends. The swap identifies r₁ with r₂, so there are infinitely many G-orbits too. Hardy's Axiom 5 and plain transitivity (MM Requirement 4) both fail. Bit symmetry (Müller and Ududec 2012) fails as well: (x, −x) with x ∈ C₁ cannot be mapped to (y, −y) with y on a rank-3 torus.
- **Does any pure pair lack a cheap path (asked)?** No. Every pure x has exactly one partner, −x = u_π x ∈ G₀x, reached by the same path at the same cost, T·sin²(π/2T). The bound does not depend on x₀.
- **The bars.** The body has two pure states, (1, 0) and (2^{−1/4}, 2^{−1/4}), that no reversible transformation joins, continuous or not, and it meets U_every. That is the G1 miss bar (`PREREG.md:13`), and the step-3 proof bar (`:72`): no distinguishable pair crosses G₀-orbits, and within-orbit targets are reached by a G₀ path whose cost is bounded uniformly. The proof does not rely on sampling.
- **Limits (not errors).** This is one system with no composition rule. Whether it survives MM Requirements 1–3 or local tomography is open (`GATE_READ.md:110`). The same construction works for the unit ball of any U(1)-invariant, strictly convex norm on ℂⁿ with n ≥ 2 that is not Hermitian (for example ℓ_p moduli with p ≠ 2), so the miss is a family, not one body.

## 2. (B) The reduction Lemma

*Statement* (`GATE_READ.md:45`): U_every iff every perfectly distinguishable pair of pure states lies in one G₀-orbit.

- **(⇐) Correct.** G(Ω) is compact: it fixes the centroid, preserves a bounded body with non-empty interior, and is closed in GL. So G₀ is a compact connected Lie group. Its exponential map is onto, and preimages can be chosen with ‖X‖ ≤ R for an Ad-invariant norm, because every element lies in a maximal torus, all maximal tori are conjugate, and a torus has a bounded fundamental domain. For y = exp(X)x, the RO path x_t = exp(X/T)x_{t−1} uses steps in G₀. With C the constant comparing d to the Euclidean norm on the bounded set Ω, d_t ≤ C·‖exp(X/T) − 1‖·max_Ω‖z‖ ≤ C′R/T. So J ≤ C′²R²/T and J/J* ≤ C′²R², uniformly over all pairs. *Implicit step 1:* the bound R must be uniform over all of G₀, not chosen pair by pair. The torus argument gives that, and the gate read's "the bound is uniform over pairs" is right.
- **(⇒) Correct.** Take d(x, y) = 1 with y ∉ G₀x. Every RO path stays in Gx (x_t = g_t⋯g₁x). If y ∉ Gx, J = ∞ at every T. Otherwise, *implicit step 2:* G has finitely many components (it is compact and G₀ is open), and G₀ is normal. So Gx = ⋃ᵢ G₀gᵢx is a finite union of compact G₀-orbits, any two equal or disjoint, and distinct ones lie at least η > 0 apart in d. A path from G₀x to y ∉ G₀x has a step that changes orbit, so J ≥ η². Since J*(T) ≤ π²/(4T) (`PREREG.md:37`), J/J* ≥ (4/π²)η²T → ∞.
- **What it uses.** The Lemma uses only that d is a metric equivalent to a norm, RO, and compactness. It holds for J* under either target rule.

## 3. (C) The finite-orbit Theorem

*Statement* (`GATE_READ.md:51`): if the pure states form finitely many G₀-orbits O₁, …, O_m, then U_every implies m = 1.

- **n = 1.** Ω is a segment, G₀ is trivial, and the two endpoints are distinguishable and lie in different orbits. U_every fails, so the statement holds vacuously. **Correct.**
- **n ≥ 2.**
  - Each A_i = {f ∈ S^{n−1} : max_{O_i} f = max_Ω f} is closed, because both maxima are continuous in f (O_i is compact).
  - Each A_i is non-empty, because a pure state is a boundary point and has a supporting functional.
  - The A_i cover the sphere, because the face where f is largest is a compact convex set, and its extreme points are extreme in Ω.
  - Finitely many pairwise disjoint closed sets that cover a connected space would each be open as well. That is impossible for m ≥ 2, so some f lies in A_i ∩ A_j with i ≠ j.
  - Ω has non-empty interior, so max f > min f, and the effect e = (f − min f)/(max f − min f) is allowed (NR). It is 1 at p ∈ O_i and at q ∈ O_j, and 0 at an extreme point y of the face where f is smallest, with y ∈ O_k.
  - Since i ≠ j, k differs from i or from j. So a perfectly distinguishable pair crosses orbits, and U_every fails by (B, ⇒). **Correct.**
- **The step that needs finiteness.** With infinitely many orbits the union of the closed sets need not behave this way, and the ℓ₄ body shows it: each f has a single maximizer, so the sphere is covered by a continuum of disjoint closed A_r. This is consistent with (A).
- **The screen consequences.**
  - S4 has two pure G₀-orbits (the two rim circles).
  - S5 has three (the circle and two apexes).
  - S7 has two (C₁ and C₂).
  - In F(r, s), the pure states lie in C₁ ∪ rC₂ ∪ sT, each a single SO(2) × SO(2) orbit, so there are at most 3 orbits even where G₀ is larger.
  - S6 (the capsule): the pure states are the two closed hemispherical caps, and the G₀-orbits are circles of constant height. The poles ±e₃ are a distinguishable pair at different heights, so S6 fails U_every.
  - At r = 1 and s ≥ 1, (cos a, sin a, 0, 0) is the midpoint of sT points at b and b + π scaled by 1/s ≤ 1, so it is not extreme. This holds as stated.
  
  **Correct.** The gate read's conclusion that the grid of `PREREG.md:70` cannot hold a counterexample follows.

## 4. New, from this reader (PAPER, needs its own read): CC-1 holds in dimension ≤ 3

Let n = dim Ω ≤ 3. After a linear change of coordinates (averaging an inner product over G₀), G₀ is a closed connected subgroup of SO(n).
- **n = 2.** G₀ is trivial or SO(2). If it is trivial, any distinguishable pair crosses orbits. If it is SO(2), Ω is a disk and G₀ is transitive.
- **n = 3.** G₀ is trivial, SO(2) about an axis, or SO(3).
  - SO(3) gives a ball, which is transitive.
  - With SO(2) about e₃, take f = the height. Every extreme point x of the top face and every extreme point y of the bottom face are perfectly distinguishable through the normalized height effect. G₀ preserves height and h_max > h_min, so the pair crosses orbits, and U_every fails by (B).
  - If G₀ is trivial, U_every fails the same way.

So for n ≤ 3, U_every holds iff G₀ is transitive. This matches the author's unfinished 3-D sketch (`PREREG.md:57`), and the gate's 4-D body is a counterexample of the least possible dimension. A centrally symmetric, strictly convex counterexample needs −x ∈ G₀x for every pure x; since −1 ∉ SO(n) for odd n, this suggests, but does not prove, that such counterexamples need even dimension.

## 5. One flag on the cost model (outside A–C; for the author)

`PREREG.md:35` drops ROUND10's κ per affine dimension (`RECORD_COST_ROUND10_2026-11-25.md:147`) as "the same for every design compared at one dimension". But J* (`PREREG.md:37`) is an infimum over *all* designs, of every dimension. If the price comes back as an additive κ·dim with κ > 0, then J(Ω, T) → κ·dim Ω ≥ 2κ and J*(T) → 2κ as T → ∞. Every design with a reachable target then has a bounded ratio, finite groups included, so P2 and U would select nothing. The omission is a load-bearing modelling choice, not a convenience. Under the locked definition (κ omitted), (A)–(C) stand. Any follow-up should state this.

## 6. Prior art (short search, 29 November 2026; DOIs checked on Crossref)

- **Masanes, Müller, Pérez-García and Augusiak 2014**, *Entanglement and the three-dimensionality of the Bloch ball*, J. Math. Phys. 55:122203, doi 10.1063/1.4903510 (arXiv:1111.4060).
  - Their "Roundness" axiom is that the state space is strictly convex. They note that many strictly convex bodies exist (their Fig. 2), and that adding continuous reversibility forces an ellipsoid: averaging gives an invariant inner product, and then every pure state has the same norm.
  - The ℓ₄ body is an instance of "round but not continuously reversible". The ellipsoid argument also gives a second proof of non-transitivity, since the ℓ₄ sphere has flat directions and is not an ellipsoid.
  - **Credit as the nearest published frame.** Its use as a U_every body was not found there.
- **Müller and Ududec 2012**, *Structure of reversible computation determines the self-duality of quantum theory*, PRL 108:130401, doi 10.1103/PhysRevLett.108.130401.
  - *Bit symmetry* asks that every pair of perfectly distinguishable pure states can be mapped onto every other pair.
  - The Lemma's condition (each pair inside one G₀-orbit) is strictly weaker: the ℓ₄ body meets it and fails bit symmetry.
  - Credit as the closest named condition.
- **Galley and Masanes 2021**, Quantum 5:457, doi 10.22331/q-2021-05-21-457: the dynamical structure (pure states with the group action), as the gate read credits (`GATE_READ.md:84`). It treats transitive dynamics. No non-transitive counterpart of (A) was found.
- **Hardy 2001; Masanes and Müller 2011; Chiribella, D'Ariano and Perinotti 2011; Gross, Müller, Colbeck and Dahlsten 2010; Barnum and Wilce (Jordan and self-dual reconstructions).** All of these assume transitivity or a stronger condition (purification, bit symmetry, Jordan structure), or they study composites (boxworld's trivial dynamics).
- **Summary.** None states the Lemma or uses a strictly convex, non-transitive, −1 ∈ G₀ body against an every-horizon cost. Finding: no published equivalent of (A) or (B) was found. Both are elementary. I would describe them as "not found in a short search", not as new.

## 7. Repository checks

- The only file added is this one.
- `PREREG.md`, `LOCK.txt` and `GATE_READ.md` are unchanged, and the `LOCK.txt` hash is checked by `tools/verify_locks.py`.
- `CORE.md`, `README.md`, `THEORY.md` and `process/FAILURES.md` are untouched.
- The tool results are in the commit message.
