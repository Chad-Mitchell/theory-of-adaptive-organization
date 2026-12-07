# XREVIEW — ITEM 3 (dynamic world)

Hostile referee pass on `TARGET/ITEM.md` against Ace judgment point 3, the cited repo at `e5eb122`, `xreview_code/check_item3.py`, and the Lean certificates.

Status: complete

Result: **PASS WITH FIXES**

## Ratings

| ID | Claim (ITEM.md) | Rating |
|---|---|---|
| C1 | KNOWN-IN-REPO — T11 ledger (L14) | CORRECT BUT KNOWN |
| C2 | PROVED-IN-CLASS — hidden-regime design (L16) | CORRECT BUT KNOWN |
| C3 | PROVED-IN-CLASS — discounted cost, undiscounted cap (L20) | CORRECT |
| C4 | PROVED-IN-CLASS — average cost (L21) | CORRECT |
| C5 | COUNTEREXAMPLE — unconditional a.s. ruin (L23) | CORRECT |
| C6 | OPEN — remaining T11 (L25) | UNDERCLAIMED |
| C7 | KNOWN-IN-REPO — continuation repair (L29) | CORRECT BUT KNOWN |
| C8 | KNOWN-IN-REPO — physical repair floor (L31) | CORRECT BUT KNOWN |
| C9 | Gap 1 — orthogonal collateral variance (L33–39) | CORRECT |
| C10 | Gap 2 — directed switching band (L41–43) | CORRECT |
| C11 | Gap 3 — saturating age refresh (L45–47) | CORRECT |
| C12 | CL11 is a kernel choice (L51) | CORRECT BUT KNOWN |
| C13 | Two-bath mobility comparison (L53–67) | CORRECT |
| C14 | CX2-SETTLE coordination cycle (L69) | CORRECT |
| C15 | Scope of the positive comparisons (L71) | CORRECT BUT KNOWN |
| C16 | Corrections to the judgment (L75–77) | CORRECT |
| C17 | Numeric script (L81) | CORRECT |
| C18 | Lean `Drift.lean` (L83) | CORRECT |

Generality labels: every **RESTRICTS THE CLASS** list matches the hypotheses the argument uses. Both **FULLY GENERAL** labels (L16, L29) are modelling remarks about information sets, and the attainment claims next to them are restricted. None of those labels is overstated.

## Commands

- `python3 -B code/dynamic_r2.py` from `TARGET/` matches `TARGET/code/dynamic_r2.out` (empty diff). The rev-directory root has no `code/`.
- `cd lean_work` does not exist under `TARGET/`. The file that typechecks is `TARGET/lean_work_link/GTAO/FinalForm/Drift.lean`, identical to `TARGET/lean/Drift.lean`.
- `lake env lean GTAO/FinalForm/Drift.lean` in `lean_work_link`: exit 0. Axiom stdout matches `TARGET/code/Drift.lean.out`: `propext`, `Classical.choice`, `Quot.sound` on `reserve_upper` and `drift_component_hit`. No `sorry` in `TARGET/lean/`.
- Side check, not claimed by this item: `Design.lean` and `TermsCap.lean` are the same texts as the lake copies, contain no `sorry`, and typecheck with only those three axioms.

Independent script: `xreview_code/check_item3.py`.

## C1 — L14, the T11 ledger

Restated: PD1a–PD7 are the repo’s drifting-world floors, with the density, exogeneity, distortion, innovation, horizon, and metering restrictions of those rows; nats per update are not a stock of bits and not a hitting probability. Not consequences of the unifier.

Checked against `theory/THEOREM_P_DRIFT.md:33–52,56–81,84–108,110–118,152–161` and `measurement/CLAIM_MAP_v2.md:552,666–684`.

