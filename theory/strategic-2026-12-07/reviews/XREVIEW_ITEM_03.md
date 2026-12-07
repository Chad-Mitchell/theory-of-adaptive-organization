# XREVIEW — ITEM_03 population certificate

Hostile referee review of `TARGET/ITEM.md`.
Fields used: mean-field games, generalized Nash, evolutionary invasion rates, elementary concentration, convex combinations of path expectations.

Status: finished

Outcome: **PASS WITH FIXES**

The finite-N gain bound, the two-way repair, the threshold comparison, the three counterexamples, and the persistence/occupancy split are correct. Two labels overreach: `ITEM_01_transfer.md` is not on main `44b4885`, and the consult already refused the automatic transfer this note says it got wrong. No Friston, no Beer. No Lean files were delivered and none were claimed.

## Per-claim table

| ID | Line | Claim (short) | Rating |
|---|---|---|---|
| S1 | 4 | Population policy = best feasible reply and reproduces the population | CORRECT |
| S2 | 5 | Hu–Lyu bound two finite-game errors; original-cap result is not exactly safe | CORRECT |
| S3 | 6 | Equal small players, stable paid reports, repairable caps: legal saving \(O(N^{-1/2})\) | CORRECT |
| S4 | 7 | A near-miss of a cap can be repaired by a legal lottery and a strict fallback, at a cost | CORRECT |
| S5 | 8 | Shared-ruin error ≤ near-miss chance + large path-error chance | CORRECT |
| S6 | 9 | At the threshold, hit probabilities can differ by \(1/2\) for every odd \(N\) | CORRECT |
| S7 | 10 | One fixed-fraction participant can keep a constant hit error off the threshold | CORRECT |
| S8 | 11 | Persistence tests rare-type growth, not deadline occupancy | CORRECT |
| S9 | 12 | Positive at every finite deadline yet extinct; persistent model with arbitrarily small deadline share | CORRECT |
| S10 | 13 | A priced cost informs a growth margin only after a reproduction distribution is supplied | CORRECT |
| M1 | 19 | Hu & Lyu Def. 1, Assumptions 1–2, Theorem 3.1 | CORRECT |
| M2 | 21 | Hu & Lyu Theorem 5.1 and Corollaries 5.2–5.3, including \(\widetilde C\), \(e_1\), \(e_2\) | CORRECT |
| M3 | 33 | Schreiber–Benaïm–Atchadé A1–A4, Proposition 1, Theorem 1 | CORRECT |
| M4 | 36 | Interface: what matches a Hu–Lyu / SBA object, and what does not | CORRECT |
| M5 | 48 | Best reply, security, prefix limit, credibility hysteresis, labeled in-repo | OVERCLAIMED |
| D0 | 52 | Hypotheses for D1–D3, including the paid Bernoulli report | CORRECT |
| D1 | 59 | Empirical \(\ell^1\) and cost comparison (1) | CORRECT |
| D2 | 80 | Two-way repair and legal-gain comparison (2); FULLY GENERAL given the stated errors | CORRECT |
| D3 | 90 | Explicit legal-gain certificate (3) | CORRECT |
| D4 | 98 | Sixteen-bit example, legal saving \(1/32\) | CORRECT |
| F1 | 102 | Threshold comparison (4); FULLY GENERAL for two coupled finite paths | CORRECT |
| F2 | 110 | Shared-cap certificate (5) and the sufficient rates | CORRECT |
| F3 | 118 | Odd-\(N\) fair bits: hit gap \(1/2\) and legal gain \(1/2\) | CORRECT |
| F4 | 122 | Recovery after a hit: exact cap 0 fails; terminal hit need not | CORRECT |
| F5 | 124 | Weight \(2/3\): hit stays \(1/2\); heavy-role gain \(1/3\) | CORRECT |
| P1 | 130 | Share \(1/(1+2^H)>0\) with extinction and a failed invasion test | CORRECT |
| P2 | 132 | SBA-persistent map whose fixed-\(H\) share can be \(\le 2^H/N\) | CORRECT |
| P3 | 134 | Invasion margin after an assumed log-linear cost | CORRECT |
| P4 | 140 | CA-B and the persistence/count split, labeled in-repo | OVERCLAIMED |
| W1 | 146 | “The consult is wrong” about reading Hu–Lyu as the GTAO answer | OVERCLAIMED |
| W2 | 148 | Average error is not threshold error; slack is sufficient, not necessary | CORRECT |
| W3 | 149 | A deadline composition is not a stationary community and does not count niches | CORRECT |
| O1 | 152 | Open outside the stated class; deterministic-mean claim is refuted | CORRECT |
| O2 | 153 | Open: reproductive distribution, niche creation, niche count | CORRECT |
| CIT | — | KNOWN citations and the Friston/Beer ban | CORRECT (paths in M5, P4 excepted) |
| CODE | — | `p_gain.py`, `p_reserve.py`, `p_niches.py` | CORRECT |
| LEAN | — | Files in `TARGET/lean/` | n/a — directory absent, no Lean claim |
| GEN | — | FULLY GENERAL / RESTRICTS THE CLASS | CORRECT |

