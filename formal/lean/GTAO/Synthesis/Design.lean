/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Unified design note, `theory/unified-2026-12-05/NOTE.md`. Lean covers only the scalar lemmas stated here.
-/
module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-! Scalar and finite-sum parts of the unified design note. No probability model,
    selection dynamics, coupling construction or quantum theorem is assumed proved here. -/
namespace GTAO.Synthesis
open scoped BigOperators

/-- Exact comparison of *jointly realizable* policies in the given menu. -/
theorem replacement_iff {P : Type*} (feasible : P → Prop) (c d : P → ℝ)
    (w : ℝ) (u : P) :
    (∀ v, feasible v → c u + w * d u ≤ c v + w * d v) ↔
    (∀ v, feasible v → w * (d u - d v) ≤ c v - c u) := by
  constructor <;> intro H v hv <;> have h := H v hv <;> linarith only [h]

/-- If the same action is Bayes-optimal at each posterior, its total regret is zero;
    conversely, zero total implies zero posterior regret on positive-weight support. -/
theorem zero_value_iff {ι : Type*} (s : Finset ι) (p gap : ι → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hg : ∀ i ∈ s, 0 ≤ gap i) :
    (∑ i ∈ s, p i * gap i) = 0 ↔ (∀ i ∈ s, gap i = 0) := by
  constructor
  · intro h i hi
    have hle : p i * gap i ≤ ∑ j ∈ s, p j * gap j :=
      Finset.single_le_sum (f := fun j => p j * gap j)
        (fun j hj => mul_nonneg (hp j hj).le (hg j hj)) hi
    rw [h] at hle
    by_contra hn
    exact (not_lt_of_ge hle) (mul_pos (hp i hi) (lt_of_le_of_ne (hg i hi) (Ne.symm hn)))
  · intro h
    exact Finset.sum_eq_zero (fun i hi => by rw [h i hi, mul_zero])

/-- Turn conditional interface agreement bounds into a finite product bound.
    The coupling supplying `hstep` is the paper argument. -/
theorem prefix_agreement (a q : ℕ → ℝ) (h0 : a 0 = 1) (hq : ∀ n, 0 ≤ q n)
    (hstep : ∀ n, a n * q n ≤ a (n+1)) (n : ℕ) :
    (∏ i ∈ Finset.range n, q i) ≤ a n := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [Finset.prod_range_succ]
    exact (mul_le_mul_of_nonneg_right ih (hq n)).trans (hstep n)

end GTAO.Synthesis

end
