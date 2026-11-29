/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Q-RECORD, rung 3: `theory/qrecord-price-2026-11-29/RESULTS.md` (preregistration `PREREG.md` there).
Two pieces of that note, machine-checked:

* the sandwich (PREREG C2; KNOWN, Gour and Tomamichel 2020, Theorem 1, doi 10.1103/PhysRevA.102.062401),
  in an abstract form: records, a reachability relation (a free channel takes one record to another),
  a classical subset and a classical coordinate. Every coordinate that agrees with the classical one on
  classical records and does not increase along reachability lies between the best classical record
  reachable from a record and the cheapest classical record that reaches it; convex combinations of
  two such coordinates are again such coordinates; and the two optimal extensions are such coordinates
  when the defining sets are bounded and nonempty.
* the distinguishability step of C3: states that affine effects distinguish perfectly are affinely
  independent. Contrapositive: affinely dependent pure states are not perfectly distinguishable.

* the two inequalities behind C3's Shannon step: H ≥ -ln(max entry) for one probability vector, and Jensen
  for the logarithm, which together give H(W|M) ≥ -ln P_guess(M).

Not formalized here: the assembly of those pieces into I_min ≤ ln k + ln P*_guess < ln k on a GPT record
(which needs measurements, outcome distributions and the compactness that attains P*_guess), and
I_max = ln k on distinct pure states.
-/
module

public import Mathlib

@[expose] public section

namespace GTAO.RecordPrice

/-! ## The sandwich, abstractly -/

variable {Rec : Type*}

/-- A coordinate `f` is an admissible extension of the classical coordinate `M1` (defined on the classical
records `cl`) along the reachability relation `reach` if it agrees with `M1` on classical records (E1) and
does not increase along reachability (E2). -/
def Admissible (reach : Rec → Rec → Prop) (cl : Rec → Prop) (M1 f : Rec → ℝ) : Prop :=
  (∀ x, cl x → f x = M1 x) ∧ (∀ x y, reach x y → f y ≤ f x)

/-- Lower half of the sandwich: any classical record reachable from `x` bounds `f x` from below. -/
theorem le_of_reach_classical {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 f : Rec → ℝ}
    (hf : Admissible reach cl M1 f) {x y : Rec} (hy : cl y) (hxy : reach x y) : M1 y ≤ f x := by
  rw [← hf.1 y hy]; exact hf.2 x y hxy

/-- Upper half of the sandwich: any classical record that reaches `x` bounds `f x` from above. -/
theorem le_of_classical_reach {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 f : Rec → ℝ}
    (hf : Admissible reach cl M1 f) {x z : Rec} (hz : cl z) (hzx : reach z x) : f x ≤ M1 z := by
  rw [← hf.1 z hz]; exact hf.2 z x hzx

/-- Forcing: if a classical record reachable from `x` and a classical record reaching `x` have the same
classical value, every admissible coordinate takes that value at `x`, so all admissible coordinates agree. -/
theorem forced_of_tight {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 f g : Rec → ℝ}
    (hf : Admissible reach cl M1 f) (hg : Admissible reach cl M1 g) {x y z : Rec}
    (hy : cl y) (hxy : reach x y) (hz : cl z) (hzx : reach z x) (htight : M1 z = M1 y) :
    f x = g x := by
  have h1 := le_of_reach_classical hf hy hxy
  have h2 := le_of_classical_reach hf hz hzx
  have h3 := le_of_reach_classical hg hy hxy
  have h4 := le_of_classical_reach hg hz hzx
  linarith

