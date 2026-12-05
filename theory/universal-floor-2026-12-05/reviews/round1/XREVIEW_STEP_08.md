*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Step 08 (measurable and infinite limits)

Hostile referee pass on `TARGET/STEP.md`. Fresh main is `c8bc60e` in this tree. Constants in the heat bounds are natural logarithms, matching `theory/CONTINUOUS_A6_2026-11-23.md:43`.

Status: finished

## Rating

Three of the four theorems hold inside the boundaries the note actually states. The countable-prefix interchange is proved. The integer-horizon counterexample shows why that argument needs a common compact policy space and monotone costs. The fast-observation representation (Radon–Nikodym bound, current, heat up to a marginal potential, Jensen reduction, integrability) checks. The causal chain rule at finite divergence is already in the repository. The essential-supremum multiplier is not proved in this note. The three Lean files typecheck and do not formalize these theorems. This step does not close `README.md:18`.

## Claims

| ID | Claim (STEP.md) | Rating |
|----|-----------------|--------|
| C1 | \(0\le w_x\le\|X\|\) a.e. for \(\xi=\|X\|^{-1}\sum_x W_x\) (L3) | CORRECT |
| C2 | \(V=m_j b\,\xi\otimes\delta_{m_i a/(m_j b)}\) reproduces current and heat up to the marginal potential (L5) | CORRECT |
| C3 | Densities of \(\int u\,dV\) and \(\int dV\) recover paired integrable rates with that current (L5) | CORRECT |
| C4 | Conditional Jensen on \(u\ln u\) and \(-\ln u\) does not raise adjusted heat; negative parts are controlled by \(u\ln u\ge -1/e\) and \(-\ln u\ge 1-u\) (L5) | CORRECT |
| C5 | Ess-sup multiplier from Step 02; only \(C=1\) if no finite-oscillation center (L5) | UNPROVED |
| C6 | Blind KL chain rule equals the sum of conditional mutual informations, including an infinite term (L7) | CORRECT BUT KNOWN |
| C7 | Bernoulli projection for measurable losses in \([0,1]\); timing and acausal-feedback boundaries (L7) | CORRECT |
| C8 | Charge sums when the conditional capacity-per-cost supremum is finite (L7) | CORRECT |
| C9 | \(\inf_{R_\infty\le\epsilon}J_\infty=\sup_n\inf_{R_n\le\epsilon}J_n\) under compactness, continuity, monotonicity (L9–13) | CORRECT |
| C10 | Finite menus, simplices, and public mixed plans supply such compact spaces (L13) | CORRECT |
| C11 | Without that compactness, prefix minima can be 0 while every infinite policy fails; non-monotone objectives are excluded (L15) | CORRECT |
| C12 | Lean in `TARGET/lean/` proves the four theorems | UNPROVED |
| C13 | `TARGET/code/check.py` and `check_limits.py` rerun | CORRECT |
| C14 | Novelty against fresh main | see below |

## C1 — Radon–Nikodym bound (L3)

For every Borel \(A\), \(\sum_x W_x(A)=\|X\|\xi(A)\) and each \(W_x(A)\ge 0\), so \(W_x(A)\le\|X\|\xi(A)\). Thus \(W_x\ll\xi\) and \(0\le dW_x/d\xi\le\|X\|\) \(\xi\)-a.e. The constant is sharp: three mutually singular distributions give \(w=3\) on each private atom (`xreview_code/verify_step08.py`). A continuous pair \(w_0=2y\), \(w_1=2(1-y)\) on \([0,1]\) lands in \([0,2]\). World finiteness is used; the note keeps the world finite.

## C2–C4 — rate representation (L5)

Heat convention checked against the finite integrand in `TARGET/code/check.py:77`: edge heat is net current times \(\ln(a/b)\).

With \(u=m_i a/(m_j b)\) and \(V(dy,du)=m_j b(y)\,\xi(dy)\,\delta_u(du)\),

\[
\int w\odot(u q_i-q_j)\,dV=\int w\odot(m_i a q_i-m_j b q_j)\,d\xi.
\]

Because \(\ln(a/b)=\ln u+\ln(m_j/m_i)\),

\[
\int \ln(a/b)\,\sigma\,d\xi=\int\big((w\cdot q_i)\,u\ln u+(w\cdot q_j)(-\ln u)\big)\,dV+\ln(m_j/m_i)\int\sigma\,d\xi.
\]

