*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 05 derived price (round 2)

Hostile referee pass on the revised `TARGET/STEP.md` (fix pass 5 Dec 16:02 ET). Independent checks: `xreview_code/check_r2.py`. Solver script rerun: `TARGET/code/check_fixpass.py` (exit 0; its printed menu values match the independent script). Lean: `lake env lean` in `TARGET/lean_work_link` on `GTAO/Universal/TwoBitPrice.lean`, `Certificates.lean`, and `BlindConverse.lean`. Copies match `TARGET/lean/`. No sorry. Every printed theorem depends only on `propext`, `Classical.choice`, `Quot.sound`.

Status: finished

## Rating

The round-1 gap is closed. On a finite schedule, with the blind replacement admissible and every other kernel held fixed, the acquired-bit functional equals the path KL, and that KL dominates binary KL of the loss against any comparator loss no better than the blind distribution. A metered one-use technology then converts that into \(EC \ge p\,B\) at \(p=1/K\). The two-ledger example still removes a single constant price sharp for both currencies at every quality. The sharp cost is the technology curve \(C^\star\), not a universal dollar per bit.

This does not prove the floor in `README.md:5` and `CORE.md:82`. It is the boundary `README.md:18` already points at: above the cell, a price in the system's own ledger is a measured technology. The new finite-speed XOR sentence is not proved in this tree.

`STEP_04_causal_network.md` is not in the tree. The finite strictly positive case of the blind comparison is in the uncited file `TARGET/lean/BlindConverse.lean` (nats). The technology ratio \(K\) and the intermediate dollar frontier remain paper proofs, as line 25 says.

## Ratings

| ID | Claim (STEP.md) | Rating | Note |
|---|---|---|---|
| T1 | \(K=\sup I_2/Ec\), \(p=1/K\), \(EC\ge p\,B\ge p\,\mathrm{kl}_2(D\Vert D_0)\); technology sharpness only (L3–11) | CORRECT | Chain holds under the L23 hypotheses. Sharpness is not the task bound. |
| T2 | Vector \(\lambda\); \(\inf c/b\); no positive price from charges \(1/n\) (L13) | CORRECT | Same summation. No convexity used. |
| T3 | Two tariffs; ratios 1 and \(3/2\); frontier \(b+(b-1)_+\) (L15) | CORRECT | Endpoints in Lean. Intermediate curve checked on a \(401^2\) grid. Fairness is paper. |
| K4 | Shadow prices are slopes; citations (L17) | CORRECT BUT KNOWN | Slopes 1 then 2 are the derivative of T3. CT24 and the price notes are already in the repo. |
| J5 | Frontier occupation is a conjecture (L19) | CORRECT | Labeled as not entailed. |
| C2 | Blind comparator, \(KL_2=B=\sum I\), data processing (L23) | CORRECT | Finite positive case is `blind_converse_many_cut`. Cap form needs one extra monotonicity, checked. |
| F6 | What Lean does and does not check (L25) | CORRECT | Matches the theorems and the axiom print. |
| B7 | Charges \((1,1)\) vs \((1,2)\); not a unit change (L27) | CORRECT | Same sensors, two incremental ledgers. |
| B8 | \(c\ge C^\star(B)\ge C^\star(g(d))\); \(J^\star\) projection; irrelevant bit (L29–35) | CORRECT | \(C^\star(1)=\$1\), zero error costs \$3. Do not add \(wD\). |
| B9 | Convexity needs public mixing; menus; free information is convex (L37–39) | CORRECT | Unmixed/mixed at one bit: \(2/1\) and \(2/1.5\). Hidden mix falls short. |
| B10 | Do not double-count; R1 and CT24 survive as stated (L41) | CORRECT | R1 is linearity on a concatenating coordinate. CT24 is elasticity in the price, not slope in \(B\). |
| M11 | Measurement protocol (L43) | CORRECT | One achieved pair upper-bounds \(C^\star\) at that bit value. |
| B11 | Dependency audit (L45–63) | CORRECT on opened in-repo rows; UNPROVED-BY-REVIEW on absent STEP files | See below. |
| C12 | Landauer vs flux vs dollar price; XOR finite-speed gap (L65) | CORRECT BUT KNOWN for Landauer and FLUX-FLOOR; UNPROVED for the XOR sentence | `STEP_06_finite_speed_gap.md` is not in the tree. |
| R0 | Round-1 objections | Answered | Undefined \(B\) and the KL link are now local. Lean's limits are disclosed. The docstring overclaim is gone. |

