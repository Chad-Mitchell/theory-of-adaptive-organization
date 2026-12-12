# Cross-scale antifragility: when fragile parts lower the whole's cost

*Saturday 12 December 2026. Two referee passes on the same day (a focused model pass and a separate literature audit), folded here with their check scripts. A self-check, not an independent review. The hypothesis sentence is unchanged. `THEORY.md` and the locked T43 files are not edited.*

Labels: **PROVED (in-model)** (proved inside the model stated here), **KNOWN** (published and credited, only for what that source states), **FALSE** (a stated claim that a counterexample or proof refutes), **OPEN** (not derived or not measured). Confidence figures are judgments about the stated claims, not statistical intervals.

## 1. The result in one paragraph

Scale alone does not make a whole antifragile. A whole gains from the variance and failure of its parts only through a **capture channel**: a part's good draw must be copied into the whole in time, the shocks must be at least partly decorrelated, and each rebuild must cost less than a definite fraction of a captured discovery. Inside that model the cost of judgment \(V_\varepsilon\) gives exact gates and the optimal exposure of the parts. With independent exposures and one collective ruin cap, the optimal plan always has one shape: **fully expose \(a\) parts, give \(j\) parts one shared intermediate risk \(t\), protect the rest** (§3). Failure is the price of the variance, or the way to free capacity. It is not the source of the value. **PROVED (in-model), 98–99%.** Applicability to a measured firm, organism or swarm is **OPEN**.

## 2. The vacancy model

One batch, \(n\ge2\) slots. Slot \(i\) gets a signed shock \(X_i\in\{-1,0,+1\}\) with \(P(X_i=\pm1)=p\). A \(-1\) destroys that slot, and its rebuild costs \(k>0\). A \(+1\) is a verified, transferable discovery. A copy can enter **only a vacancy**: if at least one slot was destroyed and at least one discovered, the whole upgrades one replacement. The upgrade saves \(w\eta\) (stake \(w\), capture share \(\eta\)) if it arrives before the next invalidating shock; with independent exponential clocks of rates \(\mu,\lambda\) that probability is \(\tau=\mu/(\mu+\lambda)\). Put \(A=w\eta\tau\). With probability \(\rho\) every slot sees one common draw, otherwise draws are independent; \(B=A(1-\rho)\). The whole is ruined when every original slot is destroyed. Raising \(p\) is a mean-preserving spread of the input vector (split each zero into \(\pm1\)). Then
\[
f_n(p)=1-2(1-p)^n+(1-2p)^n,\qquad G(p)=Bf_n(p)-nkp,\qquad R(p)=\rho p+(1-\rho)p^n,
\]
and \(V_\varepsilon=w-\max\{G(p):0\le p\le x,\ R(p)\le\varepsilon\}\). Each part's own expected loss and ruin probability rise strictly with \(p\): the parts are fragile.

## 3. Theorem X1: the shape of the optimal exposure plan

**Setting.** Each of \(n\) slots is active independently with probability \(q_i\in[0,1]\); active slots get fair \(\pm1\) signs, inactive slots are protected. Given an active set of size \(m\), let \(b_m\) be the expected net saving against the protected cost \(J_0\) (every downstream rule, price and timing folded in) and \(r_m\) the ruin probability, with \(b_0=0\), \(r_0\le\varepsilon\). Only the size of the active set matters.

**Claim (PROVED (in-model), 99%).** With \(Y\sim\mathrm{Bin}(j,t)\),
\[
J_0-V_\varepsilon=\max_{\substack{a,j\ge0\text{ integers},\ a+j\le n\\ 0\le t\le1,\ \mathbb E\,r_{a+Y}\le\varepsilon}}\ \mathbb E\,b_{a+Y}.
\]
So some optimizer fully activates \(a\) slots, gives \(j\) slots one common probability \(t\) and protects the rest. Strict gain holds iff one of these one-variable polynomial tests is positive and feasible. No monotonicity or concavity of the tables \(b,r\) is needed.