- PD1a (theorem file L56–66; map L676): exogenous nonanticipative density, MSE from innovation entropy via the Shannon lower bound. Summary matches.
- PD1b (L60–75; map L677): linear independent shocks; scalar Gaussian Kalman equality. “Can be tight” matches the steady Kalman sentence.
- PD2 (L88; map L678): mean loss versus income, and a.s. ruin only with stationary ergodic increments. The open non-ergodic case is PD8, not a proved row.
- PD3 (L90; map L679): needs `Var(uᵀX_t)→∞` and unbounded squared loss. CE2 is the bounded-loss escape.
- PD4 (L92; map L680): positive lead keeps a floor at unlimited inflow.
- PD5 (L94–106; map L681): no price threshold only for priced inflow and `|det A|≥1`.
- PD6 (L107–108; map L682): raw Gaussian stock `I(M_t;X_t)` diverges under a uniform MSE bound when variance diverges.
- PD7 (L78–80; map L683): sampled OU / Kalman–Bucy. Non-sampled designs stay open.

The citation `56–80` stops on the first line of PD7; the paragraph ends at L81. The content attributed to PD7 is still that paragraph. Restriction sentence is accurate: `r_t=I(X_t;M_t|M^{t-1})` (`THEOREM_P_DRIFT.md:44–48`).

## C2 — L16, hidden-regime design

Restated: put the regime in the world state; the controller’s table reads only its local history; on a finite tree the marginal likelihood and the scores `(c,d,r)` are the sum of the controlled path products; Theorem D’s finite nonempty menu therefore attains an optimum without showing the regime to the controller. A regime with no kernel is not an intervention. Finite charged increments on a finite tree give finitely many reserves.

This is the local-table path sum already in `theory/universal-floor-2026-12-05/STEP_04_causal_network.md:11–13`: plans are tables on accessible histories, and `z(u)` is the sum of kernel products times the path account. A latent regime is a coordinate absent from that history. Conditioning on the delivered report rather than the hidden fault is `theory/open-items-2026-12-05/NOTE.md:82–86`. The new sentence is the reserve count: one initial reserve and finitely many charges per edge, finite depth, so the reachable reserve set is finite. That count is true. It does not extend D beyond Item 2’s finite grammar.

**FULLY GENERAL** is only the modelling sentence (hiding a cause does not display it). **RESTRICTS THE CLASS** repeats D’s finite dates, alphabets, legal tables, evaluable accounts, common objective, allowed coins, and nonempty menu. Both labels match the text.

## C3 — L20, discounted cost, undiscounted cap

Restated: under `0<β<1`, `|j_t|≤M`, finite branching and menus, a compact policy space with continuous finite-prefix distributions, a common initial distribution, and prefix-detectable ruin, `J_β=E∑β^t j_t` is continuous and `{P(ever ruin)≤ε}` is compact, so a nonempty feasible set attains its minimum. The cap is on undiscounted ever-ruin. A finite prefix that meets the cap need not extend to a safe policy. `STEP_08` already has the monotone nonnegative case and a non-extendible counterexample.

Tail: `∑_{t≥n} β^t M = M β^n/(1-β)`. A finite-horizon discounted cost is a finite sum of prefix charges, continuous by the prefix-distribution hypothesis, so the uniform limit `J_β` is continuous. Signed bounded `j_t` stay inside `[-M/(1-β), M/(1-β)]`.

Ever-ruin: prefix detection means the event is `⋃_n F_n` with `F_n={ruin by n}` nested, so `P=sup_n P(F_n)`. Each sublevel `{P(F_n)≤ε}` is closed, and the cap set is their intersection. Closed subset of a compact policy space, continuous objective, nonempty slice: a minimum is attained.

The product of countably many finite local tables is compact (countable Tychonoff product of finite discrete spaces); a cylinder of depth `n` on a finitely branching tree depends on finitely many coordinates, so prefix distributions are continuous. Compact simplices with continuous prefix evaluation are the randomized case, assumed rather than derived for arbitrary observation spaces. Finite branching is what makes the prefix a finite sum.

`theory/universal-floor-2026-12-05/STEP_08_measurable_and_infinite_limits.md:9–14` is the monotone nonnegative interchange. Line 16 explicitly withholds time averages and signed heat. This argument does not claim that interchange. It uses domination, which signed discounted sums have and unsigned Cesàro means do not. The truncation warning is the same obstruction as STEP_08’s “choose `k` beyond the horizon” example. “Discounting cost does not discount death” is what the constraint says: `ε` multiplies `P(ever)`, not `∑β^t 1_{death}`.

