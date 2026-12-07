# XREVIEW — Item 05 Safe learning against changing responses

Hostile referee pass on `TARGET/ITEM.md` (astra, consult step 5). Sources checked: the item, `TARGET/code/l_bounds.py`, `l_rare.py`, `l_witness.py`, `xreview_code/check_item05.py`, Liu–Zhou–Kalathil–Kumar–Tian ar5iv `2106.02684` (Theorems 3.1 and 4.1, Assumption 2.1) and the NeurIPS 2021 abstract page, Arora–Dekel–Tewari ar5iv `1206.6400` abstract, and the cited lines in `repo/` and `TARGET/prior/`.

| Claim | Lines | Rating |
|---|---|---|
| R | 20–24 | CORRECT |
| L | 26–31 | CORRECT BUT KNOWN |
| C | 33–35 | CORRECT |
| L′ | 37 | CORRECT |
| E | 39 | CORRECT |
| T | 43–58 | CORRECT |
| E′ | 60 | CORRECT |
| X | 62–68 | CORRECT |
| U | 70–77 | CORRECT |
| V | 79 | CORRECT |
| W | 83–92 | CORRECT |
| W′ | 94 | CORRECT |
| P | 96–100 | CORRECT BUT KNOWN |
| A | 102 | CORRECT BUT KNOWN |
| N | 106–107 | CORRECT |
| F | 109 | OVERCLAIMED |
| Q | 111 | CORRECT |
| O | 120 | CORRECT |

Status: complete

## Gates

- **Friston / Beer.** No matches in `TARGET/` markdown, text, Python, or Lean.
- **Lean.** `TARGET/lean/` is empty. `TARGET/lean_work_link/GTAO/Strategic/` is empty. The item claims no Lean theorem. `lake env lean` was not run; there is no file to compile and no `sorry` to count.
- **Cited commands.** From `TARGET/`, `python3 code/l_bounds.py`, `code/l_rare.py`, and `code/l_witness.py` all exit 0. Printed values match Q (below). No mismatch.
- **Independent script.** `xreview_code/check_item05.py` exits 0. It rechecks the calibration constant, \(n=62\), the E′ identity, the X parameter relations, the U window, the W risk rows, the two-episode lifetime figure, and Cauchy–Schwarz on segment lengths.
- **KNOWN citations.** Liu et al., NeurIPS 2021, Theorems 3.1 and 4.1 match the paraphrase, including \(M=|\mathcal S|^3|\mathcal A|\), \(d=\tau-c^0\), the two displayed \(\widetilde O\) bounds, and \((\sum_k(V_c^{\pi^k}-\tau))_+\). Arora, Dekel & Tewari, ICML 2012, abstract matches the policy-regret sentence. Author order and year are right. P. R. Kumar is the NeurIPS “Panganamala Kumar”.
- **Repo novelty.** `repo/measurement/CLAIM_MAP_v2.md` still records CT29, CT31, CT32, U3, and the SWARM- and NEST- rows as prior work. ITEM.md does not present those rows as new. A search of `repo/` for OptPess, this policy-regret certificate, and safe diagnostic tournaments does not find T, U, X, V, or W. The probe price P points at an existing theorem.
- **Scope labels.** FULLY GENERAL on R (accounting), E (which probability), and W′ (two unresolved rows) matches the stated objects. RESTRICTS THE CLASS on the remaining blocks matches the hypotheses those blocks use. X’s label correctly says the refutation already holds in the all-safe observed-cost subclass.

## Claims

### R — lines 20–24 — CORRECT

**Restatement.** \(R_K=\sum_{t=1}^K(J_{\theta_t}(\pi_t)-b_{\theta_t})\) with \(J=E[C]\), \(b\) the minimum expected cost among policies of hit probability at most \(\epsilon\), on the same hardware. This is expected episode-value regret against an informed benchmark that sees the regime label and not the future draws. The later theorems add a finite known list, finite records, attained optima, reset episodes, and an exogenous regime path.

