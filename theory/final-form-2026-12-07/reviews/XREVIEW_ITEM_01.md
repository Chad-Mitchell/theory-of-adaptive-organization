# XREVIEW — ITEM 1 (one comparison / Theorem U)

Referee report on `TARGET/ITEM.md` against Ace judgment item 1, repo `e5eb122`, independent algebra, and the Lean build.

Status: finished

Result: **PASS WITH FIXES**

The design comparison is the repo’s ledger, the nine reductions are the repo’s class theorems (or standard lemmas those notes already use), and the three corrections to Ace’s wording hold. Two sentences are false as printed: unrestricted affine rescaling of loss, and a strict heat ordering of the optimized OU designs. Both have local repairs. The Lean file typechecks with no `sorry` and only the standard axioms; it covers four finite lemmas, not Theorem U.

`TARGET/code/` is empty. `ITEM.md` cites no shell command, so there is nothing to rerun and no command mismatch. Numeric checks are in `xreview_code/check_claims.py` (all assertions passed).

## Ratings

| ID | Claim | Rating |
|---|---|---|
| C0 | Preamble, lines 1–10 and 14 | CORRECT BUT KNOWN |
| C1 | Theorem U algebra, lines 25–31 | CORRECT BUT KNOWN |
| C2 | Menu scope labels, lines 17–22 | CORRECT |
| C2b | Affine absorption of every rescaling, line 23 | WRONG |
| C3 | Memory threshold, lines 37–41 | CORRECT BUT KNOWN |
| C4 | Sensing joint distribution, purchase test, counterexamples, lines 43–45 | CORRECT BUT KNOWN |
| C5 | Pooling subtraction and CT28 surcharge, line 47 | CORRECT BUT KNOWN |
| C6 | Time-axis layers, line 51 | CORRECT BUT KNOWN |
| C7 | Member-hierarchy widths, line 52 | CORRECT BUT KNOWN |
| C8 | OU value ranking, line 53 | CORRECT BUT KNOWN |
| C8b | Optimized shared heat &lt; optimized local heat, line 53 | WRONG |
| C9 | Splitting product DP and joint cap, line 55 | CORRECT BUT KNOWN |
| C10 | Advantage identity, lines 57–61 | CORRECT BUT KNOWN |
| C11 | Probe value and the no-prior witness, lines 63–69 | CORRECT BUT KNOWN |
| C11b | Attribution to `context/PARKED_H3_H4.md` | UNPROVED-BY-REVIEW |
| C12 | Log score, repair switch, cap recursion, lines 71–73 | CORRECT BUT KNOWN |
| C13 | Survival DP and identified terminal loss, lines 75–81 | CORRECT BUT KNOWN |
| C14 | Viability, copying, measurement, lines 83–87 | CORRECT BUT KNOWN |
| C15 | Three corrections to Ace, lines 89–93 | CORRECT BUT KNOWN |
| L0 | `Design.lean`: 0 sorry, standard axioms | CORRECT |
| N0 | Novelty against repo and literature | CORRECT BUT KNOWN |
| G0 | FULLY GENERAL / RESTRICTS THE CLASS labels | CORRECT, except C2b and C8b |

## Commands and Lean

- Cited commands in `ITEM.md`: none.
- `cd TARGET/lean_work_link && lake env lean GTAO/FinalForm/Design.lean` exited 0. `TARGET/lean/Design.lean` is identical to that file. No `sorry`. `#print axioms` on `finite_cap_optimum`, `restriction_value`, `probe_two_reports`, and `survival_loss_order` reports only `propext`, `Classical.choice`, `Quot.sound`.
- Those four lemmas are true and narrow. `finite_cap_optimum` is existence of a minimizer of \(c+w\ell\) on a finite nonempty risk-feasible set. `restriction_value` compares attained minima on nested sets (`IsLeast`), which is the attained case of menu monotonicity. `probe_two_reports` is branchwise minimization for one two-point signal. `survival_loss_order` is the two-outcome ranking. None of them is the frontier identity, the nine cases, or an unattained infimum.

## C0 — preamble (lines 1–10, 14)

