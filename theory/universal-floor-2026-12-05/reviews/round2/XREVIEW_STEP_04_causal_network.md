*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 04 causal organization (round 2, after fix pass)

Referee: hostile review, mathematical physics / stochastic thermodynamics / information theory / convex analysis / Lean 4.

Source: `TARGET/STEP.md` (revised; read directly). First-round review: `TARGET/PRIOR_XREVIEW.md`. Two-state note `TARGET/SOLVE_full.md` is not cited by the step and is not used. `TARGET/PROOF_NOTE.md` and `TARGET/ASTRA_FRAMING.md` were context only and are not rated. `TARGET/lean/BlindConverse.lean` and `TARGET/lean_work_link/GTAO/Universal/BlindConverse.lean` are identical; the same is true of the two `Transport.lean` copies.

Status: finished

## Rating

The three theorems in `TARGET/STEP.md` hold on the hypotheses written there. The blind-comparison inequality is the causal KL chain rule, Bernoulli data processing, and binary-KL monotonicity in the ordered regime \(E_P\ell\le D<D_0\le E_Q\ell\). The finite frontier is the convex hull of path-account expectations under a public draw of contingent plans, and the product image under independent private draws. The marginal and broadcast arithmetic is exact, and charging one unit on infinitely many occupied levels diverges.

Round 1’s Lean objection is answered by narrowing, and the narrowed statement is accurate. `BlindConverse.lean` typechecks. It proves a natural-log, strictly positive, interior-mean form of lines 3–9, including every finite number of cuts, a \([0,1]\) loss, and the paid-cut sum against the actual conditional read. It does not prove the base-2 statement, zero-probability kernels, the slack cap \(D>E_P\ell\), an optimal blind policy, lines 11–15, or a Borel extension. The step says this.

This is an information bound and an attainable-set description for a finite causal experiment. A derived currency price, a memory-heat floor for systems that steer, and a sensor lower bound above the full-read floor remain the open rows at `README.md:18`. `CORE.md:82` still records that none is claimed for every class. `TARGET/SOLVE_full.md` is a heat infimum for a stationary memory on a binary channel; this step does not prove that number.

## Per-claim table

| ID | Claim (STEP.md) | Rating |
|----|-----------------|--------|
| C1 | Blind comparison: \(B(P)\ge\mathrm{kl}_2(D\Vert D_0)\) for \(E_P\ell\le D<D_0\), \(\ell\in[0,1]\) (L3–L7) | CORRECT |
| C2 | \(\mathrm{KL}_2(P\Vert Q)=B(P)\) for the \(P(V_t\mid G_t)\) replacement; positivity by finite averaging (L9) | CORRECT |
| C3 | Arbitrary \(b_t(\cdot\mid G_t)\) raises path KL by \(\sum_t E_P\mathrm{KL}_2(P(\cdot\mid G_t)\Vert b_t)\) (L9) | CORRECT |
| C4 | Bernoulli append: \(B(P)\ge\mathrm{kl}_2(E_P\ell\Vert E_Q\ell)\) (L9) | CORRECT |
| C5 | \(E_Q\ell\ge D_0\), and Bernoulli KL monotone in the ordered regime \(p<q\) (L9) | CORRECT |
| C6 | Sharpness: fair bit, BSC(\(D\le 1/2\)), report the read; \(D_0=1/2\), \(B=1-h_2(D)\) (L9) | CORRECT |
| C7 | Scope: nonstationary, feedback, arbitrary finite kernels, no optimal selection, currency-free, ruin indicator, free channels (L7) | CORRECT |
| C8 | Distinct from `theory/SHANNON_2026-11-21.md:23–35` and `theory/GENERAL_FLOOR_FINITE_2026-11-23.md:117–129` (L9) | CORRECT |
| C9 | Public mixtures give exactly \(\mathrm{conv}\{z(u)\}\); private independent draws give the product image (L11–L13) | CORRECT |
| C10 | Public \(EC+wE\ell\) with a path-ruin cap is a finite LP; private case is multilinear; entropy is not linear in the mixture (L13) | CORRECT |
| C11 | Finite-depth glue if shared drivers stay joint; enumeration can be exponential or worse; not a CTMC reduction (L13) | CORRECT |
| C12 | Identical errors: \(P(\ge 1)=1/4\); independent: \(7/16\); these split a ruin cap of \(1/3\) (L15) | CORRECT |
| C13 | One broadcast bit; the two marginal mutual informations sum to 2 (L15) | CORRECT |
| C14 | Unit cost on infinitely many occupied levels diverges; no finite infinite-depth bound without extra hypotheses (L15) | CORRECT |
| C15 | Team optimality implies neither convergence nor coalition stability; NESTING and SWARM citations (L15–L17, L21) | CORRECT BUT KNOWN |
| C16 | Lean coverage of the blind comparison, as restated in L21–L23 | CORRECT |
| C17 | `Transport.lean:44–60` is a two-level positive-array identity (L21) | CORRECT |
| C18 | Ace lines 27–40, 43–50, 93–103, 108–145 are one-cut cancellation, indicator projection, second-argument monotonicity, and the assembled one-cut inequality in nats (L21) | CORRECT |
| C19 | `weighted_logsum:161`, `bounded_loss_dpi:188` project onto any \([0,1]\) loss (L23) | CORRECT |
| C20 | `path_layer:207`, `path_chain_n:233` are the finite positive path-KL chain (L23) | CORRECT |
| C21 | `bounded_loss_converse:253`, `blindRead:265`, `blind_converse_many_cut:273` assemble the multi-cut bound under the stated hypotheses (L23) | CORRECT |
| C22 | `#print axioms` on the six new theorems is only `[propext, Classical.choice, Quot.sound]`; `lake env lean` exit 0 (L23) | CORRECT |
| C23 | Zero-probability paths, first-argument slack monotonicity, best-blind optimization, coalition/frontier enumeration, and the Borel extension are not formalized (L23–L25) | CORRECT |

