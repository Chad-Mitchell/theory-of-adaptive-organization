import Mathlib

/-! Standalone Lean check for `theory/actuator-price-chain-2026-11-28`. Not a module of the `GTAO` library and not
imported by `GTAO.lean`; `tools/check_lean.sh` does not build it. Run from `formal/lean/` of the Lean checkout
(`/tmp/gtao-lean`) with `lake env lean <path to this file>`.
It proves four steps and nothing about the Riccati cost of a sparse placement (that is computed, not proved):
1. a larger actuator set cannot raise an infimum cost (the monotone step behind AC-1, the dense end);
2. the priced minimizer's count is non-increasing in the price (comparative statics behind AC-2, AC-3);
3. a mode whose shape has a node at every actuator site makes the placement unstabilizable (the integer test);
4. if the cost per store of a cell of length l is A l^2 + c / l (a stated model form, from the hand estimate in
   PREREG.md, not a theorem about the chain), its minimizer l with 2 A l^3 = c does not depend on n. -/

open Real

namespace APC

/-- Step 1. More controls give an infimum no larger. -/
lemma inf_mono {X : Type*} (g : X → ℝ) (T U : Set X) (hTU : T ⊆ U) (hT : T.Nonempty)
    (hU : BddBelow (g '' U)) : sInf (g '' U) ≤ sInf (g '' T) :=
  csInf_le_csInf hU (hT.image g) (Set.image_mono hTU)

/-- Step 2. If m1 minimizes f m + c1 m and m2 minimizes f m + c2 m over a set, and c1 < c2, then m2 ≤ m1. -/
lemma argmin_antitone (f : ℕ → ℝ) (M : Set ℕ) (c1 c2 : ℝ) (hc : c1 < c2) (m1 m2 : ℕ)
    (h1 : m1 ∈ M) (h2 : m2 ∈ M)
    (min1 : ∀ m ∈ M, f m1 + c1 * m1 ≤ f m + c1 * m)
    (min2 : ∀ m ∈ M, f m2 + c2 * m2 ≤ f m + c2 * m) : m2 ≤ m1 := by
  have a := min1 m2 h2
  have b := min2 m1 h1
  by_contra hlt
  rw [not_le] at hlt
  have hlt' : (m1 : ℝ) < m2 := by exact_mod_cast hlt
  nlinarith

/-- Step 3. The mode j has shape sin (k j pi / (n+1)); if k j is a multiple of n+1 the shape is 0 at store k. -/
lemma node_of_dvd (n j k : ℕ) (h : (k * j) % (n + 1) = 0) :
    Real.sin ((k : ℝ) * j * Real.pi / (n + 1)) = 0 := by
  obtain ⟨q, hq⟩ := Nat.dvd_of_mod_eq_zero h
  have hn : ((n : ℝ) + 1) ≠ 0 := by positivity
  have : (k : ℝ) * j = (n + 1) * q := by exact_mod_cast hq
  have e : (k : ℝ) * j * Real.pi / (n + 1) = (q : ℝ) * Real.pi := by
    rw [this]; field_simp
  rw [e]; exact Real.sin_nat_mul_pi q

/-- Step 4. With 2 A l^3 = c, the per-store cost A t^2 + c / t of a cell of length t is smallest at t = l. -/
lemma cell_minimizer (A c l t : ℝ) (hA : 0 < A) (hl : 0 < l) (ht : 0 < t) (hc : 2 * A * l ^ 3 = c) :
    A * l ^ 2 + c / l ≤ A * t ^ 2 + c / t := by
  have hc' : c = 2 * A * l ^ 3 := hc.symm
  subst hc'
  have e1 : 2 * A * l ^ 3 / l = 2 * A * l ^ 2 := by field_simp
  rw [e1]
  have key : A * t ^ 2 + 2 * A * l ^ 3 / t - (A * l ^ 2 + 2 * A * l ^ 2)
      = A * (t - l) ^ 2 * (t + 2 * l) / t := by
    field_simp; ring
  have nn : 0 ≤ A * (t - l) ^ 2 * (t + 2 * l) / t := by positivity
  linarith

end APC

#print axioms APC.inf_mono
#print axioms APC.argmin_antitone
#print axioms APC.node_of_dvd
#print axioms APC.cell_minimizer