Restatement: choose before the outcome; discard unimplemented plans and plans above the ruin cap; buy a feasible change when the mistakes it removes are worth more than its extra charge; an experiment can be worth buying or worthless; survival can supply a loss and still neither sets the cap nor ranks all survivors; this is a design rule, not a population theorem. A complete policy is a design representation, not a claim that the parts store an explicit table.

Check: this is `repo/CORE.md:1–7` and the design rule at `repo/CORE.md:19` and `repo/CORE.md:37`. The experiment and survival sentences are the H3/H4 cases below. Rating: CORRECT BUT KNOWN.

## C1 — Theorem U (lines 25–31)

Restatement: \(\mathcal F=\{u\in\mathcal U:r_u\le\epsilon\}\), \(J=c+wd\), \(V=\inf_{\mathcal F}J\). A feasible \(u\) is optimal iff \(w(d_u-d_v)\le c_v-c_u\) for every feasible \(v\); the strict reverse makes \(v\) better. A smaller menu has weakly higher value. \(V(\bigcup_m\mathcal F_m)=\inf_m V(\mathcal F_m)\) with \(\inf\varnothing=+\infty\). A legal lottery is an implementation; a binding ex ante cap need not preserve individual feasibility. \(F_\epsilon(x)=\inf\{c_u:u\in\mathcal F,\,d_u\le x\}\) satisfies \(V=\inf_x(F_\epsilon(x)+wx)\) for \(w\ge 0\).

Check: subtract totals to get the pairwise test (`repo/theory/unified-2026-12-05/NOTE.md:27–31`). Menu monotonicity and the union identity are the definition of infimum; overlap of the modes does not matter. Empty value \(+\infty\) is the right extended value. Lottery witness: risks \(0.6\) and \(0\), cap \(0.3\), equal mixture has risk \(0.3\), and the \(0.6\) component is infeasible (`xreview_code/check_claims.py`). Frontier: for \(w\ge 0\) and \(d_u\le x\), \(wd_u\le wx\), so a charge within \(\eta\) of \(F_\epsilon(x)\) has total at most \(F_\epsilon(x)+wx+\eta\); every feasible \(u\) gives \(F_\epsilon(d_u)+wd_u\le J(u)\). A three-point menu gave \(V=2\) on both sides. The identity does not need loss in \([0,1]\); the repo’s writeup at `NOTE.md:13–17` adds that bound for the bit projection, which Theorem U does not use. The algebra uses no derivative, independence, bit price, or attainment. Rating: CORRECT BUT KNOWN (`CORE.md:37`, `NOTE.md:11–31`).

## C2 — menu labels (lines 17–22)

Restatement: information, technology, timing, and composition are parameters of a causal menu (imperfect recall allowed; no free coordinator; no claim that every mechanism exists). A controlled distribution on marked paths restricts the class to evaluable comparisons. An observational marginal is not that distribution. The account is one expected charge, one expected loss, \(w\ge 0\), and one cap.

Check: these are scope statements about the scored problem, and the later corollaries add the hypotheses they need (perfect recall appears only in the cap recursion and in H4). The “FULLY GENERAL” rows do not assert that every corollary holds for every causal build. Rating: CORRECT.

## C2b — affine rescaling (line 23)

Restatement: “An affine rescaling of bounded loss may be absorbed into the stake and an irrelevant additive constant.”

Check: if \(\ell'=\alpha\ell+\beta\) with constants \(\alpha>0\) and \(\beta\), then \(c+w'd'=c+(w'\alpha)\ell+w'\beta\), so the stake \(w'\alpha\) and the constant \(w'\beta\) restore the comparison. For \(\alpha=-1\), plans \((c,d)=(0,0)\) and \((0,1)\) at stake \(1\) rank the first better before the flip and the second better after it. No stake \(w'\ge 0\) on the original loss restores both rankings. The sentence as written is false. Rating: WRONG. Repair: positive scale only.

## C3 — memory (lines 37–41)