## Checked claims

### S1–S10
Each plain-language line matches the numbered result it points at. S3 is the legal saving (3), which is \(O(N^{-1/2})\) under D0 and a repairable cap. S5 is the hit-probability comparison (4), which is not given an automatic \(N^{-1/2}\) rate. S6 is the odd-\(N\) subsequence, not a claim about even \(N\).

### M1 (line 19) — CORRECT
Restated: Hu and Lyu, arXiv:2510.11843v1, finite horizon, finite state and action spaces, homogeneous players with independent initial distribution \(\mu_0\), randomized Markov policies of the current state, reward and \(k\)-dimensional cost depending on own state, own action, and the state–action flow. Equilibrium is a constrained optimum at that flow whose forward occupation measure reproduces the flow (Definition 1). Existence is Theorem 3.1 under Assumptions 1 and 2, not Section 5. Assumption 1 is a per-constraint Slater condition: at every flow, for each coordinate, some policy meets every cap and beats that coordinate by a uniform \(\delta>0\).

Checked against the v1 HTML. Section 2 states the finite horizon \(\mathcal T=\{0,\ldots,T\}\), finite \(\mathcal S\) and \(\mathcal A\), independent \(s_0\sim\mu_0\), \(\pi_t(\cdot\mid s_t)\), and \(c\) taking values in \(\mathbb R^k\). The finite-player empirical measure in Section 5 is the equal-weight state–action histogram of all \(N\) players, self included. Conditional transitions are the kernel \(p_t\); there is no extra common-noise process. The link anchor `#S5` opens Section 5, while Definition 1 and Theorem 3.1 sit earlier; the theorem numbers in the sentence are the right ones.

### M2 (line 21) — CORRECT
Restated: under Assumptions 4 and 5, if \(\widetilde C(1/(2\sqrt N)+2/N)\le e\le\delta\), then \(N\) copies of a constrained equilibrium are an \((e_1,e_2)\)-equilibrium in their Definition 6, with
\(e_1=e(2+k|\mathcal T|r_{\max}/\delta)\) and \(e_2=e\sqrt k\). Corollary 5.2 tightens the cap and gets exact feasibility with a larger gain allowance. Corollary 5.3 adds terms linear in an optimization tolerance. These are reports of their class.

Checked against v1 Theorem 5.1, Corollary 5.2, and Corollary 5.3. Their closed form
\[
\frac{C^{|\mathcal T|}-1}{C-1},\qquad C=(C_p+1)|\mathcal S||\mathcal A|,
\]
equals \(\sum_{j=0}^{|\mathcal T|-1} h^j\) with the note’s \(h\) and \(n_t=|\mathcal T|\). The prefactor \(C_p|\mathcal S||\mathcal A|(|\mathcal T|-1)^2\) matches. Definition 3 writes the feasibility gap as the Euclidean norm of the positive part of \(\gamma-\gamma_0\), and Definition 6 charges that gap to the incumbent while the reward gap is a supremum over finite-game feasible deviations. Assumption 5 is one policy with slack \(\delta\) on every coordinate; Assumption 4 is Lipschitz continuity in the summed \(\ell^1\) norms written there. Corollary 5.2’s gain is exactly \(e_1+e_0 k n_t r_{\max}/(\delta-e_0)\), and the constraint excess is zero. “Original-cap” Theorem 5.1 therefore does not promise an exactly feasible profile. S2 follows.

