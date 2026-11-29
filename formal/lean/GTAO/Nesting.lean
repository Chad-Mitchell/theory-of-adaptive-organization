/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Lean 4 algebra lemmas for theory/nesting-2026-11-28/NESTING.md.
-/
module

public import Mathlib.Algebra.Order.Archimedean.Real.Basic
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Data.Fintype.Sum
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Positivity
public import Mathlib.Analysis.SpecialFunctions.Exp

/-!
# Nesting: algebra lemmas

Four pieces of the nested co-adaptation theorem that are pure algebra.  They
are labelled PROVED (in-model, Lean) in NESTING.md; the theorem statements that
use them (N1 gluing, N2 top-down hierarchy, N3 fold, N6 monotone transfer) are
written there in prose and checked numerically, not in this file.

* `glue_potential`: `U` moves with potential `P`, `Y` moves with potential `Q`
  (as in NESTING.md N1). If `P - Q = c(u) - d(y)`, then `Φ = P + d(y) = Q + c(u)`
  is a potential for both: `Φ - P = d(y)` does not depend on `u`, and
  `Φ - Q = c(u)` does not depend on `y` (the gluing lemma).
* `gibbs_mass_bound`: on a finite menu, a point whose potential exceeds the minimum
  by at least `Δ` has Gibbs mass at most `exp(-γ Δ)` (the finite form of the
  concentration step, NESTING.md N2b).
* `nested_share_product` and `nested_share_sum`: the stake share of a member
  inside a team inside a parent is the product of the two shares, and the
  shares of the team's members add to the team's share.
* `share_gap_identity`: the exact cost of a stake-share mismatch factor `x`
  is `c F* (x-1)^2 / x`, zero iff `x = 1`.
* `monotone_transfer`: a modulus-`m` monotone map on a sum type, restricted
  to the points where the second block vanishes, is modulus-`m` monotone on
  the first block (the finite Schur / partial-minimization transfer).
-/

@[expose] public section

open Finset

/-- Gluing lemma.  `P` is the potential of the `U` moves, `Q` of the `Y` moves.  If
`P - Q = c(u) - d(y)` everywhere then `Φ u y = P u y + d y` has the `u`-differences
of `P` and the `y`-differences of `Q`. -/
lemma glue_potential {U Y : Type*} (P Q : U → Y → ℝ) (c : U → ℝ) (d : Y → ℝ)
    (h : ∀ u y, P u y - Q u y = c u - d y) :
    (∀ u u' y, (P u' y + d y) - (P u y + d y) = P u' y - P u y) ∧
    (∀ u y y', (P u y' + d y') - (P u y + d y) = Q u y' - Q u y) := by
  refine ⟨fun u u' y => by ring, fun u y y' => ?_⟩
  have h1 := h u y
  have h2 := h u y'
  linarith

/-- Both descriptions of `Φ` agree: `P + d = Q + c`. -/
lemma glue_potential_eq {U Y : Type*} (P Q : U → Y → ℝ) (c : U → ℝ) (d : Y → ℝ)
    (h : ∀ u y, P u y - Q u y = c u - d y) (u : U) (y : Y) :
    P u y + d y = Q u y + c u := by
  have := h u y
  linarith

/-- Nested stake share: member `w_j` of a team of total stake `W_T` inside a
parent of total stake `W` has share `(W_T / W) * (w_j / W_T) = w_j / W`. -/
lemma nested_share_product (w W_T W : ℝ) (hT : W_T ≠ 0) (hW : W ≠ 0) :
    (W_T / W) * (w / W_T) = w / W := by
  field_simp

/-- The shares of the team's members add to the team's share. -/
lemma nested_share_sum {ι : Type*} [Fintype ι] (w : ι → ℝ) (W : ℝ) :
    ∑ j, w j / W = (∑ j, w j) / W := by
  rw [Finset.sum_div]

/-- Exact cost of a share-mismatch factor `x`: with `W q = 2 c F*²` (the
stationarity of `c F + W q / (2 F)` at `F*`), the cost at `x F*` minus the cost
at `F*` is `c F* (x-1)² / x`. -/
lemma share_gap_identity (c Fs q W x : ℝ) (hc : 0 < c) (hF : 0 < Fs) (hx : 0 < x)
    (hs : W * q = 2 * c * Fs ^ 2) :
    (c * (x * Fs) + W * q / (2 * (x * Fs))) - (c * Fs + W * q / (2 * Fs))
      = c * Fs * (x - 1) ^ 2 / x := by
  rw [hs]
  field_simp
  ring

/-- The gap is nonnegative and zero iff `x = 1`. -/
lemma share_gap_nonneg (c Fs x : ℝ) (hc : 0 < c) (hF : 0 < Fs) (hx : 0 < x) :
    0 ≤ c * Fs * (x - 1) ^ 2 / x := by positivity

lemma share_gap_eq_zero_iff (c Fs x : ℝ) (hc : 0 < c) (hF : 0 < Fs) (hx : 0 < x) :
    c * Fs * (x - 1) ^ 2 / x = 0 ↔ x = 1 := by
  constructor
  · intro h
    have hcF : c * Fs ≠ 0 := by positivity
    rw [div_eq_zero_iff] at h
    rcases h with h | h
    · rcases mul_eq_zero.mp h with h | h
      · exact absurd h hcF
      · have : x - 1 = 0 := pow_eq_zero_iff (by norm_num) |>.mp h
        linarith
    · exact absurd h hx.ne'
  · intro h; subst h; simp