The sentence “original Ace source unchanged in `universal/lean/`” (L23) is **UNPROVED-BY-REVIEW**. That path is not in this tree. The theorems at the cited lines were checked in the file that is present.

## First-round objections

| Objection (PRIOR_XREVIEW) | What the revision does | Status |
|----------------------------|------------------------|--------|
| C16: Lean does not prove the step | L21–L25 separate Ace’s one-cut proof, the new multi-cut extension, and the unformalized cases. The separation matches the file. | Answered |
| Unscoped “increases with its second argument” is false | L9 now ends with “when the first is smaller.” That clause makes both verbs true. Without it, \(\partial_q\mathrm{kl}_2(0.8\Vert 0.2)=-5.410106\) still. The proof uses only \(p<q\). | Answered for the proof; the sentence is still easy to misread |
| Bound is zero when loss is not better than blind | L7 still says so. \(\mathrm{kl}_2(0.6\Vert 0.5)=0.0290494055453313>0\) while a blind distribution can have \(B=0\). | Answered |
| \(D_0\) must contain the comparison distribution; a cap \(Q\) can violate is outside | L3 still says so. A risky blind action at loss \(0.1\) and ruin \(0.9\), against a safe action at loss \(0.6\) and ruin \(0\), has cap-feasible loss \(0.488889\) at ruin cap \(0.2\). Comparing the uncapped distribution with that \(D_0\) drops \(E_Q\ge D_0\). | Answered |
| C15 citations partly inapt | L17 and L21 label the sentence known. The line ranges are unchanged and still partly inapt. | Partly answered |
| No heat bound and no closure of `README.md:18` | L3 and L7 keep the information-bound limit. The open rows are not claimed. | Answered |

## Checks

Script: `xreview_code/check_round2.py`. mpmath at 80 decimals for the closed forms; NumPy float64 for path enumerations. No TARGET code was imported. `STEP.md` states no command. `TARGET/code/check.py`, `check_fixpass.py`, and `check_limits.py` do not implement this step (no occurrence of the blind comparison, the frontier, or mutual information) and were not treated as evidence.

### C1–C7 (L3–L9)

