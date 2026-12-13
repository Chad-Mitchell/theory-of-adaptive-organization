# Theorem 5 (Paper 1): complete proof with explicit constants

Supplement to papers/paper1/NOISY_SENSOR_PAPER.tex, Section "Finite response rate" (Theorem 5, eq:rate-premium; Open Problem 4).
Source commit: d5ede8a1e8d7ac172f64aaecb97b51a2fd823a65. Verification: verify_thm5.py (uses thm5core.py and thm5const.py).

Notation is the paper's. Everything below is for the ideal fast channel with a binary symmetric channel (crossover 0<e<1/2) and the
symmetric telegraph world (flip rate r). Time is rescaled so that r=1. Since all rates scale together,
H_Γ(D; r) = r · H_{Γ/r}(D; 1), so the statement with general r follows at the end.

## 0. Objects and elementary facts

* Λ = log((1-e)/e) (so h_H = Λ, h_L = −Λ, h_* = 0), S0 = sinh(Λ/2) = b/√ρ.
* β(z) = β_+(z) = exp[2 arsinh(cosh(z/2)/S0)] (eq:branches). B(z) = ∫_0^z β, A(t) = B(2 artanh t).
* F(m) = |m| A(|m|), an even function of m ∈ (−1,1). Then H_fast(D) = M_D B(λ_D) = F(M_D) (eq:symmetric-floor with r=1).
* For a reading y ∈ {H, L}: u_y(z) = σ(z + h_y), s_y = √(u_y(1−u_y)), and v_y = u_y − ξ_y s_y/√β with ξ_H = +1, ξ_L = −1.
* For a memory state s: z_s = log(p_{1s}/p_{0s}), t_s = 2q_s − 1 = tanh(z_s/2), m_s = d_s t_s (d_s = ±1 the action sign).
  Loss ≤ D is equivalent to m̄ := E m_S ≥ M_D. World balance gives E t_S = 0.
* Reading-resolved edge traffic: f = k^y_{st} p(y,s), with p(y,s) = Σ_x p_{xs} w_{xy}, so Σ_y p(y,s) = P_s.

Facts used (all elementary; checked numerically in T1–T2):

* (E1) β is even and increasing in |z|, β(0) = coth²(Λ/4) > 1 (= 9 at e = 0.2).
* (E2) (log β)'(z) = sinh(z/2)/√(S0² + cosh²(z/2)), so |(log β)'| < 1.
* (E3) F is smooth and strictly convex on (−1,1) and increasing on [0,1): F'' = 2A' + mA'' ≥ 2A'/(1+m) > 0 for m ≥ 0 by
  eq:convexity (which uses E2), and F is even.