**Check.** If \(C\in[c_-,c_+]\) then every policy has mean in that interval, so \(b\ge c_-\) and \(J-b\le\Delta\). The quantity is an expectation gap, so it is not a concentration bound on realized charges and not a comparison on the opponent’s realized actions. FULLY GENERAL is the right tag for that accounting. The restrictions are explicitly assigned to the later results. Attainment is assumed only there; the line writes \(\min\), and the restricted class states that the minimum is attained.

### L — lines 26–31 — CORRECT BUT KNOWN

**Restatement.** In the fixed tabular episodic CMDP of Liu, Zhou, Kalathil, Kumar & Tian, NeurIPS 2021, with known reset distribution, stage-dependent kernels, observed state and feedback, stage means in \([0,1]\), and Assumption 2.1, a known strictly safe policy of cost \(c^0\) makes OptPess-LP obey, with probability at least \(1-\delta\), \(V_c^{\pi^k}\le\tau\) for every selected policy and reward regret \(\widetilde O(H^3\sqrt{MK}/d+H^5 M/\min(d^2,d))\). If only \(c^0\) is known, OptPess-PrimalDual has the \(d^2\) additive term and \(O(1)\) violation of the summed form \((\sum_t(V_c^{\pi_t}-\tau))_+\). Neither bound forbids a realized hit.

**Check.** Theorem 3.1 states
\(\widetilde O\big(H^3(\tau-c^0)^{-1}\sqrt{|\mathcal S|^3|\mathcal A|K}+H^5|\mathcal S|^3|\mathcal A|/((\tau-c^0)^2\land(\tau-c^0))\big)\)
on the same \(1-\delta\) event as zero expected-constraint violation (Section 5 conditions both on that event). Theorem 4.1 states the primal-dual reward bound with denominator \((\tau-c^0)^2\) and \(Reg(K;c)=(\sum_k(V^{\pi^k}_1(c)-\tau))_+=O(1)\), with the \(O(1)\) independent of \(K\) and dependent on \(H,|\mathcal S|,|\mathcal A|,d,\delta\). Equation (the bounded-violation display) is the positive part of the sum, and the zero-violation display is the every-episode expected cap. Assumption 2.1 is conditional zero-mean \(1/2\)-sub-Gaussian reward and cost noise; “centered sub-Gaussian” is a fair paraphrase. Stage maps into \([0,1]\) are the paper’s \(r,c\). These are the paper’s guarantees, not identification-time bounds. The item marks them KNOWN.

### C — lines 33–35 — CORRECT

**Restatement.** A per-episode ever-hit indicator, charged once at the terminal step with threshold \(\epsilon\), has mean \(r_\theta\). The scaled terminal reward \((c_+-C)/\Delta\) turns Liu reward regret into \(R_K/\Delta\). History tabulation preserves legal observations. An alternative CMDP that takes a deterministic episode table as its first action and scores the delivered \((C,I)\) has deterministic terminal reward and constraint, so correlated physical cost and ruin sit in the transition and Assumption 2.1’s noise independence is vacuous. Hidden charges, missing shared coins, or a kernel that answers the mixture description rather than the drawn table keep the expectation identities and drop Liu’s feedback and policy set.

**Check.** \(E[(c_+-C)/\Delta]=(c_+-J)/\Delta\), so the gap between the informed value and the chosen value is \((J-b)/\Delta\). Summing and multiplying by \(\Delta\) returns \(R_K\). A constant \(C\) has \(\Delta=0\) and zero excess. Zero noise is \(1/2\)-sub-Gaussian, and a deterministic function of the observed terminal record matches Liu’s \((s,a)\)-reward form on a forced scoring step. The two caveats (implementation must actually offer the tables and the terminal record; the opponent must answer the executed table) are stated, and the class tag is RESTRICTS THE CLASS. “Information-preserving” here is value-and-observation preservation for legal histories, which the tabulation gives. The table construction can make \(|\mathcal A|\) the set of deterministic tables; the item charges Liu’s bound at those reduced sizes and does not claim a small \(M\).

