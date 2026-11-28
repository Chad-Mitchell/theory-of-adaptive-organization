import Mathlib

/-! Standalone Lean check for `theory/twoway-chain-2026-11-28`, arm D (every store has its own actuator and stake).
Not a module of the `GTAO` library and not imported by `GTAO.lean`; `tools/check_lean.sh` does not build it. Run from
`formal/lean/` of the Lean checkout (`/tmp/gtao-lean`) with `lake env lean <path to this file>`.
What it proves and what it does not: `RESULTS.md`, section Lean. -/

open Real

namespace TwoWay

/-! ## One spring mode: q'' = -l q + u, cost r u^2 + w q^2 + p q'^2 -/

/-- c0 = sqrt (w/r), the stake-to-drag ratio (unit s^-2). -/
noncomputable def c0 (r w : ℝ) : ℝ := Real.sqrt (w / r)
/-- omega^2 = sqrt (l^2 + c0^2), the squared natural frequency of the closed loop. -/
noncomputable def om2 (r w l : ℝ) : ℝ := Real.sqrt (l ^ 2 + c0 r w ^ 2)
/-- Position gain k1 = omega^2 - l. -/
noncomputable def k1 (r w l : ℝ) : ℝ := om2 r w l - l
/-- Velocity gain k2 = sqrt (2 k1 + p/r). -/
noncomputable def k2 (r w p l : ℝ) : ℝ := Real.sqrt (2 * k1 r w l + p / r)

lemma c0_sq (r w : ℝ) (hr : 0 < r) (hw : 0 ≤ w) : c0 r w ^ 2 = w / r :=
  Real.sq_sqrt (div_nonneg hw hr.le)

lemma om2_sq (r w l : ℝ) : om2 r w l ^ 2 = l ^ 2 + c0 r w ^ 2 :=
  Real.sq_sqrt (by positivity)

lemma om2_ge (r w l : ℝ) (hl : 0 ≤ l) : l ≤ om2 r w l := by
  have h : l ^ 2 ≤ l ^ 2 + c0 r w ^ 2 := by nlinarith [sq_nonneg (c0 r w)]
  have := Real.sqrt_le_sqrt h
  rwa [Real.sqrt_sq hl] at this

lemma k1_nonneg (r w l : ℝ) (hl : 0 ≤ l) : 0 ≤ k1 r w l := by
  unfold k1; linarith [om2_ge r w l hl]

lemma k2_sq (r w p l : ℝ) (hr : 0 < r) (hp : 0 ≤ p) (hl : 0 ≤ l) :
    k2 r w p l ^ 2 = 2 * k1 r w l + p / r :=
  Real.sq_sqrt (by have := k1_nonneg r w l hl; positivity)