Restatement: under one cap-feasible no-store optimum \((c_0,d_0)\) at every stake in question, \(k_u=c_u-c_0\ge 0\), and a stake-independent menu, memory strictly pays iff \(w>\inf_{g_u>0}k_u/g_u\), where \(g_u=d_0-d_u\). Equality at the infimum is not a strict purchase. Without a common baseline, compare the two value functions. With no feasible no-store plan, memory can be compulsory. The comparison prices a store, not necessarily a read.

Check: \(J(u)-J(0)=k_u-wg_u\). For \(k_u\ge 0\), \(w\ge 0\), and \(g_u\le 0\) this is nonnegative. For \(g_u>0\) it is negative iff \(k_u/g_u<w\), and such a ratio exists iff \(w\) exceeds the infimum. At \(w\) equal to a ratio, or equal to an unattained infimum, there is no strict gain. Script: ratios \(\{2,4\}\), stake \(2\) does not strictly pay, stake \(3\) does. The common-baseline hypothesis is necessary: the repo’s pairs \((0,1)\), \((4,0)\) and informed \((1,0.4)\) are strictly profitable only on \(5/3<w<15/2\) (`NOTE.md:109`). The item states that fallback. “Store, not necessarily a read” matches `NOTE.md:105`. Rating: CORRECT BUT KNOWN (`NOTE.md:103–109`, `CORE.md:41`).

## C4 — sensing (lines 43–45)

Restatement: sensor subsets, schedules, and contingent stops are modes; the joint path distribution, with sensor state, in-flight reports, and clock, preserves charge, loss, and ruin, so Theorem U applies to any finite number of slow, noisy, correlated, adaptively read sensors. The closed scalar test needs one exogenous terminal decision, finite actions, no downstream or cap change, and incremental fee \(k\): the value is \(\min_a E[m_a(Y)\mid h]-E[\min_a m_a(Y)\mid h]\ge 0\), and U buys exactly when \(w\) times that gap exceeds \(k\). A report after the only decision saves nothing under those hypotheses. Parity of two fair bits and majority of three BSC copies defeat singleton and orthogonal pricing. The physical stationary program is a different restriction; the fixed-speed XOR premium is not a corollary of subtraction.

Check: \(E\min\le\min E\) is pointwise minimization and is `NOTE.md:39–43`. Strict purchase at \(wv>k\) matches that note’s strict inequality. Parity is `NOTE.md:49`. Majority error \(3e^2-2e^3\), and the gap \(e(1-e)(1-2e)>0\) on \((0,1/2)\), matches `NOTE.md:50`; the script checked \(e\in\{1/10,1/3,49/100\}\). Late information cannot enter the action under the one-decision hypothesis, so the gap is zero. The joint-path sentence is the right representation and is fully general for finite sensor menus; it does not evaluate the optimum. The stationary program with the sensor kept in the latent state is `STEP_03_physical_sensor.md:3–5` and `universal-floor NOTE.md:35`. The strict finite-speed XOR inequality is `NOTE.md:37` and `STEP_06`, not the subtraction algebra. Rating: CORRECT BUT KNOWN. Literature already cited in the repo: Blackwell, Ann. Math. Statist. 24 (1953).

## C5 — sharing (line 47)

Restatement: one acquisition has one path charge. For a common driver, with private total \(nL\), shared total \(S\) before delivery, and a decision-neutral delivery fee \(b\), pooling is strictly better iff \(nL-S>b\). In the upkeep-free power class, CT28 gives \(S=n^{1/\alpha}L\), so the critical surcharge is \((n-n^{1/\alpha})L\). The shared-driver threshold is not that formula with a renamed fee. A costly broadcast of a bit already known can lose to local copies; a hardware discount can win for independent tasks.