The second term is the marginal potential. On a node-balanced circulation it cancels: residual \(1.25\times 10^{-16}\) on a 5-state stationary chain. The same identity on a smooth continuous pair, Gauss–Legendre order 64, has current error \(5.6\times 10^{-17}\) and heat-potential error \(1.9\times 10^{-16}\).

Converse: \(\alpha(dy)=\int u\,V(dy,du)\) and \(\beta(dy)=\int V(dy,du)\). On a standard Borel product, \(\beta\ll\xi\) and \(\int u\,dV<\infty\) give a disintegration \(\alpha\ll\beta\ll\xi\). Then \(a=(d\alpha/d\xi)/m_i\) and \(b=(d\beta/d\xi)/m_j\). Support of \(V\) in \(u\in(0,\infty)\) forces \(a>0\) exactly where \(b>0\). Atom recovery error was \(<10^{-12}\).

Both maps \(u\mapsto u\ln u\) and \(u\mapsto -\ln u\) are convex on \((0,\infty)\), and \(w\cdot q_i,w\cdot q_j\ge 0\). The current depends on \(V\) only through \(\alpha\) and \(\beta\), so conditioning on \(y\) and replacing \(u\) by its mean preserves the current and does not raise heat. A two-ray split sat strictly above the merged heat (gap \(0.164\)).

Integrability: \(\min_{u>0}u\ln u=-1/e\) at \(u=1/e\), value \(-0.367879441171442\). The tangent of \(\ln\) at 1 is \(\ln u\le u-1\), i.e. \(-\ln u\ge 1-u\). So the negative parts are dominated by the finite traffic \(\int(1+u)\,dV\). The weight \(w\cdot q\) is at most \(\|X\|\) \(\xi\)-a.e., hence \(V\)-a.e. These constants fail for \(\log_2\): at \(u=1.5\), \(-\log_2 u-(1-u)=-0.085\), and the \(\log_2\) minimum of \(u\log_2 u\) is \(-1/(e\ln 2)\approx -0.531<-1/e\).

A point value of a rate on a \(\xi\)-null singleton does not change \(\alpha\) or \(\beta\). One-sided rates (\(b=0<a\), or the reverse) are outside the stated domain; finite \(\ln(a/b)\) heat forces paired support. That boundary is right.

The sentence that a fixed gauge bounds minimizing \(g\)'s, once some finite essential log range exists, is correct and does not need Step 02. The world is finite, so \(g\in\mathbb R^{\|X\|}\) with one coordinate fixed. A finite center means every \(\ln(w_x/w_j)\) is essentially bounded, because a \(y\)-independent gauge cannot cancel a \(y\)-dependent spike. The sublevel of the essential oscillation is closed and bounded, so a minimizer exists. Checked on a bounded two-world channel: best half-range \(R_*=0.587787\).

## C5 — multiplier (L5) — UNPROVED

Gap: “the Step 02 proof integrates the same edge inequality” does not state the inequality, and fresh main has no such multiplier. `TARGET/code/check.py:66` uses \(C=1/\tanh(R/4)^2\), which falls to 1 as \(R\to\infty\) (truncations of \(\ln(y/(1-y))\): \(C(10^{-1})=4\), \(C(10^{-6})=1.004\)). That is consistent with “only \(C=1\)” and is not a derivation. The gauge half above is not the missing inequality.

## C6 — causal reads (L7) — CORRECT BUT KNOWN

Finite two-port tree: path KL to the blind kernel (marginal of the first port, then the true conditional of the second given the first port only) equals \(I(X;Y)+I(X;Z\mid Y)\) to \(2.8\times 10^{-17}\).

`theory/CONTINUOUS_A6_2026-11-23.md:27` already records that on standard Borel spaces, at finite mutual information, the chain rule and the data-processing inequality carry over. Lines 13, 38, 69, and 87 are the stock identification the note cites; line 28 says that note does not replace a net flow. The finite-divergence sentence is that carry-over, not a new entropy theorem. The citation of those four lines is accurate.

In the extended reals the same chain rule still reads \(D(P\|Q)=\sum_t \mathbb E[D(P_t\|Q_t)]\in[0,\infty]\) when regular conditionals exist, which they do on standard Borel spaces. If one summand is \(+\infty\), both sides are \(+\infty\). It is not a formal triviality, but it is the same identity. A continuous additive Gaussian channel has \(I=\tfrac12\ln(1+\mathrm{snr})\), equal to \(0.3466, 2.3076, 4.6052, 13.8155\) at noise scales \(1,10^{-1},10^{-2},10^{-6}\), so the information can be arbitrarily large. `CONTINUOUS_A6:27` and `:38` refuse \(I=\infty\) as an A6 coordinate. The note does not pretend otherwise.