## Round-1 objections

| Objection | Disposition |
|---|---|
| \(B(P)\) and \(\mathrm{kl}_2\) undefined; "apply Step 04" | Answered in L23. The inequality checks. The filename `STEP_04_causal_network.md` is still absent. |
| \(B\le\lambda\cdot EC\) | Same argument, vector charges. Answered. |
| Lean does not prove fairness or mutual information | Still true, and L25 says so. |
| `Certificates.lean` docstring wider than the theorem | Fixed. Lines 11–12 now say the loss polynomial is a hypothesis. |
| Not a universal floor | Still true. B8–C12 state that boundary instead of implying a constant price. |

## T1 and C2 — exchange rate and the blind comparison

Restated from L3–11 and L23. \(K\) is the sup of \(I_2(\mu,W_j)/\sum\mu_x c_j(x)\) over technologies and allowed input priors. Drop \(0/0\). Positive information at zero expected charge forces \(K=\infty\). For \(0<K<\infty\), \(p=1/K\), and \(EC_{\rm reads}\ge p\,B(P)\ge p\,\mathrm{kl}_2(D\Vert D_0)\) when \(D<D_0\).

The missing comparison is now: replace each paid kernel by its \(P\)-conditional given free information \(G\), keep every other kernel fixed, and set \(B(P):=KL_2(P\Vert Q)=\sum I_P(V;H\mid G)\). A \([0,1]\) loss coin with the same conditional mean \(\ell\) under both distributions, data processing, and binary-KL monotonicity give \(B\ge\mathrm{kl}_2(D\Vert D_0)\) whenever the actual mean loss is at most \(D\) and \(D_0\) is a lower bound on the loss of this \(Q\).

Checked, independent of the solver's scripts:

- Two-cut path with two fresh fair bits, both read: \(KL_2=2=\sum I\). A second kernel that only copies the first symbol, blinded conditional on a \(G\) that already contains it, contributes 0; \(KL_2=1\). Counting that copy as a second acquisition would be the double count L11 excludes.
- Markov: a BSC of a function \(X\) of \(H\) gave \(I(V;X)=I(V;H)\) to \(10^{-16}\).
- Binary KL, \(2\cdot 10^4\) draws with \(a\le D\le D_0\le b\): \(\mathrm{kl}(a\Vert b)\ge\mathrm{kl}(D\Vert b)\ge\mathrm{kl}(D\Vert D_0)\), zero failures. Endpoint \(\mathrm{kl}_2(0\Vert 1/2)=1\).
- If \(D_0\) is inflated past \(Q\)'s loss, the inequality can fail. \(\mathrm{kl}_2(0.2\Vert 0.3)\approx 0.037\) and \(\mathrm{kl}_2(0.2\Vert 0.5)\approx 0.278\). The ruin warning in L23 is necessary.
- The word "success probability" in L23 is the wrong name. The next clause uses \(\ell\) as the loss (\(E\ell\le D\), \(D_0\) a least loss). Read that way, the direction is the one checked. The Lean file calls the same object a loss coin.

`blind_converse_many_cut` is this identity for a finite number of layers, strictly positive distributions, natural log, actual mean loss strictly between 0 and the blind mean. It is not cited from STEP.md. It does not contain the technology ratio, base-2 notation, zero atoms, or the step from actual loss \(a\) up to a looser cap \(D\ge a\). That last step is the first-argument monotonicity checked above. `aggregate_price` is only \(\sum I_i\le K\sum c_i\) after each term is already bounded: the sum in L11 and L23, not the definition of \(K\).