Restated. \(B(P)=\sum_t I_P(V_t;H_t\mid G_t)\) with \(G_t=f_t(H_t)\). The comparison distribution \(Q\) keeps every non-cut kernel, including action-dependent world transitions, and replaces each paid kernel by \(P(V_t\mid G_t)\). On a finite alphabet every atom with \(P(h,v)>0\) has \(P(v\mid g)>0\), because that conditional is a mixture of the real kernels on the fiber. Off-support kernel values do not enter the \(P\)-expectation. The chain rule gives \(\mathrm{KL}_2(P\Vert Q)=B(P)\). A \(G\)-measurable replacement \(b_t\) adds \(\sum_t E\,\mathrm{KL}_2(P(\cdot\mid G_t)\Vert b_t)\), since
\[
\log\frac{P(v\mid h)}{b(v\mid g)}=\log\frac{P(v\mid h)}{P(v\mid g)}+\log\frac{P(v\mid g)}{b(v\mid g)}
\]
and the second term averages to the conditional KL. A coin with success probability \(\ell(\mathrm{path})\) uses the same kernel under \(P\) and \(Q\), so it preserves the path KL; data processing on the coin gives \(B(P)\ge\mathrm{kl}_2(E_P\ell\Vert E_Q\ell)\).

With natural log,
\[
\partial_q\mathrm{kl}(p\Vert q)=\frac{q-p}{q(1-q)},\qquad
\partial_p\mathrm{kl}(p\Vert q)=\log\frac{p(1-q)}{(1-p)q}.
\]
Dividing by \(\ln 2\) is the base-2 derivative. On 3160 pairs with \(p<q\), both signs were the ordered ones (0 failures): KL increases in the second argument and decreases in the first. Therefore \(E_P\ell\le D<D_0\le E_Q\ell\) yields \(\mathrm{kl}_2(D\Vert D_0)\le\mathrm{kl}_2(E_P\ell\Vert E_Q\ell)\le B(P)\). \(E_Q\ell\ge D_0\) is the definition of the blind minimum once \(Q\) is a legal blind distribution. L3 makes that legality a hypothesis: every opportunity, stop, and timing signal is a port, and the receiver may randomize from \(G_t\). An action kernel that secretly copies a hidden bit has \(B=0\) and loss \(0\), while \(\mathrm{kl}_2(0\Vert 1/2)=1\). That distribution is outside the hypothesis. Inserting a number below the true mean also breaks the displayed inequality: on the sharp BSC, \(\mathrm{kl}_2(0.05\Vert 1/2)=0.713603>1-h_2(0.2)=0.278072\).

Steered tree, enumerated, with an independent free bit \(S\sim\mathrm{Bern}(0.3)\) and a structural zero (an unpaid flag fixed at 0). \(X\) fair, \(V_1\) a BSC(\(0.15\)) with \(G_1=S\), action \(A=V_1\), \(X_2=X\oplus A\), \(V_2\) a BSC(\(0.2\)) of \(X_2\) with \(G_2=(A,S)\).
- \(B_1=0.390159695284=1-h_2(0.15)\), \(B_2=0.146793151452\), \(B=\mathrm{KL}_2(P\Vert Q)=0.536952846736\), residual \(1.1\cdot 10^{-16}\). Every positive \(P\)-atom had \(Q>0\).
- For \(b_1=\mathrm{Bern}(0.3)\) and \(b_2=\mathrm{Bern}(0.4)\), both constant on their free sigma-algebra, \(|\mathrm{KL}_2(P\Vert Q_b)-(B+\sum E\,\mathrm{KL}_2(P(\cdot\mid G)\Vert b))|=4.4\cdot 10^{-16}\).
- Loss \(\tfrac12 1_{V_1\neq X}+\tfrac12 1_{V_2\neq X_2}\) has \(E_P\ell=0.175\), \(E_Q\ell=0.5\), \(\mathrm{kl}_2=0.330984\), slack \(0.206\). A midpoint cap between the two means lowers the binary KL and stays under \(B\).

