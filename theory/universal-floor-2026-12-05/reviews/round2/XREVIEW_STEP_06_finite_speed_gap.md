*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 06 finite-speed gap (round 2)

Hostile referee review of `TARGET/STEP.md` (revised fix pass, 5 Dec 16:02 ET).
First-round objections: `TARGET/PRIOR_XREVIEW.md`.
Repo copy: fresh main. Lean: `TARGET/lean/Gap.lean`, identical to `TARGET/lean_work_link/GTAO/Universal/Gap.lean`.
Checks: `xreview_code/verify_gap.py`, `lp_sweep.py`, `local_min.py`, `symmetric_repair.py`. Solver scripts rerun from `TARGET/code/`.

Status: finished

## Rating

The finite-speed theorem at `TARGET/STEP.md:3` is **CORRECT**, and it is not already in the repo. For the fair telegraph read through this XOR refresh sensor, at each fixed \(0<e<1/2\), \(0<\nu<\infty\), \(r>0\) and Hamming loss \(0<D<1/2\), the infimum of memory-bath heat over finite graphs and finite rates is strictly greater than \(\Phi_X(D)=r(1-2D)\log((1-D)/D)\). The argument is a posterior relaxation plus a product-face obstruction. It does not give a formula for the excess, and the excess is not uniform in the parameters.

What the repo already had is weaker: each fixed design with loss below \(1/2\) pays strictly more than the floor, while the infimum over designs was left open (`theory/sensor-price-2026-12-05/NOTE.md:8`, `:43–45`; `README.md:18`; `CORE.md:82`).

The fast-BSC multiplier and the erasure counterexample are still **UNPROVED-BY-REVIEW**. The fix pass no longer treats them as consequences of this compactness argument, but the files it cites (`STEP_02_multistate_certificate.md`, `STEP_03_physical_sensor.md`) are not in this tree. They are not needed for the finite-\(\nu\) XOR statement.

No paid call. Spend on this review: none.

## First-round objections

| Objection | Fix-pass response | Round-2 finding |
|-----------|-------------------|-----------------|
| EXT, PRIOR:24. “With Step 02” covers the fast BSC, and Step 03’s erasure sensor removes universality | STEP.md:34. Those are separate theorems, not consequences of compactness at finite \(\nu\). Cites Step 02:3–21 and Step 03:24–25, and the filter relaxation at Step 03:5–12 | **Partly answered.** The withdrawal is right: nothing in this proof yields \(\nu=\infty\) or a general sensor. The cited files are absent, so the external facts stay UNPROVED-BY-REVIEW |
| No closed-form \(\delta\), no gap uniform in the parameters (PRIOR:12, 62, 117) | Restated in the theorem and at STEP.md:34 | **Answered.** The proof shows existence of a parameter-dependent excess only. A feasible relaxation value at \((r,e,\nu,D)=(1,0.2,5,0.35)\) is \(0.30026\) against \(\Phi=0.18571\). At \((1,0.01,100,0.45)\) the excess is \(1.64\times 10^{-5}\) |
| Lean does not prove the infimum (PRIOR:97–104) | `Gap.lean:34–51` is only the positive-confidence log comparison | **Answered and checked.** See Lean section. `lake env lean GTAO/Universal/Gap.lean` exited 0 |
| No replay of finite generators (PRIOR:85) | `TARGET/code/` is present | **Partly answered.** `check.py` exits 0 and its `xor()` agrees with an independent face calculation. It tests 64 designs, not the infimum. `check_fixpass.py` and `check_limits.py` also exit 0; they do not test this theorem |

## Claims

