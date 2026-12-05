*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 04 causal organization (blind comparison and finite frontier)

Referee: hostile review, mathematical physics / stochastic thermodynamics / information theory / convex analysis / Lean 4.

Source: `TARGET/STEP.md` (read directly). Repo copy treated as fresh main. `TARGET/ASTRA_FRAMING.md` was context only and is not rated. No `TARGET/code/`. STEP.md states no command to rerun.

Status: finished

## Rating

The blind-comparison inequality, the finite extensive-form frontier, and the marginal/broadcast counterexamples are correct on the hypotheses written in STEP.md. Independent high-precision checks match the identities; a steered two-cut tree matches the chain rule, the KL excess, and Bernoulli data processing. Nothing in the three theorems was found false.

This is not a heat bound and not a derived currency price per bit. It does not close `README.md:18` ("Not shown"): no floor on memory heat for systems that steer, no sensor lower bound above the full-read floor for every design, and no physical derivation of an above-cell price. `D_0` must be a blind minimum over a class that contains the comparison distribution; a ruin cap the comparison distribution can violate is outside the argument, and the step says so. Infinite depth is explicitly unbounded. Lean typechecks and does not prove these theorems.

## Per-claim table

| ID | Claim (STEP.md) | Rating |
|----|-----------------|--------|
| C1 | Blind comparison: \(B(P)\ge\mathrm{kl}_2(D\Vert D_0)\) for \(E_P\ell\le D<D_0\), \(\ell\in[0,1]\) (L3–L7) | CORRECT |
| C2 | \(\mathrm{KL}_2(P\Vert Q)=B(P)\) for the \(P(V_t\mid G_t)\) replacement; positivity by finite averaging (L9) | CORRECT |
| C3 | Arbitrary \(b_t(\cdot\mid G_t)\) raises the path KL by \(\sum_t E_P\mathrm{KL}_2(P(\cdot\mid G_t)\Vert b_t)\) (L9) | CORRECT |
| C4 | Bernoulli append: \(B(P)\ge\mathrm{kl}_2(E_P\ell\Vert E_Q\ell)\) (L9) | CORRECT |
| C5 | \(E_Q\ell\ge D_0\), and Bernoulli KL is monotone in the ordered regime \(p<q\) (L9) | CORRECT |
| C6 | Sharpness: fair bit, BSC(\(D\le 1/2\)), report the read; \(D_0=1/2\), \(B=1-h_2(D)\) (L9) | CORRECT |
| C7 | Scope: nonstationary, feedback, arbitrary finite kernels, no optimal selection, currency-free, ruin indicator, free channels (L7) | CORRECT |
| C8 | Distinct from `theory/SHANNON_2026-11-21.md:23–35` and `theory/GENERAL_FLOOR_FINITE_2026-11-23.md:117–129` (L9) | CORRECT |
| C9 | Public mixtures give exactly \(\mathrm{conv}\{z(u)\}\); private independent draws give the product image (L11–L13) | CORRECT |
| C10 | Public \(EC+wE\ell\) with a path-ruin cap is a finite LP; private case is multilinear; entropy is not linear in the mixture (L13) | CORRECT |
| C11 | Finite-depth glue if shared drivers stay joint; enumeration can be exponential or worse; not a CTMC reduction (L13) | CORRECT |
| C12 | Identical errors: \(P(\ge 1)=1/4\); independent: \(7/16\); these split a ruin cap of \(1/3\) (L15) | CORRECT |
| C13 | One broadcast bit; the two marginal mutual informations sum to 2 (L15) | CORRECT |
| C14 | Unit cost on infinitely many occupied levels diverges; no finite infinite-depth bound without extra hypotheses (L15) | CORRECT |
| C15 | Team optimality implies neither convergence nor coalition stability; NESTING and SWARM citations (L15) | CORRECT BUT KNOWN |
| C16 | Lean in `TARGET/lean/` proves the step | UNPROVED |

## Checks