Per-use domination \(I\le K\,E[c\mid G,j]\) is the definition of a finite \(K\) on every reached prior, summed. A charge that is not the sum of those uses is outside the sum; L11 says so. One use whose ratio approaches \(K\) shows that no larger uniform \(p\) works for the technology menu. The task bound \(p\,\mathrm{kl}_2\) is not claimed to be sharp, and B8's irrelevant-bit example shows it need not be.

Rating: CORRECT.

## T2 — several resources

Restated from L13. Any \(\lambda\ge 0\) with \(I\le\lambda\cdot E_\mu c\) on every allowed use sums to \(B\le\lambda\cdot EC\). One bit at charge \((2\ \mathrm{min},\,4\,\$)\) is dominated by \((1/2,0)\), \((0,1/4)\), \((1/4,1/8)\) and \((1,1)\), which do not pick out an exchange rate.

On pairs \((2,3)\) and \((4,10)\), the greatest \(p\) in \(c\ge p b\) is \(1.5\). No convex combination is used. Charges \(1/n\) for a noiseless bit have infimum 0; \(p=10^{-6}\) fails at \(n=1000001\). A sunk payroll can zero the reader's incremental ledger without touching another ledger's heat. That is an accounting remark, and it matches the zero-cost case of \(K\).

Rating: CORRECT.

## T3 and B7 — two tariffs

Restated from L15 and L27. Two independent fair bits, loss = fraction wrong, noiseless reads. First distinct read: one minute and one dollar. Second: one minute and two dollars. An unread bit stays fair if the decision to read it is a function of the other bit and of randomness independent of it. Conditional Bayes loss is \((2-k)/4\). Copying attains it. This reduction is not in Lean. It is ordinary independence.

With \(p_k=P(K=k)\), \(D=(2p_0+p_1)/4\), \(T=p_1+2p_2\), \(C=p_1+3p_2=T+p_2\). On the simplex, \(p_2\ge(T-1)_+\), so \(C\ge T+(T-1)_+\). Waste only raises \(T\), and \(T\ge 2-4D\). Hence the minima on \(0\le D\le 1/2\) are \(b=2-4D\) minutes and \(b+(b-1)_+\) dollars. Grid of \(401^2\) points: the three slacks are at most a few \(10^{-16}\) in magnitude. Neighbor mixtures attain the dollar curve with error 0 on a 21-point check. At \(D=1/4\), both minima are 1. At \(D=0\), they are 2 and 3. The ratios are 1 and \(3/2\).

A unit change would multiply both incremental dollar charges by the same factor. Here the minute increments are \((1,1)\) and the dollar increments are \((1,2)\). `theory/REPRESENTATION.md:110–116` is the right citation: linearity is proved for a coordinate that concatenates, and a pricing that does not concatenate is not forced to be linear.

Each efficient paid read of a fresh fair bit has conditional mutual information 1. The dollar slope is 1 on \((0,1)\) and 2 on \((1,2)\). The same kernel \(W\) carries both tariffs, so the absolute dollar rate is not a function of \(W\).

Rating: CORRECT. Not in the repo's price notes. Those notes already separate price-free predictions from off-score fitting; they do not contain this pair of frontiers.

## K4 — slopes, known

Restated from L17. A multiplier on a resource budget in the least-loss problem has units loss per resource. The derivative of least currency against required bits has units currency per bit. In the example, \(C^\star(b)=b\) on \([0,1]\) and \(2b-1\) on \([1,2]\), so the slopes are 1 and 2, and the subdifferential at one bit is \([1,2]\).

Citations on this tree:

- `measurement/CLAIM_MAP_v2.md:557` is the CT24 row: currency-free shares, the binding-ruin break, shadow price \(1/w\), and the \(\beta\) scaling.
- `THEORY.md:474` is that statement, including shares equal to elasticities when the feasible set does not depend on prices.
- `theory/REPRESENTATION.md:297` is the sentence that CT22's multiplier does not survive once the scalar path is dropped.
- `theory/PRICE_FREE_2026-11-21.md:29` is the price-free / ratio / absolute split. Line 74 is PR11, the marginal-value count, not the off-score protocol. The off-score rules are `theory/REVEALED_PRICES_2026-11-21.md:30–37` and the count at `:49–51`. The pair of documents does the work the sentence attributes to them; line 74 should not be quoted as the identification protocol.
- A rescaling of one money unit is not the second meter in T3.