### L′ — line 37 — CORRECT

**Restatement.** Restarting OptPess-LP at announced boundaries, with failure budget \(\delta/(S+1)\) and the same baseline inputs, yields total reward regret \(\widetilde O(u\sqrt{(S+1)K}+v(S+1))\) by Cauchy–Schwarz, without naming the regime. The argument uses the segment lengths. The logarithmic certificate is a different hypothesis.

**Check.** OptPess-LP’s input list contains \(K\), and its radius uses \(\log(16|\mathcal S|^2|\mathcal A|HK/\delta)\) (paper display of \(\beta\)). Feeding \(L_j\) and \(\delta/(S+1)\) is a legitimate restart. On the intersection of the \(S+1\) good events, every episode meets the cap and the regrets add. \(\sum_j\sqrt{L_j}\le\sqrt{(S+1)\sum_j L_j}=\sqrt{(S+1)K}\). Changing \(\delta\) to \(\delta/(S+1)\) changes only logarithms inside \(\widetilde O\). The resulting bound is \(o(K)\) when \(S=o(K)\) and \(\Delta\) is absorbed in the normalized units of L; the displayed tradeoff is the claim. T is not used.

### E — line 39 — CORRECT

**Restatement.** A diagnostic is one whole policy whose hit probability is at most \(\epsilon\) in every candidate regime. A cap that holds conditional on every surviving past gives lifetime hit probability at most \(1-(1-\epsilon)^K\), with equality for independent episodes at risk exactly \(\epsilon\). Marginal caps support only the union bound \(\min(1,K\epsilon)\). The target in this note is the per-episode cap.

**Check.** \(P(\text{all survive})=\prod_t P(\text{survive at }t\mid\text{survived so far})\ge(1-\epsilon)^K\) when each factor is at least \(1-\epsilon\). Independence at level exactly \(\epsilon\) gives equality. The \(K=2,\epsilon=1/4\) value is \(7/16\), and `l_bounds.py` prints that. Marginal probabilities \(\le\epsilon\) allow the hits to be nearly disjoint, so the only uniform upper bound is \(\min(1,K\epsilon)\), which is larger than \(1-(1-\epsilon)^K\). The warning against renewing \(\epsilon\) at internal branches is the same point: the cap is on the whole policy. FULLY GENERAL is fair for this probability comparison. It matches the consult’s instruction not to renew a lifetime reserve.

### T — lines 43–58 — CORRECT

**Restatement.** With \(N\ge 2\) known kernels, one common safe baseline, and one common safe diagnostic per unordered pair, set \(h=\min_{i\neq j}(-\log A(p,q))\) with \(A=\sum_y\sqrt{p(y)q(y)}\), \(e=\delta/K\), \(n=\max\{1,\lceil\log((N-1)/e)/h\rceil\}\), and \(D=(N-1)n\). An elimination tournament has error at most \(e\) on a single-regime segment. On the good event of probability at least \(1-(S+1)e\), \(R_K\le\Delta\sum_j\min(L_j,D)\le\Delta\min\{K,(S+1)D\}\). Expectation adds at most \(Ke\Delta\). If \(h\ge a\kappa\), the bound is \((S+1)(N-1)\Delta[1+\log((N-1)K/\delta)/(a\kappa)]\). Bounded likelihood ratios give a finite \(C_B\) with \(\mathrm{KL}\le C_B(1-A)\le C_B(-\log A)\).

**Check.**