Scripts: `xreview_code/check_step04.py`, `xreview_code/adversary.py`. mpmath at 80 decimals for the Bernoulli identities. No solver code was imported.

### C1–C7 (STEP.md L3–L9)

Restated. \(B(P)=\sum_t I_P(V_t;H_t\mid G_t)\) with \(G_t=f_t(H_t)\). Build \(Q\) by replacing each paid kernel with the \(P\)-conditional \(P(V_t\mid G_t)\), leaving every other kernel as in \(P\). Then \(\mathrm{KL}_2(P\Vert Q)=B(P)\). An auxiliary coin with success probability \(\ell(\mathrm{path})\) has the same conditional kernel under \(P\) and \(Q\), so it does not change the path KL, and the log-sum inequality / data processing on the coin gives \(B(P)\ge\mathrm{kl}_2(E_P\ell\Vert E_Q\ell)\). In the regime \(E_P\ell\le D<D_0\le E_Q\ell\), Bernoulli KL decreases in its first argument and increases in its second, hence \(B(P)\ge\mathrm{kl}_2(D\Vert D_0)\).

Closed form, used as the monotonicity test: with \(\ln\) the natural log,
\[
\frac{\partial}{\partial q}\mathrm{kl}_2(p\Vert q)=\frac{q-p}{q(1-q)\ln 2}.
\]
So the second argument increases KL if and only if \(q\ge p\). A grid of 19701 pairs with \(p<q\) had no sign failure in either partial derivative. The unscoped sentence "increases with its second argument" is false: the centered derivative of \(\mathrm{kl}_2(0.8\Vert 0.2)\) in \(q\) is \(-5.410106\). The proof only uses the ordered regime, and L7 already sets the bound to zero when loss is not strictly better than blind. That patch is necessary: \(\mathrm{kl}_2(0.6\Vert 0.5)=0.029049405545331364>0\), while a blind strategy can have \(B=0\) and mean loss \(0.6\).

Positivity. On a finite alphabet, \(P(v\mid g)=\sum_h P(h\mid g)P(v\mid h)\). Every atom with \(P(h,v)>0\) therefore has \(P(v\mid g)>0\). Checked on a three-point deterministic channel. Off-support values of the kernel do not enter the \(P\)-expectation. Arbitrary replacements \(b_t\) can make KL infinite; the identity is then in the extended reals.

Why \(Q\) is blind. \(E_Q\ell\ge D_0\) holds only if \(Q\) is feasible for the class whose minimum is \(D_0\). That is true when every agent kernel is measurable with respect to \(G\) and previously synthesized symbols. L3 requires omitted opportunities, stopping, and timing to be represented as ports. A side channel hidden inside an "action kernel" would make \(Q\) non-blind and the inequality false; the hypothesis forbids that modeling. \(Q\) is an information projection at the cuts, not the loss minimizer. Monotonicity still lowers the second argument from \(E_Q\ell\) down to \(D_0\).

A ruin cap is not free. If \(D_0\) is replaced by a minimum taken only over blind distributions that meet a cap which \(Q\) itself violates, the comparison \(E_Q\ell\ge D_0\) can fail and \(\mathrm{kl}_2(D\Vert D_0^{\mathrm{cap}})\) can exceed \(B\). L3 states the restriction. The bound does not price a capped problem by the capped blind optimum.

Steered check (not the BSC family). \(X\) fair, \(V_1\) a BSC(\(0.15\)), action \(A=V_1\), \(X_2=X\oplus A\), \(V_2\) a BSC(\(0.2\)) of \(X_2\), \(G_2=A\), loss half error-at-1 plus half \(1_{V_2=1}\).
- \(B_1=0.390159695284=1-h_2(0.15)\)
- \(B=0.536952846736=\mathrm{KL}_2(P\Vert Q)\) within \(2\cdot 10^{-16}\)
- For \(b_1=\mathrm{Bern}(0.3)\) and \(b_2=\mathrm{Bern}(0.25)\), \(\mathrm{KL}_2(P\Vert Q_b)=B+\sum E\,\mathrm{KL}_2(P(\cdot\mid G)\Vert b)\) with difference \(0\)
- \(\mathrm{kl}_2(E_P\ell\Vert E_Q\ell)=0.100143597140\), and \(\mathrm{KL}-\mathrm{kl}=0.4368>0\)

