*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 09 (coupled physical layers, interfaces, pathwise ruin)

Referee: hostile review of `TARGET/STEP.md` against fresh main (read-only) and independent checks in `xreview_code/verify_step09.py`.
Status: complete

## Rating

The three theorems hold in the scope they actually state. The shared-knob program is the stationary Schnakenberg entropy-production floor for a finite Markov technology with linear rate ties; it is convex in the knobs at fixed occupation and support, and not jointly convex in `(p,k)`. The bundle identity is an equality, not only the log-sum inequality already in the repo. Finite-horizon ruin on a stopped finite monitor is the defective semigroup `1−η exp(hT)1`, and that quantity is not the stationary mean of the unstopped chain.

Nothing here is a universal price per bit. The step does not close the “Not shown” list in `README.md`. Joint minimization over occupation and hardware size is left nonconvex. The new Lean files typecheck and do not formalize these three theorems. One citation, “Step 04”, is not in this tree.

## Ratings

| ID | Claim (STEP.md) | Rating | Note |
|----|-----------------|--------|------|
| C1 | Exact stationary total-EP floor for finite `Z`, paired mechanisms, local knobs `k` (L3–L8) | CORRECT | Schnakenberg pair sum under the stated linear ties. Memory/selected-bath heat is a different, signed, partial sum; the paragraph says so. |
| C2 | Feasible `(p,k)` matches generator, balance, and stationary distribution (L10) | CORRECT | By construction of `a_e(k)`. A generator does not split parallel labels uniquely; EP uses the labels. |
| C3 | Occupancy-log increments vanish at stationarity, so reservoir logs sum to total EP (L10) | CORRECT | Driven 3-cycle, 60 decimals: occupancy residual `∼10^{-62}`, EP = medium EP. |
| C4 | Inner EP convex for fixed `p`, fixed support, linear rates/loss/balance; joint convexity not claimed (L10) | CORRECT | Hessian of `E` positive semidefinite (det 0). Joint midpoint fails: `1.698 > 0.281`. Fixed-`p` linear midpoints: 0/40 violations. |
| C5 | Shared physical rates: independent-edge tree flow / unrestricted coalescing is not achievability (L10) | CORRECT | Balanced `p` realized by rates `(1,7,7,1)`; shared-knob equations force `a=b=−1`. “Step 01” is not in this tree. |
| C6 | network-floor drops observation ties; nesting is an incentive theorem (L10) | CORRECT | `theory/network-floor-2026-12-05/NOTE.md:5–16` omits the tie; `:24` says the constraint is dropped and `Ψ` is then only a lower bound. `theory/nesting-2026-11-28/NESTING.md:40–49` is Theorem N (potential game), not CTMC feasibility. |
| C7 | `Σ E(f_i,g_i) = E(f,g) + f KL(P‖Q) + g KL(Q‖P)` (L12–L16) | CORRECT | Sympy residual 0. Same four-vector split as `check_limits.py`: full `0.54772662`, coarse `0.27898847`, hidden `0.26873815`. |
| C8 | Equality iff the conditional distributions agree (constant flux ratio); omitted jumps contribute their whole EP (L17) | CORRECT | Constant ratio: gap `0`. Unequal ratio: gap `0.2687…>0`. Each omitted pair drops exactly its own `E≥0`. |
| C9 | Nested telescope, no Markov assumption, no double-charging, marginal currents do not give a global `(p,k)` (L17) | CORRECT | Three-level residual `∼10^{-60}`. The identity is arithmetic on traffics. C5 is the marginal-current counterexample. |
| C10 | Standard KL chain rule / log-sum; citations to Lean and NOTE (L17) | CORRECT BUT KNOWN | Inequality form is `edge_superadd` at `formal/lean/GTAO/FiniteFloorPairwise.lean:75–92`. Bookkeeping prior art is `NOTE.md:21`. `NOTE.md:22` is a different novelty claim. The exact KL split is not in those lines. |
| C11 | Stopped finite monitor: ruin probability `1−η e^{hT}1`, exits kept on the diagonal (L19) | CORRECT | Agrees with the full absorbing semigroup to `∼10^{-62}`. Dropping the exit from the diagonal reports ruin `0` against true `0.5617…`. |
| C12 | Same technology can carry the constraint; unstopped stationary distribution is not the survival distribution; stationary EP is not the stopped total (L19) | CORRECT | Occupation share `(0.849, 0.151)` vs reflecting stationary `(0.6, 0.4)`. Unkilled `P(at ruin)=0.0909` vs first passage `0.632`. |
| C13 | Stopped cost is `∫ v(t)·c dt` plus terminal jump charges; non-finite reserves differ; Shannon citation (L19) | CORRECT | Quadrature matches the semigroup series to `∼10^{-14}`. Shannon `:81` does say ruin is not determined by the mean loss. |
| C13b | “Step 04 covers pathwise ruin on its finite tree” (L19) | UNPROVED-BY-REVIEW | No Step 04 file in this snapshot. |

