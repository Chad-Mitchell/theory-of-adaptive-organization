/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Moran substitution, stationary Boltzmann law, and architecture free energy.
The rate ratio assumed as a field in `GTAO/Coadaptation.lean` (the `ratio`
field of `LogLinearChain`) is derived here from neutral reversibility and
the Moran fixation probabilities.
-/
module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.BigOperators.Field
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Analysis.SpecialFunctions.Exp
public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-!
# Moran stationary distribution, architecture free energy, reversal

Finite set `ι` of heritable designs, neutral weights `μ i > 0`, costs
`J i`, selection strength `β`.

* The haploid Moran fixation probability of a fitness ratio `ρ` is
  `(1-ρ)/(1-ρ^N)` (and `1/N` at `ρ = 1`). Its ratio is
  `exp(-β (J j - J i))` with `β = α (N-1)` when fitness is `exp(-α J)`.
* A proposal reversible for `μ` (`μ i * m i j = μ j * m j i`), multiplied
  by those fixation probabilities, has substitution rates
  `q i j = m i j * ρ i j` satisfying
  `q i j / q j i = (μ j / μ i) * exp(-β (J j - J i))`.
  `Coadaptation.LogLinearChain.ratio` assumes this shape as a field; here it
  is a theorem.
* `π i = μ i exp(-β J i) / Z(β)`, with `Z(β) = ∑ μ i exp(-β J i)`, is in
  detailed balance for `q`, hence is a stationary distribution.
* On a nonempty class `A`, `J*_A` is the minimum cost,
  `M_A(β) = ∑_{i ∈ A} μ i exp(-β (J i - J*_A))` the effective multiplicity,
  and `F_β(A) = J*_A - (1/β) log M_A(β)` (`β > 0`) the architecture free
  energy. Class masses obey `P(B)/P(A) = exp(-β (F_β(B) - F_β(A)))`.
* Reversal: `P(B) > P(A)` iff `log (M_B / M_A) > β (J*_B - J*_A)`.
* Composition: if every `j ∈ B` has `J j ≥ L_B` and some `i₀ ∈ A` has
  `J i₀ ≤ U_A`, then for `β ≥ 0`,
  `P(B)/P(A) ≤ (μ(B) / μ i₀) exp(-β (L_B - U_A))`.
* Tail: for `δ ≥ 0` and `β ≥ 0`,
  `P(J - J* > δ) ≤ (μ(all) / m₀) exp(-β δ)`, where `m₀` is the neutral
  weight of the optimal designs.
-/

@[expose] public section

set_option linter.unusedSectionVars false

open Finset Real Classical

namespace SelectionFreeEnergy

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### Neutral proposal and Moran fixation -/

/-- A proposal kernel reversible with respect to positive neutral weights. -/
structure NeutralKernel (ι : Type*) where
  μ : ι → ℝ
  m : ι → ι → ℝ
  μ_pos : ∀ i, 0 < μ i
  /-- Neutral detailed balance `μ i * m i j = μ j * m j i`. -/
  balance : ∀ i j, μ i * m i j = μ j * m j i

/-- Fixation probabilities in multiplicative form. When `ρ j i ≠ 0` this is
`ρ i j / ρ j i = exp(-β (J j - J i))`. -/
def HasFixationRatio (ρ : ι → ι → ℝ) (β : ℝ) (J : ι → ℝ) : Prop :=
  ∀ i j, ρ i j = ρ j i * exp (-β * (J j - J i))

/-- Substitution rate: proposal times fixation. -/
noncomputable def substitution (K : NeutralKernel ι) (ρ : ι → ι → ℝ) (i j : ι) : ℝ :=
  K.m i j * ρ i j

/-- Haploid Moran fixation probability of a mutant whose fitness ratio to the
resident is `ρ` (resident fitness over mutant fitness), in a population of
size `N`. -/
noncomputable def moranFix (N : ℕ) (ρ : ℝ) : ℝ :=
  if ρ = 1 then (1 : ℝ) / (N : ℝ) else (1 - ρ) / (1 - ρ ^ N)

lemma moranFix_of_ne {N : ℕ} {ρ : ℝ} (hρ : ρ ≠ 1) :
    moranFix N ρ = (1 - ρ) / (1 - ρ ^ N) := by
  simp [moranFix, hρ]

lemma pow_ne_one_of_pos_of_ne_one {ρ : ℝ} {N : ℕ} (hρ : 0 < ρ) (hρ1 : ρ ≠ 1) (hN : N ≠ 0) :
    ρ ^ N ≠ 1 := by
  intro h
  rcases lt_trichotomy ρ 1 with hlt | heq | hgt
  · have : ρ ^ N < 1 := pow_lt_one₀ hρ.le hlt hN
    linarith
  · exact hρ1 heq
  · have : 1 < ρ ^ N := one_lt_pow₀ hgt hN
    linarith

