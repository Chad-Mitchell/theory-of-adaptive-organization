# Many parties, one comparison: what transfers, what does not

## In plain words
1. A rival can follow a fixed rule without making a fixed move.
2. To compare your choices, let that rule react to each of them.
3. If you need a guarantee, test every legal opposing rule.
4. A guarantee against cooperating rivals is not a prediction that they cooperate.
5. On equal terms in a head-to-head contest, neither side can ensure an edge.
6. Everyone choosing well for themselves need not give the best team result.
7. Safety limits tied to other people's choices can leave no equilibrium.
8. An equilibrium describes choices that fit together, not a path that reaches them.
9. A rule that cycles can still be judged by what happens before a deadline.
10. Adding finitely many rivals is different from passing to an infinite population.

<a id="best-reply"></a>
## 1. Best reply to specified opponents

**PROVED-IN-CLASS — best reply is D.** Take one focal party and any finite number of rivals. Specify their complete contingent rules, not just what they did on a reference run. They may learn, negotiate, or change hardware if their rules say how. Among the focal party's legal plans, D returns a least-cost feasible reply or certifies infeasibility. **RESTRICTS THE CLASS:** D needs a finite deadline, effective finite parts, histories, actions and exactly comparable inputs (rational data suffice), a specified chance distribution, scalar stake and cap. It does not infer a rival's response to an untried move. **FULLY GENERAL** as an identity of comparisons wherever the induced distributions and expectations exist; without D's restrictions this identity need not give a minimizer or an algorithm (`CORE.md:5–13,25–31`; `theory/final-form-2026-12-07/ITEM_02_design.md:51–64`).

**Reduction.** Put the rivals' records, internal states, initial draws and subsequent updates into D's world. At each decision use the original order of moves and reveals. Feed each rival only its own reports; give the focal parts only their original reports. A specified prior on rival types or rules is part of the joint initial distribution, not an announcement of the draw. Keep any correlation with the world and any lawfully shared signals. Append a flag that stays set after the first ruin hit through deadline \(H\), even if the reserve recovers.

For **every** focal plan \(u\), including unilateral deviations, match the initial distribution and the controlled joint kernel for actions, reports, time, charges, loss and ruin at every history it can reach. Match the implementable focal plans in both directions, including installation fees, local information ties and coin access. Induction on the path length gives the same prefix distribution: multiply its current mass by the same next kernel, then sum over hidden states. Thus the same leaves give
\[
 J_i(u)=E_u[C_i]+w_iE_u[\ell_i],\qquad r_i(u)=P_u(\tau_i\le H).
\]
The feasible comparisons and their implementing replies coincide. Enumerating rows, using a legal shared draw, or using independent local coins now follows D **in the original coordination class** (`theory/final-form-2026-12-07/ITEM_02_design.md:19–29,31–36,44–47`). There is no need to observe a rival's internal state to sum over it.

**COUNTEREXAMPLE — replaying moves gives the wrong reply. RESTRICTS THE CLASS:** a two-move witness suffices. Choose bit \(a\); a rival observes it and copies, \(b=a\). Choose 0 at charge \(1/4\) or 1 for free; loss is \(b\), stake 1, ruin is \(b=1\), cap \(1/2\). The observed run is \((0,0)\). Freezing the observed **move** \(b=0\) declares 1 safe and cheaper. Freezing the **rule** yields cost 1 and certain ruin at \(a=1\); 0 costs \(1/4\) and is safe. Even allowing a hidden probability \(p\) of choosing 1, true cost is \(1/4+3p/4\) and risk is \(p\): the unique reply is 0.

<a id="security"></a>
## 2. Security against a coalition