A measurable path segment delivered at a deadline is one standard Borel port (Skorokhod space is Polish). A finite schedule of such ports is what the chain rule covers. A progressive continuous-time feedback loop is not proved; the note says the acausal reading is not the theorem.

## C7 — Bernoulli projection and timing (L7)

Push a measurable \(\ell\in[0,1]\) through the kernel that emits 1 with probability \(\ell\). The output distributions are Bernoulli with those means, and data processing gives

\[
D(\mathrm{Bern}(\mathbb E_P\ell)\|\mathrm{Bern}(\mathbb E_Q\ell))\le D(P_\ell\|Q_\ell)\le D(P\|Q)
\]

in \([0,\infty]\). Numerical check: distributions \((0.1,0.2,0.7)\) and \((0.4,0.4,0.2)\) on \(\{0,1/2,1\}\) have \(D=0.599675\) and Bernoulli-mean divergence \(0.334795\). A sigmoid of a binary-input Gaussian observation lost information, \(0.140567\le 0.140838\). The data-processing half is the carry-over at `CONTINUOUS_A6:27`.

The timing sentence is a modeling boundary: a point-process transcript that drops no-event intervals is a different channel. No formula for that channel is claimed. Correct as a boundary.

## C8 — charge (L7)

On a finite schedule, \(I_t\le K c_t\) for every port implies \(\sum I\le K\sum c\). If the conditional capacity-per-cost supremum is the finite \(K\) in that inequality, the sum is the Step 05 arithmetic. A port with positive information and zero cost makes \(K=\infty\), and the hypothesis excludes it. `TARGET/lean/Certificates.lean:30` (`aggregate_price`) is this finite sum and typechecks. It does not define capacity.

## C9 — countable prefix (L9–13)

Write \(m_n=\inf_{R_n\le\epsilon} J_n\) and \(M=\sup_n m_n\), with the empty-set convention \(\inf\emptyset=+\infty\).

One direction uses no topology. If \(R_\infty(u)\le\epsilon\), then \(R_n(u)\le\epsilon\) and \(J_n(u)\le J_\infty(u)\) for every \(n\), so \(m_n\le J_\infty(u)\). Hence \(M\le\inf_{R_\infty\le\epsilon} J_\infty\).

The other direction: if \(M=\infty\), the previous sentence forces the infinite infimum to be \(\infty\). If \(M<\infty\), each \(\{R_n\le\epsilon\}\) is nonempty (otherwise \(m_n=\infty\)), closed by continuity, and compact. A continuous \(J_n\) attains \(m_n\le M\), so

\[
K_n=\{u:R_n(u)\le\epsilon,\ J_n(u)\le M\}
\]

is nonempty and closed. Monotonicity gives \(K_{n+1}\subset K_n\). A nested sequence of nonempty closed sets in a compact space has a point \(u_*\) in every \(K_n\). Then \(R_\infty(u_*)\le\epsilon\) and \(J_\infty(u_*)\le M\). Combined with the first direction, \(J_\infty(u_*)=M\) and the two infima agree. Attainment when \(M\) is finite is part of this argument. The note’s refusal to assert a finite optimum means \(M\) may be \(+\infty\), which is right.

The shared-action witness in `TARGET/code/check_limits.py:56` is exact. Weights \(2^{-k}\) and targets \((k-1)\bmod 2\) give infinite value \(2/9\). For even \(n=2m\), the prefix minimum is \((2/9)(1-4^{-m})\) and the gap is \((2/9)2^{-n}\le 2^{-n}\). Exact rational checks for \(n=1,2,4,\ldots,64\) satisfy \(0\le 2/9-v_n\le 2^{-n}\). At \(n=32\), \(v=0.222222222170\).

This is not Theorem N. Theorem N (`theory/nesting-2026-11-28/NESTING.md:39`) is a finite-tree potential identity. The sentence “extends finite nested organizations” means horizon interchange under these hypotheses, not that infinite depth inherits the Boltzmann form.

## C10 — compact realizations (L13)

