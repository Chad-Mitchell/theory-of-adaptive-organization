*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 09 round 2 (coupled physical layers, interfaces, pathwise ruin)

Referee: hostile re-review of revised `TARGET/STEP.md` (fix pass, 5 Dec) against fresh main, `TARGET/PRIOR_XREVIEW.md`, and independent checks in `xreview_code/verify_step09_r2b.py`.
Status: complete

## Rating

The three theorems hold in the scope they state, and the fix pass answers every first-round objection. The shared-knob program is the stationary Schnakenberg entropy production of a finite labelled jump network whose rates lie in a prescribed linear image of nonnegative knobs. At fixed occupation and support that inner program is convex; jointly in `(p,k)` it is not. Bundling positive traffics drops exactly `f KL(P‖Q)+g KL(Q‖P)`. Finite-horizon ruin of a stopped finite monitor is `1−η exp(hT)1`, with the exits left on the diagonal, and that quantity is not a stationary mean.

`Certificates.lean:37–46` is the balanced-flow identity behind the occupancy cancellation and nothing else. The stopped (sub-Markov) semigroup and the joint program are not Lean theorems in this step. The two-KL remainder is not the inequality at `formal/lean/GTAO/FiniteFloorPairwise.lean:75–92`.

This step does not state a currency-free price per bit, and it does not close the “Not shown” list in `README.md`.

## Ratings

