# Theorem 5 proof supplement: status

Paper 1 (papers/paper1/NOISY_SENSOR_PAPER.tex, version 3), Theorem 5, finite response rate. Based on repo main d5ede8a1.
Update (13 Dec 2026): Paper 1 version 4 (branch paper1/v4-theorem5-complete) folds the proof into the paper as Appendix B and rewrites Section 6; the statements below describe the proof, which is unchanged. Until version 4 is published, the Zenodo version 3 still carries only the sketch.

## Bottom line

Theorem 5 is **fully proved** with explicit constants, along the paper's own six-step route. No step of the paper's sketch is
false; several steps had missing lines, which are filled in (THM5_PROOF.md §4). The proof gives slightly more than the statement:
the lower bound holds for every Γ > 0, not only for Γ/r large.

Benchmark (e = 0.2, D = 0.35, r = 1):

- Lower bound: (H_Γ − H_fast)·√Γ ≥ c1(Γ) for all Γ > 0, with c1(1) = 1.03·10⁻⁵, c1(100) = 6.2·10⁻⁵, c1(10⁴) = 1.25·10⁻⁴,
  c1(∞) = 1.417·10⁻⁴. Intervals: I = [−ζ, ζ] with ζ = 0.46516 (τ = tanh(ζ/2) = 0.22847), I0 = [−ζ0, ζ0] with ζ0 = 0.11427.
- Upper bound: (H_Γ − H_fast)·√Γ ≤ 9.14 for all Γ ≥ 6.88. Analytic with c2 = 9.138 for Γ ≥ A n0⁴ ≤ 24,540; extended down to
  Γ ≥ 6.88 by an exact finite list of ladders n = 2..14 (largest product 8.0137).
- General r: replace Γ by Γ/r and multiply by r, as in eq:rate-premium.

General (e, D): all constants are explicit formulas (THM5_PROOF.md §1–2); verify_thm5.py tabulates 16 (e, D) pairs.
They are pointwise in (e, D), not uniform, and degenerate as D → 1/2.

## Fully proved

- Lemma 1: exact decomposition s_M = Σ P F(m) + Σ S_a on any graph, cycles included (Step 1).
- Lemma 2: Jensen split, Σ S_a ≤ Δ, Pr(z ∈ I) ≤ Δ/ρ_I (Step 1).
- Lemma 3 and Corollary 3′: exact single-edge slack formula and S_a ≥ c_S B_a δ_a³ (Step 2).
- Lemma 4: cut current through uncertain states (Step 3). Lemma 5: long edges (Step 4). Lemma 6: local edges and the cap (Step 5).
- Lower bound with explicit c1(Γ), valid for every Γ > 0.
- Lemma 7: explicit ladder construction (a per-edge variant of the paper's) with excess ≤ Bc/n² and peak exit ≤ A n⁴, giving
  an explicit c2.

## Gaps and errors in the paper's sketch

None fatal, nothing false. Missing pieces, supplied in the supplement:

1. Step 1: where the tangent is taken (at m̄ = E m_S or at M_D; both work).
2. Step 2: the completed square needs the BSC logistic equality (β−1)(q−u_y) = −2ξ_y√β s_y; the "zero of g" in the cubic bound
   need not exist (use the minimizer of |g| on the interval).
3. Step 3: the explicit cut-current bound M_D/2 − tanh(|z|/2)·Pr(z ∈ I).
4. Step 4: the "Δ below a fixed threshold" case split is unnecessary, so the lower bound holds for all Γ.
5. Step 5: the Γ^{1/4} term needs a weighted Cauchy–Schwarz step that the sketch does not state.
6. Step 6: the ladder needs η < 1 − M_D for its end wells to exist; explicit constants were derived for a per-edge variant of
   the construction, not for the paper's rescaled midpoint traffics (same orders).

Suggested paper edits (not made, to keep the paper identical to the Zenodo version): the statement can say the lower bound
holds for all Γ > 0; the sentence "The constants in Steps 1–5 are existential…" and Open Problem 4's "complete proof with
explicit intervals and constants" can point to this supplement.

## Still open (Open Problem 4)

- The leading coefficient. Proved at the benchmark: liminf ≥ 1.4·10⁻⁴ and (H_Γ − H_fast)√Γ ≤ 9.14 for Γ ≥ 6.88 (at finite Γ the lower coefficient is c1(Γ) < c1(∞)); numerics ≈ 0.99; the supplement's ladders ≈ 1.197
  (numerical estimate). Not attempted.
- The conjectured mean-activity cap scaling ( r²/𝒜), finite-size corrections at fixed memory size, restricted affinities: not attempted.

## Verification

verify_thm5.py: **7,480 PASS, 0 FAIL** (output in verify_output.txt). It checks closed forms and elementary facts E1–E5 for
e = 0.01…0.49; the single-edge slack two ways; the decomposition and every lemma inequality on 232 random memories (sizes 2–24;
dense, ring, random with cycles, tree) and 80 near-optimal ladders with added cycle chords and perturbed rates; the ladder against
the analytic bounds for n = 8…4096, with a full-generator re-solve; the small-Γ envelope; c1/√Γ ≤ excess ≤ c2/√Γ on the ladder
family and the paper's recorded optimized table; constants and ladder bounds at 16 general (e, D) pairs. Random memories sit far
from the infimum, so the lemma-level checks are the meaningful ones there.

Second, rigorous route for the benchmark numbers: astra_interval_check.py uses interval arithmetic with monotonicity arguments
for the extrema, and gives c1(∞) = 1.41753·10⁻⁴, c2 = 9.13717, R_2 = 6.87990, first envelope product 8.01365, in agreement with
the grid values of verify_thm5.py (which are slightly more conservative). The proof was also reviewed independently line by line by
a second automated reviewer; its findings were checked and the fixes applied.

## Confidence

- Scaling statement H_Γ − H_fast = Θ(r√(r/Γ)), lower bound uniform over size and topology: **97%** (derivation plus 7,480 checks, and
  an independent second review that found nothing fatal).
- Exact benchmark constants (c1(∞) ≈ 1.417·10⁻⁴; c2 = 9.14 for Γ ≥ 6.88): **95%** (grid with margin, and interval arithmetic
  with monotonicity, agreeing).
- General-(e, D) constants: **85–90%** (formulas proved; numbers only from the grid route).
