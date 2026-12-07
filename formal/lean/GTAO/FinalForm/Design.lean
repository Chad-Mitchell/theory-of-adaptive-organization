import Mathlib.Data.Set.Finite.Lemmas
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-! Finite design: the menu contains implementations, not unimplemented
bit/charge pairs. The cap is tested on the same row as the objective. -/

namespace GTAO.FinalForm

theorem finite_cap_optimum {U : Type*} (menu : Set U) (hm : menu.Finite)
    (cost loss risk : U → ℝ) (w cap : ℝ)
    (ok : ∃ u ∈ menu, risk u ≤ cap) :
    ∃ u ∈ menu, risk u ≤ cap ∧ ∀ v ∈ menu, risk v ≤ cap →
      cost u + w * loss u ≤ cost v + w * loss v := by
  let s : Set U := {u | u ∈ menu ∧ risk u ≤ cap}
  have hs : s.Finite := hm.subset (fun _ h => h.1)
  obtain ⟨x, hx, hr⟩ := ok
  obtain ⟨u, hu, best⟩ := Set.exists_min_image s (fun v => cost v + w * loss v)
    hs ⟨x, hx, hr⟩
  exact ⟨u, hu.1, hu.2, fun v hv hrv => best v ⟨hv, hrv⟩⟩

/-- Weak ordering of achieved optimal values on nested risk-feasible sets. -/
theorem restriction_value {U : Type*} (small large : Set U) (sub : small ⊆ large)
    (J : U → ℝ) {vBig vSmall : ℝ}
    (big : IsLeast (J '' large) vBig) (little : IsLeast (J '' small) vSmall) :
    vBig ≤ vSmall := by
  obtain ⟨u, hu, eq⟩ := little.1
  exact big.2 ⟨u, sub hu, eq⟩

/-- H3: once conditional downstream costs and feasible actions are specified,
the independent branch minimizers realize the best contingent cost, including fee. -/
theorem probe_two_reports {A : Type*} (s : Set A) (hs : s.Finite) (hne : s.Nonempty)
    (j₀ j₁ : A → ℝ) (p fee : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1) :
    ∃ a ∈ s, ∃ b ∈ s, ∀ x ∈ s, ∀ y ∈ s,
      fee + p * j₀ a + (1 - p) * j₁ b ≤ fee + p * j₀ x + (1 - p) * j₁ y := by
  obtain ⟨a, ha, minA⟩ := Set.exists_min_image s j₀ hs hne
  obtain ⟨b, hb, minB⟩ := Set.exists_min_image s j₁ hs hne
  refine ⟨a, ha, b, hb, ?_⟩
  intro x hx y hy
  exact add_le_add (add_le_add_right (mul_le_mul_of_nonneg_left (minA x hx) hp) fee)
    (mul_le_mul_of_nonneg_left (minB y hy) (sub_nonneg.mpr hq))

/-- H4: a two-level terminal loss orders policies exactly by ruin probability. -/
theorem survival_loss_order (alive ruined r₁ r₂ : ℝ) (h : alive < ruined) :
    (1-r₁)*alive + r₁*ruined ≤ (1-r₂)*alive + r₂*ruined ↔ r₁ ≤ r₂ := by
  constructor
  · intro order
    by_contra! hrev
    nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hrev)]
  · intro order
    nlinarith [mul_nonneg (sub_nonneg.mpr h.le) (sub_nonneg.mpr order)]

#print axioms finite_cap_optimum
#print axioms restriction_value
#print axioms probe_two_reports
#print axioms survival_loss_order

end GTAO.FinalForm