**PROVED-IN-CLASS — security is robust D.** Write \(A_{ut}=J_i(u,t)\), \(R_{ut}=P_{u,t}(\tau_i\le H)\). A row is a complete focal plan; a column \(t\) is a complete *legal joint opposing policy*, including its responses after deviations. Write \(A_t,R_t\) for the corresponding columns. For a free ex ante row lottery \(x\) whose realization is hidden from the rivals, the guaranteed upper cost is
\[
 X=\{x\in\Delta: x^\top R_t\le\epsilon_t\ \forall t\},\qquad
 V=\min_{x\in X}\max_t x^\top A_t .
\]
If \(X\) is empty there is no guarantee at these caps. Otherwise use D's program (2) with \(b_t=0\): condition on each column, average rows, then take the worst cost. **Every** column must pass its own cap, including columns that do not maximize cost. The inequalities extend to independent mixtures of columns by averaging (with a common cap, the same bound holds). Cost regret would subtract a specified column baseline and is a different objective (`theory/final-form-2026-12-07/ITEM_02_design.md:38–45`).

**RESTRICTS THE CLASS:** finite legal menus, specified timing, bilinear expectations and implementable lotteries as above. Coalition members may agree on contingent local rules; this does not give them a real-time channel for pooling private records. Enlarging their menu to include that channel gives a conservative bound for the original game, not equality. Treating \(N-1\) rivals as a coalition is a **guarantee, not a forecast** of their incentives. If only independent private draws are available to the focal parts, use D's product program, not the hull or an automatic minimax equality. A rival may know \(x\) and react to observations during play. Announcing the *drawn row* before its choice instead lets it choose a column conditional on that row. For example, with safe bits and focal cost 1 for a match, 0 otherwise, a hidden fair bit guarantees \(1/2\); an announced bit costs 1 against a copier. After announcement risk too must be checked against contingent columns.

