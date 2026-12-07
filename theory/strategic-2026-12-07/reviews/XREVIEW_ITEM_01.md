# XREVIEW — ITEM_01 transfer (many parties, one comparison)

Status: complete

Outcome: **PASS WITH FIXES**

Referee scope: game theory (generalized Nash, potential games, learning in games, price of anarchy, mean-field games, evolutionary game theory), decision theory, information theory, convex analysis, stochastic thermodynamics, Lean 4.

Source: `TARGET/ITEM.md`. Code: `TARGET/code/t_transfer.py`. Lean directory `TARGET/lean/` is empty; `TARGET/lean_work_link/GTAO/Strategic/` is empty. No formalization was claimed. Repo is read-only main `44b4885`.

Independent arithmetic: `xreview_code/check_claims.py` (exact `Fraction`, all checks passed). Cited command, run from `TARGET/`:

`python3 -B code/t_transfer.py` (exit 0). Stdout matches the note, including the three lines the note prints as the certificate and the earlier security, equilibrium, team, price-of-anarchy, and shared-draw figures. No mismatch.

No occurrence of Friston or Beer in `TARGET/ITEM.md` or `TARGET/code/t_transfer.py`.

| ID | Lines | Rating |
|---|---|---|
| C1 | 18 | CORRECT |
| C2 | 18 | CORRECT |
| C3 | 18 | CORRECT |
| C4 | 20–26 | CORRECT |
| C5 | 28 | CORRECT |
| C6 | 32–38 | CORRECT |
| C7 | 40 | CORRECT |
| C8 | 42 | CORRECT BUT KNOWN |
| C9 | 44 | CORRECT |
| C10 | 46 | CORRECT |
| C11 | 48 | CORRECT |
| C12 | 52 | CORRECT BUT KNOWN |
| C13 | 56–60 | CORRECT |
| C14 | 62 | CORRECT BUT KNOWN |
| C15 | 64–70 | CORRECT |
| C16 | 72 | CORRECT BUT KNOWN |
| C17 | 74 | OVERCLAIMED |
| C18 | 74 | CORRECT |
| C19 | 81 | CORRECT BUT KNOWN |
| C20 | 82 | CORRECT BUT KNOWN |
| C21 | 84–94 | CORRECT BUT KNOWN |
| C22 | 96 | CORRECT BUT KNOWN |
| C23 | 96 | CORRECT |
| C24 | 99 | CORRECT BUT KNOWN |
| C25 | 100 | CORRECT BUT KNOWN |
| C26 | 102 | CORRECT BUT KNOWN |
| C27 | 107 | CORRECT |
| C28 | 109 | CORRECT BUT KNOWN |
| C29 | 111 | CORRECT |
| C30 | 113 | CORRECT BUT KNOWN |
| C31 | 115 | CORRECT |
| C32 | 119–143 | CORRECT |
| C33 | 145–147 | CORRECT |
| C34 | 149–154 | OVERCLAIMED |
| C35 | hygiene | CORRECT (no Lean delivered; none claimed) |

## Claims

### C1–C4. Best reply reduces to D (lines 18–26). CORRECT

Restated: for one focal party and finitely many rivals, once every rival’s full contingent rule is part of the world kernel, D returns a least-cost feasible reply or certifies infeasibility. The comparison identity is general wherever the induced distributions and expectations exist; a minimizer and an algorithm need D’s finite class.

Checked against `repo/CORE.md:5–13,25–31` and `repo/theory/final-form-2026-12-07/ITEM_02_design.md:14–47,51–64`. D scores \(J=c+wd\) and ever-ruin risk on the paths a legal plan induces, by multiplying the initial distribution by the controlled kernels. Putting rival records, internal states, draws, and updates into that world, keeping the original move/reveal order, and giving each party only its own reports, produces the same marginal leaf distribution for actions, reports, charges, loss, and the sticky first-hit flag. Induction on prefix length is the right argument: same mass times the same next kernel, then sum out hidden states. The focal menu matches in both directions only if installation fees, information ties, and coin access are copied and not enlarged; the note states that requirement and then invokes D’s row enumeration, shared draw, or product-of-private-coins program in the original coordination class (`ITEM_02_design.md:24–25,44–45`). That identification is not a numbered theorem on main. I found no counterexample to it inside the stated class.