Five successive BSC reads of one fair bit, crossovers \(0.05,0.1,0.2,0.15,0.3\), trivial free information: \(|\mathrm{KL}-\sum(1-h_2)|=4.4\cdot 10^{-16}\) on \(2.031548150460\). The reads are dependent given the past; conditional mutual information given trivial \(G\) still adds. Last-read error \(0.3\) against blind error \(0.5\) has binary KL \(0.118709\) and slack \(1.913\).

A 200-draw screen of random feedback kernels found 91 distributions with mean loss below the comparison distribution and 0 chain-rule or data-processing breaks. One hundred random full-support \([0,1]\) losses had 0 Bernoulli data-processing breaks. The screen is a check, not the proof.

Scope sentences in L7 match these hypotheses. “Hierarchy or changing swarm” means a finite causal experiment that encodes them. A \(\{0,1\}\) ruin indicator is the same theorem with that path functional. One application of \(B\) does not bound two different functionals at once. If the paid ports are free in a currency account, \(B\) does not lower-bound that account.

### C6

\(\mathrm{kl}_2(D\Vert 1/2)=1-h_2(D)\), including the endpoint convention \(0\log 0=0\). At 80 decimals the gap on \(\{0,0.1,0.2,0.25,0.5\}\) is \(5.3\cdot 10^{-82}\). Dividing the natural binary KL by \(\ln 2\) reproduces \(\mathrm{kl}_2(0.1\Vert 1/2)\) with gap \(0\) at that precision. Any guess independent of a fair bit has Hamming error \(1/2\) (21 biases, one value). Path enumeration of “report the BSC read” gave \(|\mathrm{KL}-B|\le 1.1\cdot 10^{-16}\), with equality at \(D=0\) (\(B=1\)) and at \(D=1/2\) (\(B=0\)). The steered tree is a strict inequality, so the step’s “at least one family” is the right quantifier.

### C8

`theory/SHANNON_2026-11-21.md:29–35` assumes an exogenous stationary world and assumption S-A, a price per nat of directed information, and concludes the priced floor Theorem S1. The cited range 23–35 also contains the comparison table; S1 sits inside it. `theory/GENERAL_FLOOR_FINITE_2026-11-23.md:117–129` is the continuous-time path-Pinsker bound \(I_{\mathrm{alt}}\ge(\varepsilon_0-\varepsilon)^2/K_X\) on a strongly connected occupied graph. Neither is \(\mathrm{KL}_2(P\Vert Q)=B(P)\) followed by \(\mathrm{kl}_2(D\Vert D_0)\). The chain rule, data processing, and binary KL are standard tools. This package is not those two passages, and it is not CLAIM_MAP IP1 (`measurement/CLAIM_MAP_v2.md:750`), which is a different conditional-mutual-information identity for an exogenous Markov memory.

### C9–C11 (L11–L13)

Restated. For a finite horizon, a pure contingent plan \(u\), and a vector \(z(u)\) of expectations of path functionals, a public draw of \(u\) independent of nature has mean \(\sum_u\mu(u)z(u)\). That set is exactly \(\operatorname{conv}\{z(u)\}\). Independent private draws with no correlating device give \(\sum_u z(u)\prod_i\mu_i(u_i)\).

Profiles LL, RR, LR, RL with coordinates \((P(\mathrm{both\,L}), P(\mathrm{both\,R}))\): the public mixture \(\tfrac12\mathrm{LL}+\tfrac12\mathrm{RR}\) is \((1/2,1/2)\). On a \(1001\times 1001\) grid the product image never exceeds \(\min(pq,(1-p)(1-q))=1/4\).

A persistent mixture of “always 0” and “always 1” has \(P(a_1=a_2)=1\). Fresh per-site coins at marginal \(1/2\) have \(P(\mathrm{equal})=1/2\). L13 forbids smuggling the seed into a memoryless kernel. A shared environmental signal is part of the chance tree; a contingent plan may already depend on it. The product image is only the extra independent randomization.

