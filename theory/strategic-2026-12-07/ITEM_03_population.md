# When a population calculation certifies a finite swarm

## In plain words
1. **KNOWN · existing.** A population policy must be a best feasible reply **and** reproduce the population it answers (§1).
2. **KNOWN · existing.** Hu and Lyu bound two finite-game errors; their original-cap result does not promise an exactly safe profile.
3. **PROVED-IN-CLASS · new in-class.** With equally small players, stable paid reports and repairable caps, the largest saving from a legal deviation is at most a constant over the square root of the population size (§2).
4. **PROVED-IN-CLASS · corollary.** Moving a deviation between games can cost money: if it just misses a cap, a legal lottery with a safely feasible fallback can repair it.
5. **PROVED · corollary.** Shared ruin asks whether the reserve **ever** hits. The error is bounded by the chance of a near miss in the limit plus the chance of a large path error (§3).
6. **COUNTEREXAMPLE · refuted.** At the threshold the hit probabilities can differ by one half forever, even with independent fair bits.
7. **COUNTEREXAMPLE · refuted.** One participant with a fixed fraction of the weight can invalidate the answer even far from the threshold.
8. **KNOWN · existing.** Persistence tests growth of rare types against resident communities over time, not which types appear at a deadline (§1).
9. **COUNTEREXAMPLE · refuted.** A type can be present at every finite deadline and still die out; a persistently coexisting type need not have an appreciable deadline share (§4).
10. **OPEN · open.** Pricing reachable policies can inform growth margins once reproduction is specified. It does not generate types or count niches.

Scope key: **FULLY GENERAL** means an implication requiring only its stated objects to be well-defined; **RESTRICTS THE CLASS** means an additional modeling hypothesis. The numbered results below give the scope of each summary line. “New in-class” identifies the certificate assembled here, not a priority claim for a concentration inequality.

