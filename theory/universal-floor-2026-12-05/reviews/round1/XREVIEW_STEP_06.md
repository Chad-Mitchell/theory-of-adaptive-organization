*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Step 06: strict size-free gap at every positive finite refresh speed (XOR)

Hostile referee pass on `TARGET/STEP.md` (read-only copy of main `c8bc60e`).
Ratings: CORRECT, CORRECT BUT KNOWN, OVERCLAIMED, UNPROVED (gap named), WRONG.
Checks: `xreview_code/check_step06.py`, `xreview_code/boundary_fy.py`.
Lean: `cd TARGET/lean_work_link && lake env lean GTAO/Universal/{Gap,Transport,Certificates}.lean` — all three exited 0.

Status: finished

## Rating

The theorem at `TARGET/STEP.md:3` is **CORRECT** and it is **not** already in the repo. For the fair telegraph read through this finite-speed XOR sensor, every finite LDB memory whose action is a function of its own state, at Hamming loss \(0<D<1/2\), has bath heat at least some \(\delta>0\) above \(\Phi_X(D)\), with \(\delta\) depending on \((r,e,\nu,D)\) but not on the memory. The proof is a posterior relaxation plus a product-face obstruction. It does not give the number \(\delta\), it does not treat \(\nu=\infty\), and it does not treat every sensor.

What the repo already had is weaker: per-design strictness (zero heat forces loss \(1/2\)), with the infimum gap explicitly open (`theory/sensor-price-2026-12-05/NOTE.md:8`, `:43–45`; `README.md:18`).

No paid call. Spend on this review: none.

## Claims

| ID | Where | Claim (restated) | Rating |
|----|-------|------------------|--------|
| T | STEP.md:3 | For fair telegraph \(X\) of rate \(r>0\), independent refresh \(N\) with exit rates \(\nu e\) and \(\nu(1-e)\), \(0<e<1/2\), \(0<\nu<\infty\), memory rates depending only on \(Y=X\oplus N\) and the memory state: the infimum of memory-bath heat at Hamming loss \(0<D<1/2\), over finite memory graphs and finite rates, is strictly greater than \(\Phi_X(D)=r(1-2D)\log((1-D)/D)\). Infeasible loss gives \(+\infty\). | CORRECT |
| T-scope | STEP.md:3 | The gap is in the infimum. No closed-form premium, no gap uniform in the parameters, no optimal finite-speed design. Strictness is not claimed for every noisy sensor. | CORRECT |
| EXT | STEP.md:3, :29 | “Together with Step 02” the fast BSC is covered, and Step 03’s erasure sensor is a counterexample to universality. | UNPROVED-BY-REVIEW |
| P1a | STEP.md:7–12 | At stationarity the memory’s contribution to \(\dot I(Z;S)\) and to \(\dot I(Y;S)\) is \(EF\) and \(EF_Y\). World-only, those derivatives are \(-EF\) and \(-EF_Y\). | CORRECT |
| P1b | STEP.md:10–12 | Memory jumps use one semigroup on each \(Y\)-fiber, so \(\dot I(Z;S\mid Y)\le 0\) along them. Hence \(E[F-F_Y]\le 0\). Bath heat \(s_M\ge EF\). | CORRECT |
| P1c | STEP.md:12–13 | Every occupied posterior is interior. The constraints do not depend on memory size. | CORRECT |
| P2a | STEP.md:16–17 | Distributions of \((q,a)\) with barycenter \(\pi\), loss \(\le D\), \(E(F-F_Y)\le 0\) and finite \(EF\) lower-bound the physical infimum. \(\lvert Z\rvert=4\). | CORRECT |
| P2b | STEP.md:18–21 | Perspective formula for \(F\); linear terms cancel; summands nonnegative, convex, lsc; \(F=+\infty\) on the boundary of the simplex. | CORRECT |
| P2c | STEP.md:21 | Bounded-\(EF\) weak limits are supported on interior posteriors, and \(EF\) is lsc along them. | CORRECT |
| P2d | STEP.md:23–24 | \(F-F_Y\) is bounded below on the open simplex; its lsc extension keeps \(E(F-F_Y)\le 0\); loss and barycenter pass; a finite relaxation infimum is attained. | CORRECT |
| P3a | STEP.md:26 | \(EF\ge E F_X\) with \(F_X=r(2u-1)\log(u/(1-u))\), \(u=q(X=1)\). The \(N\)-edge sum vanishes iff \(q=q_X\otimes\pi_N\). | CORRECT |
| P3b | STEP.md:26 | \(F_X''(u)=r/[u^2(1-u)^2]\). \(F_X\) is symmetric, strictly convex, increasing on \((1/2,1)\). Jensen and the loss cap give \(E F_X\ge\Phi_X(D)\). | CORRECT |
| P3c | STEP.md:28 | On the product face, \(v=e+(1-2e)u\), \(qK^N=0\), and \(F_Y=r(2u-1)(1-2e)\log(v/(1-v))<F_X\) for \(u\neq 1/2\). Loss \(D<1/2\) forces \(P(u\neq 1/2)>0\), so \(E(F-F_Y)\le 0\) fails. | CORRECT |
| P3d | STEP.md:28 | Compactness therefore rules out relaxation-infimum equality with \(\Phi_X(D)\), and the physical infimum lies strictly above the floor. | CORRECT |
| B | STEP.md:29 | The two relaxations are different and neither is shown sharp. The XOR argument does not by itself give a strict premium for retargeting noise, partial sensors, or changed costs. At \(D\ge 1/2\), blind rest has heat 0. | CORRECT |

