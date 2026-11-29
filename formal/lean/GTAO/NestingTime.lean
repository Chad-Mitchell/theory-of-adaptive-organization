/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Lean 4 lemmas for theory/nesting-2026-11-28/TIME.md (escape time and time-varying worlds).
-/
module

public import Mathlib.Analysis.PSeries
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Tactic.Linarith

/-!
# Nesting in time: two elementary lemmas

* `log_schedule_sum_diverges_iff`: under the logarithmic schedule
  `γ_k = log (k+1) / c` (with `c > 0`), the series `∑ exp (-γ_k d)`
  diverges iff `c ≥ d`.  This is the arithmetic step in Hajek's (1988) criterion:
  the annealing chain reaches the global minimizers in probability iff
  `∑_k exp (-d* γ_k) = ∞`, `d*` the critical depth.  The probabilistic theorem
  itself is cited, not formalized.
* `tv_lag_lower_bound`: the triangle-inequality step of the speed limit T4:
  if the tracked distribution moves at most `v·τ` and the instantaneous Gibbs distribution moves
  `D`, then the two lags at the ends of the window sum to at least `D - v·τ`.
-/

@[expose] public section

namespace GTAO.NestingTime

open Real

/-- `exp (-(log (k+1)/c) * d) = ((k+1)^(d/c))⁻¹` for natural `k`. -/
lemma exp_log_schedule (c d : ℝ) (k : ℕ) :
    Real.exp (-(Real.log ((k:ℝ) + 1) / c) * d) = (((k:ℝ) + 1) ^ (d / c))⁻¹ := by
  have hpos : (0:ℝ) < (k:ℝ) + 1 := by positivity
  rw [Real.rpow_def_of_pos hpos, ← Real.exp_neg]
  congr 1
  ring

/-- Hajek's sum under the log schedule: summable iff `c < d`. -/
theorem log_schedule_summable_iff {c d : ℝ} (hc : 0 < c) :
    Summable (fun k : ℕ => Real.exp (-(Real.log ((k:ℝ) + 1) / c) * d)) ↔ c < d := by
  simp_rw [exp_log_schedule]
  have h1 : Summable (fun k : ℕ => (((k:ℝ) + 1) ^ (d / c))⁻¹) ↔
      Summable (fun n : ℕ => ((n:ℝ) ^ (d / c))⁻¹) := by
    have := summable_nat_add_iff (f := fun n : ℕ => ((n:ℝ) ^ (d / c))⁻¹) 1
    simpa [Nat.cast_add, Nat.cast_one] using this
  rw [h1, Real.summable_nat_rpow_inv, one_lt_div hc]

/-- The divergence form used in the text: the sum diverges iff `d ≤ c`. -/
theorem log_schedule_sum_diverges_iff {c d : ℝ} (hc : 0 < c) :
    ¬ Summable (fun k : ℕ => Real.exp (-(Real.log ((k:ℝ) + 1) / c) * d)) ↔ d ≤ c := by
  rw [log_schedule_summable_iff hc, not_lt]

/-- The speed-limit step of T4, for any pseudo-distance obeying the triangle
inequality: `dist(π_s,π_t) ≤ lag_s + dist(ρ_s,ρ_t) + lag_t`, and
`dist(ρ_s,ρ_t) ≤ v τ`, give `lag_s + lag_t ≥ D - v τ`. -/
theorem tv_lag_lower_bound {lagS lagT move D v τ : ℝ}
    (htri : D ≤ lagS + move + lagT) (hmove : move ≤ v * τ) :
    D - v * τ ≤ lagS + lagT := by
  linarith

end GTAO.NestingTime