lemma moranFix_pos {N : ℕ} {ρ : ℝ} (hN : 1 ≤ N) (hρ : 0 < ρ) : 0 < moranFix N ρ := by
  have hN0 : N ≠ 0 := by omega
  have hNr : (0 : ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero hN0
  by_cases h1 : ρ = 1
  · simpa [moranFix, h1] using div_pos one_pos hNr
  · rw [moranFix_of_ne h1]
    rcases lt_or_gt_of_ne h1 with hlt | hgt
    · have hden : 0 < 1 - ρ ^ N := by
        have : ρ ^ N < 1 := pow_lt_one₀ hρ.le hlt hN0
        linarith
      exact div_pos (by linarith) hden
    · have hpow : 1 < ρ ^ N := one_lt_pow₀ hgt hN0
      have heq : (1 - ρ) / (1 - ρ ^ N) = (ρ - 1) / (ρ ^ N - 1) := by
        have hden : 1 - ρ ^ N ≠ 0 := sub_ne_zero.mpr hpow.ne
        have hden' : ρ ^ N - 1 ≠ 0 := sub_ne_zero.mpr hpow.ne'
        field_simp [hden, hden']
        ring
      rw [heq]
      exact div_pos (by linarith) (by linarith)

/-- `φ(ρ) * ρ^(N-1) = φ(ρ⁻¹)`, so `φ(ρ) / φ(ρ⁻¹) = (ρ^(N-1))⁻¹`. -/
lemma moranFix_inv_mul {N : ℕ} {ρ : ℝ} (hN : 1 ≤ N) (hρ : 0 < ρ) (hρ1 : ρ ≠ 1) :
    moranFix N ρ * ρ ^ (N - 1) = moranFix N ρ⁻¹ := by
  have hN0 : N ≠ 0 := by omega
  have hρinv : ρ⁻¹ ≠ 1 := by
    intro h
    apply hρ1
    rw [← inv_inv ρ, h, inv_one]
  have hpow : ρ ^ N ≠ 1 := pow_ne_one_of_pos_of_ne_one hρ hρ1 hN0
  have hpowinv : (ρ⁻¹) ^ N ≠ 1 := by
    rw [inv_pow]
    intro h
    exact hpow (inv_eq_one.mp h)
  have hden : 1 - ρ ^ N ≠ 0 := sub_ne_zero.mpr hpow.symm
  have hdeninv : 1 - (ρ⁻¹) ^ N ≠ 0 := sub_ne_zero.mpr hpowinv.symm
  rw [moranFix_of_ne hρ1, moranFix_of_ne hρinv]
  have hNsucc : N - 1 + 1 = N := Nat.sub_add_cancel hN
  have hpowN : ρ ^ N = ρ ^ (N - 1) * ρ := by
    rw [← hNsucc]
    exact pow_succ ρ (N - 1)
  rw [inv_pow]
  field_simp [hρ.ne', hpow, hden, hdeninv]
  rw [hpowN]
  ring

lemma moranFix_ratio {N : ℕ} {ρ : ℝ} (hN : 1 ≤ N) (hρ : 0 < ρ) (hρ1 : ρ ≠ 1) :
    moranFix N ρ / moranFix N ρ⁻¹ = (ρ ^ (N - 1))⁻¹ := by
  have hmul := moranFix_inv_mul hN hρ hρ1
  have hpos : moranFix N ρ⁻¹ ≠ 0 := (moranFix_pos hN (inv_pos.mpr hρ)).ne'
  have hpow : ρ ^ (N - 1) ≠ 0 := pow_ne_zero _ hρ.ne'
  apply (div_eq_iff hpos).mpr
  calc
    moranFix N ρ = moranFix N ρ * (ρ ^ (N - 1) * (ρ ^ (N - 1))⁻¹) := by
      rw [mul_inv_cancel₀ hpow, mul_one]
    _ = (moranFix N ρ * ρ ^ (N - 1)) * (ρ ^ (N - 1))⁻¹ := by rw [mul_assoc]
    _ = moranFix N ρ⁻¹ * (ρ ^ (N - 1))⁻¹ := by rw [hmul]
    _ = (ρ ^ (N - 1))⁻¹ * moranFix N ρ⁻¹ := by rw [mul_comm]

/-- `(exp x ^ n)⁻¹ = exp (-n x)`. -/
lemma exp_pow_neg (x : ℝ) (n : ℕ) : (exp x ^ n)⁻¹ = exp (-(n : ℝ) * x) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, mul_inv, ih, Nat.cast_succ, ← exp_neg, ← exp_add]
    congr 1
    ring

/-- Wrightian fitness `exp(-α J)`. -/
noncomputable def fitness (α : ℝ) (J : ι → ℝ) (i : ι) : ℝ :=
  exp (-α * J i)

lemma fitness_ratio (α : ℝ) (J : ι → ℝ) (i j : ι) :
    fitness α J i / fitness α J j = exp (-α * (J i - J j)) := by
  unfold fitness
  rw [← exp_sub]
  congr 1
  ring

lemma fitness_ratio_pos (α : ℝ) (J : ι → ℝ) (i j : ι) : 0 < fitness α J i / fitness α J j := by
  rw [fitness_ratio]
  exact exp_pos _

lemma fitness_ratio_inv (α : ℝ) (J : ι → ℝ) (i j : ι) :
    (fitness α J i / fitness α J j)⁻¹ = fitness α J j / fitness α J i := by
  rw [inv_div]

/-- Fixation probability of mutant `j` arising in resident `i`. -/
noncomputable def invasionFix (N : ℕ) (α : ℝ) (J : ι → ℝ) (i j : ι) : ℝ :=
  moranFix N (fitness α J i / fitness α J j)

lemma invasionFix_pos {N : ℕ} (hN : 1 ≤ N) (α : ℝ) (J : ι → ℝ) (i j : ι) :
    0 < invasionFix N α J i j :=
  moranFix_pos hN (fitness_ratio_pos α J i j)

/-- The Moran fixation ratio is `exp(-β (J j - J i))` at strength `β = α (N - 1)`. -/
theorem invasionFix_ratio {N : ℕ} (hN : 1 ≤ N) (α : ℝ) (J : ι → ℝ) (i j : ι) :
    invasionFix N α J i j / invasionFix N α J j i =
      exp (-(α * ((N : ℝ) - 1)) * (J j - J i)) := by
  unfold invasionFix
  set ρ := fitness α J i / fitness α J j
  have hρpos : 0 < ρ := fitness_ratio_pos α J i j
  by_cases h1 : ρ = 1
  · have hji : fitness α J j / fitness α J i = 1 := by
      rw [← fitness_ratio_inv]
      change ρ⁻¹ = 1
      rw [h1, inv_one]
    have hexp0 : -α * (J i - J j) = 0 := by
      have hfit : exp (-α * (J i - J j)) = exp 0 := by
        rw [exp_zero, ← fitness_ratio]
        exact h1
      exact exp_injective hfit
    have hα : α * (J j - J i) = 0 := by
      have hswap : J j - J i = -(J i - J j) := by ring
      have hαij : α * (J i - J j) = 0 := by linarith
      rw [hswap, mul_neg, hαij, neg_zero]
    have hexp : exp (-(α * ((N : ℝ) - 1) * (J j - J i))) = 1 := by
      have : -(α * ((N : ℝ) - 1) * (J j - J i)) = 0 := by nlinarith [hα]
      rw [this, exp_zero]
    simp [moranFix, h1, hji, hexp]
    have hNr : (N : ℝ) ≠ 0 := by exact_mod_cast (by omega : N ≠ 0)
    field_simp [hNr]
  · have hji : fitness α J j / fitness α J i = ρ⁻¹ := by
      rw [← fitness_ratio_inv]
    have hρexp : ρ = exp (-α * (J i - J j)) := by
      simpa [ρ] using fitness_ratio α J i j
    rw [hji, moranFix_ratio hN hρpos h1, hρexp, exp_pow_neg]
    congr 1
    rw [Nat.cast_sub hN, Nat.cast_one]
    ring

/-- Fixation probabilities of the haploid Moran process obey `HasFixationRatio`
at strength `β = α (N - 1)`. -/
theorem hasFixationRatio_moran {N : ℕ} (hN : 1 ≤ N) (α : ℝ) (J : ι → ℝ) :
    HasFixationRatio (invasionFix N α J) (α * ((N : ℝ) - 1)) J := by
  intro i j
  have hpos : invasionFix N α J j i ≠ 0 := (invasionFix_pos hN α J j i).ne'
  have h := (div_eq_iff hpos).mp (invasionFix_ratio hN α J i j)
  rwa [mul_comm] at h

/-! ### Rate ratio and detailed balance -/

/-- Unnormalized detailed balance of the Boltzmann weight against the
substitution kernel. -/
theorem boltzmann_balance (K : NeutralKernel ι) {ρ : ι → ι → ℝ} {β : ℝ} {J : ι → ℝ}
    (hρ : HasFixationRatio ρ β J) (i j : ι) :
    K.μ i * exp (-β * J i) * substitution K ρ i j =
      K.μ j * exp (-β * J j) * substitution K ρ j i := by
  unfold substitution
  rw [hρ i j]
  calc
    K.μ i * exp (-β * J i) * (K.m i j * (ρ j i * exp (-β * (J j - J i))))
        = (K.μ i * K.m i j) * ρ j i *
            (exp (-β * J i) * exp (-β * (J j - J i))) := by ring
    _ = (K.μ j * K.m j i) * ρ j i *
            (exp (-β * J i) * exp (-β * (J j - J i))) := by rw [K.balance i j]
    _ = (K.μ j * K.m j i) * ρ j i *
            exp (-β * J i + -β * (J j - J i)) := by rw [← exp_add]
    _ = K.μ j * exp (-β * J j) * (K.m j i * ρ j i) := by
        have hexp : exp (-β * J i + -β * (J j - J i)) = exp (-β * J j) := by
          congr 1
          ring
        rw [hexp]
        ring

/-- **Rate-ratio identity.** Whenever the reverse substitution rate is nonzero,
`q i j / q j i = (μ j / μ i) * exp(-β (J j - J i))`. -/
theorem rate_ratio_identity (K : NeutralKernel ι) {ρ : ι → ι → ℝ} {β : ℝ} {J : ι → ℝ}
    (hρ : HasFixationRatio ρ β J) (i j : ι) (hq : substitution K ρ j i ≠ 0) :
    substitution K ρ i j / substitution K ρ j i =
      (K.μ j / K.μ i) * exp (-β * (J j - J i)) := by
  have hbal := boltzmann_balance K hρ i j
  have hμi := (K.μ_pos i).ne'
  have hμj := (K.μ_pos j).ne'
  have hei : exp (-β * J i) ≠ 0 := exp_ne_zero _
  apply (div_eq_iff hq).mpr
  have hscaled : K.μ i * exp (-β * J i) *
        (((K.μ j / K.μ i) * exp (-β * (J j - J i))) * substitution K ρ j i) =
      K.μ j * exp (-β * J j) * substitution K ρ j i := by
    have hexp : exp (-β * J i) * exp (-β * (J j - J i)) = exp (-β * J j) := by
      rw [← exp_add]
      congr 1
      ring
    have hμ : K.μ i * (K.μ j / K.μ i) = K.μ j := by
      field_simp [hμi]
    calc
      K.μ i * exp (-β * J i) *
            (((K.μ j / K.μ i) * exp (-β * (J j - J i))) * substitution K ρ j i)
          = (K.μ i * (K.μ j / K.μ i)) *
              (exp (-β * J i) * exp (-β * (J j - J i))) * substitution K ρ j i := by
            ring
      _ = K.μ j * exp (-β * J j) * substitution K ρ j i := by
            rw [hμ, hexp]
  calc
    substitution K ρ i j =
        (K.μ i * exp (-β * J i) * substitution K ρ i j) / (K.μ i * exp (-β * J i)) := by
      field_simp [hμi, hei]
    _ = (K.μ j * exp (-β * J j) * substitution K ρ j i) / (K.μ i * exp (-β * J i)) := by
      rw [hbal]
    _ = ((K.μ j / K.μ i) * exp (-β * (J j - J i))) * substitution K ρ j i := by
      rw [← hscaled]
      field_simp [hμi, hei]

/-- Equal neutral weights recover the pure exponential rate ratio that
`Coadaptation.LogLinearChain.ratio` assumes. -/
theorem rate_ratio_of_uniform_neutral (K : NeutralKernel ι) {ρ : ι → ι → ℝ} {β : ℝ}
    {J : ι → ℝ} (hρ : HasFixationRatio ρ β J) (hμ : ∀ i j, K.μ i = K.μ j)
    (i j : ι) (hq : substitution K ρ j i ≠ 0) :
    substitution K ρ i j / substitution K ρ j i = exp (-β * (J j - J i)) := by
  rw [rate_ratio_identity K hρ i j hq, hμ j i]
  field_simp [(K.μ_pos i).ne']

/-! ### Partition function and stationary distribution -/

/-- Boltzmann weight `μ i exp(-β J i)`. -/
noncomputable def weight (μ J : ι → ℝ) (β : ℝ) (i : ι) : ℝ :=
  μ i * exp (-β * J i)

/-- Partition function `Z(β) = ∑_i μ i exp(-β J i)`. -/
noncomputable def partition (μ J : ι → ℝ) (β : ℝ) : ℝ :=
  ∑ i, weight μ J β i

/-- Stationary distribution `π i = μ i exp(-β J i) / Z(β)`. -/
noncomputable def stationary (μ J : ι → ℝ) (β : ℝ) (i : ι) : ℝ :=
  weight μ J β i / partition μ J β

lemma weight_pos {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) (β : ℝ) (i : ι) : 0 < weight μ J β i :=
  mul_pos (hμ i) (exp_pos _)

lemma partition_pos [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) (β : ℝ) :
    0 < partition μ J β :=
  Finset.sum_pos (fun i _ => weight_pos hμ β i) Finset.univ_nonempty

lemma stationary_pos [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) (β : ℝ) (i : ι) :
    0 < stationary μ J β i :=
  div_pos (weight_pos hμ β i) (partition_pos hμ β)

theorem stationary_prob [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) (β : ℝ) :
    ∑ i, stationary μ J β i = 1 := by
  unfold stationary
  rw [← Finset.sum_div]
  exact div_self (partition_pos (J := J) hμ β).ne'

/-- The Boltzmann law is in detailed balance for the Moran substitution kernel. -/
theorem boltzmann_detailedBalance [Nonempty ι] (K : NeutralKernel ι) {ρ : ι → ι → ℝ}
    {β : ℝ} {J : ι → ℝ} (hρ : HasFixationRatio ρ β J) (i j : ι) :
    stationary K.μ J β i * substitution K ρ i j =
      stationary K.μ J β j * substitution K ρ j i := by
  unfold stationary
  have hZ : partition K.μ J β ≠ 0 := (partition_pos K.μ_pos β).ne'
  have hbal := boltzmann_balance K hρ i j
  field_simp [hZ]
  exact hbal

/-- Detailed balance implies global balance on a finite state space. -/
theorem stationary_of_detailedBalance {q : ι → ι → ℝ} {π : ι → ℝ}
    (hdb : ∀ i j, π i * q i j = π j * q j i) (j : ι) :
    ∑ i, π i * q i j = ∑ i, π j * q j i :=
  Finset.sum_congr rfl fun i _ => hdb i j

/-! ### Minimum cost on a class -/

theorem exists_cost_minimizer (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) :
    ∃ i ∈ A, ∀ j ∈ A, J i ≤ J j := by
  classical
  revert hA
  induction A using Finset.induction with
  | empty =>
    intro hA
    simp at hA
  | insert x s hx ih =>
    intro _hA
    by_cases hs : s.Nonempty
    · obtain ⟨i, hi, hmin⟩ := ih hs
      by_cases hxle : J x ≤ J i
      · refine ⟨x, Finset.mem_insert_self x s, ?_⟩
        intro j hj
        rw [Finset.mem_insert] at hj
        rcases hj with rfl | hj
        · rfl
        · exact le_trans hxle (hmin j hj)
      · refine ⟨i, Finset.mem_insert_of_mem hi, ?_⟩
        intro j hj
        rw [Finset.mem_insert] at hj
        rcases hj with rfl | hj
        · exact le_of_not_ge hxle
        · exact hmin j hj
    · have hs_empty : s = ∅ := Finset.not_nonempty_iff_eq_empty.mp hs
      refine ⟨x, Finset.mem_insert_self x s, ?_⟩
      intro j hj
      simp [hs_empty] at hj
      subst hj
      rfl

noncomputable def costMinimizer (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) : ι :=
  Classical.choose (exists_cost_minimizer J A hA)

lemma costMinimizer_mem (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) :
    costMinimizer J A hA ∈ A :=
  (Classical.choose_spec (exists_cost_minimizer J A hA)).1

lemma costMinimizer_le (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) {j : ι} (hj : j ∈ A) :
    J (costMinimizer J A hA) ≤ J j :=
  (Classical.choose_spec (exists_cost_minimizer J A hA)).2 j hj

/-- Minimum cost `J*_A` on a nonempty class. -/
noncomputable def Jstar (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) : ℝ :=
  J (costMinimizer J A hA)

lemma Jstar_le (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) {j : ι} (hj : j ∈ A) :
    Jstar J A hA ≤ J j :=
  costMinimizer_le J A hA hj

lemma exists_Jstar (J : ι → ℝ) (A : Finset ι) (hA : A.Nonempty) :
    ∃ i ∈ A, J i = Jstar J A hA :=
  ⟨costMinimizer J A hA, costMinimizer_mem J A hA, rfl⟩

/-! ### Free energy, odds, reversal -/

/-- Effective multiplicity `M_A(β) = ∑_{i ∈ A} μ i exp(-β (J i - J*_A))`. -/
noncomputable def multiplicity (μ J : ι → ℝ) (β : ℝ) (A : Finset ι) (hA : A.Nonempty) : ℝ :=
  ∑ i ∈ A, μ i * exp (-β * (J i - Jstar J A hA))

/-- Architecture free energy `F_β(A) = J*_A - (1/β) log M_A(β)`. -/
noncomputable def freeEnergy (μ J : ι → ℝ) (β : ℝ) (A : Finset ι) (hA : A.Nonempty) : ℝ :=
  Jstar J A hA - (1 / β) * log (multiplicity μ J β A hA)

/-- Stationary mass of a class, `P(A) = ∑_{i ∈ A} π i`. -/
noncomputable def classMass (μ J : ι → ℝ) (β : ℝ) (A : Finset ι) : ℝ :=
  ∑ i ∈ A, stationary μ J β i

lemma multiplicity_pos {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) (β : ℝ) {A : Finset ι}
    (hA : A.Nonempty) : 0 < multiplicity μ J β A hA := by
  have hi := costMinimizer_mem J A hA
  have hzero : J (costMinimizer J A hA) - Jstar J A hA = 0 := by
    unfold Jstar
    ring
  have hterm : 0 < μ (costMinimizer J A hA) *
      exp (-β * (J (costMinimizer J A hA) - Jstar J A hA)) := by
    simp [hzero, exp_zero]
    exact hμ _
  have hnn : ∀ j ∈ A, 0 ≤ μ j * exp (-β * (J j - Jstar J A hA)) :=
    fun j _ => mul_nonneg (hμ j).le (exp_pos _).le
  exact lt_of_lt_of_le hterm (Finset.single_le_sum hnn hi)

lemma weight_shift {μ J : ι → ℝ} (β : ℝ) {A : Finset ι} (hA : A.Nonempty) (i : ι) :
    weight μ J β i =
      μ i * exp (-β * (J i - Jstar J A hA)) * exp (-β * Jstar J A hA) := by
  unfold weight
  rw [show -β * J i = -β * (J i - Jstar J A hA) + -β * Jstar J A hA by ring, exp_add]
  ring

lemma sum_weight_eq_multiplicity {μ J : ι → ℝ} (β : ℝ) {A : Finset ι} (hA : A.Nonempty) :
    ∑ i ∈ A, weight μ J β i =
      multiplicity μ J β A hA * exp (-β * Jstar J A hA) := by
  unfold multiplicity
  simp_rw [weight_shift β hA]
  rw [← Finset.sum_mul]

lemma exp_neg_freeEnergy {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) {β : ℝ} (hβ : 0 < β)
    {A : Finset ι} (hA : A.Nonempty) :
    exp (-β * freeEnergy μ J β A hA) = ∑ i ∈ A, weight μ J β i := by
  have hMpos : 0 < multiplicity μ J β A hA := multiplicity_pos hμ β hA
  unfold freeEnergy
  set Js := Jstar J A hA
  set M := multiplicity μ J β A hA
  have hlin : -β * (Js - (1 / β) * log M) = -β * Js + log M := by
    field_simp [hβ.ne']
    ring
  rw [hlin, exp_add, exp_log hMpos, sum_weight_eq_multiplicity β hA, mul_comm]

lemma classMass_eq (μ J : ι → ℝ) (β : ℝ) (A : Finset ι) :
    classMass μ J β A = (∑ i ∈ A, weight μ J β i) / partition μ J β := by
  unfold classMass stationary
  rw [← Finset.sum_div]

lemma classMass_pos [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) (β : ℝ)
    {A : Finset ι} (hA : A.Nonempty) : 0 < classMass μ J β A := by
  obtain ⟨i, hi⟩ := hA
  have hnn : ∀ j ∈ A, 0 ≤ stationary μ J β j := fun j _ => (stationary_pos hμ β j).le
  exact lt_of_lt_of_le (stationary_pos hμ β i) (Finset.single_le_sum hnn hi)

/-- **Free-energy odds.** `P(B) / P(A) = exp(-β (F_β(B) - F_β(A)))`. -/
theorem free_energy_odds [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) {β : ℝ}
    (hβ : 0 < β) {A B : Finset ι} (hA : A.Nonempty) (hB : B.Nonempty) :
    classMass μ J β B / classMass μ J β A =
      exp (-β * (freeEnergy μ J β B hB - freeEnergy μ J β A hA)) := by
  have hsumA := exp_neg_freeEnergy (J := J) hμ hβ hA
  have hsumB := exp_neg_freeEnergy (J := J) hμ hβ hB
  have hZ : partition μ J β ≠ 0 := (partition_pos hμ β).ne'
  have hposA : ∑ i ∈ A, weight μ J β i ≠ 0 := by
    rw [← hsumA]
    exact (exp_pos _).ne'
  rw [classMass_eq μ J β A, classMass_eq μ J β B]
  have hdiv : ((∑ i ∈ B, weight μ J β i) / partition μ J β) /
        ((∑ i ∈ A, weight μ J β i) / partition μ J β) =
      (∑ i ∈ B, weight μ J β i) / (∑ i ∈ A, weight μ J β i) := by
    field_simp [hZ, hposA]
  rw [hdiv, ← hsumA, ← hsumB, ← exp_sub]
  congr 1
  ring

/-- **Reversal.** For `β > 0`, `P(B) > P(A)` iff
`log (M_B(β) / M_A(β)) > β (J*_B - J*_A)`. -/
theorem reversal_iff [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) {β : ℝ}
    (hβ : 0 < β) {A B : Finset ι} (hA : A.Nonempty) (hB : B.Nonempty) :
    classMass μ J β B > classMass μ J β A ↔
      log (multiplicity μ J β B hB / multiplicity μ J β A hA) >
        β * (Jstar J B hB - Jstar J A hA) := by
  have hodds := free_energy_odds (J := J) hμ hβ hA hB
  have hMA := multiplicity_pos (J := J) hμ β hA
  have hMB := multiplicity_pos (J := J) hμ β hB
  have hcmA := classMass_pos (J := J) hμ β hA
  set FA := freeEnergy μ J β A hA
  set FB := freeEnergy μ J β B hB
  set JA := Jstar J A hA
  set JB := Jstar J B hB
  set MA := multiplicity μ J β A hA
  set MB := multiplicity μ J β B hB
  constructor
  · intro hgt
    have hratio : 1 < classMass μ J β B / classMass μ J β A := (one_lt_div hcmA).mpr hgt
    rw [hodds] at hratio
    have hx : 0 < -β * (FB - FA) := by
      have : exp 0 < exp (-β * (FB - FA)) := by simpa [exp_zero] using hratio
      exact exp_lt_exp.mp this
    have hF : FB < FA := by nlinarith
    have hfree : JB - (1 / β) * log MB < JA - (1 / β) * log MA := by
      simpa [freeEnergy, FA, FB, JA, JB, MA, MB] using hF
    have h2 : JB - JA < (1 / β) * (log MB - log MA) := by linarith
    have h3 : β * (JB - JA) < log MB - log MA := by
      have := mul_lt_mul_of_pos_left h2 hβ
      have hc : β * ((1 / β) * (log MB - log MA)) = log MB - log MA := by
        field_simp [hβ.ne']
      linarith
    rw [log_div (by exact hMB.ne') (by exact hMA.ne')]
    exact h3
  · intro hlog
    rw [log_div (by exact hMB.ne') (by exact hMA.ne')] at hlog
    have h2 : JB - JA < (1 / β) * (log MB - log MA) := by
      have hmul := mul_lt_mul_of_pos_left hlog (one_div_pos.mpr hβ)
      have hc : (1 / β) * (β * (JB - JA)) = JB - JA := by field_simp [hβ.ne']
      linarith
    have hF : FB < FA := by
      have hfree : JB - (1 / β) * log MB < JA - (1 / β) * log MA := by linarith
      simpa [freeEnergy, FA, FB, JA, JB, MA, MB] using hfree
    have hx : 0 < -β * (FB - FA) := by nlinarith
    have hratio : 1 < classMass μ J β B / classMass μ J β A := by
      rw [hodds]
      have : exp 0 < exp (-β * (FB - FA)) := exp_lt_exp.mpr hx
      simpa [exp_zero] using this
    exact (one_lt_div hcmA).mp hratio

/-! ### Composition bound and accessibility-adjusted tail -/

lemma sum_le_univ_of_nonneg {f : ι → ℝ} {s : Finset ι} (hf : ∀ i, 0 ≤ f i) :
    ∑ i ∈ s, f i ≤ ∑ i, f i := by
  have hsplit := Finset.sum_add_sum_compl s f
  have hnn : 0 ≤ ∑ i ∈ sᶜ, f i := Finset.sum_nonneg fun i _ => hf i
  linarith

/-- **Physics-to-selection composition bound.** A cost floor on every design
in `B` and a cost ceiling on one design of `A` bound the stationary odds.
`β ≥ 0` keeps the Boltzmann factor monotone in cost. -/
theorem composition_bound [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) {β : ℝ}
    (hβ : 0 ≤ β) {A B : Finset ι} {L_B U_A : ℝ} {i₀ : ι} (hi₀ : i₀ ∈ A)
    (hB : ∀ j ∈ B, L_B ≤ J j) (hA : J i₀ ≤ U_A) :
    classMass μ J β B / classMass μ J β A ≤
      ((∑ j ∈ B, μ j) / μ i₀) * exp (-β * (L_B - U_A)) := by
  have hZ : 0 < partition μ J β := partition_pos hμ β
  have hnum : ∑ j ∈ B, weight μ J β j ≤ exp (-β * L_B) * ∑ j ∈ B, μ j := by
    have hle : ∑ j ∈ B, weight μ J β j ≤ ∑ j ∈ B, μ j * exp (-β * L_B) := by
      refine Finset.sum_le_sum ?_
      intro j hj
      unfold weight
      exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (by nlinarith [hβ, hB j hj])) (hμ j).le
    rw [← Finset.sum_mul, mul_comm] at hle
    exact hle
  have hfloor : μ i₀ * exp (-β * U_A) ≤ weight μ J β i₀ := by
    unfold weight
    have hexp : exp (-β * U_A) ≤ exp (-β * J i₀) :=
      exp_le_exp.mpr (by nlinarith [hβ, hA])
    exact mul_le_mul_of_nonneg_left hexp (hμ i₀).le
  have hden : μ i₀ * exp (-β * U_A) ≤ ∑ i ∈ A, weight μ J β i := by
    refine le_trans hfloor ?_
    exact Finset.single_le_sum (fun i _ => (weight_pos hμ β i).le) hi₀
  have hdenpos : 0 < μ i₀ * exp (-β * U_A) := mul_pos (hμ i₀) (exp_pos _)
  have hmass : classMass μ J β B / classMass μ J β A =
      (∑ j ∈ B, weight μ J β j) / (∑ i ∈ A, weight μ J β i) := by
    rw [classMass_eq, classMass_eq]
    field_simp [hZ.ne']
  rw [hmass]
  have hdiv := div_le_div₀ (mul_nonneg (exp_pos _).le
      (Finset.sum_nonneg fun j _ => (hμ j).le)) hnum hdenpos hden
  refine le_trans hdiv ?_
  have hrewrite : (exp (-β * L_B) * ∑ j ∈ B, μ j) / (μ i₀ * exp (-β * U_A)) =
      ((∑ j ∈ B, μ j) / μ i₀) * exp (-β * (L_B - U_A)) := by
    have hexp : exp (-β * L_B) / exp (-β * U_A) = exp (-β * (L_B - U_A)) := by
      rw [← exp_sub]
      congr 1
      ring
    calc
      (exp (-β * L_B) * ∑ j ∈ B, μ j) / (μ i₀ * exp (-β * U_A))
          = ((∑ j ∈ B, μ j) / μ i₀) * (exp (-β * L_B) / exp (-β * U_A)) := by
            field_simp [(hμ i₀).ne']
      _ = ((∑ j ∈ B, μ j) / μ i₀) * exp (-β * (L_B - U_A)) := by rw [hexp]
  exact le_of_eq hrewrite

/-- Total neutral weight `μ(all)`. -/
noncomputable def neutralMass (μ : ι → ℝ) : ℝ := ∑ i, μ i

/-- Neutral weight `m₀` of the cost-minimizing designs. -/
noncomputable def optimalNeutral [Nonempty ι] (μ J : ι → ℝ) : ℝ :=
  ∑ i ∈ Finset.univ.filter fun i =>
      J i = Jstar J Finset.univ Finset.univ_nonempty, μ i

/-- Stationary mass of the strict tail `J - J* > δ`. -/
noncomputable def tailMass [Nonempty ι] (μ J : ι → ℝ) (β δ : ℝ) : ℝ :=
  ∑ i ∈ Finset.univ.filter fun i =>
      Jstar J Finset.univ Finset.univ_nonempty + δ < J i,
    stationary μ J β i

lemma tail_excludes_minimizer [Nonempty ι] (J : ι → ℝ) {δ : ℝ} (hδ : 0 ≤ δ) :
    Jstar J Finset.univ Finset.univ_nonempty + δ <
      J (costMinimizer J Finset.univ Finset.univ_nonempty) → False := by
  intro hlt
  have hJs : J (costMinimizer J Finset.univ Finset.univ_nonempty) =
      Jstar J Finset.univ Finset.univ_nonempty := rfl
  linarith

lemma optimalNeutral_pos [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) :
    0 < optimalNeutral μ J := by
  classical
  let i₀ := costMinimizer J Finset.univ Finset.univ_nonempty
  have hi₀ : i₀ ∈ Finset.univ.filter fun i =>
      J i = Jstar J Finset.univ Finset.univ_nonempty := by
    refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
    rfl
  exact Finset.sum_pos (fun i _ => hμ i) ⟨i₀, hi₀⟩

/-- **Accessibility-adjusted tail.** For `δ ≥ 0` and `β ≥ 0`,
`P(J - J* > δ) ≤ (μ(all) / m₀) exp(-β δ)`. -/
theorem tail_bound [Nonempty ι] {μ J : ι → ℝ} (hμ : ∀ i, 0 < μ i) {β δ : ℝ}
    (hβ : 0 ≤ β) (hδ : 0 ≤ δ) :
    tailMass μ J β δ ≤ (neutralMass μ / optimalNeutral μ J) * exp (-β * δ) := by
  classical
  set Jsv := Jstar J Finset.univ Finset.univ_nonempty
  set opt := Finset.univ.filter fun i => J i = Jsv
  set exc := Finset.univ.filter fun i => Jsv + δ < J i
  have hnot : ¬ (Jsv + δ < Jsv) := by linarith
  have _hexcl := tail_excludes_minimizer J hδ
  have hm0 : 0 < optimalNeutral μ J := optimalNeutral_pos hμ
  have hZ : 0 < partition μ J β := partition_pos hμ β
  have hopt_sum : ∑ i ∈ opt, weight μ J β i = optimalNeutral μ J * exp (-β * Jsv) := by
    have hterm : ∀ i ∈ opt, weight μ J β i = μ i * exp (-β * Jsv) := by
      intro i hi
      have hi' : J i = Jsv := (Finset.mem_filter.mp hi).2
      unfold weight
      rw [hi']
    rw [Finset.sum_congr rfl hterm, ← Finset.sum_mul]
    rfl
  have hZge : optimalNeutral μ J * exp (-β * Jsv) ≤ partition μ J β := by
    rw [← hopt_sum]
    exact sum_le_univ_of_nonneg fun i => (weight_pos hμ β i).le
  have hnum : ∑ i ∈ exc, weight μ J β i ≤ exp (-β * (Jsv + δ)) * neutralMass μ := by
    have hle : ∀ i ∈ exc, weight μ J β i ≤ μ i * exp (-β * (Jsv + δ)) := by
      intro i hi
      have hi' : Jsv + δ < J i := (Finset.mem_filter.mp hi).2
      unfold weight
      have hexp : exp (-β * J i) ≤ exp (-β * (Jsv + δ)) :=
        exp_le_exp.mpr (by nlinarith [hβ, hδ, hi', hnot])
      exact mul_le_mul_of_nonneg_left hexp (hμ i).le
    calc
      ∑ i ∈ exc, weight μ J β i ≤ ∑ i ∈ exc, μ i * exp (-β * (Jsv + δ)) :=
        Finset.sum_le_sum hle
      _ = exp (-β * (Jsv + δ)) * ∑ i ∈ exc, μ i := by rw [← Finset.sum_mul, mul_comm]
      _ ≤ exp (-β * (Jsv + δ)) * neutralMass μ := by
          unfold neutralMass
          exact mul_le_mul_of_nonneg_left
            (sum_le_univ_of_nonneg fun i => (hμ i).le) (exp_pos _).le
  have htail : tailMass μ J β δ = (∑ i ∈ exc, weight μ J β i) / partition μ J β := by
    unfold tailMass stationary
    change ∑ i ∈ exc, weight μ J β i / partition μ J β = _
    rw [← Finset.sum_div]
  have hle1 : tailMass μ J β δ ≤
      exp (-β * (Jsv + δ)) * neutralMass μ / partition μ J β := by
    rw [htail]
    exact div_le_div_of_nonneg_right hnum hZ.le
  have hle2 : exp (-β * (Jsv + δ)) * neutralMass μ / partition μ J β ≤
      exp (-β * (Jsv + δ)) * neutralMass μ /
        (optimalNeutral μ J * exp (-β * Jsv)) := by
    exact div_le_div_of_nonneg_left (mul_nonneg (exp_pos _).le (sum_nonneg fun i _ => (hμ i).le))
      (mul_pos hm0 (exp_pos _)) hZge
  have hend : exp (-β * (Jsv + δ)) * neutralMass μ /
        (optimalNeutral μ J * exp (-β * Jsv)) =
      (neutralMass μ / optimalNeutral μ J) * exp (-β * δ) := by
    have hexp : exp (-β * (Jsv + δ)) / exp (-β * Jsv) = exp (-β * δ) := by
      rw [← exp_sub]
      congr 1
      ring
    calc
      exp (-β * (Jsv + δ)) * neutralMass μ / (optimalNeutral μ J * exp (-β * Jsv))
          = (neutralMass μ / optimalNeutral μ J) *
              (exp (-β * (Jsv + δ)) / exp (-β * Jsv)) := by
            field_simp [hm0.ne', (exp_ne_zero _).symm]
      _ = (neutralMass μ / optimalNeutral μ J) * exp (-β * δ) := by rw [hexp]
  exact le_trans hle1 (le_trans hle2 (le_of_eq hend))

end SelectionFreeEnergy