Expectations of path functionals, including a pathwise nonlinear tariff and a ruin indicator, are linear in the public mixture. Minimizing \(EC+wE\ell\) subject to \(P(\mathrm{ruin})\le\varepsilon\) is a finite LP. Illustration: plans \((E\ell,C,P_{\mathrm{ruin}})=(0.2,3,0.5)\) and \((0.5,1,0)\), \(w=2\), cap \(1/4\). The objective on the weight \(a\) of the first plan is \(2+1.4a\), the cap forces \(a\le 1/2\), and the minimum is \(2\) at \(a=0\). The private objective is multilinear in the marginals. Mutual information is not this LP: with \(U\) a hidden fair coin and \(V=X\oplus U\), \(I(V;X\mid U)=1\) and \(I(V;X)=0\) (residual \(0\)).

Binary perfect recall has \(2^T-1\) information sets and \(2^{2^T-1}\) pure plans: 128 at horizon 3, \(2147483648\) at horizon 5. Passing a complete interface, including a shared hidden driver, is the same enumeration one level up. Passing only a marginal is C12. A stationary CTMC is not one of these finite trees. Contracts, entry, exit, delay, and stored information are representable as primitives of a finite tree; the step does not derive further consequences from them.

### C12–C14 (L15)

Identical error indicators of marginal \(1/4\) have \(P(\text{at least one error})=1/4\). Independent indicators have \(1-(3/4)^2=7/16=0.4375\). Since \(1/4\le 1/3<7/16\), the same one-child marginals disagree on a ruin cap of \(1/3\). A perfect broadcast of one fair bit has \(I(X;Y_i)=1\) for each receiver (computed from the two-point joint), sum \(2\), and \(I(X;Y_1,Y_2)=1\). The same pattern nests to any finite depth. The partial sum of unit costs through \(10^5\) occupied levels is \(10^5\). A summable hypothesis could still give a finite total; L15 does not claim otherwise.

### C15

The negative sentence is already the repo’s, once the citations are read at the lines that actually say it.

- `theory/nesting-2026-11-28/NESTING.md:40–49` is Theorem N. In that subtree-cost family every joint minimum is a Nash point, and a Nash point need not be a joint minimum (\(\Phi=(xy-1)^2\)). Those lines do not deny unilateral stability of a team optimum, and they do not discuss convergence or coalitions.
- Convergence time is outside Theorem N. Proposition N2b (`NESTING.md:55`) says how long the chain takes to leave a worse Nash point is not bounded.
- `NESTING.md:65–67` is the setting of the N3 fold, not a convergence or core theorem.
- `theory/swarm/SWARM_RULE.md:42` and the ledger row `:179` state that with public reads and no member holding more than half the stake, no merger is stable against a member leaving. Line `:178` is the excludable-read core condition, a different case.

Team optimality alone does not yield convergence or coalition stability. In the subtree family it does yield unilateral Nash. The step does not deny that. Labelling the sentence known is right. The line ranges were not repaired.

## Lean

Commands, both exit 0, no warning text:

- `cd TARGET/lean_work_link && lake env lean GTAO/Universal/BlindConverse.lean`
- `cd TARGET/lean_work_link && lake env lean GTAO/Universal/Transport.lean`

`#print axioms` on `kl_kernel_cancel`, `kl_coin`, `binKL_mono`, `blind_converse_one_cut`, `weighted_logsum`, `bounded_loss_dpi`, `path_layer`, `path_chain_n`, `bounded_loss_converse`, `blind_converse_many_cut`, and `GTAO.Universal.path_chain` each returned exactly `[propext, Classical.choice, Quot.sound]`. No `sorry` and no `sorryAx`. The six new theorems are the ones L23 names; the four Ace theorems and `path_chain` have the same axiom list. `blindRead` is a definition.

`FiniteFloor.log_sum_le` (`TARGET/lean_work_link/GTAO/FiniteFloorPairwise.lean:41`) is the log-sum inequality used by the coin and the weighted projection, including the empty-sum case.

### Which STEP.md lines each theorem covers

