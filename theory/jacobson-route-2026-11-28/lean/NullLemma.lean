import Mathlib

/-! Standalone Lean check for `theory/jacobson-route-2026-11-28`, bar JR-D2.
The algebraic step in Jacobson (1995): a symmetric tensor `S` on 4-dimensional Minkowski space (signature -+++) with `S_ab k^a k^b = 0`
for every null vector `k` is a multiple of the metric. This is a known theorem; the file formalizes it with seven explicit null vectors.
It does not prove anything about gravity, the cost of judgment, or Raychaudhuri's equation. Not a module of the `GTAO` library.
Run from `formal/lean/` of the Lean checkout `/tmp/gtao-lean` with `lake env lean <path>`. -/

namespace NullLemma

/-- the Minkowski metric diag(-1,1,1,1) as a function on indices -/
def eta (i j : Fin 4) : ℝ := if i = j then (if i = 0 then -1 else 1) else 0

/-- the quadratic form S_ab k^a k^b -/
def quad (S : Fin 4 → Fin 4 → ℝ) (k : Fin 4 → ℝ) : ℝ := ∑ i, ∑ j, S i j * k i * k j

/-- k is null for the metric -/
def IsNull (k : Fin 4 → ℝ) : Prop := -(k 0) ^ 2 + (k 1) ^ 2 + (k 2) ^ 2 + (k 3) ^ 2 = 0

theorem null_lemma (S : Fin 4 → Fin 4 → ℝ) (hsym : ∀ i j, S i j = S j i)
    (h : ∀ k : Fin 4 → ℝ, IsNull k → quad S k = 0) :
    ∃ f : ℝ, ∀ i j, S i j = f * eta i j := by
  have n1 := h ![1, 1, 0, 0] (by simp [IsNull])
  have n2 := h ![1, -1, 0, 0] (by simp [IsNull])
  have n3 := h ![1, 0, 1, 0] (by simp [IsNull])
  have n4 := h ![1, 0, -1, 0] (by simp [IsNull])
  have n5 := h ![1, 0, 0, 1] (by simp [IsNull])
  have n6 := h ![1, 0, 0, -1] (by simp [IsNull])
  have n7 := h ![5, 3, 4, 0] (by norm_num [IsNull])
  have n8 := h ![5, 3, 0, 4] (by norm_num [IsNull])
  have n9 := h ![5, 0, 3, 4] (by norm_num [IsNull])
  simp only [quad, Fin.sum_univ_four] at n1 n2 n3 n4 n5 n6 n7 n8 n9
  simp at n1 n2 n3 n4 n5 n6 n7 n8 n9
  have s01 := hsym 0 1; have s02 := hsym 0 2; have s03 := hsym 0 3
  have s12 := hsym 1 2; have s13 := hsym 1 3; have s23 := hsym 2 3
  have t01 : S 0 1 = 0 := by linarith
  have t02 : S 0 2 = 0 := by linarith
  have t03 : S 0 3 = 0 := by linarith
  have t10 : S 1 0 = 0 := by linarith
  have t20 : S 2 0 = 0 := by linarith
  have t30 : S 3 0 = 0 := by linarith
  have d1 : S 1 1 = - S 0 0 := by linarith
  have d2 : S 2 2 = - S 0 0 := by linarith
  have d3 : S 3 3 = - S 0 0 := by linarith
  have t12 : S 1 2 = 0 := by linarith
  have t13 : S 1 3 = 0 := by linarith
  have t23 : S 2 3 = 0 := by linarith
  have t21 : S 2 1 = 0 := by linarith
  have t31 : S 3 1 = 0 := by linarith
  have t32 : S 3 2 = 0 := by linarith
  refine ⟨S 1 1, ?_⟩
  intro i j
  fin_cases i <;> fin_cases j <;> simp [eta] <;> linarith

end NullLemma

#print axioms NullLemma.null_lemma