/-- The three scalar components of the algebraic Riccati equation for A = [[0,1],[-l,0]], B = [0;1],
Q = diag(w,p), R = r vanish for P12 = r k1, P22 = r k2, P11 = r k2 omega^2; the gains are K = (k1, k2). -/
theorem riccati_mode (r w p l : ℝ) (hr : 0 < r) (hw : 0 ≤ w) (hp : 0 ≤ p) (hl : 0 ≤ l) :
    let P12 := r * k1 r w l
    let P22 := r * k2 r w p l
    let P11 := r * k2 r w p l * om2 r w l
    (w - 2 * l * P12 - P12 ^ 2 / r = 0) ∧ (P11 - l * P22 - P12 * P22 / r = 0) ∧
      (2 * P12 + p - P22 ^ 2 / r = 0) := by
  intro P12 P22 P11
  have h0 := c0_sq r w hr hw
  have h1 := om2_sq r w l
  have h2 := k2_sq r w p l hr hp hl
  have hrne : r ≠ 0 := hr.ne'
  have hk1 : k1 r w l = om2 r w l - l := rfl
  have hw' : w = r * c0 r w ^ 2 := by rw [h0]; field_simp
  refine ⟨?_, ?_, ?_⟩
  · show w - 2 * l * (r * k1 r w l) - (r * k1 r w l) ^ 2 / r = 0
    rw [hk1]
    field_simp
    nlinarith [h1, hw']
  · show r * k2 r w p l * om2 r w l - l * (r * k2 r w p l) - (r * k1 r w l) * (r * k2 r w p l) / r = 0
    rw [hk1]; field_simp; ring
  · show 2 * (r * k1 r w l) + p - (r * k2 r w p l) ^ 2 / r = 0
    rw [mul_pow, h2]; field_simp; ring

/-- Damping ratio squared of s^2 + k2 s + omega^2: zeta^2 = k2^2/(4 omega^2)
= (1/2)(1 - l/omega^2) + p/(4 r omega^2).  Needs w > 0 so that omega^2 > 0. -/
theorem zeta_sq_mode (r w p l : ℝ) (hr : 0 < r) (hw : 0 < w) (hp : 0 ≤ p) (hl : 0 ≤ l) :
    k2 r w p l ^ 2 / (4 * om2 r w l) =
      1 / 2 * (1 - l / om2 r w l) + p / (4 * r * om2 r w l) := by
  have hpos : 0 < om2 r w l := by
    unfold om2 c0
    apply Real.sqrt_pos.mpr
    have : 0 < w / r := div_pos hw hr
    have : 0 < Real.sqrt (w / r) := Real.sqrt_pos.mpr this
    positivity
  rw [k2_sq r w p l hr hp hl]
  have hk1 : k1 r w l = om2 r w l - l := rfl
  rw [hk1]
  field_simp
  ring

/-- The closed loop s^2 + k2 s + omega^2 is Hurwitz whenever k2 > 0 and omega^2 > 0 (any complex root has negative real part). -/
theorem mode_hurwitz (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (s : ℂ) (h : s ^ 2 + a * s + b = 0) :
    s.re < 0 := by
  have h1 := congrArg Complex.re h
  have h2 := congrArg Complex.im h
  simp [pow_two] at h1 h2
  by_cases hy : s.im = 0
  · rw [hy] at h1
    by_contra hx0
    have hx := not_lt.mp hx0
    nlinarith [sq_nonneg s.re, mul_nonneg hx ha.le]
  · have : 2 * s.re + a = 0 := by
      have h3 : s.im * (2 * s.re + a) = 0 := by linarith
      rcases mul_eq_zero.mp h3 with h4 | h4
      · exact absurd h4 hy
      · exact h4
    linarith

/-- Uniform lower bound: for 0 <= l <= Rsq the damping ratio squared is at least (1/2)(1 - Rsq/sqrt(Rsq^2 + c0^2)),
whatever p >= 0 is. Independent of the number of stores. -/
theorem zeta_sq_lower (r w p l Rsq : ℝ) (hr : 0 < r) (hw : 0 < w) (hp : 0 ≤ p) (hl : 0 ≤ l)
    (hlR : l ≤ Rsq) :
    1 / 2 * (1 - Rsq / Real.sqrt (Rsq ^ 2 + c0 r w ^ 2)) ≤ k2 r w p l ^ 2 / (4 * om2 r w l) := by
  rw [zeta_sq_mode r w p l hr hw hp hl]
  have hc : 0 < c0 r w := Real.sqrt_pos.mpr (div_pos hw hr)
  have hb : 0 < om2 r w l := by unfold om2; exact Real.sqrt_pos.mpr (by positivity)
  have ha : 0 < Real.sqrt (Rsq ^ 2 + c0 r w ^ 2) := Real.sqrt_pos.mpr (by nlinarith [sq_nonneg Rsq])
  have hb2 := om2_sq r w l
  have ha2 : Real.sqrt (Rsq ^ 2 + c0 r w ^ 2) ^ 2 = Rsq ^ 2 + c0 r w ^ 2 :=
    Real.sq_sqrt (by positivity)
  have hRn : 0 ≤ Rsq := le_trans hl hlR
  -- l / om2 <= Rsq / sqrt(Rsq^2 + c0^2)
  have key : l * Real.sqrt (Rsq ^ 2 + c0 r w ^ 2) ≤ Rsq * om2 r w l := by
    have hsq : (l * Real.sqrt (Rsq ^ 2 + c0 r w ^ 2)) ^ 2 ≤ (Rsq * om2 r w l) ^ 2 := by
      rw [mul_pow, mul_pow, ha2, hb2]
      have : l ^ 2 ≤ Rsq ^ 2 := by nlinarith
      nlinarith [sq_nonneg (c0 r w), mul_nonneg (sq_nonneg (c0 r w)) (sub_nonneg.mpr this)]
    have h0 : 0 ≤ Rsq * om2 r w l := by positivity
    by_contra hcon0
    have hcon := not_le.mp hcon0
    nlinarith
  have hfrac : l / om2 r w l ≤ Rsq / Real.sqrt (Rsq ^ 2 + c0 r w ^ 2) := by
    rw [div_le_div_iff₀ hb ha]; linarith
  have hpterm : 0 ≤ p / (4 * r * om2 r w l) := by positivity
  linarith

/-! ## The spring chain: eigenvalues and the cutoff -/

/-- The sine shape solves the chain equation: kappa (2 v_x - v_{x+1} - v_{x-1}) = 4 kappa sin^2(theta/2) v_x. -/
theorem chain_eigen (κ θ x : ℝ) :
    κ * (2 * Real.sin (x * θ) - Real.sin ((x + 1) * θ) - Real.sin ((x - 1) * θ)) =
      (4 * κ * Real.sin (θ / 2) ^ 2) * Real.sin (x * θ) := by
  have e1 : Real.sin ((x + 1) * θ) = Real.sin (x * θ) * Real.cos θ + Real.cos (x * θ) * Real.sin θ := by
    rw [add_mul, one_mul, Real.sin_add]
  have e2 : Real.sin ((x - 1) * θ) = Real.sin (x * θ) * Real.cos θ - Real.cos (x * θ) * Real.sin θ := by
    rw [sub_mul, one_mul, Real.sin_sub]
  have e3 : Real.cos θ = 1 - 2 * Real.sin (θ / 2) ^ 2 := by
    have h := Real.cos_two_mul (θ / 2)
    rw [show 2 * (θ / 2) = θ by ring] at h
    have := Real.sin_sq_add_cos_sq (θ / 2)
    nlinarith
  rw [e1, e2, e3]; ring

/-- The wall conditions: the shape vanishes at store 0 and at store n+1 for theta = j pi/(n+1). -/
theorem chain_walls (n j : ℕ) :
    Real.sin ((0 : ℝ) * (j * π / (n + 1))) = 0 ∧
      Real.sin (((n : ℝ) + 1) * (j * π / (n + 1))) = 0 := by
  constructor
  · simp
  · have hne : ((n : ℝ) + 1) ≠ 0 := by positivity
    have : ((n : ℝ) + 1) * (j * π / (n + 1)) = (j : ℝ) * π := by field_simp
    rw [this]; exact Real.sin_nat_mul_pi j

/-- The chain eigenvalue lies in [0, 4 kappa] = [0, R^2], R = 2 sqrt kappa. -/
theorem chain_eig_bounds (κ θ : ℝ) (hκ : 0 ≤ κ) :
    0 ≤ 4 * κ * Real.sin (θ / 2) ^ 2 ∧ 4 * κ * Real.sin (θ / 2) ^ 2 ≤ 4 * κ := by
  have h0 : 0 ≤ Real.sin (θ / 2) ^ 2 := sq_nonneg _
  have h1 : Real.sin (θ / 2) ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq (θ / 2), sq_nonneg (Real.cos (θ / 2))]
  constructor <;> nlinarith

/-- Arm D, any number of stores n: every mode j of the Dirichlet chain with stiffness kappa, closed by the J-optimal gains,
has damping ratio squared at least (1/2)(1 - R^2/sqrt(R^4 + c0^2)), R^2 = 4 kappa. The bound does not depend on n. -/
theorem armD_uniform (r w p κ : ℝ) (hr : 0 < r) (hw : 0 < w) (hp : 0 ≤ p) (hκ : 0 ≤ κ) (n j : ℕ) :
    1 / 2 * (1 - (4 * κ) / Real.sqrt ((4 * κ) ^ 2 + c0 r w ^ 2)) ≤
      k2 r w p (4 * κ * Real.sin (j * π / (2 * (n + 1))) ^ 2) ^ 2 /
        (4 * om2 r w (4 * κ * Real.sin (j * π / (2 * (n + 1))) ^ 2)) := by
  obtain ⟨h0, h1⟩ := chain_eig_bounds κ (j * π / (n + 1)) hκ
  have hθ : (j * π / (n + 1)) / 2 = j * π / (2 * (n + 1)) := by
    have : ((n : ℝ) + 1) ≠ 0 := by positivity
    field_simp
  rw [hθ] at h0 h1
  exact zeta_sq_lower r w p _ (4 * κ) hr hw hp h0 h1

end TwoWay

#print axioms TwoWay.riccati_mode
#print axioms TwoWay.zeta_sq_mode
#print axioms TwoWay.mode_hurwitz
#print axioms TwoWay.zeta_sq_lower
#print axioms TwoWay.chain_eigen
#print axioms TwoWay.chain_walls
#print axioms TwoWay.chain_eig_bounds
#print axioms TwoWay.armD_uniform
