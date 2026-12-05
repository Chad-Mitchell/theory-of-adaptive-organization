# Universal route: review summary (5 Dec 2026, 15:45 ET)

**Sources.**
- Reviews: one grok-4.7 adversarial review per step, with GOAL.md verbatim at the top of each prompt. Files: `XREVIEW_STEP_0N.md`, `xreview_code_STEP_0N/`.
- Reruns: Ace reran every reviewer script (all exit 0; `../check_universal/rerun_*.out`), astra's `code/check.py` and `check_limits.py` (both PASS), and ran independent numerics (`../check_universal/`).
- Lean: Ace's own drafts in `lean/`.

**Overall.**
- No step has a claim rated WRONG.
- Every load-bearing theorem was rated CORRECT within its stated hypotheses.
- The gaps fall into three kinds:
  - Citation gaps: a step leans on another step or on Mission 9, which the isolated reviewer could not see.
  - One unproved extension: Step 08 C5.
  - Lean overclaims: lines saying the Lean files certify theorems they don't.
- Several pieces are relabelled as known.
- Reviewers repeated one point: the route does **not by itself close README.md:18**. PROOF_NOTE must say exactly which "Not shown" items close, which close only in part, and which stay open.

## Per-step results

| Step | Rating | Objections | Ace rerun | Fix pass? |
|---|---|---|---|---|
| 01 Posterior transport (exact variational floor, any finite world/channel/steering) | 12/12 CORRECT, no gap | Not a closed form or algorithm; the value can be negative under steering (it says so) | Reviewer scripts exit 0 | Wording only |
| 02 Many-state multiplier s_M ≥ coth²(R/4)·l_X | C1–C11 CORRECT (C9 KNOWN, `sensor-price NOTE.md:29`) | **C12 UNPROVED:** the refutation of a prior-free pairwise divergence cites the "Mission 9 world bound" without writing it out. C10: the "Step 01 remains exact" clause was not reviewed | Mine: 800 designs (3–4 world states, steering, cycles, adversarial), min −5.8e-15. C12's inequality on 600 asymmetric-telegraph designs (p up to .97), min −1.4e-14. Reviewer scripts exit 0 | **Yes:** write out the C12 bound (from SOLVE_p_astra l.98–140, reviewed CORRECT) |
| 03 Slow sensors: exact finite-kinetics program, filter converse, fast-limit surcharge | C1–C15 CORRECT | **C16 UNPROVED:** "Lean certificates of the six theorems" | Reviewer scripts exit 0 | **Yes:** fix the Lean claim |
| 04 Distribution in bits Σ_t I(V_t;H_t\|G_t) ≥ kl₂(D‖D₀) | C1–C14 CORRECT; C15 KNOWN (NESTING/SWARM) | **C16 UNPROVED:** "Lean proves the step". Step 08's review adds that the finite-divergence chain rule is KNOWN (`theory/CONTINUOUS_A6_2026-11-23.md:27`); the bound built on it is the new part | Mine: 938 two-port feedback/steered experiments, min slack +0.0125. Reviewer scripts exit 0. **Lean (Ace): one-cut converse proved, 0 sorry** | **Yes:** fix the Lean claim; relabel the chain rule as KNOWN; adopt Ace's Lean |
| 05 Price = 1/K from a metered technology; no universal sharp constant price | C1, C4, C6–C11 CORRECT; C12 KNOWN (CT24, duality) | **C2, C3, C5 UNPROVED** only because Step 04 was not in the reviewer's tree (Step 04 is now CORRECT). formal/lean/GTAO/Universal/Certificates.lean:20 docstring is wider than its theorem | Reviewer scripts exit 0; astra tariff LP PASS. **Lean (Ace): two-bit frontier + no constant prices, 0 sorry** | **Yes:** make the Step 04 link explicit; fix the docstring; Chad's C*(b) questions (below) |
| 06 Strict size-free premium above full read, XOR sensor at every finite speed | 11/11 CORRECT; **NEW** (the repo had only per-design strictness) | Gives no δ, no fast case, no general sensor (all stated) | Reviewer scripts exit 0 | Optional: a numeric lower estimate of δ |
| 07 Replay + Lean bundle | 13/13 CORRECT | Lean files are helper lemmas only; GTAO.lean does not import GTAO.Universal | Reviewer scripts exit 0 | Wording only |
| 08 Measurable ports, countable-prefix limit, compactness counterexample | C1–C4, C7–C11, C13 CORRECT; C6 KNOWN (`CONTINUOUS_A6_2026-11-23.md:27`); prefix limit is NEW | **C5 UNPROVED:** the essential-supremum multiplier for measurable outputs. **C12 UNPROVED:** Lean claim | Reviewer scripts exit 0 | **Yes:** prove C5 or mark it CONJECTURE |
| 09 Physical hierarchy: shared rate knobs, exact bundle KL split, stopped (sub-Markov) generator ruin | C1–C13 CORRECT; C10 KNOWN (`formal/lean/GTAO/FiniteFloorPairwise.lean:75–92`, edge_superadd) | C13b cites a Step 04 not in the reviewer's tree; the joint (p,k) problem is not convex (it says so) | Reviewer scripts exit 0 | Citation only |
| Two-state lines 149–161 (zero cells, uninformative channel, \|κ\|=1) | 29/29 CORRECT (Z2 KNOWN) | none | Scripts rerunning | No |

## Lean (Ace, `lean/`, built with `lake env lean` in lean_work)

Both files exit 0 with 0 `sorry`, and `#print axioms` shows only propext, Classical.choice and Quot.sound.

- **`formal/lean/GTAO/Universal/BlindConverse.lean`** (Step 04):
  - `kl_kernel_cancel`: one paid cut; the downstream kernels cancel.
  - `kl_coin`: data processing onto a loss set, via the repo's `log_sum_le`.
  - `binKL_mono`: binary KL is monotone in its second argument (derivative proof).
  - `blind_converse_one_cut`: paid information ≥ kl(D‖D₀).
  - Limits: strictly positive finite distributions; a 0/1 loss set, not a [0,1] loss with a coin; one cut only (the multi-cut chain is iteration, not yet written); blind feasibility D₀ ≤ Q(S) is a hypothesis.
  - Tractable next: the multi-cut induction and [0,1] losses, in about an hour or two.
- **`formal/lean/GTAO/Universal/TwoBitPrice.lean`** (Step 05):
  - `frontier_quarter` (attained), `frontier_zero`, and `no_sharp_constant_prices`.
  - Limit: it formalizes the read-count program. It does not formalize the reduction "an unread fair bit stays fair", which gives loss (2−k)/4.

## README.md:18 "Not shown": where the route stands (for PROOF_NOTE)

1. **Sensor lower bound above full read for every design, at any noise speed:**
   - Fast, strictly positive channels: **closed**. Step 02 gives s_M ≥ coth²(R/4)·l_X with coth² > 1, so for an exogenous world at least C × FLUX-FLOOR. Mission 9 gives the sharp binary value.
   - Finite speed: **closed for the XOR benchmark** (Step 06).
   - General sensors at finite speed: **open**; strictness fails for some sensors (Step 06's remark).
2. **Memory-heat floor under steering:** stays a boundary. The memory's heat can be negative. Total EP has the exact program (Step 01, NETWORK-FLOOR).
3. **Price above the cell:** derivable as 1/K **given a metered read technology** (Step 05). There is no universal constant price; the two-bit counterexample is proved and is in Lean.