C2’s **FULLY GENERAL** label is accurate for the identity and is explicitly not an existence or algorithm claim. C3’s restrictions match D: finite horizon and grammar, exactly comparable (rational) data for the algorithm, a specified chance distribution, one scalar stake, and a cap. D’s own open-menu, non-attainment, infinite-horizon, and non-measurable counterexamples (`ITEM_02_design.md:55–58`) are why the identity alone need not yield a minimizer.

### C5. Replaying the observed move (line 28). CORRECT

Rival copies the bit it sees. Action 0 costs \(1/4\); action 1 is free; loss equals the rival’s bit; stake 1; ruin is the event the rival plays 1; cap \(1/2\). The logged run is \((0,0)\).

Freezing the logged move makes action 1 look free and safe. Freezing the rule makes action 1 cost 1 with certain ruin, and action 0 cost \(1/4\) with risk 0. A hidden mix with \(P(a=1)=p\) has cost \(1/4+3p/4\) and risk \(p\), minimized uniquely at \(p=0\) on the safe interval \(p\le 1/2\). Confirmed in `xreview_code/check_claims.py`. A two-point witness is enough. The **RESTRICTS THE CLASS** label is right.

### C6–C7. Security is robust D (lines 32–40). CORRECT

Restated: rows are focal plans; columns are whole legal opposing policies, including reactions after deviations. \(X=\{x:x^\top R_t\le\epsilon_t\ \forall t\}\) and \(V=\min_{x\in X}\max_t x^\top A_t\).

This is program (2) of D with \(b_t=0\) (`ITEM_02_design.md:38–42`): every column has its own cap, including columns that are not worst for cost. With a common cap, feasibility and the cost upper bound pass to mixtures of columns by averaging, and the worst column may be taken pure. Regret, subtracting a baseline \(b_t\), is the other objective in (2). A larger information menu for the coalition can only raise \(V\), so it is an upper bound for the original menu, not the value. Private coins are the product program (`ITEM_02_design.md:44`), whose joint image is not the convex hull, so minimax on the hull is a different game.

Hidden fair bit versus match-cost: every blind column matches with probability \(1/2\). A copier who sees the announced bit matches with probability 1. Both figures are right, and risk must be rechecked on the contingent columns.

### C8. von Neumann minimax (line 42). CORRECT BUT KNOWN

DOI `10.1007/BF01448847` is *Zur Theorie der Gesellschaftsspiele*, Math. Ann. 100 (1928) 295–320. Finite two-person zero-sum minimax is that theorem. \(X\) is a polytope. Lotteries on its vertices are exactly \(X\), and the finite matrix game on those vertices has the same bilinear value. The minimum stays over the robust slice, not over \(\{x:x^\top Ry\le\epsilon\}\). Each party’s cost is its own security problem. The note’s restrictions (nonempty compact lottery polytopes, two opposing objectives) match the hypotheses used.

### C9–C10. No supremacy on symmetric terms (lines 44–46). CORRECT

If \(A=-A^\top\) and both sides have the same nonempty implementable mixed set \(S\) on which minimax holds, then \(x^\top Ax=0\), hence \(\min_x\max_y x^\top Ay\ge 0\) by playing \(y=x\), and \(\max_y\min_x\le 0\) the other way. Minimax forces both to 0. Confirmed on a skew matrix: a non-uniform \(x\) still gives \(x^\top Ax=0\). A one-sided cap does not give \(S\times S\). Individual realizations of a zero value need not be ties. Two nonnegative gross ledgers need not be negatives of each other.

A strictly negative security value, inside this zero-sum comparison, is exactly existence of a feasible \(x\) with \(\sup_y x^\top Ay<0\). That requires the effective game to leave the role-exchange symmetry. No single physical asymmetry is necessary, and an unused signal or a slack cap need not move the value. Not previously a numbered result on main; the credits correctly call it elementary. The consult already states the symmetric zero-value fact (`TARGET/CONSULT.md:56`); the one-sided-cap and announcement qualifications are the sharper part and they are right.

### C11. Price envelope (line 48). CORRECT

