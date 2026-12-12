/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Conditional algebraic inequality for a binary-symmetric sensor residual.
Notation follows `theory/universal-floor-2026-12-05/` and
`GTAO/Universal/Gap.lean`: fair source of flip rate `r`, binary symmetric
sensor of error `e` and refresh rate `ν`, bias `b = 1 - 2e`.
A Markov jump process for the sensor and the memory is not formalized here.
-/
module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.SpecialFunctions.Sqrt
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-!
# Finite-speed noisy-sensor XOR excess, as a conditional inequality

Scalar algebra for a binary symmetric sensor. It does not derive a margin
from a Markov generator, and it does not exhibit a sensor-memory system.

The posterior-mean residual is defined as the sum of two scalar pieces:

* a world piece `-4 r A²` in the squared posterior amplitude `A`;
* a sensor piece `-2 ν B (δc - A δa)`, with refresh rate `ν`, weight `B`,
  correct-branch correlation `δc` and anti-branch correlation `δa`.

Their sum is the identity
`R = -4 r A² - 2 ν B (δc - A δa)`.

If `R = 0`, `ν ≠ 0` and `B ≠ 0`, the identity solves the sensor gap
`A δa - δc = 2 r A² / (ν B)`. Define `excess = ν * gap²`. This expression
does not mention a memory graph. It is a lower bound on a physical
dissipation only when those scalars are the gap and the dissipation of a
real design; that identification is not a theorem here.

The amplitude hypothesis
`2 r A² ≥ ν B (1 - b²) M / (1 + b + ν / r)`
is an input. Together with stationarity it is exactly `gap` at least the
attenuated margin. Squaring then gives
`excess ≥ ν ((1 - b²) M / (1 + b + ν / r))²`.
The hypothesis is not derived from stationarity.

Scalar reals can saturate the inequality. That witness is not a Markov
realization. Under `r > 0`, `ν > 0`, `e ∈ (0, 1/2)` and `M > 0` the
right-hand side is strictly positive, so the excess of any scalars meeting
the hypotheses is strictly positive too.
-/

@[expose] public section

open Real

namespace NoisySensorXOR

/-- Bias `b = 1 - 2e` of a binary symmetric channel. -/
noncomputable def bias (e : ℝ) : ℝ := 1 - 2 * e

/-- World contribution `-4 r A²` to the posterior-mean residual. -/
noncomputable def worldResidual (r A : ℝ) : ℝ := -4 * r * A ^ 2

/-- Sensor contribution `-2 ν B (δc - A δa)`. -/
noncomputable def sensorResidual (ν B A δc δa : ℝ) : ℝ :=
  -2 * ν * B * (δc - A * δa)

/-- Posterior-mean residual: world decay plus sensor-memory drive. -/
noncomputable def posteriorResidual (r ν A B δc δa : ℝ) : ℝ :=
  worldResidual r A + sensorResidual ν B A δc δa

/-- Sensor-memory gap `A δa - δc`. -/
noncomputable def sensorGap (A δc δa : ℝ) : ℝ := A * δa - δc

/-- Excess dissipation `ν * gap²`. The expression does not mention a memory
graph. -/
noncomputable def excess (ν gap : ℝ) : ℝ := ν * gap ^ 2

/-- Speed denominator `1 + b + ν / r`. -/
noncomputable def speedDenom (b ν r : ℝ) : ℝ := 1 + b + ν / r

/-- Attenuated margin `(1 - b²) M / (1 + b + ν / r)`. -/
noncomputable def attenuatedMargin (b ν r M : ℝ) : ℝ :=
  (1 - b ^ 2) * M / speedDenom b ν r

/-- **Residual identity.**
`R = -4 r A² - 2 ν B (δc - A δa)`. -/
theorem residual_identity (r ν A B δc δa : ℝ) :
    posteriorResidual r ν A B δc δa =
      -4 * r * A ^ 2 - 2 * ν * B * (δc - A * δa) := by
  unfold posteriorResidual worldResidual sensorResidual
  ring