## Model the theorem is proved in

The heat is the bath heat of `theory/GENERALITY_2026-11-22.md:88–93` (Proposition JP-heat): one bath, local detailed balance, \(kT=1\), natural log. The action is a function of the memory state. \(Y\) enters the rates only. That is the sensor model at `theory/sensor-price-2026-12-05/NOTE.md:15`. A free wire from the current bit \(Y\) to the action is not in this model; it would score loss \(e\) at heat 0 and would remove the claim for \(e\le D<1/2\). The repo’s own benchmark rejects that reading: at \(e=0.2\), \(D=0.35\) the two-state machine pays heat about \(1.34\), not \(0\).

Noise convention, matched to `theory/sensor-price-2026-12-05/twostate.py:9`: exit rate \(\nu e\) from \(N=0\) and \(\nu(1-e)\) from \(N=1\), so \(P(N=1)=e\).

## Why the infimum is strict

Physical stationary designs push forward to a distribution \(\mu\) of \((q_S,a(S))\) on the 3-simplex times a finite action set. JP-heat plus the stationary split give \(s_M\ge\int F\,d\mu\). The fiber data-processing step gives \(\int(F-F_Y)\,d\mu\le 0\). Barycenter \(\pi\) and loss \(\le D\) are immediate. So the physical infimum is at least the relaxation infimum. (Size never enters.)