/-- Monotone transfer through the fold (finite Schur / partial minimization
step).  `F` has modulus `m ≥ 0` on `ι ⊕ κ → ℝ`; at two points where the
`κ`-block of `F` vanishes, the `ι`-block difference has modulus `m` too. -/
lemma monotone_transfer {ι κ : Type*} [Fintype ι] [Fintype κ] (m : ℝ) (hm : 0 ≤ m)
    (F : (ι ⊕ κ → ℝ) → (ι ⊕ κ → ℝ))
    (hmono : ∀ z z', m * ∑ i, (z i - z' i) ^ 2 ≤ ∑ i, (z i - z' i) * (F z i - F z' i))
    (z z' : ι ⊕ κ → ℝ)
    (hz : ∀ j, F z (Sum.inr j) = 0) (hz' : ∀ j, F z' (Sum.inr j) = 0) :
    m * ∑ i, (z (Sum.inl i) - z' (Sum.inl i)) ^ 2
      ≤ ∑ i, (z (Sum.inl i) - z' (Sum.inl i)) * (F z (Sum.inl i) - F z' (Sum.inl i)) := by
  have h := hmono z z'
  rw [Fintype.sum_sum_type, Fintype.sum_sum_type] at h
  have h0 : ∑ j, (z (Sum.inr j) - z' (Sum.inr j)) * (F z (Sum.inr j) - F z' (Sum.inr j)) = 0 := by
    apply Finset.sum_eq_zero
    intro j _
    rw [hz j, hz' j]; ring
  have h1 : 0 ≤ ∑ j, (z (Sum.inr j) - z' (Sum.inr j)) ^ 2 :=
    Finset.sum_nonneg (fun j _ => sq_nonneg _)
  rw [h0] at h
  nlinarith [mul_nonneg hm h1]

/-- Weighted-potential step for a shared-driver game.  With `R f = Σ c_i f_i` and
cost `J_k f = e R(f) + w_k g(Σ f_i)` (the same `e` for every party `k`), the
function `Φ f = Σ_i (e c_i / w_i) f_i + g(Σ f_i)` satisfies
`J_k(f[k := x]) - J_k(f) = w_k (Φ(f[k := x]) - Φ(f))`: a weighted exact
potential with weights `w_k`, for any shares `e`. -/
lemma shared_driver_weighted_potential {ι : Type*} [Fintype ι] [DecidableEq ι]
    (e : ℝ) (w c : ι → ℝ) (hw : ∀ i, w i ≠ 0) (g : ℝ → ℝ) (f : ι → ℝ) (k : ι) (x : ℝ) :
    (e * ∑ i, c i * Function.update f k x i + w k * g (∑ i, Function.update f k x i))
      - (e * ∑ i, c i * f i + w k * g (∑ i, f i))
    = w k * ((∑ i, (e * c i / w i) * Function.update f k x i
                + g (∑ i, Function.update f k x i))
              - (∑ i, (e * c i / w i) * f i + g (∑ i, f i))) := by
  have key : ∀ a : ι → ℝ, ∑ i, a i * Function.update f k x i
      = ∑ i, a i * f i + a k * (x - f k) := by
    intro a
    have : ∀ i, a i * Function.update f k x i
        = a i * f i + (if i = k then a k * (x - f k) else 0) := by
      intro i
      by_cases hi : i = k
      · subst hi; simp; ring
      · simp [hi]
    simp_rw [this]
    rw [Finset.sum_add_distrib]
    simp
  have h1 := key c
  have h2 := key (fun i => e * c i / w i)
  rw [h1, h2]
  have hk := hw k
  field_simp
  ring

/-- Finite concentration bound (the finite form of NESTING.md N2b).  On a finite
menu with potential `Φ`, minimum value `m` attained at `x0`, a point `x` with
`Φ x ≥ m + Δ` has Gibbs mass `exp(-γ Φ x) / Σ_y exp(-γ Φ y) ≤ exp(-γ Δ)` for
`γ ≥ 0`. -/
lemma gibbs_mass_bound {ι : Type*} [Fintype ι] (Φ : ι → ℝ) (γ m Δ : ℝ) (hγ : 0 ≤ γ)
    (x0 : ι) (hx0 : Φ x0 = m) (x : ι) (hx : m + Δ ≤ Φ x) :
    Real.exp (-γ * Φ x) / ∑ y, Real.exp (-γ * Φ y) ≤ Real.exp (-γ * Δ) := by
  have hpos : 0 < Real.exp (-γ * Φ x0) := Real.exp_pos _
  have hden : Real.exp (-γ * Φ x0) ≤ ∑ y, Real.exp (-γ * Φ y) :=
    Finset.single_le_sum (f := fun y => Real.exp (-γ * Φ y)) (fun y _ => (Real.exp_pos _).le)
      (Finset.mem_univ x0)
  have hdpos : 0 < ∑ y, Real.exp (-γ * Φ y) := lt_of_lt_of_le hpos hden
  rw [div_le_iff₀ hdpos]
  have h1 : Real.exp (-γ * Φ x) ≤ Real.exp (-γ * Δ) * Real.exp (-γ * Φ x0) := by
    rw [← Real.exp_add, hx0]
    apply Real.exp_le_exp.mpr
    nlinarith [mul_nonneg hγ (sub_nonneg.mpr hx)]
  calc Real.exp (-γ * Φ x) ≤ Real.exp (-γ * Δ) * Real.exp (-γ * Φ x0) := h1
    _ ≤ Real.exp (-γ * Δ) * ∑ y, Real.exp (-γ * Φ y) :=
        mul_le_mul_of_nonneg_left hden (Real.exp_pos _).le