### M3 (line 33) — CORRECT
Restated: Schreiber, Benaïm, and Atchadé, online 2010, J. Math. Biol. 62:655–683. The model is \(X_{t+1}=f(X_t,\xi_{t+1})\circ X_t\) on a compact subset of the nonnegative orthant, with i.i.d. environments independent of the start, strictly positive fitnesses, and a uniform square-integrable log. Theorem 1’s weight test and the coordinatewise maximum test are equivalent. The conclusion is an occupation-time bound from every interior start. The theorem does not give uniqueness, reintroduction, or survival of a finite absorbing lineage.

Checked against arXiv:1005.2580, §§2.1 and 2.3–2.4, Proposition 1(iii), and Theorem 1, and against Crossref 10.1007/s00285-010-0349-5 (online 8 June 2010, print 2011, volume 62, pages 655–683). Their \(S_\eta\) is \(\{x:\min_i x_i\le\eta\}\). Condition (ii) is one simplex vector, zeros allowed, positive on every ergodic boundary measure; condition (i) is \(\max_i\lambda_i>0\) on every invariant boundary measure, mixtures included. A different invader at each fixed point is not that test. The paper’s \(\eta\) may be chosen independent of the interior initial state; the note only claims some \(\eta\) for each start, which is still true. Residents on the support of an ergodic measure have invasion rate zero by Proposition 1(iii). The environment measure is their \(m\); writing \(\nu\) does not change the statement.

### M4 (line 36) — CORRECT
Restated: a GTAO plan compiles into a Hu–Lyu own-state policy only when the legal menus and the conditional distributions of reports, states, charges, losses, and the hit bit match in both directions. That identifies best replies to specified rules. It does not identify consistency, existence, a free look at the empirical measure, or a discontinuous shared flag.

The induction is the standard one. If every reachable history has the same legal next-action menu and the same conditional kernel for the recorded variables, path masses multiply equally, so expectations and feasibility agree. A compiled policy that only uses those menus implements an original plan. The third column is the part that does the work, and each restriction is right: an \(L_t\) argument of a kernel is not an observation of \(L_t^N\); their cost \(c\) is not the cost \(C+w\ell\); a shared threshold flag is a discontinuous function of the empirical measure, so copying it into a local coordinate does not give Assumption 4 or conditionally independent updates; an optimizing policy is not a per-capita multiplier. RESTRICTS THE CLASS is the right label.

### M5 (line 48) — OVERCLAIMED
Restated as in-repo facts: best reply is D; security tests the cap in every opposing column; both apply at each finite \(N\); opponent-dependent caps can empty the equilibrium correspondence; Step 08’s prefix theorem is not a player-count limit; credibility coupling has all-follow and all-leave equilibria and does not select the noisy one.

`repo/theory/universal-floor-2026-12-05/STEP_08_measurable_and_infinite_limits.md:7–15` does contain both pieces cited: line 7 says a future path is not available earlier, and lines 9–15 are the compact monotone prefix interchange. `repo/theory/swarm-2026-11-27/COUPLINGS.md:41–48` is the all-follow / all-leave hysteresis, and line 60 leaves noisy selection unproved. Those two pointers are accurate.

`ITEM_01_transfer.md` is not in `repo/` at `44b4885`. It is `TARGET/prior/ITEM_01_transfer.md`. The line ranges match that prior item (best reply at 16–28, robust columns at 31–40, the cap counterexample at 55–61, finite \(N\) at 107). The credits sentence that every repository reference above is main `44b4885` is therefore false for this citation. Theorem D and the robust task LP do live on main at `repo/theory/final-form-2026-12-07/ITEM_02_design.md:13–45`. The explicit opponent-dependent risk table does not.

### D0 (line 52) — CORRECT
These are hypotheses, and they are used as hypotheses. The paid one-sample report has total-variation Lipschitz constant \(1/2\) because \(\mathrm{TV}=(1/2)\|\cdot\|_1\). Two distinct deterministic point reports have total variation 1. A single common bit shared by every coordinate is an exchangeable distribution that does not concentrate. Conditioning on the regime in the proof is not an observation port. RESTRICTS THE CLASS is accurate.

