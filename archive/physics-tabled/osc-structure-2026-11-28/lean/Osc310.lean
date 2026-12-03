import Mathlib

/-! Independent Lean check for `theory/osc-structure-2026-11-28`, written and run by the independent math
reader (28 November 2026, PR #310 head 3ab88895), copied here unchanged except for this header.
Standalone: it is not a module of the `GTAO` library and is not imported by `GTAO.lean`, so
`tools/check_lean.sh` does not build it. Run it from `formal/lean/` in the Lean checkout with
`lake env lean <path to this file>`. What it proves and what it does not: `RESULTS.md`, section Lean. -/

open Real

namespace Osc310

/-! ## Two stores in series (B2) -/

/-- The claimed gains solve the three scalar components of the algebraic Riccati equation
for A = [[0,1],[0,0]], B = [0;1], Q = diag(w,p), R = r, with P12 = r c0, P22 = r c1,
P11 = r c0 c1, gains K = (P12/r, P22/r) = (c0, c1). -/
theorem riccati_two_store (r w p : ℝ) (hr : 0 < r) (hw : 0 ≤ w) (hp : 0 ≤ p) :
    let c0 := Real.sqrt (w / r)
    let c1 := Real.sqrt (p / r + 2 * c0)
    let P11 := r * c0 * c1
    let P12 := r * c0
    let P22 := r * c1
    (w - P12 ^ 2 / r = 0) ∧ (P11 - P12 * P22 / r = 0) ∧ (2 * P12 + p - P22 ^ 2 / r = 0) := by
  intro c0 c1 P11 P12 P22
  have hc0 : 0 ≤ c0 := Real.sqrt_nonneg _
  have hc0sq : c0 ^ 2 = w / r := Real.sq_sqrt (div_nonneg hw hr.le)
  have harg : 0 ≤ p / r + 2 * c0 := by positivity
  have hc1sq : c1 ^ 2 = p / r + 2 * c0 := Real.sq_sqrt harg
  have hrne : r ≠ 0 := hr.ne'
  refine ⟨?_, ?_, ?_⟩
  · show w - (r * c0) ^ 2 / r = 0
    rw [mul_pow, hc0sq]; field_simp; ring
  · show r * c0 * c1 - r * c0 * (r * c1) / r = 0
    field_simp; ring
  · show 2 * (r * c0) + p - (r * c1) ^ 2 / r = 0
    rw [mul_pow, hc1sq]; field_simp; ring

/-- Damping ratio of s^2 + c1 s + c0: ζ^2 = c1^2/(4 c0) = 1/2 + p/(4 √(w r)), for w, r > 0. -/
theorem zeta_sq_two_store (r w p : ℝ) (hr : 0 < r) (hw : 0 < w) (hp : 0 ≤ p) :
    let c0 := Real.sqrt (w / r)
    let c1 := Real.sqrt (p / r + 2 * c0)
    c1 ^ 2 / (4 * c0) = 1 / 2 + p / (4 * Real.sqrt (w * r)) := by
  intro c0 c1
  have hc0pos : 0 < c0 := Real.sqrt_pos.mpr (div_pos hw hr)
  have harg : 0 ≤ p / r + 2 * c0 := by positivity
  have hc1sq : c1 ^ 2 = p / r + 2 * c0 := Real.sq_sqrt harg
  -- r * c0 = sqrt (w r)
  have hkey : Real.sqrt (w * r) = r * c0 := by
    have : w * r = r ^ 2 * (w / r) := by field_simp
    rw [this, Real.sqrt_mul (sq_nonneg r), Real.sqrt_sq hr.le]
  rw [hc1sq, hkey]
  field_simp
  ring

/-- ζ ≥ 1/√2, stated as ζ^2 ≥ 1/2 (ζ ≥ 0). -/
theorem zeta_ge_two_store (r w p : ℝ) (hr : 0 < r) (hw : 0 < w) (hp : 0 ≤ p) :
    let c0 := Real.sqrt (w / r)
    let c1 := Real.sqrt (p / r + 2 * c0)
    1 / 2 ≤ c1 ^ 2 / (4 * c0) := by
  intro c0 c1
  rw [zeta_sq_two_store r w p hr hw hp]
  have : 0 ≤ p / (4 * Real.sqrt (w * r)) := by positivity
  linarith

/-- c0 > 0 at positive prices (the "restoring" coefficient). -/
theorem c0_pos (r w : ℝ) (hr : 0 < r) (hw : 0 < w) : 0 < Real.sqrt (w / r) :=
  Real.sqrt_pos.mpr (div_pos hw hr)

/-- No spectral peak of the level at ν > 0 when c1^2 ≥ 2 c0 (i.e. ζ ≥ 1/√2):
|c0 - ν^2 + i c1 ν|^2 ≥ |c0|^2, so S_x(ν) = σ^2/|…|^2 ≤ S_x(0). -/
theorem no_peak_two_store (c0 c1 ν : ℝ) (h : 2 * c0 ≤ c1 ^ 2) :
    c0 ^ 2 ≤ (c0 - ν ^ 2) ^ 2 + c1 ^ 2 * ν ^ 2 := by
  nlinarith [sq_nonneg (ν ^ 2), mul_nonneg (sub_nonneg.mpr h) (sq_nonneg ν)]

/-- Q-path remark (reader's finding): the two-store window Euler–Lagrange quartic
s^4 + Ω^4 factors over the reals into the closed-loop polynomial of B2 at p = 0
times its mirror, so Q-path and Q-loop share the same exponents. -/
theorem qpath_real_factor (s Ω : ℝ) :
    (s ^ 2 + Real.sqrt 2 * Ω * s + Ω ^ 2) * (s ^ 2 - Real.sqrt 2 * Ω * s + Ω ^ 2) = s ^ 4 + Ω ^ 4 := by
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have e : (s ^ 2 + Real.sqrt 2 * Ω * s + Ω ^ 2) * (s ^ 2 - Real.sqrt 2 * Ω * s + Ω ^ 2)
      = s ^ 4 + Ω ^ 4 + (2 - Real.sqrt 2 ^ 2) * Ω ^ 2 * s ^ 2 := by ring
  rw [e, h2]; ring

/-- The complex factorization of the same quartic (DERIVATION.md:44). -/
theorem qpath_complex_factor (s Ω : ℂ) :
    (s ^ 2 + Complex.I * Ω ^ 2) * (s ^ 2 - Complex.I * Ω ^ 2) = s ^ 4 + Ω ^ 4 := by
  ring_nf; rw [Complex.I_sq]; ring

/-! ## n stores in series (B3): Butterworth roots -/

/-- φ_k = (2k-1)π/(2n). The k-th left-half root is s_k = R · i · e^{i φ_k}. -/
noncomputable def phi (n k : ℕ) : ℝ := (2 * (k : ℝ) - 1) * π / (2 * n)

noncomputable def root (R : ℝ) (n k : ℕ) : ℂ := (R : ℂ) * Complex.I * Complex.exp (Complex.I * (phi n k : ℂ))

/-- Each s_k is a root of the symmetric-root-locus polynomial (-1)^n s^{2n} + R^{2n}. -/
theorem root_is_root (R : ℝ) (n k : ℕ) (hn : 0 < n) :
    (-1 : ℂ) ^ n * (root R n k) ^ (2 * n) + (R : ℂ) ^ (2 * n) = 0 := by
  unfold root
  have hn' : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  have hexp : Complex.exp (Complex.I * (phi n k : ℂ)) ^ (2 * n)
      = Complex.exp (((2 * (k : ℂ) - 1)) * (π * Complex.I)) := by
    rw [← Complex.exp_natCast_mul]
    congr 1
    unfold phi
    push_cast
    field_simp
  have hodd : Complex.exp (((2 * (k : ℂ) - 1)) * (π * Complex.I)) = -1 := by
    rcases Nat.eq_zero_or_pos k with hk | hk
    · subst hk; simp [Complex.exp_neg, Complex.exp_pi_mul_I]
    · obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
      have : ((2 * ((m + 1 : ℕ) : ℂ) - 1)) * (π * Complex.I) = ((2 * m + 1 : ℕ) : ℂ) * (π * Complex.I) := by
        push_cast; ring
      rw [this, Complex.exp_natCast_mul, Complex.exp_pi_mul_I, pow_succ, pow_mul]; simp
  have hI : Complex.I ^ (2 * n) = (-1) ^ n := by rw [pow_mul, Complex.I_sq]
  rw [mul_pow, mul_pow, hexp, hodd, hI]
  have hsq : ((-1 : ℂ) ^ n) * ((-1) ^ n) = 1 := by rw [← mul_pow]; simp
  linear_combination (-(R : ℂ) ^ (2 * n)) * hsq

/-- Real part of s_k is -R sin φ_k; imaginary part R cos φ_k. -/
theorem root_re (R : ℝ) (n k : ℕ) : (root R n k).re = -R * Real.sin (phi n k) := by
  unfold root
  rw [mul_comm Complex.I (phi n k : ℂ), Complex.exp_mul_I]
  simp [Complex.mul_re, Complex.mul_im, ← Complex.ofReal_cos, ← Complex.ofReal_sin]

theorem root_im (R : ℝ) (n k : ℕ) : (root R n k).im = R * Real.cos (phi n k) := by
  unfold root
  rw [mul_comm Complex.I (phi n k : ℂ), Complex.exp_mul_I]
  simp [Complex.mul_re, Complex.mul_im, ← Complex.ofReal_cos, ← Complex.ofReal_sin]

theorem root_abs (R : ℝ) (hR : 0 ≤ R) (n k : ℕ) : ‖root R n k‖ = R := by
  unfold root
  rw [mul_comm Complex.I (phi n k : ℂ), norm_mul, norm_mul, Complex.norm_exp_ofReal_mul_I]
  simp [abs_of_nonneg hR]

/-- φ_k ∈ [π/(2n), π - π/(2n)] for 1 ≤ k ≤ n. -/
theorem phi_bounds (n k : ℕ) (hk1 : 1 ≤ k) (hkn : k ≤ n) :
    π / (2 * n) ≤ phi n k ∧ phi n k ≤ π - π / (2 * n) := by
  have hn : (0 : ℝ) < n := by exact_mod_cast (lt_of_lt_of_le hk1 hkn)
  have hk1' : (1 : ℝ) ≤ k := by exact_mod_cast hk1
  have hkn' : (k : ℝ) ≤ n := by exact_mod_cast hkn
  unfold phi
  constructor
  · rw [div_le_div_iff_of_pos_right (by positivity)]; nlinarith [pi_pos]
  · rw [show π - π / (2 * n) = (2 * n - 1) * π / (2 * n) by rw [eq_div_iff (by positivity)]; field_simp]
    rw [div_le_div_iff_of_pos_right (by positivity)]; nlinarith [pi_pos]

/-- Every listed root is in the open left half-plane (R > 0). -/
theorem root_lhp (R : ℝ) (hR : 0 < R) (n k : ℕ) (hk1 : 1 ≤ k) (hkn : k ≤ n) :
    (root R n k).re < 0 := by
  rw [root_re]
  obtain ⟨h1, h2⟩ := phi_bounds n k hk1 hkn
  have hn : (0 : ℝ) < n := by exact_mod_cast (lt_of_lt_of_le hk1 hkn)
  have hs : 0 < Real.sin (phi n k) := by
    apply Real.sin_pos_of_pos_of_lt_pi
    · exact lt_of_lt_of_le (by positivity) h1
    · exact lt_of_le_of_lt h2 (by linarith [show 0 < π / (2 * n) by positivity])
  nlinarith

/-- Damping ratio ζ_k = -Re s_k / |s_k| = sin φ_k, and every ζ_k ≥ sin(π/(2n)),
with equality at k = 1. -/
theorem damping_min (R : ℝ) (hR : 0 < R) (n k : ℕ) (hk1 : 1 ≤ k) (hkn : k ≤ n) :
    -(root R n k).re / ‖root R n k‖ = Real.sin (phi n k) ∧
    Real.sin (π / (2 * n)) ≤ Real.sin (phi n k) := by
  have hn : (0 : ℝ) < n := by exact_mod_cast (lt_of_lt_of_le hk1 hkn)
  refine ⟨?_, ?_⟩
  · rw [root_re, root_abs R hR.le]; field_simp
  · obtain ⟨h1, h2⟩ := phi_bounds n k hk1 hkn
    have ha : 0 ≤ π / (2 * n) := by positivity
    have hle : π / (2 * n) ≤ π / 2 := by
      rw [div_le_div_iff_of_pos_left pi_pos (by positivity) (by norm_num)]
      have : (1 : ℝ) ≤ n := by exact_mod_cast (le_trans hk1 hkn)
      linarith
    by_cases hc : phi n k ≤ π / 2
    · exact Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) hc h1
    · -- use sin(φ) = sin(π - φ), with π - φ ∈ [π/(2n), π/2]
      rw [← Real.sin_pi_sub (phi n k)]
      apply Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) (by linarith) (by linarith)