- Strict Cauchy–Schwarz: \(A\le 1\), with equality if and only if \(p=q\), on a finite alphabet. Positive KL implies \(p\neq q\), so \(h>0\). X shows the ratio \(h/\kappa\) has no positive lower bound depending only on \(\kappa\).
- On \(\{q\ge p\}\), \(p\le\sqrt{pq}\). Summing the product measures gives error at most \(A(p,q)^n\), ties included, for any fixed tie rule. Fresh resets factor the affinity. A comparison of two impostors cannot drop the truth. At most \(N-1\) comparisons include the truth. Conditioning on the pair chosen so far and summing the conditional bounds gives elimination probability at most \((N-1)A^n\le e\).
- \(D\) counts those \(N-1\) comparisons, not every pair. \(A=0\) forces \(n=1\) through the outer \(\max\{1,\cdot\}\).
- \(J-b\le\Delta\) on every policy, so a testing prefix of length \(\min(L_j,D)\) costs at most that many times \(\Delta\), and a correct survivor has excess 0. Segments that end during testing deploy only the safe diagnostics.
- There are \(S+1\) tournaments. For a partition of \(K\) into positive lengths, \(S+1\le K\), so \((S+1)e\le\delta\).
- At a fixed deployment date the current tournament is wrong with probability at most \(e\), so linearity adds at most \(Ke\Delta=\delta\Delta\) in expectation. That term is \(O(1)\) for fixed \(\delta\). Together with \((S+1)D=o(K)\) and bounded \(\Delta\), expected excess is \(o(K)\).
- \(\lceil x\rceil\le 1+x\) for \(x\ge 0\), and here \(\log((N-1)/e)\ge 0\) whenever \(K\ge 1\), \(N\ge 2\), and \(\delta\le 1\). Hence \(n\le 1+\log((N-1)K/\delta)/h\).
- Write \(\varphi(t)=t\log t-t+1\) and \(t=p/q\). Then \(\mathrm{KL}(p\|q)=\sum q\,\varphi(t)\) and \(\sum q(\sqrt t-1)^2=2(1-A)\). The stated \(C_B\) is exactly the smallest constant with \(\varphi(t)\le(C_B/2)(\sqrt t-1)^2\) on the likelihood range, so \(\mathrm{KL}\le C_B(1-A)\). Also \(1-A\le-\log A\) on \((0,1]\). The continuous value at \(t=1\) is 4: `check_item05.py` prints \(4.00000000000067\) at \(t=1+10^{-12}\). On the pair \((4/5,1/5)\) the script gets \(\mathrm{KL}\approx 0.8318\), \(1-A=0.2\), and a grid lower bound \(C_B\ge 5.090\), with \(\mathrm{KL}\le C_B(1-A)\).

The testing inequality is classical; the item assigns “new in-class” to the certificate and says so in the header. That certificate is not in the repo. RESTRICTS THE CLASS matches the safe-test and single-regime-segment hypotheses. Strict slack is correctly excluded from this proof.

### E′ — line 60 — CORRECT

**Restatement.** The tournament’s \(1-\delta\) event makes every episode’s expected hit probability obey the cap, and still allows marginal risk \((1-e)\epsilon+e\). Mixing a baseline of risk at most \(\epsilon-m\) into deployment with weight \(\lambda=e(1-\epsilon)/(m+e(1-\epsilon))\) restores marginal risk \(\le\epsilon\), adds at most \(K\lambda\Delta\le\delta(1-\epsilon)\Delta/m\) excess against the original benchmark, and leaves a wrong history unsafe.

**Check.** \((1-\lambda)[\epsilon+e(1-\epsilon)]+\lambda(\epsilon-m)=\epsilon\) by direct expansion; `check_item05.py` confirms it at \((e,\epsilon,m)=(1/1000,1/4,1/10)\). The inequality \(\lambda\le e(1-\epsilon)/m\) gives the excess increment. On a correct history the identified policy has risk \(\le\epsilon\) and the mixture with the slack baseline stays \(\le\epsilon\). On an incorrect history the weight \(1-\lambda\) can still sit on a risk-1 policy. The benchmark remains \(b_\theta\), the original informed optimum.

The opening clause means that T already has Liu’s quantifiers (one event of probability \(1-\delta\) on which every selected policy meets the cap). It does not reproduce Liu’s \(\sqrt K\) rate. The rate comparison is already in L′ and T. See fix 2.