### D1 (line 59) — CORRECT
Restated: under D0, \(\sum_{t<H}D_t(u)\le S_H b_N\) and \(|J_N(u)-J_\infty(u)|\le L_*\sum_{t<H}D_t(u)\), uniformly in the legal focal row, with \(b_N=\sqrt{(K-1)/N}+2/N\) and \(L_*=L+Ba(H-1)\).

Independent check:

- Given the regime, \(N\) ideal residents are i.i.d. with type distribution \(m_t\). Marginal Bernoulli variances and \(E|Z|\le\sqrt{\mathrm{Var}}\) give \(E\|\hat m-m\|_1\le\sum_j\sqrt{m_j(1-m_j)/N}\). Cauchy–Schwarz in the form \((\sum_j\sqrt{p_j(1-p_j)})^2\le(\sum p_j)(\sum(1-p_j))=K-1\) yields \(\sqrt{(K-1)/N}\), with equality at the uniform distribution. A grid check on the 3-simplex gave squared sum at most \(2=K-1\).
- Replacing one particle changes the histogram by at most \(2/N\).
- A maximal coupling separates a still-matched history with probability at most \(a\|M_t-m_t\|_1\). Each of the \(N\) players is therefore mismatched by date \(t\) with probability at most \(a\sum_{s<t}D_s\). Expected \(\ell^1\) cost of those mismatches is at most \((2/N)\cdot N\cdot a\sum_{s<t}D_s=2a\sum_{s<t}D_s\). The note jumps from “\(2/N\) per mismatch” to the coefficient \(2a\) without writing this cancellation. The algebra closes.
- The recursion \(D_t\le b_N+2a\sum_{s<t}D_s\) inducts to \(D_t\le b_N(1+2a)^t\). Summing is \(E_N\).
- On a match the conditional stage costs differ by at most \(L\|M_t-m_t\|_1\); on a mismatch they differ by at most \(B\) because both lie in \([0,B]\). Each date \(s\) is charged at most \(H-1\) later dates, which is the factor in \(L_*\).

The interacting system is not treated as i.i.d. The ideal copies are.

### D2 (line 80) — CORRECT
Restated: uniform cost error \(j\) and cap error \(e\), plus a fallback with slack \(\sigma>0\) in both games and cost range \(W\), give feasible values within \(j+We/(\sigma+e)\), and \(J_N(\pi)-J_N(u)\le 2j+We/(\sigma+e)\) for every finite-feasible \(u\).

With \(\theta=e/(\sigma+e)\),
\((1-\theta)(\gamma+e)+\theta(\gamma-\sigma)=\gamma\).
An ex ante private draw over complete rows is affine for every path expectation against fixed opponent rules, including rules that react to observed play. Range \(W\) prices the mixture by at most \(W\theta\). Comparing the population optimum with the repaired deviation, then moving both costs by at most \(j\), produces the \(2j\). Row-menu equality does not identify the feasible sets, because the same row can cross a cap by as much as \(e\). The incumbent’s own finite feasibility is a separate slack check, and the note says so. Repairing one deviator does not repair every resident at a frozen flow.

FULLY GENERAL is accurate for this comparison once \(j\), \(e\), and the implementation hypotheses are the stated objects. The fallback sentence correctly restricts the class. No convexity of payoffs is used when the feasible sets already coincide; the mixture is used only for the repair.

### D3 (line 90) — CORRECT
A private first-hit flag inside the Lipschitz kernel differs only on a private-history mismatch, so the cap error is at most \(a\sup_u\sum_{t<H}D_t(u)\). The total cost lies in \([0,HB]\). Then \(e/(\sigma+e)\le e/\sigma\), and (2) with \(\sum D\le S_H b_N\le S_H(\sqrt{K-1}+2)N^{-1/2}\) (because \(2/N\le 2N^{-1/2}\) for \(N\ge 1\)) is the boxed (3). The denominator \(\sigma\) is the slack available in both games; D2 already says a population slack of \(\sigma+e\) is what produces finite slack \(\sigma\).