A countable product of finite discrete menus is compact and metrizable. A countable product of simplices is compact by Tychonoff. Finite-prefix path sums on finite menus are locally constant, hence continuous; their expectations under weak convergence are continuous because cylinder indicators are bounded and continuous. “Ever ruined by \(n\)” is nondecreasing, and on a finite alphabet it is a clopen cylinder probability. The space of Borel probabilities on a compact metrizable plan space is compact and metrizable in the weak topology, and those cylinder probabilities stay continuous. Discounted or cumulative nonnegative per-event spend makes \(J_n\) nondecreasing and continuous at each finite \(n\). Unbounded unpriced speed is outside this construction. Correct.

## C11 — necessity (L15)

Policy set \(\{k=1,2,\ldots\}\). Failure at time \(k\) with unit loss. For horizon \(n\), \(k=n+1\) has prefix loss 0, so every prefix minimum is 0 and the supremum of the minima is 0. Every probability on the finite integers fails almost surely, so the infinite minimum is 1. Adding a “never fail” point changes the technology: it is a new policy. The sets \(\{k\ge n\}\) are nonempty and closed in the discrete topology with empty intersection, which is the compactness failure.

Separately, terminal loss on a two-point compact set, equal to 0 on alternating horizons, has \(\sup_n\inf=0\) and \(\inf\sup_n=1\). It is not monotone, and the note does not claim an interchange for terminal loss, signed heat, or a time average. Correct.

## C12 — Lean — UNPROVED as a formalization of the step

`cd TARGET/lean_work_link && lake env lean` accepted all three files (`LEAN_ALL_OK`).

What typechecks is not this step:

- `Certificates.lean:6` says the information chain rule is not formalized. `aggregate_price` (L30), `cancel_potential` (L37), `tariff_converse` (L12), and `tilt_variance` (L55) are finite scalar lemmas.
- `Gap.lean` proves a finite log-sum comparison, the elementary bound \(J\ln(1+J/t)\le J^2/t\), and a strict XOR-face inequality. No standard Borel object.
- `Transport.lean` proves `merge_rate_pairs` from `FiniteFloor.log_sum_le`, the atom identity `atom_traffic`, column splitting, and `path_chain` for a finite positive two-level tree.

`log_sum_le` is already `formal/lean/GTAO/FiniteFloorPairwise.lean:41`. Those finite lemmas are correct machine-checked statements. They leave C1–C11 unformalized. `STEP.md` does not claim that they do.

## C13 — rerun

Both scripts print `PASS`. No mismatch with the independent checks.

`python3 -B TARGET/code/check_limits.py`

- atomic LP optimum = realized heat = `2.21915956`
- priced BSC prior `0.34736195`, units/bit `3.47605550`
- sensor rates `[2.5, 1.5]` (exact antiderivatives \(5/2\), \(3/2\))
- EP full/coarse/hidden `0.54772662 / 0.27898847 / 0.26873815` (split residual \(5.6\times 10^{-17}\))
- ruin by horizon 2: `0.60141635` (series for \(\mathrm{expm}\) agrees to \(10^{-12}\))
- nested prefix at \(n=32\): `0.2222222222` against `2/9`

`python3 -B TARGET/code/check.py`

- 84 finite designs, transport residual `7.11e-15`, corrected edge minimum `0.000320`, raw edge minimum `-0.580638` (the potential term is doing the work)
- refresh errors `0.795 / 0.1087 / 0.0113 / 0.001134`
- causal path KL = port sum = `0.649597873` bits
- tariff LP values match the printed list, ending at `(2, 3)`

These are finite witnesses. They do not prove the measurable extension.

## C14 — novelty

| Piece | Against fresh main |
|----|--------------------|
| RN bound, \(V\)-representation, Jensen reduction, integrability (C1–C4) | Not in the flux, sensor, or network notes. Correct, and scoped to finite world and memory, paired rates, and memoryless reads. |
| Ess-sup multiplier (C5) | Not in the repo. Not proved here. |
| Finite-divergence chain rule and DPI (C6–C7) | `theory/CONTINUOUS_A6_2026-11-23.md:27`. The note says so. |
| Countable-prefix equality and the \(k\)-counterexample (C9–C11) | Not Theorem N (`NESTING.md:39`) and not the Laplace compactness remark at `NESTING.md:55`. New, and proved. |
| Universal floor | Not shown. `README.md:18` still lists the sensor lower bound for every design, a memory-heat floor under steering, and a derived price above the cell. |

## Spend

No paid call. Incremental spend \(0\).

## Open

The Step 02 edge inequality is not in this record, so the essential-supremum multiplier stays UNPROVED. Continuous-time progressive feedback is outside the finite port schedule. Lean does not contain these theorems.
