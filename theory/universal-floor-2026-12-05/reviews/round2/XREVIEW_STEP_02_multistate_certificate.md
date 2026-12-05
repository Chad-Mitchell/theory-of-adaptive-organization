*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 02 (round 2)

Hostile referee pass on `TARGET/STEP.md` after the 5 Dec 16:02 ET fix. Tree is fresh main `c8bc60e`. First-round review: `TARGET/PRIOR_XREVIEW.md`. Binary lemmas checked against `TARGET/SOLVE_full.md` (the path `../SOLVE_p_astra.md` is not in this tree; the line ranges match `SOLVE_full.md`).

Status: finished

## Rating

The multiplier theorem stands. For a strictly positive finite channel the gauge radius \(R\) is attained, \(C=\coth^2(R/4)\) makes each reading's remainder a square, and stationarity cancels one common node potential, so memory heat is at least \(C\) times the memory learning rate on every finite stationary graph with positive posteriors, steering included. Binary channels recover \(R=(h_H-h_L)/2\) and the sharp constant \(C=\coth^2(\Lambda/4)\). The cone separation is correct. The first-round gap is closed: lines 36–38 prove the conditional-Jensen bound behind the prior-free pairwise refutation, and that lower bound diverges as \(p\uparrow 1\) while \(p=1/2\) stays finite. Still open: “Step 01 remains exact” names `STEP_01_posterior_transport.md`, which is not in this tree.

## Per-claim ratings

| ID | Claim (STEP.md lines) | Rating |
|---|---|---|
| C1 | \(s_M\ge C\,l_X\) on every finite stationary memory graph with positive occupied posteriors, steering included (3–8, 12–22) | CORRECT |
| C2 | Gauge LP attains \(R\); \(R=0\) iff identical rows (10) | CORRECT |
| C3 | Edge integral identities for \(I_y\) and adjusted heat (12–15) | CORRECT |
| C4 | Cauchy–Schwarz, \(\mathrm{Var}\,r\le(b-t)(t-a)\le(b-a)^2 t^2/(4ab)\), and \(\sinh(R/2)=2\sqrt C/(C-1)\); remainder \(\ge 0\) (21) | CORRECT |
| C5 | \(H_y-CI_y\ge j\Delta[\log p+G]\); the sum of that potential vanishes at stationarity; world jumps do not move memory (21–22) | CORRECT |
| C6 | Binary inputs: \(R=(h_H-h_L)/2\) recovers the sharp Mission 9 constant (8, 22) | CORRECT |
| C7 | Exogenous irreducible world: \(\ge C\) times full-read FLUX-FLOOR at the loss budget, by data processing (8, 22) | CORRECT |
| C8 | Steered \(l_X=-\sum m_i W_i\cdot\log q_i\) need not be positive; \(s_M\ge l_X\) is the same proof at \(C=1\) (22) | CORRECT BUT KNOWN |
| C9 | Zeros: no infinities in the LP; \(C=1\) on positive support; no uniform excess for revealing outputs. “Step 01 remains exact” (22, 40) | CORRECT on \(C=1\) and the refusal of a uniform excess; Step 01 clause UNPROVED-BY-REVIEW |
| C10 | Permutations of \((4,2,1)\) vs \((4,1,1)\): same LLR extrema \(\pm\log 4\); cone fractions \(\le 4/7\) vs \(2/3\) attainable; not a heat-infimum separation (24–25) | CORRECT |
| C11 | No prior-free pairwise divergence formula: feasible set independent of \(p\), heat finite at \(p=1/2\), infimum diverges as \(p\uparrow 1\) (27–31) | CORRECT |
| C12 | Derivation of the line-29 bound: edge remainder, \(F\) convex, conditional Jensen, flux signs, Bayes odds (36–38) | CORRECT |
| C13 | KNOWN attributions and the Lean coverage sentence (40) | CORRECT on the citations and on what Lean covers; the Step 01 pointer is the same UNPROVED-BY-REVIEW clause as C9 |
| C14 | Fix-pass summary (43); spend unmetered (33) | CORRECT as a description of the C12/C9 edits; C10’s named note is still absent. Spend not metered here |

## First-round objections

