*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW

Hostile referee review of `./TARGET/STEP.md` (sensor-dependent all-graph multiplier).

Status: finished

Repo baseline checked against fresh main in this tree. Mission 9 (`SOLVE_p_astra.md`) is not in the tree. No step commands were shipped under `TARGET/code/`; checks are independent scripts in `xreview_code/`. Lean: `lake env lean` on `GTAO/Universal/Certificates.lean`, `Transport.lean`, and `Gap.lean` all exited 0. Those files do not formalize the CTMC argument (`Certificates.lean:6–8`).

## Rating

The multiplier theorem is correct. For a strictly positive finite channel the gauge radius \(R\) is an attained linear-program value, \(C=\coth^2(R/4)\) makes the edge remainder a square, and stationarity cancels the node potential, so memory heat is at least \(C\) times the memory learning rate on every finite stationary graph with positive posteriors, including under steering. For a binary channel this \(C\) is exactly the near-chance corridor factor in `theory/sensor-price-2026-12-05/NOTE.md:29`, and it is sharp. The pairwise-cone separation is correct. The refutation of a prior-free pairwise divergence formula is not proved: the diverging lower bound is an unexpanded citation of Mission 9.

## Per-claim ratings

| ID | Claim (short) | Line | Rating |
|----|---------------|------|--------|
| C1 | \(s_M\ge C\,l_X\) on every finite stationary memory with positive posteriors, steering included; exogenous case \(\ge C\) times FLUX-FLOOR | 3–8, 22 | CORRECT |
| C2 | LP attains \(R\); \(R=0\) iff identical rows | 10 | CORRECT |
| C3 | Edge integral identities for \(I_y\) and adjusted heat | 12–19 | CORRECT |
| C4 | Cauchy–Schwarz bound on \(\lvert E_v k-E_u k\rvert\) | 20 | CORRECT |
| C5 | \(\mathrm{Var}\,r\le(b-t)(t-a)\) and \(\le(b-a)^2 t^2/(4ab)\) | 20 | CORRECT |
| C6 | Multiplier \(\le\sinh(R/2)=2\sqrt C/(C-1)\); remainder \(\ge 0\) | 20 | CORRECT |
| C7 | Node potential cancels at stationarity and yields the theorem | 22 | CORRECT |
| C8 | Binary \(R=(h_H-h_L)/2\) recovers the sharp constant | 8, 22 | CORRECT |
| C9 | Exogenous data processing to FLUX-FLOOR; steered \(l_X\) may be \(\le 0\); \(C=1\) is \(s_M\ge l_X\) | 22 | CORRECT BUT KNOWN |
| C10 | Zeros: use \(C=1\) on positive posteriors; no uniform excess; “Step 01 remains exact” | 22 | CORRECT on \(C=1\); Step 01 UNPROVED-BY-REVIEW |
| C11 | \((4,2,1)\) vs \((4,1,1)\): same LLR extrema, fractions \(4/7\) vs \(2/3\); not a heat separation | 24 | CORRECT |
| C12 | No prior-free pairwise formula: setup, finite at \(p=1/2\), divergence as \(p\uparrow 1\) | 26–31 | Setup CORRECT; divergence UNPROVED |

## What was checked

**C2.** With \(g_1=0\) and \(w>0\), every sublevel \(R\le R_\star\) bounds each \(g_k\) by the two difference inequalities against coordinate 1. A continuous objective on a nonempty compact sublevel attains its minimum. \(R=0\) forces \(\log w_{xy}-g_x\) constant in \(x\) for every \(y\), so columns are proportional; row-stochasticity then forces identical rows. Script: identical rows give \(R=0\); BSC(\(0.2\)) gives \(R=\log 4\).