So feedback does not break the chain rule, and the Bernoulli step is generally slack. A separate side-information case (\(X\in\{0,1,2\}\) with masses \(1/4,1/4,1/2\), free \(G=1_{X=2}\), perfect paid read, Hamming loss) has \(E_P\ell=0\), \(D_0=E_Q\ell=1/4\), \(B=1/2\), \(\mathrm{kl}_2(0\Vert 1/4)=\log_2(4/3)=0.4150374992788437\), slack \(0.085\).

Scope sentences in L7 match these hypotheses. "Hierarchy or changing swarm" means a finite causal experiment that encodes them. It is not a separate composition theorem; L15 is the composition statement, and it is negative. A \(\{0,1\}\) ruin indicator is the same theorem with that path functional. One application of \(B\) does not bound loss and ruin by the sum of two Bernoulli KLs. If the paid ports are free in a currency account, \(B\) does not lower-bound that account. L7 says this.

A 200-draw search of random steered policies found 86 distributions with \(E\ell<D_0\), and none with \(\mathrm{KL}<\mathrm{kl}_2(E\ell\Vert D_0)\). That search is a screen, not a proof. The proof is the chain rule plus data processing plus the derivative above.

### C6

Fair bit, one BSC(\(D\)), report the read, Hamming loss. \(E_P\ell=D\), \(E_Q\ell=1/2\), \(B=1-h_2(D)\). Algebra: \(\mathrm{kl}_2(D\Vert 1/2)=1-h_2(D)\). Path enumeration for \(D\in\{0,0.1,0.2,0.25,0.5\}\) gave \(|\mathrm{KL}-B|\le 1.1\cdot 10^{-16}\). At 80 decimals, \(\mathrm{kl}_2(0.1\Vert 1/2)-(1-h_2(0.1))\) is about \(10^{-81}\). Equality is in this family, including the endpoint \(D=0\) (\(B=1\)). The step does not claim equality in general; the steered tree is a strict inequality.

### C8

`theory/SHANNON_2026-11-21.md:29–35` assumes an exogenous stationary world and S-A, a price per nat of directed information, and concludes a priced information floor (Theorem S1). `theory/GENERAL_FLOOR_FINITE_2026-11-23.md:117–129` is a continuous-time flux bound \(I_{\mathrm{alt}}\ge(\varepsilon_0-\varepsilon)^2/K_X\) on a strongly connected occupied graph. Neither is the finite-horizon identity \(\mathrm{KL}_2(P\Vert Q)=B(P)\) followed by \(\mathrm{kl}_2(D\Vert D_0)\). The citation ranges contain those statements. The ingredients used here (chain rule, data processing, Bernoulli KL) are standard and are not this package in the repo. Locally, \(\mathrm{kl}_2(D\Vert D_0)\) is quadratic in \(D-D_0\), as is path-Pinsker; on the BSC family the quadratic bound is tight because both sides equal \(1-h_2(D)\).

For a fair bit under Hamming loss the number \(1-h_2(D)\) is also the rate-distortion function. For a general \([0,1]\) path functional the Bernoulli bound is weaker than a rate-distortion converse and is not claimed to be that converse.

### C9–C11 (STEP.md L11–L13)

Restated. For a finite horizon, pure contingent plans \(u\), and a vector \(z(u)\) of expectations of path functionals, a public draw of \(u\) independent of nature's innovations has mean \(\sum_u\mu(u)z(u)\). Every such vector is a convex combination, and every convex combination is realized by one public draw. That is \(\mathrm{conv}\{z(u)\}\). Independent private draws with no correlating device give \(\sum_u z(u)\prod_i\mu_i(u_i)\), which need not be convex.