/-- Convex combinations of admissible coordinates are admissible: the admissible set is convex, so as soon
as two admissible coordinates differ at one record there is a continuum of them. -/
theorem admissible_convex {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 f g : Rec → ℝ}
    (hf : Admissible reach cl M1 f) (hg : Admissible reach cl M1 g) {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    Admissible reach cl M1 (fun x => t * f x + (1 - t) * g x) := by
  refine ⟨fun x hx => ?_, fun x y hxy => ?_⟩
  · simp only [hf.1 x hx, hg.1 x hx]; ring
  · have h1 := hf.2 x y hxy
    have h2 := hg.2 x y hxy
    have : 0 ≤ 1 - t := by linarith
    nlinarith [mul_le_mul_of_nonneg_left h1 ht0, mul_le_mul_of_nonneg_left h2 this]

/-- The values of classical records reachable from `x`. -/
def below (reach : Rec → Rec → Prop) (cl : Rec → Prop) (M1 : Rec → ℝ) (x : Rec) : Set ℝ :=
  {v | ∃ y, cl y ∧ reach x y ∧ v = M1 y}

/-- The values of classical records that reach `x`. -/
def above (reach : Rec → Rec → Prop) (cl : Rec → Prop) (M1 : Rec → ℝ) (x : Rec) : Set ℝ :=
  {v | ∃ z, cl z ∧ reach z x ∧ v = M1 z}

/-- The minimal extension: the best classical record reachable (I_min, the measured information). -/
noncomputable def Imin (reach : Rec → Rec → Prop) (cl : Rec → Prop) (M1 : Rec → ℝ) (x : Rec) : ℝ :=
  sSup (below reach cl M1 x)

/-- The maximal extension: the cheapest classical record that reaches `x` (I_max). -/
noncomputable def Imax (reach : Rec → Rec → Prop) (cl : Rec → Prop) (M1 : Rec → ℝ) (x : Rec) : ℝ :=
  sInf (above reach cl M1 x)

/-- Standing hypotheses for the optimal extensions: reachability is a preorder, the classical coordinate
does not increase between classical records, and the two defining sets are bounded. Nonemptiness follows
from reflexivity on classical records and is assumed for the others (in a GPT a trivial measurement and the
preparation of each state from a one-point classical record give it). -/
structure Setting (reach : Rec → Rec → Prop) (cl : Rec → Prop) (M1 : Rec → ℝ) : Prop where
  refl : ∀ x, reach x x
  trans : ∀ x y z, reach x y → reach y z → reach x z
  mono : ∀ x y, cl x → cl y → reach x y → M1 y ≤ M1 x
  below_ne : ∀ x, (below reach cl M1 x).Nonempty
  above_ne : ∀ x, (above reach cl M1 x).Nonempty
  below_bdd : ∀ x, BddAbove (below reach cl M1 x)
  above_bdd : ∀ x, BddBelow (above reach cl M1 x)

theorem Imin_admissible {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 : Rec → ℝ}
    (S : Setting reach cl M1) : Admissible reach cl M1 (Imin reach cl M1) := by
  refine ⟨fun x hx => ?_, fun x y hxy => ?_⟩
  · apply le_antisymm
    · apply csSup_le (S.below_ne x)
      rintro v ⟨y, hy, hxy, rfl⟩
      exact S.mono x y hx hy hxy
    · exact le_csSup (S.below_bdd x) ⟨x, hx, S.refl x, rfl⟩
  · apply csSup_le_csSup (S.below_bdd x) (S.below_ne y)
    rintro v ⟨z, hz, hyz, rfl⟩
    exact ⟨z, hz, S.trans x y z hxy hyz, rfl⟩

theorem Imax_admissible {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 : Rec → ℝ}
    (S : Setting reach cl M1) : Admissible reach cl M1 (Imax reach cl M1) := by
  refine ⟨fun x hx => ?_, fun x y hxy => ?_⟩
  · apply le_antisymm
    · exact csInf_le (S.above_bdd x) ⟨x, hx, S.refl x, rfl⟩
    · apply le_csInf (S.above_ne x)
      rintro v ⟨z, hz, hzx, rfl⟩
      exact S.mono z x hz hx hzx
  · apply csInf_le_csInf (S.above_bdd y) (S.above_ne x)
    rintro v ⟨z, hz, hzx, rfl⟩
    exact ⟨z, hz, S.trans z x y hzx hxy, rfl⟩

/-- The sandwich with the optimal extensions: every admissible coordinate lies between them. -/
theorem sandwich {reach : Rec → Rec → Prop} {cl : Rec → Prop} {M1 f : Rec → ℝ}
    (S : Setting reach cl M1) (hf : Admissible reach cl M1 f) (x : Rec) :
    Imin reach cl M1 x ≤ f x ∧ f x ≤ Imax reach cl M1 x := by
  constructor
  · apply csSup_le (S.below_ne x)
    rintro v ⟨y, hy, hxy, rfl⟩
    exact le_of_reach_classical hf hy hxy
  · apply le_csInf (S.above_ne x)
    rintro v ⟨z, hz, hzx, rfl⟩
    exact le_of_classical_reach hf hz hzx

/-! ## The Shannon step of C3 -/

open Finset in
/-- Pointwise step: the Shannon entropy of a probability vector is at least minus the log of its largest
entry (the min-entropy). -/
theorem neg_log_le_entropy {ι : Type*} (s : Finset ι) (q : ι → ℝ) (qmax : ℝ)
    (hq0 : ∀ i ∈ s, 0 ≤ q i) (hsum : ∑ i ∈ s, q i = 1) (hmax : ∀ i ∈ s, q i ≤ qmax) :
    -Real.log qmax ≤ ∑ i ∈ s, q i * (-Real.log (q i)) := by
  have hle : ∀ i ∈ s, q i * (-Real.log qmax) ≤ q i * (-Real.log (q i)) := by
    intro i hi
    rcases (hq0 i hi).eq_or_lt with h | h
    · rw [← h]; simp
    · apply mul_le_mul_of_nonneg_left _ (hq0 i hi)
      have := Real.log_le_log h (hmax i hi)
      linarith
  calc -Real.log qmax = ∑ i ∈ s, q i * (-Real.log qmax) := by rw [← sum_mul, hsum, one_mul]
    _ ≤ ∑ i ∈ s, q i * (-Real.log (q i)) := sum_le_sum hle

open Finset in
/-- Averaging step (Jensen for the logarithm): with weights `p` summing to one and positive values `a`,
`Σ p_m (-log a_m) ≥ -log Σ p_m a_m`. With `a_m` the largest posterior after outcome `m`, the right side is
`-log P_guess`; with the pointwise step this gives `H(W|M) ≥ -log P_guess(M)`. -/
theorem neg_log_avg_le {ι : Type*} (s : Finset ι) (p a : ι → ℝ)
    (hp0 : ∀ i ∈ s, 0 ≤ p i) (hsum : ∑ i ∈ s, p i = 1) (ha : ∀ i ∈ s, 0 < a i) :
    -Real.log (∑ i ∈ s, p i * a i) ≤ ∑ i ∈ s, p i * (-Real.log (a i)) := by
  have hc := (strictConcaveOn_log_Ioi).concaveOn
  have := hc.le_map_sum (t := s) (w := p) (p := a) hp0 hsum (fun i hi => ha i hi)
  simp only [smul_eq_mul] at this
  have h2 : ∑ i ∈ s, p i * (-Real.log (a i)) = -∑ i ∈ s, p i * Real.log (a i) := by
    rw [← sum_neg_distrib]; congr 1; ext i; ring
  rw [h2]; linarith

/-! ## Perfect distinguishability forces affine independence -/

/-- If affine effects `e i` distinguish the states `ω` perfectly (`e i (ω j) = 1` if `i = j`, else `0`),
the states are affinely independent. -/
theorem affineIndependent_of_distinguishable {ι E : Type*} [Fintype ι] [DecidableEq ι]
    [AddCommGroup E] [Module ℝ E] (ω : ι → E) (e : ι → E →ᵃ[ℝ] ℝ)
    (he : ∀ i j, e i (ω j) = if i = j then 1 else 0) : AffineIndependent ℝ ω := by
  rw [affineIndependent_iff_eq_of_fintype_affineCombination_eq]
  intro w1 w2 hw1 hw2 heq
  funext i
  have key : ∀ w : ι → ℝ, ∑ j, w j = 1 →
      e i (Finset.univ.affineCombination ℝ ω w) = w i := by
    intro w hw
    rw [Finset.map_affineCombination _ _ _ hw]
    rw [Finset.affineCombination_eq_linear_combination _ _ _ hw]
    simp [Function.comp, he, smul_eq_mul]
  have := congrArg (e i) heq
  rwa [key w1 hw1, key w2 hw2] at this

/-- Contrapositive, the form C3 uses: affinely dependent states admit no perfectly distinguishing
measurement by affine effects. -/
theorem not_distinguishable_of_dependent {ι E : Type*} [Fintype ι] [DecidableEq ι]
    [AddCommGroup E] [Module ℝ E] (ω : ι → E) (hdep : ¬ AffineIndependent ℝ ω) :
    ¬ ∃ e : ι → E →ᵃ[ℝ] ℝ, ∀ i j, e i (ω j) = if i = j then 1 else 0 := by
  rintro ⟨e, he⟩
  exact hdep (affineIndependent_of_distinguishable ω e he)

end GTAO.RecordPrice