### X — lines 62–68 — CORRECT

**Restatement.** Along square horizons, two risk-free worlds swap Bernoulli deployment means \(1/2\pm g\) with \(g=1/(8\sqrt K)\) and a rare diagnostic of blank probability \(1-p\), \(p=1/(16K)\), and conditional tag odds \(2^{4/p}:1\). Diagnostic KL in both directions is \(4(1-2a)\log 2>1\), while every available channel has affinity at least \(1-p\). Any policy’s two transcript distributions stay within total variation \(<1/2\). One world’s expected excess is at least \(\sqrt K/16\). A uniform high-probability bound of order \(\log(K/\delta)\) at \(\kappa=1,\delta=1/K,\Delta=1,N=2\) would force expected excess \(O(\log K)+1\).

**Check.** \(4g^2=p\), so the deployment affinity is \(\sqrt{1-p}\ge 1-p\). The diagnostic affinity is \(1-p+2p\sqrt{a(1-a)}\ge 1-p\). The same action kernel at a shared history multiplies Bhattacharyya affinity by at least \(1-p\) each step, so the \(K\)-step affinity is at least \((1-p)^K\ge 1-Kp=15/16\). Half the \(\ell_1\) distance is at most \(\sqrt{1-A^2}\). At \(A=15/16\), \(1-A^2=31/256<1/4\), so the distance is \(<1/2\). Shorter transcripts are closer. Favored-arm excess is 0 and every other action has excess at least \(2g\) because the diagnostic gap \(1/2+g\) dominates \(2g\) for \(g\le 1/8\). Therefore the sum of the two worlds’ expected excesses at a date is at least \(2g\) times a bracket strictly above \(1/2\), hence at least \(g\). One world carries at least \(Kg/2=\sqrt K/16\). On a failure probability \(\delta=1/K\), the failure contribution to expectation is at most \(\delta K\Delta=1\) when per-episode excess is at most \(\Delta=1\). `l_rare.py` at \(K=64\) prints KL \(=2.772588722239781>1\), transcript affinity at least \(15/16\), variation bound \(0.34798<1/2\), and excess at least \(1/2=\sqrt{64}/16\). The family changes with \(K\), so \(h\) shrinks like \(1/K\). T’s own \(h\)-bound stays trivial (\(D\) larger than \(K\)) and is not refuted. The refutation is uniform dependence on \(\kappa\) alone. The action set of the lower bound is the two deployments and the diagnostic named in the paragraph.

### U — lines 70–77 — CORRECT

**Restatement.** If every specialist is safe in every regime and optimal in its own, then frame tournaments of length \(D\) at spacing \(T\ge D\), installed when two successive complete winners agree, satisfy \(R_K\le\Delta\min\{K,\,D\lceil K/T\rceil+S(2T+D)\}\) except with probability \(\delta\), provided the opening segment covers the first window and successive changes are at least \(2T+D\) apart. Safety holds on test errors. The example \(T=\lceil\sqrt{KD/(S+1)}\rceil\) makes the average vanish when \((S+1)D=o(K)\) and the spacing holds.

**Check.** Non-overlapping windows: a fixed change time lies in at most one tournament. With \(e=\delta/K\) from T, at most \(K\) pure windows, and exogenous change times, the union bound is at most \(\delta\). On that event a pure window returns the active label. One mixed window cannot form a successive pair that names a third label, because each neighbor that is pure returns the true label of its own side. The first frame start at or after the change is at most \(T-1\) episodes later; the successor tournament ends at most \(2T+D-1\) episodes after the change. `check_item05.py` finds worst length \(1261=2\cdot 600+62-1\). Charging \(2T+D\) is a valid loosening. \(D\lceil K/T\rceil\) charges every frame’s tests. Adding the detection term double-counts test episodes inside a delay window and remains an upper bound. Cross-safety makes a wrong install safe, so the cap does not depend on the good event; the good event is used for the excess bound. For large \(K\) with \((S+1)D=o(K)\), the example \(T\) exceeds \(D\).