| ID | Claim (STEP.md) | Rating | Note |
|----|-----------------|--------|------|
| C1 | Exact stationary total-EP floor for finite `Z`, paired mechanisms, local knobs `k`, boundary conventions (L3–L8) | CORRECT | Labelled Schnakenberg sum under the stated linear ties. A selected bath’s reservoir log can be negative (`−0.653` against pair EP `+3.052`). One-way flux diverges; the `(0,0)` value `0` is the stated convention (the two-variable limit is not unique). |
| C2 | Feasible `(p,k)` matches generator, balance, and stationary distribution (L10) | CORRECT | By construction of `a_e(k)`. Parallel bath labels are part of the technology; the summed generator does not split them. |
| C3 | Occupancy-log increments vanish at stationarity, so reservoir logs sum to total EP (L10) | CORRECT | mpmath 50 decimals, driven 3-cycle: occupancy residual `6.7e−52`, EP equals the reservoir-log sum. |
| C4 | Inner EP convex for fixed `p`, fixed support, linear rates/loss/balance; joint convexity not claimed (L10) | CORRECT | `E` is the sum of the two perspectives `x log(x/y)` and `y log(y/x)`. Hessian determinant is identically 0 and the trace at `(2,5)` is `203/100>0`. Fixed-`p` linear midpoints: 0/40 violations. Joint midpoint `1.698` against average `0.281`. |
| C5 | Shared physical rates: independent-edge tree flow / unrestricted coalescing is not achievability (L10) | CORRECT | Target `p=(0.4,0.1,0.1,0.4)` is stationary at rates `(1,7,7,1)`. The tied system has the unique solution `a=b=−1`. Coalescing those two edges charges `0` against labelled EP `0.336`. |
| C6 | network-floor drops observation ties; nesting is an incentive theorem (L10) | CORRECT | `theory/network-floor-2026-12-05/NOTE.md:5–16` is the untied program; `:13` routes a tree of independent designable rates; `:24` says the sensor tie is dropped and `Ψ` is then only a lower bound. `theory/nesting-2026-11-28/NESTING.md:40–49` is Theorem N (a potential game). |
| C7 | `Σ E(f_i,g_i) = E(f,g) + f KL(P‖Q) + g KL(Q‖P)` (L12–L16) | CORRECT | Sympy difference simplifies to 0. Twenty random 4-vectors, worst residual `1.07e−50`. Same vectors as `check_limits.py`: full `0.54772662`, coarse `0.27898847`, hidden `0.26873815`. |
| C8 | Equality iff the conditional distributions agree (constant flux ratio); omitted jumps contribute their whole EP (L17) | CORRECT | Constant ratio: hidden gap `0`. Unequal ratio: hidden `0.438>0`. Each omitted positive pair drops exactly its own `E≥0`. Both KL terms vanish iff `P=Q` on a positive bundle. |
| C9 | Nested telescope, no Markov assumption, no double-charging, marginal currents do not give a global `(p,k)` (L17) | CORRECT | Two-stage residual `2.8e−17` on gross traffics only. Copying one edge costs `E` twice. C5 is the marginal-current counterexample. |
| C10 | Standard KL chain rule / log-sum; citations to Lean and NOTE (L17) | CORRECT BUT KNOWN | The inequality obtained by dropping the remainder is `edge_superadd` at `formal/lean/GTAO/FiniteFloorPairwise.lean:75–92`. Bookkeeping prior art is `NOTE.md:21`. `NOTE.md:22` is a different novelty claim. The fix pass states the distinction the citation range needs. |
| C11 | Stopped finite monitor: ruin probability `1−η e^{hT}1`, exits kept on the diagonal (L19) | CORRECT | Independent rates `0→1: 1`, `1→0: 0.4`, exits `0.2` and `0.7`, `h=2`, `η=(1,0)`: semigroup, absorbing chain, and power series agree at `0.5617230839016476`. The step’s witness matrix gives `0.60141635`. Zeroing the exits on the diagonal returns ruin `0`. |
| C12 | Same technology can carry the constraint; unstopped stationary distribution is not the survival distribution; stationary EP is not the stopped total (L19) | CORRECT | Occupation share up to `h=3` is `(0.8488, 0.1512)` against reflecting stationary `(0.6, 0.4)`, whose edge EP is `0`. Unkilled `P(at R)=0.0909` against first passage `1−e^{−1}=0.6321`. |
| C13 | Stopped cost is `∫ v(t)·c dt` plus terminal jump charges; non-finite reserves differ; Shannon citation (L19) | CORRECT | Running cost `2.217209565884` and terminal charge `3.932061587312`; series and quadrature agree to `1e−12`. A non-finite reserve has no finite matrix `T`. The warning that ruin is not fixed by the mean loss is `theory/SHANNON_2026-11-21.md:81` (lines 79–80 are Theorem S3, beside it). |
| C13b | Step 04 pathwise ruin on a finite tree (L19), restated at L24 | CORRECT | See F3–F5. The construction is now written in L24 and matches the cited program. |
| F1 | `FiniteFloorPairwise.lean:75–92` does not state the two-KL remainder (L24) | CORRECT | Those lines are `edge_superadd`: `(A−B) log(A/B) ≤ Σ (a−b) log(a/b)`. The remainder term is absent. |
| F2 | Equality at L13–L17 follows by expanding the two logs (L24) | CORRECT | Same expansion as C7. `log(f_i/g_i)=log(f/g)+log(P_i/Q_i)`, then `Σ f_i log(P_i/Q_i)=f KL(P‖Q)` and `−Σ g_i log(P_i/Q_i)=g KL(Q‖P)`. |
| F3 | Finite causal tree: ruin expectation is `Σ P(history)·1_{ever crossed}` (L24) | CORRECT | On a finite history space that sum is the expectation of the crossing indicator. |
| F4 | That coordinate, under allowed mixtures, is the capped program at `STEP_04_causal_network.md:11–15` (L24) | CORRECT | Read at `mission9/universal/STEP_04_causal_network.md` (not inside this snapshot). Line 11 sets `z(u)=(Eℓ, P(ruin), EC, …)` by summing trajectory weights times path accounts, including a stopping-time reserve, and public mixtures give `conv{z(u)}`. Line 13 is the linear program with the path-ruin cap. Line 15 is the first line of the next theorem; the program itself is lines 11 and 13. Private mixtures stay multilinear, which “allowed mixtures” leaves in place. |
| F5 | That program is not a stationary mean-loss cap (L24) | CORRECT | Two finite-tree distributions can share mean loss `1/2` and have crossing probabilities `0` and `1/2`. Step 04 line 13 also says the tree program is complementary to CTMC transport. |
| F6 | L3–L10 is the tied-rate CTMC program; `STEP_01_posterior_transport.md:3–19` is free finite rates without cross-edge ties (L24) | CORRECT | Lines 3–19 of `mission9/universal/STEP_01_posterior_transport.md` assign each arc its own finite weight and tilt. The sentence that names cross-edge ties is line 23, immediately outside the cited range. L3–L10 is the tied stationary program. |
| F7 | Only the potential-cancellation algebra in L10 is `Certificates.lean:37–46` (L24) | CORRECT | That range is `cancel_potential`: `Σ_{i,k} j_{ik}(g_k−g_i)=0` when each row sum equals the corresponding column sum. `#print axioms` gives `[propext, Classical.choice, Quot.sound]`. No `sorryAx`. The file does not mention entropy production. Instantiating `j_{ik}=p_i a_{ik}` and `g=log p` is the occupancy step; that instantiation is outside the theorem. |
| F8 | Neither the stopped (sub-Markov) semigroup nor the joint program is a Lean theorem in this step (L24) | CORRECT | Every theorem in `TARGET/lean/*.lean` was listed. None is `1−η e^{hT}1` or the infimum over `(p,k)`. |

## First-round objections