**Proof.** The objective \(\mathbb E\,b_M\) and the risk \(\mathbb E\,r_M\) (with \(M\) the active count) are polynomials in \(q\), and \(q=0\) is feasible, so an optimizer exists. Among optimizers pick one maximizing \(\sum_i q_i^2\). Suppose two coordinates \(u\ne v\) both lie in \((0,1)\). Holding the others fixed and writing \(P_k\) for the distribution of the other slots' active count shifted by \(k\),
\[
P(M=\cdot)=(1-u)(1-v)P_0+[u(1-v)+v(1-u)]P_1+uvP_2=P_0+s(P_1-P_0)+d(P_0-2P_1+P_2),
\]
with \(s=u+v\), \(d=uv\). Both expectations are therefore affine in \((s,d)\). Distinct roots in \((0,1)\) make \((s,d)\) an interior point of the region of attainable pairs. Move a small distance in either direction along a line on which the risk is constant (any line if the risk gradient is zero). The saving is affine on that line; if it were not constant, one direction would raise it while staying feasible, contradicting optimality. So the saving is constant on the line. But \(u^2+v^2=s^2-2d\) is a nonconstant convex or linear function along any line in \((s,d)\), so it increases in at least one direction, contradicting the choice of optimizer. Hence the interior coordinates take one common value \(t\), and the others are \(0\) or \(1\). Each displayed design is attainable, which gives equality. \(\square\)

The extremal step resembles Hoeffding's argument for sums of Bernoulli variables (memory, 95%) and low-distinct-root results for linear slices of real-rooted polynomials; claim the application, not the method.

### Corollary X2: the blackout gate (PROVED (in-model), 99%)

Suppose only the all-active set can ruin the whole (\(r_m=0\) for \(m<n\), \(r_n>0\)). If some proper set has \(b_m>0\), the whole gains even at a zero cap: activate that set fully. Otherwise assume \(b_n>0\) and \(U=\min(1,\varepsilon/r_n)>0\). Then strict gain holds **iff** for some \(1\le j\le n\)
\[
b_n>\sum_{\ell=1}^{j}\binom{j}{\ell}\,(-b_{n-\ell})\,\bigl(U^{-1/j}-1\bigr)^{\ell}.
\]
*Proof.* Gain now needs every slot active with positive probability, so \(a=n-j\) and the risk is \(t^j r_n\le\varepsilon\). Divide the saving by \(t^j\): it is \(b_n+\sum_{\ell\ge1}\binom{j}{\ell}((1-t)/t)^{\ell}b_{n-\ell}\), whose terms after the first are nonpositive and shrink as \(t\) grows, so the largest legal \(t=U^{1/j}\) is best. \(\square\)

**The factor-of-two gate.** With independent fair signs, \(r_n=2^{-n}\) and \(b_m=Ag_m-km/2\), where \(g_m=1-2^{1-m}\) (\(g_0=0\)) is the probability of mixed signs among \(m\) active slots. Since \(g_m\le m/4\) (check \(m\le3\); \(g_m<1\) after), \(b_m\le m(A/4-k/2)\). So:

- If \(A\le2k\), no exposure plan pays at any cap and any scale: a captured discovery must be worth **more than two rebuilds**.
- If \(A>2k\) and \(n\ge3\), two fully exposed slots and a protected third gain at a zero cap (\(b_2=A/2-k>0\)).
- For a pair the gate is \(Bh>k\) at the largest safe exposure \(h\); full independent exposure needs \(\varepsilon\ge1/4\).

The bound \(f_n\le np/2\) is tight only at full exposure for \(n=2,3\). Perfectly opposed shocks (\(X_2=-X_1\)) give saving \(2p(A-k)\) with zero ruin, halving the gate to \(A>k\).

## 4. Large platforms: the 0.4073 cutoff and failure of order 1/n

For fixed \(x,\varepsilon>0\) and \(B>0\), put the load \(z=np\). Profit forces \(z<B/k\), and \(f_n(z/n)\to(1-e^{-z})^2\) uniformly on bounded loads. The limiting best saving is \(\max_{z\ge0}\{B(1-e^{-z})^2-kz\}\), so large platforms can profit **iff**
\[
\frac{k}{B}<C_*=\frac{(1-e^{-z_0})^2}{z_0}=0.40726438,\qquad e^{z_0}=1+2z_0,\quad z_0=1.25643121.
\]
**PROVED (in-model), 99%.** In the profitable regime the optimal load tends to \(-\log[(1-\sqrt{1-2k/B})/2]\), so the optimal per-part failure rate is of order \(1/n\), not a fixed fraction. At equality the limiting profit is zero but finite-\(n\) profit is positive, of order \(1/n\).