The factor is kernel sensitivity plus the price of the repair. The last paragraph correctly refuses a general \(N^{-1/2}\) theorem from Lipschitz costs alone. The shape is the same shape as Hu–Lyu’s \(e_1\), and the note does not claim priority for that shape: line 15 and the credits restrict “new in-class” to the certificate under D0–D2. Hu–Lyu’s constraint is an expected cumulative cost, their \(e_2\) allows an incumbent violation, and their kernel is their CMDP kernel. Those are real differences. Not a rediscovery of CT29 or CT31: those rows bound a price of anarchy that grows like \(\sqrt N\), at `repo/measurement/CLAIM_MAP_v2.md:562–565`.

### D4 (line 98) — CORRECT
Own-bit prediction, no purchase. Given own bit \(0\), \(E[m]=15/32\); given own bit \(1\), \(E[1-m]=15/32\). The cost is \(15/32\). Always-0 costs \(E[m]=1/2\). The saving is \(1/32\), and the hit probability is \(1/2\).

`TARGET/code/p_gain.py` exits 0: 36 rows, limit incumbent cost \(1/2\), finite optimum \(15/32\), risk \(1/2\), gain \(1/32\). An independent enumeration in `xreview_code/check_claims.py` got the same minimum. The cheapest pure row is feasible. A lottery’s cost is a convex combination of pure costs, so no lottery is cheaper. The cap is met with equality, which the hit convention allows. Types are the exogenous bits, so every row reproduces the type distribution. RESTRICTS THE CLASS is right: this is one menu.

### F1 (line 102) — CORRECT
\(|\min_t a_t-\min_t c_t|\le\max_t|a_t-c_t|\), so \(|Y_N-Y|\le A_N\). If \(|Y|>d\) and \(A_N\le d\), then \(Y_N\) and \(Y\) are strictly on the same side of 0. Hit means \(\le\), so equality is a hit and the boundary layer \(|Y|\le d\) covers it. Markov’s inequality gives \(P(A_N>d)\le EA_N/d\). No independence of the path error and the threshold distance is used. The objects are two finite real paths on one probability space. FULLY GENERAL matches the proof.

### F2 (line 110) — CORRECT
Pathwise, a \(G\)-Lipschitz increment sums to \(A_N\le G\sum_{s<H}\|M_s-m_s\|_1\), so \(EA_N\le G E_N\) under D1, provided the same initial reserve and regime are used and the hit bit does not feed back into the local kernels. That is the hypothesis the note states. Then (4) gives (5).

If \(P(Y=0)=0\), then \(P(|Y|\le d)\to 0\) as \(d\downarrow 0\), so the error vanishes as \(N\to\infty\). If \(P(|Y|\le d)\le Ad\) near zero and \(d=\sqrt{GE_N/A}\) lies in that neighborhood, the sum is \(2\sqrt{AGE_N}\). Since \(E_N=O(N^{-1/2})\), this is \(O(N^{-1/4})\). A hard gap \(|Y|\ge\rho\) and the choice \(d=\rho/2\) give \(2GE_N/\rho\). An atom at a point both paths are always on the same side of does not force a probability error. A purely shared cap is the same number for every price-taking row; a private lottery cannot reduce it. All of these qualifications are in the paragraph. RESTRICTS THE CLASS is accurate. The \(N^{-1/4}\) bound is not claimed to be sharp.

### F3 (line 118) — CORRECT
For odd \(N\), \(S\sim\mathrm{Bin}(N,1/2)\) cannot equal \(N/2\). Complementing every bit swaps \(\{S>N/2\}\) with \(\{S<N/2\}\) and there is no fixed point, so \(P(S\ge N/2)=1/2\). The limit reserve is \(0\), which hits. The gap is \(1/2\). `p_reserve.py` checks \(N=1,3,9,31,101\); the independent script checks \(N=1,3,9,31\).

At the limit, exposure is a sure private hit, so a cap \(1/2\) allows exposure probability at most \(1/2\) and cost at least \(1/2\). At odd finite \(N\), sure exposure hits with probability \(1/2\) and costs 0. The incumbent mixture remains feasible and costs \(1/2\). The gain is \(1/2\). Costs do not depend on \(m\). The flag is a jump of the empirical mean, so it is outside D3. A strictly safe cover does not move a shared risk. One step is enough, as labeled.

The script line `gain = (1-pi)-(1-1)` is algebraic once `pi` is set to \(1/2\). The hit-probability asserts are the real numerical check. The payoff identity is the one in the prose.