lemma bias_mem {e : ℝ} (he0 : 0 < e) (he1 : e < 1 / 2) : 0 < bias e ∧ bias e < 1 := by
  unfold bias
  constructor <;> linarith

lemma one_sub_bias_sq {e : ℝ} (he0 : 0 < e) (he1 : e < 1 / 2) : 0 < 1 - (bias e) ^ 2 := by
  obtain ⟨hb0, hb1⟩ := bias_mem he0 he1
  nlinarith

/-- `1 - b² = 4 e (1 - e)`. -/
theorem one_sub_bias_sq_eq (e : ℝ) : 1 - (bias e) ^ 2 = 4 * e * (1 - e) := by
  unfold bias
  ring

lemma speedDenom_pos {b ν r : ℝ} (hb : 0 < b) (hν : 0 < ν) (hr : 0 < r) :
    0 < speedDenom b ν r := by
  unfold speedDenom
  have hrate : 0 < ν / r := div_pos hν hr
  linarith

lemma attenuatedMargin_pos {e r ν M : ℝ} (he0 : 0 < e) (he1 : e < 1 / 2) (hr : 0 < r)
    (hν : 0 < ν) (hM : 0 < M) : 0 < attenuatedMargin (bias e) ν r M := by
  obtain ⟨hb0, _⟩ := bias_mem he0 he1
  exact div_pos (mul_pos (one_sub_bias_sq he0 he1) hM) (speedDenom_pos hb0 hν hr)

lemma attenuatedMargin_eq {e r ν M : ℝ} :
    attenuatedMargin (bias e) ν r M =
      (1 - (bias e) ^ 2) * M / (1 + bias e + ν / r) := by
  unfold attenuatedMargin speedDenom
  rfl

/-- Stationarity of the residual solves the sensor gap. -/
theorem sensorGap_of_stationary {r ν A B δc δa : ℝ} (hν : ν ≠ 0) (hB : B ≠ 0)
    (hR : posteriorResidual r ν A B δc δa = 0) :
    sensorGap A δc δa = 2 * r * A ^ 2 / (ν * B) := by
  have hR' : -4 * r * A ^ 2 - 2 * ν * B * (δc - A * δa) = 0 := by
    rw [← residual_identity]
    exact hR
  have hgap : 2 * ν * B * sensorGap A δc δa = 4 * r * A ^ 2 := by
    unfold sensorGap
    linarith
  have hden : ν * B ≠ 0 := mul_ne_zero hν hB
  rw [eq_div_iff hden]
  linarith

/-- **Conditional excess inequality.** Stationarity turns the residual
identity into `gap = 2 r A² / (ν B)`. The hypothesis `hmargin` is the
further input `2 r A² ≥ ν B * attenuatedMargin`, i.e. `gap` at least that
margin. It is not a consequence of `R = 0`. Under it,
`excess = ν * gap² ≥ ν * (attenuated margin)²`. -/
theorem excess_lower_bound {e r ν M A B δc δa : ℝ}
    (he0 : 0 < e) (he1 : e < 1 / 2) (hr : 0 < r) (hν : 0 < ν) (hM : 0 < M) (hB : 0 < B)
    (hR : posteriorResidual r ν A B δc δa = 0)
    (hmargin : 2 * r * A ^ 2 ≥ ν * B * attenuatedMargin (bias e) ν r M) :
    excess ν (sensorGap A δc δa) ≥
      ν * (attenuatedMargin (bias e) ν r M) ^ 2 := by
  have hgap_eq := sensorGap_of_stationary hν.ne' hB.ne' hR
  set signal := attenuatedMargin (bias e) ν r M
  have hsig : 0 < signal := attenuatedMargin_pos he0 he1 hr hν hM
  have hden : 0 < ν * B := mul_pos hν hB
  have hgap_ge : signal ≤ sensorGap A δc δa := by
    rw [hgap_eq, le_div_iff₀ hden]
    linarith
  have hsq : signal ^ 2 ≤ (sensorGap A δc δa) ^ 2 := by
    nlinarith [hgap_ge, hsig.le]
  unfold excess
  exact mul_le_mul_of_nonneg_left hsq hν.le