**KNOWN — minimax** ([von Neumann, 1928](https://doi.org/10.1007/BF01448847)). **RESTRICTS THE CLASS:** two opposing objectives, independent choices from nonempty compact lottery polytopes. Here \(\min_{x\in X}\max_{y\in\Delta_T}x^\top Ay=\max_{y\in\Delta_T}\min_{x\in X}x^\top Ay\): replace \(X\) by its finite vertex set and apply finite minimax, since lotteries on those vertices implement exactly \(X\). The right-hand minimum is still over the **robustly** safe set, not a cap averaged only under \(y\). This is a zero-sum evaluation of *one* party's cost; in a general-sum interaction each party has its own security problem.

**PROVED-IN-CLASS — no supremacy on symmetric terms.** Let \(A\) now be a **signed net cost** for the row player, column cost \(-A\) (two gross nonnegative ledgers need not be negatives). Identify the two plan menus under exchange of roles, with the same nonempty implementable mixed set \(S\) on each side, including any independently imposed robust restrictions. Assume \(A=-A^\top\). Then \(x^\top Ax=0\); matching the other distribution shows \(\min_x\max_y x^\top Ay\ge0\) and \(\max_y\min_x x^\top Ay\le0\). Minimax on \(S\times S\) identifies the two, hence both equal zero. Individual runs need not tie. A cap imposed on the focal party alone against unrestricted opposing columns need **not** give \(S\times S\).

**Necessary, not sufficient:** a positive guaranteed edge requires breaking this role-exchange symmetry of the effective game (or leaving the zero-sum comparison). For row, *within* zero sum it requires exactly a feasible lottery \(x\) with \(\sup_{y}x^\top Ay<0\), i.e. a strictly favorable cost margin against **every** legal opponent. An extra observation, a different move/reveal time, cheaper judgment or better hardware, a different loss stake, or different feasible sets from a ruin cap can break symmetry. No particular one is necessary, and an unused extra signal or a slack cap can change nothing.

**PROVED — price monotonicity and envelope. FULLY GENERAL** for a well-defined worst-cost comparison with the *same* nonempty feasible and opposing menus, distributions, losses and finite values. Lower only the focal expected charge, by \(\delta(u,t)=c(u,t)-c'(u,t)\ge0\). Put \(D_c=\sup_{u,t}|\delta(u,t)|\) over plan profiles (just \(\sup_u|\delta(u)|\) for a row-only charge). Profilewise \(A-D_c\le A'\le A\); averaging, taking worst cases and taking infima preserve both inequalities. Hence \(V-D_c\le V'\le V\), or \(0\le(-V')-(-V)\le D_c\) for an edge measured as negative cost. For signed price changes the two-sided sandwich gives \(|V'-V|\le D_c\). If the price change also changes reserve risk, feasible hardware or what rivals observe, the fixed-menu envelope does not follow.

<a id="everyone-optimizes"></a>
## 3. Everyone optimizes

**KNOWN — finite mixed Nash existence** ([Nash, 1950](https://doi.org/10.1073/pnas.36.1.48)). **RESTRICTS THE CLASS:** each party independently draws a complete plan from its own fixed nonempty finite menu; all expected costs are finite. Compile the profile cost tables by §1. A Nash profile admits no cheaper unilateral deviation against the other parties' unchanged **rules**. On a fixed simplex it suffices to test pure deviations by linearity. Filtering each party's pure menu by an own-plan cap *before* mixing restores this theorem if each menu remains nonempty. If instead an own-only cap is enforced *ex ante*, each party has a fixed simplex slice: use its finitely many vertices as pure choices, then average the equilibrium lotteries back to the original plans. These two cap conventions have different feasible sets. Existence says nothing about reachability, uniqueness, coalitional departures or team optimality.

**COUNTEREXAMPLE — opponent-dependent first-hit caps can destroy even mixed existence. RESTRICTS THE CLASS:** two players, two choices, independent lotteries, one deadline. Let \(p,q\) be their respective probabilities of choosing 1. Row cost is \(1-p\); column cost is the probability of disagreement \(p(1-q)+(1-p)q\). Each has cap \(1/2\) on its own first-hit probability. In row/column bit order \(0,1\), the risk tables are
\[
 R_1=\begin{pmatrix}1/2&1/2\\1/2&1\end{pmatrix},\qquad
 R_2=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
\]
At the deadline flip a ruin coin for each party with the indicated cell probability; there is no earlier hit. Thus the restrictions are \(1/2+pq/2\le1/2\) and \((1-p)q\le1/2\). Every individual slice is nonempty (own bit 0 is always feasible); \((0,0)\) is jointly feasible. But if \(q=0\), row uniquely replies \(p=1\), where column uniquely replies \(q=1\). If \(q>0\), row must take \(p=0\), where column uniquely replies \(q=0\). These cases exhaust **all real mixed probabilities**. The first feasible correspondence jumps at \(q=0\); empty feasible sets and rounding play no part. As usual for a generalized Nash equilibrium, a unilateral deviation must satisfy the *deviator's* cap against the unchanged opponents; the proposed equilibrium itself must satisfy everyone's cap. Giving another player a veto over each deviation is a different game.

**KNOWN — a sufficient repair** ([Debreu, 1952, *A Social Equilibrium Existence Theorem*](https://doi.org/10.1073/pnas.38.10.886)). **RESTRICTS THE CLASS:** on compact convex finite-dimensional strategy domains, let each feasible-set correspondence be continuous (upper **and lower** hemicontinuous) with nonempty compact convex values, and costs continuous and quasiconvex in own choice. The constrained argmin then has a closed graph and nonempty convex compact values; Kakutani on the product of best replies gives a feasible fixed point. Continuous risk *functions* alone do not ensure lower hemicontinuity of the cap slices, as the example shows.

**PROVED-IN-CLASS — existence is decidable, not assured.** For finite rational profile tables, write \(J_i(x),r_i(x)\) for their expectations under the product of the plan probabilities \(x_i\); these are polynomials with rational coefficients. Let \(F_i(s,x_{-i})\) say \(s\) lies in its simplex and \(r_i(s,x_{-i})\le\epsilon_i\), with all required own caps included. Ask whether
\[
 \exists x\quad \bigwedge_i\left[F_i(x_i,x_{-i})\ \land\
   \forall s_i\,\big(F_i(s_i,x_{-i})\ \Rightarrow\
    J_i(x)\le J_i(s_i,x_{-i})\big)\right].
\]
The universal quantifier ranges over **mixed** deviations: a cap can cut an edge between pure plans. **KNOWN** (Tarski, *A Decision Method for Elementary Algebra and Geometry*, rev. 1951, §2): the first-order theory of real closed fields decides this sentence, as in D's optimization encoding (`theory/final-form-2026-12-07/ITEM_02_design.md:44–47`). A yes instance has a real-algebraic witness, not necessarily a rational one. **RESTRICTS THE CLASS:** finite effective rational data, rational caps and semialgebraic legality; no fast solver, convergence of learning, or decision procedure for unrestricted lifetime risk follows.

**KNOWN-IN-REPO — Nash versus team.** On the same feasible profiles and coordination class write \(T^*=\min T\) for the stipulated team ledger. The additive gap at \(x\) is \(T(x)-T^*\); the cost price of anarchy is the *worst equilibrium* \(T(x)/T^*\) when the denominator is positive and the equilibrium set nonempty. In CT29/CT31's shared-driver inverse-rate class, with total stake \(W\) and maximum stake \(a\), the ordinary-price ratio is \(\tfrac12(\sqrt{a/W}+\sqrt{W/a})\le (N+1)/(2\sqrt N)\), attained at equal stakes. Charging in proportion to stakes implements the team optimum in that class: zero additive gap, ratio one (`measurement/CLAIM_MAP_v2.md:562,564,909`; `theory/swarm/SWARM_RULE.md:46–48`).

**RESTRICTS THE CLASS:** the alignment identity is \(\Delta_i J_i=s_i\Delta_i T\), \(s_i>0\), e.g. \(J_i=s_iT+h_i(x_{-i})\). Thus every team optimum is privately stable provided each allowed unilateral move remains team-feasible. The global weighted-potential minimum has zero potential-to-team gap only when, in addition, \(h_i=0\) and \(\sum_i s_i=1\) (CA1c, `theory/COADAPTATION.md:75–76`); with nonzero \(h_i(x_{-i})\) only the private-stability statement above holds; CT31 has the additional structure that its Nash totals minimize that potential. **COUNTEREXAMPLE** to extending zero *worst-Nash* gap to arbitrary finite menus: let both parties bear half of \(T=\left(\begin{smallmatrix}2&3\\3&1\end{smallmatrix}\right)\), all profiles safe. Top left is strict Nash (a unilateral move raises 2 to 3); bottom right costs only 1. Alignment is not permission to move jointly. It must cover the full cost and compatible constraints: unshared collateral or risk can undo alignment, and heterogeneous loss curves can require marginal-loss rather than stake shares (swarm clauses 3–4, `theory/swarm/SWARM_RULE.md:46–47`).

<a id="settling"></a>
## 4. Where play goes

**KNOWN-IN-REPO — two usable tests, for different update rules. RESTRICTS THE CLASS:**

- **CA1 (reversibility).** In the finite connected, asynchronous, one-party-at-a-time substitution chain, the forward/reverse rate ratio on an \(i\)-edge is \(\exp(-\beta_i\Delta_iJ_i)\). The model derives this from its fitness distribution, weak mutation, equal edge clocks within a party and no within-party frequency dependence. Detailed balance holds **iff** there is a \(\Psi\) with \(\Delta_i\Psi=\beta_i\Delta_iJ_i\) on every edge. Indeed the ratio is then that of \(\pi\propto e^{-\Psi}\); conversely detailed balance gives \(\Psi=-\log\pi\). This describes a **stationary distribution**, not absorption at a Nash profile; even its modes need not minimize team cost. Test the actual edge ratios, not just the presence of a shared resource (`theory/COADAPTATION.md:36–61`).
- **CA5 (stability without reversibility).** In the specified strongly monotone diffusion class the private-gradient field \(F=(\nabla_iJ_i)_i\) satisfies \((x-y)\cdot(F(x)-F(y))\ge m\|x-y\|^2\), \(m>0\). For the restoring drift \(-DF\), \(D\) a positive diagonal matrix of revision rates, the derivative of \(\|x-x^*\|^2_{D^{-1}}/2\) about a zero \(x^*\) is \(-(x-x^*)\cdot(F(x)-F(x^*))\). This is why unequal positive speeds need not destabilize the drift. CA5 controls distance in the noisy model; a private-regret bound also needs the cost curvature/smoothness hypotheses. It is not a last-iterate convergence theorem for arbitrary noisy, delayed or discrete updates (`theory/COADAPTATION.md:7–9,278–288,294–299`).

**COUNTEREXAMPLE — six boundaries already in the model.** Apply the named dynamics to the actual compiled costs, not just their Nash conditions (`theory/COADAPTATION.md:245–266`).

| Case | What it rules out |
|---|---|
| COAD-F1 | Matching pennies circulates. The stationary bits are uniform; mean regret **against the other realized bit** is \(1/2\) at every strength. This is not a profitable ex ante deviation against a fair mixed rival. |
| COAD-F2 | In the nonnegative three-party quadratic chase, coupling \(c>2\) and equal effective speeds give an outward spiral from the unique Nash point, not a closed orbit. |
| COAD-F3 | A world copying the design with gain \(g>1\) gives an unstable direction even though both costs are nonnegative; a formal but unconfined potential cannot normalize a stationary distribution. |
| COAD-F4 | A delayed negative feedback that is stable at small revision rate can become unstable as the rate increases. |
| COAD-F5 | The Bode sensitivity integral constrains the best attainable performance of the specified stabilizing loops. It does **not** by itself lower-bound excess above that constrained best. |
| COAD-F6 | With several basins and unequal strengths, the least-resistance exit can be from the **better** basin. In the strong-selection limit resistance trees, not just cost depths, decide which basin dominates. |

**COUNTEREXAMPLE — the clock alone can reverse the outcome.** Both parties want equal bits. From \(01\), simultaneous copying gives \(10\), then \(01\), forever; updating one party gives agreement in one step (`CORE.md:94`). CT32's zero-sum closed-orbit example is outside the nonnegative ledger class; its Shapley-type trajectory is a numerical check. Neither is needed for this finite counterexample. **OPEN:** CX2's classification of which self-interested couplings settle, race or cycle (`measurement/CLAIM_MAP_v2.md:565,576,908–910`).

**KNOWN — impossibility boundaries. RESTRICTS THE CLASS in each case:**

- [Hart & Mas-Colell, 2003](https://doi.org/10.1257/000282803322655581): in their deterministic continuous-time adjustment model, an *uncoupled* distribution gives each player's motion as a function of the current strategy profile and its own payoff function, not the other payoff functions. There is **no** such distribution satisfying their Nash-convergence requirements for all games in their domain: for any proposed universal distribution in that class there is a game where it fails. Not “every uncoupled distribution fails in every game,” and not a theorem about all stochastic learning or empirical frequencies.
- [Arora, Dekel & Tewari, 2012](https://arxiv.org/abs/1206.6400): against adaptive adversaries with unbounded lookback, no bandit algorithm guarantees sublinear **policy** regret in general, even compared to constant actions. The comparator must experience its *own* response history. For example, fix the bit the algorithm is at least half likely to choose first. Charge 0 at date one and 1 at every later date iff that first bit was chosen. The opposite constant bit incurs zero on its own path; the expected gap is at least \((H-1)/2\). Repricing later moves on the played history would charge every action alike and miss the loss. This is not an impossibility against a fixed oblivious loss sequence or the bounded-memory classes in that paper.

**PROVED-IN-CLASS — deadline corollary.** For any finite specified update rule, store the update state, whose clock fires and what it observes in D's finite path model. Unroll exactly \(H\) steps, accumulate actual charges and losses, propagate the ever-hit flag, then sum the leaf weights (`theory/final-form-2026-12-07/ITEM_02_design.md:25–29`; `CORE.md:82–86`). This scores the updater as one plan; deviating updaters must be rerun against the same contingent responses. No stationary distribution, mixing time or limit of play is needed. **RESTRICTS THE CLASS:** the update rule, timing, initial distribution and deadline must be specified; exact effective evaluation uses D's finite inputs.

<a id="limits"></a>
## 5. From two to many; limits and niches

**PROVED-IN-CLASS — any finite \(N\), separately.** For \(N\) parties the cost/risk table has one coordinate per party. In §1 fix the other \(N-1\) rules; in §2 group their legal profiles into columns; in §3 quantify one deviation at a time for each \(i=1,\ldots,N\); in §4 include every clock that fires before the deadline. These substitutions prove the finite transfer for each \(N\) under the respective hypotheses. **RESTRICTS THE CLASS:** each input is still effectively finite and the coalition's information structure is still specified. A product table can grow exponentially. Neither a uniform computational bound nor a uniform welfare guarantee follows: the CT31 worst-case ratio itself grows like \(\sqrt N/2\) (`measurement/CLAIM_MAP_v2.md:562,564`). CA1 also permits finitely many distinct parties, not arbitrary composition-dependent selection *within* one party (`theory/COADAPTATION.md:36–41`).

**KNOWN — one population approximation, not the general transfer.** [Hu & Lyu, *Mean-Field Games with Constraints*, arXiv:2510.11843](https://arxiv.org/abs/2510.11843) give a constrained mean-field equilibrium approximation of order \(1/\sqrt N\) in their finite Markov class. **RESTRICTS THE CLASS:** this cites their approximation in their model; it assigns no such rate to GTAO's arbitrary kernels, information menus or shared probability of ever hitting ruin. A mean-field solution requires both best response to a population distribution **and** consistency of that distribution with the responses. Countably many named rivals, one of whom may control the reserve, are not an anonymous continuum.

**OPEN — a shared-ruin finite-to-population certificate.** At a common deadline, bound both (i) the largest finite-player gain from a *legal cap-feasible* unilateral deviation and (ii) the error in the probability of a shared reserve's **first hit**. The comparison must preserve observation costs, private versus common noise, timing and implementable deviations, with safe approximations in both directions. Concentration of empirical averages alone does not control an indicator at its threshold: deterministic reserves \(1/N\) converge to 0, yet none hits \((-\infty,0]\) at the terminal date and the limit does. A threshold-margin estimate and risk slack or a safe fallback would need justification. D's compact **time-prefix** result is not a limit in the number of strategic parties (`theory/final-form-2026-12-07/ITEM_02_design.md:57–64`).

**KNOWN — a persistence test for supplied types.** In the stochastic population models of [Schreiber, Benaïm & Atchadé, *Persistence in fluctuating environments*, online 2010, J. Math. Biol. **62**, 655–683](https://doi.org/10.1007/s00285-010-0349-5), let \(\lambda_k(\mu)\) be type \(k\)'s mean per-capita log growth at a stationary boundary community \(\mu\). A sufficient coexistence test is **one** vector \(b_k>0\) such that \(\sum_k b_k\lambda_k(\mu)>0\) for **every** ergodic stationary boundary community, including fluctuating communities, not just fixed points. Apply their stochastic persistence theorem: starting with the types present, long-run occupancy of sufficiently small neighborhoods of extinction is arbitrarily small. **RESTRICTS THE CLASS:** their population/environment regularity and growth-integrability conditions, and their long-time notion of persistence. A positive final share at \(H\), a Nash strategy used with positive probability, or survival of one finite lineage until \(H\) is not this criterion.

**OPEN — from judgment to niches.** Derive or measure these rare-type log-growth margins from feasible, reachable policies against each resident community, with common hazards included. Neither a fixed scalar cost ranking (cyclic invasion witness, `theory/final-form-2026-12-07/ITEM_02_design.md:60`) nor D supplies that cost-to-growth link (`CORE.md:138–140`). Persistence of a given list of types would still not predict a niche count, create new types, or preclude eventual extinction in an absorbing finite population.

## 6. Finite comparison in exact rationals

**PROVED-IN-CLASS — worked instance. RESTRICTS THE CLASS:** two parties, one decision each, no observation of the other's draw, independent initial coins. Each can read (bit 1) or skip (bit 0). Either read supplies the answer to both; both suffer loss 1 if neither reads and 0 otherwise. Reader A pays \(1/2\), reader B pays \(3/4\); their loss stakes are \(1,3/2\). At the deadline a reader's reserve hits ruin with probability \(1/2\); a nonreader never hits. Each has an **ex ante** cap of \(1/3\), not a requirement on each drawn branch. Let \(p,q\) be the read probabilities; each lies in \([0,2/3]\). Shared loss is counted with each party's stake, and each actual read fee is posted once:
\[
 L=(1-p)(1-q),\qquad J_A=p/2+L,\qquad J_B=3q/4+3L/2,\qquad T=J_A+J_B .
\]

1. **Best replies.** A's own-cost slope is \(q-1/2\); B's is \(3(p-1/2)/2\). Each reads with probability \(2/3\) if the other's read probability is below \(1/2\), never if it is above, and can choose anything in \([0,2/3]\) at equality.
2. **Security.** For either player “rival skips” gives the worst cost at every own mix. The safe best reply to that column, read with probability \(2/3\), is safe against *every* column: own risk is exactly \(1/3\). Guaranteed costs are \(2/3\) for A and \(1\) for B. Allowing an adversary either pure hardware plan, even one that would fail its *own* cap, leaves these values unchanged.
3. **All equilibria and their gaps.** Intersect the two best replies. If either probability is strictly inside its interval, its owner must be indifferent, putting the other probability at \(1/2\), also interior. Otherwise check the four corners. This gives exactly the three profiles below; no grid search over mixed probabilities is involved.

   | \((p,q)\) | Team cost | Excess over same-menu team optimum |
   |---|---:|---:|
   | \((0,2/3)\) | \(4/3\) | \(2/9\) |
   | \((1/2,1/2)\) | \(5/4\) | \(5/36\) |
   | \((2/3,0)\) | \(7/6\) | \(1/18\) |

4. **Team optimum.** With the **same independent coins and caps**, \(T\) is affine in either probability at fixed other probability. Its corner costs in order \((0,0),(0,2/3),(2/3,0),(2/3,2/3)\) are \(5/2,4/3,7/6,10/9\). Every other point interpolates the corner costs, so the unique optimum is \((2/3,2/3)\). Worst-equilibrium gap \(2/9\); price of anarchy \((4/3)/(10/9)=6/5\). For comparison, a team **given a new common draw** can send A alone with probability \(2/3\), B alone otherwise, for cost \(7/12\). This is optimal on that larger menu: cellwise \(T(i,j)\ge3/4-i/4\), hence \(ET\ge3/4-(2/3)/4=7/12\). Using that denominator in the preceding ratio would conflate coordination technology with private incentives.
5. **Opponent-dependent cap.** The second game in §3 has feasible profiles but **no** equilibrium. The code checks the four corner values that determine the bilinear risk identity \(r_1-1/2=pq/2\), then computes the exact constrained best replies in its two exhaustive cases.

Reproduce from the directory containing this note: `python3 -B code/t_transfer.py` (Python standard library, `Fraction`; no solver, simulation or files written by the script). The final output lines certify the case split:

```text
cap game q=0: row BR=1, column BR there=1; impossible
cap game q>0: row BR=0, column BR there=0; impossible
cap-feasible equilibria: none
```

## Credits (known vs new)

GTAO (Chad Mitchell, CC0) supplies the own-path comparison and finite compiler (`CORE.md:5–13,25–31`), robust and private-coin programs (`theory/final-form-2026-12-07/ITEM_02_design.md:38–47`), and the named alignment, settling and failure classes above. Minimax, mixed Nash existence, generalized-equilibrium existence under regularity, real-closed-field decision, the two learning impossibilities, constrained mean-field approximation and stochastic persistence are credited to their sources where invoked. The finite transfer here is the identification of the legal rows, contingent columns, cap quantifiers and deviations that preserve those comparisons. The zero-value and price bounds are elementary consequences; the rational games are witnesses, not new general equilibrium or population theorems.

## What this adds to the consult (not corrections)

The consult already states symmetric zero value, asymmetric information, the uncoupled impossibility, policy regret and time-window scoring of cycles (`CONSULT.md:56–58`). The deltas here are:

- Own-path scoring (`CORE.md:9–13,73`) makes “hold the others fixed” mean holding their *rules*, not their logged moves; §1 gives the rival-rule reduction, which is not a numbered theorem on main.
- Equal minimax value needs equal **effective feasible sets and information at the draw**: a one-sided cap or an advance announcement breaks equality even on identical hardware.
- Alignment gives a zero gap at the CT31 optimum, but a finite-menu aligned game can have a strictly worse Nash point (§3 counterexample).
- With opponent-dependent caps, existence can fail even when every slice is nonempty, and once a cap cuts an edge pure deviations are the wrong quantifier; mixed deviations must be checked.
- A scored finite deadline does not show that play settles; the \(1/\sqrt N\) result and the boundary-community criterion answer different questions, and neither gives persistence from one finite-run occupancy or an endogenous niche count.

## Open

- **OPEN — settling and safe response:** classify additional coupled update rules (CX2), with time-to-small feasible deviation gains before the world changes. For unknown reactive opponents, guarantees need an identifiable, affordable and safe way to distinguish their responses; §1 assumes those distributions supplied.
- **OPEN — population transfer:** certify finite-player legal deviations **and** shared first-hit risk from a consistent population policy, with explicit error and cap feasibility. No universal \(N\to\infty\) conclusion here.
- **OPEN — niches:** connect priced, reachable policies to boundary invasion margins under shared risk, and explain which types can arise. Persistence of a supplied community and creation of that community are separate claims.

## Added 10 December 2026

<a id="deadline-membership"></a>
**PROVED-IN-CLASS — open membership by a deadline (10 Dec 2026).** *The team optimum does not decide it.* Two members each strictly prefer to be in iff the other is in (both in costs 0, both out 1, a mismatch 2; the credibility band of `theory/swarm-2026-11-27/COUPLINGS.md:39–49`). From one in and one out, a strict reply by the member who is out gives both in; a strict reply by the member who is in gives both out; both states are absorbing. Same costs, same start, same information: the clock alone decides, and at a fair first clock each outcome has probability \(1/2\). So which membership is cheapest, which is stable and which is reached by \(H\) are three different questions. *Given the process, it is computed.* For finitely many roles and dates, put absentees, proposals, votes, acceptance, records, clocks, delay and reserve in the state, supply the start distribution and the actual update kernels, and propagate \(p_{t+1}(s')=\sum_s p_t(s)P_t(s,s')\). Occupancy at \(H\) sums \(p_H\) over the target set; "reached by \(H\), even if it later breaks up" needs a latched first-entry bit, and ruin a separate first-hit bit. A deviating member changes the induced kernels; holding the others' *rules* fixed is not holding their actions fixed. Example: one role, entry chance \(a\) when empty, exit chance \(b\) when filled, start empty. Occupancy at \(H\) is \(a[1-(1-a-b)^H]/(a+b)\) and the chance it was ever filled is \(1-(1-a)^H\); at \(a=1/3\), \(b=1/6\), \(H=8\) these are \(85/128\) and \(6305/6561\). *A stable grouping can be implemented by a protocol.* Post the payments of a supportable partition (`theory/swarm-2026-11-27/MERGE.md` M6) as a unanimous, revocable contract: signatures are free and can be withdrawn, everyone pays singleton payments until all have signed, and no competing offer is on the menu. Signing at the first opportunity and never revoking is a best reply after every history, because each payment is at most the member's singleton payment (members indifferent at equality are assumed to sign). With independent signing opportunities of chance \(a_i\) per tick and no outside departures, the contract is active by \(H\) with probability exactly \(\prod_i[1-(1-a_i)^H]\). Without the offer, the protocol and that tie-break, an all-refuse profile can also be an equilibrium. *Check:* `code/m_deadline.py` (exact rationals; the occupancy and contract formulas against path enumeration). *Not covered:* an unspecified open swarm, where entry, outside options, consent, update rules and clocks are not given; nothing here supplies a world-independent arrival process.
