/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Gbit additivity: `theory/gbit-additivity-2026-11-29/RESULTS.md` (preregistration `PREREG.md` there).
The GPT-specific step of Wootters' additivity argument (PREREG §2), in abstract form: a composite
measurement, evaluated on product states (so bilinear in the two factors), sliced with a fixed state of one
copy, is a measurement of the other copy; averaging the fixed state commutes with the slice; and the final
bookkeeping of the chain rule. The chain rule of mutual information itself is not formalized.
-/
module

public import Mathlib

@[expose] public section

namespace GTAO.GbitAdditivity

open Finset

variable {VA VB : Type*} [AddCommGroup VA] [Module ℝ VA] [AddCommGroup VB] [Module ℝ VB]

/-- A composite measurement with outcomes `μ`, evaluated on product states: each outcome is bilinear in the
two factors, nonnegative on product states and the outcomes sum to one on product states. -/
structure ProductMeasurement (μ : Type*) [Fintype μ] (ΩA : Set VA) (ΩB : Set VB) where
  e : μ → VA →ₗ[ℝ] VB →ₗ[ℝ] ℝ
  nonneg : ∀ m, ∀ a ∈ ΩA, ∀ b ∈ ΩB, 0 ≤ e m a b
  total : ∀ a ∈ ΩA, ∀ b ∈ ΩB, ∑ m, e m a b = 1

/-- Slicing with a fixed state `a` of copy 1 gives a measurement of copy 2: linear, nonnegative on its
states, and normalized. -/
theorem slice_right {μ : Type*} [Fintype μ] {ΩA : Set VA} {ΩB : Set VB}
    (M : ProductMeasurement μ ΩA ΩB) {a : VA} (ha : a ∈ ΩA) :
    (∀ m, ∀ b ∈ ΩB, 0 ≤ M.e m a b) ∧ (∀ b ∈ ΩB, ∑ m, M.e m a b = 1) :=
  ⟨fun m b hb => M.nonneg m a ha b hb, fun b hb => M.total a ha b hb⟩

/-- Slicing with a fixed state `b` of copy 2 gives a measurement of copy 1. -/
theorem slice_left {μ : Type*} [Fintype μ] {ΩA : Set VA} {ΩB : Set VB}
    (M : ProductMeasurement μ ΩA ΩB) {b : VB} (hb : b ∈ ΩB) :
    (∀ m, ∀ a ∈ ΩA, 0 ≤ M.e m a b) ∧ (∀ a ∈ ΩA, ∑ m, M.e m a b = 1) :=
  ⟨fun m a ha => M.nonneg m a ha b hb, fun a ha => M.total a ha b hb⟩

/-- Averaging the second copy over the prior commutes with the slice: the joint distribution of `W₁` and the
outcome is the slice at the barycentre. -/
theorem average_slice {μ ι : Type*} [Fintype μ] {ΩA : Set VA} {ΩB : Set VB}
    (M : ProductMeasurement μ ΩA ΩB) (s : Finset ι) (p : ι → ℝ) (ω : ι → VB) (m : μ) (a : VA) :
    ∑ w ∈ s, p w * M.e m a (ω w) = M.e m a (∑ w ∈ s, p w • ω w) := by
  simp [map_sum, map_smul, smul_eq_mul]

/-- The bookkeeping that ends the argument: if `I(W₁W₂;M) = I(W₁;M) + Σ p(w₁) I(W₂;M | W₁=w₁)`, each
term is at most `c`, and `p` is a probability vector, then `I(W₁W₂;M) ≤ 2c`. -/
theorem chain_bound {ι : Type*} (s : Finset ι) (p I2 : ι → ℝ) (I12 I1 c : ℝ)
    (hchain : I12 = I1 + ∑ w ∈ s, p w * I2 w) (h1 : I1 ≤ c) (h2 : ∀ w ∈ s, I2 w ≤ c)
    (hp : ∀ w ∈ s, 0 ≤ p w) (hsum : ∑ w ∈ s, p w = 1) : I12 ≤ 2 * c := by
  have : ∑ w ∈ s, p w * I2 w ≤ ∑ w ∈ s, p w * c :=
    sum_le_sum fun w hw => mul_le_mul_of_nonneg_left (h2 w hw) (hp w hw)
  rw [← sum_mul, hsum, one_mul] at this
  linarith

end GTAO.GbitAdditivity
