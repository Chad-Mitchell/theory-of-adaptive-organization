*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 07 replay and Lean coverage

Hostile referee review of `TARGET/STEP.md`. Numerical claims were recomputed in `xreview_code/det_checks.py` (mpmath, 40–50 decimals) and `xreview_code/replay_designs.py` (SVD stationary distribution, same seed, SciPy HiGHS). The author’s scripts were rerun separately. Lean was typechecked with `timeout 55s lake env lean` in `TARGET/lean_work_link`. NumPy 2.5.5 and SciPy 1.18.1, as stated.

Status: finished

## Rating

Every claim in this step checks out. The step is a replay and a bundle of small formal components. It does not state, and does not prove, the universal floor in `README.md:18` / `CORE.md:82`.

No mismatch with the printed transcripts. Both author scripts exit 0 and reprint the claimed lines. `Certificates.lean`, `Transport.lean`, and `Gap.lean` typecheck with exit 0 and no warning text. They contain no `axiom` and no `sorry`. `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, and `AUDIT.json` are byte-identical to `formal/lean/`.

## Ratings

| ID | Claim (STEP.md) | Rating |
|---|---|---|
| N1 | L3–6: 84 designs, learning=84, min C=2.256488, min H−CI=1.153914, raw/corrected edge=−0.580638/0.000320, residual=7.11e-15 | CORRECT |
| N2 | L7–9: binary-prior wells and uniform-budget lowers at p=0.5, 0.9, 0.99 | CORRECT |
| N3 | L10: fast EP=2.559294, world KL=0.458479, finite-speed errors 0.795/0.1087/0.0113/0.001134 | CORRECT |
| N4 | L11: 64 generators, max E(F−Fy)=−0.000043, min H−Φ=0.726780, face gap 0.120198 at u=0.65 | CORRECT |
| N5 | L12: path KL = port sum = 0.649597873 bits; fair BSC = 0.278071905 bits | CORRECT |
| N6 | L13: tariff schedule at the five loss caps | CORRECT |
| I1 | L17: flux-one normalization is double the unit-rate symmetric benchmark; finite-speed and fast runs are different experiments | CORRECT |
| I2 | L17: sample minima are not constants; 0.120198 is the conditioning gap; generators and the tariff LP are not fed the answer | CORRECT |
| L1 | L19: Certificates and Transport typecheck and prove the named finite lemmas | CORRECT |
| L2 | L21: known-boundary citations and the listed unformalized gaps | CORRECT |
| L3 | L23: Gap.lean’s three lemmas typecheck; compactness is not formalized | CORRECT |
| N7 | L27–32: dictionary LP, priced BSC, sensor rates, Jeffreys split, ruin, nested prefix | CORRECT |
| I3 | L35: dictionary is not size-free; BSC(0.1) with charges 1 and 3; both ruin representations; one common nested action | CORRECT |

## Claim notes

### N1 — seeded steered designs

Author `code/check.py` reprints the line exactly. An independent SVD sweep (`replay_designs.py`, seed 20261205) gives

- min C = 2.25648760 → 2.256488
- min H−CI = 1.15391376 → 1.153914
- raw / corrected = −0.58063772 / 0.00031973 → −0.580638 / 0.000320
- positive learning on all 84

The transport residual on the author run is 7.11e-15. The current identity `J2 = J` is algebraic (posterior reparameterization), so that figure is roundoff plus the stationary balance, not a measured physical constant. The corrected edge stays positive on the sample (minimum about 3.2×10⁻⁴) while the raw edge reaches about −0.58. That is a sample fact.

### N2 — binary-prior wells

`S = sinh(ln 4 / 2) = 3/4` exactly. Independent quadratures:

| prior | value | uniform lower |
|---|---|---|
| 0.5 | 3.4298142705094803791 | 0.64 exactly |
| 0.9 | 8.4538326258501908724 | 5.76 exactly |
| 0.99 | 71.694775740216083683 | 63.36 exactly |

Each value is strictly above its lower bound. Printed six-decimal forms match, including round-up of 8.4538326… to 8.453833 and of 71.6947757… to 71.694776.

### N3 — refresh limit

Independent SVD stationary state on the stated 4-state fast generator and on the 8-state chain at refresh 10, 10², 10³, 10⁴:

- fast EP = 2.559294176856 → 2.559294
- added world KL = 0.458478507095 → 0.458479
- absolute errors = 0.795014477, 0.108700233, 0.011295978, 0.001134056

which is the printed `.4g` line. Errors fall by about ten when the refresh rate grows by ten. The three-cycle identity in the same function holds exactly: uniform stationary distribution, entropy production `(a−b) ln(a/b)`.

### N4 — XOR sample and the excluded face

SVD replay: max E(F−Fy) = −0.00004341, min H−Φ = 0.72677981, and the fixed reference gap equals 0.12019799 on all 64 generators.

That gap does not depend on the noise speed. On the product state `μ(x) ⊗ Bern(e)` with `e=0.2`, `r=1`, and `u=P(x=1)`,

- `F = r m ln((1+m)/(1−m))`
- `F_Y = r m b ln((1+b m)/(1−b m))`
- `m = |2u−1|`, `b = 1−2e`

At `u=0.65`, `m=0.3`, `b=0.6`: `F−F_Y = 0.12019799462561293287`, which prints as 0.120198. The same closed form matches the generator expression to 1e−15 at `u ∈ {0.1, 0.5, 0.65, 0.9, 0.99}`. At `u=1/2` both sides are 0, so the strict gap needs `0<|2u−1|`.

### N5 — one causal tree, and a BSC divergence

Exact atom probabilities (denominators 20, 100, 5). Path KL and the sum of the two port log-ratios agree to 0 at 50 decimals: both `0.64959787331235330688`, printing as 0.649597873. This is the chain rule for this four-variable distribution

`P(x) P(v|x) P(z|x,v) P(t|z)` versus `P(x) P(v) P(z|x,v) P(t|v)`,

not a theorem about arbitrary feedback. The fair-BSC figure is `1−h_2(1/5) = 0.27807190511263765213`. Textbook.

### N6 — tariff LP

Actions with error `(1/2, 1/4, 0)`, minute costs `(0,1,2)`, dollar costs `(0,1,3)`, mixture, mean error at most `d`. Independent HiGHS solves reproduce the five rows. The schedule is the piecewise-linear convex envelope of the three vertices:

- minutes `= 2−4d` on `[0, 1/2]`, because both segments have slope 4
- dollars `= minutes` for `d ≥ 1/4`, and `3−8d` for `d ≤ 1/4`

which is `(b, b+max(0, b−1))` with `b=2−4d`. The solver is not handed this formula; the script checks it afterwards. Endpoints `(d=1/4)→(1,1)` and `(d=0)→(2,3)` are the menu already described in `TARGET/ASTRA_FRAMING.md`.

### I1 — flux normalization

At a fair stationary state, directed flux equals half the flip rate. Rate 2 each way is flux 1 each way, and any cost linear in that rate is twice the rate-1 cost.

The symmetric well equals that factor exactly. With the corridor formula in `theory/sensor-price-2026-12-05/NOTE.md:28` at `(e,D,r)=(0.2, 0.35, 1)`,

`Ψ_cont = 1.71490713525474018956`, `2 Ψ_cont − (p=0.5 well) ≈ 10⁻⁴⁰`

at 40 decimals (the working-precision floor). So 3.429814 is the unit-rate symmetric corridor doubled, not a new constant. The prior-dependent wells at 0.9 and 0.99 are larger than that doubled benchmark; the sentence’s “symmetric benchmark” is the fair one.

The finite-speed chain (explicit symbol refreshed at rate `ν`) and the fast decomposition (quasi-steady `y`) are different generators. The error ladder above is the comparison of the two.

### I2 — what the sample numbers are not

Agreed, and visible in the code. The 84-design minima are minima over one seeded family. `0.120198` is `min(F−F_Y)` on the product reference, i.e. the conditioning gap `F−F_Y`, while the sample heat gap is the separate figure 0.726780. The XOR generators are built from a speed list and lognormal sensor rates and are solved by a linear stationary system; nothing interpolates a posterior path. The tariff LP calls HiGHS and only then asserts the piecewise formula.

### L1 — Certificates.lean and Transport.lean

Typecheck: exit 0, no warning text, no `sorry`, no `axiom`. Copies in `TARGET/lean/` and `TARGET/lean_work_link/GTAO/Universal/` match.

What is actually proved:

- `tariff_converse` (`Certificates.lean:13–17`). For `p_i≥0`, sum 1, mean error `(2p0+p1)/4`. Error `≤1/4` forces minute cost `≥1` and dollar cost `≥1`. Error `≤0` forces the costs to be 2 and 3. Hand proof: minutes `= 2−(2p0+p1)`, so the error constraint is exactly minutes `≥1`; dollars `= minutes + p2 ≥ 1`. The zero-error case removes `p0` and `p1`.
- `tariff_witnesses` (`:22–24`). `ledger(0,1,0)=(1/4,1,1)` and `ledger(0,0,1)=(0,2,3)`. The two bounds are attained. This is only those two caps, not the five-point schedule (that schedule is N6).
- `no_constant_exchange` (`:26–28`). No `r` with `r=1` and `2r=3`. That is nonproportionality of the cost pairs `(1,1)` and `(2,3)`. Arithmetic, now machine-checked.
- `aggregate_price` (`:31–35`). Summing `I_i ≤ K c_i`. True, and only that.
- `cancel_potential` (`:38–46`). Node balance `∑_k j_{ik}=∑_k j_{ki}` implies `∑_{i,k} j_{ik}(g_k−g_i)=0`. Standard circulation-versus-gradient cancellation. Proved as stated. It does not by itself identify `j` with a stationary CTMC.
- `tilt_square` and `tilt_variance` (`:50–70`). `4ab(b−t)(t−a) ≤ (b−a)² t²` is the expansion of `((a+b)t−2ab)²≥0`, with no domain hypothesis; equality at `t=2ab/(a+b)`. The variance form needs `d_i∈[a,b]`, `p` a probability, and `ab≥0`, because the chord `d² ≤ (a+b)d−ab` is then multiplied by `4ab`. It is sharp for a two-point distribution on the endpoints at that `t` (checked: `a=1,b=4,t=1.6`, variance `= 1.44` on both sides). It is weaker than the intermediate bound `(b−t)(t−a)` at other means. “Sharp” in the denominator-cleared form is fair; “sharp for every mean” would not be.
- `merge_rate_pairs` (`Transport.lean:9–26`). For `A,B≥0` and positive `a_i,b_i`,
  `(A∑a−B∑b) ln((∑a)/(∑b)) ≤ ∑(A a_i−B b_i) ln(a_i/b_i)`.
  This is the weighted form of the repository lemma `edge_superadd` at `formal/lean/GTAO/FiniteFloorPairwise.lean:75–92` (the case `A=B=1`), proved from `log_sum_le` at lines 41–73 as the file says.
- `atom_traffic` (`:29–30`) and `split_column` (`:35–40`) are scalar algebra: cancelling `m_i,m_j`, and distributivity. They are the bookkeeping identities behind the dictionary reconstruction. They do not prove existence of a realizing process. The paragraph that lists them also says the full posterior transport equivalence is not machine-checked (L2), so the narrow reading is the one the step itself adopts.
- `path_chain` (`:44–60`). For a positive finite stochastic kernel `k` (and positive, not necessarily normalized, `q` and `b`),
  `∑_{i,j} p_i k_{ij} ln((p_i k_{ij})/(q_i b_{ij})) = ∑_i p_i ln(p_i/q_i) + ∑_i p_i ∑_j k_{ij} ln(k_{ij}/b_{ij})`.
  This is the two-level chain rule. It is not a formalization of arbitrary causal kernels, which L2 states.

No lemma assumes the universal floor as a hypothesis.

### L2 — citations and the negative list

- `formal/lean/GTAO/FiniteFloorPairwise.lean:41–73` is `log_sum_le`.
- `formal/lean/BATCH2_PLAN.md:40–59` is the T60 table: stationary flux destruction (`destruction_identity`) and the explicit boundary that `Q̇_M ≥ kT I_alt` stays a hypothesis (lines 57–59).
- `measurement/CLAIM_MAP_v2.md:927` is the LEAN-SCOPE row: selected links, not the physical argument as a whole.

Search of `formal/lean/**/*.lean` finds no formalization of posterior-transport equivalence, an interpolation or binary-ladder limit, finite-speed weak compactness, or a general measurable-channel theorem. `formal/lean/GTAO/Rnd/SelfRef/Transport.lean` is a polygon comparison, not this transport. `formal/lean/GTAO/Rnd/CopyAdditivity.lean` records that the mutual-information chain rule is not formalized. A two-level finite identity is not that theorem. Manifests and `AUDIT.json` are unchanged (diffs exit 0).

### L3 — Gap.lean

Typecheck exit 0, no warnings.

- `coarse_KL` (`Gap.lean:10–16`) is `log_sum_le` on each row: forgetting a fiber cannot raise KL of positive arrays. That is the log-sum half of the FLUX converse, already stated at `theory/flux-floor-2026-12-04/NOTE.md:5`. **CORRECT BUT KNOWN** as mathematics; the file really does contain this packaging. The rating of the whole L3 claim stays CORRECT because the step does not present the inequality as new (L2 points at the existing log-sum).
- `fast_edge` (`:20–29`). For `J≥0`, `t>0`, `J ln((t+J)/t) ≤ J²/t`, from `ln(1+x)≤x`. This is the entropy production of an edge whose backward flux is `t` and forward flux is `t+J`, and it is `O(1/t)` at fixed net current. `theory/network-floor-2026-12-05/NOTE.md:13` says routed production falls as `1/t` and does not display `J²/t`. The checker at `network_floor_check.py:73–75` uses the symmetric split, fluxes `(t+|j|±j)/2`, whose production is `j ln(1+2j/t) ≤ 2j²/t`. Same estimate, different split of the traffic. The lemma is true for the convention it states; it is not a quotation of a formula in the note.
- `xor_face` (`:34–51`). For `0<b<1`, `0<m<1`, `r>0`,
  `r m b ln((1+b m)/(1−b m)) < r m ln((1+m)/(1−m))`.
  Proved in Lean by `b<1` and strict increase of `ln((1+x)/(1−x))`. With `m=|2u−1|` and `b=1−2e` this is exactly `F_Y<F` on the product noise-equilibrium state derived under N4, for every `0<|2u−1|<1`. The file does not mention compactness, sequences, or an observation fiber. The step’s own sentence says the compactness exclusion is not formalized. That limitation is accurate.

### N7 — second script

Author `code/check_limits.py` reprints the block and exits 0. Independent values:

- Dictionary: 65 tilts × 2 labels = 130 columns. HiGHS optimum `2.219159556477`, realized heat equal to it within `1e−15`, flux constraint residual `2e−16`. Prints as 2.21915956. This sits about 0.504 above `Ψ_cont(0.2,0.35)=1.71490713525` (`NOTE.md:28`), so it is not that corridor value.
- Priced BSC. Critical-point equation `0.4 log2((1−q)/q)·(1+2p) = h2(q)−h2(0.1)` with `q=0.1+0.8p`. Root `p=0.34736195977`, units per bit `1/max ratio = 3.47605550257`. Grid maximum on 9999 interior points does not exceed it. Prints match.
- Sensor rates `∫ 2y·1_{y<1/2} + 6y·1_{y≥1/2} = 5/2` and `∫ 2(1−y)` with the same split `= 3/2`.
- Jeffreys split of `(0.4,0.15,0.25,0.3)` against `(0.22,0.33,0.13,0.1)`, which are positive vectors of masses 1.1 and 0.78, not probabilities. Full / coarse / hidden `= 0.547726618824 / 0.278988470177 / 0.268738148647`, residual `1e−16`. The chain rule does not need the vectors to be probabilities. Prints match.
- Ruin at time 2. Series `expm` of the 3×3 generator and of the stopped 2×2 block agree to about `1e−50`: absorption probability `0.6014163546507521`. SciPy’s scaling-and-squaring agrees to `1e−15`. Prints as 0.60141635.
- Nested prefix. For even `n`, the common action is `x=1/3` and the weighted square loss is `(2/9)(1−2^{−n})`. At `n=32` this is `0.222222222170482`, and `2/9 = 0.222222222222…`. Both print as 0.2222222222 at ten decimals. The difference is `(2/9)·2^{−32} ≈ 5.17×10⁻¹¹`. The transcript does not claim the prefix equals the limit.

### I3 — scope sentences on the second script

The dictionary is two fixed posteriors and a tilt grid on `[e^{−4}, e^{4}]`, not a size-free minimization. The priced channel is a BSC with crossover 0.1 (the `0.8p+0.1` output bias) and mean charge `(1−p)·1+p·3=1+2p`. Ruin compares the full absorbing generator with the stopped subgenerator. The nested example minimizes squared error by a single action, the weighted mean of the targets, with nonnegative weights `2^{−k}`. All four sentences match the code.

## Not claimed, so not scored as proved

The universal floor, an arbitrary-sensor price, nesting as a general rule, and currency for every adaptive system are outside this step. `README.md:18` remains open. Sample minima, one causal tree, one BSC price, and three Lean files of finite algebra do not close it.

## Mismatches

None against the printed transcripts or the typecheck claims.