Checked. Profiles LL, RR, LR, RL with coordinates \((P(\mathrm{both\,L}), P(\mathrm{both\,R}))\). The public mixture \(\tfrac12\mathrm{LL}+\tfrac12\mathrm{RR}\) is \((1/2,1/2)\). On a \(1001\times 1001\) grid the product image never exceeds \(\min(pq,(1-p)(1-q))=1/4\).

A memoryless controller cannot smuggle a persistent seed. The \(1/2\)–\(1/2\) mixture of "always 0" and "always 1" has \(P(a_1=a_2)=1\). Independent per-site coins at marginal \(1/2\) have \(P(\mathrm{equal})=1/2\). L13 states the restriction.

Linear program. Coordinates that are expectations, including a pathwise nonlinear tariff and a ruin probability, stay linear in \(\mu\). Minimizing \(EC+wE\ell\) subject to \(P(\mathrm{ruin})\le\varepsilon\) is therefore a finite LP in the public mixture. Illustration only: plans \((E\ell,C,P_{\mathrm{ruin}})=(0.2,3,0.5)\) and \((0.5,1,0)\), \(w=2\), cap \(1/4\). The objective on the mixture weight \(a\) of the first plan is \(2+1.4a\), the cap forces \(a\le 1/2\), and the minimum is \(2\) at \(a=0\). The private image is multilinear in the marginals and not claimed to be convex. A charge that is nonlinear in the distribution, rather than the expectation of a path functional, is not this LP. Mutual information is such a charge: if \(U\) is a hidden fair coin and \(V=X\oplus U\), then \(I(V;X\mid U)=1\) while \(I(V;X)=0\) (numeric residual \(0\)). L13 forbids averaging the profile entropies. Time-labelled histories are the perfect-recall case, where pre-drawing a contingent table matches behavioral randomization. A shared environmental signal is chance, not a public coin. L13 says that.

Glue. The same enumeration applies at any finite depth if the interface passed to the next tree includes shared hidden drivers. C12 is the counterexample to passing only marginals. The construction is a witness (a mixture, or a vertex) and a converse for that finite public-mixture set. It is not an algorithm: the number of tables is exponential in the number of information sets, and that number can itself be exponential in the horizon. A stationary CTMC is not one of these finite trees. L13 says that.

Contracts, entry, exit, delay, and stored information are representable as primitives of a finite tree. The step does not derive their consequences beyond that representation.

### C12–C14 (STEP.md L15)

Identical error indicators with marginal error \(1/4\) give \(P(\text{at least one error})=1/4\). Independent indicators give \(1-(3/4)^2=7/16=0.4375\). Since \(1/4\le 1/3<7/16\), the same one-child marginals disagree on a ruin cap of \(1/3\). A perfect broadcast of one fair bit has \(I(X;Y_i)=1\) for each receiver, sum \(2\), and \(I(X;Y_1,Y_2)=1\). Adding child bit counts, or matching only boundary marginals, is a false global cost. Both arithmetic facts are exact.

The same pattern nests to any finite depth. Charging \(1\) at each of infinitely many occupied levels diverges (partial sum through \(10^5\) levels is \(10^5\)). That does not forbid a finite bound under a summable hypothesis. L15 does not claim more.

### C15

The sentence is already the repo's, not a new separation.

- `theory/nesting-2026-11-28/NESTING.md:40–49` is Theorem N: in the subtree-cost family every joint minimum is a Nash point, and a Nash point need not be a joint minimum (\(\Phi=(xy-1)^2\)). It does not say that a team optimum fails unilateral stability. Lines `65–67` are the setting of the N3 fold, not a convergence or core theorem. The citation range is partly inapt.
- Convergence is not part of Theorem N. Proposition N2b concentrates the stationary distribution on the joint minimum only as \(\gamma\to\infty\) under extra hypotheses, and it does not bound the time to leave a worse Nash point (`NESTING.md:55`).
- Coalition stability fails in the repo without this step. `theory/swarm/SWARM_RULE.md:42` and `:179`: with public reads and no member holding more than half the stake, no merger is stable against a member leaving. Line `:178` is the excludable-read core condition, a different case.