Restrictions match the proof. Not claimed for continuous alphabets or unbounded stage cost.

## C4 — L21, average cost

Restated: finite menu; each controller makes a finite time-homogeneous chain, irreducible on its operating class, bounded stage cost. The Cesàro occupation measure converges to the unique invariant distribution, including periodic chains. Ruin is the hitting probability from the stated initial distribution, not a stationary atom. Outside that class a bounded cost need not have a Cesàro limit.

Occupation identity: `ν_T=(1/T)∑_{t<T} μ_t` satisfies `ν_T P−ν_T=(μ_T−μ_0)/T`. On a finite set every subsequential limit is a probability and is invariant. Irreducibility gives one invariant probability, so every subsequence has the same limit and the Cesàro means converge. Periodicity blocks convergence of `μ_t` and does not block the Cesàro mean. The mean cost is `∑_s π(s) E[j|s,u]` when the stage cost is a function of the operating state and the controller’s action there.

A closed irreducible operating class cannot leak into an external cemetery. The text says so: use the chain before absorbing when the score continues after the flag, and keep the cemetery weights when absorption is the score. Stationary mass on a cemetery is the wrong substitute for the absorption probability from a specified start, because that probability depends on the start once the chain is no longer irreducible.

Finite menu: the best feasible row is a minimum over a finite list. An initial lottery over rows averages those rates and those hitting probabilities because the long-run rate exists on each row.

Non-existence: blocks of lengths `2^{2^n}` alternating in `{0,1}`. Previous mass over the last block is `O(n 2^{-2^{n-1}})`. End-of-block means tend to 0 and to 1. The script’s first six ends are `0, 2/3, 2/11, 130/139, 130/32907, 29417586/29418035`. A limsup, a discount, and a deadline are different functionals on this sequence. The paragraph does not optimize infinite-memory policies. Restrictions match.

The occupation theorem is the standard finite-chain ergodic theorem. It is not this split in the repo; STEP_08:16 declines time averages. The design restrictions and the block example are correctly stated.

## C5 — L23, unconditional almost-sure ruin

Restated: fair once-and-for-all regime; good `X_t` i.i.d. uniform on `[-1,1]`, bad uniform on `[4,36]`; blind `A_t=0`; squared loss, stake 1, income 2; ruin when the reserve first goes negative. Innovation entropy is at least `ln 8`, so the zero-inflow PD1a floor is `32/(πe)>2`. Unconditional mean drift is negative. Only the bad half ruins. For stationary integrable unabsorbed increments, `P(ruin)≥P(E[Δb|I]<0)`, sharp here. A strictly negative limiting average forces a hit with no independence or stationarity. Positive conditional drift does not forbid an early hit.

Checked.

- Differential entropy of uniform length `L` is `ln L`. Given `Z`, `h(X_{t+1}|X^t,Z)=(1/2)ln2+(1/2)ln32=ln8`. Chain rule: `h(X_{t+1}|X^t)≥h(X_{t+1}|X^t,Z)`.
- Entropy power `e^{2 ln 8}/(2πe)=32/(πe)≈3.747189>2`. PD1a at `r̄=0` (`THEOREM_P_DRIFT.md:56–66`, lemma L1 at L50–51) gives MSE at least that number, because `h(X|M)≤(1/2)log(2πe E[(X−A)^2])`.
- The distribution is a mixture of product densities, so finite-dimensional distributions are absolutely continuous. The sequence is strictly stationary, hence has stationary increments, and is not ergodic: `Z` is invariant and the two supports are disjoint.
- `E[X^2]=(1/3+1456/3)/2=1457/6` by `(lo^2+lo·hi+hi^2)/3`. Mean increment `2−1457/6=−1445/6`. Pathwise upper bound `(2+(−14))/2=−6<0`. Good increments `2−X^2≥1`. Bad increments `2−X^2≤−14`.
- From `b≥0`, the good reserve stays nonnegative. On the bad component the unabsorbed reserve is `≤ b−14n`, hence negative for every integer `n>b/14`. `P(ruin)=1/2`.
- Birkhoff: stationary integrable increments have averages → `E[Δ|I]` a.s. A strictly negative limit sends the partial sums to `−∞`, so every finite unabsorbed reserve becomes negative. That last implication is pathwise and does not use stationarity. Absorbing would destroy stationarity; the text uses the unabsorbed ledger and only detects the first hit. The inequality is one-sided. Equality holds in the example because the good half has pathwise positive increments, so it contributes no extra ruin.