**C3–C7 (the theorem).** One reading \(y\) on an undirected memory edge with rates \(a,b>0\). Take joints \(\pi(x,s)\). Set \(M_x(\theta)=(1-\theta)a\pi(x,s)+\theta b\pi(x,t)\). Then \(T u_x=w_{xy}M_x\) is linear, so \(j=-T'\) and \(J_x=-(Tu_x)'\) are constant, and
\[
J_x=j u_x-T u_x(k_x-E_u k),\qquad E_u k=T'/T=-j/T.
\]
Integrating \(\sum J_x(\log q_x)'\) gives the stated formula for \(I_y\). The same cancellation gives
\[
j\log\frac{U(0)}{U(1)}=\int\bigl(j^2/T+j(E_u k-E_q k)\bigr)\,d\theta.
\]
\(U(0)=a\,P(M=s)\) and \(U(1)=b\,P(M=t)\), so this adjusted heat is \(j\log(a/b)+j\log(P(s)/P(t))\). The physical edge heat in the fast-sensor accounting used by the repo (`theory/sensor-price-2026-12-05/mem.py:41–42`) is \(H=j\log(a/b)\). Restoring the marginal log moves it onto the node potential. With \(G(q)=-(C-1)\log\sum d_x q_x\) and \(v\propto d M\),
\[
H-CI-j\Delta(\log P+G)=\int\Bigl(\frac{j^2}{T}+(C-1)j(E_v k-E_u k)+CT\mathrm{Var}_u k\Bigr)d\theta.
\]
Adaptive quadrature on 25 random edges (2–4 inputs) matches the endpoint form to \(9\cdot 10^{-12}\).

**C4–C6.** \(v/u=r/E_u r\) with \(r=d/w_{\cdot y}\), so \(\lvert E_v k-E_u k\rvert=\lvert\mathrm{Cov}_u(r,k)\rvert/E_u r\le\sigma_k\sigma_r/t\). On an interval \([a,b]\), \((r-a)(b-r)\ge 0\) gives \(\mathrm{Var}\,r\le(b-t)(t-a)\), and
\[
\max_t\frac{(b-t)(t-a)}{t^2}=\frac{(b-a)^2}{4ab},
\]
because \(((a+b)t-2ab)^2\ge 0\). Equality at \(t=2ab/(a+b)\). Thus \(\sigma_r/t\le\sinh(\lambda/2)\) if \(b/a=e^\lambda\). The gauge attains one \(d\) with \(\lambda\le R\) for every \(y\) at once. \(\sinh(R/2)=2\sinh(R/4)\cosh(R/4)\) and \(C-1=\mathrm{csch}^2(R/4)\) give \(\sinh(R/2)=2\sqrt C/(C-1)\). The integrand is then at least \((|j|/\sqrt T-\sqrt C\,\sigma_k\sqrt T)^2\). Script: the coth identity holds to \(10^{-16}\) on five radii; the variance bound held on 2000 draws; CS never failed on 500 draws. Several readings on one edge add, because each has the same endpoint potential and the memory current is the sum of the reading currents. At a stationary memory marginal, \(\sum j\Delta\Phi=0\) (`cancel_potential` is the linear-algebra form; it typechecks). World jumps do not change the memory node, so they do not enter that sum. Therefore \(s_M\ge C\,I_{\mathrm{post}}\).

In steady state \(I_{\mathrm{post}}=I_{\mathrm{alt}}\) because \(\log(q_t(x)/q_s(x))=\log(p(t|x)/p(s|x))+\log(P(s)/P(t))\) and the marginal term cancels by the same balance. For an exogenous world that common value is the flux-weighted KL (`theory/flux-floor-2026-12-04/NOTE.md:5`). Script, 120 random chains: no case with heat \(< C I\); exogenous \(I-F\) at most \(3\cdot 10^{-16}\); \(I_{\mathrm{post}}+I_{\mathrm{world}}=0\). Differential evolution on heat\(/I\): fair BSC minimum \(9.0000\) against \(C=9\); a steered telegraph \(9.0008\); an asymmetric 3-input channel \(4.40\) against \(C=2.93\); the \((4,2,1)\)-permutation channel \(12.41\) against \(C=9\). Five steered samples had \(I<0\); the inequality still held.

**C8.** For two inputs the range of \(\log w_{\cdot y}-g\) is \(\lvert\mathrm{LLR}_y-\delta\rvert\), and the minimax \(\delta\) is the midpoint, so \(R=(h_H-h_L)/2\). Checked on 20 random binary channels. For a BSC, \(h_H=-h_L=\Lambda=\log((1-e)/e)\) and \(R=\Lambda\). Identity:
\[
\frac{1+\mathrm{sech}(\Lambda/2)}{\tanh(\Lambda/2)}=\coth(\Lambda/4),
\]
so \(g(e)/(1-2e)^2=\coth^2(\Lambda/4)\) with \(g(e)=(1+2\sqrt{e(1-e)})^2\). That is the \(D\to 1/2\) limit of \(\Psi_{\mathrm{cont}}/\Phi_X\) (`NOTE.md:29`), and `NOTE.md:29` also records that every symmetric two-state design sits strictly above it. A universal constant larger than \(C\) would contradict that limit. Sharp for binary channels. Not claimed for three or more inputs; the asymmetric search above is consistent with slack.

**C9.** \(l_X\ge\Phi(D)\) is FLUX-FLOOR plus the log-sum inequality, already proved in `theory/flux-floor-2026-12-04/NOTE.md:5` and `CORE.md:72`. The case \(C=1\) is the bipartite second law (Horowitz–Esposito; `CORE.md:70`; Proposition JP-heat in `theory/GENERALITY_2026-11-22.md:74–101`), re-derived here for per-reading heat. Steered \(l_X=I_{\mathrm{post}}\) need not be positive: seen in the steered sample.

**C10.** If some \(w_{xy}=0\), that symbol contributes no flux in \(x\), and the \(C=1\) integrand on the positive support is still nonnegative. No uniform \(C>1\) fits every channel with a zero: the identity channel is the full-read floor, ratio 1 (`NOTE.md:7` and FLUX-FLOOR). “Step 01 remains exact” refers to a note that is not in this tree. Not checked.

**C11.** Raw columns are the six permutations of \((4,2,1)\), each summing to 7, so the first-coordinate fraction is at most \(4/7\). Row sums are all 14, so row-normalization preserves fractions and pairwise ratios. Extrema of \(\log(w_i/w_j)\) are \(\pm\log 4\). Appending the three permutations of \((4,1,1)\) adds a column of fraction \(4/6=2/3\) and does not widen the pairwise extrema (new ratios are \(4\) and \(1\)). A nonnegative combination of columns has first-coordinate fraction equal to a mass-weighted mean of the column fractions. The text correctly refuses to treat this cone gap as a heat-infimum separation. Not in the repo.

**C12.** Fluxes: \((1-p)\cdot 1/(1-p)=1\) and \(p\cdot 1/p=1\). Weighted loss with weights \(1/(2\pi_x)\) equals \((1+s-t)/2\), so \(t-s\ge\delta\) does not depend on \(p\). Any \(\sum\pi_x L_{xx'} D(q_x,q_{x'})\) with those fluxes equals \(D(q_0,q_1)+D(q_1,q_0)\) and is constant in \(p\). At \(p=1/2\) the weights are Hamming weights and the binary corridor has finite heat (`NOTE.md:28`). The calculus pieces that do not use Mission 9 check out: \(b_+(z)\ge 4d^2\ge e^z/S^2\), and \(\int_{z_0}^{z_1}e^u/S^2\,du\) equals \(\frac{p}{1-p}(t-s)/(S^2 s(1-s))\).

