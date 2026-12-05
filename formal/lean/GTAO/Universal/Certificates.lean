/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Mission 9 universal floor, `theory/universal-floor-2026-12-05/`. Lean covers only the lemmas stated here.
-/
module

public import Mathlib.Algebra.Order.BigOperators.Ring.Finset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/- Finite arithmetic components only. This file does not model a controller,
   prove CTMC realizability, or identify an observation charge with information. -/
namespace GTAO.Universal
open scoped BigOperators

/-- Simplex arithmetic conditional on the given loss polynomial; not the
    operational reduction from adaptive fair-bit reads to that polynomial. -/
theorem tariff_converse (p₀ p₁ p₂ : ℝ)
    (h₀ : 0 ≤ p₀) (h₁ : 0 ≤ p₁) (h₂ : 0 ≤ p₂) (hs : p₀ + p₁ + p₂ = 1) :
    ((2*p₀ + p₁)/4 ≤ 1/4 → 1 ≤ p₁ + 2*p₂ ∧ 1 ≤ p₁ + 3*p₂) ∧
    ((2*p₀ + p₁)/4 ≤ 0 → p₁ + 2*p₂ = 2 ∧ p₁ + 3*p₂ = 3) := by
  constructor <;> intro hd <;> constructor <;> linarith

noncomputable def ledger (p₀ p₁ p₂ : ℝ) : ℝ × ℝ × ℝ :=
  ((2*p₀+p₁)/4, p₁+2*p₂, p₁+3*p₂)

theorem tariff_witnesses :
    ledger 0 1 0 = (1/4, 1, 1) ∧ ledger 0 0 1 = (0, 2, 3) := by
  norm_num [ledger]

theorem no_constant_exchange : ¬ ∃ (r : ℝ), 1 * r = 1 ∧ 2 * r = 3 := by
  rintro ⟨r, h₁, h₂⟩
  linarith

/-- A bound on each use composes across a finite experiment. -/
theorem aggregate_price {ι : Type*} (s : Finset ι) (I c : ι → ℝ) (K : ℝ)
    (h : ∀ i ∈ s, I i ≤ K * c i) :
    ∑ i ∈ s, I i ≤ K * ∑ i ∈ s, c i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum h

/-- In/out balance cancels a single potential even when separate readings do not. -/
theorem cancel_potential {α : Type*} [Fintype α] (j : α → α → ℝ) (g : α → ℝ)
    (balanced : ∀ i, ∑ k, j i k = ∑ k, j k i) :
    (∑ i, ∑ k, j i k * (g k - g i)) = 0 := by
  simp only [mul_sub, Finset.sum_sub_distrib]
  apply sub_eq_zero.mpr
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.sum_mul, ← Finset.sum_mul, balanced i]

/-- The sharp range-only bound on the relative variance of a positive tilt,
    in denominator-cleared form. The domain assumptions enter when dividing. -/
theorem tilt_square (a b t : ℝ) :
    4*a*b*((b-t)*(t-a)) ≤ (b-a)^2*t^2 := by
  nlinarith only [sq_nonneg ((a+b)*t-2*a*b)]

/-- Exact relative-variance upper bound from a finite positive interval. -/
theorem tilt_variance {ι : Type*} (s : Finset ι) (p d : ι → ℝ) (a b t : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hd : ∀ i ∈ s, a ≤ d i ∧ d i ≤ b)
    (hab : 0 ≤ a * b) (hs : ∑ i ∈ s, p i = 1) (ht : ∑ i ∈ s, p i * d i = t) :
    4*a*b*((∑ i ∈ s, p i * d i ^ 2)-t^2) ≤ (b-a)^2*t^2 := by
  have h : ∀ i ∈ s, p i * d i^2 ≤
      (a+b)*(p i * d i) - (a*b)*p i := by
    intro i hi
    have hprod := mul_nonneg (hp i hi)
      (mul_nonneg (sub_nonneg.mpr (hd i hi).1) (sub_nonneg.mpr (hd i hi).2))
    nlinarith only [hprod]
  have hsum := Finset.sum_le_sum h
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ht, hs] at hsum
  have he : (∑ i ∈ s, p i*d i^2)-t^2 ≤ (b-t)*(t-a) := by linarith
  calc
    _ ≤ 4*a*b*((b-t)*(t-a)) := mul_le_mul_of_nonneg_left he (by linarith)
    _ ≤ _ := tilt_square a b t

end GTAO.Universal

end