The sentence that positive component drift can still hit is the classical gambler’s-ruin fact. It is not exhibited by a second numerical path. It is not the load-bearing step; the mixture already separates mean drift from certain ruin. PD2’s ergodic half is untouched: this process is stationary and not ergodic, which is the case PD8 left open (`CLAIM_MAP_v2.md:684`, theorem file L157).

**RESTRICTS THE CLASS** names stationary integrable unabsorbed increments for the conditional-drift bound, and correctly withholds stationarity from the pathwise hitting implication.

## C6 — L25, what stays open

Restated: no canonical renormalized stock, no tight causal distortion for general non-Markov sources, no single-determinant anisotropic floor, no non-sampled continuous-time converse, no store-leak price. CE2, CE4, and CE7 already block the three shortcuts named. The unrestricted a.s. reading of PD2 is refuted rather than left open. Finite controlled design does not extend PD1b’s equality.

The open list matches PD8 except the almost-sure bullet: renormalized stock and non-sampled time (`THEOREM_P_DRIFT.md:155–161`), non-Markov sharpness (CE5, L117), anisotropic determinant (CE6, L118), store leak (L161). CE2 (L113), CE4 (L116), and CE7 (L114) are the bounded-loss, endogenous-control, and vanishing-inflow examples. Finite design given the kernels is C2–C4; PD1b’s equality is the linear-Gaussian Kalman case and is not claimed for those kernels.

The clause “not a change to the claim map” is false. Map row PD8 still says “almost-sure ruin without ergodicity” is **OPEN**. C5 refutes the unconditional statement and replaces it with the conditional-drift bound. That is a status change. The heading understates it. Rating: UNDERCLAIMED.

## C7 — L29, continuation after a miss

Restated: condition on the report seen; for finite perfect recall, achievable `(r,J)` pairs are mixtures of one legal continuation per observable report, pasted back; use the root cap. Adding priced edit, leave, diagnose, and replace actions only enlarges the menu. The same history can precede opposite futures, so no observation-free repair rule covers arbitrary change.

`CORE.md:133–135` and `theory/unified-2026-12-05/NOTE.md:55–63` are the miss-as-observation statement, the log-score identity, the repair threshold `min(k,gp)`, and the two-world impossibility (losses `t` and `1−t`, one at least `1/2`). `theory/open-items-2026-12-05/NOTE.md:80–88` is the recursion: Minkowski sum of one continuation per report, conditional budget rather than a fresh copy of the ex ante cap (worked numbers at L90: reimposing `3/16` on each branch raises the cost from `7/16` to `9/16`).

Priced extra actions are further labels in that same finite menu. The two-world losses match the note with `s` in place of `t`.

**RESTRICTS THE CLASS** matches the note’s identified kernel, timing, and legal pasting (`NOTE.md:92`). **FULLY GENERAL** only says a causal continuation is a kernel on distinguishable histories. Cross-site pasting is already excluded by private randomization (`STEP_04:11–13`). The label does not claim a universal paste.

## C8 — L31, physical repair is a different quantity

Restated: a one-bath corrector for a vanished bit, with no external copy, has a dissipated-power lower bound. The Lean files check carrier inequalities, averaging algebra, and a positive-product estimate. Those bounds do not name the wrong forecast, the next representation, or a neural forgetting curve.

`theory/unified-2026-12-05/NOTE.md:63–65` states the power bound and says it does not decide whether repairing a forecast pays. `RepairFloor.lean:215–222` is `L(ε)≥4(log 2−h(ε))` on `(0,1/2]`. Lines `284–298` are the one-carrier product. Lines `300–308` are the averaging step that takes `4Γ fairInfo ≤ σ̄` as a hypothesis. `RepairTensor.lean:159–167` starts `cube_tensorization`: `4 g D(p‖uniform) ≤ σ_Γ[p]` for strictly positive `p` and `Γ_i≥g≥0`. The citation `284–311` includes the first lines of `long_horizon`; the inequality named in the item is inside the range. Scope sentence matches the note.

