# What cycles measure in a game of judgment costs

## In plain words
1. **KNOWN** (Kolmogorov's cycle criterion): To test for a directional bias, follow a loop of design changes and compare it with the same loop in reverse.
2. **KNOWN** (Schnakenberg 1976): A shared cost can favor a move uphill or downhill, but its changes add to zero on the round trip.
3. **KNOWN** (Candogan, Menache, Ozdaglar & Parrilo 2011): What remains, called the harmonic part, detects exactly whether any steady probability current flows.
4. **KNOWN-IN-REPO** (`theory/COADAPTATION.md:249`): In matching pennies all four designs are equally common, yet the traffic has a preferred direction.
5. **KNOWN-IN-REPO** (`theory/COADAPTATION.md:51–55,249`): Each party there could save half a unit on average if it could reply to the other party's *realized* choice.
6. **PROVED-IN-CLASS:** If changing a rival's design only weakly changes the reference reply probabilities, a small cycling incentive leaves the long-run frequencies close to their reference values.
7. **COUNTEREXAMPLE:** Without such control, small biases can add up along many successive choices and put almost all the probability at one end.
8. **COUNTEREXAMPLE:** Two parties can drive each other's spending level up to the menu limit without any steady current at all.
9. **COUNTEREXAMPLE:** Both can also pay for a read just to keep the other from winning; neither would cancel alone, though cancelling both saves money.
10. **PROVED:** The direction of traffic, the level of spending and the gain from changing one's mind answer three different questions.

GTAO · Chad Mitchell · CC0 · 7 December 2026 ET. “Fully general” below means within the finite CA1 rate-ratio setting, not all adaptation distributions. The summary inherits the hypotheses of the labeled results below.

<a id="cycle-affinity"></a>
## 1. Which part goes around a loop?
**KNOWN-IN-REPO — CA1; FULLY GENERAL in its domain** (`theory/COADAPTATION.md:36–55`). On \(S=\prod_i S_i\), one party moves at a time along its connected undirected design graph. Both edge rates are positive. Write \(g_i=\beta_i J_i\), \(\beta_i>0\). On an active \(i\)-edge \(x\to y\), \(q_{xy}/q_{yx}=\exp[-(g_i(y)-g_i(x))]\). This gives a unique positive stationary distribution \(\pi\). Only the ratio, not a particular fixation function or common speed, is needed in this section.

**KNOWN — choice of decomposition; FULLY GENERAL for finite product menus** (Candogan, Menache, Ozdaglar & Parrilo 2011; Credits). Use the **full unilateral comparison graph**, even when the revision chain uses only some edges. Write \(Dg(x,y)=g_i(y)-g_i(x)\) for a cost increase; \(d\psi(x,y)=\psi(y)-\psi(x)\). Use counting measure on profiles and unit weight on each unordered comparison edge:
\[
 \langle F,G\rangle_E=\tfrac12\sum_x\sum_{y\sim_{\rm full}x}F(x,y)G(x,y).
\]
The corresponding game inner product is \(\sum_i m_i\sum_x g_i(x)k_i(x)\), \(m_i=|S_i|\). Indeed, within a fiber of \(m\) actions, the sum of products of pair differences over unordered pairs is \(m\sum_a(g_a-\bar g)(k_a-\bar k)\), by expansion. Thus \(D\) is isometric on games centered in each own-action fiber. **Scale each cost by its own \(\beta_i\) before projecting**; neither mutation clocks nor stationary edge traffic weight this projection.

**PROVED — explicit construction; FULLY GENERAL.** Let \(P_i\) subtract the own-fiber arithmetic mean. Project \(Dg\) orthogonally onto the space of all \(d\psi\); call the projection \(d\Psi\), with \(\sum_x\Psi(x)=0\) fixing the constant. This exists by finite-dimensional least squares and is unique by connectivity. Write
\[
 g_i=P_i\Psi+h_i+n_i,\quad n_i=(I-P_i)g_i,\quad h_i=P_i(g_i-\Psi);
 \qquad Dg=d\Psi+H,\quad H=Dh.
\]
Here \(n_i\) is nonstrategic (independent of \(x_i\)); \(P_i\Psi\) carries the common potential. \(H\perp d\psi\) for every \(\psi\), equivalently \(\sum_y H(x,y)=0\) at each profile by summation by parts. Its circulation around every triangle is zero: a triangle changes only one coordinate, and there \(H\) is an own-cost difference. Thus it is the harmonic flow of the game decomposition, not an arbitrary divergence-free edge field. Orthogonality to nonstrategic games follows by centering, and the fiber identity gives orthogonality of the other two game components. On sparse active menus we **restrict** this \(H\), not reproject it; the restriction need not itself have zero divergence on the sparse graph.

**KNOWN (Kolmogorov; Schnakenberg 1976; Candogan et al. 2011), restated — affinity and zero production; FULLY GENERAL.** For every oriented closed active walk \(C\), with repeats counted,
\[
 A(C):=\log\prod_{xy\in C}q_{xy}/q_{yx}
       =-\sum_{xy\in C}Dg(x,y)=-\sum_{xy\in C}H(x,y).
\]
The first equality uses the rate ratio edge by edge; the second discards a telescoping gradient. Define the stationary current \(I_{xy}=\pi_xq_{xy}-\pi_yq_{yx}\). In units with \(k_B=1\), the stationary entropy production per unit time is
\[
 \sigma=\sum_{\{x,y\}\ {\rm active}} I_{xy}\log\frac{\pi_x q_{xy}}{\pi_y q_{yx}}
       =-\sum_{\{x,y\}\ {\rm active}} I_{xy}H(x,y).
\]
Choose one orientation per edge in both sums. The second equality uses \(\sum_y I_{xy}=0\) (stationarity), so both \(d\log\pi\) and \(d\Psi\) pair to zero with \(I\). Each summand in the **first** sum is nonnegative, with equality only at equal forward and reverse traffic. Hence \(\sigma=0\) iff detailed balance holds. If \(H=0\), \(\mu_x\propto e^{-\Psi(x)}\) gives detailed balance. Conversely, if all affinities vanish, integrating \(Dg\) from a base profile gives a path-independent potential on active edges. Within each connected own-action fiber, summing those edge identities gives the same potential difference on **every** full comparison, hence \(H=0\) by projection. Detailed balance makes all affinities vanish by telescoping \(\log\pi\). This proves all three zero tests equivalent. It does **not** identify \(H\) with the current: multiplying every clock by ten leaves \(H\) unchanged and multiplies \(I,\sigma\) by ten.

**KNOWN-IN-REPO — F1 calibration (`theory/COADAPTATION.md:51–55,249`); RESTRICTS THE CLASS** (`theory/COADAPTATION.md:249`). Let \(J_1=\mathbf1[x_1\ne x_2]\), \(J_2=1-J_1\); take equal strengths, sizes and clocks. Orient the square \(00\to01\to11\to10\to00\): each forward mover cuts its cost by one. The centered game is pure harmonic: the two outgoing differences cancel at each vertex. Thus \(A=4\beta\), the reference \(\mu\) is uniform, and so is \(\pi\), since each vertex has the same two rates incoming as outgoing. Each best reply costs zero and each party pays one in two of the four states. Its realized-opponent regret is \(1/2\) at every strength, not the gain against a hidden fair mixed move. For common downhill/uphill rates \(q_d,q_u\), the current **per oriented edge per unit time** is \(I=(q_d-q_u)/4\); \(\sigma=4\beta I\).

**NUMERICALLY CHECKED — which clock? RESTRICTS THE CLASS.** Haploid Moran, unit origination clock per edge, \(N=10\), \(\alpha=\beta/(N-1)\): \(q_d=(1-e^{-\alpha})/(1-e^{-N\alpha})\), \(q_u=e^{-\beta}q_d\). The first formula is the probability of hitting \(N\) from one before zero for the fixation walk with down/up odds \(e^{-\alpha}\) (sum the geometric series of successive differences of the hitting probability); the second is CA1. These choices reproduce **0.025, 0.106, 0.223** at \(\beta=1,5,20\), to the precision quoted. These are exactly the generator the repo evaluates: `tools/coadaptation_checks.py:37–48,272` (haploid Moran, \(N=10\), \(\alpha=\beta/9\), unit origination clock); line 249 does not restate \(N\) and \(u\), and the table is that script's current, not a three-digit coincidence. Unit-clock binary heat-bath instead gives \(I=\tfrac14\tanh(\beta/2)\). The ratio fixes the affinity, not the current normalization.

<a id="red-queen"></a>
## 2. What does cycling cost?
**PROVED-IN-CLASS / COUNTEREXAMPLE — answer to `theory/nesting-2026-11-28/NESTING.md:174`.** **Yes** for distance to the potential-only Gibbs distribution under weak influence and full-menu heat-bath updates; **no** uniform bound tending to zero with the maximum single-comparison harmonic incentive alone for unrestricted CA1, even for two heat-bath parties. Below are the benchmark, a bound for arbitrary CA1 rates that pays for path length, a menu-size-free class, and the obstruction. None is a time-to-Nash theorem. Proposition C3 there (`theory/nesting-2026-11-28/NESTING.md:112`) is a linear–quadratic diffusion whose marginal covariance is a different object from this discrete total-variation bound; the yes/no here is the CA1 distance to \(e^{-\Psi}/Z\).

**Definitions (FULLY GENERAL).** Remove \(h_i\) but keep the nonstrategic ledger fixed: \(J_i^0=(P_i\Psi+n_i)/\beta_i\), \(\mu=e^{-\Psi}/Z\). This benchmark is set by the **game** projection, not by fitting \(-\log\pi\) to observed frequencies. Write \(\epsilon_i=\max_{x\sim_i^{\rm full}y}|H(x,y)|\) (zero for a singleton), \(\epsilon=\max_i\epsilon_i\), and \({\rm TV}(p,s)=\tfrac12\sum_x|p_x-s_x|\).

**PROVED — path bound, no rate regularity; FULLY GENERAL.** Define the norm \(L(H)=\max_P|\sum_{xy\in P}H(x,y)|\) over vertex-simple paths on the active graph, including single edges. The triangle inequality is immediate; if it vanishes then \(h_i\) is constant on every connected own-action fiber, hence \(H=0\) even on full comparisons. Then
\[
 {\rm TV}(\pi,\mu)\le\tanh[L(H)/4]\le L(H)/4,\qquad
 L(H)\le (|S|-1)\epsilon .
\]
*Proof.* Direct each active edge in the direction of nonnegative current, in both directions on a tie. Every nontrivial cut has such an edge leaving it: the sum of currents across the cut is zero and there is at least one crossing edge. Hence from any vertex the reachable set is the whole graph. Put \(f=\pi/\mu\). On a directed edge, \(\pi_x q_{xy}\ge\pi_y q_{yx}\) gives \(\log f_y-\log f_x\le-H(x,y)\). Follow a simple directed path from a minimum of \(f\) to a maximum: \({\rm osc}\log f\le L(H)\). For any density \(f\in[a,b]\) of mean one, the chord bound for \((f-1)_+\) gives \({\rm TV}\le(b-1)(1-a)/(b-a)\) (zero for a constant). At fixed \(b/a=s\), this is maximized at \(a=1/\sqrt{s}\), giving \((\sqrt{s}-1)/(\sqrt{s}+1)\). This proves the claim. Unlike the multiplicative tree comparison (`theory/COADAPTATION.md:149–155`), this uses only forward/reverse ratios; its coarse edge-sup version can **still saturate** on large graphs.

**PROVED-IN-CLASS — weak-influence bound; RESTRICTS THE CLASS.** Use complete menus and a clock of constant rate \(u_i>0\) per party. On a ring of that clock redraw \(a\in S_i\) with probabilities \(p_i(a\mid x_{-i})\propto e^{-g_i(a,x_{-i})}\), including possible retention of the old action. These rates satisfy CA1. Let \(p_i^0=\mu(\cdot\mid x_{-i})\). For \(j\ne i\) let \(C_{ij}\) be the largest TV change in \(p_i^0\) when only rival \(j\)'s action changes; \(C_{ii}=0\). Assume \(c=\max_j\sum_i C_{ij}<1\): a rival's change has total influence less than one on the **reference** replies. No smallness condition on the true game's influence or lower bound on the clocks. Then
\[
 {\rm TV}(\pi,\mu)\le
 \min\!\left\{1,\frac{\sum_i\tanh(\epsilon_i/4)}{1-c}\right\}
 \le \frac{\sum_i\epsilon_i}{4(1-c)} .
\]
The numerator in the linear bound is a norm of the strategic harmonic flow (sum of per-party sup norms), with no profile count or action count. To use the stated constant uniformly, keep \(1-c\) bounded away from zero. For a separable reference potential \(c=0\); the true game need not be potential.

*Proof.* At a fixed opposing profile the true reply distribution is the reference reply distribution tilted by \(e^{-h_i}\). The oscillation of its log density ratio is at most \(\epsilon_i\); the chord bound above gives distance \(\delta_i\le\tanh(\epsilon_i/4)\). Couple the chains using the same clock and draw a maximal coupling of their two current conditional distributions (match the common pointwise mass, distribute the disjoint remainders). Take a stationary distribution of this finite coupled chain; the marginals must be \(\pi,\mu\) by uniqueness, the reference being reversible by CA1. Write \(d_i=\Pr(X_i\ne Y_i)\). Only clock \(i\) changes that indicator, so stationarity and its constant positive rate imply \(d_i\) equals its expected disagreement just after an \(i\)-redraw. Changing differing opponents one at a time gives \(d_i\le\delta_i+\sum_j C_{ij}d_j\). Sum over \(i\), absorb \(c\sum_i d_i\), and use \({\rm TV}(\pi,\mu)\le\Pr(X\ne Y)\le\sum_i d_i\). This is a stationary coupling argument, not an assumption that the realized trajectory follows a gradient.

**PROVED — translating distance to cost; FULLY GENERAL.** Define \(R_i=J_i-\min_{a}J_i(a,x_{-i})\) and \(R_i^0\) analogously. For \(T={\rm TV}(\pi,\mu)\),
\[
 |E_\pi J_i-E_\mu J_i|\le {\rm osc}(J_i)T,\qquad
 |E_\pi R_i-E_\mu R_i^0|\le \epsilon_i/\beta_i+{\rm osc}(R_i^0)T .
\]
The first inequality holds for any fixed score: subtract its minimum, then bound its integral against the positive and negative probability differences. For the second, regret is a maximum of own-action cost differences, each changed by at most \(\epsilon_i/\beta_i\); apply the first inequality to \(R_i^0\). Comparing different ledgers likewise gives \(|E_\pi J_i-E_\mu J_i^0|\le\epsilon_i/\beta_i+{\rm osc}(J_i^0)T\), since \(h_i\) is centered with range at most \(\epsilon_i\). Absolute unscaled cost requires cost units and a range; the signed change is not necessarily a penalty. A bound on **excess over the benchmark** does not remove its own finite-noise regret. In F1, \(R_i^0=0\) and \(T=0\), yet \(E_\pi R_i=1/2\): all the regret difference is in the incentives, none in the distribution.

**COUNTEREXAMPLE — no absolute cost bound from \(H\) alone; RESTRICTS THE CLASS only for the witness.** Take the two-bit weak-influence instance in the checks below at \(\beta_i=1\); shift its base costs by constants if needed to make them nonnegative. For party 2 add a charge \(M\mathbf1[x_1=1]\). This is nonstrategic: it changes neither party's comparison flow, either distribution, nor any regret. But it adds \(M[\pi(x_1=1)-\mu(x_1=1)]\) to \(E_\pi J_2-E_\mu J_2^0\). To see the coefficient is positive, write \(p=\pi(x_1=1),s=\pi(x_2=1)\). Averaging the two binary redraw probabilities at stationarity gives \(p=(1-s)121/221+s\,50/171,\ s=(1-p)100/221+p\,121/321\). Solving gives \(p-3/7=4505169/375609316>0\), where \(3/7=\mu(x_1=1)\). Sending \(M\) to infinity at **fixed incentives** shows why an absolute cost needs a range or ledger normalization.

**COUNTEREXAMPLE — no menu-size-free TV modulus in \(\epsilon\); RESTRICTS THE CLASS only for the witness.** Keep two parties, equal unit heat-bath clocks, \(\beta_i=1\), and **complete** menus of \(m\ge2\) actions each, indexed \(0,\ldots,m-1\). Give potential zero to the following \(L+1=2m-1\) profiles in order, and \(B=8\log(2m)\) to all others:
\[
 (0,0),(1,0),(1,1),(2,1),(2,2),\ldots,(m-1,m-2),(m-1,m-1).
\]
Call these the low path. Set \(a=\log(1+1/\sqrt m)\). A table \(A\) is \(+a\) on the diagonal, \(-a\) at \((j+1\bmod m,j)\) for every \(j\), zero elsewhere. With \(\Phi\) the displayed potential, take costs \(J_1=\Phi+A+a,\ J_2=\Phi-A+a\), both nonnegative. Every row and column of \(A\) sums to zero. The game \((A,-A)\) is centered, and the sum of its outgoing differences at any vertex is \(-m A(x)+m A(x)=0\). Thus the projection gives precisely \(d\Psi=d\Phi\), \(h=(A,-A)\). The full comparison norm is \(\epsilon=2a\to0\), and even \(\sum_i\epsilon_i=4a\to0\). Along the low path each successive mover cuts its private cost by \(2a\); no two nonconsecutive low profiles share a row or column. The reference distribution is uniform conditional on the path.

*Proof of separation at these finite barriers.* Use the stationary discrete kernel \(P\) that chooses one of the two parties fairly and redraws it (its generator in continuous time is \(2(P-I)\)). Every row and column contains a low action. On any redraw, the probability of choosing high is at most \(\eta=m e^{-B+2a}\), by comparison to one low weight; hence \(\pi({\rm high})\le\eta\). Let \(p_k\) be the stationary mass at path position \(k=0,\ldots,L\). Across a prefix ending at \(k<L\) its only low-to-low boundary edge is \(k\to k+1\). Its net current under \(P\) has absolute value at most \(\eta\): the two compensating one-way flows between the prefix and high profiles are each at most \(\eta\). The forward transition probability \(d\) is at least \((1-\eta)/4\) (choose the correct party, stay low, choose the favored of two low actions); the reverse probability is \(d e^{-2a}\). Therefore
\[
 |p_k-e^{-2a}p_{k+1}|\le4\eta/(1-\eta),\qquad
 p_k\le e^{-2a(L-k)}+4L\eta/(1-\eta)
\]
by backward iteration from \(p_L\le1\). Take the last \(K=\lceil m^{3/4}\rceil\) low profiles as an event. Its complement under \(\pi\) has mass at most \(\eta+(L+1)[e^{-2aK}+4L\eta/(1-\eta)]\to0\), since \(2aK\) grows as \(2m^{1/4}\) and \(\eta=O(m^{-7})\). Under \(\mu\) the same event has mass at most \(K/(L+1)\to0\). Thus **TV tends to one** while the per-edge drive vanishes. No limit of an infinite Markov chain, missing comparison edge, vanishing clock or inference from a simulation is used. This rules out a uniform modulus in these local norms, not in every norm: the path norm in the first bound explicitly counts accumulated bias.

<a id="arms-race"></a>
## 3. Three different meanings of an arms race
**(a) COUNTEREXAMPLE — cycling need not escalate; RESTRICTS THE CLASS: two bits, F1.** One party chooses which of two channels to read, the other which channel to use; their losses favor a match and an escape respectively (§1). This is the smallest product with two parties that can both change. The number of reads does not grow. For every \(\beta>0\) the chain is stationary but **not in detailed balance**; every pure profile offers a profitable reply to one party. Matched independent fair mixtures are Nash (each pure action costs \(1/2\) against a fair rival), but that fact describes neither the signed traffic nor realized-opponent regret. This is not a deterministic orbit: either direction has positive transition rate.

**(b) COUNTEREXAMPLE — escalation need not cycle; RESTRICTS THE CLASS: two parties, matched strengths.** Let \(x,\theta\) count a system's read capacity and the load its counterpart prepares for. The system pays mismatch loss \(J_s=(x-\theta)^2/2\); the counterpart prepares for twice the capacity, paying \(J_w=(\theta-2x)^2/2\). This is the gain-two instance of **KNOWN-IN-REPO** F3 (`theory/COADAPTATION.md:251`). At \(\beta_s=2t,\ \beta_w=t,\ t>0\), the scaled exact potential is
\[
 \Psi=t[(x-\theta)^2-\theta^2/2].
\]
Varying \(x\) gives the difference of \(2tJ_s\); varying \(\theta\) gives the difference of \(tJ_w\) (the subtracted or added remaining terms depend only on the other coordinate). On the unbounded nonnegative integers the diagonal has \(\Psi(z,z)=-tz^2/2\); the Gibbs sum diverges. Starting at \((1,1)\), alternate exact best replies, first \(\theta\gets2x\), then \(x\gets\theta\): the positive levels double each round. This exhibits runaway, not a claim that every initialization runs away or a finite-chain stationarity argument.

On the capped menus \(0,\ldots,M\), the diagonal minimizes \(\Psi\) for each fixed \(\theta\), and its unique global minimum is \((M,M)\). Hence \(\pi(M,M)\to1\) at fixed \(M\ge1\) as \(t\to\infty\), by the finite Gibbs sum; \(H=\sigma=0\) at **every** finite \(t\). Even \(M=1\) gives top loading. Piling at a cap is not literal divergence. It is the absence of confinement when the cap is removed, not failure of detailed balance on the capped menu, that distinguishes this example.

**(c) COUNTEREXAMPLE — a costly stalemate can be equilibrium in both private and stochastic senses; RESTRICTS THE CLASS: two binary read purchases.** A read costs \(b\in(0,V/2)\). The party with fewer reads loses a contest worth \(V>0\); ties split the expected loss equally. Formally \(s_i\in\{0,1\}\) and
\[
 J_i=b s_i+V\mathbf1[s_i<s_j]+(V/2)\mathbf1[s_i=s_j].
\]
Against either rival action a read cuts expected contest loss by \(V/2\), so its net cost difference is \(b-V/2<0\). Reading strictly dominates skipping. Both reading is the unique Nash equilibrium, yet both skipping leaves the same split loss and saves \(b\) each. Indeed the team ledger is \(V+b(s_1+s_2)\); its equilibrium gap is \(2b\), entirely read fees. For any positive strengths the scaled potential is \(\Psi=(b-V/2)(\beta_1s_1+\beta_2s_2)\); hence \(H=0\), and CA1 has detailed balance and zero entropy production. If both strengths tend to infinity its Gibbs distribution concentrates on both reading. There is a private equilibrium and rent dissipation, **not** absence of stochastic equilibrium or an unconfined state.

## Reproducible checks

**NUMERICALLY CHECKED — RESTRICTS THE CLASS to the listed instances.** Run each command from the directory of this note. Standard-library Python only; all finished in under one second. Each prints results and asserts its checks; no samples or downloaded data.

- `python3 -B code/c_currents.py` builds both generators from the two cost tables and solves stationarity at 70-digit decimal precision. Each gives uniform mass, regret \(1/2\) per party and affinity \(4\beta\).

  | \(\beta\) | Moran edge current | Moran entropy/time | Heat-bath edge current |
  |---:|---:|---:|---:|
  | 1 | 0.024773977 | 0.099095908 | 0.115529289 |
  | 5 | 0.106254409 | 2.125088183 | 0.246653575 |
  | 20 | 0.222907994 | 17.832639503 | 0.249999999 |

- `python3 -B code/c_bounds.py` solves stationarity with exact fractions. In the two-bit weak-influence check, \(e^{-\Psi}\) has weights \(1,1,1,1/2\) (before normalization); \(h_1=-h_2=\pm\log(11/10)\), positive for party 1 on matches. Here \(c=1/6\) and actual TV is \(4505169/375609316=0.0119943\ldots\), below \(4/35\). In the finite staircase, \(m=4\) gives TV \(0.519512310\). At \(m=10\,000\) and \(160\,000\) the **proved finite-event certificate**, evaluated in rationals, gives TV greater than \(0.9499\) and \(0.9749\) respectively, with \(\epsilon<0.020\) and \(0.005\). These last two are bounds, not solves of huge chains.
- `python3 -B code/c_arms.py` checks detailed balance on every comparison by exact fractions. At cap four, top-pair mass is \(0.789832,0.941102,0.996109\) for \(t=2,4,8\) times \(\log2\); the uncapped positive-seed replies give \(1,2,4,8,16,32\). With \(b=1,V=4\), the Nash and optimal team costs are 6 and 4; every stationary current is zero.

## Credits (known vs new)

- **KNOWN:** Candogan, Menache, Ozdaglar & Parrilo, “Flows and Decompositions of Games: Harmonic and Potential Games,” *Math. Oper. Res.* **36**(3), 474–503 (2011), doi:10.1287/moor.1110.0500 — decomposition on complete unilateral fibers. Kolmogorov's cycle criterion (`theory/COADAPTATION.md:275–276,321`) and J. Schnakenberg, “Network theory of microscopic and macroscopic behavior of master equation systems,” *Rev. Mod. Phys.* **48**, 571 (1976), doi:10.1103/RevModPhys.48.571 [not checked in this run] — cycle balance and stationary entropy production. These are not new CA1 theorems.
- **KNOWN:** Candogan, Ozdaglar & Parrilo, “Dynamics in near-potential games,” *Games Econ. Behav.* **82**, 66–90 (2013), doi:10.1016/j.geb.2013.07.001, Thm. 4.1 and Cor. 4.2 — tree comparison, not the weak-influence argument. The latter uses the classical Dobrushin conditional-distribution comparison method (see Rebeschini & van Handel, “Comparison Theorems for Gibbs Measures,” 2014); the proof here constructs the coupling directly and does not presume Gibbs conditionals for the actual stationary distribution.
- **KNOWN-IN-REPO:** GTAO's CA1 rate model and equivalence, CA6(a) comparison, F1 and F3: `theory/COADAPTATION.md:36–57,149–155,249–251`. **PROVED / COUNTEREXAMPLE (this item):** the signed CA1 circulation identity packages those results together; the active-path bound, weak-influence specialization, finite staircase obstruction, and read-contest separation are proved above. “This item” identifies the derivations and witnesses supplied, not a priority claim.

## Where Ace's framing is wrong

- **COUNTEREXAMPLE (§3):** “Arms race = harmonic part” confuses a loop of incentives with high expenditure. F1 cycles on two bits; the gain-two race has a descending potential; defensive reads can waste a rent at a strict Nash equilibrium. Only the first needs steady irreversible current. In particular the categorical exclusion of arms races from potential games at `theory/COADAPTATION.md:296` needs a specified cost model.
- **COUNTEREXAMPLE (§§1–2):** Neither a Gibbs-looking histogram nor a small per-move bias certifies near-minimization. F1 has exactly the reference histogram at any strength; the staircase has vanishing per-move bias but almost disjoint typical sets. Never read a current or regret from TV alone.
- **PROVED-IN-CLASS (F1):** Started in stationarity, a window of duration \(s\) has expected integrated cost and integrated realized-opponent regret \(s/2\) per party, by integrating the stationary means. This is not a guarantee against a rival reacting along a different history (`CONSULT.md:58`; `ITEM_01_transfer.md:86–88,98–102`). No ruin event or risk threshold has been stipulated here.

## Open

**OPEN — beyond the stated restrictions.** For a specified sparse Moran design graph outside the weak-influence class, can one certify useful finite-strength regret from cheaply measured geometry or mixing, without enumerating long paths? The local-norm-only version for all CA1 games is **refuted**, not open. Turning a stationary distribution into a deadline guarantee from a specified starting design also requires control of time scales; the rate ratio alone cannot supply it. Which of these three mechanisms fits a measured judgment contest remains open.