If \(0\le\delta(u,t)\le D_c<\infty\) and the feasible and opposing menus stay fixed, then \(A-D_c\le A'\le A\). Expectation, worst case, and infimum preserve both sides, so \(V-D_c\le V'\le V\). An edge \(E=-V\) therefore improves by at most \(D_c\). For signed shifts bounded by \(D_c\), \(|V'-V|\le D_c\). A uniform shift of \(1/5\) on the fair-bit security problem moves the value from \(1/2\) to \(3/10\). If the price change also moves risk, hardware, or what rivals observe, \(X\) or the column set moves and the fixed-menu bound does not apply. **FULLY GENERAL** is accurate for this comparison and is not an algorithm claim.

### C12. Finite mixed Nash (line 52). CORRECT BUT KNOWN

DOI `10.1073/pnas.36.1.48` is Nash, *Equilibrium Points in N-Person Games*, PNAS 36 (1950) 48–49. Finite nonempty menus and finite expected costs are the right class. On a simplex, own cost is linear, so pure deviations decide. An own-plan cap imposed before mixing is a smaller finite game, if the surviving menu is nonempty. An ex ante own cap cuts a polytope; its vertices are a finite game whose mixtures map back. Those two feasible sets differ (risks 0 and 1, cap \(1/2\): only the safe pure plan survives the first convention; mixtures up to \(1/2\) survive the second). Existence is silent on reachability, uniqueness, coalitions, and team optimality. Opponent-dependent caps are outside this theorem. All of that is right, and it is Nash’s theorem plus the standard vertex reduction.

### C13. Opponent-dependent caps can erase mixed equilibrium (lines 56–60). CORRECT

\(r_1=1/2+pq/2\) and \(r_2=(1-p)q\), caps \(1/2\). Row cost \(1-p\); column cost \(p(1-q)+(1-p)q\). Row’s feasible set is \([0,1]\) at \(q=0\) and \(\{0\}\) for \(q>0\), so the constraint map is not lower hemicontinuous at \(q=0\), while every own slice is nonempty and \((0,0)\) is jointly feasible. If \(q=0\), row’s only best reply is \(p=1\), and column’s only best reply there is \(q=1\). If \(q>0\), row must play \(p=0\), and column’s only best reply there is \(q=0\). No mixed pair survives. The code’s four-corner check of \(r_1-1/2=pq/2\) extends to the square because both sides are bilinear. A veto by the other player would be a different game. **RESTRICTS THE CLASS** to this two-by-two witness is right.

### C14. Debreu 1952 (line 62). CORRECT BUT KNOWN

DOI `10.1073/pnas.38.10.886` and the title *A Social Equilibrium Existence Theorem* are right (PNAS 38 (1952) 886–893). On compact convex Euclidean strategy sets, a continuous (upper and lower hemicontinuous) feasible-set map with nonempty compact convex values, and continuous own-quasiconvex costs, the constrained argmin is upper hemicontinuous with nonempty convex compact values, and Kakutani supplies a fixed point. That is the convex case of Debreu’s social-equilibrium theorem; Debreu’s 1952 argument is stated for contractible sets, and Kakutani covers the convex case the note actually uses. Continuous risk functions do not give lower hemicontinuity of sublevel sets. C13 is a counterexample to dropping that hypothesis. The repair is correctly marked known, and correctly not claimed to be necessary.

### C15. Equilibrium existence is a real-closed-field sentence (lines 64–70). CORRECT

The displayed sentence is a generalized Nash equilibrium: joint feasibility of \(x\), and no feasible own deviation, mixed or pure, with a lower polynomial cost. Caps that cut edges make vertices of the slice that are mixed in the original menu, so a quantifier over the original pure list is the wrong sentence. Rational multilinear expectations put the sentence in the first-order theory of the reals. Tarski, *A Decision Method for Elementary Algebra and Geometry*, revised 1951, §2, is the decision method (RAND R-109 contents: Section 2, “Decision method for elementary algebra”). The same citation is already D’s footnote (`ITEM_02_design.md:47`). A yes-instance has a real-algebraic witness; three-player rational games need not have a rational equilibrium. No complexity claim is made. Unrestricted lifetime risk is excluded, matching D’s halting counterexample (`ITEM_02_design.md:64`).

### C16. Nash versus team in the shared-driver class (line 72). CORRECT BUT KNOWN

`repo/measurement/CLAIM_MAP_v2.md:562` (CT29) and `:564` (CT31) state
\[
\tfrac12\big(\sqrt{a/W}+\sqrt{W/a}\big)\le (N+1)/(2\sqrt N),
\]
with equality at equal stakes. `THEORY.md:486–491` derives it: Nash total \(\tfrac12\sqrt{2cq}(\sqrt a+W/\sqrt a)\), team optimum \(\sqrt{2cqW}\), ratio as above; \(x=W/a\in[1,N]\) and the ratio increases in \(x\). Stake-proportional charges give Nash equal to the team optimum (`CLAIM_MAP_v2.md:909`, `THEORY.md:491`, `theory/swarm/SWARM_RULE.md:47`). The worst-equilibrium ratio \(T(x)/T^*\) for \(T^*>0\) is the right cost price of anarchy. The note does not confuse this with CT29’s different quantity \((\sqrt N+1)/(2\sqrt N)\), the share of the pooling gain. Nothing here is claimed as new.

### C17. Alignment identity and zero gap (line 74). OVERCLAIMED

\(\Delta_i J_i=s_i\Delta_i T\) with \(s_i>0\), for instance \(J_i=s_i T+h_i(x_{-i})\), does make every team optimum privately stable when every privately allowed unilateral move is team-feasible. That sentence is right.

The next sentence is not. “The global weighted-potential minimum has zero potential-to-team gap” is CA1c only when \(h_i=0\) and \(\sum_i s_i=1\) (`theory/COADAPTATION.md:75–76`). The same citation range, lines 63–79, also contains CA1b’s absolute gap \(J_T(x^\Psi)-\min J_T\), which need not vanish. A state-dependent \(h_i\) keeps the weighted-potential property and private stability of team optima, and can make the global potential minimizer miss the minimum of \(\sum_i J_i\). The note writes the identity with \(h_i\) and then asserts zero gap.

### C18. Worst-Nash gap under alignment (line 74). CORRECT

Both parties pay half of
\[
T=\begin{pmatrix}2&3\\3&1\end{pmatrix},
\]
every profile safe. Top left is strict Nash (a unilateral move raises 2 to 3) and bottom right is strict Nash at team cost 1. Worst-equilibrium excess is 1. Alignment does not authorize the joint move from the bad Nash to the good one. Unshared collateral or an unpriced ruin cap can undo stake alignment (`SWARM_RULE.md:46`, and the calculation at lines 73–81). Heterogeneous loss curves use the marginal-loss share, not the stake share (`SWARM_RULE.md:47`, class HC). Both restrictions match the repo.

### C19. CA1 (line 81). CORRECT BUT KNOWN

`theory/COADAPTATION.md:36–57`. Under the fitness distribution, no within-party frequency dependence, one-party-at-a-time weak mutation, and equal clocks on a party’s edges, the forward/reverse rate ratio on an \(i\)-edge is \(\exp(-\beta_i\Delta_i J_i)\). On a finite connected chain, detailed balance holds if and only if \(\Delta_i\Psi=\beta_i\Delta_i J_i\); then \(\pi\propto e^{-\Psi}\), and a positive stationary \(\pi\) gives \(\Psi=-\log\pi\). This is a stationary distribution of an irreducible chain, not absorption at a Nash profile. The mode minimizes \(\Psi\), not necessarily team cost (`COADAPTATION.md:7–9,67–71`). Unequal \(\beta_i s_i\) break reversibility even for a shared team cost (CA1a, lines 57–61), so the edge ratios have to be tested. The note does not drop a hypothesis.

### C20. CA5 (line 82). CORRECT BUT KNOWN

The theorem is `COADAPTATION.md:118–139`, not the credit table at lines 278–288. There \(F=(\beta_i\nabla_i J_i)_i\) is \(m\)-strongly monotone and locally Lipschitz, and the diffusion is \(dx=-VF\,dt+\sqrt{2V}\,dW\). The note’s \(F=(\nabla_i J_i)\) with revision rates inside the diagonal \(D\) is the same cancellation: the derivative of \(\|x-x^*\|^2_{D^{-1}}/2\) along the drift \(-DF\) equals \(-(x-x^*)\cdot(F(x)-F(x^*))\) at a zero of \(F\). Positive unequal speeds therefore do not destabilize that drift. The generator of the noisy model adds the trace \(d\) (`COADAPTATION.md:139`); the note separates that case by saying CA5 controls distance in the noisy model. The regret bound needs strong convexity and Lipschitz gradients (`COADAPTATION.md:134–136`). It is not a last-iterate theorem for delayed or arbitrary discrete updates (`COADAPTATION.md:297`). The paraphrase matches the theorem. The line pointer should be 118–139.

### C21. F1–F6 (lines 84–94). CORRECT BUT KNOWN

Checked one by one against `COADAPTATION.md:249–262` and `CLAIM_MAP_v2.md:914`.

- F1. Matching pennies, costs in \(\{0,1\}\), uniform stationary distribution at every \(\beta\), conditional regret \(1/2\). The added sentence is right: the stationary pair is independent and fair, so no fixed plan beats \(1/2\) against the marginal. That is not the conditional regret.
- F2. \(J_i=\tfrac12(x_i+c x_{i+1})^2\), equal \(v_i\beta_i\), unstable focus for \(c>2\), outward spiral in the linear model, not a periodic orbit. “Equal effective speeds” means those products.
- F3. Copy gain \(g>1\): both costs nonnegative, \(\det(VK)\propto 1-g<0\), and \(e^{-\Psi}\) is not integrable.
- F4. Delayed negative feedback, stable for small \(k\tau\), unstable past the Hayes threshold.
- F5. The Bode integral is a floor inside the best stabilizing cost, not a lower bound on excess above that best.
- F6. Stochastic potential of resistance trees, not basin depth alone; the worked matrix selects the worse basin for unequal strengths.

Applying these vector fields to compiled costs, rather than to the Nash point alone, is what the counterexamples require. No misstatement.

### C22–C23. Clock, and CX2 open (line 96). CORRECT BUT KNOWN / CORRECT

`CORE.md:94`: from disagreement, simultaneous copying of the other bit alternates forever; one-party updates agree in one step. Both parties want equal bits, so from \(01\) the simultaneous image is \(10\). CT32’s orbit has costs unbounded below (`CLAIM_MAP_v2.md:565`, `THEORY.md:493`); the Shapley-type path is numerical only. Neither is used as a proof here. CX2 remains open (`CLAIM_MAP_v2.md:576,908`). The open label is accurate.

### C24. Hart and Mas-Colell 2003 (line 99). CORRECT BUT KNOWN

DOI `10.1257/000282803322655581`, AER 93 (2003) 1830–1836. Uncoupled means \(\dot x_i=F_i(x;u_i)\), depending on \(i\)’s payoff function and the current profile, not on the others’ payoff functions. Theorem 1: on a family that contains a neighborhood of their game \(G_0\) (every nearby game has a unique Nash equilibrium), no \(C^1\) uncoupled dynamic with a hyperbolic asymptotically stable Jacobian at the rest point is Nash-convergent for the whole family. The note’s quantifiers match: for any candidate universal distribution in that class there is a game where it fails; not every uncoupled distribution fails in every game; not a theorem about stochastic learning or empirical frequencies (those are later, different results). “Their Nash-convergence requirements” is doing real work and is not an overstatement.

### C25. Arora, Dekel, and Tewari 2012 (line 100). CORRECT BUT KNOWN

arXiv `1206.6400`, ICML 2012. Theorem 1: for any player there is an adaptive adversary such that policy regret against the best constant action is \(\Omega(T)\). Their construction sets loss 0 at date 1 and, afterwards, loss 1 on every action if and only if the first action was a fixed \(y\) with \(P(X_1=y)=p\). The constant action other than \(y\) scores 0 on its own history. On a binary alphabet the more likely first bit has \(p\ge 1/2\), so the expected gap is at least \((H-1)/2\). The paper writes \(pT\); the exact path sum is \(p(H-1)\). The note has the exact figure. Standard regret on the played history is zero because every current action is charged alike. The note correctly excludes oblivious sequences and the paper’s bounded-memory positive results.

### C26. Deadline corollary (line 102). CORRECT BUT KNOWN

`CORE.md:82–86` already puts regime, world, reserve, and the ever-ruin flag on a finite path and says D applies at a specified deadline. Unrolling a finite specified update for \(H\) steps is that construction. Deviating updaters have to be resimulated against the same contingent rules; that is C4, not a stationary-cost claim. The restrictions (specified rule, timing, initial distribution, deadline, finite inputs) match. The label in the note is proved-in-class; the scoring claim is already on main.

### C27. Each finite \(N\) (line 107). CORRECT

Sections 1–4 never fix \(N=2\). Substituting \(N\) parties, coalition columns, one deviation at a time, and every clock that fires by \(H\) is the finite transfer, under the same finiteness and information hypotheses. No uniform runtime follows from a finite product table. No uniform welfare bound follows: CT31’s ratio is \((N+1)/(2\sqrt N)=\sqrt N/2+1/(2\sqrt N)\), which grows like \(\sqrt N/2\) (`CLAIM_MAP_v2.md:564`). CA1 allows finitely many parties and excludes within-party frequency dependence (`COADAPTATION.md:36–41`). The **RESTRICTS THE CLASS** label is accurate, not modest past the facts.

### C28. Hu and Lyu (line 109). CORRECT BUT KNOWN

Anran Hu and Zijiu Lyu, *Mean-Field Games with Constraints*, arXiv `2510.11843` (submitted 2025-10-13). Theorem 5.1: under their Assumptions 4 and 5, for homogeneous players and agent-population-level constraints in a finite-horizon finite-state Markov game, \(N\) copies of a constrained mean-field equilibrium are an \((\epsilon_1,\epsilon_2)\)-Nash equilibrium once \((1/(2\sqrt N)+2/N)\tilde C\le\epsilon\). That is an \(O(1/\sqrt N)\) approximate-equilibrium guarantee for that replicated policy, in their class. It is not a two-sided Hausdorff rate between equilibrium sets, and it is not a shared first-hit rate. The note says exactly that it assigns no such rate to arbitrary kernels, information menus, or a shared ever-ruin probability. The citation and the restriction are accurate.

### C29. Shared-ruin population certificate left open (line 111). CORRECT

The note does not claim the bound. The obstruction is real: terminal reserves \(1/N\) converge to 0, the indicator of \((-\infty,0]\) is 0 for every finite \(N\) and 1 at the limit. Concentration of means does not control a threshold indicator. D’s countable-prefix attainment (`ITEM_02_design.md:62`, Step 08) is a limit in time for a fixed policy space, not a limit in the number of strategic parties. Countably many named rivals are not an anonymous continuum. The open label matches the consult and the absence of such a theorem on main.

### C30. Schreiber, Benaïm, and Atchadé (line 113). CORRECT BUT KNOWN

*Persistence in fluctuating environments*, J. Math. Biol. 62 (2011) 655–683, published online 8 June 2010, DOI `10.1007/s00285-010-0349-5`. The note’s “online 2010” plus volume 62 is accurate. Theorem 1: either \(\max_i\lambda_i(\mu)>0\) for every invariant probability on the extinction boundary, or equivalently some \(p\) in the probability simplex satisfies \(\sum_i p_i\lambda_i(\mu)>0\) for every ergodic boundary measure. Then, from a fully positive start, for every \(\epsilon>0\) there is a neighborhood \(S_\eta\) of the boundary whose long-run occupation is at most \(\epsilon\) almost surely. “One vector \(b_k>0\)” is slightly stronger than \(p\in\Delta\) (zeros are allowed) and is still sufficient: normalize. Fluctuating ergodic communities are included; fixed points are not the whole test. A positive share at a finite deadline, a Nash plan used with positive probability, or survival of one lineage until \(H\) is not this statement. The restrictions to their regularity, growth integrability, and long-run occupation are right.

### C31. Niches left open (line 115). CORRECT

`ITEM_02_design.md:60` is the rock-paper-scissors invasion cycle: no fixed scalar ranks strict invasions. `CORE.md:138–140` says faithful copying ranks present types by mean log offspring only after a cost-to-fitness map, and cannot introduce an absent type. Neither D nor that scalar supplies boundary log-growth margins. Persistence of a supplied list does not produce a niche count or block absorption in a finite population. The open label is accurate.

### C32. Rational worked instance (lines 119–143). CORRECT

Independent recalculation and `t_transfer.py` agree.

Risk of reading with probability \(p\) is \(p/2\), so the ex ante cap \(1/3\) is the interval \([0,2/3]\), independent of the other party.
\[
J_A=p/2+(1-p)(1-q),\qquad J_B=3q/4+(3/2)(1-p)(1-q).
\]
Slopes \(q-1/2\) and \(3(p-1/2)/2\). Best replies are as stated, including the whole interval at equality \(1/2\).

Both costs fall as the rival’s read probability rises, so “rival skips” is worst. The safe best replies \(2/3\) have risk exactly \(1/3\) against every column. Guaranteed costs \(2/3\) and \(1\). The cap-violating pure read is cheaper for the victim, so enlarging the adversary’s menu to it does not change the values.

Equilibria: an interior coordinate forces indifference, hence the other coordinate equals \(1/2\), hence both equal \(1/2\). The only corner solutions are \((0,2/3)\) and \((2/3,0)\). Team costs \(4/3\), \(5/4\), \(7/6\). Excesses over \(10/9\) are \(2/9\), \(5/36\), \(1/18\).

On \([0,2/3]^2\) the coefficient of \(p\) in \(T\) is \((5q-4)/2\le -1/3<0\), and \(T(2/3,q)=7/6-q/12\) is strictly decreasing, so the unique minimum is \((2/3,2/3)\) at \(10/9\). Bilinear interpolation puts every value between corner values, which is the note’s “interpolates.” Worst-equilibrium ratio \((4/3)/(10/9)=6/5\). The team optimum is not among the equilibria.

Cellwise \(T(i,j)\ge 3/4-i/4\), with equality on \((1,0)\) and \((0,1)\). Hence \(ET\ge 3/4-E[i]/4\). The cap \(E[i]\le 2/3\) gives \(ET\ge 7/12\), achieved by reading A alone with probability \(2/3\) and B alone otherwise (B’s risk \(1/6\le 1/3\)). Using \(7/12\) in the ratio \(6/5\) would change the menu. The code checks the corner identity and the two exhaustive cap cases; it does not grid-search the simplex. Output lines match the note exactly.

### C33. Credits (lines 145–147). CORRECT

Own-path comparison and the finite compiler are `CORE.md:5–13,25–31` and `ITEM_02_design.md`. Robust and private-coin programs are `ITEM_02_design.md:38–47`. CA1, CA5, F1–F6, CT29/CT31/CT32, and the swarm alignment and collateral clauses are on main at the lines cited above and are not presented as new. Minimax, Nash, Debreu, Tarski, Hart–Mas-Colell, Arora–Dekel–Tewari, Hu–Lyu, and Schreiber–Benaïm–Atchadé are credited. The transfer that is not already a numbered result is the matching of legal rows, contingent columns, per-column caps, and unilateral deviations to those theorems. The rational games are witnesses. U3 and the NEST rows are not claimed.

### C34. “Where the consult or Ace’s framing is wrong” (lines 149–154). OVERCLAIMED

The mathematical additions are right: a one-sided cap or an announced draw can make the value nonzero on identical hardware; alignment does not rule out the worst Nash; opponent-dependent caps can destroy existence even when every slice is nonempty (C13); a cap means the decision sentence quantifies over mixed deviations; a finite-horizon score is not settling; \(1/\sqrt N\) and the boundary-community test answer different questions.

Several of those sentences are already the consult’s, so they are not corrections of it.

- `TARGET/CONSULT.md:38` already says to hold contingent rules fixed, not realized moves, and to keep hidden states hidden.
- `CONSULT.md:40` already says a coalition guarantee is not a forecast, and that opponent-dependent risk constraints are outside Nash 1950.
- `CONSULT.md:44` already separates a finite update, evaluated through its deadline, from settling, and separates named rivals from an anonymous continuum and from the prefix limit.
- `CONSULT.md:56–58` already gives symmetric zero value, asymmetric information, the uncoupled impossibility, policy regret, and cycles scored on a time window.

The heading overstates disagreement with the consult. The real deltas are the one-sided cap, the announcement example, the aligned game with two Nash points, the nonempty-slice nonexistence witness, and the warning that pure deviations are the wrong quantifier once a cap cuts an edge.

### C35. Hygiene. CORRECT as far as the note goes

No Friston, no Beer. Known citations checked above are the right authors, years, and theorems, with the two precisions already noted (Schreiber’s \(p\) may have a zero coordinate; CA5’s field is \(\beta\)-scaled and lives at `COADAPTATION.md:118–139`). `TARGET/lean/` contains no `.lean` files, so there is no `sorry` count and no axiom audit. The note does not claim a machine-checked proof.

## Required fixes

1. Line 74. State the zero potential-to-team gap only when \(h_i=0\) and \(\sum_i s_i=1\), as in CA1c (`theory/COADAPTATION.md:75–76`). Keep the private-stability sentence for \(\Delta_i J_i=s_i\Delta_i T\), including nonzero \(h_i(x_{-i})\).
2. Lines 149–154. Do not describe `CONSULT.md:38,40,44,56–58` as errors. Keep the deltas that the consult does not already state: one-sided caps and announcement; a positive worst-Nash gap under alignment; existence failure with every slice nonempty; mixed deviations once a cap cuts an edge.

## Not required

The best-reply embedding, the security program, the symmetric value, the price envelope, both counterexamples, the rational game, and the open/non-transfer sentences check out. Known theorems are attributed to the repo or to the papers that prove them. No Lean file was part of the claim.