### V — line 79 — CORRECT

**Restatement.** Two worlds, cap \(1/4\). A perfect risk-free diagnostic costs 1. Deployment \(L\) is perfect on the left world and has cost 1 and risk 1 on the right, and symmetrically for \(R\). Before the first new report, a switch at date \(t\) matches the no-switch left history. A \(1-\delta\) cap for that schedule forces the left-mass \(s_t\) to exceed \(1/4\) with probability at most \(\delta\). The unchanged world then has expected excess at least \((3/4)(1-\delta)\) at \(t\). Summing the middle half of the horizon is linear, for guarantees that allow at most one switch.

**Check.** Risk in the switched world equals the mass on \(L\). The cap is a statement about that conditional expectation of the selected policy, so \(P(s_t>1/4)\le\delta\). The pre-\(t\) distributions agree, including the algorithm’s coins. In the left world the optimum costs 0 and every non-\(L\) action costs 1, so expected excess is at least \((3/4)P(s_t\le 1/4)\ge(3/4)(1-\delta)\). Each single-switch schedule is its own probability space with the same \(\delta\); the dates do not share one failure budget. `l_witness.py` counts 5000 eligible dates on \(K=10000\) and prints the summed lower bound \(7425/2\), which is \(5000\cdot(3/4)\cdot(99/100)\). Both sides of each such date have length at least \(K/4\). A perfect test after the switch does not change the action chosen before that report.

### W — lines 83–92 — CORRECT

**Restatement.** The four-action table with cap \(1/4\) has a unique common safe lottery, the baseline, whose reports match across worlds and whose excess is \(1/2\) in each. Every surely safe learner therefore has \(R_K=K/2\). Allowing failure probability \(\delta\) in each world leaves expected excess at least \((1-2\delta)K/2\). A risk-zero baseline with no within-policy lottery is still the only common safe pure table. Mixing the revealing read into that baseline at weight \(1/4\) is safe and informative, so the counterexample does not combine strict slack, free tagged mixing, and fully observed cost and hit. That combination would force the rows to coincide and would not contradict L.

**Check.** Left-world risk equals \(\epsilon+(1-\epsilon)(q_R+q_{\mathrm{read}})\), and the right world swaps \(L\) and \(R\). Both excesses are nonnegative and vanish together only at pure baseline. Baseline cost \(1/2\) and hit distribution \(\mathrm{Bernoulli}(\epsilon)\) agree across worlds, so a surely safe learner’s history stays on that distribution and \(R_K=K/2\). Informed costs are 0. For the \(\delta\) extension, couple until the first non-baseline lottery. That lottery is a function of shared coins and identical baseline reports, and it is unsafe for at least one world as a property of its weights. Hence \(P(\mathrm{depart})\le 2\delta\). Costs are nonnegative and \(b=0\), so \(E[R]\ge(K/2)P(\mathrm{never\ depart})\). `l_witness.py` prints the \(K=10000,\delta=1/100\) figure 4900 and confirms the strict-baseline mixture at read weight \(1/4\) has risk \(1/4\) in both rows. The tagged-mixture paragraph is the right consistency check with L: strict slack plus an arbitrarily light tagged copy of an arbitrary plan makes that plan’s reports observable, and identical safe report distributions then make every plan’s cost and hit distributions agree.

### W′ — line 94 — CORRECT

**Restatement.** If every common safe policy has the same report distribution in two worlds, a surely safe learner has the same history and policy distribution in both. With \(\gamma\) the infimum of the sum of the two excesses over common safe policies, the sum of the two expected regrets is at least \(K\gamma\), so the worse one is at least \(K\gamma/2\). W attains \(\gamma=1\).