### F4 (line 122) — CORRECT
Limit reserves are \(1\), \(1/4\), \(5/4\). The population gap is \(1/4\), and both the limit first-hit probability and the limit terminal hit probability are zero. For every finite \(N\), the all-ones path has \(R_1=3/4-1<0\) and then \(R_2=3/4>0\), with probability \(2^{-N}>0\). A first-hit cap of zero fails, while the terminal reserve is always at least \(3/4\). For \(N=16\), \(P(S\ge 12)=2517/65536\), reproduced independently. With \(d=1/8\), the limit minimum \(1/4\) is outside the layer, and `p_reserve.py` reports the (4) bound \(6435/8192>2517/65536\).

### F5 (line 124) — CORRECT
If the heavy bit is 1, then \(M\ge 2/3\ge 3/5\). If it is 0, then \(M\le 1/3<3/5\). The hit probability is \(1/2\) for every \(N\ge 2\), while substituting the mean bit \(1/2\) gives \(M=1/2\) and gap \(1/10\). A uniform random heavy label makes the marked players exchangeable and still does not concentrate \(M\). The code checks the decision identity on every light configuration for \(N=2,5,17\).

Costs against all-zero residents: off costs \(1\); on costs \(1-2/3+1/3=2/3\). The saving is \(1/3\). The phrase “saves \(2/3-1/3\)” is that net, not a claim that the costs are \(2/3\) and \(1/3\). In the atomless model a unilateral switch changes the cost from \(1\) to \(4/3\), so all-zero is a strict consistent reply. The \(1/3\) is the named heavy role’s gain. Before roles are drawn, \(E[w_i]=1/N\), and the ex ante saving \(1/N-1/3\) is negative for \(N>3\). The note does not assign \(1/3\) to an unnamed agent.