**KNOWN: the constant itself.** The same extremum sets the 2-core threshold of random 3-uniform hypergraphs: \(c_{3,2}=0.818469\ldots=1/(3\times0.407264)\) (Molloy 2005, doi 10.1002/rsa.20061). The interpretation under \(V_\varepsilon\) is the contribution here, not the number.

## 5. Gates, counterexamples and the account

**Break points (PROVED (in-model), 99%).** At a given \(p>0\) write \(C=w\eta\tau f_n(p)/(np)\). Turnover pays only if every gate holds:

| Input | Gate (plus the ruin test \(R(p)\le\varepsilon\)) |
|---|---|
| Common shock share | \(\rho<1-k/C\) |
| Capture share | \(\eta>nkp/[w\tau(1-\rho)f_n(p)]\); no transfer, no gain |
| Rebuild price | \(k<(1-\rho)C\) |
| Copy speed | with \(t=nkp/[w\eta(1-\rho)f_n(p)]<1\): \(\mu/\lambda>t/(1-t)\), or \(\lambda d<-\log t\) for a fixed latency \(d\) |

- **Pairwise correlation does not decide it. FALSE, 99%.** Two worlds of uniformly drawn triples in \(\{-1,0,1\}^3\) with sum \(\equiv0\) or \(\equiv1\pmod 3\) have identical pairwise statistics. At \(A=1\), \(k=1/2\), \(\varepsilon\ge1/9\) the same exposure saves \(1/6\) in one and loses \(1/6\) in the other. The joint tail matters.
- **Every gain needs a casualty. FALSE, 99%.** Let a protected slot be rewritten whenever a donor exists: the copy probability rises to \(P(D>0)\), and ruin and rebuild charges vanish. One shielded slot with a writable record saves \(Ap\) with no deaths. Erase the copy channel and keep the deaths, and the saving is \(-nkp\).
- **Closing the loop suffices. FALSE, 99%.** Feedback \(a\) on an observed centered error \(X\) at cost \(\gamma a^2+(X-a)^2\) gives \(a=X/(1+\gamma)\) and cost \(\gamma\operatorname{Var}(X)/(1+\gamma)\), which rises with the variance. A single loop *can* gain when it owns a convex upside ([single-loop note](../ANTIFRAGILE_LOOP_2026-11-23.md)); what fails is universal sufficiency.
- **Whose account (PROVED (in-model), 99%).** A part that can leave safely stays only if its own risk cap holds and it is paid at least \(L\,p\) (its death loss times its failure probability). A whole that pays its parts replaces \(k\) by \(k+L\). Count the private loss once, not the loss and its compensation. This is the [swarm rule](../swarm/SWARM_RULE.md) applied to turnover.

**Causal margin.** Fix the donor set pathwise and couple two safe policies with failure counts \(F_1\ge F_0\). The exact improvement is \(A\,P(D>0,F_0=0,F_1>0)-k\,\mathbb E(F_1-F_0)\): only the first usable vacancy counts.

## 6. Three levels and the T43 certificate

**A priced three-level example (PROVED (in-model), 99%).** Two independent middle groups of two slots each. Slots carry exposure \(p\); each group also takes its own ternary shock \(q\) (a \(-1\) destroys the group, a \(+1\) lets it export a locally copied discovery). Per lower rebuild \(1/10\), middle service loss \(1/2\) on ruin, local stake \(2\); the top pays both middle accounts, \(1\) per lost group and stake \(100\) on a missed top upgrade:
\[
J_M=\tfrac p5+\tfrac r2+2[1-2p^2(1-q)],\quad J_T=2J_M+2r+100(1-2re),\quad r=p^2+(1-p^2)q,\ e=2p^2q.
\]
At \(p=q=1/4\): \(r=19/64\), \(e=1/32\), top risk \(r^2=361/4096\), and
\[
\partial_pJ_M=-\tfrac{89}{80},\qquad \partial_qJ_M=+\tfrac{23}{32},\qquad \partial_qJ_T=-\tfrac{319}{32}.
\]
The middle gains from its parts' variance, is hurt by its own shocks, and its parent gains from those same shocks. With optimized internal exposure near \(x=1/4\) the middle chooses \(p=x\) (it beats \(p=0\) by \(73/640\)). This is a precise version of the cells → body → society picture, as an example, not a recursion theorem. Scale enters only through the count of **independent** units: \(m\) independent groups need \(m\ge\lceil\log\varepsilon_T/\log r\rceil\), and a shared destroying event of probability \(c\) puts a floor \(c\) under top-level ruin. There is no universal spacing ratio between levels.