Rating: CORRECT BUT KNOWN for the duality and CT24 facts. The slopes are CORRECT as derivatives of T3.

## J5

Restated from L19. Nothing above says a named organization sits on its frontier. A measured violation of \(C\ge p\,I_{\rm acq}\), with \(p\) and the channel the ones in the hypotheses, means the meter, the channel, or the cut failed. Slack does not: on the dollar frontier above one bit, \(C^\star(b)=2b-1>b\). Self-review, a price fitted on the scored sample, or \(k_BT\ln 2\) on a physical flow does not measure that ledger.

Rating: CORRECT as a labeled conjecture.

## B8 — through the technology curve

Restated from L29–35. \(C^\star_{\mathcal T}(b)=\inf\{c:(B,c)\in\mathcal T,\ B\ge b\}\), empty infimum \(+\infty\). This is nondecreasing. \(g(d)=\mathrm{kl}_2(d\Vert D_0)\) for \(d<D_0\) and 0 otherwise, so \(g\) is nonincreasing. A policy in \(\mathcal T\) with acquired bits \(B\) and mean loss \(d\) has \(c\ge C^\star(B)\). The blind comparison gives \(B\ge g(d)\), so \(c\ge C^\star(g(d))\). Under a loss cap \(D\), every feasible \(d\le D\) satisfies \(g(d)\ge g(D)\), hence \(c\ge C^\star(g(D))=\inf_{b\ge g(D)}C^\star(b)\).

For \(J=c+c_{\rm other}+wd\) with \(c_{\rm other}\ge 0\) and \(w\ge 0\),
\[
J^\star(D,\varepsilon)\ \ge\ \inf_{0\le d\le D}\{C^\star(g(d))+wd\}.
\]
The ruin cap does not appear on the right. That is a valid projection, and L35 says joint constraints are extra. Adding \(wD\) is not a lower bound: if bits are free, the infimum at \(w=10\), \(D=0.4\) is 0, while \(wD=4\).

Irrelevant-bit menu, checked in `check_fixpass.py` and again here. \(D_0=1/2\), \(g(0)=1\), the \$1 irrelevant read puts \(C^\star(1)=1\), and zero error on the target bit costs \$3. The bit lower bound is valid and is not the task optimum. A linear technology is the special case \(C^\star(b)=pb\). A line under \(C^\star\) is only a support.

The sentence on \(k_BT\ln 2\) matches `theory/SHANNON_2026-11-21.md:29–35` (S-A is an assumption; Sagawa and Ueda bound one sum, not a second read price) and `:58–62` (the support value can sit strictly above the operational cost). It is a boundary, not a new erasure theorem.

Rating: CORRECT.

## B9 — mixing

Restated from L37–39. If the branch coin is free and independent of the world, conditional mutual information averages, and so does an additive charge. Mixing experiments within \(\eta\) of the two infima meets the averaged bit threshold at cost at most the averaged \(C^\star\) plus \(\eta\). Sending \(\eta\) to 0 gives convexity of \(C^\star\) when those mixtures and the needed limits are admissible. Free disposal is already in the definition \(B\ge b\).

Menus, by linear program:

- \((0,0)\) and one indivisible \((2,2)\): unmixed \(C^\star(1)=2\), which is above the midpoint 1. Public mixing gives \(C^\star(b)=b\) on \([0,2]\).
- \((0,0),(1,2),(2,3)\): unmixed \(C^\star(1)=2\). Public mixing gives \(3b/2\) (1.5 at one bit, 3 at two).
- A free first bit and a fractional second at price one is \(C^\star(b)=(b-1)_+\), which is convex. Free information is not the source of the kink that breaks convexity.