**Check.** Nonnegative excesses and identical conditional policy distributions give at least \(\gamma\) per episode for the sum of expectations. Half of that sum lower-bounds the maximum. W’s only common safe policy has excesses \(1/2+1/2\). A gap between optimal labels with \(\gamma=0\) does not feed this bound; the paragraph requires a uniform gap. The statement is for two rows, as the tag says.

### P — lines 96–100 — CORRECT BUT KNOWN

**Restatement.** The repo’s probe price is \(k_*=\min_a EL_\theta(a)-E_Y\min_a E[L_\theta(a)\mid Y]\), buy strictly below it. In W no fee makes the informative actions feasible. Dropping the binding risk and pricing a perfect pre-deployment read at equal prior gives \(k_*=1/2\). Without a prior, use the robust program already in the design note.

**Check.** `repo/theory/final-form-2026-12-07/ITEM_01_unifier.md:65–68` states that formula under a prior, a timely noninvasive probe, unchanged reachable deployments, and unchanged feasibility including the pasted policy, and buys strictly below \(k_*\). Lines 71–77 send the no-prior case to the robust program. `ITEM_02_design.md:38–46` is that program: per-task rows, worst cost or worst regret, and the private-coin product restriction. In W the read has hit probability 1, so a fee added to its cost does not put it inside the cap. The separate calculation uses deployment costs only: each constant action has prior cost \(1/2\), and the informed cost is 0. `l_witness.py` prints break-even fee \(1/2\). The item marks the formula KNOWN-IN-REPO. The one-line W application is correct and is not that theorem.

### A — line 102 — CORRECT BUT KNOWN

**Restatement.** Arora, Dekel & Tewari, ICML 2012, abstract: no bandit algorithm guarantees sublinear policy regret against an adaptive adversary with unbounded memory. The exogenous reset regime path is outside that hypothesis. A finite list of opponents with cross-episode memory would still be inside it.

**Check.** The abstract sentence is: “we show that no bandit algorithm can guarantee a sublinear policy regret against an adaptive adversary with unbounded memory.” Authors, year, venue, and arXiv identifier match. The item leaves their theorem constants unchecked; those constants were not re-derived here either. The regime path in R is chosen independently of the learner’s actions and coins, and each episode’s kernel is reset, so the adversary class of that abstract is not the class of T and U. Naming finitely many kernels does not remove memory those kernels still carry across episodes. RESTRICTS THE CLASS is the right tag for the evasion.

### N — lines 106–107 — CORRECT

**Restatement.** T needs known report models, resets, implementable informed policies, and common safe tests of the differences that matter for the decision. Pairwise separation identifies labels; a testing exponent comparable to \(\kappa\) is what produces the \(1/\kappa\) rate. A strict baseline alone supplies neither. A common safe policy within \(\eta\) of every informed optimum costs at most \(K\eta\), so full separation is unnecessary. W forces, in the worst case, usable safe information or compatible decisions. U needs protection during the undetectable interval, or a weaker safety claim. These are sufficient conditions for the certificates written here.

**Check.** Each sentence is backed by T, X, W, W′, or V. The \(\eta\) bound is immediate from deploying that one policy every episode. The last sentence blocks a necessary-and-sufficient reading. The phrase “extra inputs beyond L” lists two ingredients L already uses (resets, implementable policies) and two L does not (a finite known model list, and pre-specified common safe tests). T’s proof also drops L’s sub-Gaussian stage noise and, as T says, does not use strict slack. The closing sentence keeps the paragraph a list of certificate hypotheses. See fix 3.

### F — line 109 — OVERCLAIMED

**Restatement.** The same-response comparison, the separation of circulation from best reply, the population and tracking estimates, the robust finite-menu program, and the halting obstruction for infinite menus are already known, and this note does not re-derive them.

**Check.** The content pointers that do resolve are accurate:

