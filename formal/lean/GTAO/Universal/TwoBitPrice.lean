/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Mission 9 universal floor, `theory/universal-floor-2026-12-05/`. Lean covers only the lemmas stated here.
-/
module

public import Mathlib.Tactic

/-!
# Step 05 two-bit price counterexample (Mission 9)

Two independent fair bits; a policy reads none, one or two of them with probabilities
`p0 p1 p2` (after the reduction that an unread fair bit stays fair, so the Bayes loss with
k bits read is (2-k)/4 — that reduction is NOT formalized here). Minutes `T = p1 + 2 p2`,
dollars `C = p1 + 3 p2`. We prove the two frontier points and that no single bit curve with
constant prices per currency fits both.
-/

@[expose] public section


namespace GTAO.Universal.M9

/-- Expected fraction wrong with read distribution `(p0,p1,p2)`. -/
noncomputable def lossR (p0 p1 _p2 : ℝ) : ℝ := p0 * (1/2) + p1 * (1/4)

theorem frontier_quarter (p0 p1 p2 : ℝ) (_h0 : 0 ≤ p0) (_h1 : 0 ≤ p1) (h2 : 0 ≤ p2)
    (hs : p0 + p1 + p2 = 1) (hl : lossR p0 p1 p2 ≤ 1/4) :
    1 ≤ p1 + 2 * p2 ∧ 1 ≤ p1 + 3 * p2 := by
  unfold lossR at hl; constructor <;> nlinarith

theorem frontier_quarter_attained : lossR 0 1 0 ≤ 1/4 ∧ (1:ℝ) + 2 * 0 = 1 ∧ (1:ℝ) + 3 * 0 = 1 := by
  unfold lossR; norm_num

theorem frontier_zero (p0 p1 p2 : ℝ) (h0 : 0 ≤ p0) (h1 : 0 ≤ p1) (h2 : 0 ≤ p2)
    (hs : p0 + p1 + p2 = 1) (hl : lossR p0 p1 p2 ≤ 0) :
    p1 + 2 * p2 = 2 ∧ p1 + 3 * p2 = 3 := by
  unfold lossR at hl
  have hp0 : p0 = 0 := by nlinarith
  have hp1 : p1 = 0 := by nlinarith
  have hp2 : p2 = 1 := by linarith
  subst hp0 hp1 hp2; norm_num

/-- No bit curve `b` and constant prices `πT, πC` reproduce both frontiers:
`T*(D) = πT b(D)` and `C*(D) = πC b(D)` at `D = 1/4` (values 1, 1) and `D = 0` (values 2, 3). -/
theorem no_sharp_constant_prices :
    ¬ ∃ (b : ℝ → ℝ) (πT πC : ℝ), πT * b (1/4) = 1 ∧ πC * b (1/4) = 1 ∧
        πT * b 0 = 2 ∧ πC * b 0 = 3 := by
  rintro ⟨b, πT, πC, h1, h2, h3, h4⟩
  have hb : b (1/4) ≠ 0 := by intro h; rw [h] at h1; simp at h1
  have : πT = πC := by
    have := h1.trans h2.symm
    exact mul_right_cancel₀ hb this
  rw [this] at h3; linarith

end GTAO.Universal.M9


end
