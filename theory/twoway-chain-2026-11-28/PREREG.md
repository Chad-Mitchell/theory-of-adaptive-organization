# Preregistration: the two-way chain of stores at a fixed cutoff

*Saturday 28 November 2026 (America/New_York). Branch `twoway-chain-2026-11-28`, cut from `main` `febe0d62` (PR #309 merged). Written and pushed before any computation on the scored questions. The one script run before this lock is `checks/crossref.py`, a Crossref lookup of prior art (`crossref_search.out`). `CORE.md`, `README.md` and `THEORY.md` are not edited. No real-world data. Deviations go in `DEVIATIONS.md` in this folder, new lines appended at the end. Direction: the next route suggested by the independent math read of PR #310 (`theory/osc-structure-2026-11-28/review_math_reader_2026-11-28.md`, section "Judgment: the infinite chain as a next test", and `RESULTS.md` "Next measurement" item 3 of that folder, at head `5ca47675`): stores that exchange in both directions, as masses joined by springs do.*

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

(Byte for byte from `CORE.md:7`.) Labels: **OBSERVED** is on `main` at `febe0d62` or on the #310 branch at `5ca47675`, with a file and line. **PAPER** is an expectation written here before the computation. **KNOWN** is published and credited (DOIs from Crossref, `crossref_search.out`).

**Disclosure of work done before this lock (no script on any scored quantity).** (a) By hand, the author decoupled arm D into one second-order problem per spring mode and worked out its Riccati equation in closed form (section 2, D), so OW-D1 and OW-D2 are PAPER values the author already knew. (b) By hand, the author wrote the return-difference identity for arm F as \(\kappa^{2n}(U_n(x)^2+\theta)\) and a leading-order estimate \(\varphi_i=O(1/n)\) for its roots, so OW-F1 to OW-F3 are informed by that estimate and carry low information; they are marked so. (c) Arm E has no closed form and was not worked by hand beyond a heuristic (a single end actuator damps each mode at a rate that scales like the end-site weight of its shape, about \(1/n\)); OW-E1 and OW-E2 are the least informed bars. (d) A web search returned the bound that, for any symmetric damping of a fixed-wall spring chain, the least decay rate cannot exceed the geometric mean of the natural frequencies (tending to \(R/2\)); it was read as a snippet, not checked, and is cited as found. The unaided reader may treat the bars OW-D1, OW-D2 and OW-F2 as identities and OW-F1, OW-F3, OW-E1, OW-E2 as the TESTs.

## 0. The question and the sources

- OBSERVED. \(J=\dot Q+w\,\mathbb E[\ell]\) subject to \(P(\text{ruin})\le\varepsilon\), as a long-run rate (`CORE.md:27`); \(w\) converts loss into the heat's currency (`CORE.md:29`); nonnegative prices are the assumption A8 (`CORE.md:52`); every price here obeys A8. Heat of an actuation \(u\) is drag heat \(r\,\mathbb E[u^2]\), \(r>0\), as in #310 (`theory/osc-structure-2026-11-28/PREREG.md:23`); sensing is free and noiseless (S-INFO, same file, `:23`), which favors the designs.
- OBSERVED. One-way chain of \(n\) stores at fixed cost ratio: the closed-loop polynomial satisfies \(p(s)p(-s)=(-1)^ns^{2n}+w/r\), the poles are the left-half Butterworth pattern of radius \((w/r)^{1/2n}\), the least damped pair has \(\zeta_n=\sin(\pi/2n)\) (`theory/osc-structure-2026-11-28/DERIVATION.md:46-50`; Lean `damping_min` in `lean/Osc310.lean`). At fixed cutoff \(R\) the chain tends to an ideal low-pass with delay \(1/(R\sin(\pi/2n))\), a delay line \(\partial_tX=\partial_\xi X\), not a conservative swing; that reading is an open miss (`RESULTS.md:12`, `:59-60` there). The Hamiltonian of a linear-quadratic problem at positive prices is hyperbolic at every finite \(n\) (`DERIVATION.md:76` there). #309's open miss for a real-time swing stays open (`theory/least-action-2026-11-27/RESULTS.md:9`).
- OBSERVED. The independent reader's question: the \(J\)-optimal closed loop of a bidirectionally coupled chain of \(n\) stores at positive prices as \(n\to\infty\) at fixed cutoff \(R\): does damping per mode vanish? Expected answer there: no; stated as a real computation that can miss (`review_math_reader_2026-11-28.md`, "Judgment" there).

**The question.** At a fixed cutoff \(R\) and fixed per-store prices, does the least damping ratio \(\zeta_{\min}(n)\) of the \(J\)-optimal closed loop go to 0 as \(n\to\infty\) (a conservative, wave-equation bulk), or does it stay bounded away from 0? The answer is allowed to depend on where the priced actuation sits, so three placements are scored separately.

## 1. The exact model, with every symbol and its unit

Stores \(k=1,\dots,n\), \(n\ge2\). Level \(x_k\) (unit \(z\), any unit), flow \(y_k=\dot x_k\) (\(z\,\mathrm{s}^{-1}\)). Exchange in both directions, as masses on springs:
\[
dx_k=y_k\,dt,\qquad dy_k=\Big[-\kappa\,(2x_k-x_{k+1}-x_{k-1})+\textstyle\sum_m B_{km}u_m\Big]dt+\sigma\,dW_k,\qquad x_0=x_{n+1}=0 .
\]
- \(\kappa\) (\(\mathrm{s}^{-2}\)): exchange stiffness. Store \(k\) is pulled toward \(k\pm1\) and pulls them back with the same \(\kappa\) (the two-way part; a one-way chain has no pull back). \(x_0=x_{n+1}=0\): both ends tied to a fixed reference (Dirichlet). Unit inertia per store.
- Open-loop natural frequencies: \(\omega_j=\sqrt{\lambda_j}\), \(\lambda_j=4\kappa\sin^2\!\big(\tfrac{j\pi}{2(n+1)}\big)\), \(j=1..n\) (\(\mathrm{s}^{-2}\) for \(\lambda\)). **The cutoff is \(R:=2\sqrt\kappa\) (\(\mathrm{s}^{-1}\))**, the edge of the open-loop band: every \(\omega_j<R\) and \(\omega_n\to R\).
- \(u\) (\(z\,\mathrm{s}^{-2}\)), noise \(\sigma\,dW_k\) (independent per store; \(\sigma\) does not enter the gain, certainty equivalence).
- Cost rate (the long-run rate of CORE's \(J\) with the ruin cap slack): \(J=r\,\mathbb E\|u\|^2+w\,\mathbb E\sum_kx_k^2+p\,\mathbb E\sum_ky_k^2\) (arms D, E). \(r\) (\(\mathrm{J\,s^3\,z^{-2}}\)): drag price of actuation, \(r>0\). \(w\) (\(\mathrm{J\,s^{-1}\,z^{-2}}\)): the stake on level error, \(w>0\). \(p\) (\(\mathrm{J\,s\,z^{-2}}\)): price on flow, \(p\ge0\). These are #310's prices (B2, `DERIVATION.md:36` there).
- Dimensionless groups: \(c_0=\sqrt{w/r}\) (\(\mathrm{s}^{-2}\)), \(\eta=c_0/R^2\); \(\theta=w/(r\kappa^2)=16\,\eta^2\); \(\pi_p=p/(rR)\).
- **Fixed cutoff and fixed prices.** As \(n\) grows, hold \(R\) (that is \(\kappa\)), \(r,w,p\) fixed (per store, extensive). All numbers are reported in units \(R=1\), \(r=1\), \(z=1\): then \(\kappa=1/4\), \(c_0=\sqrt w\), \(\theta=16w\).
- **Arms.**
  - **D (every store has its own actuator and stake).** \(B=I_n\). Cost as above.
  - **E (one end actuator, stake on every store).** \(B=e_n\) (the force acts on store \(n\) alone). Cost as above, \(\sum_k\) over all stores.
  - **F (one end actuator, stake on the far store; the mirror of #310 B3).** \(B=e_n\), cost \(r\,\mathbb E u^2+w\,\mathbb E x_1^2\), \(p=0\). The stake sits at the end opposite the actuator, as in #310 B3.
- **Grid (locked).** \(w\in\{0.01,1,100\}\) (\(c_0=\eta\in\{0.1,1,10\}\); for F \(\theta\in\{0.16,16,1600\}\)) crossed with \(p\in\{0,1\}\) for D and E (six settings); F has the three \(w\) at \(p=0\) (three settings). \(n=2,3,\dots,64\) every integer, plus \(n=96,128\) for E and F.
- **Closed-loop poles.** The \(2n\) eigenvalues \(s_i\) of \(A-BK\), all in the open left half plane. \(\zeta_i=-\mathrm{Re}\,s_i/|s_i|\) (a real pole counts \(\zeta=1\)). \(\zeta_{\min}(n)=\min_i\zeta_i\). Decay gap \(a_{\min}(n)=\min_i(-\mathrm{Re}\,s_i)\). \(\zeta_{\mathrm{mid}}(n)\): the damping ratio of the pole in the upper half plane whose \(\mathrm{Im}\,s\) is closest to \(R\sin(\pi/4)\) (the mid-band frequency \(0.7071\,R\)).

**Which optimal-control problem, and why it is the faithful pricing.** Linear dynamics, quadratic stake and flow price, drag heat quadratic in the actuation, additive Gaussian noise, full free state (S-INFO), ruin cap slack. For the long-run rate over all non-anticipative policies the optimum is linear state feedback \(u=-Kx\), \(K=r^{-1}B^{\top}P\), where \(P\) is the stabilizing solution of the algebraic Riccati equation \(A^{\top}P+PA-PBr^{-1}B^{\top}P+Q=0\) (Kalman 1964; certainty equivalence, so \(K\) does not depend on \(\sigma\)). That is exactly CORE's long-run \(J=\dot Q+w\,\mathbb E[\ell]\) with \(\dot Q=r\,\mathbb E u^2\) and \(\ell\) the quadratic loss, the pricing #310 used for B2 and B3 (Lean `riccati_two_store` there). Because \(J\) is the cost, the Riccati solution is the \(J\)-optimal design, not a design chosen for damping. Stated limits of the pricing: sensing is free (S-INFO); heat of information and clock heat are not charged (as in #310, where charging them adds dissipation and is not argued here to create a restoring term); the cost of the closed loop is the stationary cost, not a transient window cost (the window equation shares the Hamiltonian spectrum, `DERIVATION.md:44` there).

## 2. The expected solutions (PAPER, written before the computation)

**D.** With uniform prices and \(B=I\) the cost is invariant under the orthogonal change to the spring modes, so the \(2n\)-state Riccati equation splits into \(n\) problems \(\ddot q_j=-\lambda_jq_j+u_j\). For each, with \(c_0=\sqrt{w/r}\) and \(\omega^2:=\sqrt{\lambda^2+c_0^2}\): gains \(k_1=\omega^2-\lambda\), \(k_2=\sqrt{2k_1+p/r}\), closed loop \(s^2+k_2s+\omega^2\), and
\[
\zeta^2(\lambda)=\tfrac12\Big(1-\frac{\lambda}{\sqrt{\lambda^2+c_0^2}}\Big)+\frac{p}{4r\sqrt{\lambda^2+c_0^2}} .
\]
At \(p=0\), \(\zeta=\sin(\tfrac12\arctan(c_0/\lambda))\); at \(\lambda=0\) it is \(1/\sqrt2\) (#310's B2). \(\zeta\) decreases as \(\lambda\) grows, so \(\zeta_{\min}(n)\) is attained at the top mode \(\lambda_n<R^2\) and \(\zeta_{\min}(n)\ge\sin(\tfrac12\arctan(\eta))\) at \(p=0\), for every \(n\). The limit is a positive constant that depends on \(\eta\) and not on \(n\); \(\zeta\to0\) needs \(\eta\to0\) (a vanishing stake at the cutoff), not \(n\to\infty\).

**F.** One input at store \(n\), output \(x_1\): the transfer function from \(u\) to \(x_1\) is \(\kappa^{n-1}/a(s)\), \(a(s)=\det(s^2I+L)=\prod_j(s^2+\lambda_j)=\kappa^nU_n(x)\), \(x=(s^2+2\kappa)/(2\kappa)\), \(U_n\) the Chebyshev polynomial of the second kind. The return-difference identity gives \(p(s)p(-s)=\kappa^{2n}\big(U_n(x)^2+\theta\big)\), \(\theta=w/(r\kappa^2)\). With \(x=\cos\varphi\), \(U_n=\sin((n+1)\varphi)/\sin\varphi\), \(s=iR\sin(\varphi/2)\), the poles solve \(\sin((n+1)\varphi)=\pm i\sqrt\theta\sin\varphi\) with \(\mathrm{Im}\,\varphi=\varphi_i>0\). Leading order: \(\varphi_i=O(1/n)\), so \(\zeta\approx\tfrac12\varphi_i\cot(\varphi_r/2)=O(1/n)\) mid-band and smaller toward the band top, where the group velocity vanishes.

**E.** No closed form. Heuristic: one end actuator reaches a mode through its end-site weight \(\sim\sqrt{2/(n+1)}\), so damping per mode shrinks with \(n\); how fast, and whether the all-store stake changes that, is what the run decides.

## 3. Bars, predictions and miss lines

Odds are the author's probability that the stated prediction holds. A bar misses if its stated miss line is crossed. Outcome words for a pair \((\zeta_{\min}(16),\zeta_{\min}(64))\) at one setting: **VANISHES** if \(\zeta_{\min}(64)\le0.5\,\zeta_{\min}(16)\); **BOUNDED** if \(\zeta_{\min}(64)\ge0.9\,\zeta_{\min}(16)\); otherwise **MIXED**. An arm's outcome is VANISHES or BOUNDED when it holds at every setting of that arm, and not otherwise; otherwise the arm is MIXED.

| ID | Prediction (PAPER) | Odds | Miss line |
|---|---|---|---|
| OW-D1 | The full \(2n\)-state Riccati equation of arm D, \(n=2..64\) and all six settings, gives closed-loop poles equal to the roots of \(s^2+k_2s+\omega_j^2\) of section 2 (D) for \(j=1..n\) | 0.97 | Largest pole difference \(>10^{-8}\) at any \((n,\)setting\()\), with the Riccati residual \(\le10^{-9}(1+\|P\|)\) |
| OW-D2 | Arm D is BOUNDED at all six settings; \(\zeta_{\min}(n)\) equals \(\zeta(\lambda_n)\) of section 2 to \(10^{-8}\) and satisfies \(\zeta_{\min}(n)\ge\sin(\tfrac12\arctan\eta)\) at \(p=0\) and \(\ge\) that value at \(p=1\), for every \(n\) | 0.97 | Any setting not BOUNDED, or a violation of the bound at any \(n\) |
| OW-F1 | Arm F is VANISHES at all three settings | 0.90 | Any setting BOUNDED or MIXED |
| OW-F2 | The arm F poles equal the left-half roots of \(U_n(x)^2+\theta=0\) (\(x=(s^2+2\kappa)/(2\kappa)\), roots by 60-digit arithmetic) to \(10^{-7}\) at \(n=2..48\) | 0.95 | Largest pole difference \(>10^{-7}\) at any \(n\le48\) |
| OW-F3 | Mid-band scaling in arm F: \(n\,\zeta_{\mathrm{mid}}(n)\in[0.05,5]\) at \(n=16,32,64\) at every setting, and \(n\,\zeta_{\mathrm{mid}}(64)/(16\,\zeta_{\mathrm{mid}}(16))\in[0.5,2]\) | 0.55 | Either condition fails at any setting |
| OW-E1 | Arm E is VANISHES at all six settings | 0.75 | Any setting BOUNDED or MIXED |
| OW-E2 | The decay gap shrinks too: \(a_{\min}(64)\le0.5\,a_{\min}(16)\) at all six settings of E and all three of F | 0.70 | Any setting with \(a_{\min}(64)>0.5\,a_{\min}(16)\) |

**Summary prediction (two outcomes, both locked).**
- **Outcome V (damping vanishes where the actuator sits at one end).** D BOUNDED and E, F VANISHES (joint odds 0.6). Reading if it holds: at fixed \(R\) the answer depends on where the priced actuation sits. With one actuator per store the medium stays a damped one (\(\zeta\) bounded, a telegraph-like medium); with the actuator at an end, per-mode damping falls roughly like the inverse transit time and the bulk is a conservative lattice wave whose dissipation is concentrated at the actuator. Dispersion \(\omega=R\sin(\varphi/2)\) is that of the lattice, not the non-dispersive wave equation, which is the low-\(\varphi\) part of it. Every finite \(n\) stays hyperbolic and every \(\zeta_i>0\). This would answer the reader's question with "it depends on the actuator's place, not on \(n\)". It would not change #309's open miss (a real-time swing as the optimal path of one store), and it would not show a conservative swing from the cost at positive prices without a boundary dissipator.
- **Outcome B (damping stays bounded in every arm).** All three arms BOUNDED (odds 0.12). Reading: no conservative limit from this route at fixed \(R\); the next route is a different actuator placement or a nonlinear medium, not shown yet.
- **MIXED.** Anything else (odds 0.28): at least one arm MIXED, or the arms split other than D bounded / E, F vanishing. Logged as an open miss on the arm, with the diagnosis (which setting, which mode) and the next test.

**What would count as an open miss.** Each bar above whose miss line is crossed is an open miss, logged with signed size, location (model or code) and the update it drives. The hypothesis that "the two-way chain has a conservative wave limit at fixed \(R\) under \(J\)-optimal control" is an open miss for an arm that is BOUNDED, and a hit (for that arm, in this class, with this placement) for an arm that VANISHES; neither outcome bears on the hypothesis of CORE:7, which concerns whether strongly selected systems sit at the minimum.

## 4. Gate summary (self-check; labels per `process/PREREG_GATE.md`)

| Bar | Label | Info | Why |
|---|---|---|---|
| OW-D1 | CONSISTENCY_CHECK | ~0 | Orthogonal decoupling of an LQ problem (Bamieh, Paganini and Dahleh 2002); a code check of the author's closed form |
| OW-D2 | CONSISTENCY_CHECK | ~0 | An identity after decoupling; known in the spatially-invariant LQ literature |
| OW-F2 | CONSISTENCY_CHECK | ~0 | Return difference with a single input and output (Chang 1961; Kwakernaak 1976) |
| OW-F1 | TEST | low | Can miss; the author's estimate says \(O(1/n)\) |
| OW-F3 | TEST | low-medium | Can miss on the prefactor and on the mid-band rate |
| OW-E1 | TEST | medium | No closed form; the least informed |
| OW-E2 | TEST | low-medium | The decay gap, not the damping ratio; can differ if the least damped pole sits at low \(|s|\) |

No independent gate reader was available before the run; this is a same-agent pass, recorded as such. An independent math reader is requested after the run (`/workspace/reviews/twoway-reader-request.md`).

## 5. Tolerances, method and deliverables

- Solver: `scipy.linalg.solve_continuous_are` on the \(2n\)-state system (nice 19, \(\text{OMP}=\text{OPENBLAS}=\text{MKL}=\text{NUMEXPR}=1\)). Independent second method: eigenvalues of the Hamiltonian matrix, stable half (a different algorithm), compared at every \((n,\)setting\()\) to \(10^{-8}\). If the Riccati solver misses its residual bar at some \(n\), use the Hamiltonian method there and log it in `DEVIATIONS.md`. \(\mathrm{Im}\,s>0\) poles for \(\zeta_{\mathrm{mid}}\).
- Arithmetic for OW-F2: `mpmath` at 60 digits for the \(2n\) roots of \(U_n(x)^2+\theta\) in \(x\).
- Report: \(\zeta_{\min}(n)\) and \(a_{\min}(n)\) for every \(n\), the arm outcomes, the log-log slope of \(\zeta_{\min}\) against \(n\) over \(n=16..128\) (diagnostic, not a bar), \(\zeta_j(n)\) for \(j=1,2,3\) (the lowest modes, diagnostic), and the comparison with #310's \(\sin(\pi/2n)\).
- Lean target (standalone, `lean/TwoWay.lean`, built in `/tmp/gtao-lean` and nowhere else): for arm D, (i) the three Riccati components vanish for one spring mode with \(k_1,k_2,P\) of section 2; (ii) \(\zeta^2=\tfrac12(1-\lambda/\omega^2)+p/(4r\omega^2)\); (iii) the uniform lower bound \(\zeta^2\ge\tfrac12\big(1-R^2/\sqrt{R^4+c_0^2}\big)\) for \(0\le\lambda\le R^2\), hence for every \(n\); (iv) the chain eigenvalues \(\lambda_j=4\kappa\sin^2(j\pi/(2(n+1)))\) with eigenvector \(\sin(kj\pi/(n+1))\), and \(\lambda_j\le R^2\); (v) the mode's closed loop is Hurwitz. **Not targeted:** the \(n\)-state decoupling of the Riccati equation as a matrix statement, the arm E and F results (numerical, with F's closed form checked at 60 digits, not proved), and the limits as \(n\to\infty\) for E and F.
- Deliverables in order: (0) this file committed and pushed, `LOCK.txt` with its sha256 and the lock commit; (1) `DERIVATION.md`; (2) `checks/twoway_checks.py` with committed output; (3) `lean/TwoWay.lean`; (4) `RESULTS.md` scored against the table in section 3 in the ledger format of #310's `RESULTS.md`, with known-against-new and a literature check; (5) `tools/premerge.sh` run; PR opened and not merged; (6) the review request. Prior art to credit and set against: Chang 1961; Kalman 1964; Kwakernaak 1976; Anderson and Moore 1990; Bamieh, Paganini and Dahleh 2002; Bamieh, Jovanović, Mitra and Patterson 2012; Cox and Zuazua 1994 and 1995; Chen 1979; Infante and Zuazua 1999; Zuazua 2005; Swaroop and Hedrick 1996; Seiler, Pant and Hedrick 2004. Nothing is merged by the author.