| Objection (`PRIOR_XREVIEW.md`) | Disposition |
|---|---|
| Divergence bound unproved: Mission 9 cited, convexity not shown (70–74) | Answered. Lines 36–38 prove it. Re-derived below. |
| “Step 01 remains exact” unchecked; file not in the tree (64) | Not answered. Line 40 names `STEP_01_posterior_transport.md:3–19` and `XREVIEW_STEP_01.md:8–14`. Neither file is in this tree. |
| Exogenous KL / \(C=1\) should be labelled known (25, 92) | Answered. Line 40 labels them and the citations match. |

## What was checked

Independent scripts: `xreview_code/check_round2.py`, `xreview_code/check_sharp.py`. Solver rerun: `TARGET/code/check.py` and `check_fixpass.py`, both `PASS`, binary-well numbers identical to the independent quadrature (3.429814, 8.453833, 71.694776). No mismatch.

**C2.** With \(g_1=0\) and \(w>0\), each coordinate is trapped by the two difference inequalities against coordinate 1 once \(R\) is bounded, so a sublevel is compact and the linear objective attains its minimum. \(R=0\) forces \(\log w_{xy}-g_x\) constant in \(x\), hence proportional columns; row sums then force identical rows. Script: identical rows give \(R=0\); BSC(\(0.2\)) gives \(R=\log 4\) to \(1\cdot 10^{-16}\).

**C3.** On one reading, \(M_x=(1-\theta)a p_{xs}+\theta b p_{xt}\), \(k_x=(\log M_x)'\), \(j=-T'\), \(J_x=-(Tu_x)'\). The identity \(J_x=ju_x-Tu_x(k_x-E_uk)\) holds because \(E_uk=-j/T\). Integrating \(\sum J_x(\log q_x)'\) produces line 14. The same cancellation produces the adjusted-heat integrand on line 15. Subtracting \(CI_y+j\Delta G\) with \(G=-(C-1)\log\sum d_x q_x\) and \(v\propto d\,q\) produces line 19 exactly. A 2000-step trapezoid on random edges (2–4 inputs) matched the endpoint information to \(1.2\cdot 10^{-5}\); endpoint slacks \(H-CI-j\Delta(\log P+G)\) stayed positive (minimum \(6.6\cdot 10^{-3}\)).

**C4.** \(v/u=r/E_ur\), so \(|E_vk-E_uk|=|\mathrm{Cov}_u(r,k)|/t\le\sigma_k\sigma_r/t\). On \([a,b]\), \((r-a)(b-r)\ge 0\) gives \(\mathrm{Var}\,r\le(b-t)(t-a)\), and
\[
\max_t\frac{(b-t)(t-a)}{t^2}=\frac{(b-a)^2}{4ab},
\]
with equality at \(t=2ab/(a+b)\). Script: 0 failures in 2000 draws; equality gap \(6\cdot 10^{-17}\). If \(b/a\le e^R\) then \(\sigma_r/t\le\sinh(R/2)\). With \(C=\coth^2(R/4)\), \(C-1=\mathrm{csch}^2(R/4)\) and \(\sinh(R/2)=2\sqrt C/(C-1)\) (max error \(9\cdot 10^{-16}\) on six radii). The integrand is then at least \((|j|/\sqrt T-\sqrt C\,\sigma_k\sqrt T)^2\).

**C5.** \(U(0)=aP(s)\), \(U(1)=bP(t)\), and \(H_y=j\log(a/b)\), so restoring \(\log P\) moves the inequality onto \(j\Delta(\log P+G)\). Summing readings, the coefficient of the node potential is the marginal memory current. World jumps keep the memory node fixed, so that current is divergence-free in stationarity and the potential sums to 0. Twelve exogenous and twelve steered \(3\times 3\) chains: no case with \(H<CI\) (minimum slack \(0.128\)); exogenous \(I\) matched the flux-weighted memory KL to \(4\cdot 10^{-17}\). A separate steered sample had \(I=-0.02194\) and world flow \(+0.02194\).