| ID | Lines | Claim (restated) | Rating |
|----|-------|------------------|--------|
| C1 | 3 | Setup: fair telegraph rate \(r>0\); noise exit rates \(\nu e\) from \(N=0\) and \(\nu(1-e)\) from \(N=1\), so \(P(N=1)=e\); \(0<e<1/2\), \(0<\nu<\infty\); memory rates depend only on \(Y=X\oplus N\) and the memory state | CORRECT |
| C2 | 3 | At Hamming loss \(0<D<1/2\) the infimum of memory heat is strictly greater than \(\Phi_X(D)\). Infeasible loss gives \(+\infty\) | CORRECT |
| C3 | 3 | The gap is in the infimum over arbitrary finite graphs and finite rates, not only strictness of each design | CORRECT |
| C4 | 3, 34 | No closed-form premium, no excess uniform in \((r,e,\nu,D)\), no optimal finite-speed design. The program is a size-free posterior relaxation | CORRECT |
| C5 | 3, 34 | Together with Step 02 the ideal fast BSC is covered, and Step 03’s erasure sensor is a counterexample to universality. Those facts are not consequences of this compactness argument | UNPROVED-BY-REVIEW on the external theorems. The “not a consequence” clause is CORRECT |
| C6 | 7–13 | At stationarity the memory’s contribution to \(\dot I(Z;S)\) and \(\dot I(Y;S)\) is \(EF\) and \(EF_Y\). World-only, those derivatives are \(-EF\) and \(-EF_Y\) | CORRECT |
| C7 | 10–13 | On each \(Y\)-fiber the memory uses one semigroup, so \(\dot I(Z;S\mid Y)\le 0\) along memory jumps, hence \(E[F-F_Y]\le 0\). Bath heat \(s_M\ge EF\) | CORRECT. The inequality heat \(\ge\) learning rate is CORRECT BUT KNOWN (`CORE.md:70`). The identification of that rate with \(EF\) is this note |
| C8 | 13 | Every occupied posterior is interior. The constraints do not depend on memory size | CORRECT |
| C9 | 16–17 | Distributions of \((q,a)\) with barycenter \(\pi\), loss \(\le D\), \(E(F-F_Y)\le 0\) and finite \(EF\) lower-bound the physical infimum. The XOR sensor has four hidden states | CORRECT |
| C10 | 18–21 | Perspective formula for \(F\); linear terms cancel; summands nonnegative, convex, lsc; \(F=+\infty\) on the boundary; bounded-\(EF\) weak limits are interior and \(EF\) is lsc | CORRECT |
| C11 | 23–24 | \(F-F_Y\) is bounded below on the open simplex; its lsc extension keeps \(E(F-F_Y)\le 0\); loss and barycenter pass; a finite relaxation infimum is attained | CORRECT |
| C12 | 26–27 | \(EF\ge E F_X\) with \(F_X=r(2u-1)\log(u/(1-u))\). The \(N\)-edge sum vanishes iff \(q=q_X\otimes\pi_N\). \(F_X''=r/[u^2(1-u)^2]\). Jensen and the loss cap give \(E F_X\ge\Phi_X(D)\) | CORRECT |
| C13 | 28 | On the product face, \(v=e+(1-2e)u\) and \(F_Y=r(2u-1)(1-2e)\log(v/(1-v))<F_X\) for \(u\neq 1/2\). Loss \(D<1/2\) forces \(P(u\neq 1/2)>0\), so the fiber constraint fails. Compactness rules out infimum equality. At \(D\ge 1/2\), blind rest has heat 0 | CORRECT |
| C14 | 29 | The filter restriction and this dissipation restriction are different; neither is shown sharp; this XOR argument does not by itself give a strict premium for retargeting noise, partial sensors, or changed costs | CORRECT as a boundary of this proof. “Only Step 03 has a realizability converse” is UNPROVED-BY-REVIEW (file absent) |
| C15 | 34 | `Gap.lean:34–51` is only the positive-confidence logarithm comparison. Compactness and the physical theorem have no Lean proof | CORRECT |
| C16 | 13 | Pointers to `network-floor` NOTE.md:16–24 and `sensor-price` NOTE.md:23–30, 43–45 | CORRECT as pointers. The open-gap sentence is NOTE.md:43–45. Network-floor :16–24 is the known fixed-channel comparison, not the fiber constraint |

## Why the infimum is strict

Physical stationary designs push forward to a distribution of \((q_S, a(S))\). The known bipartite step gives \(s_M\ge\int F\,d\mu\). Fiber data-processing gives \(\int(F-F_Y)\,d\mu\le 0\). Barycenter and loss pass. So the physical infimum is at least the relaxation infimum. Memory size does not enter.