theorem damping_k1 (n : ℕ) : phi n 1 = π / (2 * n) := by unfold phi; norm_num

/-- Slowest-mode angle from the decay axis (negative real axis): for k = 1,
-Re s_1 = R cos(π/2 - π/(2n)) and |Im s_1| = R sin(π/2 - π/(2n)). -/
theorem slowest_angle (R : ℝ) (n : ℕ) :
    -(root R n 1).re = R * Real.cos (π / 2 - π / (2 * n)) ∧
    (root R n 1).im = R * Real.sin (π / 2 - π / (2 * n)) := by
  rw [root_re, root_im, damping_k1, Real.cos_pi_div_two_sub, Real.sin_pi_div_two_sub]
  constructor <;> ring

/-- Flat spectrum: S(ν) = σ^2/(ν^{2n} + c) is nonincreasing on ν ≥ 0 (c > 0),
so it has no peak at ν > 0. -/
theorem flat_spectrum (σ c : ℝ) (hc : 0 < c) (n : ℕ) (ν₁ ν₂ : ℝ) (h0 : 0 ≤ ν₁) (h : ν₁ ≤ ν₂) :
    σ ^ 2 / (ν₂ ^ (2 * n) + c) ≤ σ ^ 2 / (ν₁ ^ (2 * n) + c) := by
  apply div_le_div_of_nonneg_left (sq_nonneg σ) (by positivity)
  have := pow_le_pow_left₀ h0 h (2 * n)
  linarith

end Osc310