Team optimality alone does not give convergence or coalition stability. In the subtree family it does give unilateral Nash. The step does not deny that.

### C16 — Lean

`TARGET/lean/Transport.lean` and `TARGET/lean/Certificates.lean` are identical to the copies under `TARGET/lean_work_link/GTAO/Universal/`. Also present only in the work link: `Gap.lean`, not named in STEP.md.

Commands, all exit 0, no warning text:

- `cd TARGET/lean_work_link && lake env lean GTAO/Universal/Certificates.lean`
- `lake env lean GTAO/Universal/Transport.lean`
- `lake env lean GTAO/Universal/Gap.lean`

What typechecks:

- `path_chain`: one two-level factorization \(\sum p k\log((pk)/(qb))=\sum p\log(p/q)+\sum p\,k\log(k/b)\), all masses strictly positive, \(k\) a row-stochastic kernel. It is not an iterated causal tree, not the blind replacement, and not the Bernoulli step.
- `merge_rate_pairs`, `coarse_KL`: log-sum consequences of `FiniteFloor.log_sum_le`.
- `atom_traffic`, `split_column`: algebra.
- `tariff_converse`, `tariff_witnesses`, `no_constant_exchange`: for \(p_0+p_1+p_2=1\), \(p_i\ge 0\), \((2p_0+p_1)/4\le 1/4\) implies \(p_1+2p_2\ge 1\) and \(p_1+3p_2\ge 1\); the zero-accuracy case forces \((p_1+2p_2,p_1+3p_2)=(2,3)\); no \(r\) has \(r=1\) and \(2r=3\). A \(21\times 21\) grid had 0 failures. This is the framing's three-point non-proportional tariff, not a universal price.
- `aggregate_price`: summing \(I_i\le K c_i\). True, and not a license to add mutual informations (C13).
- `cancel_potential`: a balanced flow removes a telescope.
- `tilt_square`, `tilt_variance`: \(4ab(b-t)(t-a)\le(b-a)^2 t^2\) is the square \(((a+b)t-2ab)^2\ge 0\). Grid slack minimum \(0\).
- `fast_edge`: \(J\log((t+J)/t)\le J^2/t\) for \(J\ge 0\), \(t>0\). Grid slack minimum \(0\).
- `xor_face`: strict inequality for \(b,m\in(0,1)\), \(r>0\). Nine interior samples, 0 failures.

`Certificates.lean:6–8` says the information chain rule is not formalized. That disclaimer is right about the blind-comparison theorem and inconsistent with the existence of the one-step `path_chain`. Neither file states C1–C15. Formalization of the step is UNPROVED.

## Boundaries, relative to the goal file

Kept by the step, and confirmed here:

- No heat interpretation (`STEP.md` L3).
- No account bound for a port that is already free (L7).
- Bound is zero when mean loss is not strictly better than blind (L7).
- Do not impose a cap the comparison distribution can violate (L3).
- Do not export child marginals or add child bit counts (L15).
- No finite conclusion for infinite depth without further hypotheses (L15).
- Public mixtures and private product mixtures are different sets (L11).
- The attainable set is finite to write and not an efficient solver (L13).

Not claimed in STEP.md, and not established by these checks: a currency-independent price per bit, a task-performance-independent positive price, a lower bound above FLUX-FLOOR for every noisy sensor, or a memory-heat floor for systems that steer. Those remain the open rows at `README.md:18` and `CORE.md:82`.

## Spend

Solver line: "no separate paid call; model cost unmetered." No command or invoice was available to audit. This referee made no paid call.