| Theorem | File lines | Covers | Does not cover |
|---------|------------|--------|----------------|
| `kl_kernel_cancel` | `BlindConverse.lean:27–40` | L9, one paid cut: downstream kernel \(R\) cancels and \(\mathrm{KL}(P\Vert Q)=\sum_h\mu(h)\mathrm{KL}(K\Vert K')\), natural log, every atom strictly positive | Iteration, base 2, a fractional loss, L11–L15 |
| `kl_coin` | `:43–50` | L9 for a \(\{0,1\}\) loss set: log-sum on the set and its complement | A coin whose success probability lies in \((0,1)\) on an atom; zeros |
| `binKL_mono` | `:93–103` | L9, second argument only, on \(0<a\le b\le c<1\), natural log | First-argument slack; the unscoped derivative |
| `blind_converse_one_cut` | `:108–145` | L3–L9 for one cut, indicator loss, natural log, \(0<P(S)\le D_0\le Q(S)<1\), with normalization and a supplied blind comparison | Lines 11–15; base 2; a loss cap \(D>P(S)\); an optimal blind policy |
| `path_chain` | `Transport.lean:44–60` | The two-level positive-array identity L21 points at. Same algebra as one step of the chain. No stationarity hypothesis | L3–L9 as a multi-cut theorem. L21 says this |
| `weighted_logsum` | `:161–185` | The weighted log-sum used for a \([0,1]\) loss. Zero weights are dropped | The bound by itself |
| `bounded_loss_dpi` | `:188–202` | L9 data processing for \(\ell(i)\in[0,1]\), including individual zeros and ones, under a strictly positive finite probability | Means in \(\{0,1\}\) except the trivial constant loss; base 2 |
| `path_layer` | `:207–229` | One layer of the L9 chain rule, histories equivalent to a product, both arrays strictly positive. The second kernel need not be row-stochastic for the algebra | Conditional mutual information, until the second kernel is the conditional read |
| `path_chain_n` | `:233–248` | L9 equality \(\mathrm{KL}(P_N\Vert Q_N)=\sum_{n<N}E_{P_n}\mathrm{KL}(k_n\Vert b_n)\) for any finite tower of strictly positive layers | The blind choice of \(b_n\); the loss |
| `bounded_loss_converse` | `:253–261` | L9 assembly in nats: \(\mathrm{binKL}(E_P\ell\Vert D_0)\le B\) when \(0<E_P\ell\le D_0\le E_Q\ell<1\) and \(\mathrm{KL}(P\Vert Q)=B\) | \(\mathrm{binKL}(D\Vert D_0)\) for a cap \(D>E_P\ell\); base 2 |
| `blindRead` | `:265–268` | The fiber mixture \(P(v\mid G=f(h))\). Hand check: if \(k\) is row-stochastic the mixture is a probability. That row-sum is not a lemma in the file | Positivity off the hypotheses |
| `blind_converse_many_cut` | `:273–294` | L3–L9 in nats, any finite number of cuts, \([0,1]\) loss, actual conditional on each paid fiber, identical unpaid kernels, sum over paid cuts only. Blind feasibility, factorizations, and terminal normalization are inputs | Base 2; zero-probability kernels; the slack cap; best-blind search; L11–L15; Borel spaces |

L21’s “divide by \(\log 2\)” is the right one-line corollary and is not a Lean theorem. The inequality direction is unchanged because \(\ln 2>0\).

## Boundaries, relative to the goal file

Kept by the step, and confirmed here:

- The comparison is an information bound (L3).
- A port that is already free in an account is not given an account lower bound by \(B\) (L7).
- The bound is the zero patch when mean loss is not strictly better than blind (L7).
- A cap the comparison distribution can violate is excluded from \(D_0\) (L3).
- Child marginals and sums of child bit counts are the wrong global cost (L15).
- Infinite depth has no finite conclusion from unit costs alone (L15).
- Public mixtures and private product mixtures are different sets (L11).
- The attainable set is finite to write and is not an efficient solver (L13).

Still open, and not established by these checks: a currency-independent price per bit, a task-performance-independent positive price, a lower bound above FLUX-FLOOR for every noisy sensor, and a memory-heat floor for systems that steer. Those are the open rows at `README.md:18` and `CORE.md:82`.

## Spend

The step says “no separate paid call; model cost unmetered.” No invoice was in the step to audit. This referee made no paid call.