**T43: the informative arm loses at every positive turnover rate (PROVED (in-model), 98%).** For the frozen informative arm A2 of the [turnover test](../antifragility_checks/RESULTS.md) (parameters from its [preregistration](../antifragility_checks/PREREG.md)), the per-configuration stationary weights are \(1,4/7,48/35,64/7,256\), the mean high count is \(K=40336/10643\), installed heat \(H=81790/10643>192/25\) and build rate \(sB_0\) with \(B_0>9/2\). Jensen on the convex error term gives, for every shock-rate multiplier \(s>0\),
\[
J(s)>\tfrac{192}{25}+2+\tfrac92s+\tfrac{6(1+s)}{1+9s}\ \ge\ \tfrac{1477}{150}+\sqrt{32/3}=13.1126529\ldots>13=J(0).
\]
Zero turnover still fails the preregistered stationary error screen (error 4). This strengthens the grid result to all positive rates for the expected cost; it changes no locked score. It fits the vacancy model: T43 has no discovery prize to capture, so turnover has nothing to buy.

## 7. Credit and scope

- **Taleb, *Antifragile* (2012), Book I ch. 4. KNOWN, 99%.** The layered mechanism and, in words, nearly every condition made exact here are Taleb's: errors "independent from each other—or, in effect, negatively correlated", "errors remain confined", "harm from errors should be less than the benefits", "take over the void made by the weaker cells", and the limit set by "extreme shocks that lead to extinction". Chapter 4 gives no model or gates. **In-model correction:** his "every single individual business must necessarily be fragile" is FALSE here: when surviving units can copy directly without waiting for a vacancy, the collective gains with no casualties (§5).
- **Taleb and Douady 2013** (doi 10.1080/14697688.2013.800219) formalize one layer: left-tail sensitivity of \(X\) and of \(\varphi(X)\). Their "transfer" is a transformation, not inheritance between units.
- **Nelson, RAND RM-2482 (1959) and *REStat* 43(4):351–364 (1961, doi 10.2307/1927475).** Credit for the parallel-attempts skeleton only: on the independent branch, conditional on \(m\) active slots, the reward is a binary best-of-\((m-1)\) search. Nelson's model has no ruin cap, no shocks that both destroy and discover, no copying into a vacancy and no nested levels. The 1959 memo was read through its §III.A; the 1961 article was not retrieved.
- **Loch, Terwiesch and Thomke 2001** (*Mgmt Sci* 47(5):663–678) schedule test batches to identify a known-to-exist best design at least test-plus-delay cost. A weak comparison here; it is not prior art for this problem.
- **Mechanism lineage, KNOWN:** bet-hedging (Starrfelt and Kokko 2012), Haldane's cost of selection (1957), Moran death–birth replacement, the Price equation, real options. None found states these gates or a ruin-capped turnover theorem.
- **Novelty:** the mathematics is elementary (98%) and narrow (97%); the exact economic package is new with about 60% confidence; a new mathematical technique, under 10%. Not a new principle: a quantitative sharpening and correction of Taleb's layers inside the cost of judgment.

**OPEN:** measured applicability (no system has been measured), endogenous participation, repeated nesting, and a targeted search for vacancy-gated benefit in Moran and death–birth models before any public novelty claim.

## 8. Reproduce

From the repo root (each exits 0; `tools/test_keepers_2026_12_12_checks.py` runs them all):

- `python3 theory/keepers-2026-12-12/code/exposure_plan_checks.py`: Nelson's worked example, the best-of-search identity, the 0.4073 cutoff and its O(1/n) correction, the 2-core constant, and Theorem X1 against 40 random cost/risk tables × 14,641 exposure vectors (critical blackout values 0.5000, 0.4614, 0.4734, 0.4793).
- `python3 theory/keepers-2026-12-12/code/layers_checks.py`: exact enumerations of the vacancy model, the factor-of-two bound, heterogeneous exposures, the pairwise counterexample, the lottery formula against a grid LP, and the three-level example by full enumeration.
- `python3 theory/keepers-2026-12-12/code/t43_certificate.py`: the T43 all-rate certificate in exact arithmetic.

Related: [gaining from disorder](../ANTIFRAGILITY_CONJECTURE_2026-11-23.md) (T50 stays a conjecture; this note does not settle it), [nesting](../nesting-2026-11-28/NESTING.md).