\(F\) is the perspective form in STEP.md:18–20. The \(-f+f'\) terms sum to 0 because \(\pi K=0\). Each summand is nonnegative. The Hessian of \(h(a,b)=(a-b)\log(a/b)\) has determinant 0 and positive trace, so \(h\) is convex and 1-homogeneous, hence subadditive. Splitting \(X\)-edges from \(N\)-edges, subadditivity is \(F^{(X)}\ge F_X(u)\). Both \(N\)-rates are positive, and \(t\log t-t+1=0\) only at \(t=1\), so the \(N\)-sum vanishes iff \(q=q_X\otimes\pi_N\). Thus \(F\ge F_X\), with equality on that face only.

\(F_X''(u)=r/[u^2(1-u)^2]\) exactly (sympy difference 0). So \(F_X\) is symmetric about \(1/2\), strictly convex, minimized at 0, and increasing on \((1/2,1)\). For an optimal label, confidence \(\gamma=\max(u,1-u)\) obeys \(E\gamma\ge 1-D\) whenever the loss is at most \(D\). Jensen yields \(EF_X\ge\Phi_X(D)\). A suboptimal label only raises loss, so it does not help the relaxation.

On the product face, \(qK^N=0\) and
\[
v=e+(1-2e)u,\qquad F_Y=r(2u-1)(1-2e)\log\frac{v}{1-v}.
\]
For \(u>1/2\) one has \(1/2<v<u\), and \(0<1-2e<1\), so \(F_Y<F_X\). The case \(u<1/2\) is the same formula at \(1-u\). Both sides vanish at \(u=1/2\). `Gap.lean`’s `xor_face` is this comparison in coordinates \(m=2u-1\), \(b=1-2e\), for \(m\in(0,1)\) only. The reflection is prose, not a Lean theorem; the algebra covers it.

Equality \(EF=\Phi_X\) therefore forces the product face almost surely, and then \(F-F_Y>0\) on \(\{u\neq 1/2\}\). Loss \(\le D<1/2\) forbids \(u=1/2\) almost surely, because that loss is at least \(1/2\). The fiber constraint fails. No feasible distribution meets the floor.

Attainment: the closed simplex is compact, so distributions on simplex \(\times\) actions are weakly compact. \(F\to+\infty\) at the boundary (an irreducible edge leaves any proper support), so \(F\) with value \(+\infty\) on the boundary is lsc. \(F-F_Y\) is smooth on the open simplex. Its incoming edge terms \(\log(q_y/q_z)\) are nonnegative. Its outgoing part is at least \(\sum_z q_z\lambda_z\log q_z\ge-(\sum_z\lambda_z)/e\). The remaining \(\pi\)-log contraction is bounded on the whole simplex. So \(F-F_Y\) is bounded below, and its lower-semicontinuous extension is a real lsc function, equal to \(F-F_Y\) on the interior. Integrals of lsc functions bounded below are lsc under weak convergence, which is the Portmanteau direction written at STEP.md:24 (`E_limit \le liminf`). Loss and barycenter are bounded continuous. A minimizing sequence with \(EF\) near a finite infimum has a feasible limit whose \(EF\) equals that infimum. The limit cannot equal \(\Phi_X\). Hence the relaxation infimum is strictly larger, and so is the physical infimum. An empty feasible set is the \(+\infty\) case in the theorem.

The same coercivity is why the gap is uniform over memory size: every design’s heat is at least the relaxation minimum, a single number \(>\Phi_X(D)\). The proof does not compute it. It can shrink as \(e\to 0\), \(\nu\to\infty\), or \(D\to 1/2\). That is the disclaimer in T-scope, not a hole in T.

## Independent numerics

`xreview_code/check_step06.py` (sympy + an 8-state chain; not the repo’s code):

- \(F_X''-r/[u^2(1-u)^2]=0\). Finite-difference error at \(u=0.2,0.5,0.8\) is at most about \(10^{-6}\). At \(1/2\), \(F''=16r\).
- Perspective form versus \(-(qK)\cdot\log(q/\pi)\): max absolute error \(1.8\times 10^{-15}\) on 400 Dirichlet distributions. \(\lVert\pi K\rVert\sim 10^{-16}\).
- Minimum of \(F^{(X)}-F_X(u)\) on those distributions: \(+2.9\times 10^{-6}\). Off the product face (total-variation distance \(>0.05\)) the smallest \(N\)-edge sum seen was \(0.021\). On product distributions it is \(0\) to machine precision.
- Product-face \(F_Y\) versus the closed form, and \(F^{(X)}\) versus \(F_X\): max error \(8.9\times 10^{-16}\). Smallest \(F_X-F_Y\) on the sample (including \(u=0.51\), \(e=0.49\)) was \(3.2\times 10^{-5}>0\). Symbolic \(F_Y-\)claim evaluates to \(0\) at six interior points (sympy did not cancel the expression, the numbers do).
- Sampled gap \(\log\frac{1+m}{1-m}-b\log\frac{1+bm}{1-bm}\) on a grid in \((0,1)^2\): minimum about \(4\times 10^{-8}>0\).

Chain identities, generator matched to \((r,e,\nu)\). In every row, \(EF=I_{\mathrm{alt}}=-\dot I(Z;S)|_{\mathrm{world}}=\dot I(Z;S)|_{\mathrm{memory}}\), and the same for \(Y\), to the printed digits. \(E[F-F_Y]<0\). Heat is strictly above \(EF\), and \(EF\) is strictly above \(\Phi_X\) at the achieved loss.

| design | \((r,e,\nu)\) | loss | heat | \(EF\) | \(E[F-F_Y]\) | \(\Phi_X(\mathrm{loss})\) |
|---|---|---:|---:|---:|---:|---:|
| repo two-state \((\alpha,\beta)=(9.89802,2.63268)\) | \((1,0.2,5)\) | 0.350000 | 1.341907 | 0.851574 | \(-0.0510\) | 0.185711 |
| slow | \((1,0.2,0.5)\), rates \((20,1)\) | 0.252174 | 2.828570 | 2.151764 | \(-0.00339\) | 0.538799 |
| near blind | \((1,0.2,1)\), rates \((1.2,1)\) | 0.485714 | 0.009857 | 0.004476 | \(-4.2\times 10^{-5}\) | 0.001633 |
| small \(e\) | \((1,0.05,2)\), rates \((50,0.5)\) | 0.075714 | 5.106452 | 3.746805 | \(-0.0389\) | 2.123172 |
| fast \(\nu\) | \((1.3,0.3,10)\), rates \((8,0.4)\) | 0.361818 | 6.167940 | 1.706056 | \(-0.110\) | 0.203881 |

The first two heats and losses reproduce `theory/sensor-price-2026-12-05/twostate.py:6–15` to \(10^{-6}\) or better (repo heat \(1.34190699\), loss \(0.35000021\)). Marginal of \(Z\) matches \(\pi\) to \(10^{-15}\). There is no command block in STEP.md and no `TARGET/code/`; the “replay ledger” named at STEP.md:29 is not in this directory. The identities were recomputed here.

`xreview_code/boundary_fy.py`, corner \(q=(1-3\varepsilon,\varepsilon,\varepsilon,\varepsilon)\), \((r,e,\nu)=(1,0.2,0.7)\):

| \(\varepsilon\) | \(F\) | \(F-F_Y\) |
|---:|---:|---:|
| \(10^{-3}\) | 7.645 | 0.5908 |
| \(10^{-8}\) | 20.805 | 0.5961 |
| \(10^{-20}\) | 52.305 | 0.5961 |
| \(10^{-200}\) | 524.795 | 0.5961 |

\(F\) diverges. \(F-F_Y\) does not.

## Lean

| file | result | what it is |
|---|---|---|
| `GTAO/Universal/Gap.lean` | exit 0 | `xor_face` is the scalar inequality \(F_Y<F_X\) for confidence \(m\in(0,1)\). `coarse_KL` is the log-sum inequality. `fast_edge` is \(\log(1+x)\le x\) on a routing edge. None of these is the infimum theorem. The comment that reflection covers \(u<1/2\) is not a proof term. |
| `GTAO/Universal/Transport.lean` | exit 0 | KL split and a column identity. Not Step 06. |
| `GTAO/Universal/Certificates.lean` | exit 0 | Tariff arithmetic and a variance bound. The file says the CTMC interpolation and the information chain rule are not formalized. |

## Novelty

CORRECT BUT KNOWN, and not this theorem:

- Bath heat \(\ge\) memory information flow: `theory/GENERALITY_2026-11-22.md:72–93`.
- \(\Phi_X(D)=r(1-2D)\log((1-D)/D)\): `theory/sensor-price-2026-12-05/NOTE.md:17`.
- Each fixed design with loss \(<1/2\) has heat \(>\Phi_X\): NOTE.md:8 and R2 at :23. A sequence of designs may still fall onto the floor. NOTE.md:43–45 and `README.md:18` list that infimum gap as open. This step is aimed at that sentence, for finite \(\nu\) and this sensor only, and only as a strict inequality.

`theory/network-floor-2026-12-05/NOTE.md:16–24`, cited at STEP.md:14, is the known fixed-channel comparison. It is not this fiber constraint.

## What this step does not do

It does not close the universal floor in `README.md:5` and `CORE.md:82`. It does not produce \(\delta(r,e,\nu,D)\), the fast-BSC case, a sharp design, or a bound for erasure and other channels. Those external citations (EXT) were not re-proved here. Within the theorem that is actually stated, the argument holds.