/-- The displayed lower bound is strictly positive under the sensor hypotheses. -/
theorem lowerBound_pos {e r ν M : ℝ} (he0 : 0 < e) (he1 : e < 1 / 2) (hr : 0 < r)
    (hν : 0 < ν) (hM : 0 < M) :
    0 < ν * ((1 - (bias e) ^ 2) * M / (1 + bias e + ν / r)) ^ 2 := by
  rw [← attenuatedMargin_eq]
  exact mul_pos hν (sq_pos_of_pos (attenuatedMargin_pos he0 he1 hr hν hM))

/-- **Strict excess, conditional.** For `r > 0`, `ν > 0`, `e ∈ (0, 1/2)` and
`M > 0`, the displayed right-hand side is positive. Any scalars whose
residual vanishes and whose amplitude meets `hmargin` therefore have
`excess > 0`. The parameter signs alone do not produce a dissipation. -/
theorem excess_pos {e r ν M A B δc δa : ℝ}
    (he0 : 0 < e) (he1 : e < 1 / 2) (hr : 0 < r) (hν : 0 < ν) (hM : 0 < M) (hB : 0 < B)
    (hR : posteriorResidual r ν A B δc δa = 0)
    (hmargin : 2 * r * A ^ 2 ≥ ν * B * attenuatedMargin (bias e) ν r M) :
    0 < excess ν (sensorGap A δc δa) := by
  have hlow := excess_lower_bound he0 he1 hr hν hM hB hR hmargin
  have hpos := lowerBound_pos he0 he1 hr hν hM
  rw [attenuatedMargin_eq] at hlow
  exact lt_of_lt_of_le hpos hlow

/-- **Algebraic saturation.** There exist real scalars `A`, `B`, `δc`, `δa`
satisfying `R = 0` and `hmargin` for which `excess` equals the displayed
right-hand side. These scalars are not a Markov jump process, a sensor, or
a memory. -/
theorem excess_bound_saturated_by_scalars {e r ν M : ℝ}
    (he0 : 0 < e) (he1 : e < 1 / 2) (hr : 0 < r) (hν : 0 < ν) (hM : 0 < M) :
    ∃ A B δc δa : ℝ, 0 < B ∧
      posteriorResidual r ν A B δc δa = 0 ∧
      2 * r * A ^ 2 ≥ ν * B * attenuatedMargin (bias e) ν r M ∧
      excess ν (sensorGap A δc δa) =
        ν * ((1 - (bias e) ^ 2) * M / (1 + bias e + ν / r)) ^ 2 := by
  set signal := attenuatedMargin (bias e) ν r M
  have hsig : 0 < signal := attenuatedMargin_pos he0 he1 hr hν hM
  set rad := ν * signal / (2 * r)
  have hrad : 0 ≤ rad := by
    unfold rad
    positivity
  set A := sqrt rad
  have hAsq : A ^ 2 = rad := sq_sqrt hrad
  refine ⟨A, 1, A - signal, 1, by norm_num, ?_, ?_, ?_⟩
  · unfold posteriorResidual worldResidual sensorResidual
    have h4 : 4 * r * A ^ 2 = 2 * ν * signal := by
      rw [hAsq]
      unfold rad
      field_simp [hr.ne']
      ring
    have hδ : (A - signal) - A * 1 = -signal := by ring
    rw [hδ]
    linarith
  · rw [hAsq]
    unfold rad
    field_simp [hr.ne']
    linarith
  · have hgap : sensorGap A (A - signal) 1 = signal := by
      unfold sensorGap
      ring
    rw [hgap, excess]
    unfold signal
    rw [attenuatedMargin_eq]

end NoisySensorXOR
