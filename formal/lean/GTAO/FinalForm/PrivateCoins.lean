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

theorem two_part_attained (s : ℝ) (hs : 0 ≤ s) :
    Real.sqrt s * Real.sqrt s = s ∧ Real.sqrt s + Real.sqrt s = 2 * Real.sqrt s := by
  exact ⟨Real.mul_self_sqrt hs, by ring⟩

end GTAO.FinalForm