| Objection in `PRIOR_XREVIEW.md` | Where it is answered | Status |
|---------------------------------|----------------------|--------|
| C10: Lean `:75–92` is the inequality, and the two-KL remainder is not in those lines (`:25`, `:82–94`) | L24, and the source of `edge_superadd` | Answered |
| C13b: “Step 04” was not in the snapshot (`:29`) | L24 writes the history-indicator expectation and cites `STEP_04_causal_network.md:11–15`, which matches | Answered |
| The new Lean files do not formalize the three theorems (`:82–94`) | L24 narrows the citation to `Certificates.lean:37–46` | Answered |
| “Step 01” was not in the snapshot | L24 cites `STEP_01_posterior_transport.md:3–19` | Answered |

The filenames `XREVIEW_STEP_09.md`, `STEP_04_causal_network.md`, and `STEP_01_posterior_transport.md` are not in this snapshot. The line numbers cited for the first-round review match `TARGET/PRIOR_XREVIEW.md`. The two step notes were read from `/workspace/gtao-build/mission9/universal/`.

## Checks

Independent script: `xreview_code/verify_step09_r2b.py` (sympy, mpmath at 50 decimals, numpy). It does not import `TARGET`. An earlier script, `verify_step09_r2.py`, stopped on a singular 2×2 block after `lstsq` had already returned the tied solution `a=b=−1`; the cleaned script is the one relied on here.

**C1–C3.** For each labelled pair, `(f−g)log(f/g)=(f−g)log(a/ā)+(f−g)log(p_z/p_{z'})`. On a stationary 3-cycle the occupancy sum is `6.7×10^{−52}` and total EP equals the sum of the reservoir logs. A partial sum need not stay nonnegative: states `{0,1}`, memory rates `2` and `1`, driving rates `100` and `1`, stationary ratio `p_0/p_1=1/51`. The memory reservoir log is `−0.653` while that pair’s `E` is `+3.052`.

Boundary conventions, checked directly. `E(1,10^{−8})≈18.42` and increases as the reverse flux shrinks, so a one-way positive flux is infinite. Along `f=g→0`, `E=0`. Along `f=exp(−1/g)`, `E→1` (`0.99999982` at `g=10^{−8}`). The value `0` at `(0,0)` is the convention the program states. Heat in energy units still needs the stated temperatures and local detailed balance; the objective is in nats. The infimum is over finite `Z` and over the stated linear images of knobs.

**C4.** `x log(x/y)+y log(y/x)=(x−y)log(x/y)` simplifies to 0. The Hessian determinant of `E` is identically 0, and both diagonal second derivatives `(x+y)/x²` and `(x+y)/y²` are positive on `(0,∞)²`, so the Hessian is positive semidefinite. Affine images in the knobs, at fixed `p`, stay convex: 40 random midpoint tests, 0 violations. Jointly, `E(0.2·8, 0.8)` and `E(0.7·0.5, 0.3)` average `0.281`, and the midpoint `E(0.45·4.25, 0.55)` is `1.698`. Withholding joint convexity is required. Linear balance at fixed `p` is linear in `k`. A nonconvex hardware constraint would take the inner program outside the convex case, as the sentence says.

**C5.** States `(x,m)∈{0,1}²`, world flip rate `1` in both directions, target

`p(0,0)=0.4`, `p(0,1)=0.1`, `p(1,0)=0.1`, `p(1,1)=0.4`.

Memory rates `(a_0,b_0,a_1,b_1)=(1,7,7,1)` give balance residual `2.8×10^{−17}`. Forcing `a_0=a_1` and `b_0=b_1` produces the unique solution `a=b=−1`, which is not a rate. Network-floor’s tree routing (`NOTE.md:13`) assigns designable edges their own rates, so that construction is not an achievability proof once indistinguishable states share a knob (`NOTE.md:24`). Summing the two memory fluxes before charging `E` yields `0` against labelled EP `0.336`.

**C7–C9.** The expansion in F2 is an identity on positive numbers. Both KL terms are nonnegative, so equality with the coarse traffic value holds if and only if `P=Q`, equivalently if `f_i/g_i` is constant on the bundle. A second grouping of the four mid-level traffics telescopes: finest `0.54772662` equals the single coarse term `0.11000689` plus remainders `0.26873815` and `0.16898158`. No Markov property is used. The same arithmetic is what makes separate realizable child currents fail to supply a tied global `(p,k)`, as in C5.

**C10.** `edge_superadd` is the inequality direction of this identity. `TARGET/lean/Transport.lean:44–60` (`path_chain`) is the chain rule for a probability KL on a two-level tree, and `merge_rate_pairs` (`Transport.lean:9–26`) is a weighted inequality. Neither states `f KL(P‖Q)+g KL(Q‖P)` for unnormalized traffics. `NOTE.md:21` points at Horowitz–Esposito and the related partial-EP papers. The sentence that this is not a new physical principle is fair.

