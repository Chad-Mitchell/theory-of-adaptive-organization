/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Mission 9 universal floor, `theory/universal-floor-2026-12-05/`. Lean covers only the lemmas stated here.
-/
module

public import GTAO.FiniteFloorPairwise
public import Mathlib.Tactic

@[expose] public section

namespace GTAO.Universal
open scoped BigOperators

/-- Data processing for full-read flux KL under a rectangular partition (the
    fibers can represent additional hidden memory labels), on positive distributions.
    No assertion about making every loss-optimal channel by finite rates. -/
theorem coarse_KL {α β : Type*} [Fintype α] [Fintype β]
    (p q : α → β → ℝ) (hp : ∀ i j, 0 < p i j) (hq : ∀ i j, 0 < q i j) :
    (∑ i, (∑ j, p i j) * Real.log ((∑ j, p i j)/(∑ j, q i j))) ≤
      ∑ i, ∑ j, p i j * Real.log (p i j/q i j) := by
  apply Finset.sum_le_sum
  intro i _
  exact FiniteFloor.log_sum_le Finset.univ (fun j _ => hp i j) (fun j _ => hq i j)

/-- The free fast routing edge of NETWORK-FLOOR has vanishing EP at fixed
    nonnegative current, with explicit bound J²/t. Orient to make J≥0. -/
theorem fast_edge (J t : ℝ) (hJ : 0 ≤ J) (ht : 0 < t) :
    ((t+J)-t)*Real.log ((t+J)/t) ≤ J^2/t := by
  have hr : 0 < (t+J)/t := div_pos (by linarith) ht
  have h := Real.log_le_sub_one_of_pos hr
  have hid : (t+J)/t-1 = J/t := by field_simp; ring
  rw [hid] at h
  calc
    _ = J * Real.log ((t+J)/t) := by ring
    _ ≤ J * (J/t) := mul_le_mul_of_nonneg_left h hJ
    _ = _ := by ring

/-- On the noise-equilibrium face, positive absolute confidence m and
    informative but imperfect transmission b=1-2e yield the strict separation
    F_y<F. Reflection gives the same scalar formula with |2u-1|. -/
theorem xor_face (b m r : ℝ) (hb : 0 < b) (hb' : b < 1)
    (hm : 0 < m) (hm' : m < 1) (hr : 0 < r) :
    r*m*(b*Real.log ((1+b*m)/(1-b*m))) <
      r*m*Real.log ((1+m)/(1-m)) := by
  have hbm : 0 < b*m := mul_pos hb hm
  have hlt : b*m < m := by nlinarith [mul_pos (sub_pos.mpr hb') hm]
  have hd : 0 < 1-b*m := by linarith
  have he : 0 < 1-m := by linarith
  have ha : 1 < (1+b*m)/(1-b*m) := by
    apply (lt_div_iff₀ hd).mpr
    linarith
  have hrat : (1+b*m)/(1-b*m) < (1+m)/(1-m) := by
    apply (div_lt_div_iff₀ hd he).mpr
    nlinarith only [hlt]
  have hlog := Real.log_lt_log (lt_trans zero_lt_one ha) hrat
  have hscale := mul_lt_mul_of_pos_right hb' (Real.log_pos ha)
  apply mul_lt_mul_of_pos_left _ (mul_pos hr hm)
  linarith

end GTAO.Universal

end
