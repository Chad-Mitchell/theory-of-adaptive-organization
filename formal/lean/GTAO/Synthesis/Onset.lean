/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Unified design note, `theory/unified-2026-12-05/NOTE.md`. Lean covers only the scalar lemmas stated here.
-/
module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Linarith

@[expose] public section

/-! Strict improvement for an arbitrary menu of positive-gain alternatives.
    The real GLB is supplied; the empty menu and infinite threshold are handled
    in the note, as are the curvature and physical hypotheses. -/
namespace GTAO.Synthesis

theorem onset_iff {ι : Type*} (cost gain : ι → ℝ) (w t : ℝ)
    (hg : ∀ i, 0 < gain i)
    (ht : IsGLB (Set.range (fun i => cost i / gain i)) t) :
    (∃ i, cost i < w * gain i) ↔ t < w := by
  constructor
  · rintro ⟨i, hi⟩
    exact (ht.1 ⟨i, rfl⟩).trans_lt ((div_lt_iff₀ (hg i)).2 hi)
  · intro h
    by_contra hn
    push Not at hn
    have hw : w ≤ t := ht.2 (by
      rintro _ ⟨i, rfl⟩
      exact (le_div_iff₀ (hg i)).2 (hn i))
    exact (not_lt_of_ge hw) h

end GTAO.Synthesis

end