**C6.** For two inputs the range at output \(y\) is \(|\mathrm{LLR}_y-\delta|\), and the minimax \(\delta\) is the midpoint, so \(R=(h_H-h_L)/2\). Max error on 30 random binary channels: \(2\cdot 10^{-16}\). For a BSC, \(R=\Lambda=\log((1-e)/e)\) and
\[
\frac{g(e)}{(1-2e)^2}=\coth^2(\Lambda/4),\qquad g(e)=(1+2\sqrt{e(1-e)})^2,
\]
max error \(1\cdot 10^{-14}\). That is the \(D\to 1/2\) factor in `theory/sensor-price-2026-12-05/NOTE.md:29`. A local zero-net-current BSC edge (the block in `SOLVE_full.md:129–136`) gave \(H/I=9.0006\) at separation \(0.01\) against \(C=9\). A larger universal constant would contradict that limit. Sharp for binary channels. Optimality for three or more inputs is not claimed.

**C7.** Exogenous \(I\) equals \(\sum\pi_x L_{xx'}\mathrm{KL}(p(\cdot|x)\|p(\cdot|x'))\) (`theory/flux-floor-2026-12-04/NOTE.md:5`). Log-sum to the action channel, then monotonicity of the loss-constrained minimum, yields \(\Phi\) at the budget. The prefactor \(C>1\) for an informative channel is C1; it is not in the repo. `NOTE.md:45` of the sensor note still says no all-design bound above \(\Phi_X\) is claimed.

**C8.** \(C=1\) is the bipartite second law, `CORE.md:70`. Signed learning under steering is `CORE.md:80`, and it occurred in the steered sample above. The \(C=1\) integrand \(j^2/T+T\mathrm{Var}_uk\) is the same edge calculation with no tilt.

**C9.** A zero entry never appears in \(u\). At \(C=1\) the integrand uses only the positive support, so the bound \(s_M\ge l_X\) still holds on positive posteriors. A revealing channel can sit on the full-read floor (ratio 1), so no uniform \(C>1\) covers every channel with a zero. “Step 01 remains exact” is not proved in this file and the cited note is not in the tree.

**C10.** The six columns of \((4,2,1)\) each sum to 7 and each row sums to 14, so row-normalization preserves fractions. The first-coordinate fraction is at most \(4/7\). Pairwise log ratios are exactly \(\pm\log 4\). The three columns of \((4,1,1)\) add the fraction \(2/3\) and ratios in \(\{0,\pm\log 4\}\). A nonnegative combination of columns has first-coordinate fraction equal to a mass-weighted mean of the column fractions (one random draw gave \(0.369\le 4/7\)). The text correctly refuses to call this a heat-infimum separation. Not in the repo.

**C11–C12.** Fluxes: \((1-p)/(1-p)=1\) and \(p/p=1\). Weighted loss \((1+s-t)/2\) makes \(t-s\ge\delta\) independent of \(p\). Any divergence that sees only the channel and the two action rows, weighted by those unit fluxes, is therefore constant in \(p\).