\(F\) is the perspective form at STEP.md:18–20. The \(-f+f'\) terms sum to 0 because \(\pi K=0\) and rows sum to 0. Each summand is nonnegative. Splitting \(X\)-edges from \(N\)-edges and applying the log-sum inequality to the split masses \(\alpha_n=q(0,n)\), \(\beta_n=q(1,n)\) gives \(F^{(X)}\ge F_X(u)\), with equality iff \(X\perp N\) under \(q\). Both noise rates are positive, and \(t\log t-t+1=0\) only at \(t=1\), so the \(N\)-sum vanishes iff \(q=q_X\otimes\pi_N\). Thus \(F\ge F_X\), with equality on that face only.

\(F_X''(u)=r/[u^2(1-u)^2]\) exactly (sympy difference 0). So \(F_X\) is symmetric about \(1/2\), strictly convex, and increasing on \((1/2,1)\). If \(c\in\{u,1-u\}\) is the correctness of the chosen action, \(F_X\) equals the same function of \(c\), and \(Ec=1-E[\mathrm{loss}]\ge 1-D>1/2\). Jensen yields \(EF_X\ge\Phi_X(D)\).

On the product face, \(qK^N=0\) and \(v=e+(1-2e)u\), so \(|v-1/2|=(1-2e)|u-1/2|<|u-1/2|\). Direct differentiation of the Bernoulli KL gives the displayed \(F_Y\). Sympy simplifies \(F_Y\) to the Lean scalar \(r\, m\, b\log\frac{1+bm}{1-bm}\) with \(m=2u-1\) and \(b=1-2e\), for either sign of \(m\). The difference \(F_X-F_Y\) is positive for \(u\neq 1/2\). Loss \(\le D<1/2\) forbids \(u=1/2\) almost surely. The fiber constraint fails on every equality case.

The closed simplex is compact, so distributions on simplex \(\times\) actions are weakly compact. \(F\to+\infty\) at the boundary (an irreducible finite generator gives every proper support a direct outgoing edge), so \(F\) with value \(+\infty\) there is lsc. \(F-F_Y\) splits into an outgoing piece at least \(\sum q_z\lambda_z\log q_z\ge-(\sum\lambda_z)/e\), a nonnegative incoming piece, and a bounded \(\pi\)-log piece. The edge decomposition matches \(F-F_Y\) to \(4\times 10^{-15}\). The lsc extension is real and bounded below, and Portmanteau preserves \(\int(F-F_Y)\le 0\). A minimizing sequence with finite \(EF\) has a feasible limit whose \(EF\) equals the infimum, and that value cannot be \(\Phi_X(D)\).

## Independent numerics

`xreview_code/verify_gap.py` (own generator, not `TARGET/code`):

- Perspective form versus \(-(qK)\cdot\log(q/\pi)\): max absolute error \(7\times 10^{-15}\) on 400 Dirichlet distributions.
- Minimum of \(F^{(X)}-F_X\) on 500 distributions: \(+2.1\times 10^{-5}\). On the product face the residual is \(4\times 10^{-16}\). Off that face, total-variation distance \(>0.05\), the smallest \(N\)-edge sum seen was \(0.076\).
- \(F_X''\) finite-difference error at \(u=0.2,0.5,0.8\) is at most \(1.0\times 10^{-6}\). At \(1/2\), \(F''=16r\).
- Closed form versus \(m b\log\frac{1+bm}{1-bm}\), both signs of \(m\): max error \(1.8\times 10^{-15}\). Grid minimum of \((F_X-F_Y)/r\) about \(5\times 10^{-5}>0\).
- Corner \(q=(1-3\varepsilon,\varepsilon,\varepsilon,\varepsilon)\) and the three other corners, \((r,e,\nu)=(1,0.2,5)\): \(F\) grows from about \(10\) at \(\varepsilon=10^{-2}\) to about \(56\) or \(149\) at \(\varepsilon=10^{-12}\). \(F-F_Y\) stays between about \(-0.04\) and \(9.01\). Lowest value on 2000 Dirichlet draws: \(-0.458\), finite.
- Reflection \(F_Y(u)-F_Y(1-u)\) evaluates to \(0\) at five interior points (sympy does not cancel the symbol, the values do).

Chain identities, full 8-state generator, central difference at \(dt=10^{-6}\). World derivatives match \((-EF,-EF_Y,-(EF-EF_Y))\) and memory derivatives match \((EF,EF_Y,EF-EF_Y)\) to the printed digits. \(E[F-F_Y]<0\) and heat \(>EF>\Phi_X(\mathrm{loss})\).

| design | \((r,e,\nu)\) | loss | heat | \(EF\) | \(E[F-F_Y]\) | \(\Phi_X(\mathrm{loss})\) |
|---|---|---:|---:|---:|---:|---:|
| rates \((\alpha,\beta)=(9.89802,2.63268)\) | \((1,0.2,5)\) | 0.35000021 | 1.34190699 | 0.85157438 | \(-0.050965\) | 0.18571123 |
| random 3-state rates | \((1,0.2,5)\) | 0.5342 | 0.219611 | 0.030558 | \(-0.002696\) | (loss above \(1/2\); heat still \(>EF\)) |

The two-state heat and loss reproduce `theory/sensor-price-2026-12-05/twostate.py` (heat \(1.34190699\), loss \(0.35000021\)).

Hostile upper bounds on the relaxation, with barycenter, loss, and \(E(F-F_Y)\le 0\) enforced. A value \(\le\Phi_X\) would refute the theorem. None did.

| \((r,e,\nu,D)\) | \(\Phi_X\) | feasible \(EF\) found | excess |
|---|---:|---:|---:|
| \((1,0.2,5,0.35)\) | 0.185712 | 0.300257 | 0.1145 |
| \((1,0.01,100,0.45)\) | 0.020067 | 0.020084 | \(1.64\times 10^{-5}\) |

The second row is the regime where a false compactness argument would collapse. Two independent optimizers agree to \(10^{-10}\). The fiber slack is \(10^{-15}\), the total-variation distance to the product face is \(4\times 10^{-5}\), and \(EF\) stays above \(\Phi_X\). On the uncorrected product face at \(u=0.65\), \(F-F_Y=0.120198\), matching `TARGET/code/check.py`.

## Solver commands

| command | result | what it actually checks |
|---|---|---|
| `python3 -B TARGET/code/check.py` | PASS | `xor()`: 64 finite generators, max \(E(F-F_Y)=-4.3\times 10^{-5}\), min heat\(-\Phi=0.727\), face excess at \(u=0.65\) is \(0.120198\). Not the infimum |
| `python3 -B TARGET/code/check_fixpass.py` | PASS | Continuous-sensor certificate and a tariff LP. Not Step 06 |
| `python3 -B TARGET/code/check_limits.py` | PASS | Posterior LP, priced BSC, nested prefix. Not Step 06 |

No mismatch with the independent calculations on the quantities both compute.

## Lean

`cd TARGET/lean_work_link && lake env lean GTAO/Universal/Gap.lean` exited 0.
`#print axioms`:

| theorem | lines | axioms | STEP.md lines it covers |
|---|---|---|---|
| `xor_face` | Gap.lean:34–51 | propext, Classical.choice, Quot.sound | The scalar comparison \(F_Y<F_X\) for \(u\in(1/2,1)\) inside the equality-face sentence at STEP.md:28. It does not derive \(v\) or \(F_Y\), and the hypothesis is \(m\in(0,1)\) only. The \(u<1/2\) side is the same closed form (sympy identity 0) and is prose, not a Lean term |
| `coarse_KL` | Gap.lean:10–16 | same three | Not cited by STEP.md. It is the abstract log-sum inequality behind “averaging over noise … by convexity” at STEP.md:26, not instantiated on this generator |
| `fast_edge` | Gap.lean:20–29 | same three | No line of STEP.md. It is a fast-routing bound |

No `sorry`, and no axiom beyond the standard three. Compactness, attainment, the fiber constraint, and \(s_M\ge EF\) are not formalized. STEP.md:34 says this, and it is accurate.

`TARGET/lean/{TwoBitPrice,BlindConverse,Transport,Certificates}.lean` are not cited by STEP.md and are not this theorem.

## Novelty

CORRECT BUT KNOWN, and not this theorem:

- Bath heat \(\ge\) memory information flow: `CORE.md:70`; sensor-price R1 at `theory/sensor-price-2026-12-05/NOTE.md:23`.
- \(\Phi_X(D)=r(1-2D)\log((1-D)/D)\): NOTE.md:17; telegraph floor at `CORE.md:72`.
- Each fixed design with loss \(<1/2\) has heat \(>\Phi_X\): NOTE.md:8 and R2 at NOTE.md:23. A sequence of designs may still fall onto the floor. NOTE.md:43–45, `README.md:18`, and `CORE.md:82` leave that all-design lower bound open.

`theory/network-floor-2026-12-05/NOTE.md:16–24`, cited at STEP.md:13, is the known fixed-channel comparison. It is not the fiber constraint.

This step is the missing infimum statement for this one sensor at each fixed finite refresh speed. It does not close the universal floor in `README.md:5` and `CORE.md:82`.