<a id="match"></a>
## 1. Match the known results
**M1 — KNOWN · existing · RESTRICTS THE CLASS.** [Hu & Lyu, *Mean-Field Games with Constraints*, arXiv:2510.11843v1, Def. 1, Thms. 3.1 and 5.1](https://arxiv.org/html/2510.11843v1#S5). Finite dates, states and actions; homogeneous players, independent starts of distribution \(\mu_0\); randomized time-dependent policies of **own observed state**. At date \(t\), kernel \(p_t\), reward \(r_t\) and vector cost \(c_t\) depend on own state/action and the joint **state–action** distribution \(L_t\). In the finite game this is the equal-weight empirical distribution including oneself; local draws follow the specified kernels, not a shared unmodeled shock. The representative maximizes total expected reward subject to \(k\) componentwise **expected cumulative** cost caps \(\gamma_0\) at fixed flow \(L\). Equilibrium means a constrained optimum \(\pi^*\) there and \(L=\Psi(\pi^*)\), its forward distribution. Existence is **§3**, not §5: continuity of \(p,r,c\) in the flow and a uniform \(\delta>0\) such that at **every** flow, for each constraint there is a policy satisfying all caps and beating that constraint's cap by \(\delta\) (A1–2).

**M2 — KNOWN · existing · RESTRICTS THE CLASS.** §5 assumes an equilibrium as input and **agent–population** constraints. A4: \(p,r,c\) are uniformly Lipschitz in the flow in the paper's summed \(\ell^1\) norms. A5: for every flow there is **one** policy, possibly flow-dependent, beating **all** caps by a uniform \(\delta>0\). Put \(d=|\mathcal S||\mathcal A|,\ n_t=|\mathcal T|,\ h=(1+C_p)d\). In the paper's notation Thm. 5.1 sets
\[
 \widetilde C=C_p d(n_t-1)^2\Big(\sum_{j=0}^{n_t-1}h^j\Big)
                   \max(C_r+r_{\max},C_c+c_{\max}).
\]
As stated, if \(\widetilde C(1/(2\sqrt N)+2/N)\le e\le\delta,\ e>0\), \(N\) copies of \(\pi^*\) give a Def. 6 \((e_1,e_2)\)-equilibrium:
\[
 e_1=e(2+k n_t r_{\max}/\delta),\qquad e_2=e\sqrt{k}.
\]
The first bounds the best reward gain among **finite-game feasible own policies** against the unchanged others; the second bounds the Euclidean norm of the positive constraint excess of the **incumbent**. Both are \(O(N^{-1/2})\) for the fixed model. Cor. 5.2 instead takes an equilibrium at \(\gamma_0-e_0\), \(0<e\le e_0<\delta\), with the same size test: under \(\gamma_0\) the excess is zero, and the gain bound is \(e_1+e_0 k n_t r_{\max}/(\delta-e_0)\). Cor. 5.3 also allows an approximate optimization solution, adding terms linear in its objective tolerance. These are reports of their statements, not bounds on arbitrary GTAO games.

**M3 — KNOWN · existing · RESTRICTS THE CLASS.** [Schreiber, Benaïm & Atchadé, *Persistence in fluctuating environments*, online 2010, J. Math. Biol. 62:655–683](https://doi.org/10.1007/s00285-010-0349-5), [discrete-time §§2.1, 2.3–2.4, Prop. 1 and Thm. 1](https://arxiv.org/abs/1005.2580). They take \(X'_{i}=X_i f_i(X,\xi)\): trajectories remain in a compact subset \(S\) of the nonnegative orthant; environments are iid with distribution \(\nu\), independent of the start; fitnesses are strictly positive, continuous in \(x\), measurable in \(\xi\), with \(\sup_{x\in S}\int(\log f_i(x,\xi))^2\,d\nu<\infty\) for each type. Write \(S_\eta=\{x\in S:\min_i x_i\le\eta\}\) and \(\lambda_i(\mu)=\int\log f_i(x,\xi)\,\nu(d\xi)\mu(dx)\). At an ergodic stationary community, residents have rate zero.

Their sufficient test: **one** weight vector \(b\) in the probability simplex with \(\sum_i b_i\lambda_i(\mu)>0\) at **every ergodic invariant** distribution on \(S_0\). Using strictly positive weights suffices. Equivalently, \(\max_i\lambda_i(\mu)>0\) for **every invariant** distribution on \(S_0\), including mixtures. Checking a different successful invader at each fixed point is not this test. From every \(x\notin S_0\), for each \(\varepsilon>0\) some \(\eta>0\) has \(\limsup_{t\to\infty}t^{-1}\sum_{s=1}^t{\bf1}_{S_\eta}(X_s)\le\varepsilon\) almost surely. No unique stationary distribution, reintroduction after extinction, or persistence of a finite absorbing lineage is asserted by Thm. 1.

**M4 — PROVED-IN-CLASS · corollary (interface) · RESTRICTS THE CLASS.** Here is what can actually be identified. The check is for **every reachable history of every unilateral plan**, not just the incumbent trajectory.

| GTAO object | Hu–Lyu object when the interface matches | Limit of the identification |
|---|---|---|
| Complete causal plan; legal deviations | Time-indexed own-state policy; feasible members of the *same* policy menu at fixed opponents | A finite local transcript can be state; hidden world state cannot be handed to the decision maker. Preserve hardware, installed rows, private/shared coins, timing and ties between information sets in both directions. |
| Charge \(C\) and stake \(w\) times loss \(\ell\) | Maximize negative expected \(C+w\ell\), with costs allocated to their dates (terminal loss once); a policy-independent shift of reward changes no comparison | Their constrained cost \(c\) is **not** by default the cost being minimized. Heterogeneous stakes must be encoded as types under one distribution. |
| Population observation | A query action incurs its fee; its report appears through the next permitted state transition, before the decision that uses it | An argument \(L_t\) in a kernel is not an observation of \(L_t^N\). No free empirical tape, free look at the regime, or unlimited local memory. A query/report substep can be a separate date. |
| Probability of a first hit through \(H\) | Augment with reserve and a latched bit; charge the terminal bit **once** as a constraint component | Works for a finite representable **private** Markov state with the same visibility and regular kernels. A hidden flag is for accounting, not an extra port. A threshold of a shared empirical reserve gives a discontinuous flag and common dependence; duplicating it in each local state does not establish A4 or independent local updates. |
| Resident community; rare design using a priced plan | SBA's boundary invariant distribution \(\mu\); its per-capita multiplier \(f_i\), **if a reproduction distribution is supplied** | Neither an optimizing policy nor an expected cost is itself a population or a growth multiplier. SBA do not specify legal deviations, observation technology, stake or a chance cap. See §4 for the missing link. |

Proof of the finite compilation when it applies: match the legal next-action menus and the conditional distributions of reports, state, charges, losses and the hit bit under each row. Induction matches path probabilities and hence both expectations and feasibility; conversely each admissible compiled policy must implement an original plan. This gives a best reply to the *specified rules*, not consistency or existence.

**M5 — KNOWN-IN-REPO (D and robust D) / companion item · existing · RESTRICTS THE CLASS.** D and its robust program are on main (`theory/final-form-2026-12-07/ITEM_02_design.md:13–45`); the companion item in this folder shows that a best reply is D and security is robust D, testing the risk cap in **each** admissible opposing column, not forecasting population behavior (companion `ITEM_01_transfer.md:16–28,31–40`, not on main `44b4885`). Both work separately for each effective finite \(N\); opponent-dependent caps can nevertheless destroy mixed equilibrium despite nonempty feasible slices (companion `ITEM_01_transfer.md:51–62,105–111`). Exact compact extension of monotone **time prefixes** is not a many-player limit; causal ports are not access to a future path (`theory/universal-floor-2026-12-05/STEP_08_measurable_and_infinite_limits.md:7–15`). Credibility coupling can have both all-follow and all-leave equilibria with hysteresis; these results neither pick a noisy equilibrium nor count coexisting types (`theory/swarm-2026-11-27/COUPLINGS.md:39–49,55–60`).

<a id="deviation-gain"></a>
## 2. Finite-N legal-deviation gain
**D0 — model hypotheses for D1–D3 · RESTRICTS THE CLASS.** Hold the horizon, technology, Lipschitz and cost bounds, and the fallback slack (when used) fixed as \(N\) varies.

* There are \(H\) updates \(t=0,\ldots,H-1\), finite private histories and a finite menu of complete causal rows. A player's contribution is one of \(K\) types (a projection of its current state); \(M_t\) is their equal-weight histogram **before** the update. Actions that contribute to tomorrow's histogram are stored in tomorrow's state. All players get the same technology. Initial private primitives and subsequent individual innovations are independent across players conditional on an **exogenous common regime** \(Z\), with identically distributed starts. Updates may depend on \(Z_{\le t}\), the player's own state/row, and \(M_t\). Conditioning on the full \(Z\) in the proof never discloses it to a player.
* Against the same own history and the same regime, changing \(m\) to \(m'\) changes the one-step kernel of the full private simulation state (including reports and any private hit flag) by at most \(a\|m-m'\|_1\) in total variation. This is uniform in date and legal row; hidden coordinates are not extra decision inputs. Conditional expected stage cost \(g_t=E[C_t+w\ell_t\mid\text{state, row, regime, }m]\) lies in \([0,B]\) and is \(L\)-Lipschitz in \(m\), uniformly. A terminal loss can be charged on the last transition. Charges for installation, actions and reads are included. No unmodeled observations, including reserve announcements.
* For example, a purchased report can be the type of one uniformly sampled participant: its distribution is \(m\), its TV Lipschitz constant is \(1/2\), and the query incurs a positive fee whether useful or not. A row may skip it or condition future actions on its value. This does **not** assume an exact empirical histogram is a TV-Lipschitz report; two distinct point reports have TV distance one however close their arguments. Nor does exchangeability alone give concentration (a single unconditioned common bit could determine every type).
* Supply a resident policy \(\pi\) including any row lottery and a conditional population path \(m_t(Z)\). Given this path, representative simulation with \(\pi\) must reproduce \(m_t(Z)\) at each date, **and** \(\pi\) must minimize the charged cost among legal cap-feasible policies at that path. The path is not a free port; use the same timed menus in both games. For the repair below allow a private independent ex ante choice between two complete policies at no extra setup cost, hidden except through normal play. An installed menu with no such coin does not admit that repair.

**D1 — PROVED-IN-CLASS · corollary (elementary sampling and coupling) · RESTRICTS THE CLASS: D0.** Fix the other \(N-1\) rules at \(\pi\). For any focal row or legal lottery \(u\), put \(D_t(u)=E\|M_t^{N,u}-m_t(Z)\|_1\). Set
\[
 b_N=\sqrt{(K-1)/N}+2/N,\quad S_H=\sum_{t=0}^{H-1}(1+2a)^t,\quad
 E_N=S_H b_N,\qquad L_* = L+B a(H-1).
\]
Then, uniformly including \(u=\pi\),
\[
 \sum_{t<H}D_t(u)\le E_N,\qquad
 |J_N(u)-J_\infty(u)|\le L_*\sum_{t<H}D_t(u)\le L_* E_N. \tag{1}
\]
Here \(J_N(u)\) is against the other residents' live rules; \(J_\infty(u)\) is against the fixed flow. Neither is the cost of replaying their recorded actions.

Proof. Conditional on \(Z\), simulate independent ideal copies at \(m_t(Z)\): \(N-1\) residents and one focal \(u\). Couple each actual player's start to its own ideal start, and, until histories disagree, couple its next draw to agree with the ideal draw as often as possible. On a finite alphabet the common mass is the sum of the pointwise minima, so the probability of separating at that step is at most \(a\|M_t^{N,u}-m_t\|_1\). Use independent pair draws given the joint past; each marginal process has its specified kernels. Thus each private history differs by date \(t\) with probability at most \(a\sum_{s<t}D_s(u)\).

For the sampling comparison only, replace the ideal focal type by an independent ideal **resident**. The resulting ideal \(N\)-histogram is conditionally iid at each date (no independence across dates is needed). Given \(Z\), its expected \(\ell^1\) error is at most
\(\sum_j\sqrt{m_{tj}(1-m_{tj})/N}\le\sqrt{(K-1)/N}\) by variance and Cauchy–Schwarz. Restoring the ideal deviator costs at most \(2/N\) in \(\ell^1\). Write \(q_t\) for one player's probability of an actual/ideal mismatch by date \(t\); the coupling gives \(q_t\le a\sum_{s<t}D_s(u)\). Each of the \(N\) players moves the histogram by at most \(2/N\) when mismatched, so together they add at most \(N\cdot(2/N)\cdot q_t=2q_t\le 2a\sum_{s<t}D_s(u)\) in expectation (the factor \(N\) cancels), giving
\[
 D_t(u)\le b_N+2a\sum_{s<t}D_s(u)\le b_N(1+2a)^t
\]
by induction. On matched histories the stage costs differ in conditional expectation by at most \(L\|M_t^{N,u}-m_t\|_1\); on unmatched histories their difference is at most \(B\). Sum both estimates to get (1). In particular independent *innovations* do not justify pretending the actual interacting players are iid.

**D2 — PROVED · corollary (two-way legal comparison) · FULLY GENERAL given the following error and implementation hypotheses.** Suppose the same information-legal rows are available in both problems against the specified residents. Suppose uniformly on them that \(|J_N-J_\infty|\le j,\ |r_N-r_\infty|\le e\) for the deviator's own ex ante chance cap \(r\le\gamma\). For several caps take the maximum coordinate error. No convexity assumption if the feasible menus already coincide. Otherwise, **RESTRICTS THE CLASS for the repair:** a fallback \(s\) beats every cap by \(\sigma>0\) in both comparisons, a lawful row lottery as in D0 exists, and the total cost has range at most \(W\) in either game. A population fallback with slack \(\sigma+e\) certifies the required finite slack.

A finite-feasible \(u\) has population risk at most \(\gamma+e\). At the population flow, mix it with \(s\) with fallback probability \(\theta=e/(\sigma+e)\). Conditioning on the hidden draw makes risk and cost affine, even though opponents may react to what they see. The resulting risk is at most \((1-\theta)(\gamma+e)+\theta(\gamma-\sigma)=\gamma\), at extra cost at most \(W\theta\). **Conversely**, the same construction at finite \(N\) implements a finite-feasible approximation of any population-feasible \(u\) against the unchanged finite residents. Thus both feasible infima are within \(j+W\theta\). Exact row-menu equality alone would not have justified either feasible-set inclusion.

In particular, compare the population best reply first to the **repaired deviation**, then compare both costs by (1). For every finite-feasible \(u\),
\[
 J_N(\pi)-J_N(u)\le 2j+W\,e/(\sigma+e). \tag{2}
\]
If all finite-feasible deviations are already population-feasible the last term is zero. The incumbent separately satisfies \(r_N(\pi)\le r_\infty(\pi)+e\); require enough incumbent slack or a direct finite feasibility check to call this an **exact-cap** approximate equilibrium. Repair of one player against fixed residents is not permission to repair all residents simultaneously at a frozen flow.

**D3 — PROVED-IN-CLASS · new in-class (explicit legal-gain certificate) · RESTRICTS THE CLASS: D0, D2.** For a local first-hit cap, latch the flag on the first private hit, through date \(H\). If its update is included in D0's regular private kernel, a different terminal flag requires a private-history mismatch: \(e\le a\sup_u\sum_{t<H}D_t(u)\). Use \(W=HB,\ j\le L_*\sup_u\sum_{t<H}D_t(u)\) in (2). The largest finite legal saving is at most
\[
 \boxed{\ (2L_*+HB\,a/\sigma)\sup_u\sum_{t<H} E\|M_t^{N,u}-m_t\|_1
 \ \le\ (2L_*+HB\,a/\sigma)\,S_H
       \big(\sqrt{K-1}+2\big)/\sqrt N.\ } \tag{3}
\]
Thus the multiplier includes **kernel sensitivity and the price of repairing legality**, not just the Lipschitz constant of the cost. For fixed feasible sets and share-independent private kernels it is simply \(2L\) times the summed empirical error. If a separate shared cap has slack uniformly covering §3's error, it does not remove any extra deviations in the price-taking model below; (3) still applies. Without such slack use the actual shared-risk error in (2) **only if** its fallback hypothesis holds. There is no general \(N^{-1/2}\) gain theorem from Lipschitz costs alone (§3, F3).

**D4 — NUMERICALLY CHECKED · new in-class (exact finite example) · RESTRICTS THE CLASS.** Sixteen independent fair private bits, \(m=\) fraction of ones. A player may buy one Bernoulli(\(m\)) report for \(1/16\) after seeing its bit, then predict 0 (cost \(m\)) or 1 (cost \(1-m\)). Predicting 1 sets its local hit flag; cap \(1/2\). The population's no-query, always-0 policy reproduces the type distribution and is optimal (both predictions cost \(1/2\) there). In the finite game predicting one's own bit without buying is feasible and saves \(1/32\). `code/p_gain.py` checks all contingent pure rows; the unconstrained minimum already has a feasible witness, so no feasible lottery can do better.

<a id="first-hit"></a>
## 3. Shared-reserve first hit
**F1 — PROVED · corollary (threshold comparison) · FULLY GENERAL for two coupled finite paths.** Hit means \(R_t\le b\), **including equality**. With \(Y=\min_{0\le t\le H}(R_t^\infty-b)\), \(Y_N\) its finite counterpart, and \(A_N=\max_{t\le H}|R_t^N-R_t^\infty|\), we have \(|Y_N-Y|\le A_N\). Off \(\{|Y|\le d\}\cup\{A_N>d\}\) the two hit indicators agree. Therefore for every \(d>0\),
\[
 |P_N(\tau\le H)-P_\infty(\tau\le H)|
 \le P(|Y|\le d)+P(A_N>d)
 \le P(|Y|\le d)+E A_N/d. \tag{4}
\]
This concerns the **minimum of the whole path**, not just the terminal reserve or the sum of per-date hit probabilities. No independence between the path error and proximity to the threshold is assumed.

**F2 — PROVED-IN-CLASS · new in-class (shared-cap certificate) · RESTRICTS THE CLASS.** Use D0 and the same initial reserve and regime in both worlds. For example let \(R_{t+1}=R_t+h_t(Z_{\le t},m)\), with \(m=M_t^{N,u}\) or \(m_t(Z)\) and \(|h_t(z,m)-h_t(z,m')|\le G\|m-m'\|_1\) uniformly. Track the *unstopped* reserve for this comparison and latch a separate hit bit. No feedback from an unpriced global hit bit into D0's local kernels. Summing increments along the paths gives \(E A_N\le G\sum_{t<H}D_t(u)\le G E_N\). With \(\omega(d)=P(|Y|\le d)\), a uniform error against one changed row, also valid at the incumbent, is
\[
 e_{\rm sh}=\min\{1,\inf_{d>0}[\omega(d)+G E_N/d]\}. \tag{5}
\]
If \(P(Y=0)=0\), take \(N\to\infty\) at fixed \(d\), then \(d\downarrow0\): the error vanishes. If \(\omega(d)\le A d\) near zero, choosing \(d=\sqrt{G E_N/A}\) there gives \(2\sqrt{A G E_N}=O(N^{-1/4})\) for \(A,G>0\); this elementary bound is not a claimed optimal rate. A fixed gap \(|Y|\ge\rho>0\) a.s. instead gives \(e_{\rm sh}\le 2G E_N/\rho=O(N^{-1/2})\) by choosing \(d=\rho/2\). These are **sufficient** margins; an atom need not cause an error if both paths always hit on the same side.

For a pure aggregate reserve all price-taking rows face the **same** \(r_\infty=P(Y\le0)\). If \(r_\infty+e_{\rm sh}\le\gamma_{\rm sh}\), all rows against the finite residents meet this cap as well; combine with (3) for the other caps. More generally (4) certifies a particular row when its limit slack covers its error bound. This is the slack needed for a guarantee **based on the two-sided bound alone**, not necessary for actual feasibility when the error is favorable. At a binding purely shared cap a different infinitesimal row cannot supply strict shared slack. Do not invoke a private safety lottery to lower an aggregate risk it cannot change.

**F3 — COUNTEREXAMPLE · refuted (no automatic first-hit or constrained-gain transfer) · RESTRICTS THE CLASS: one step suffices.** Start above zero, take \(N\) independent fair bits, \(m_N\) their mean, and \(R_1^N=1/2-m_N,\ R_1^\infty=0\). The limit hits surely. For **every odd \(N\)** bit complementation interchanges the hit and no-hit halves with no tie: \(P_N=1/2\). The error is exactly \(1/2\) despite an \(O(N^{-1/2})\) empirical error and a Lipschitz reserve. The limit has unit mass *on* the threshold.

This same discontinuity can change which deviations are legal. Let a player choose cover (cost 1, no private hit) or exposure (cost 0, private hit exactly on the shared hit); decisions do not change the bits. With private lotteries and own cap \(1/2\), the best population policy chooses exposure with probability \(1/2\), cost \(1/2\); the distribution of types is consistent. At odd finite \(N\) certain exposure is legal and costs zero. Thus gain is \(1/2\), although the costs are constant in \(m\), the incumbent itself is finite-feasible, and cover is strictly safe. A fallback alone cannot compensate for a non-vanishing **risk** error. The discontinuous exposure flag is outside D3.

**F4 — COUNTEREXAMPLE · refuted (exact cap from mere limit feasibility) · RESTRICTS THE CLASS.** With the same bits take \(R_1=3/4-m,\ R_2=R_1+1,\ R_0=1\). Limit first-hit probability and both terminal hit probabilities are zero. But a finite all-ones realization hits at date 1, then recovers; a cap of zero fails for every finite \(N\), despite the fixed population gap \(1/4\). `code/p_reserve.py` sums the binomial probabilities and checks (4), F3 and this first-hit/terminal distinction.

**F5 — COUNTEREXAMPLE · refuted (dropping small individual weights) · RESTRICTS THE CLASS.** One participant has weight \(2/3\), the other \(N-1\) share \(1/3\). For independent fair bits let \(M\) be the weighted mean and hit if \(M\ge3/5\). A deterministic population-mean substitution gives \(M=1/2\), gap \(1/10\), no hit. But the large bit decides the event by itself: probability \(1/2\) for every \(N\ge2\). Randomizing the heavy label uniformly even makes the marked population exchangeable. What fails is concentration around the proposed deterministic mean; a correct limit would retain the large participant.

For incentives let each choose bit \(v\), aggregate \(M=\sum_i w_i v_i\), and cost \(1-M+v/3\), all safe. All-zero is a consistent strict reply in the atomless model. Against all-zero residents the **named** heavy player saves \(2/3-1/3=1/3\) by switching on. This is a gain for the heavy role, not an ex ante gain of that size for each unnamed agent before roles are drawn. `code/p_reserve.py` verifies both weighted witnesses.

<a id="persistence"></a>
## 4. Persistence is not occupancy at H
**P1 — COUNTEREXAMPLE · refuted (positive share implies persistence) · RESTRICTS THE CLASS.** Two types A, B on the simplex reproduce with constant fecundities 1 and 2, then normalize. From equal shares, A's odds halve each step, so \(x_A(H)=1/(1+2^H)>0\) for **every** finite \(H\), but \(x_A(t)\to0\). At the all-B stationary community the rare A multiplier is \(1/2\), the resident multiplier is 1. No positive weighted invasion sum is possible there. Extinction here means convergence of share to zero, not a finite-time disappearance.

**P2 — COUNTEREXAMPLE · refuted (a persistence criterion forces an appreciable deadline share) · RESTRICTS THE CLASS.** Conversely give A and B fecundities \(2-x,\ 1+x\), with \(x\) A's share. Divide both by their resident-weighted mean \(D=x(2-x)+(1-x)(1+x)=1+2x(1-x)\). On the simplex the two endpoints are the only ergodic boundary communities. At either endpoint the missing type has multiplier 2, the resident 1; the same weights \((1/2,1/2)\) give \((\log 2)/2>0\) at both. Positive continuous bounded multipliers on this compact simplex and a constant environment meet M3's hypotheses. Thus the model is persistent from each positive start. Yet \(x'\le2x\), hence from \(x_0=1/N\) its fixed-\(H\) share is at most \(2^H/N\), with **zero limit**. Here \(N\) indexes deterministic initial conditions, not demographic resampling. Even an exactly absent type has positive invasion rate in this model and stays absent if not introduced. From one fixed interior start, an *exact* finite-time zero followed by persistence is impossible under strictly positive multiplicative updates. `code/p_niches.py` checks the rational maps, odds and boundary multipliers.

**P3 — PROVED-IN-CLASS · corollary (what judgment prices can supply) · RESTRICTS THE CLASS.** Fix an implementable rare-type policy against each resident process; include the observation fee, deadline, chance cap and reachable information. Specify how these episodes pay for reproduction. For example, **assume** the unnormalized per-capita log multiplier in environment \(\xi\) at composition \(x\) is \(b_i(x,\xi)-\alpha_i j_i(x,\xi)\), where \(j_i\) is the conditional charged cost plus stake-weighted loss of that policy, and \(\alpha_i>0\). If shares are normalized by the community's mean fecundity \(D(x,\xi)>0\), substitution into M3 gives the invasion margin
\[
 \lambda_i(\mu)=\int [\,b_i(x,\xi)-\alpha_i j_i(x,\xi)-\log D(x,\xi)\,]\,\mu(dx)\nu(d\xi).
\]
For unnormalized densities omit the normalization term. This is a calculation once a growth distribution is calibrated, not a derivation of the distribution. E.g. if many individuals have random offspring multipliers at fixed environment, first derive the aggregate multiplier there, **then** take its log; a log of a mean need not equal a mean log. A best reply chosen separately with foreknowledge of each resident community need not be one reachable policy. Use the actual observation model and include common hazards. Only after these steps, and M3's hypotheses, do the margins test persistence of the **specified** types.

**P4 — KNOWN-IN-REPO (CA-B) / companion item · existing · RESTRICTS THE CLASS.** The coadaptation model assumes \(r_i=\exp(m_{0,i}-\alpha_i J_i)\) on a per-party design graph, **and CA-B excludes within-party frequency dependence**; its rare substitution chain is not a theorem about composition-dependent niches (`theory/COADAPTATION.md:36–49`). The distinction between a persistence test and an endogenous count was made in the companion item (`ITEM_01_transfer.md:109–115`, this folder, not on main `44b4885`).

## Credits
**KNOWN / KNOWN-IN-REPO · existing.** GTAO: Chad Mitchell, CC0; repository references above refer to main `44b4885`. Hu & Lyu supply the constrained equilibrium and their own finite-game estimates. Schreiber, Benaïm & Atchadé supply the invasion criterion and occupation-time conclusion. Primary statements checked in the linked versions; no reliance on a continuous-time extension or a general solver [not checked]. Equations (1)–(5) are elementary comparisons under the displayed GTAO restrictions, not rediscoveries of either paper. Numerical checks use only Python's standard library and are not proofs of the rates.

## Outcome of the consult's requested tests
`CONSULT.md:50–52` already keeps the Hu–Lyu rate inside their class, asks for a fallback and a threshold check, and separates a deadline share from persistence. The tests it requested come out as follows:
* **PROVED-IN-CLASS · corollary (M2, D2, F2).** “Approximate equilibrium” can have a nonzero cap violation. Adding a hit bit records the right event but does not make its transition Lipschitz or make the bit lawfully observable. Checking only deviations feasible in both problems can miss the best finite deviation.
* **COUNTEREXAMPLE · refuted (F3–F5).** Small error in an average is not small error in the probability of hitting its threshold. Conversely, slack at least the error is a *sufficient certificate*, not a necessary property of every actually feasible finite game. An anonymous surrogate that averages away a macroscopic participant is the wrong population.
* **KNOWN · existing (M3); COUNTEREXAMPLE · refuted (P1–P2).** A swarm composition at a deadline is not a stationary community, and multiple self-consistent policies do not count niches.

## Open
* **OPEN · open beyond the stated class.** Identify substitute hypotheses for unstable paid ports or binding shared caps, or certify an appropriate limit retaining a macroscopic participant. The unrestricted deterministic-mean claim is **refuted**, not open. No existence, uniqueness, dynamic selection, or uniform-in-\(H\) result is claimed here.
* **OPEN · open.** How actual priced and reachable designs change reproductive multipliers in every resident environment; creation of new niches and an endogenous niche count. Testing a fixed candidate community, even successfully, answers neither creation nor count.