The binary edge bound \(s_M\ge-\sum_i W_i A(z_i)\) is the argument in `SOLVE_full.md:52–61`, specialized to a centered BSC. The discriminant checks: \(|v-u|/\sqrt{u(1-u)}\le S/\cosh(z/2)\) holds to \(2\cdot 10^{-15}\) on a grid (equality at the extreme readings), and \(S/\cosh(z/2)=2\sqrt{b_+}/(b_+-1)\). Also \(b_+\ge e^z/S^2\) with no failures on the same grid, and \((\log b_+)'=\sinh(z/2)/\sqrt{S^2+\cosh^2(z/2)}\) has absolute value at most 1 (numerical derivative matched to \(10^{-6}\)).

Then \(a(h)=A(2\operatorname{artanh}h)\) satisfies \(a'>0\) and
\[
-\frac{2}{1+h}\le\frac{a''}{a'}=\frac{2[h+(\log b_+)'(z)]}{1-h^2}\le\frac{2}{1-h}.
\]
For \(F(h)=(h-u_*)a(h)\) this gives \(F''/a'\ge 2(1+u_*)/(1+h)\) when \(h\ge u_*\), and \(\ge 2(1-u_*)/(1-h)\) otherwise. Both are nonnegative for \(u_*\in(-1,1)\). Finite-difference \(F''\) had 0 sign failures on the sample grid. Conditional Jensen applies to the action groups because, for a binary hidden state, the mixture posterior’s magnetization is the mass-weighted mean of \(h_i\). The factor \(c\) cancels, leaving \(s_M\ge-\sum_a W_a A(z_a)\).

With the stated rates, \(W_1=s-t\) and \(W_0=t-s\) (script: \(0.300\) and \(-0.300\) at \(s=0.35,t=0.65\), every \(p\)). Bayes’ rule is \(e^{z_1}=pt/[(1-p)s]\) and \(e^{z_0}=p(1-t)/[(1-p)(1-s)]\). Hence
\[
s_M\ge(t-s)\bigl[A(z_1)-A(z_0)\bigr].
\]
The sign is \((t-s)[A(z_1)-A(z_0)]\), not the opposite: \(W_1\) is negative when \(t>s\). Integrating \(b_+\ge e^z/S^2\) produces
\[
\frac{p}{1-p}\frac{(t-s)^2}{S^2 s(1-s)}\ge\frac{4\delta^2 p}{S^2(1-p)},
\]
with 0 algebra failures on the test grid. The right-hand side diverges as \(p\uparrow 1\). Feasible designs cannot escape by sitting on \(\{0,1\}\): for \(|\kappa|<1\) a deterministic action-conditional bit has a positive world inflow into an empty cell (`SOLVE_full.md:161`). At \(p=1/2\) a two-state design has gap \(0.308\) and heat \(5.66\); the reviewed ladder (`SOLVE_full.md:125–137`) covers every fixed \(\delta\in(0,1)\). An explicit fast design at \(p=0.99\) with gap \(0.455\) has heat \(457\), above the crude floor \(146\). That refutes a prior-independent pairwise formula at the optimized loss budget. It does not rule out divergences that use other posteriors or the world rates beyond the two rows. The scope sentence on line 31 is accurate.

## Lean

`cd TARGET/lean_work_link && lake env lean GTAO/Universal/Certificates.lean` exited 0. `TARGET/lean/Certificates.lean` matches that file. `#print axioms` on `cancel_potential`, `tilt_square`, `tilt_variance`, `aggregate_price`, and `tariff_converse`:

`propext`, `Classical.choice`, `Quot.sound`.

No `sorryAx`.

| Theorem | Lines | What it covers in STEP.md |
|---|---|---|
| `cancel_potential` | `Certificates.lean:37–46` | The balance identity in line 21: \(\sum_{i,k} j_{ik}(g_k-g_i)=0\). Not the identification of that sum with \(H-CI\). |
| `tilt_square` | `50–52` | Cleared form of \((b-t)(t-a)\le(b-a)^2 t^2/(4ab)\) on line 21. |
| `tilt_variance` | `55–70` | \(\mathrm{Var}\,r\le(b-t)(t-a)\) under \(a\le r\le b\), in the same sentence. |

Line 40’s coverage sentence is accurate: those three theorems are the telescope and the variance inequalities, not C12 and not the multiplier theorem. `tariff_converse`, `ledger`, `no_constant_exchange`, and `aggregate_price` are a two-bit tariff and a weighted sum. STEP.md does not cite `Transport.lean`, `Gap.lean`, `BlindConverse.lean`, or `TwoBitPrice.lean`.

## Novelty

New relative to this repo: the all-graph factor \(C=\coth^2(R/4)\) for every strictly positive finite fast channel, and the prior-free pairwise obstruction. `theory/sensor-price-2026-12-05/NOTE.md:44–45` says no all-design lower bound above \(\Phi_X\) is claimed; the binary value \(g(e)/(1-2e)^2\) is only a corridor limit and a two-state-family bound (`NOTE.md:29`). The binary all-graph inequality is already in the reviewed note `TARGET/SOLVE_full.md:3,48`, which this step specializes to. Not new: \(C=1\) (`CORE.md:70`), signed steering flow (`CORE.md:80`), exogenous flux-weighted KL (`theory/flux-floor-2026-12-04/NOTE.md:5`). The cone pair is not in the repo.

## Spend

No separate paid call. Model cost of this review is unmetered here.
