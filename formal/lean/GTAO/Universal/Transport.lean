/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Mission 9 universal floor, `theory/universal-floor-2026-12-05/`. Lean covers only the lemmas stated here.
-/
module

public import GTAO.FiniteFloorPairwise
public import Mathlib.Tactic

@[expose] public section

/- Positive finite arrays. These lemmas use the project's actual log-sum proof.
   The one-step projection is the local KL identity iterated on a causal tree. -/
namespace GTAO.Universal
open scoped BigOperators

theorem merge_rate_pairs {ι : Type*} (s : Finset ι) (a b : ι → ℝ) (A B : ℝ)
    (ha : ∀ i ∈ s, 0 < a i) (hb : ∀ i ∈ s, 0 < b i) (hA : 0 ≤ A) (hB : 0 ≤ B) :
    (A*(∑ i ∈ s, a i)-B*(∑ i ∈ s, b i)) *
        Real.log ((∑ i ∈ s, a i)/(∑ i ∈ s, b i)) ≤
      ∑ i ∈ s, (A*a i-B*b i)*Real.log (a i/b i) := by
  have f := mul_le_mul_of_nonneg_left (FiniteFloor.log_sum_le s ha hb) hA
  have g := mul_le_mul_of_nonneg_left (FiniteFloor.log_sum_le s hb ha) hB
  have flip (x y : ℝ) : Real.log (y/x) = -Real.log (x/y) := by
    rw [← Real.log_inv, inv_div]
  rw [flip] at g
  have regroup : ∀ i ∈ s, (A*a i-B*b i)*Real.log (a i/b i) =
      A*(a i*Real.log (a i/b i))+B*(b i*Real.log (b i/a i)) := by
    intro i _
    rw [flip (a i) (b i)]
    ring
  rw [Finset.sum_congr rfl regroup, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum]
  linarith

/-- Every realizing arc's adjusted current has its prescribed traffic. -/
theorem atom_traffic (w qi qj v u mi mj : ℝ) (hi : mi ≠ 0) (hj : mj ≠ 0) :
    w * ((mi*qi)*(v*u/mi) - (mj*qj)*(v/mj)) = v*(w*(u*qi-qj)) := by
  field_simp

/-- Splitting a column into nonnegative generating rays is actually linear
    (the identity itself needs no nonnegativity). -/
theorem split_column {ι : Type*} (s : Finset ι) (d w : ι → ℝ) (u qi qj : ℝ) :
    (∑ i ∈ s, d i*w i)*(u*qi-qj) = ∑ i ∈ s, d i*(w i*(u*qi-qj)) := by
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- KL on a joint probability factors into a marginal term and an expected
    conditional term on a positive finite two-level tree. No stationarity. -/
theorem path_chain {α β : Type*} [Fintype α] [Fintype β]
    (p q : α → ℝ) (k b : α → β → ℝ)
    (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 < q i)
    (hk : ∀ i j, 0 < k i j) (hb : ∀ i j, 0 < b i j)
    (hs : ∀ i, ∑ j, k i j = 1) :
    (∑ i, ∑ j, p i*k i j*Real.log ((p i*k i j)/(q i*b i j))) =
      (∑ i, p i*Real.log (p i/q i)) +
      ∑ i, p i* ∑ j, k i j*Real.log (k i j/b i j) := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  have ht (j : β) : p i*k i j*Real.log ((p i*k i j)/(q i*b i j)) =
      (p i*Real.log (p i/q i))*k i j+p i*(k i j*Real.log (k i j/b i j)) := by
    rw [mul_div_mul_comm, Real.log_mul (ne_of_gt (div_pos (hp i) (hq i)))
      (ne_of_gt (div_pos (hk i j) (hb i j)))]
    ring
  simp_rw [ht, Finset.sum_add_distrib, ← Finset.mul_sum, hs, mul_one]

end GTAO.Universal

end