## Checks

Independent script: `xreview_code/verify_step09.py` (sympy, mpmath at 60 decimals, numpy). It does not import `TARGET`.

**C1–C3.** For a stationary jump process, `E(p_z a, p_{z'} ā)=(f−g)log(f/g)` splits into the medium term `(f−g)log(a/ā)` plus the occupancy term `(f−g)log(p_z/p_{z'})`. On a driven 3-cycle the occupancy sum is `∼10^{-62}` and the two EP expressions agree. That is why reservoir logs of every labelled pair sum to total EP at stationarity, and why a selected bath (a partial sum) need not be nonnegative. Heat in energy units still needs the stated temperatures and local detailed balance; the objective itself is in nats.

Boundary conventions, checked directly: `E(1,10^{-30})≈69.08` and keeps growing, so a one-way positive flux is infinite. Along `f=g→0`, `E→0`. Along `f=exp(−1/g)`, `E→1` (value `0.993` at `g=10^{-3}`). The two-variable limit at `(0,0)` does not exist. Setting the absent edge to 0 is the lower-semicontinuous convention and matches deleting the edge; it is not continuity.

The program quantifies over finite `Z` and over linear images of nonnegative knobs. That is the technology in L3–L8, not every adaptive system. Empty set as `+∞` is the usual infimum.

**C4.** `E(x,y)=(x−y)log(x/y)` has Hessian determinant 0 and positive trace on `(0,∞)^2` (at `(2,5)`, eigenvalues `2.03` and `0`). It is the sum of the two perspectives `(x,y)↦x log(x/y)` and `(x,y)↦y log(y/x)`. For fixed `p`, a linear mixture `k↦(a(k),b(k))` stays convex: 40 random midpoint tests, 0 violations. Jointly in `(p,k)`, `E(0.2·8, 0.8)` and `E(0.7·0.5, 0.3)` average `0.281`, while the midpoint `E(0.45·4.25, 0.55)` is `1.698`. Withholding joint convexity is necessary. Linear balance and a loss that is linear in `p` keep the fixed-`p` feasible set convex; a nonconvex hardware constraint would not, as stated.

**C5.** States `(x,m)∈{0,1}^2`, world flip rate 1, target

`p(0,0)=0.4`, `p(0,1)=0.1`, `p(1,0)=0.1`, `p(1,1)=0.4`.

Independent memory rates `(a_0,b_0,a_1,b_1)=(1,7,7,1)` give `pR=0` to `∼10^{-62}`. Forcing `a_0=a_1` and `b_0=b_1` yields `a=b=−1`, not a rate. Network-floor’s tree routing (`NOTE.md:13`) assigns those edges independent rates, so it does not prove achievability once indistinguishable states must share a knob (`NOTE.md:24`). Coalescing the two world-conditioned edges onto one knob is the same infeasible system. Posterior coalescing that sums the traffics before charging `E` undercounts by C7 whenever the flux ratios differ.

**C7–C9.** Expand `log(f_i/g_i)=log(f/g)+log(P_i/Q_i)` and sum. Sympy reduces the difference to 0. Both KL terms are nonnegative, so equality with the coarse value holds if and only if `P=Q`, which is the same as `f_i/g_i` constant on a positive bundle. A second grouping of the four mid-level traffics telescopes to the same residual (`∼10^{-60}`). No Markov property is used. Putting the same edge on two costs adds `E` twice (one edge contributes `1.386…`, twice that if copied). Children’s separate realizable currents are not a global design: C5.

**C10.** The identity is the chain rule for the unnormalized Jeffreys divergence, which is why `edge_superadd` has the inequality direction. Those Lean lines do not contain `f KL(P‖Q)+g KL(Q‖P)`. `NOTE.md:21` points at Horowitz–Esposito and related partial-EP bookkeeping. `NOTE.md:20` is the free-control reduction, and `NOTE.md:22` starts a different “treated as new” claim. The “not a new physical principle” sentence is fair. The citation range is loose.

**C11–C13.** Row convention: `v'=vT`, `T` the safe block with ruin exits left in the diagonal. For rates `0→1: 1`, `1→0: 0.4`, `0→ruin: 0.2`, `1→ruin: 0.7`, `h=2`, `η=(1,0)`,