## C9 — L33–39, collateral variance

Restated: between resets, `Δe_i=ξ_i+∑_j U_j ζ_{ij}` with `U_j∈{0,1}`, conditional on an analysis past that contains the current error and the realized choice, the summands centered, square-integrable, and pairwise uncorrelated. Then `E[e_{t+1}^2−e_t^2|past,U]=σ_i^2+∑_j U_j γ_{ij}`. Constant conditional variances give the rate with `u_j=E[#j]/T`. State-dependent variances require the average of the product `Uγ`. Rank does not fix the interference. The locked archive prediction is not run.

Expansion: the cross term `2e(ξ+∑ Uζ)` has conditional mean zero because `e` is measurable and each summand is centered. Pairwise uncorrelated centered squares leave `σ_i^2+∑_j U_j^2 γ_{ij}`, and `U_j^2=U_j`. Tower property: if the identity holds on the analysis past, its conditional expectation given the controller’s smaller history is the average of that right-hand side. Centering on the controller’s history alone leaves `E[e ξ|history]`, which need not vanish. Cross-item independence is unused. `U` may depend on the legal past because the moments are conditional on the choice.

`S` then `−S`: squared steps sum to 2 and the telescoping sum is 0, so uncorrelatedness across time is necessary for adding those squares. At `f_i(θ)=θ_1`, a unit step in coordinate 1 changes the output by 1 and a unit step in coordinate 2 changes it by 0.

Archive candidate (`archive/applications/UFR_FORGETTING_2026-11-24.md:96–100`) is `σ_i^2+∑_{j≠i} γ_{ij} u_j`, and the archive already says reversible kicks may refuse additivity. The proved identity is that shape for whichever updates sit in the orthogonal decomposition. The archive index is `j≠i`. That is a labelling difference, not a failed expansion. Locked §2 (the prediction block, lines 26–80, hash at L82) is not edited and not scored. The OPEN sentence matches the archive: the conditional distribution of trained nets is not identified.

**RESTRICTS THE CLASS** matches the hypotheses. “Independence between items” and “exogenous `U`” are correctly declared unnecessary.

## C10 — L41–43, state-dependent switch

Restated: at a slack cap, compare `k(h,m,m')+E[j_after+V_next|h,m→m']` with the keep value. One-shot bit: posterior `p`, code `m∈{0,1}`, unit mismatch, keep free, fees `0≤k_{01},k_{10}<1`. Switch from 0 iff `p>(1+k_{01})/2`; from 1 iff `p<(1−k_{10})/2`. Between the thresholds, keep. This is not the Brownian fourth-root band. Fees alone do not force a connected inaction set: keep losses `0,1,4` and reset fees `1,1/2,5` keep at 0 and 2 and reset at 1.

Keep-0 costs `p`; switch costs `k_{01}+(1−p)`. Strict preference is `p>(1+k_{01})/2`. Keep-1 costs `1−p`; switch costs `k_{10}+p`. Strict preference is `p<(1−k_{10})/2`. For nonnegative fees the thresholds sit on either side of `1/2`, so the closed interval is nonempty. Endpoints are ties. With `k_{01}=1/2`, `k_{10}=1/4` the interval is `[3/8,3/4]`. The script checks the strict gain on the grid `p=i/16`.

The disconnected triple: `0<1`, `1>1/2`, `4<5`. Inaction set `{0,2}` is not an interval. `theory/LAYER_LIFETIME_2026-11-21.md:29–31` is the Brownian band `b^*=(6kσ^2/w)^{1/4}` for a constant lump `k`. The item does not derive that band for state-dependent fees, and says so.

The one-decision **RESTRICTS THE CLASS** (immediate final use, no downstream coupling, slack cap) is exactly the comparison used. Intermediate edit states are required to be priced as transitions when they exist; that caveat is right and unproved as a general geometry.

## C11 — L45–47, saturating age rule

