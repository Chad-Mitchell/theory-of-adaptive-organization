/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Open-items note, `theory/open-items-2026-12-05/NOTE.md`. Lean covers only the scalar lemmas stated here.
-/
module

public import Mathlib

@[expose] public section

namespace GTAO.Synthesis2

/-- Take M to be the *attained* record alphabet. The task index is available
    to the decoder, but not the encoder. No probability or price assumption. -/
theorem late_query_decoder_iff {X T M Y : Type*} (f : X → T → Y) (enc : X → M)
    (onto : Function.Surjective enc) :
    (∃ dec : M → T → Y, ∀ x t, dec (enc x) t = f x t) ↔
      (∀ x y, enc x = enc y → ∀ t, f x t = f y t) := by
  constructor
  · rintro ⟨dec, h⟩ x y hm t
    rw [← h x t, ← h y t, hm]
  · intro rows
    refine ⟨fun m t => f (Classical.choose (onto m)) t, ?_⟩
    intro x t
    exact rows _ x (Classical.choose_spec (onto (enc x))) t

theorem cache_payback_iff (setup horizon upkeep needRate rebuild : ℝ) :
    setup + horizon * upkeep < horizon * (needRate * rebuild) ↔
    setup < horizon * (needRate * rebuild - upkeep) := by
  rw [mul_sub]
  constructor <;> intro h <;> linarith

end GTAO.Synthesis2

end