`1−η exp(hT)1 = 0.561723083901646…`

which equals the absorbing chain’s ruin mass to `∼10^{-62}`. A power series of `exp` agrees. Their witness `Q` with top row `(-1.2, 1, 0.2)` gives `0.601416354650752…`, matching `check_limits.py`. Zeroing the exits in the diagonal makes `T` conservative and the same formula returns ruin `0`.

Subprobability footnote, not a failed probability-row claim: `η=(0.2,0.2)` has survival mass `0.1494`. Then `1−survival=0.8506`, while the ruin probability of the normalized row is `0.6264`. The written formula counts the initial defect as already ruined. That matches a unit-mass experiment whose missing mass starts in the cemetery. It is not the conditional hitting probability.

Stopping matters. With `S→R` at rate 1 and `R→S` at rate 10, `h=1`, the unstopped chance of sitting in `R` is `0.0909`; the stopped first-passage probability is `1−e^{-1}=0.6321`.

Reflecting chain `H↔L` at rates `1` and `1.5` has stationary `(0.6, 0.4)` and edge EP `0`. Adding an `L→ruin` rate 4 and starting at `H`, the occupation share up to `h=3` is `(0.8488, 0.1512)`, L2 distance `0.352` from the reflecting stationary distribution. A stationary EP benchmark is not the expected stopped cost.

Stopped cost, same stopped `T`, running rate `c=(0,4)`, terminal charge `7` on either ruin jump: series integral `2.21720956588375 + 3.93206158731152`. `scipy.integrate.quad` on `η exp(tT)` reproduces both to `∼10^{-14}`.

`theory/SHANNON_2026-11-21.md:81` says the ruin cap need not leave a convex set and “ruin is not determined by the mean loss.” That is the warning cited. It is not a proof of the semigroup formula. Lines 79–80 are Theorem S3 (efficiency), beside it.

A non-finite reserve does not have a finite matrix `T`. The repo already has a different first-passage formula for a Brownian barrier (Lemma B8 in `THEORY.md`); this step correctly refuses to reuse the matrix exponential there.

## Rerun of the step’s own commands

`python3 -B TARGET/code/check_limits.py` → `PASS`.

- Atomic LP optimum `2.21915956`, realized heat `2.21915956`.
- EP full/coarse/hidden `0.54772662 / 0.27898847 / 0.26873815`, matching the independent identity on the same vectors.
- Ruin by `h=2`: `0.60141635`, matching the independent matrix exponential.
- Nested prefix at `n=32`: `0.2222222222 = 2/9`.

`python3 -B TARGET/code/check.py` → `PASS`. No assertion failed. Transport residual `7.11e-15`. Refresh limit errors `0.795 / 0.1087 / 0.0113 / 0.001134`, monotone as asserted. This script mostly replays earlier mission checks (cyclic steering, XOR, causal KL, tariff LP). Those passes are not proofs of L3–L19. No numeric mismatch with the overlapping EP and ruin witnesses.

## Lean

`cd TARGET/lean_work_link && lake env lean` on `GTAO/Universal/Gap.lean`, `Transport.lean`, and `Certificates.lean` exited 0.

What those files actually prove, from the sources:

- `Gap.lean`: a log-sum inequality `coarse_KL`, a fast-edge bound `J²/t`, and an XOR-face inequality. Not the bundle identity.
- `Transport.lean`: weighted superadditivity `merge_rate_pairs`, two linear flux identities, and the probability KL chain rule `path_chain`. Not the traffic identity in L14–L15.
- `Certificates.lean`: tariff arithmetic, a price sum, balanced-flow cancellation `cancel_potential`, and a tilt-variance bound. The header states that the CTMC interpolation, realizability, and the information chain rule are not formalized.

`cancel_potential` is the algebraic step under C3: a balanced flow `j` satisfies `∑ j_{ik}(g_k−g_i)=0`. Instantiating `g=log p` and `j` as the stationary probability current is the occupancy cancellation. The file does not name entropy production or prove the floor program.

`GTAO.lean` does not import `GTAO.Universal`.

## Scope

These theorems package three standard facts around the constraint `NOTE.md:24` refused: Schnakenberg EP with shared linear knobs, the Jeffreys chain rule on stationary traffics, and a stopped finite-state semigroup. They do not derive a currency-free price per bit for an arbitrary adaptive system, and they do not turn the joint `(p,k)` problem into a convex program.

## Spend

No charging meter in this review session. No separate paid call.
