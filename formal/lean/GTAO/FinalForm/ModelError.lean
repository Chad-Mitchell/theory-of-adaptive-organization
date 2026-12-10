/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Model error: the true capped optimum lies between the model optimum at a loosened cap
(minus the cost error) and a model witness safe at a tightened cap (plus the cost error).
The errors must hold for every legal plan, not only the plan that was run.
-/
module

public import Mathlib

@[expose] public section
open scoped BigOperators

namespace GTAO.FinalForm

/-- Lower bracket. `V` is any lower bound on modeled cost among plans whose modeled risk is at
most `cap + dr`. Then every truly safe plan truly costs at least `V - dJ`. -/
theorem model_error_lower {U : Type*} (J Jt r rt : U → ℝ) (cap dJ dr V : ℝ)
    (hJ : ∀ u, |J u - Jt u| ≤ dJ) (hr : ∀ u, |r u - rt u| ≤ dr)
    (hV : ∀ u, r u ≤ cap + dr → V ≤ J u) :
    ∀ u, rt u ≤ cap → V - dJ ≤ Jt u := by
  intro u hu
  have h1 := (abs_le.mp (hr u)).2
  have h2 := (abs_le.mp (hJ u)).2
  have := hV u (by linarith)
  linarith

/-- Upper bracket. A plan whose modeled risk is at most `cap - dr` is truly safe and truly
costs at most its modeled cost plus `dJ`. -/
theorem model_error_upper {U : Type*} (J Jt r rt : U → ℝ) (cap dJ dr : ℝ)
    (hJ : ∀ u, |J u - Jt u| ≤ dJ) (hr : ∀ u, |r u - rt u| ≤ dr)
    (u : U) (hu : r u ≤ cap - dr) : rt u ≤ cap ∧ Jt u ≤ J u + dJ := by
  have h1 := (abs_le.mp (hr u)).1
  have h2 := (abs_le.mp (hJ u)).1
  constructor <;> linarith

/-- Uniform errors on deterministic plans carry over to every finite lottery over them,
with the same error. -/
theorem model_error_mixture {I : Type*} [Fintype I] (J Jt q : I → ℝ) (dJ : ℝ)
    (hq : ∀ i, 0 ≤ q i) (mass : ∑ i, q i = 1) (hJ : ∀ i, |J i - Jt i| ≤ dJ) :
    |∑ i, q i * J i - ∑ i, q i * Jt i| ≤ dJ := by
  rw [← Finset.sum_sub_distrib]
  calc |∑ i, (q i * J i - q i * Jt i)| ≤ ∑ i, |q i * J i - q i * Jt i| :=
        Finset.abs_sum_le_sum_abs _ _
    _ = ∑ i, q i * |J i - Jt i| := by
        apply Finset.sum_congr rfl; intro i _
        rw [← mul_sub, abs_mul, abs_of_nonneg (hq i)]
    _ ≤ ∑ i, q i * dJ := by
        apply Finset.sum_le_sum; intro i _
        exact mul_le_mul_of_nonneg_left (hJ i) (hq i)
    _ = dJ := by rw [← Finset.sum_mul, mass, one_mul]

/-- Total-variation step: for two probability vectors on a finite path set and a score with
values in `[lo, hi]`, the expectations differ by at most `(hi - lo)` times half the
L1 distance. -/
theorem tv_expectation {Ω : Type*} [Fintype Ω] (p q f : Ω → ℝ) (lo hi : ℝ)
    (hp : ∑ w, p w = 1) (hq : ∑ w, q w = 1)
    (hf : ∀ w, lo ≤ f w ∧ f w ≤ hi) :
    |∑ w, p w * f w - ∑ w, q w * f w| ≤ (hi - lo) * ((∑ w, |p w - q w|) / 2) := by
  set c := (lo + hi) / 2
  have shift : ∑ w, p w * f w - ∑ w, q w * f w = ∑ w, (p w - q w) * (f w - c) := by
    have e : ∀ w, (p w - q w) * (f w - c) = p w * f w - q w * f w - (p w - q w) * c :=
      fun w => by ring
    simp only [e, Finset.sum_sub_distrib, ← Finset.sum_mul, hp, hq]; ring
  rw [shift]
  calc |∑ w, (p w - q w) * (f w - c)| ≤ ∑ w, |(p w - q w) * (f w - c)| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ w, |p w - q w| * ((hi - lo) / 2) := by
        apply Finset.sum_le_sum; intro w _
        rw [abs_mul]
        apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
        obtain ⟨a, b⟩ := hf w
        have hc : c = (lo + hi) / 2 := rfl
        rw [abs_le]; constructor <;> linarith
    _ = (hi - lo) * ((∑ w, |p w - q w|) / 2) := by rw [← Finset.sum_mul]; ring

end GTAO.FinalForm