The load-bearing step does not. The inequality
\[
s_M\ge(t-s)\bigl[A(\log\tfrac{pt}{(1-p)s})-A(\log\tfrac{p(1-t)}{(1-p)(1-s)})\bigr]
\]
is introduced by “the positive-support world-bound and conditional Jensen in Mission 9” and “hence”. Mission 9 is not in this tree, and the convexity claim is not proved here. That gap blocks the divergence and therefore the refutation.

It was not falsified on small memories. Global search over the four BSC rates (differential evolution, log-rates in \([-2,12]\)): at \(\delta=0.3\), \(e=0.2\),

| \(p\) | best heat | \(A\)-bound | crude \(4\delta^2\) bound |
|------:|----------:|------------:|-------------------------:|
| 0.50 | 4.439 | 3.431 | 0.640 |
| 0.90 | 11.081 | 8.124 | 5.760 |
| 0.99 | 94.848 | 66.737 | 63.360 |

A 3-state search at \(p=0.99\) reached heat \(95.4\) at gap \(0.300\), not below the bound. This is evidence, not a proof.

## Lean

Typechecks, and does not prove C1. `tilt_square` / `tilt_variance` are the cleared form of C5. `cancel_potential` is the sum used in C7. `tariff_converse`, `ledger`, and `no_constant_exchange` are the framing’s two-bit tariff (`TARGET/ASTRA_FRAMING.md:5`), not this theorem. `aggregate_price` is \(\sum I_i\le K\sum c_i\). `Transport.lean` and `Gap.lean` are log-sum, a chain rule, an algebraic split, a fast-edge bound \(J\log(1+J/t)\le J^2/t\), and a strict BSC-face comparison. None of them is the edge remainder.

## Novelty

New, relative to this repo: the all-graph factor \(C=\coth^2(R/4)\) for a strictly positive fast channel. `theory/sensor-price-2026-12-05/NOTE.md:44–45` states that no all-design lower bound above \(\Phi_X\) is claimed; R7’s factor \(g(e)/(1-2e)^2\) is only inside one family and as a corridor limit. C11’s cone pair is not in the repo. Not new: \(C=1\) (CORE.md:70), the exogenous comparison to FLUX-FLOOR (`NOTE.md:5` there), and the numerical value of the binary constant (`sensor-price` NOTE.md:29).

## Spend

No separate paid call. Model cost of this review is unmetered here.