Restated: hidden bit flips with probability `p∈(0,1/2)`; a refresh reveals it, costs `k>0`, and resets age; no cues. Bayes mismatch `d_0=0`, `d_{a+1}=p+(1−2p)d_a`, so `d_a=(1−ρ^a)/2`, `ρ=1−2p`, and staked loss `g(a)=G(1−ρ^a)` with `G=w/2`. More generally, for `g(a)↑G`, the cycle cost `A_L=(k+∑_{a<L} g(a))/L` decreases until the first `L` with `S_L≥k`, `S_L=L g(L)−∑_{a<L} g(a)`, and never-refresh costs `G` when no such `L` exists. This remains optimal against clocks that see only the last record and independent coins. For the geometric curve `S_L↑G/(1−ρ)` strictly, so a fee at or above that value never pays as a finite refresh.

Recursion: `P(wrong next)=(1−p)d+p(1−d)`. Closed form by induction. `w d_a=G(1−ρ^a)`.

Difference: `A_{L+1}−A_L=(S_L−k)/(L(L+1))` by clearing the common denominator. `S_{L+1}−S_L=(L+1)(g(L+1)−g(L))≥0` when `g` is nondecreasing. So `A_L` falls while `S<k` and does not fall after the first crossing. Ties when a difference is zero. If `S_L<k` for every finite `L`, then `A_L` is decreasing and the Cesàro mean of `g` tends to `G`, so `A_L↓G` and every finite refresh is strictly worse.

Lower bound over other clocks. Let `v=inf({G}∪{A_L})`. A completed cycle of realized length `L` costs `L A_L≥L v` in conditional expectation, because `g` is already the conditional expected loss given age and the record does not change `g`. An unfinished age-`a` block has not paid `k`, and `∑_{i<a} g(i)=a A_a−k≥a v−k`. Hence expected cost through time `T` is at least `vT−k`. The long-run average is at least `v`. A minimizing period, or never refreshing when `v=G`, meets it. Realized flips are not observed, so they are not a better filtration inside the model. The script confirms the partial-sum bound for the geometric `g` on ages `<40`.

Geometric `S_L=G[(1−ρ^L)/(1−ρ)−L ρ^L]`. The script: differences match the formula, `S` increases and stays strictly below `G/(1−ρ)`, and at that fee every finite `A_L` is above `G` (`S` never reaches the limit). For `p=1/4`, `G=1/2`, `k=3/8`: `S_1=1/4<3/8≤1/2=S_2`, so the first minimizer is `L=2`, `A_2=(3/8+0+1/4)/2=5/16<1/2`.

`LAYER_LIFETIME` L31–32 already separates the Brownian barrier from fixed-period refresh before saturation; L51–53 is the OU numerical miss (137% when `T_bm/τ≈0.63`). Archive L110–115 asks for a saturating derivation and does not supply this policy. An observed-error impulse problem is a different optimal-stopping model; the item says so.

**RESTRICTS THE CLASS** (age observed, error not observed, identical resets, known kernel, fixed fee, average cost, slack cap) is the model just proved. A saturating plot does not identify which of the two stopping problems generated it.

## C12 — L51, CL11 as a kernel

Restated: a knob that changes the transition kernel is scored by running that kernel’s own reserve and meter. Necessity by conditioning on history and action; sufficiency by implementing the action. Two devices with the same kernel can carry different actuation charges. D can optimize a finite menu of such kernels. No CL11 test is run.

`CORE.md:19` is the ledger `c+wd` subject to ruin. `CORE.md:31` (T47) already says to score losses, reserves, and charges under the intervention’s own dynamics, and that drift does not create a new term. `measurement/CLAIM_MAP_v2.md:551,918` leaves CL11 open: effort that lowers drift intensity is not a proved physical theorem. `theory/two-route-2026-11-25/PREREG_2.md:41–47` is the slowing loophole and the explicit decision that the CL11 row stays open. The item repeats that decision. Same transition, different meter, is the “price each physical channel once” clause of T47. This does not close CL11.

## C13 — L53–67, two-bath mobility