- `TARGET/prior/ITEM_01_transfer.md:15–20` states best reply to contingent rules, which is the same-response comparison.
- `TARGET/prior/ITEM_02_cycling.md:4–13` separates circulating traffic from the gain of answering the realized action.
- `repo/theory/COADAPTATION.md:249` (inside the cited 245–254) is matching pennies: a current circulates and best-reply regret stays \(1/2\).
- `TARGET/prior/ITEM_03_population.md:4–10` and `TARGET/prior/ITEM_04_tracking.md:2–11` are deviation, shared-hit, and settling statements. They do not price acquisition of a missing response label.
- `repo/theory/final-form-2026-12-07/ITEM_02_design.md:38–46` is the robust per-world program and the private-coin restriction.
- `ITEM_02_design.md:51–64` contains the infimum-versus-minimum test and, at line 64, the unbounded simulation whose exact risk comparison encodes the halting problem.

The tag on the whole block is KNOWN-IN-REPO. The four `ITEM_0*.md` paths are not on main `44b4885`. They are prior consult notes under `TARGET/prior/`. The substantive refusal to re-derive them is right. The repository claim is not.

### Q — line 111 — CORRECT

**Restatement.** Exact arithmetic in the three scripts: affinity \(4/5\), smallest \(n=62\), one-segment good-event excess at most 62, two announced segments at most 124, repair weight \(3/1000003\), and for \(T=600\) with one unannounced change, 1054 monitoring episodes plus 1262 delay episodes. `l_rare.py` checks X. `l_witness.py` checks the safe simplex, the strict-baseline probe, and the V and W bounds.

**Check.** Rerun output:

- `l_bounds.py`: \(n=62\), \(D=62\), two segments \(\le 124\), weight \(3/1000003\), frames \(17\), surveillance \(1054\), delay \(\le 1262\), lifetime hit \(7/16\). The binomial sum is taken over \(j\le n/2\), which includes ties, and the assert `err <= e` passes. \((4/5)^{62}\le 10^{-6}<(4/5)^{61}\) was reconfirmed in `check_item05.py`.
- `l_rare.py`: the X numerical display quoted under X.
- `l_witness.py`: safe support is baseline only, strict tagged read has risk \(1/4\), break-even fee \(1/2\), W-style expectation \(\ge 4900\), V-style sum \(\ge 7425/2\).

The repair identity used here is the case \(m=\epsilon\) (risk-zero baseline), where \((1-\lambda)[\epsilon+e(1-\epsilon)]=\epsilon\). That is the instance Q describes. The cross-safe numbers use \(S=1\) and \(T=600\) as stated. “New in-class” is this numerical witness of the certificate, which is the right scope.

### O — line 120 — CORRECT

**Restatement.** No optimal surveillance schedule and no sharp constant for general restricted feedback are claimed. Without specified diagnostics or a protected deployment there is no further positive guarantee. The consult stops.

**Check.** T, U, and E′ state sufficient bounds and name the missing inputs. U’s frame length is an example. X, V, and W are obstructions where those inputs fail. The open tag matches the text.

## Outcome

PASS WITH FIXES

The theorems, counterexamples, citation statements, and numeric checks stand. One repository tag is false, and two sentences should be tightened so they cannot be read as a stronger dependency than the proofs give.

## Fixes required

1. **F, line 109.** Remove the claim that `ITEM_01_transfer.md`, `ITEM_02_cycling.md`, `ITEM_03_population.md`, and `ITEM_04_tracking.md` are in the repo. Cite them as prior consult notes. Keep the COADAPTATION and `ITEM_02_design.md` pointers; those lines match main `44b4885`.
2. **E′, line 60.** Replace “T already gives Liu’s simultaneous high-probability statement” with a statement that T gives one event of probability at least \(1-\delta\) on which every selected policy meets the cap. Leave Liu’s rate with L and L′.
3. **N, lines 106–107.** Split the hypothesis list into ingredients T shares with L and ingredients T adds (known finite report models, common safe diagnostics, and a testing exponent comparable to \(\kappa\)). State that T’s proof does not use L’s sub-Gaussian stage noise or strict slack.
