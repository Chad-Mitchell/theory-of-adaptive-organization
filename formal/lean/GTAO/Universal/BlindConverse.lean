/-
Copyright (c) 2026 Chad Mitchell. Public domain (CC0).
Mission 9 universal floor, `theory/universal-floor-2026-12-05/`. Lean covers only the lemmas stated here.
-/
module

public import GTAO.FiniteFloorPairwise
public import Mathlib.Tactic

/-!
# Step 04 finite converse (Mission 9)

Finite, strictly positive distributions. Three pieces:
1. `kl_kernel_cancel`: one paid cut. Real distribution μ(h)K(v|h)R(r|h,v), blind distribution μ(h)K'(v|h)R(r|h,v):
   the downstream kernel R cancels, KL = Σ_h μ(h) Σ_v K log(K/K').
2. `kl_coin`: data processing onto a loss indicator S (log-sum on S and its complement).
3. `binKL_mono`: binary KL kl(a,b) is monotone in b on [a,1).
Iterating 1 over the cuts of a finite causal trajectory gives the chain rule of Step 04.
-/

@[expose] public section


namespace GTAO.Universal.M9
open scoped BigOperators

/-- KL on a finite type (positive distributions). -/
noncomputable def KL {α : Type*} [Fintype α] (P Q : α → ℝ) : ℝ :=
  ∑ a, P a * Real.log (P a / Q a)

/-- Binary relative entropy. -/
noncomputable def binKL (a b : ℝ) : ℝ :=
  a * Real.log (a / b) + (1 - a) * Real.log ((1 - a) / (1 - b))

/-- One cut: the downstream kernel cancels in the KL of the trajectory distributions. -/
theorem kl_kernel_cancel {H V Rr : Type*} [Fintype H] [Fintype V] [Fintype Rr]
    (μ : H → ℝ) (K K' : H → V → ℝ) (R : H → V → Rr → ℝ)
    (hμ : ∀ h, 0 < μ h) (hK : ∀ h v, 0 < K h v) (hK' : ∀ h v, 0 < K' h v)
    (hR : ∀ h v r, 0 < R h v r) (hRsum : ∀ h v, ∑ r, R h v r = 1) :
    (∑ h, ∑ v, ∑ r, μ h * K h v * R h v r *
        Real.log ((μ h * K h v * R h v r) / (μ h * K' h v * R h v r)))
      = ∑ h, μ h * ∑ v, K h v * Real.log (K h v / K' h v) := by
  apply Finset.sum_congr rfl; intro h _
  rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro v _
  have hμ' := hμ h; have hk := hK h v; have hk' := hK' h v
  have e : ∀ r, (μ h * K h v * R h v r) / (μ h * K' h v * R h v r) = K h v / K' h v := by
    intro r; have := hR h v r; field_simp
  simp_rw [e]
  rw [← Finset.sum_mul, ← Finset.mul_sum, hRsum h v]; ring

/-- Data processing onto a coin (indicator of a set `S`). -/
theorem kl_coin {α : Type*} [Fintype α] [DecidableEq α] (P Q : α → ℝ) (S : Finset α)
    (hP : ∀ a, 0 < P a) (hQ : ∀ a, 0 < Q a) :
    (∑ a ∈ S, P a) * Real.log ((∑ a ∈ S, P a) / ∑ a ∈ S, Q a)
      + (∑ a ∈ Sᶜ, P a) * Real.log ((∑ a ∈ Sᶜ, P a) / ∑ a ∈ Sᶜ, Q a) ≤ KL P Q := by
  unfold KL
  rw [← Finset.sum_add_sum_compl S]
  exact add_le_add (FiniteFloor.log_sum_le S (fun a _ => hP a) (fun a _ => hQ a))
    (FiniteFloor.log_sum_le Sᶜ (fun a _ => hP a) (fun a _ => hQ a))

/-- The variable part of binary KL: `binKL a x = (a log a + (1-a) log (1-a)) + g a x`. -/
noncomputable def gpart (a x : ℝ) : ℝ := -(a * Real.log x) - (1 - a) * Real.log (1 - x)

theorem gpart_hasDeriv (a x : ℝ) (hx0 : 0 < x) (hx1 : x < 1) :
    HasDerivAt (gpart a) (-(a / x) + (1 - a) / (1 - x)) x := by
  have h1 : HasDerivAt (fun y => Real.log y) (1 / x) x := by
    simpa [one_div] using Real.hasDerivAt_log hx0.ne'
  have h2 : HasDerivAt (fun y => Real.log (1 - y)) (-1 / (1 - x)) x := by
    have hsub : HasDerivAt (fun y : ℝ => 1 - y) (-1) x := by
      simpa using (hasDerivAt_id x).const_sub 1
    have := hsub.log (by linarith)
    simpa using this
  have := ((h1.const_mul a).neg).sub (h2.const_mul (1 - a))
  convert this using 1
  · funext y; simp [gpart]
  · field_simp; ring

theorem gpart_monoOn {a c : ℝ} (ha0 : 0 < a) (hc1 : c < 1) :
    MonotoneOn (gpart a) (Set.Icc a c) := by
  apply monotoneOn_of_deriv_nonneg (convex_Icc a c)
  · intro x hx
    have hx0 : 0 < x := lt_of_lt_of_le ha0 hx.1
    have hx1 : x < 1 := lt_of_le_of_lt hx.2 hc1
    exact (gpart_hasDeriv a x hx0 hx1).continuousAt.continuousWithinAt
  · intro x hx
    rw [interior_Icc] at hx
    have hx0 : 0 < x := lt_trans ha0 hx.1
    have hx1 : x < 1 := lt_trans hx.2 hc1
    exact (gpart_hasDeriv a x hx0 hx1).differentiableAt.differentiableWithinAt
  · intro x hx
    rw [interior_Icc] at hx
    have hx0 : 0 < x := lt_trans ha0 hx.1
    have hx1 : x < 1 := lt_trans hx.2 hc1
    rw [(gpart_hasDeriv a x hx0 hx1).deriv]
    have hxa : a < x := hx.1
    have h1x : 0 < 1 - x := by linarith
    have : -(a / x) + (1 - a) / (1 - x) = (x - a) / (x * (1 - x)) := by
      field_simp; ring
    rw [this]; apply div_nonneg <;> nlinarith

/-- Binary KL is monotone in its second argument on `[a,1)`. -/
theorem binKL_mono {a b c : ℝ} (ha0 : 0 < a) (ha1 : a < 1) (hab : a ≤ b) (hbc : b ≤ c)
    (hc1 : c < 1) : binKL a b ≤ binKL a c := by
  have hb0 : 0 < b := lt_of_lt_of_le ha0 hab
  have hc0 : 0 < c := lt_of_lt_of_le hb0 hbc
  have hb1 : b < 1 := lt_of_le_of_lt hbc hc1
  have key := gpart_monoOn ha0 hc1 ⟨hab, hbc⟩ ⟨le_trans hab hbc, le_refl c⟩ hbc
  unfold binKL
  rw [Real.log_div ha0.ne' hb0.ne', Real.log_div ha0.ne' hc0.ne',
    Real.log_div (by linarith) (by linarith), Real.log_div (by linarith) (by linarith)]
  unfold gpart at key
  nlinarith [key]

/-- **Step 04, one cut, assembled.** Real distribution `P = μ K R`, blind distribution `Q = μ K' R`; a loss set `S`
of trajectories with real mean `D = P(S)` and blind mean `D' = Q(S)`. If `0 < D ≤ D0 ≤ D' < 1`
then the paid information `Σ_h μ(h) KL(K(h)‖K'(h))` is at least `kl(D‖D0)`. -/
theorem blind_converse_one_cut {H V Rr : Type*} [Fintype H] [Fintype V] [Fintype Rr]
    [DecidableEq (H × V × Rr)]
    (μ : H → ℝ) (K K' : H → V → ℝ) (R : H → V → Rr → ℝ)
    (hμ : ∀ h, 0 < μ h) (hK : ∀ h v, 0 < K h v) (hK' : ∀ h v, 0 < K' h v)
    (hR : ∀ h v r, 0 < R h v r) (hRsum : ∀ h v, ∑ r, R h v r = 1)
    (hPsum : ∑ t : H × V × Rr, μ t.1 * K t.1 t.2.1 * R t.1 t.2.1 t.2.2 = 1)
    (hQsum : ∑ t : H × V × Rr, μ t.1 * K' t.1 t.2.1 * R t.1 t.2.1 t.2.2 = 1)
    (S : Finset (H × V × Rr)) (D0 : ℝ)
    (hD : 0 < ∑ t ∈ S, μ t.1 * K t.1 t.2.1 * R t.1 t.2.1 t.2.2)
    (hDD0 : ∑ t ∈ S, μ t.1 * K t.1 t.2.1 * R t.1 t.2.1 t.2.2 ≤ D0)
    (hD0Q : D0 ≤ ∑ t ∈ S, μ t.1 * K' t.1 t.2.1 * R t.1 t.2.1 t.2.2)
    (hQ1 : ∑ t ∈ S, μ t.1 * K' t.1 t.2.1 * R t.1 t.2.1 t.2.2 < 1) :
    binKL (∑ t ∈ S, μ t.1 * K t.1 t.2.1 * R t.1 t.2.1 t.2.2) D0
      ≤ ∑ h, μ h * ∑ v, K h v * Real.log (K h v / K' h v) := by
  set P : H × V × Rr → ℝ := fun t => μ t.1 * K t.1 t.2.1 * R t.1 t.2.1 t.2.2 with hPdef
  set Q : H × V × Rr → ℝ := fun t => μ t.1 * K' t.1 t.2.1 * R t.1 t.2.1 t.2.2 with hQdef
  have hP : ∀ t, 0 < P t := fun t => by
    have := hμ t.1; have := hK t.1 t.2.1; have := hR t.1 t.2.1 t.2.2; positivity
  have hQ : ∀ t, 0 < Q t := fun t => by
    have := hμ t.1; have := hK' t.1 t.2.1; have := hR t.1 t.2.1 t.2.2; positivity
  -- KL(P‖Q) equals the paid information
  have hKL : KL P Q = ∑ h, μ h * ∑ v, K h v * Real.log (K h v / K' h v) := by
    rw [← kl_kernel_cancel μ K K' R hμ hK hK' hR hRsum]
    unfold KL
    rw [Fintype.sum_prod_type, Finset.sum_congr rfl]
    intro h _
    rw [Fintype.sum_prod_type]
  have hcoin := kl_coin P Q S hP hQ
  have hcS : ∑ a ∈ Sᶜ, P a = 1 - ∑ a ∈ S, P a := by
    have := Finset.sum_add_sum_compl S P; linarith
  have hcQ : ∑ a ∈ Sᶜ, Q a = 1 - ∑ a ∈ S, Q a := by
    have := Finset.sum_add_sum_compl S Q; linarith
  rw [hcS, hcQ] at hcoin
  have hD1 : ∑ t ∈ S, P t < 1 := lt_of_le_of_lt (le_trans hDD0 hD0Q) hQ1
  have hmono := binKL_mono hD hD1 hDD0 hD0Q hQ1
  have : binKL (∑ t ∈ S, P t) (∑ t ∈ S, Q t) ≤ KL P Q := by
    unfold binKL; linarith
  rw [← hKL]; linarith

end GTAO.Universal.M9


/- Fix-pass extension. Keep Ace's original declarations above unchanged.
   The path layers must really factor as history × next symbol. -/
namespace GTAO.Universal.M9
open scoped BigOperators

/-- Project positive finite path distributions through one nonnegative weight. Zeros
    of the weight are dropped in both sums, not treated as positive masses. -/
theorem weighted_logsum {α : Type*} [Fintype α] (P Q w : α → ℝ)
    (hp : ∀ i, 0 < P i) (hq : ∀ i, 0 < Q i) (hw : ∀ i, 0 ≤ w i) :
    (∑ i, P i*w i) * Real.log ((∑ i, P i*w i)/(∑ i, Q i*w i)) ≤
      ∑ i, P i*w i*Real.log (P i/Q i) := by
  classical
  let s := Finset.univ.filter (fun i => 0 < w i)
  have pass (h : α → ℝ) (hz : ∀ i, w i = 0 → h i = 0) :
      ∑ i ∈ s, h i = ∑ i, h i := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro i _ hi
    apply hz i
    by_contra hn
    exact hi (by simp [s, lt_of_le_of_ne (hw i) (Ne.symm hn)])
  have key := FiniteFloor.log_sum_le s (a := fun i => P i*w i) (b := fun i => Q i*w i)
    (fun i hi => mul_pos (hp i) (Finset.mem_filter.mp hi).2)
    (fun i hi => mul_pos (hq i) (Finset.mem_filter.mp hi).2)
  have ratio : ∀ i ∈ s, P i*w i*Real.log (P i*w i/(Q i*w i)) =
      P i*w i*Real.log (P i/Q i) := by
    intro i hi
    rw [mul_div_mul_right _ _ (ne_of_gt (Finset.mem_filter.mp hi).2)]
  rw [Finset.sum_congr rfl ratio,
    pass (fun i => P i*w i) (by intro i h; simp [h]),
    pass (fun i => Q i*w i) (by intro i h; simp [h]),
    pass (fun i => P i*w i*_) (by intro i h; simp [h])] at key
  exact key

/-- A randomized loss coin, including histories of loss exactly 0 or 1. -/
theorem bounded_loss_dpi {α : Type*} [Fintype α] (P Q ℓ : α → ℝ)
    (hp : ∀ i, 0 < P i) (hq : ∀ i, 0 < Q i)
    (ps : ∑ i, P i = 1) (qs : ∑ i, Q i = 1)
    (hℓ : ∀ i, 0 ≤ ℓ i ∧ ℓ i ≤ 1) :
    binKL (∑ i, P i*ℓ i) (∑ i, Q i*ℓ i) ≤ KL P Q := by
  have h := add_le_add (weighted_logsum P Q ℓ hp hq (fun i => (hℓ i).1))
    (weighted_logsum P Q (fun i => 1-ℓ i) hp hq (fun i => sub_nonneg.mpr (hℓ i).2))
  have comp (A : α → ℝ) (hs : ∑ i, A i = 1) :
      ∑ i, A i*(1-ℓ i) = 1-∑ i, A i*ℓ i := by
    simp only [mul_sub, mul_one, Finset.sum_sub_distrib, hs]
  rw [comp P ps, comp Q qs, ← Finset.sum_add_distrib] at h
  apply h.trans_eq
  unfold KL
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- KL on the next path layer: each element corresponds to exactly one
    (old history, new symbol); both path distributions use their actual factorization. -/
theorem path_layer {H V T : Type*} [Fintype H] [Fintype V] [Fintype T]
    (e : T ≃ H × V) (P Q : H → ℝ) (p q : T → ℝ) (k b : H → V → ℝ)
    (hp : ∀ i, 0 < P i) (hq : ∀ i, 0 < Q i)
    (hk : ∀ i j, 0 < k i j) (hb : ∀ i j, 0 < b i j)
    (hs : ∀ i, ∑ j, k i j = 1)
    (pf : ∀ t, p t = P (e t).1*k (e t).1 (e t).2)
    (qf : ∀ t, q t = Q (e t).1*b (e t).1 (e t).2) :
    KL p q = KL P Q + ∑ i, P i*KL (k i) (b i) := by
  unfold KL
  simp_rw [pf, qf]
  let f : H × V → ℝ := fun t => P t.1*k t.1 t.2*
    Real.log ((P t.1*k t.1 t.2)/(Q t.1*b t.1 t.2))
  change (∑ t, f (e t)) = _
  rw [e.sum_comp f, Fintype.sum_prod_type, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  have split (j : V) : f (i,j) =
      (P i*Real.log (P i/Q i))*k i j+P i*(k i j*Real.log (k i j/b i j)) := by
    dsimp [f]
    rw [mul_div_mul_comm, Real.log_mul (ne_of_gt (div_pos (hp i) (hq i)))
      (ne_of_gt (div_pos (hk i j) (hb i j)))]
    ring
  simp_rw [split, Finset.sum_add_distrib, ← Finset.mul_sum, hs, mul_one]

/-- Any finite number of causal ports, with history-dependent kernels. This is
    the path KL to kernel-divergence identity, not a model of optimal blind policies. -/
theorem path_chain_n (H V : ℕ → Type*) [∀ n, Fintype (H n)] [∀ n, Fintype (V n)]
    (e : ∀ n, H (n+1) ≃ H n × V n) (P Q : ∀ n, H n → ℝ)
    (k b : ∀ n, H n → V n → ℝ)
    (hp : ∀ n i, 0 < P n i) (hq : ∀ n i, 0 < Q n i)
    (hk : ∀ n i j, 0 < k n i j) (hb : ∀ n i j, 0 < b n i j)
    (hs : ∀ n i, ∑ j, k n i j = 1)
    (pf : ∀ n t, P (n+1) t = P n (e n t).1*k n (e n t).1 (e n t).2)
    (qf : ∀ n t, Q (n+1) t = Q n (e n t).1*b n (e n t).1 (e n t).2)
    (init : P 0 = Q 0) (N : ℕ) :
    KL (P N) (Q N) = ∑ n ∈ Finset.range N, ∑ i, P n i*KL (k n i) (b n i) := by
  induction N with
  | zero =>
    simp [KL, init, (hq 0 _).ne']
  | succ n ih =>
    rw [path_layer (e n) (P n) (Q n) _ _ _ _ (hp n) (hq n) (hk n) (hb n)
      (hs n) (pf n) (qf n), ih, Finset.sum_range_succ]

/-- Final composition with any bounded loss on histories and the proved sum
    of kernel divergences. As in the original one-cut result, D is the actual
    loss and blind feasibility is an explicit input. Logs are natural. -/
theorem bounded_loss_converse {α : Type*} [Fintype α] (P Q ℓ : α → ℝ)
    (hp : ∀ i, 0 < P i) (hq : ∀ i, 0 < Q i)
    (ps : ∑ i, P i = 1) (qs : ∑ i, Q i = 1) (hℓ : ∀ i, 0 ≤ ℓ i ∧ ℓ i ≤ 1)
    (D₀ B : ℝ) (chain : KL P Q = B) (hD : 0 < ∑ i, P i*ℓ i)
    (hDb : (∑ i, P i*ℓ i) ≤ D₀) (hblind : D₀ ≤ ∑ i, Q i*ℓ i)
    (hQ1 : (∑ i, Q i*ℓ i) < 1) :
    binKL (∑ i, P i*ℓ i) D₀ ≤ B := by
  exact (binKL_mono hD (lt_of_le_of_lt (hDb.trans hblind) hQ1) hDb hblind hQ1).trans
    ((bounded_loss_dpi P Q ℓ hp hq ps qs hℓ).trans_eq chain)

/-- On each occupied free-information fiber, mix the real read distributions
    with their actual pre-read history probabilities. -/
noncomputable def blindRead {H V G : Type*} [Fintype H] [DecidableEq G]
    (P : H → ℝ) (k : H → V → ℝ) (free : H → G) (h : H) (v : V) : ℝ :=
  (∑ i ∈ Finset.univ.filter (fun i => free i = free h), P i*k i v) /
    (∑ i ∈ Finset.univ.filter (fun i => free i = free h), P i)

/-- Many-cut version: blind factorization is specified, not a hypothesis
    equating an unknown information budget to the conclusion. Unpaid kernels
    cancel exactly. The right side is the finite conditional-MI expression. -/
theorem blind_converse_many_cut (H V G : ℕ → Type*)
    [∀ n, Fintype (H n)] [∀ n, Fintype (V n)] [∀ n, DecidableEq (G n)]
    (e : ∀ n, H (n+1) ≃ H n × V n) (P Q : ∀ n, H n → ℝ)
    (k b : ∀ n, H n → V n → ℝ) (free : ∀ n, H n → G n) (paid : ℕ → Bool)
    (choice : ∀ n, b n = if paid n then blindRead (P n) (k n) (free n) else k n)
    (hp : ∀ n i, 0 < P n i) (hq : ∀ n i, 0 < Q n i)
    (hk : ∀ n i j, 0 < k n i j) (hb : ∀ n i j, 0 < b n i j)
    (hs : ∀ n i, ∑ j, k n i j = 1)
    (pf : ∀ n t, P (n+1) t = P n (e n t).1*k n (e n t).1 (e n t).2)
    (qf : ∀ n t, Q (n+1) t = Q n (e n t).1*b n (e n t).1 (e n t).2)
    (init : P 0 = Q 0) (N : ℕ) (ℓ : H N → ℝ) (hℓ : ∀ i, 0 ≤ ℓ i ∧ ℓ i ≤ 1)
    (ps : ∑ i, P N i = 1) (qs : ∑ i, Q N i = 1)
    (D₀ : ℝ) (hD : 0 < ∑ i, P N i*ℓ i) (hDb : (∑ i, P N i*ℓ i) ≤ D₀)
    (hblind : D₀ ≤ ∑ i, Q N i*ℓ i) (hQ1 : (∑ i, Q N i*ℓ i) < 1) :
    binKL (∑ i, P N i*ℓ i) D₀ ≤ ∑ n ∈ Finset.range N,
      if paid n then ∑ i, P n i*KL (k n i) (blindRead (P n) (k n) (free n) i) else 0 := by
  have chain := path_chain_n H V e P Q k b hp hq hk hb hs pf qf init N
  apply (bounded_loss_converse _ _ ℓ (hp N) (hq N) ps qs hℓ D₀ _ chain hD hDb hblind hQ1).trans_eq
  apply Finset.sum_congr rfl
  intro n _
  rw [choice n]
  cases paid n <;> simp [KL, (hk n _ _).ne']

end GTAO.Universal.M9


end