A hidden selector need not implement the public mixture. A fair bit revealed with probability \(1/2\) and replaced by noise otherwise is a BSC of crossover \(1/4\), with mutual information \(1-h_2(1/4)\approx 0.189\), against the public conditional value \(1/2\).

A sunk charge on every policy, including idle, translates \(C^\star\). An activation fee together with a free idle option can jump if the fee is not fractionally mixed. Those are different. The sentence says "can," and it does not claim the jump survives public mixing.

Rating: CORRECT.

## B10 and M11

Restated from L41 and L43. If the nonlinear cost is already the cost coordinate, pricing its bits again double-counts. R1 (`theory/REPRESENTATION.md:49–62`, A5 at `:110–116`) forces a line only on a coordinate that concatenates, and A5 states there is no fixed charge per interval. An activation fee is outside that hypothesis. It does not contradict the theorem.

CT24 (`THEORY.md:474`) says that if \(J=\sum p_i\varphi_i(x)\) with each \(\varphi_i\) free of prices and the feasible set free of prices, the share of \(p_i\) is the elasticity of \(J^\star\) in \(p_i\). That applies to a term \(\theta\cdot f(B)\) with \(f\) fixed and nonlinear. It does not make \(dC^\star/dB\) constant, and the same paragraph records that a price-dependent ruin constraint breaks the equality of shares and elasticities.

A measured feasible pair is an upper bound on \(C^\star\) at the bits it delivered. Identifying the minimum also needs the rest of the menu, or a proved exclusion. `theory/REVEALED_PRICES_2026-11-21.md:30–37` and `:49–51` are the off-score and counting rules. Line 98 says a pass does not show that the fitted prices are the system's true ones. The protocol matches those limits.

Rating: CORRECT. The CT24 and R1 facts are the repo's.

## B11 — audit

The sentence that matters (L63) is correct: what is being refused is the identification of a line in acquired bits with the sharp operational cost, without a technology or joint attainment. No theorem checked below needs every currency to be proportional to every other.

Opened, and the gloss matches:

- `THEORY.md:30–36` is \(\kappa\) per nat held per time, inside that linear model. L36's "acquired or erased" is the shorthand C12 says cannot be a second universal fee.
- `THEORY.md:184` names indivisible reads and non-additive costs. `:376` is indivisible reads in Lemma B5. `:420` is Lemma B12: covariance fails when components scale differently.
- `THEORY.md:474` and `CLAIM_MAP_v2.md:557` are CT24, as above.
- `theory/SHANNON_2026-11-21.md:29` assumes \(A\ge c\cdot r\). `:62` says the operational cost can sit strictly above the support. `:70–81` is Farrell's split for a specified linear input cost.
- `theory/REPRESENTATION.md:110–120` and `:243` separate a concatenating coordinate from a physical floor. `:297` is the CT22 limit.
- `theory/GENERAL_FORM.md:123` records that which acquisition coordinate is linear is open, and that \(c'r^{-\theta}\) is not linear in precision.
- `theory/INFO_PHYSICS.md:28–32` prices specific thermal functionals and says a separate read price stacked on erasure is not forced.
- `theory/flux-floor-2026-12-04/NOTE.md:5` is \(kT\min_q\sum_{x\neq y}\pi_x L_{xy}\,\mathrm{KL}(q_x\Vert q_y)\) for an exogenous irreducible finite world, one bath, local detailed balance, full read at unbounded rates. `CORE.md:70–80` is the same formula.
- `theory/bridge_2026-11-21/FLOOR.md:7–16,28–37` is Landauer plus an accounting convention for a turnover rate, not a design distribution above the cell.
- `theory/bridge_2026-11-21/PREREG.md:28` sets \(\kappa\), \(A\) and \(L\) aside.
- `theory/FREEZE_PROCESS_2026-11-21.md:64–66` is a fixed machinery cost of being able to refresh. Calling it an activation charge is a fair gloss of a fixed cost, not a second theorem.
- `theory/ROBUSTNESS.md:11` takes the priced objective as an input.
- `theory/axioms/AXIOMS.md:29,59` defines three named technologies, R1 per read, R2 per nat, \(A_\theta\) per precision. They are not one tariff.
- `theory/PRICE_FREE_2026-11-21.md:29,45,55,74` and the revealed-price lines, as in K4.

UNPROVED-BY-REVIEW: the rows that cite `STEP_01` through `STEP_09` other than this step. Those files are not in the tree, so the "does it survive" cells for them were not checked. This step's own row (L51) is correct: the per-use bound is an inequality, and equality at every budget is the claim T3 refutes.

## C12

Restated from L65. \(g(d)\) is a lower bound on acquired bits, not the number an implementation uses. Raising \(K\) lowers the accounting price \(1/K\). That price is in the metered resource. It is not a theorem that dollars or attention tend to joules.

The Landauer sentence matches the repo: at least \(k_BT\ln 2\) to reset one unknown unbiased classical bit in a symmetric memory, approachable quasistatically, and not the cost of a bit that is already known (`theory/bridge_2026-11-21/FLOOR.md:32`; `theory/INFO_PHYSICS.md:28–32`). A rent per time needs a turnover. Measurement-plus-erasure is one floor in the Sagawa–Ueda accounting, not two (`theory/SHANNON_2026-11-21.md:29`). The flux-weighted heat rate is the formula in the flux note, in nats per time. Those parts are CORRECT BUT KNOWN.

The sentence that every memory, at each fixed positive finite refresh of the independent XOR telegraph, pays strictly more than full read is a citation to `STEP_06_finite_speed_gap.md`, which is not in this tree. `README.md:18` still lists a uniform gap above the full-read floor, at every noise speed, as not shown. The XOR claim is UNPROVED here. It is not needed for the currency conclusion.

## F6 — Lean, line by line

All of the following typecheck. Axioms: `propext`, `Classical.choice`, `Quot.sound`.

| Theorem | File lines | STEP.md lines it covers |
|---|---|---|
| `frontier_quarter` | `TwoBitPrice.lean:18–21` | L15, the inequalities \(T\ge 1\) and \(C\ge 1\) at loss \(\le 1/4\), given the loss polynomial |
| `frontier_quarter_attained` | `:23–24` | L15, "always reading once" attains loss \(1/4\), one minute, one dollar |
| `frontier_zero` | `:26–33` | L15, loss \(\le 0\) forces two minutes and three dollars |
| `no_sharp_constant_prices` | `:37–45` | L15, no bit curve and two constant prices reproduce both endpoints |
| `tariff_converse` | `Certificates.lean:13–17` | Same two endpoint inequalities, again given the polynomial \((2p_0+p_1)/4\) |
| `tariff_witnesses` | `:22–24` (the citation "23–28" starts one line late) | The two witness points of L15 |
| `no_constant_exchange` | `:26–28` | L15, no \(r\) with \(1\cdot r=1\) and \(2\cdot r=3\) |
| `aggregate_price` | `:31–35` | The sum step in L11 and L23, after each use is already bounded |
| `blind_converse_many_cut` and the lemmas it uses (`path_chain_n`, `bounded_loss_dpi`, `binKL_mono`, `kl_kernel_cancel`) | `BlindConverse.lean:26–303` | The finite strictly positive, natural-log case of L23. Not cited by STEP.md. Does not cover \(K\), bits, or a loss cap strictly above the actual mean |

Not covered by any theorem: the unread bit stays fair; the frontier between the two endpoints; \(I\le K\,E[c]\); bulk tariffs; the XOR gap. L25 says the first three of those remain paper proofs. That disclosure is accurate.

`check_fixpass.py` printed `2 1.0`, `2 1.5`, and `C*(1)=1.0` against task cost `3.0`. The independent script printed the same menu values.

## What this does not do

It does not prove a positive price for every adaptive system, a unique exchange rate between resources, or a sharp task price equal to \(p\) times the bit floor. Those remain boundaries.

## Spend

No paid calls. This review spent $0. Brief's balance: $90 at 14:46 ET. Reserve untouched.
