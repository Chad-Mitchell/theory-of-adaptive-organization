/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Final-form note, `theory/final-form-2026-12-07/`. Lean covers only the finite lemmas stated here.
-/
module

public import Mathlib

@[expose] public section
namespace GTAO.FinalForm

/-- Pathwise upper bound for the unabsorbed reserve. No stochastic hypotheses. -/
theorem reserve_upper (b : ℕ → ℝ) (a : ℝ)
    (step : ∀ n, b (n+1) ≤ b n + a) (n : ℕ) :
    b n ≤ b 0 + (n : ℝ) * a := by
  induction n with
  | zero => simp
  | succ n ih =>
    calc
      b (n+1) ≤ b n + a := step n
      _ ≤ b 0 + (n : ℝ) * a + a := by linarith
      _ = b 0 + ((n+1 : ℕ) : ℝ) * a := by push_cast; ring

/-- The two path classes in the hidden-regime example have different hit events. -/
theorem drift_component_hit (good bad : ℕ → ℝ) (hg : 0 ≤ good 0)
    (inc : ∀ n, good n ≤ good (n+1))
    (dec : ∀ n, bad (n+1) ≤ bad n + (-14)) (n : ℕ)
    (late : bad 0 < 14 * (n : ℝ)) :
    (∀ t, 0 ≤ good t) ∧ bad n < 0 := by
  constructor
  · intro t
    induction t with
    | zero => exact hg
    | succ t ih => exact le_trans ih (inc t)
  · have h := reserve_upper bad (-14) dec n
    linarith


end GTAO.FinalForm