Check: the strict comparison is subtraction of the two infima under the stated restrictions. `THEORY.md:125` states \(J^*(nW)=n^{1/\alpha}J^*(W)\) in the upkeep-free power class, and says the homogeneity dies once layer upkeep \(hK\) is present. The item’s “upkeep-free” restriction matches. For \(\alpha=2\), \(n=4\), \(L=1\), \(S=2\) and the gap is \(2\), and \(nL-S\) equals that gap. At \(b\) equal to the gap the totals tie; the strict iff is the previous sentence, so “allowable” is the supremum of strictly favorable fees. The driver threshold \(N>N^*(\rho)\) is `THEORY.md:90` and `THEORY.md:114`, and CT34’s partial minimization is the same `THEORY.md:125`. The two counterexamples are `CORE.md:65–67` and `open-items NOTE.md:45–47` (G5.1–G5.2). Rating: CORRECT BUT KNOWN.

## C6 — time-axis layers (line 51)

Restatement: on ordered prefixes with fee \(h\) per store, remaining optimized charge constant, and best losses \(d_k\), \(J_k-J_{k-1}=h-w(d_{k-1}-d_k)\). Diminishing loss decrements make these differences increase, and the leftmost optimum is the prefix before the first nonnegative difference (or the last prefix if every difference is negative). Without diminishing decrements a later prefix can recover an early deficit.

Check: the difference is the definition of \(J_k=C+kh+wd_k\). If decrements fall and \(w\ge 0\), the differences rise, so once one is nonnegative every later one is too. Telescoping then puts the minimum at the last strict decrease. Script: losses \(1,1/2,1/5,1/10\), \(h=1\), \(w=4\), differences \(-1,-1/5,3/5\), values \(4,3,14/5,17/5\), leftmost minimum at prefix 2. Recovery witness: losses \(0,1/2,-3\), values \(0,1.5,-1\). This is `unified NOTE.md:33` and `open-items NOTE.md:136`, with the one-price test at `open-items NOTE.md:136` (section D.3). Rating: CORRECT BUT KNOWN.

## C7 — member hierarchy (line 52)