### P1 (line 130) — CORRECT
Normalized fecundities \(1\) and \(2\): the odds satisfy \(o'=o/2\), so from equal shares \(x_A(H)=1/(1+2^H)\). The independent script confirms the closed form through \(H=10\), where the share is \(1/1025\). The share tends to 0, so the type is present at every finite deadline and still goes extinct in share. At all-B the normalized multipliers are \(1/2\) and \(1\). Every simplex weight has invasion sum \(\le 0\). Extinction here is share convergence. The explicit trajectory is the proof; the invasion sum shows that Theorem 1’s sufficient test does not fire.

### P2 (line 132) — CORRECT
Fecundities \(2-x\) and \(1+x\) give \(D=1+2x(1-x)\). At the endpoints the missing type has multiplier \(2\) and the resident has multiplier \(1\), so weights \((1/2,1/2)\) give \((\log 2)/2>0\). On the two-point boundary those Diracs are the only ergodic measures. The multipliers are continuous and bounded below by a positive constant on the simplex, and a constant environment satisfies M3. Theorem 1 applies.

Directly, \((2-x)/D\le 2\) on \([0,1]\), so \(x'\le 2x\) and a start \(1/N\) has \(x_H\le 2^H/N\). Also \(x'>x\) on \((0,1/2)\) and \(x'<x\) on \((1/2,1)\), so every interior orbit converges to \(1/2\). Persistence does not yield a positive lower bound at a fixed deadline that is uniform in the initial share. An exact zero stays zero. A strictly positive multiplicative update cannot hit exact zero in finite time and then persist. \(N\) here indexes the initial condition. The script checks the endpoint multipliers, the inequality \(a\le 2\), and the deadline bound.

### P3 (line 134) — CORRECT
If the unnormalized per-capita log multiplier is assumed to be \(b_i-\alpha_i j_i\) and shares are then divided by \(D\), the log of the normalized multiplier is \(b_i-\alpha_i j_i-\log D\), and M3’s integral is the displayed \(\lambda_i\). Omitting \(D\) for unnormalized densities is the matching rule. The paragraph says this is a calibration, not a derivation, and it refuses both \(\log E\) in place of \(E\log\) and a best reply that sees the resident community in advance. RESTRICTS THE CLASS is accurate. Nothing in this formula creates a type or counts niches.

### P4 (line 140) — OVERCLAIMED
`repo/theory/COADAPTATION.md:36–49` does assume \(r_i=\exp(m_{0,i}-\alpha_i J_i)\) and CA-B does exclude within-party frequency dependence. That half is in the repo and is not a niche-count theorem.

The sentence that the persistence/count distinction was already made in `ITEM_01_transfer.md:109–115` matches `TARGET/prior/ITEM_01_transfer.md:113–115`, which is not on main `44b4885`. The label KNOWN-IN-REPO does not cover that file. The credits make the same overclaim.

### W1 (line 146) — OVERCLAIMED
`TARGET/CONSULT.md:50–52` already says that Hu and Lyu supply the \(1/\sqrt N\) approximation in their finite Markov class, tells the solver to try the interface and then test a dominant participant and a population sitting on the threshold, and says that positive share at \(H\) is not persistence. It does not treat the cited rate as the answer to the GTAO questions. The heading “Where the consult is wrong” is not supported.

The bullet’s mathematics is right and is already proved above: Theorem 5.1 allows a nonzero feasibility gap; a latched hit bit is the right event and is not automatically Lipschitz; a deviation that is feasible only in the finite game can be the one that matters (F3).

### W2 (line 148) — CORRECT
F3 is a Lipschitz reserve, an \(O(N^{-1/2})\) empirical error, and a hit-probability gap stuck at \(1/2\). F2 states that slack at least as large as the error bound is a sufficient certificate from the two-sided estimate, not a necessary property of every feasible finite game. F5 is the macroscopic weight.

### W3 (line 149) — CORRECT
P1 and P2 separate a deadline composition from a stationary boundary community. Several self-consistent policies are not a niche count. The consult already asked for this separation; the counterexamples answer that request.

### O1, O2 (lines 152–153) — CORRECT
These are scope statements. The note does not claim existence, uniqueness, selection, or a bound uniform in \(H\). F5 refutes the unrestricted deterministic-mean substitute, and the note calls that refuted rather than open. Pricing a reachable policy does not, by itself, produce the reproductive multiplier, a new type, or a niche count.

### Citations, novelty, scripts, Lean, labels
- No occurrence of Friston or Beer under `TARGET/`.
- Hu and Lyu, v1, and Schreiber, Benaïm, and Atchadé, as cited above, agree in author, year, and the statements M1–M3 actually make.
- Searched `repo/measurement/CLAIM_MAP_v2.md` for CT29, CT31, CT32, U3, SWARM-, and NEST-. The note does not present those rows as new. CT31’s ratio grows with \(\sqrt N\) (`CLAIM_MAP_v2.md:564`). The in-class certificates are the legal-gain bound under D0–D2, the sixteen-bit witness, and the shared-reserve modulus.
- `python3 TARGET/code/p_gain.py`, `p_reserve.py`, and `p_niches.py` all exit 0. Printed values match the prose: gain \(1/32\), odd-\(N\) hit \(1/2\), recovery tail \(2517/65536\) with terminal hit \(0\), heavy-role gain \(1/3\), share \(1/1025\), endpoint multipliers \(2\) and \(1\). `xreview_code/check_claims.py` reproduces these without importing the note’s scripts. `c_arms.py`, `c_bounds.py`, `c_currents.py`, and `t_transfer.py` are not cited by `ITEM.md` and are not part of a labelled claim.
- `TARGET/lean/` does not exist. There is no `sorry` and no axiom footprint to audit.
- FULLY GENERAL on F1, and on D2 given the errors and implementation hypotheses named in that paragraph, matches the proofs. Every other numbered result imposes a modeling restriction and says so. F3’s “one step suffices” is the right strengthening of a counterexample.

## Required fixes

1. Stop citing `ITEM_01_transfer.md` as a file on main `44b4885` (M5, P4, and the credits sentence). That file is the companion prior item. Best reply and the robust program are on main at `repo/theory/final-form-2026-12-07/ITEM_02_design.md:13–45`. The opponent-dependent cap table and the persistence-versus-count sentence are in the prior item, not in this repo snapshot.
2. Retitle “Where the consult is wrong.” `CONSULT.md:50–52` already keeps the Hu–Lyu rate inside their class and already separates a deadline share from persistence. State the bullets as the outcome of those requested tests.
3. In the D1 paragraph, write the cancellation: \(N\) mismatched players, each moving the histogram by at most \(2/N\), contribute \(2a\sum_{s<t}D_s\). The inequality is true; the sentence as written skips the factor \(N\).
