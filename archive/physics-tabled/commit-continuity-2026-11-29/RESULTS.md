# Results: does committing under an unknown horizon force the continuity axiom? (U-from-commitment)

*Sunday 29 November 2026 (America/New_York). Results of `PREREG.md` in this folder (locked in `LOCK.txt`, SHA-256 `8bf7dbdb22def07890ac757974d55554678f220120fcc35ffbcc713095536cb6`, pushed at `3251671` before any other file here). **No computation was run for this folder:** the one TEST, CC-T1, was stopped at the gate because a short proof decided it (`GATE_READ.md`, `DEVIATIONS.md`). Everything below was worked out by calculation and is labelled as such. The counterexample, the reduction lemma and the finite-orbit theorem are confirmed by two independent reads (`GATE_READ.md` §2–§3, `READ3.md` §1–§3). Details and every correction to `PREREG.md` §3 are in `PAPER.md`.*

## The question

A system that must persist has to commit to a design before it knows how long the design must serve. CORE caps the chance of ruin (`CORE.md:27`). The question had two parts:

- **(a)** Does that cap, with the horizon unknown at the moment of commitment, force U: one design that stays within a fixed factor of the best design at every horizon?
- **(b)** Does U force the continuity axiom of the quantum reconstructions (Hardy 2001, Axiom 5): every two pure states joined by a continuous reversible transformation?

The setting is any finite-dimensional state space with all effects allowed, moved one reversible step per tick at a cost of the squared operational distance per step (`PREREG.md` §2).

## Outcome

| item | outcome | where |
|---|---|---|
| (a) U from the ruin cap alone | **Not shown.** The cap gives U only when two further conditions hold: the cap must hold over an unbounded set of scales with no weighting (a horizon with no known distribution, or ε = 0 with full support, or an ambiguous per-tick budget), and log fitness = −ψ(J) with ψ(0+) = −∞ (the best design's fitness grows without bound as its cost goes to 0). Neither is fixed by CORE (`CORE.md:44`, `:136`, `:155`). The input moves; it is not removed (WALLS W13). | `PAPER.md` §3 (P5, corrected) |
| (b) U forces Hardy's continuity (CC-1) | **Miss** (rival R0 holds). The body \|z₁\|⁴ + \|z₂\|⁴ ≤ 1 in ℂ² (dimension 4) meets U for every target (a phase rotation reaches each target at cost T·sin²(π/2T), within a factor π²/4 of the floor 1/T), yet no reversible transformation, continuous or not, joins the pure states (1, 0) and (2^{−1/4}, 2^{−1/4}). U implies neither continuity nor transitivity in general. | `PAPER.md` §1; `GATE_READ.md` §2; `READ3.md` §1 |
| What U is exactly | **Reduction lemma:** U for every target holds iff every perfectly distinguishable pair of pure states lies in one orbit of the connected reversible group G₀. | `PAPER.md` §2 |
| Positive result | **Finite-orbit theorem:** if the pure states fall into finitely many G₀-orbits, U for every target implies that G₀ is transitive on them, so Hardy's continuity holds. | `PAPER.md` §2 |
| U excludes finite reversible groups | Holds (every polytope: classical, polygons, the octahedron, gbits), with the per-starting-state fix. Standard in substance (Hardy 2001; Gross et al. 2010; Masanes and Müller 2011). | `PAPER.md` §3 (P2) |
| In dimension ≤ 3, U ⟺ G₀ transitive | Shown by the third reader; **pending its own independent read**. If it holds, the 4-D counterexample has the least possible dimension. | `READ3.md` §4 |

## What it means

1. U (one design within a fixed factor of the best at every horizon) rules out every theory with finitely many reversible moves. Classical probability, regular polygons and the stabilizer-like polytopes are all excluded. It does this at the same strength as Hardy's word "continuous" inside Masanes and Müller's requirements (P6).
2. It does not single out continuous symmetry acting on all pure states. A smooth, round state space with infinitely many separate families of pure states can meet U too: each pure state only has to reach its own perfectly distinguishable partners cheaply, and need not reach every other pure state.
3. So every body that meets U without being continuous has infinitely many pure orbits; with finitely many, the two coincide. Which of them meet U is what the reduction lemma above states.
4. On (a), the cap does the work only together with two conditions about the class: how the horizon is unknown, and how fitness depends on cost. Those are things a class would have to measure or lock (`CORE.md:136`). They are not consequences of persistence alone, and calling U derived from persistence would be the misreading `theory/REPRESENTATION.md:348` warns against.

## Not shown yet

- Which condition derived from the cost excludes bodies with infinitely many pure orbits.
- Whether the 4-D body survives composition (Masanes and Müller's Requirements 1–3, local tomography) (`GATE_READ.md:110`).
- The every-target version of the M1 (growth-map) regret numbers (`PAPER.md` §3).
- The dimension ≤ 3 result (`READ3.md` §4), pending its own read.
- **A modelling choice that carries weight** (`READ3.md` §5): `PREREG.md:35` dropped ROUND10's price κ per affine dimension (`theory/RECORD_COST_ROUND10_2026-11-25.md:147`). If that price returns as an additive κ·dim with κ > 0, every design's cost tends to a positive constant, every design with a reachable target has a bounded ratio, and U selects nothing. Every result above holds under the locked cost without κ. Any follow-up must state its choice.

## Next testable step (not locked here; a new prediction goes in a new folder)

Which condition, derived from the cost, excludes bodies with infinitely many pure orbits? Three candidates, each to be tried on paper first (`QREC-NEXT-1`) against the 4-D body:

1. **The dimension price κ**, entering as something other than an additive constant (for example, as a price on the record's description) that keeps U selective and penalizes the 4-D body against the 3-ball.
2. **Horizon ignorance applied to the starting state**: the system does not know which pure state it will hold, so it must be able to reach *every* pure state cheaply, not only partners. On the 4-D body this fails at once, because the rank-1 and rank-3 states are never joined. Whether that requirement is itself forced by the cap, or is transitivity restated, is the question.
3. **Roundness plus continuous reversibility** (Masanes, Müller, Pérez-García and Augusiak 2014, J. Math. Phys. 55:122203, doi 10.1063/1.4903510): strictly convex plus continuously reversible forces an ellipsoid. What from the cost would supply the second half, beyond U?

A hit would name a cost-side condition that, with U, leaves only continuous transitive theories. A miss would mean the remaining step to continuity is not supplied by this cost.