**C11–C13.** Row convention `v'=vT`, with ruin exits kept in the diagonal. For the rates above,

`1−η exp(2T)1 = 0.5617230839016476`,

matching the absorbing chain’s ruin mass and an 80-term series. Removing the exits from the diagonal makes `T` conservative and the same formula returns `0`. The witness in `check_limits.py`,

`Q = [[−1.2, 1, 0.2], [0.3, −1.1, 0.8], [0, 0, 0]]`,

gives `0.60141635`.

For a subprobability row `η=(0.2,0.2)` the written formula returns `0.8506`, while the ruin probability of the normalized row is `0.6264`. The formula equals initial cemetery mass plus later absorption. That is the probability of not being still safe, which is the reading the forward equation supports.

Stopping changes the distribution. With `S→R` at rate `1` and `R→S` at rate `10`, the unstopped chance of sitting in `R` at time `1` is `0.0909`; the stopped first-passage probability is `0.6321`. Reflecting `H↔L` at rates `1` and `1.5` is stationary at `(0.6, 0.4)` with edge EP `0`. After adding `L→ruin` at rate `4` and starting at `H`, the occupation share up to time `3` is `(0.8488, 0.1512)`.

Stopped cost on the first stopped (sub-Markov) generator, running rate `c=(0,4)`, terminal charge `7` on either ruin jump: series `2.217209565884 + 3.932061587312`. `scipy.integrate.quad` matches both to `1e−12`.

`theory/SHANNON_2026-11-21.md:81` says the ruin cap need not leave a convex set and that ruin is not determined by the mean loss. Lines 79–80 are Theorem S3. The citation range contains the warning. It is not a proof of the semigroup formula.

## Rerun of the step’s own commands

`python3 -B TARGET/code/check_limits.py` → `PASS`.

- Atomic LP optimum `2.21915956`, realized heat `2.21915956`.
- EP full/coarse/hidden `0.54772662 / 0.27898847 / 0.26873815`, matching the independent two-group identity.
- Ruin by `h=2`: `0.60141635`, matching the independent matrix exponential.
- Nested prefix at `n=32`: `0.2222222222 = 2/9`.

`python3 -B TARGET/code/check.py` → `PASS`. Transport residual `7.11e−15`. Refresh-limit errors `0.795 / 0.1087 / 0.0113 / 0.001134`. No assertion failed. Those checks replay other mission witnesses; the overlapping EP and ruin numbers agree with the independent script.

`python3 -B TARGET/code/check_fixpass.py` → `PASS`. Continuous-sensor output `9.00000000 5.55913988 0.11575478 4.51734687`; one-bit menus `(2, 1.0)` and `(2, 1.5)`; zero-error charges `1.0` and `3.0`. This script does not exercise L3–L19. No numeric mismatch with the claims above.

## Lean

`TARGET/lean_work_link` is a symlink to the Lake project that holds `GTAO/Universal/Certificates.lean`. From that project:

`lake build GTAO.Universal.Certificates` completed, then `lake env lean xreview_code/PrintAxioms.lean` printed axioms. The build warned that the imports predate the module system. Exit code 0.

`#print axioms` on every theorem in `Certificates.lean`:

| Theorem | Lines | Axioms | Lines of STEP.md it covers |
|---------|-------|--------|----------------------------|
| `tariff_converse` | 13–17 | propext, Classical.choice, Quot.sound | none |
| `tariff_witnesses` | 22–24 | same | none |
| `no_constant_exchange` | 26–28 | same | none |
| `aggregate_price` | 31–35 | same | none |
| `cancel_potential` | 37–46 | same | L10, the clause that occupancy-log increments of a balanced flow sum to zero; L24 cites this range. Not the EP identification, not convexity, not the floor. |
| `tilt_square` | 50–52 | same | none |
| `tilt_variance` | 55–70 | same | none |

No axiom list contains `sorryAx`. The header of `Certificates.lean` says the file does not prove CTMC realizability.

`edge_superadd` (`formal/lean/GTAO/FiniteFloorPairwise.lean:75–92`) was read from source. It is the superadditivity inequality. It covers the comparison in L17 and the negative statement in L24 (F1). It does not prove L13–L16.

## Scope

These theorems are the stationary total-EP program with shared linear knobs, the Jeffreys chain rule on stationary traffics, and the stopped finite-state semigroup, plus an explicit finite-tree path-ruin coordinate. They leave joint minimization over occupation and knobs nonconvex, and they do not derive a price per bit for an arbitrary adaptive system.

## Spend

No charging meter in this review session. No separate paid call.