* (E4) For the BSC the logistic inequality of Section 3.1 is an equality. With q = σ(z) (the paper's v = σ(z + h_*)):
  (β−1)(q − u_y) = −2ξ_y √β s_y for β = β_+. Consequently v_y := u_y − ξ_y s_y/√β satisfies |v_y − u_y| = s_y/√β (by definition)
  and v_H − v_L = (s_H + s_L)(β+1)/(√β(β−1)) > 0. (Checked pointwise, relative tolerance 1e−9, in T2.)
* (E5) v_y' > 0 everywhere, for both readings and every e. In t = tanh(z/2), with w = √ρ and R = √(1−b²t²),
  v_H' = w(1−t²)(1−bt)/(4R³) > 0 (as |bt| < 1), and v_L'(z) = v_H'(−z) by reflection. So c_v := min_{y,|z|≤ζ} v_y' > 0 on every
  compact I. (Closed form checked against the direct derivative for e = 0.01…0.49 in T2.)

## 1. Lower bound (Steps 1–5)

Fix τ ∈ (0, M_D), ζ = 2 artanh τ, I = [−ζ, ζ], and 0 < ζ0 < ζ, I0 = [−ζ0, ζ0], g0 = ζ − ζ0. Define

* ρ_I = F(τ) − F(M_D) − F'(M_D)(τ − M_D) > 0,
* V = max_{y, z∈I} |v_y(z)|, c_v = min_{y, z∈I} v_y'(z) (must be > 0; see E5), d = min_{y, z∈I} s_y/√β,
* κ = 1/(2(1+V)), c_S = β(0) · min{ 1/(16ζ²), κ² c_v²/12 },
* C_a = 1 + 1/d, C_g = 1/d, K1 = (8 c_S ρ_I)^{−1/2}, a3 = 4 log cosh(ζ0/2)/ρ_I, Long = 2ζ0/(c_S g0³).

Write Δ = s_M − H_fast(D) for an admissible memory with loss ≤ D and exit-rate cap Γ (eq:rate-cap).

### Lemma 1 (exact decomposition — Step 1, first half)
For every admissible finite memory (any graph; cycles allowed)

  s_M = Σ_s P_s F(m_s) + Σ_a S_a,

where a runs over reading-resolved unordered active edges and S_a ≥ 0 is the θ-integral of the quadratic eq:quadratic with β = β_+.

*Proof.* The derivation of eq:edge-certificate in Section 3.1 is an identity: H_y = Σ_x J_x ΔV_x + jΔ(log P + G) + S_a
(subtracting Σ_x J_x ΔV_x + jΔG from the adjusted-heat identity leaves exactly the integral of eq:quadratic; this was re-derived
line by line: Σ_x J_x ΔV_x = ∫β(J_1 − jq)z′dθ, J_1 = ju − Tu(1−u)z′, jΔG = ∫j(β−1)(q−v)z′dθ). For the BSC with β = β_+ the
discriminant of the quadratic in (j, z′) is zero (E4), so it is a perfect square and S_a ≥ 0. Summing over edges and readings,
log P + G is a common memory-state potential and the marginal memory current is divergence-free, so that term vanishes (no tree or
detailed-balance assumption). By joint stationarity, Σ_edges Σ_x J_x ΔV_x = −Σ_s W_s (V_1 − V_0)(z_s) = Σ_s P_s t_s B(z_s) (κ = 0,
W_s = −P_s t_s), and t B(2 artanh t) = F(t) = F(m) because F is even. ∎ (Numerically: T4, 0 failures; S_a two ways: T3.)

### Lemma 2 (Jensen split — Step 1, second half)
With m̄ = E m_S ≥ M_D and R_{m̄}(m) = F(m) − F(m̄) − F'(m̄)(m − m̄),

  Δ = Σ_s P_s R_{m̄}(m_s) + [F(m̄) − F(M_D)] + Σ_a S_a, all three terms ≥ 0.

Hence (a) Σ_a S_a ≤ Δ and (b) Pr(z_S ∈ I) ≤ Δ/ρ_I.

*Proof.* The split uses Σ P_s(m_s − m̄) = 0. Nonnegativity: E3 and m̄ ≥ M_D. For (b): z ∈ I ⟺ |m| ≤ τ. R_{m̄} is convex in m and
decreasing for m < m̄, so on [−τ, τ] it is ≥ R_{m̄}(τ). Also ∂R_{m̄}(m)/∂m̄ = F''(m̄)(m̄ − m) ≥ 0 for m ≤ m̄, so
R_{m̄}(τ) ≥ R_{M_D}(τ) = ρ_I. ∎ (The sketch fixed the tangent point implicitly; the monotonicity in m̄ is the missing line.)

### Lemma 3 (single-edge slack — Step 2)
Orient an edge with distinct posteriors so that z0 < z1; reading y, marginal traffics f, g > 0, j = f − g, J = f u(z0) − g u(z1),
a(z) = j u(z) − J (u = u_y). Then a(z0) = g(u(z1) − u(z0)) > 0, a(z1) = f(u(z1) − u(z0)) > 0, a is affine in u, hence a > 0 on
[z0, z1], and

  S_a = ∫_{z0}^{z1} β(z) [J − j v_y(z)]² / a(z) dz.     (exact)

*Proof.* Along the mass interpolation e^{z(θ)} = M_1/M_0 is a ratio of affine functions, so z is monotone; Tu(1−u)z′ = a.
Changing variables θ → z, the integrand becomes [βa² + (β−1)(q−u)ja + j²s²]/a. By E4, (β−1)(q−u) = −2ξ_y√β s, so the numerator
is (√β a − ξ_y s j)² = β(a − ξ_y s j/√β)² = β(J − j v_y)². ∎ (T3: z-form vs θ-form, 0 failures.)

Edges whose endpoints have equal posterior have S_a = ∫ j²/T dθ ≥ 0 and cross no cut; they are kept in Σ S_a and ignored below.

**Corollary 3′ (cubic slack).** Let δ_a = |[z0, z1] ∩ I| and B_a = |j| + |J|. Then S_a ≥ c_S B_a δ_a³.

*Proof.* 0 < a ≤ B_a, so S_a ≥ (β(0)/B_a) ∫_K g², g = J − jv_y, K = [z0,z1] ∩ I. If |j| ≤ κB_a then |J| ≥ (1−κ)B_a and
|g| ≥ (1−κ)B_a − κV B_a = B_a/2, so ∫_K g² ≥ B_a² δ_a/4 ≥ B_a² δ_a³/(16ζ²) (δ_a ≤ 2ζ). If |j| > κB_a then g is monotone with
|g′| = |j| v_y′ ≥ κ c_v B_a. Let z_* minimize |g| on K (an interior zero of g if one exists, otherwise an endpoint, by
monotonicity; g need not vanish anywhere). Then |g(z)| ≥ κ c_v B_a |z − z_*| on K and ∫_K g² ≥ κ² c_v² B_a² δ_a³/12. ∎ (T5c, every edge of every tested memory, 0 failures.)

### Lemma 4 (cut current — Step 3)
For z ∈ I0 let K(z) be the hidden-state-1 memory current from {z_s ≤ z} to {z_s > z}. Then K(z) = Σ_{a: z0_a ≤ z < z1_a} J_a
= −Σ_{z_s ≤ z} P_s t_s and

  Σ_a J_a ℓ_a = ∫_{I0} K ≥ M_D ζ0 − a3 Δ,    ℓ_a = |[z0_a, z1_a] ∩ I0|.

*Proof.* Sum hidden-1 balance (memory inflow = −W_s = P_s t_s) over the left set; internal edges cancel. With E t = 0, for
z ≥ 0: K(z) = E[t⁺] − Σ_{0 < z_s ≤ z} P_s t_s ≥ E|t|/2 − tanh(z/2) Pr(z_S ∈ I) ≥ M_D/2 − tanh(|z|/2) Δ/ρ_I (E|t| ≥ m̄ ≥ M_D);
z < 0 symmetric. Integrate: ∫_{−ζ0}^{ζ0} tanh(|z|/2) dz = 4 log cosh(ζ0/2). ∎ (T5d: edge-side and mass-side computed
independently and compared; inequality 0 failures.)

### Lemma 5 (long edges — Step 4)
Call an edge with ℓ_a > 0 *long* if an endpoint lies outside I. Then δ_a ≥ g0, so by Cor. 3′ and Lemma 2(a)
Σ_long B_a ≤ Δ/(c_S g0³) and Σ_long |J_a| ℓ_a ≤ 2ζ0 Δ/(c_S g0³) = Long · Δ. ∎ (T5e.)

### Lemma 6 (local edges and the cap — Step 5)
For *local* edges (ℓ_a > 0, both endpoints in I), with T_a = f + g and U_a = ∫_{z0}^{z1} a dz:

1. |J| ≤ C_a a(z) + C_g |J − j v_y(z)| for z on the edge. (a + g = j(u − v_y), |u − v_y| = s/√β ≥ d, J = ju − a.)
2. a(z) = f(u(z) − u(z0)) + g(u(z1) − u(z)) ≤ (f(z−z0) + g(z1−z))/4, so U_a ≤ T_a δ_a²/8; also U_a ≤ B_a δ_a.
   With Cor. 3′: U_a² ≤ T_a B_a δ_a³/8 ≤ T_a S_a/(8c_S).
3. ∫|J − jv_y| ≤ (∫ βg²/a)^{1/2} (∫ a/β)^{1/2} ≤ √(S_a U_a/β(0)) (weighted Cauchy–Schwarz).
4. **The cap enters here.** f leaves s and g leaves t, both with posterior in I; per state and reading the exit rates sum to ≤ Γ,
   and Σ_y p(y,s) = P_s, so Σ_local T_a ≤ Γ Pr(z_S ∈ I) ≤ ΓΔ/ρ_I.

Summing (Cauchy–Schwarz twice): Σ_local U_a ≤ √(Σ T_a Σ S_a/(8c_S)) ≤ K1 Δ √Γ and

  Σ_local |J_a| ℓ_a ≤ C_a Σ U_a + C_g √(Σ S_a Σ U_a/β(0)) ≤ Δ [C_a K1 √Γ + C_g √(K1/β(0)) Γ^{1/4}]. ∎ (T5f.)

### Theorem 5, lower half (explicit)
Combining Lemmas 4–6 (local + long ≥ total), every term is linear in Δ, so for **every** Γ > 0 (not only Γ large):

  Δ ≥ c1(Γ)/√Γ,   c1(Γ) = M_D ζ0 / [ C_a K1 + C_g √(K1/β(0)) Γ^{−1/4} + (a3 + Long) Γ^{−1/2} ],

and c1(Γ) increases to c1(∞) = M_D ζ0/(C_a K1). The bound holds uniformly over memory size and topology, cycles included:
only per-edge identities, divergence-free marginal current, and stationarity were used.

**Benchmark e = 0.2, D = 0.35** (parameters chosen by grid search to maximize c1(100)): τ = 0.22847, ζ = 0.46516,
ζ0 = 0.11427, ρ_I = 0.12238, β(0) = 9, V = 0.75258, c_v = 0.16829, d = 0.11172, c_S = 1.7290e−3, K1 = 24.306,
C_a = 9.9507, C_g = 8.9507, a3 = 0.05332, Long = 3059.5. Then

  c1(1) = 1.03e−5, c1(100) = 6.2e−5, c1(10⁴) = 1.25e−4, c1(∞) = 1.417e−4.

This is explicit and very loose: the paper's optimized numerics give excess·√Γ ≈ 0.99.

**General (e, D).** Every constant above is an explicit function of (e, D) and the two free parameters (τ, ζ0); E5 guarantees
c_v > 0 for small ζ, so c1 > 0 for every 0 < e < 1/2, 0 < D < 1/2. The script tabulates c1 for e ∈ {0.1,…,0.4},
D ∈ {0.1,…,0.45}. The constant degenerates as D → 1/2 (M_D → 0, I shrinks) and is pointwise, not uniform, in (e, D), as the
paper already says.

## 2. Upper bound (Step 6) with an explicit constant

### Construction L_n (n ≥ 2 edges, parameter c_η > 0; we use c_η = 1)
η = c_η/n². Vertices z_i = −Z + 2Zi/n, i = 0..n; end wells of mass (1−η)/2, the n−1 interior vertices of mass η/(n−1) each;
p_{1i} = P_i σ(z_i). MAP actions. Z is the unique root of (1−η)tanh(Z/2) + (η/(n−1)) Σ_int |tanh(z_i/2)| = M_D
(left side continuous and increasing in Z), so E m_S = M_D exactly (loss exactly D) and a := tanh(Z/2) ∈ (M_D, M_D/(1−η)].
By symmetry E t_S = 0. Cut currents K_i = −Σ_{k ≤ i} P_k t_k ∈ (0, M_D/2].

On edge i (z0 = z_i < z1 = z_{i+1}, midpoint z_*): j = K_i/(v_H − v_L)(z_*), j_H = j, j_L = −j, prescribe J_y = j_y v_y(z_*), i.e.

  f_y = j_y (u_y(z1) − v_y(z_*))/(u_y(z1) − u_y(z0)),  g_y = f_y − j_y,  k^y_{i,i+1} = f_y/p(y,i),  k^y_{i+1,i} = g_y/p(y,i+1).

Existence of Z is ensured by 1 − η > M_D (as Z → ∞ the left side tends to 1 for odd n and to 1 − η/(n−1) for even n, both
≥ 1 − η, with equality only for n = 2); Lemma 7 assumes η0 < 1 − M_D.
Then J_H + J_L = K_i and j_H + j_L = 0, which are exactly the cut equations, so the prescribed distribution is the (unique, by
irreducibility) stationary distribution. f_y, g_y > 0 whenever δ/8 < d_min (below). *Change from the paper:* the sketch rescales the
Section 3.3 edge by K_i/k; here the per-edge hidden current is set directly by J_y = j_y v_y(z_*), which matches the cut current
exactly and makes the slack bound one line. Both give O(n⁻²) slack; the constants of Lemma 7 apply only to this variant (for the
paper's rescaled midpoint traffics the reviewer's interval check gives n²ΣS ≈ 1.2577 at n = 8, versus 0.9552 here).

### Lemma 7 (explicit bounds for L_n, n ≥ n0)
Let η0 = c_η/n0², a_max = M_D/(1−η0), Zmax = 2 artanh a_max, Zmin = 2 artanh M_D, and on [−Zmax, Zmax]:
β_max = β(Zmax), V1 = max_y |v_y′|, d_min / d_max = min / max_y s_y/√β, Dv = min (v_H − v_L), u′_min = min_y u_y(1−u_y).
Assume Zmax/(4n0) < d_min, η0 < 1 − M_D, and 2c_η/(1−η0) ≤ n0³ (the last makes the well exit bound A_w n ≤ A n⁴). Then for n ≥ n0:

1. Slack. On an edge, |J_y − j_y v_y(z)| ≤ j V1 |z − z_*| and a_y(z) ≥ j(d_min − δ/8), so
   S_y ≤ j β_max V1² δ³/(12(d_min − δ/8)). With j ≤ M_D/(2Dv), δ ≤ 2Zmax/n and n edges × 2 readings:
   Σ S ≤ slack/n², slack = M_D β_max V1² 8 Zmax³/(12 Dv (d_min − Zmax/(4n0))).
2. Jensen. By Lemma 1 with m̄ = M_D, Δ_n = Σ_s P_s R_{M_D}(m_s) + Σ S. Interior m ∈ [0, a]: R ≤ max(R(0), R(a_max));
   wells: R(a) ≤ (a − M_D)(F′(a_max) − F′(M_D)) with a − M_D ≤ M_D η/(1−η0). So Jensen ≤ jens/n²,
   jens = c_η max(R(0), R(a_max)) + M_D c_η (F′(a_max) − F′(M_D))/(1−η0).
3. Exit rate. f_y(edge i) + g_y(edge i−1) ≤ j_max (2d_max + δ/8)/(u′_min δ), p(y,i) ≥ e P_i, δ ≥ 2Zmin/n, P_int = η/(n−1):
   peak exit ≤ A n⁴, A = M_D (2d_max + Zmax/(4n0))/(4 Dv Zmin u′_min e c_η). (Wells: ≤ A_w n ≤ A n⁴, checked.)

So Δ_n ≤ Bc/n² with Bc = slack + jens, and exit(L_n) ≤ A n⁴.

### Theorem 5, upper half (explicit)
H_Γ is nonincreasing in Γ. For Γ ≥ Γ0 = A n0⁴ take n = ⌊(Γ/A)^{1/4}⌋ ≥ n0: L_n is admissible (exit ≤ A n⁴ ≤ Γ) and
1/n² < ((n+1)/n)² √A/√Γ ≤ ((n0+1)/n0)² √A/√Γ, so

  H_Γ(D) − H_fast(D) ≤ c2/√Γ,  c2 = Bc √A ((n0+1)/n0)².

**Benchmark** (c_η = 1, n0 = 8): slack = 0.9552, jens = 1.9944, Bc = 2.9496, A = 5.9911, **c2 = 9.138 for Γ ≥ Γ0 = A n0⁴ ≤ 24,540**.
Extension to small Γ: on the finite list n = 2..14 the peak exit R_n of L_n is strictly increasing (R_2 = 6.87990…,
R_14 = 45,556.4… > Γ0), and for Γ ∈ [R_n, R_{n+1}], H_Γ − H_fast ≤ Δ_n ≤ Δ_n √R_{n+1}/√Γ (H_Γ is an infimum, so the ladder
gives an upper bound). The largest product is 8.0137 (n = 2); all others are below 2.4. This was computed two ways:
floating point in verify_thm5.py (n = 2..256, max 8.0137, up to R_256 ≈ 5.596·10⁹), and with interval arithmetic in
astra_interval_check.py (n = 2..14, roots bracketed, log tails bounded). Hence at the benchmark **Δ ≤ 9.14/√Γ for every Γ ≥ 6.88**.
The ladders themselves have excess·√(peak exit) ≈ 1.197 for n = 64…4096 (a numerical estimate, not a proved limit); the paper's
optimized memories reach ≈ 0.99.

General (e, D): Lemma 7 is explicit for every (e, D) (choose n0 with Zmax/(4n0) < d_min). With c_η = 1 fixed the constant is poor
for small D (e.g. 1.7·10⁴ at e = 0.2, D = 0.1); optimizing c_η helps but was not pursued.

## 3. Restoring r
With rates measured in units of r: c1(Γ/r) r √(r/Γ) ≤ H_Γ(D) − H_fast(D), for all Γ > 0, and H_Γ(D) − H_fast(D) ≤ c2 r √(r/Γ)
for Γ/r ≥ Γ0 (≥ 6.88 at the benchmark with the computed extension). This is eq:rate-premium with explicit constants.

## 4. Audit of the paper's sketch: what changed, what was missing, what was wrong

1. **No step is false.** Each of the six steps holds as stated, with the details above.
2. Step 1: the sketch does not say where the tangent is taken. Lemma 2 takes it at m̄ = E m_S and uses monotonicity in m̄; an
   equally valid, shorter route takes it at M_D: Σ P_s F(m_s) − F(M_D) = Σ P_s R_{M_D}(m_s) + F′(M_D)(m̄ − M_D) ≥ Σ P_s R_{M_D}(m_s).
3. Step 3: "at least M_D/4 near zero" made explicit as M_D/2 − tanh(|z|/2)·Pr(z_S ∈ I); integrated form in Lemma 4.
4. Step 4: the "Δ below a fixed threshold" case split is unnecessary: the final inequality is linear in Δ, so the **lower bound holds
   for every Γ > 0**, which is stronger than "Γ/r sufficiently large".
5. Step 5: U_a ≤ C T_a δ_a² needs δ_a to be the full edge length (true for local edges). The Γ^{1/4} term comes from a weighted
   Cauchy–Schwarz, ∫|J − jv_y| ≤ √(S_a U_a/β(0)), which the sketch does not state.
6. Step 2 needs c_v = min v_y′ > 0 on I. By E5 this holds on every compact I at every e, so it is not a restriction.
7. Step 6: the per-edge construction here is a variant (J_y = j_y v_y(z_*)) of the paper's. The sketch's orders (O(δ³) slacks,
   O(n⁻²) Jensen excess, O(n⁴) peak exit, n ≍ Γ^{1/4}) hold for both; the explicit constants of Lemma 7 are proved for the variant
   only. (For the paper's rescaled midpoint rule, before rescaling J_y = ξ_y v_y(z_*) + O(δ) and the total current stays bounded away
   from zero, so the same orders follow; its constants were not derived.)
8. **Rigor of the numbers:** verify_thm5.py evaluates the extrema V, c_v, d, d_min, d_max, V1, Dv, u′_min on a 40,001-point grid
   with a heuristic margin (twice the largest sampled slope), which is not by itself a proof. The second, rigorous route: at the
   benchmark these functions have closed forms in t = tanh(z/2) (w = √ρ, R = √(1−b²t²)): v_H′ = w(1−t²)(1−bt)/(4R³),
   s_H/√β = w(R−w)/(2b(1+bt)), v_H − v_L = (R−w)/(bR), with L by reflection. v_H′ and s_H/√β have t-derivatives with the signs of
   bt² − 2ρt − b and wR − 1 − bt, both negative on the benchmark intervals, so their extrema sit at interval endpoints (L by
   reflection); the gap v_H − v_L has derivative −wbt/R³, so its maximum is at t = 0 and its minimum at the endpoints; u′_H =
   w²(1−t²)/(4(1+bt)²) is minimized at an endpoint.
   astra_interval_check.py evaluates them in interval arithmetic: c1(∞) ∈ 1.417533…·10⁻⁴, c2 ∈ 9.13717…, Γ0 = 39,306.0… in its
   printed (n0+1)⁴ form, which is larger than the A n0⁴ = 24,540 threshold used here, so it also certifies Γ ≥ A n0⁴. These agree with the grid values (1.41736·10⁻⁴, 9.13752); the grid values are slightly more conservative.
   The closed forms were checked against the direct definitions to 1e−15, and the sign conditions were checked at the interval endpoints.
   For general (e, D) only the grid route has been run.

## 5. Still open (from Open Problem 4)

* The leading coefficient. Proved at the benchmark: 1.4·10⁻⁴ ≤ liminf ≤ limsup of (H_Γ − H_fast)√Γ ≤ 9.14 at the benchmark (lower bound loose by ~7,000×);
  numerics ≈ 0.99. Not attempted to sharpen.
* The mean-activity cap (conjectured r²/𝒜): not attempted.
* Finite-size corrections at fixed memory size, and restricted affinities: not attempted.