Restated: `dX=s F_X dt+√(2sD) dW_X`, `dM=F_M dt+√(2 D_M) dW_M`, `F_X=−aX−gM`, `F_M=−γ(M−cX)`. With `a,γ>0` and `a+gc>0`, `−A` is stable, `AΣ+ΣAᵀ=2N`, and the bath heats are the stated Stratonovich means. At `a=c=γ=D=D_M=w=1`, `g=0`, `Σ_xx=1`, `Σ_xm=1/(1+s)`, `Σ_mm=1+Σ_xm`. Heats and loss are `(0,1/2,3/2)` at `s=1` and `(0,1/3,4/3)` at `s=1/2`. Slowing beats `s=1` exactly when the extra fee is `<1/3`. Fee `1/10` gives `53/30` rather than 2. Example only.

Drift matrix of `(X,M)` is `−A` with `A=((sa, sg),(−γc, γ))`. Trace `sa+γ>0` and `det A=sγ(a+gc)>0` are necessary and sufficient for both eigenvalues of `A` to have positive real part, hence for `−A` to be Hurwitz. The integral formula for `Σ` differentiates to the Lyapunov equation, and the homogeneous equation has only the zero solution on that stable class. Noise intensities are `2sD` and `2D_M`, so the right-hand side is `2 diag(sD, D_M)`.

Itô–Stratonovich: independent noises give `E[F∘dX]/dt=μ E[F^2]+μ D E[∂F]`. That is the repo’s heat at mobility 1 (`PREREG_2.md:31`: `Q̇_i=E[f_i^2]+D_i E[∂_i f_i]`). With `μ_X=s` it is `s(E[(aX+gM)^2]−aD)`. With `μ_M=1` it is `γ^2 E[(M−cX)^2]−γ D_M`. Cross derivatives do not add quadratic variation because `dW_X` and `dW_M` are independent.

Script, exact: at `s=1`, `(Σ_xx,Σ_xm,Σ_mm)=(1,1/2,3/2)`; at `s=1/2`, `Σ_xm=2/3` and `Σ_mm=5/3`. Loss `2−1/(1+s)` is `3/2` and `4/3`. `Q_X=0` because the world marginal is equilibrium OU of variance `D/a=1` for every `s` (Einstein ratio preserved, `g=0`). `Q_M=loss−1`. `J(1)=2`, `J(1/2)=5/3+H`, and `2−5/3=1/3`. Fee `1/10` gives `53/30`.

`s=1` is the fixed-noise plant `dX=(−aX−gM)dt+√(2D) dW` of `theory/FEEDBACK_FLOOR_2026-11-23.md:46–50`, the uncompensated class, not the compensated Kalman–Bucy filter of that note’s first implementation (L27–33). Changing `g` at fixed `s` changes the drift and not `2sD dt`. COAD-F3 (`theory/COADAPTATION.md:251`, map L915) is copy-gain confinement, a different parameter. `H` is stipulated as an extra meter; the formula does not derive a hardware price. Cap is slack, as labelled. The OPEN list (real lever, nonthermal drivers, a distinguishing test) matches the open CL11 / BICAUSAL status (`CLAIM_MAP_v2.md:918,921`).

**RESTRICTS THE CLASS** is the list the Lyapunov and heat algebra use.

## C14 — L69, simultaneous best responses

Restated: two agents, unit cost of disagreement, zero cost of agreement. Both constant profiles minimize team cost. From `(0,1)`, simultaneous best replies copy the opponent’s previous bit and cycle `(0,1),(1,0),(0,1),…`. One-site updating reaches agreement in one step. The feasible set and the ledger are unchanged.

Payoff of matching is strictly better by 1, so the best reply to a frozen opponent is unique. Copying both sides sends `(0,1)` to `(1,0)` and back. The script’s orbit is that cycle. Updating one coordinate matches the frozen bit and then stays. Team optima are `(0,0)` and `(1,1)`. Existence, stability of an update map, and the basin actually reached are three statements. COAD-F1 is matching pennies (`COADAPTATION.md` via map L914), where incentives conflict. This example has identical incentives and still cycles under simultaneous updating. Asynchronous copying is a different map, as claimed.

## C15 — L71, positive comparisons that do not settle the question

Restated: CA5 needs strong monotonicity and no potential. F3 is loss of confinement at unit copy gain. F4 is delay. F6 ranks basins by resistance. A common reset gives a block contraction, not efficiency. Aligned unilateral incentives still do not select a global optimum. If the motion does not settle, score a window or an occupation measure, and score regret separately. Small regret or large team excess is not, by itself, a test of the selection hypothesis.