Restatement: under finite one-way binary trees, full input support, exact output, no side channel, separable nondecreasing edge-width fees, and no other topology cost, a zero error cap makes U a charge minimization. Across cut \(A\), \(w_A=\lceil\log_2\#\{f(x_A,\cdot)\}\rceil\). Row labels are simultaneously achievable, and
\[
W(D)=\min_{A\sqcup B=D}\big(W(A)+W(B)+k(A,B)+c(A,D,w_A)+c(B,D,w_B)\big)
\]
with singleton cost 0 is the minimum over trees and encoders. Separately, U allows partial minimization at the parent’s interface rather than the sum of stand-alone child optima.

Check: this is TREE-DESIGN at `open-items NOTE.md:21–27`, including the same \(W\), \(k\), and \(c\). Distinct rows must get distinct messages, or one exterior completion errs; representatives compose because equivalence of each child input preserves the exterior row (chain the two equivalences). Induction is the note’s induction. The partial-minimization caveat is `THEORY.md:125` and `open-items NOTE.md:42`. The vocabulary cite is only partly on target: `process/VOCABULARY.md:57–73` separates tracker, layer, store, and level, and three meanings of nesting. It does not define holographic storage. The mathematical claim that the three menus differ is still true, because the three hypothesis lists differ. Rating of the width theorem: CORRECT BUT KNOWN. Literature already named in the note: Kushilevitz and Nisan, *Communication Complexity* (1997).

## C8 — OU values (line 53)

Restatement: for \(s\ge 2\) identical Gaussian OU modes, a sum query, and matched squared error \(0<x\le sv\), the repo frontiers are \(H(x)=k_BT\,a(sv-x)/x\) and \(sH(x)\). U compares \(\inf_x(H+wx)\) with \(\inf_x(sH+wx)\). Both optima are the blind corner up through \(w=k_BTa/(sv)\); above that, shared strictly beats the blind corner.

Check: \(H\) is decreasing and convex on \((0,sv]\). The shared derivative at \(sv\) is \(-k_BTa/(sv)+w\); the local derivative there is \(-k_BTa/v+w\). For \(s\ge 2\) the local onset \(k_BTa/v\) is strictly higher, so both problems stay at \(x=sv\) with value \(w\cdot sv\) up through the shared onset, by convexity. Above it the shared derivative at the corner is positive and the minimum leaves the corner, so shared beats \(w\cdot sv\). The closed forms at `HOLOGRAPHIC_MEMORY_2026-11-22.md:52–68` give shared cost strictly below local cost for every \(w>k_BTa/(sv)\). Posterior sufficiency for every terminal task is `open-items NOTE.md:137`: conditional risks agree when the posteriors agree, and Brier score of the probability vector has excess \(E\|P(T\mid U)-P(T\mid S)\|^2\). Matched decision value does not preserve charge or joint risk; the note says delivery and the cap still have to be checked. Rating of the value ranking and the sufficiency sentence: CORRECT BUT KNOWN.

## C8b — optimized heats (line 53)

Restatement: “at any nonblind local optimum its charge is strictly less than the local charge.”

Check: at a common error the shared heat \(H(x)\) is \(1/s\) of the local heat \(sH(x)\) whenever \(H(x)>0\). That matched-error fact is `HOLOGRAPHIC_MEMORY_2026-11-22.md:68` and `CORE.md:82`. It is not a comparison of the two optimized heats. For \(s=2\), \(k_BTa=v=1\), \(w=2\) (both onsets are \(1/2\) and \(1\), so both optima are nonblind): shared optimum has error \(1\), heat \(1\), total \(3\); local optimum has error \(\sqrt{2}\), heat \(2(\sqrt{2}-1)\approx 0.828\), total \(4\sqrt{2}-2\approx 3.657\). Shared wins on total cost and spends more heat. The same-error reading of the sentence would be true and would finish the proof that shared’s infimum is smaller; the printed sentence does not say “at that same error,” and the optimized-heat reading is false inside the stated class. Rating: WRONG.

## C9 — splitting (line 55)

Restatement: with a finite clock, finite menus, timely local states, product actions, additive stage and terminal costs, no coupling cap, and next marginal \(K_i(\cdot\mid t,s_i,a_i)\) even given the full legal history, local product policies attain the central value. Next records may still be dependent. Extra central hardware is still a charge. Independent blocks that each fail with probability \(1/4\) each clear a cap \(1/3\); the union fails with probability \(7/16>1/3\).

Check: this is G1 at `open-items NOTE.md:11–19`. Terminal additivity, linearity of expectation under the marginal kernels, and a product menu whose minimum splits are the whole argument; restriction of the central menu gives the other inequality. Finite action menus give the minima when the expectations are finite. The cap witness is G5.5 at `open-items NOTE.md:50` and the same fractions at `STEP_04_causal_network.md:15`. Script: \(1-(3/4)^2=7/16>1/3\). Rating: CORRECT BUT KNOWN.

## C10 — acting (lines 57–61)

Restatement: with finite stages, a common initial distribution, stage scores plus a common terminal cost, known controlled kernels, and a baseline continuation after off-baseline actions,
\[
A_t^u(h,a)=E[j_t+V^u_{t+1}\mid h,a]-V^u_t(h),\qquad J(v)-J(u)=E_v\sum_t A_t^u(H_t,a_t).
\]
A negative difference licenses the switch only together with cap feasibility under the candidate. Zero-coupling recovery of the uncontrolled score is before optimization and needs additive drift only.

Check: condition under \(v\), use the common kernel, and telescope. The initial distribution is common, so \(E_v V_0=J(u)\). The average that appears is under \(v\), which is the point of `open-items NOTE.md:140`. The zero-coupling sentence is `CORE.md:31` and `open-items NOTE.md:149`. Holding the hardware fixed does not freeze the state frequencies once actions enter the kernel. Rating: CORRECT BUT KNOWN. Literature: the performance-difference lemma (Kakade and Langford, ICML 2002).

## C11 — probing (lines 63–69)

Restatement: for a prior, a finite menu, a timely noninvasive probe, unchanged feasibility, and extra charge \(k\),
\[
k_*=\min_a EL_\theta(a)-E_Y\min_a E[L_\theta(a)\mid Y],
\]
and U buys strictly iff \(k<k_*\). A signal independent of every downstream cost has value 0. If the probe changes the state, deadline, reserve, or later menu, that change belongs in the kernel. Without a prior, worst cost or worst regret is an extra order, not a uniform-prior feasible set. In the stated witness, \(k_*=\min(p,1-p)/2\). Worst absolute cost is \(1/2\), achieved by the familiar action. Minimax regret is \(\min(k,1/4)\). “No prior, therefore no optimum” and “trying has an intrinsic positive price” both fail on this witness. With no order on futures, the optimum is unspecified.

Check: the scalar \(k_*\) is the one-step value of information; ignoring \(Y\) is legal, so \(k_*\ge 0\). Script: the witness formula matches at \(p\in\{0,1/4,1/2,3/4,1\}\). Worst-case cost: every strategy’s bad-state cost is at least \(1/2\), and familiar meets \(1/2\) in both states, so a probe priced \(k>0\) cannot help that criterion. Regret against the informed specialist: any unprobed mixture that uses the untried action with probability \(s\) has regrets \(((1-s)/2,\,s/2)\), whose average is \(1/4\); probing and then playing the specialist contributes \(k\) in both states. Worst regret is at least that average, hence at least \(\min(k,1/4)\), and both endpoints are achieved. The underlying purchase test is `MATH_ATTACK.md:107` (Howard 1966) and `unified NOTE.md:37–43`. Lines 61–63 of that note are the repair switch, the same algebra on a different decision, not this witness. Rating of the mathematics: CORRECT BUT KNOWN for the value-of-information formula; the witness arithmetic is elementary and checks. Savage, JASA 46 (1951), is the regret criterion.

## C11b — parked file

The item attributes the witness and “the following distinctions” to `context/PARKED_H3_H4.md:3–15`, and says they are not a new experiment theorem on main. That path is not in the repo snapshot and not in this workspace. The arithmetic above does not use the file. The attribution itself is UNPROVED-BY-REVIEW.

## C12 — learning, repair, cap (lines 71–73)

Restatement: under a calibrated finite next truth, an unrestricted log score, and unchanged feasibility, optimal forecasts improve by \(I(X;Z\mid h)\) after a diagnostic. Log loss need not be bounded by 1. With fault probability \(p\), repair charge \(k\), and avoidable staked loss \(g\) exactly on the fault, the switch costs \(\min(k,pg)\); a diagnostic is worth \(\min(k,pg)-E[\min(k,p_Z g)\mid h]\). With perfect recall, additive stage cost, and free tagged lotteries, continuation pairs \((r_y,J_y)\) combine by the report weights, the union is over actions, and the convex hull is taken when mixing is legal. The cap is applied at the root. Identical observations with opposite next bits cannot be predicted below error \(1/2\) in both worlds by one rule.

Check: \(E[-\log q]=H(p)+\mathrm{KL}(p\|q)\) is `unified NOTE.md:55–59`, which already says the identity is Cover and Thomas and that log loss is unbounded on unrestricted forecasts. The repair threshold is `NOTE.md:61`. The hull is `open-items NOTE.md:80–88`, including the warning that renewing the original cap on every branch is a different, worse constraint (their worked renewal costs \(9/16\) against \(7/16\)). The two-world error pair \((s,1-s)\) is `NOTE.md:63`. Rating: CORRECT BUT KNOWN. Literature already named in the repo: Cover and Thomas; Altman, *Constrained Markov Decision Processes* (1999).

## C13 — survival (lines 75–81)

Restatement: to maximize the probability of being alive at a deadline, with ruin absorbing, finite stages and actions, and recall of actual information, put constant charge, \(w=1\), \(\ell=\mathbf 1_{\mathrm{ruin}}\), and a vacuous cap into U. With immediate failure \(p(h,a)\) and sub-probability survival kernel \(K^s\) summing with \(p\) to one,
\[
Q_t(h,a)=p(h,a)+\sum_{h'}K^s(h'\mid h,a)R^*_{t+1}(h'),\qquad R^*_t(h)=\min_a Q_t(h,a),
\]
and \(R^*=0\) on live terminal histories. Attainment gives the minimal risk; the currency cap is feasible iff it is at least that risk, and the recursion does not choose the cap. \(Q_t\) is the loss of the current action under optimal continuation, not a cost to add at every stage. Ranking every terminal lottery by survival, with both outcomes possible, forces one loss \(a\) on every safe point and one \(b>a\) on every ruined point, and \(a+(b-a)r\) represents that ranking. Adding \(\Phi_{t+1}-\Phi_t\) with common initial potential and terminal zero changes the total by a policy-independent constant. Conditional survivals \(1,1/4\) against \(3/5,3/5\) rank A first by the arithmetic mean \(5/8>3/5\) and B first by the geometric mean \(3/5>1/2\).

Check: immediate ruin and later ruin are disjoint, so \(Q\) is the ruin probability of “fail now, else continue optimally.” Finite actions attain the minimum; pasting those actions meets the lower bound by induction. Resource use that changes survival is already inside \(K^s\) or the menu, as the item says. The two-point representation is what `survival_loss_order` checks. The telescope \(\sum(\Phi_{t+1}-\Phi_t)=\Phi_H-\Phi_0\) is zero at the terminal end; padding absorbed paths keeps that end. Script: arithmetic \(5/8>3/5>1/2\). Log of the arithmetic mean preserves order because log is increasing; the average of the logs is the log of the geometric mean and reverses this pair. The joint (risk, cost) recursion in the repo is the richer object at `open-items NOTE.md:80–88`. Non-derivation of the cap is `one-objective NOTE.md:17` and `GROWTH_BRIDGE.md:262–263`. Rating: CORRECT BUT KNOWN. The shaping invariance is Ng, Harada, and Russell, ICML 1999. The arithmetic/geometric reversal is the Kelly / Lewontin–Cohen gap already used in `GROWTH_BRIDGE.md` and LY-1.

## C14 — viability, copying, measurement (lines 83–87)

Restatement: a pass/fail test cannot separate two passes. On a finite mutation graph, keeping viable parents and eventually trying every outgoing edge reaches exactly the viable paths from viable seeds; replacing the only parent at a fork can drop the other branch. Free ignorable options enlarge the menu; an option with upkeep is a different design. Under the stated copying hypotheses the log-abundance ratio converges to \(E\log W_i-E\log W_j\). Ranking by smaller \(J\) needs a separate decreasing map, and the comparison does not create an absent type. On the full intervention grid, fixed nonnegative prices on named axes exist iff unit steps in mean log offspring are constant and nonpositive. The selection sentence stays the untouched conjecture at `README.md:7`. A miss is a cheaper reachable feasible witness past the locked band and meter error, not merely sitting above a loose floor.

Check: `one-objective NOTE.md:5–11` is the pass/fail fact, the graph induction, and the replacement counterexample (parent \(a\) with absorbing children \(b\) and \(c\)). The growth rate is the same note’s line 7 and `CORE.md:5`. The grid iff is `one-objective NOTE.md:13`: the same nonpositive increment at every load, response, and regime; difference for necessity, sum from zero for sufficiency. “Constant” in the item has to be read across those indices, which is what the cited sentence says. Measurement is `CORE.md:112–119`. The conjecture is left untested. Rating: CORRECT BUT KNOWN.

## C15 — corrections (lines 89–93)

Restatement: (1) LY-2 has \(z_A=(1,1)<(2,2)=z_B\), payoffs \(f_A=1-x\), \(f_B=3-5x/2\), and \(\dot x=x(1-x)(2-3x/2)>0\) on \((0,1)\), so \(x\to 1\). A 2–0–1 cycle of invasions cannot be a cycle of scalar ranks. These are two obstructions, and the two-type example does not cycle. (2) Survival and currency-with-a-cap are different objectives. Two sure survivors with different charges are tied by survival and strictly ranked by positive charge; no menu that keeps both can realize both rankings. A worst-case family needs its own aggregator. (3) Parity and the joint cap defeat local greedy design. An optimum, a lower bound, and a search procedure are different objects. U does not prove the physical hypotheses of the cut, heat, and sufficiency theorems.

Check: \(f_B-f_A=2-3x/2\ge 1/2\) on \([0,1]\), so the replicator field is positive on \((0,1)\) and the only limit point is \(1\). This is LY-2 at `GENERAL_FORM.md:79`, including the invasion gap \(2\). The 2–0–1 scores give a strict invasion against each resident self-score \(1\), which is the cycle at `GENERAL_FORM.md:81`. Two sure survivors with charges \(0<1\) are tied by \(R=0\) and ordered by \(J\). Restricting a menu cannot change the pairwise order of plans that remain, so one objective cannot implement both rankings by a menu edit. Parity is C4; the joint cap is C9; the bound-versus-optimum distinction is `unified NOTE.md:7` and `NOTE.md:19–23`. Rating: CORRECT BUT KNOWN. This is the right correction of judgment item 1’s phrase “a particular feasible set”: H3’s worst-case order and H4’s survival loss change the objective as well as the menu. The repo already separates those objectives (`CORE.md:1–6`, `GENERAL_FORM.md:79–87`).

## Generality labels

The FULLY GENERAL rows on lines 17–20, 31, 43, and 85 match the objects they govern: menu parameters, the infimum algebra once scores exist, finite joint sensor paths, and a binary pass/fail predicate. They do not silently extend CT28, the OU frontier, the exact tree, or the product DP.

The RESTRICTS THE CLASS rows match the hypotheses actually used, including the common memory baseline, the one-decision sensor test, decision-neutral delivery, diminishing layer decrements, exact binary trees, the Gaussian sum query, product marginals, the advantage hypotheses, the noninvasive probe, the log-score and repair hypotheses, the survival DP’s finite recalled controller, the copying hypotheses, and the grid. C2b is an absorption claim that is false for a negative scale. C8b is false inside the class the paragraph already restricts to.

Two labels are slightly easy to over-read and do not need a mathematical change. “No bound on the number” of sensors means any finite number. “Constant” unit effects on the grid means constant across loads, responses, regimes, and position, as in `one-objective NOTE.md:13`.

## Novelty

Theorem U is `CORE.md:19,37` and `unified NOTE.md:11–31`. Memory, sensors, layers, sharing, hierarchy, splitting, acting, repair, and the cap recursion are the design-rule ledger `CORE.md:75–86` and `open-items NOTE.md` sections G, A, and D. The OU ranking is Proposition M-sum. The selection counterexamples are LY-2 and the cycle paragraph. The value of information, the performance-difference lemma, potential shaping, Brier sufficiency, minimax regret, and arithmetic-versus-geometric survival are standard and already used, or explicitly cited, in the repo. The item is a faithful packaging of that material against Ace’s “one feasible set” wording, plus the survival-only Bellman specialization and the small regret witness. It does not establish a new general theorem beyond that packaging. N0: CORRECT BUT KNOWN.

## Fixes required

1. Line 23: state the absorption for a positive scale \(\alpha>0\) and a constant intercept. A negative scale reverses the loss ranking and cannot be undone by a stake \(w\ge 0\).
2. Line 53: delete the claim that the shared optimum’s heat is strictly below the local optimum’s heat. Replace it with the matched-error fact: at each common sum error \(x\in(0,sv)\), shared heat is \(H(x)\) and local heat is \(sH(x)\). From that inequality, any nonblind local error is a shared plan with the same loss and strictly less heat, so the shared infimum is strictly smaller; the blind-corner derivative already covers the stakes at which the local optimum is still the corner. Counterexample to the printed heat claim: \(s=2\), \(k_BTa=v=1\), \(w=2\), heats \(1>2(\sqrt{2}-1)\), totals \(3<4\sqrt{2}-2\).
3. Lines 67 and 79: `context/PARKED_H3_H4.md` is not in the repo at `e5eb122`. Keep the witness arithmetic, which is self-contained, and drop the dangling attribution or point at a file that is actually in the tree.
4. Line 49: `process/VOCABULARY.md:57–73` supports “layer is not an org-chart level” and three meanings of nesting. Cite `HOLOGRAPHIC_MEMORY_2026-11-22.md:52–70` for the storage menu, which those vocabulary lines do not define.
