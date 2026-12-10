/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Private coins: the floor in the two-part example (both parts must act or the run is ruined; acting
costs one each). With independent probabilities p, q of acting and safety p*q >= s, the expected
charge p + q is at least 2*sqrt s, attained at p = q = sqrt s.
-/
module

public import Mathlib

@[expose] public section

namespace GTAO.FinalForm

theorem two_part_floor (p q s : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hs : 0 ≤ s) (h : s ≤ p * q) :
    2 * Real.sqrt s ≤ p + q := by
  have h1 : Real.sqrt s ≤ Real.sqrt (p * q) := Real.sqrt_le_sqrt h
  have h2 : Real.sqrt (p * q) ≤ (p + q) / 2 := by
    rw [Real.sqrt_le_left (by positivity)]
    nlinarith [sq_nonneg (p - q)]
  linarith

/-- Attainment: for a safety level `s` in `[0, 1]`, `p = q = sqrt s` are probabilities, meet the
safety constraint with equality, and cost exactly `2 * sqrt s`. -/
theorem two_part_attained (s : ℝ) (hs : 0 ≤ s) (hs1 : s ≤ 1) :
    0 ≤ Real.sqrt s ∧ Real.sqrt s ≤ 1 ∧ Real.sqrt s * Real.sqrt s = s ∧
      Real.sqrt s + Real.sqrt s = 2 * Real.sqrt s := by
  refine ⟨Real.sqrt_nonneg s, ?_, Real.mul_self_sqrt hs, by ring⟩
  calc Real.sqrt s ≤ Real.sqrt 1 := Real.sqrt_le_sqrt hs1
    _ = 1 := Real.sqrt_one

end GTAO.FinalForm