- CA5: `CLAIM_MAP_v2.md:913` and `COADAPTATION.md:9` — strongly monotone non-potential games, excess from the radial Hodge part.
- F3: map L915 — gain above one runs away; gain one loses confinement. The item names the unit-gain half. The runaway half is the same row.
- F4: map L916 — delayed push-back can destabilize stronger selection.
- F6: map L917 and `COADAPTATION.md:254–262` — stochastic potential from resistances (Young 1993; Freidlin–Wentzell). The worse basin is selected when its escape resistance is smaller. Not “lowest team cost”.
- Reset: `theory/open-items-2026-12-05/NOTE.md:108–113` — Doeblin block of length `d`, contraction `1−(pη)^d`, explicitly not a Boltzmann law or joint efficiency.
- Alignment: same note L142 — sign agreement on unilateral deviations does not give simultaneous participation or a joint optimum. `PREREG_2.md:73–77` says there is no general convergence theorem.
- `CORE.md:112–119` is the qualification rule for a miss: preregistered band, rival, meter. The item’s warning matches that section.

**RESTRICTS THE CLASS** is the right meta-label: the note and the map give each row its own dynamics. The OPEN sentence matches CX2 (`CLAIM_MAP_v2.md:908`).

## C16 — L75–77, the three corrections

1. Embedding a regime makes the finite design problem well-posed (C2) and does not yield PD1–PD7 or certain ruin (C1, C5). Ace’s point 3 asks to close or bound T11. The item bounds the design problem and refutes one ruin extension; it does not pretend the information floors fell out of the embedding. That correction is right.
2. C9–C11 derive three named menus. They do not derive an update rule, an edit price, or a cue schedule from a miss flag or from activation rank. Archive §2 stays locked. Right.
3. C14 separates an optimum, stability of a map, and the reached state. Further optimization of the ledger does not answer CX2. Right.

## C17 — L81, numerics

Saved stdout, reproduced from `TARGET/`:

- floor `3.747189>2`, mean increment `−1445/6`, ruin print `1/2`
- inaction `[3/8,3/4]`; reset pattern `[False, True, False]`
- age period 2, rate `5/16`, never `1/2`
- `J=2` and `J=53/30`
- orbit `(0,1),(1,0),(0,1)`

The script illustrates the closed forms. It does not sample the infinite-horizon ruin event; `1/2` is the exact component probability from C5. The item says the computations illustrate and do not replace the proofs. That scope sentence is accurate.

## C18 — L83, Lean

`reserve_upper`: `b(n+1)≤b(n)+a` implies `b(n)≤b(0)+n a`, by induction. The cast step `b(0)+n a+a=b(0)+(n+1)a` is `push_cast; ring`.

`drift_component_hit`: a nonnegative nondecreasing real sequence stays nonnegative; if `bad(n+1)≤bad(n)−14` and `bad(0)<14 n` then `bad(n)<0`, via `reserve_upper` at slope `−14`. The item’s good path has increments `≥1`, which implies the monotonicity hypothesis. The bad path meets the slope hypothesis, and `n>b/14` is the strict inequality the theorem assumes. Hitting exactly 0 is not called ruin, in the Lean statement or in the prose.

The file does not mention entropy, an invariant sigma-field, or a diffusion. The scope sentence is accurate. Axioms are the three allowed ones. Exit 0.

## Fixes required

1. Delete “not a change to the claim map” (`ITEM.md` L25). State the status change: the PD8 bullet “almost-sure ruin without ergodicity” (`measurement/CLAIM_MAP_v2.md:684`) is no longer an open conjecture. The unconditional claim is false by the mixture in L23. The replacement, for stationary integrable unabsorbed increments, is `P(ruin)≥P(E[Δb|I]<0)`, sharp on that mixture. The other PD8 bullets stay open, as L25 lists them.
2. Point the Lean check at `TARGET/lean_work_link` (equivalently `TARGET/lean/Drift.lean`). There is no `lean_work` directory. The axiom stdout already matches.
