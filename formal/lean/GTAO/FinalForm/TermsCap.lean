/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Final-form note, `theory/final-form-2026-12-07/`. Lean covers only the finite lemmas stated here.
-/
module

public import Mathlib

@[expose] public section
open scoped BigOperators

namespace GTAO.FinalForm

/-- Once-only allocation can split a posting. No sign hypothesis on the debit. -/
theorem typed_path_sum {E B : Type*} [Fintype E] [Fintype B]
    (a : E → ℝ) (t : B → E → ℝ) (ht : ∀ e, ∑ b, t b e = 1) :
    ∑ b, ∑ e, t b e * a e = ∑ e, a e := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  rw [← Finset.sum_mul, ht, one_mul]

/-- Feasible singleton and cap-crossing segment tests imply a finite supporting
price. `cross` is the cap mixture's cost lower bound with denominators cleared. -/
theorem finite_cap_support {I : Type*} [Fintype I] [Nonempty I]
    (r J : I → ℝ) (cap V : ℝ)
    (safe : ∀ i, r i ≤ cap → V ≤ J i)
    (cross : ∀ l h, r l < cap → cap < r h →
      (V-J h)*(cap-r l) ≤ (J l-V)*(r h-cap)) :
    ∃ price : ℝ, 0 ≤ price ∧ ∀ i, V ≤ J i + price*(r i-cap) := by
  classical
  let need (i : I) := if cap < r i then max 0 ((V-J i)/(r i-cap)) else 0
  have nonneg (i : I) : 0 ≤ need i := by
    dsimp [need]; split_ifs <;> simp
  obtain ⟨k, _, best⟩ := Set.exists_min_image (Set.univ : Set I)
    (fun i => -need i) Set.finite_univ Set.univ_nonempty
  have top (i : I) : need i ≤ need k := neg_le_neg_iff.mp (best i (Set.mem_univ _))
  refine ⟨need k, nonneg k, ?_⟩
  intro i
  rcases lt_trichotomy (r i) cap with low | eq | high
  · have upper0 : 0 ≤ (J i - V)/(cap-r i) :=
      div_nonneg (sub_nonneg.mpr (safe i low.le)) (sub_nonneg.mpr low.le)
    have upper : need k ≤ (J i-V)/(cap-r i) := by
      dsimp [need]
      split_ifs with hk
      · exact max_le upper0 ((div_le_div_iff₀ (sub_pos.mpr hk) (sub_pos.mpr low)).2
          (cross i k low hk))
      · exact upper0
    have h := (le_div_iff₀ (sub_pos.mpr low)).1 upper
    nlinarith
  · simpa [eq] using safe i eq.le
  · have lb : (V - J i)/(r i-cap) ≤ need i := by
      simp [need, high]
    have h := (div_le_iff₀ (sub_pos.mpr high)).1 (lb.trans (top i))
    linarith

/-- A row certificate prices every lottery on the rows, including mixtures
which have positive weight on individually cap-violating implementations. -/
theorem mixed_cap_support {I : Type*} [Fintype I] (r J q : I → ℝ)
    (cap V price : ℝ) (hq : ∀ i, 0 ≤ q i) (mass : ∑ i, q i = 1)
    (rows : ∀ i, V ≤ J i + price*(r i-cap)) :
    V ≤ (∑ i, q i * J i) + price*((∑ i, q i * r i)-cap) := by
  classical
  have expand (i : I) : q i * (J i + price*(r i-cap)) =
      q i * J i + price*(q i*r i) - (price*cap)*q i := by ring
  calc
    V = ∑ i, q i * V := by rw [← Finset.sum_mul, mass, one_mul]
    _ ≤ ∑ i, q i * (J i + price*(r i-cap)) :=
      Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (rows i) (hq i)
    _ = _ := by
      simp_rw [expand]
      rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
          ← Finset.mul_sum, mass]
      ring


end GTAO.FinalForm
