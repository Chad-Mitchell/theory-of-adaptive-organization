/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Open-items note, `theory/open-items-2026-12-05/NOTE.md`. Lean covers only the scalar lemmas stated here.
-/
module

public import Mathlib

@[expose] public section

/- Finite-design proof certificates. The legal actions, screening, statistical
   errors and existence of minimizers are hypotheses, not derived by this file. -/
namespace GTAO.Synthesis2

theorem rectangular_min {A B : Type*} (f : A → ℝ) (g : B → ℝ) (a : A) (b : B)
    (ha : ∀ a', f a ≤ f a') (hb : ∀ b', g b ≤ g b') (q : A × B) :
    f a + g b ≤ f q.1 + g q.2 :=
  add_le_add (ha _) (hb _)

theorem message_refines_task_rows {U Z M Y : Type*}
    (task : U → Z → Y) (enc : U → M) (dec : M → Z → Y)
    (correct : ∀ u z, dec (enc u) z = task u z) {u v : U}
    (hm : enc u = enc v) : ∀ z, task u z = task v z := by
  intro z
  rw [← correct u z, ← correct v z, hm]

theorem rows_compose {A B Z Y : Type*} (f : A → B → Z → Y)
    {a a' : A} {b b' : B}
    (ha : ∀ j z, f a j z = f a' j z) (hb : ∀ i z, f i b z = f i b' z) :
    ∀ z, f a b z = f a' b' z :=
  fun z => (ha b z).trans (hb a' z)

theorem surrogate_regret {A : Type*} (realBill surrogate : A → ℝ)
    {a b : A} {e : ℝ} (choose : surrogate a ≤ surrogate b)
    (upper : realBill a ≤ surrogate a + e) (lower : surrogate b ≤ realBill b + e) :
    realBill a - realBill b ≤ 2 * e := by linarith

theorem diagnostic_break_even (fee : ℝ) :
    (7 : ℝ) / 16 + fee < 11 / 16 ↔ fee < 1 / 4 := by
  constructor <;> intro h <;> linarith

theorem fixed_fee_screen {last singleton price : ℝ}
    (optimal : price ≤ last) (diminishing : last ≤ singleton) :
    price ≤ singleton := optimal.trans diminishing

end GTAO.Synthesis2

end
