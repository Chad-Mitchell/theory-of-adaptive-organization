# Unified theorem: one attainable set, four layers

*11 December 2026. Proved in the classes named below. This note does not edit the design objective in `CORE.md`, does not change the locked factor of 10, and does not rescore T27. T27's P3 remains a failed official test.*

The hypothesis sentence is unchanged, byte for byte:

The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.

Four layers already live in the repository, and they answer four different questions. Layer 1 says which score tuples no causal policy can reach. Layer 2 says which of the remaining tuples a named physical class can actually hit, and which constructions hit them. Layer 3 ranks the tuples a designer prefers. Layer 4 says which heritable tuple a copying population occupies, including when a worse design wins because more neutral proposals reach it. They share one object. A theorem about one layer is not a theorem about another, and none of them is yet a measurement of a firm, a cell or a piece of software.

The checked population arithmetic is `tools/selection_solver.py`. It does not prune dominated designs. `tools/design_solver.py` still does, and that file is the right tool for a single best design.

## 0. The shared object

A **causal policy** \(u\) is a rule that, at each time it is allowed to act, uses only the history it can legally distinguish. Randomization is allowed. The world, the legal actions, the horizon and the information partition are part of the specification, as in Theorem D.

On the paths \(u\) produces, record five numbers, in units fixed before any comparison:

| coordinate | symbol | what it is |
|---|---|---|
| charge | \(c_u\) | expected resource charge actually posted (heat, if that is the meter) |
| error | \(d_u\) | expected decision loss |
| ruin | \(r_u\) | probability of ever crossing the stated ruin boundary by the horizon |
| bits | \(b_u\) | sum of conditional informations across the paid ports \(u\) uses |
| heat | \(q_u\) | expected heat leaving the memory bath, when the charge is physical |

The **joint attainable set** \(\mathcal{A}\) is the set of tuples \((c_u, d_u, r_u, b_u, q_u)\) realized by causal policies in the legal class. A coordinate that the specification does not meter is omitted, not set to zero. Heat is the charge in the thermal class; it is not a second copy of a money charge.

**Joint statement.** A tuple outside the bounds of §1 is not in \(\mathcal{A}\). A tuple whose heat lies below the floor of §2 is not in \(\mathcal{A}\) for that physical class, even if §1 allows it. Among tuples in \(\mathcal{A}\), §3 ranks them by the curve \(\varepsilon\mapsto V_\varepsilon\), one value at each ruin cap, with no single cap declared universal. Among heritable microstates whose ledger \(J\) is a point of that curve (or a named upper or lower bound on one), §4 gives the stationary occupation and the finite-horizon occupation. When a physical lower bound and a constructed upper bound are in the same units as \(J\), the last theorem of §4 turns them into an upper bound on architecture odds without listing the microstates.

## 1. Impossible: causality and information

**Theorem (blind comparison; PROVED, finite case).** This is the conditional-marginal form in `theory/universal-floor-2026-12-05/STEP_04_causal_network.md`. It is not a heat bound. Fix a finite causal experiment, possibly a hierarchy or a changing swarm, run to a deadline. At each paid observation port \(t\), specify the full past \(H_t\) (including the current latent world state) and the pre-read free information \(G_t=f_t(H_t)\) available to its receiver. Omitted opportunities, stopping decisions and timing signals are represented, with a null symbol if needed. Free public signals, clocks, and actions that steer the world stay available. A blind replacement at a cut may synthesize any symbol from \(G_t\) and local randomization, and from no paid observation. Let \(D_0\) be the least blind mean loss in this same causal architecture. Do not impose on that comparison a cap the comparison distribution might violate. For a realized strategy \(P\), with loss \(\ell(\mathrm{path})\in[0,1]\) and \(\mathbb{E}_P\ell\le D<D_0\),

\[
B(P)\,:=\,\sum_t I_P(V_t;H_t\mid G_t)\ \ge\ \mathrm{kl}_2(D\Vert D_0).
\]

Logs are base two, and \(\mathrm{kl}_2\) is Bernoulli relative entropy,

\[
\mathrm{kl}_2(a\Vert b)=a\log_2\frac{a}{b}+(1-a)\log_2\frac{1-a}{1-b}.
\]

The result is nonstationary, permits feedback and arbitrary finite channel kernels, and makes no optimal-selection assumption. It says something even without an economic price. For loss at or above blind performance the bound is zero. The same statement applies to a ruin indicator. If the channels are already free in the chosen account, this is still an information bound, not a bound on that account.

*Proof.* Construct one blind path distribution \(Q\) by leaving every non-cut conditional kernel unchanged, including later action-dependent world transitions, and replacing each paid kernel \(P(V_t\mid H_t)\) by the conditional marginal \(P(V_t\mid G_t)\) taken under \(P\). Off the support of \(P\), any valid kernel may be used. On a finite alphabet, positivity on every \(P\)-path follows by finite conditional averaging. Factoring both path distributions and taking the \(P\)-expectation gives exactly

\[
\mathrm{KL}_2(P\Vert Q)=B(P).
\]

One cut shows the cancellation. With history weight \(\mu(h)\), paid kernels \(K\) and \(K'=P(\cdot\mid G)\), and a shared downstream kernel \(R\) that sums to 1,

\[
\sum_{h,v,r}\mu(h)\,K(v\mid h)\,R(r\mid h,v)
\log_2\frac{K(v\mid h)}{K'(v\mid h)}
=\sum_h\mu(h)\sum_v K(v\mid h)\log_2\frac{K(v\mid h)}{K'(v\mid h)},
\]

because the ratio does not depend on \(r\). That inner sum is the conditional mutual information at the cut. Any other blind kernel \(b_t(\cdot\mid G_t)\) adds \(\sum_t\mathbb{E}_P\mathrm{KL}_2\bigl(P(\cdot\mid G_t)\Vert b_t\bigr)\ge 0\). The conditional marginal is the KL projection at the specified cuts. It is not asserted to be the blind replacement with the best score. Append a Bernoulli coin with probability \(\ell\) of landing on one, using the same coin kernel under \(P\) and under \(Q\). The coin does not change the path divergence. Log-sum after marginalizing the path gives

\[
B(P)\ge\mathrm{kl}_2(\mathbb{E}_P\ell\Vert\mathbb{E}_Q\ell).
\]

\(Q\) is a blind policy, so \(\mathbb{E}_Q\ell\ge D_0\). For \(0<a\le b<1\),

\[
\frac{\partial}{\partial b}\mathrm{kl}_2(a\Vert b)=\frac{b-a}{b(1-b)\ln 2}\ge 0,
\qquad
\frac{\partial}{\partial a}\mathrm{kl}_2(a\Vert b)=\frac{1}{\ln 2}\ln\frac{a(1-b)}{b(1-a)}\le 0.
\]

Bernoulli KL therefore increases in its second argument and decreases in its first on this triangle, and \(B(P)\ge\mathrm{kl}_2(D\Vert D_0)\). The bound is sharp for at least one family: a fair hidden bit, one binary-symmetric read of error \(D\le 1/2\), and the report of that read, with \(D_0=1/2\) and \(B=1-h_2(D)\). ∎

An arbitrary blind distribution is not this \(Q\). A policy that is already a function of \(G_t\) has \(B(P)=0\), and its conditional-marginal replacement has the same mean loss, so \(D_0\) cannot sit strictly above that mean. Feeding the numbers \(0.1\) and \(0.9\) to \(\mathrm{kl}_2\) produces about \(2.536\) bits and does not lower-bound that zero. The identity uses \(P(V_t\mid G_t)\), then compares with the best blind mean.

The same coin argument with the ruin indicator in place of \(\ell\) bounds information about ruin. One application does not bound loss and ruin by the sum of two binary divergences. A free port contributes nothing to \(B(P)\), because it was not replaced.

**Theorem (technology price; PROVED from the previous bound).** Let \(D_0\) be the least blind mean loss of the previous theorem. Let \(C^*(b)\) be the infimum of expected charge over policies in the class that acquire at least \(b\) counted bits, and let \(g(d)=\mathrm{kl}_2(d\Vert D_0)\) for \(d<D_0\) and \(g(d)=0\) otherwise. Any causal policy whose loss is some \(d\le D\) then has staked cost at least

\[
\inf_{0\le d\le D}\bigl(C^*(g(d))+wd\bigr).
\]

*Proof.* The policy acquires at least \(g(d)\) bits by the previous theorem (or zero, if \(d\ge D_0\)). Its charge is therefore at least \(C^*(g(d))\), and its staked cost is at least \(C^*(g(d))+wd\). The infimum over policies is at least the infimum of that lower bound. ∎

\(C^*\) is a property of the meter, not of the task. Two reads of the same bit can have different charges. A constant price per bit need not meet \(C^*\) at every accuracy. Adding a lower bound to a charge already paid double-counts; for design, use the joint tuple.

## 2. Achievable: physics and constructions

**Landauer reset (KNOWN).** Erasing an unbiased bit with no side information, into a single bath at temperature \(T\), costs at least \(k_BT\ln 2\) of heat on average. One sentence of the argument: the bit begins in one of two equally likely states and ends in a fixed state, so the Shannon entropy of the logical record falls by \(\ln 2\) nats, and a bath that accepts that entropy at temperature \(T\) receives at least \(k_BT\ln 2\). This prices an erasure, not a sensed bit. A policy can acquire a bit and erase nothing. In the attainable set this is a lower bound on the heat coordinate of those policies that do erase, not on every tuple.

**Full-read tracking (PROVED-IN-CLASS, cited).** In an exogenous finite irreducible world, stationary memory heat is at least \(k_BT\) times the learning rate needed to hold a given loss. The flux floor \(\Phi_X(D)\) is that rate, in nats per unit time, for a full read. Equality is an infimum over fast memories, not a claim that a given machine attains it. Steering can move the flux; a lower bound on total entropy production is then not a positive error-only bound on memory heat. The statements and their hypotheses are `theory/unified-2026-12-05/COMPANION.md` and `theory/flux-floor-2026-12-04/NOTE.md`.

**Theorem (noisy-sensor floor; PROVED-IN-CLASS).** Let \(w_{xy}>0\) be a finite fresh channel from a world state \(x\) to a sensor symbol \(y\): the symbol on a memory edge is an independent draw from \(w\), and the channel is informative in the sense that its rows are not proportional. A positive marginal \(P(Y\mid X)\) is not this hypothesis. Define the log-likelihood oscillation

\[
R=\min_g\max_y\Bigl(\max_x(\log w_{xy}-g_x)-\min_x(\log w_{xy}-g_x)\Bigr)>0,
\]

the minimum running over real potentials \(g\) on the world states, and set \(C=\coth^2(R/4)\). On every finite stationary memory graph with positive occupied posteriors,

\[
q \;\ge\; C\,l_X
\]

in units of \(k_BT\) times nats, where \(l_X\) is the net information flow of the joint design (memory and world together), the quantity of the certificate in `theory/universal-floor-2026-12-05/STEP_02_multistate_certificate.md` and of the feedback identity in `theory/FEEDBACK_FLOOR_2026-11-23.md` §3. Under steering of the world this flow can be negative, and then the inequality is not a positive floor. For an exogenous irreducible world, \(l_X\) is the flux-weighted divergence of the memory's conditionals, which is at least the full-read flux floor \(\Phi_X(D)\) at the loss budget by data processing, so \(q\ge C\,\Phi_X(D)\); since \(C>1\), that is a strict premium over the full-read floor whenever \(\Phi_X(D)>0\). A design that holds a loss with \(\Phi_X(D)=0\), such as blind operation, gets no premium. This holds with or without steering of the world by the memory. It does not hold for every noisy sensor: a revealing erasure can meet the full-read floor in the fast model, and noise on a coordinate the loss ignores need not raise memory heat.

**Fresh traffic, not a positive marginal.** The factor \(C\) multiplies fresh-channel traffic, the independent draw from \(w\) on each memory edge. It does not apply to every sensor whose marginal \(P(Y\mid X)\) has non-proportional rows. The finite-refresh XOR sensor \(Y=X\oplus N\), with the noise bit \(N\) refreshing at a finite rate \(\nu\), has that marginal equal to a binary symmetric channel of crossover \(e\). At \(r=1\), \(e=0.2\), \(\nu=r\) and Hamming loss at most \(0.35\), the fast-channel reading of the marginal would require heat at least \(C\Phi_X(0.35)=9\Phi_X(0.35)=1.6714\ldots\). An explicit two-state memory on the joint chain \((X,N)\) holds that loss at heat \(0.8183\ldots\), below \(1.6714\ldots\). The same design sits above the full-read floor \(\Phi_X(0.35)=0.1857\ldots\): what fails is the fast-channel factor \(C\) on a marginal that is only positive, not fresh traffic. Paper 1 (`papers/paper1/NOISY_SENSOR_PAPER.tex`, the finite-refresh benchmark beside its fast-channel floor) already separates these two models. This sentence does not change Paper 1. The rates and both heats are checked by `tools/test_unified_heat_scope.py`.

*Binary symmetric channel.* Let the crossover be \(e\in(0,1/2)\). Then \(\log w_{y=x}-\log w_{y\neq x}=\log((1-e)/e)\), and the two directed log-likelihood ratios are \(\pm\log((1-e)/e)\). Centering \(g\) at the midpoint of that interval makes the oscillation of each symbol equal to \(\log((1-e)/e)\), and neither symbol can be made smaller. So \(R=\log((1-e)/e)\) and the multiplier is \(\coth^2\bigl(\tfrac14\log((1-e)/e)\bigr)\). As \(e\to 0\), \(R\to\infty\) and \(C\to 1\): a vanishing crossover does not keep a strict premium. As \(e\to 1/2\), \(R\to 0\) and \(C\to\infty\), which is the right degeneracy, because a useless sensor cannot hold a non-blind loss at finite heat.

*Proof of the multiplier.* The minimum that defines \(R\) is a linear program: \((\log w_{iy}-g_i)-(\log w_{jy}-g_j)\le R\) for all states \(i,j\) and symbols \(y\). Fix \(g\) at one state. A finite sublevel set bounds the other coordinates, so a minimizer exists. \(R=0\) means the columns are proportional, hence the rows agree after row normalization, which is the uninformative case excluded above. Set \(d_x=e^{g_x}>0\).

On one memory edge from \(s\) to \(t\), with one active reading \(y\) and forward and backward rates \(a,b>0\), interpolate the hidden mass \(M_x=(1-\theta)a p_{xs}+\theta b p_{xt}\) for \(\theta\in[0,1]\). Write \(U=\sum_x M_x\), \(T=\sum_x w_{xy}M_x\), \(q=M/U\), \(u_x=w_{xy}M_x/T\), \(v_x=d_x M_x/\sum d M\), and \(k_x=(\log M_x)'\). The probability current \(j=-T'\) and the state currents \(J_x=-(Tu_x)'\) are constant along the edge. The reading's information and the adjusted heat are the integrals

\begin{align*}
I_y&=\int\bigl(j(\mathbb{E}_u k-\mathbb{E}_q k)-T\mathrm{Var}_u k\bigr)\,d\theta,\\
j\log\frac{U(0)}{U(1)}&=\int\bigl(j^2/T+j(\mathbb{E}_u k-\mathbb{E}_q k)\bigr)\,d\theta.
\end{align*}

Subtract \(C I_y\) and a telescoping potential \(j\Delta G\) with \(G(q)=-(C-1)\log\sum_x d_x q_x\). The integrand that remains is

\[
j^2/T+(C-1)j(\mathbb{E}_v k-\mathbb{E}_u k)+C T\mathrm{Var}_u k.
\]

Set \(r_x=d_x/w_{xy}\). The hypothesis on \(R\) puts every \(r_x\) in an interval \([a_0,b_0]\) with \(b_0/a_0\le e^R\). Cauchy–Schwarz bounds \(|\mathbb{E}_v k-\mathbb{E}_u k|\) by \(\sqrt{\mathrm{Var}_u k}\cdot\sqrt{\mathrm{Var}_u r}/\mathbb{E}_u r\). The variance of a random variable lying in \([a_0,b_0]\) is at most \((b_0-t)(t-a_0)\) at mean \(t\), and \((b_0-t)(t-a_0)/t^2\le(b_0-a_0)^2/(4a_0 b_0)\). The resulting factor on the standard deviation is at most \(\sinh(R/2)=2\sqrt{C}/(C-1)\) when \(C>1\). The quadratic form in \((j,\sqrt{\mathrm{Var}})\) is then nonnegative. Summing edges, the potential increments cancel at stationarity, because a stationary memory has no net circulation of a state function, and a world transition does not itself move the memory state. What survives is \(q\ge C l_X\).

For two world states the same algebra is centering the log-likelihood interval, which is the binary symmetric calculation above. The exogenous replacement of \(l_X\) by \(\Phi_X(D)\) is data processing from the full-read flux identity. The reviewed writeup of this argument is `theory/universal-floor-2026-12-05/STEP_02_multistate_certificate.md`. Finite-speed strictness for the fair telegraph with XOR refresh, at each fixed positive finite refresh rate, is Step 06 of that note; the gap is not given in closed form. ∎

**What a construction does.** An explicit policy (a cache layout, a filter, a reset schedule) puts one tuple into \(\mathcal{A}\) and supplies an upper bound on \(V_\varepsilon\) at its ruin probability. A floor supplies a lower bound. The two are not added. A sensor floor says every physical policy pays at least \(C\Phi_X(D)\) of heat at loss \(D\). A construction says some policy pays at most a named heat. Between them the optimal heat is bracketed: it is at least the floor and at most the construction's charge. That does not say every value in the bracket is attainable (filling it would need an interpolation or mixing argument). §4 can use the two ends as \(L_B\) and \(U_A\).

## 3. Preferable: design, with the curve kept whole

The design objective is the one in `CORE.md`, copied and not rewritten:

$$V_\epsilon=\inf_{u:\,r_u\le\epsilon} (c_u+w d_u).$$

The infimum runs over causal policies in the legal class with ruin probability at most \(\varepsilon\). Here \(c_u\) is the charge, \(d_u\) the expected loss, \(w\ge 0\) the stake, and \(r_u\) the ruin probability. In the thermal class, when heat is the only charge that differs between plans, the same objective is \(J=\dot Q+w\mathbb{E}[\ell]\) subject to \(P(\mathrm{ruin})\le\varepsilon\). Temperature does not set \(w\).

The object a designer reports is the **curve** \(\varepsilon\mapsto V_\varepsilon\), for every cap the specification allows. It is not a single cap, and it is not a universal ruin cutoff.

**Theorem (the curve; PROVED).** On a fixed legal class, \(\varepsilon\mapsto V_\varepsilon\) is nonincreasing. With pure plans only it can be a step; on a class that contains the free public draw between its plans it can be strictly decreasing on a nonempty interval of caps. Feasibility and optimality can change with the cap, so two caps can have different optimal policies (the cost ordering of two policies that stay feasible cannot reverse as the cap changes). There is therefore no number \(\varepsilon_\star\), independent of the menu, such that "ruin at most \(\varepsilon_\star\)" reproduces \(V_\varepsilon\) at every other cap.

*Proof.* If \(\varepsilon\le\varepsilon'\) then every policy feasible at \(\varepsilon\) is feasible at \(\varepsilon'\), so the infimum cannot rise. For the strict drop and the change of optimum, two policies suffice. Let \(A\) have charge \(0\) and ruin \(1/2\), and let \(B\) have charge \(1\) and ruin \(0\), with the same loss, so the stake term cancels in the comparison. With these two pure plans alone, \(V_\varepsilon=0\) for every \(\varepsilon\ge 1/2\), by using \(A\), and \(V_\varepsilon=1\) for every \(\varepsilon<1/2\), because only \(B\) is feasible: a step, not a strict decrease. At a cap of \(1/2\) the optimum is \(A\). At a cap of \(0\) the optimum is \(B\). Now let the class also contain the free public draw: play \(A\) with probability \(p\) and \(B\) otherwise, which has ruin \(p/2\) and charge \(1-p\). Then for \(0\le\varepsilon\le 1/2\) the best \(p\) is \(2\varepsilon\), and \(V_\varepsilon=1-\min(1,2\varepsilon)\), strictly decreasing on \([0,1/2]\) (it is \(1,\,1/2,\,0\) at the caps \(0,\,1/4,\,1/2\)) and \(0\) beyond. A rule that keeps only "the policy inside a fixed ruin cutoff" picks one of the plans and is wrong at the other cap. ∎

**Theorem (supporting price along the curve; PROVED-IN-CLASS).** On a finite menu, with a free public draw that averages charge and ruin before the draw, every feasible single cap \(\varepsilon\), including the smallest reachable ruin, has a finite multiplier \(\lambda\ge 0\) with

\[
V_\varepsilon=\max_{\lambda\ge 0}\min_i\bigl(J_i+\lambda(r_i-\varepsilon)\bigr).
\]

An optimal draw meets the cap, puts mass only on minimizing rows, and satisfies \(\lambda(r-\varepsilon)=0\). A row that ties under the penalized score can miss the cap. A pure menu, with no public draw, can have a gap between \(V_\varepsilon\) and that dual.

*Proof.* The public draws are the convex hull of the finitely many pairs \((r_i, J_i)\). Feasibility at cap \(\varepsilon\) is a closed convex set in the plane cut by \(r\le\varepsilon\), and \(V_\varepsilon\) is the least \(J\) in that set. A convex set in the plane has a supporting line at a boundary minimum: \(J+\lambda r\) is at least \(V_\varepsilon+\lambda\varepsilon\) everywhere on the hull, for some \(\lambda\ge 0\), which rearranges into the dual. Complementary slackness \(\lambda(r-\varepsilon)=0\) is the statement that a positive price is charged only when the cap binds. Without the public draw the feasible set need not be convex, and the same line can sit strictly below \(V_\varepsilon\). The finite-menu case with the slackness conditions is Theorem Pε of `CORE.md`. ∎

Restricting the menu cannot lower \(V_\varepsilon\). A free option the parts can ignore cannot raise it. Survival, read as minimizing \(r_u\) alone, selects the leftmost point of the curve and does not rank the policies that sit above that ruin. Theorem U is the comparison of two feasible policies at the **same** cap: the replacement wins exactly when the stake times the loss it saves exceeds its extra charge.

## 4. Arises and persists: selection with multiplicity

The population does not optimize \(V_\varepsilon\). It copies heritable microstates. A microstate is a genotype, a design that is actually transmitted, or any other unit the preregistration names. It is not a label internal to a solver. Dominated microstates stay in the sum. Throughout, \(\beta>0\), and \(\log\) is natural.

### 4.1 Accessibility-weighted stationary weight

**Theorem (accessibility-weighted Moran; PROVED in this class).** Assume:

1. A finite set \(S\) of heritable microstates, and a haploid Moran population of size \(N\ge 2\).
2. Weak mutation: \(N\mu\ll 1\). The population is monomorphic almost always. The state of the limiting chain is the currently fixed microstate, and a jump is a proposal followed by fixation or loss.
3. No frequency dependence. Wrightian fitness \(r_i=\exp(-\alpha J_i)\) with \(\alpha>0\) constant on \(S\). Set \(\beta=\alpha(N-1)\).
4. Neutral proposal rates \(q_{ij}\ge 0\) for \(i\neq j\): the rate at which \(j\) is proposed in a population fixed for \(i\). The directed graph of positive rates is irreducible.
5. **Reversible proposals.** There is a positive weight \(\mu\) with \(\mu_i q_{ij}=\mu_j q_{ji}\) for all \(i\neq j\).

Then the substitution chain has a unique stationary distribution, and

\[
\pi_i\;\propto\;\mu_i\exp(-\beta J_i).
\]

Equal clocks on an undirected graph are the special case \(\mu\) constant, which is Sella and Hirsh (2005) as already stated in `theory/SELECTION_AXIOMS.md`. The factor \(\mu_i\) is the neutral accessibility of \(i\). It is not a solver's multiplicity of labels for one microstate.

*Proof.* A mutant \(j\) arising in a monomorphic population of type \(i\) fixes with probability \(\varphi_{i\to j}=(1-\rho)/(1-\rho^N)\) when \(\rho=r_i/r_j\neq 1\), and with probability \(1/N\) when \(r_i=r_j\). The substitution rate is \(v_{ij}=q_{ij}\varphi_{i\to j}\). The fixation ratio is the one in the selection-axiom note: with \(\rho=r_i/r_j\),

\[
\varphi_{i\to j}=\frac{1-\rho}{1-\rho^N}=\frac{\rho-1}{\rho^N-1},\qquad
\varphi_{j\to i}=\rho^{N-1}\frac{\rho-1}{\rho^N-1},
\]

so \(\varphi_{j\to i}/\varphi_{i\to j}=\rho^{N-1}=(r_i/r_j)^{N-1}\). (When \(r_i=r_j\) both fixation probabilities are \(1/N\) and the ratio is 1, which agrees.) Therefore

\[
\frac{v_{ij}}{v_{ji}}=\frac{q_{ij}}{q_{ji}}\Bigl(\frac{r_j}{r_i}\Bigr)^{N-1}
=\frac{\mu_j}{\mu_i}\exp\bigl(-\beta(J_j-J_i)\bigr),
\]

where the second step is reversibility of \(q\). Set \(\pi_i\propto\mu_i\exp(-\beta J_i)\). Then \(\pi_i/\pi_j=(\mu_i/\mu_j)\exp(-\beta(J_i-J_j))\), and

\[
\frac{\pi_i v_{ij}}{\pi_j v_{ji}}=1.
\]

Detailed balance holds on every edge with \(q_{ij}>0\). Irreducibility gives a single communicating class, so the stationary distribution is unique and is \(\pi\). ∎

**Non-reversible proposals.** Drop hypothesis 5. Detailed balance of \(q\) may fail: the Kolmogorov product of rates around a directed cycle need not equal the product around the reverse cycle, and then no positive \(\mu\) satisfies \(\mu_i q_{ij}=\mu_j q_{ji}\). The substitution chain is still a finite irreducible continuous-time chain, so it still has a unique stationary distribution, but the proof above has nothing to multiply. The distribution is given by the **Markov chain tree formula**. For each state \(i\), let \(\mathcal{T}_i\) be the set of spanning arborescences directed toward \(i\) (each other state has one outgoing edge, and every edge points along the unique path into \(i\)). Then

\[
\pi_i\;\propto\;\sum_{A\in\mathcal{T}_i}\prod_{(u\to w)\in A} v_{uw}.
\]

This weight is not in general of Gibbs form \(\mu_i e^{-\beta J_i}\) for the stationary distribution \(\mu\) of the neutral proposal, and the example below is one where it is not. Reweighting that \(\mu\) by the fitness factor is a different formula, and in general it is the wrong one. (With all fitnesses equal, every fixation probability is \(1/N\), the substitution generator is the neutral generator scaled by \(1/N\), and the Gibbs reweighting returns the neutral distribution: the formula can hold for special fitnesses even with a nonreversible proposal.)

*Counterexample (exact).* Three states, \(N=2\), \(\alpha=\ln 2\), so \(\beta=\ln 2\) and fixation is \(\varphi_{i\to j}=r_j/(r_i+r_j)\). Costs \((J_0,J_1,J_2)=(0,0,1)\), hence fitnesses \((1,1,1/2)\). Neutral proposal rates: \(3\) along \(0\to 1\to 2\to 0\) and \(1\) on each reverse edge. The cycle products are \(3\cdot 3\cdot 3\) and \(1\cdot 1\cdot 1\), so the proposal is not reversible. Its neutral stationary distribution is uniform, by symmetry: \(\mu=(1/3,1/3,1/3)\). The Gibbs reweighting \(\mu_i e^{-\beta J_i}\) is

\[
\bigl(\tfrac25,\tfrac25,\tfrac15\bigr).
\]

The substitution rates are \(v_{01}=3/2\), \(v_{02}=1/3\), \(v_{10}=1/2\), \(v_{12}=1\), \(v_{20}=2\), \(v_{21}=2/3\). The tree formula and the linear balance equations \(\pi Q=0\) both give

\[
\pi=\bigl(\tfrac{15}{43},\tfrac{19}{43},\tfrac{9}{43}\bigr),
\]

which is not the Gibbs reweighting. `tools/test_selection_solver.py` checks the two computations against these fractions.

### 4.2 Architecture free energy

Partition the accessible microstates into architectures \(a\). Write \(J^\star_a=\min_{i\in a}J_i\) and the **neutral-accessible multiplicity**

\[
M_a(\beta)=\sum_{i\in a}\mu_i\exp\bigl(-\beta(J_i-J^\star_a)\bigr).
\]

\(M_a\) sums over heritable microstates. Two solver rows that decode to one microstate are one term. States with \(\mu_i=0\) contribute nothing: they are not neutral-accessible.

**Theorem (free energy and odds; PROVED).** Define

\[
F_\beta(a)=J^\star_a-\frac1\beta\log M_a(\beta).
\]

The stationary mass of the architecture is \(P(a)\propto\exp(-\beta F_\beta(a))\). In particular, for two architectures,

\[
\frac{P(B)}{P(A)}=\exp\bigl(-\beta(F_\beta(B)-F_\beta(A))\bigr)
=\frac{M_B(\beta)}{M_A(\beta)}\exp\bigl(-\beta(J^\star_B-J^\star_A)\bigr).
\]

The ratio \(M_B/M_A\) is invariant under scaling every \(\mu_i\) by the same positive constant. Reports of this theorem use that ratio, not a raw \(M_a\), so a choice of normalization cannot move the odds.

*Proof.* The architecture weight is

\[
W(a)=\sum_{i\in a}\mu_i e^{-\beta J_i}
=e^{-\beta J^\star_a}\sum_{i\in a}\mu_i e^{-\beta(J_i-J^\star_a)}
=e^{-\beta J^\star_a}M_a(\beta)
=\exp(-\beta F_\beta(a)).
\]

Stationary mass is proportional to \(W(a)\) because \(\pi\) is proportional to \(\mu e^{-\beta J}\) and the architecture is a union of microstates. The odds are \(W(B)/W(A)\). Scaling \(\mu\) by \(c>0\) scales \(M_A\) and \(M_B\) by \(c\), and the ratio is unchanged. ∎

**Theorem (reversal; PROVED).** Let \(\Delta=J^\star_B-J^\star_A\). If \(\Delta>0\), architecture \(B\) is strictly worse at its best microstate and still carries more stationary mass than \(A\) whenever

\[
\log\frac{M_B(\beta)}{M_A(\beta)}>\beta\Delta.
\]

At equality the masses agree. The threshold is a comparison of a multiplicity ratio with a scaled cost gap. It is not a comparison of \(J^\star_A\) with \(J^\star_B\) alone.

*Proof.* From the odds formula, \(P(B)>P(A)\) if and only if \(M_B/M_A>\exp(\beta\Delta)\), and the logarithm is increasing. ∎

**Worked reversal, five states.** One microstate in \(A\) at cost \(1\), four in \(B\) at cost \(2\), neutral weight \(1/5\) on each. Then \(J^\star_A=1\), \(J^\star_B=2\), \(\Delta=1\), and \(M_B/M_A=4\), the weights \(1/5\) canceling. So \(\log(M_B/M_A)=\log 4\), and

\[
\frac{P(B)}{P(A)}=4e^{-\beta},\qquad \log\frac{P(B)}{P(A)}=\log 4-\beta.
\]

At \(\beta=\ln 2,\ln 4,\ln 8\) the odds are \(2\), \(1\) and \(1/2\). The worse class wins at the first value, ties at the second, and loses at the third. All four inferior states are inside the sum. Dropping them would report odds \(0\).

**Worked reversal, outside the old \(10/\beta\) band.** Let \(A\) contain one microstate at cost \(J^\star\), and let \(B\) contain \(2^{20}\) microstates, each at cost \(J^\star+11/\beta\), with every neutral weight equal. Then each state of \(B\) sits at the minimum of \(B\), so \(M_B/M_A=2^{20}\) and \(\beta\Delta=11\). Since \(20\ln 2>11\),

\[
\log\frac{M_B}{M_A}=20\ln 2>11=\beta\Delta,
\]

and \(B\) wins. The odds and the mass on the worse class are

\[
\frac{P(B)}{P(A)}=2^{20}e^{-11},\qquad
P(B)=\frac{2^{20}e^{-11}}{1+2^{20}e^{-11}}=0.94598391\ldots,
\]

which is \(94.598\%\) to three decimal places. Every one of those microstates has excess \(11/\beta\) over the global minimum. The old absolute band of width \(10/\beta\), derived in the next subsection, does not contain them. So \(94.598\%\) of the stationary mass sits in the worse class and outside that band. A prediction that the population lies within \(10/\beta\) of the best cost is false for this menu family: at each \(\beta\) the menu is built with the gap \(11/\beta\), so the menu changes with \(\beta\). For one fixed menu with a fixed gap of \(11\), the worse-architecture mass is \(0.94598391\) at \(\beta=1\) and \(0.00029241\) at \(\beta=2\), and it goes to \(0\) as \(\beta\to\infty\). The example refutes a universal finite-strength coverage rule across menus; it does not refute concentration at increasing selection strength on a fixed finite menu with a fixed positive gap. The menu is small enough to write down: it is one state against \(2^{20}\) states one gap further out. `tools/selection_solver.py` aggregates the equal-cost states of \(B\) into one cell of neutral weight \(2^{20}\) and checks the mass.

### 4.3 The exact coverage band

**Definition.** Let \(J^\star=\min_i J_i\) over accessible microstates, and let \(c\in(0,1]\). The **accessibility-adjusted coverage band** is the quantile

\[
\mathrm{band}_\beta(c)=\min\bigl\{t\ge 0:\pi(J\le J^\star+t)\ge c\bigr\}.
\]

It is computed from \((\mu, J, \beta)\), not from a universal multiple of \(1/\beta\). The default level used by the solver is \(c=0.99\).

**The old band, and what replaces it for a new prediction.** `theory/SELECTION_AXIOMS.md` records the repository's qualification threshold \(\varepsilon=10/(\sigma N_e)\) as a fractional gap, with the factor \(10\) a conservative choice of the repository rather than a constant derived from a population-genetic theorem. Under the log-linear map, at a positive minimum, \(\beta=\sigma N_e/J^\star\) at leading order when \(N_e\) is the Sella–Hirsh exponent of the named process. A fractional gap of \(10/(\sigma N_e)\) is then an absolute gap of

\[
J^\star\cdot\frac{10}{\sigma N_e}=\frac{10}{\beta}.
\]

That absolute width is what the \(2^{20}\) menu sits outside. It is not \(\mathrm{band}_\beta(c)\).

**Rule for new predictions only.** A prediction registered after this note, whose object is the stationary occupation of a fully specified finite menu, uses \(\mathrm{band}_\beta(c)\) at a preregistered level \(c\), or states the odds \(P(B)/P(A)\). It does not use \(10/(\sigma N_e)\) as if it were the stationary quantile. This rule does not reach backward. Locked predictions keep the band, the split and the scoring rule they were locked with. T27 stays failed. Its P3 failure is not rewritten, refit or excused by the quantile above. Nothing in this file is an input to a rescoring of T27, of any hash-locked preregistration, or of any row already marked on the claim ledger.

**Sixty-pair check of the quantile.** Sixty independent binary pairs, neutral weight \(1/2\) on each local state, cost \(0\) or \(1\), at \(\beta=\ln 2\), have total weight \((3/4)^{60}\), mean cost \(20\), and cost distribution \(\mathrm{Binomial}(60,1/3)\). An architecture factor with neutral weights \(2/3\) and \(1/3\) at cost \(0\) makes the odds exactly \(1/2\) without moving the cost distribution. The old absolute band at this \(\beta\) is \(10/\ln 2=14.426\ldots\), so the integer costs inside it are the costs at most \(14\). The stationary mass there is

\[
\sum_{k=0}^{14}\binom{60}{k}\Bigl(\frac13\Bigr)^k\Bigl(\frac23\Bigr)^{60-k}=0.06295897\ldots,
\]

which is \(6.296\%\) to three decimal places. The exact \(0.99\) band is \(29\): the binomial mass through \(28\) is below \(0.99\), and the mass through \(29\) is above it. A band of \(14\) would have covered about six percent of this population. The sum-product elimination on the path of pairs reproduces the binomial weights exactly, as rational numbers, in `tools/test_selection_solver.py`.

### 4.4 Finite horizon

The stationary weight is the occupation after mixing. A deadline \(T<\infty\) does not justify it.

**Theorem (truncated uniformization; PROVED, with an explicit tail).** Let \(Q\) be the rate matrix of a finite continuous-time chain, \(p_0\) a row distribution, \(T\ge 0\), and \(\lambda\ge\max_i(-Q_{ii})\). Set \(P=I+Q/\lambda\), a row-stochastic matrix. Then

\[
p_0 e^{QT}=\sum_{k=0}^\infty e^{-\lambda T}\frac{(\lambda T)^k}{k!}\,p_0 P^k.
\]

The L1 distance from the partial sum through \(K\) to the full sum is at most the Poisson\((\lambda T)\) tail \(\sum_{k>K}e^{-\lambda T}(\lambda T)^k/k!\), because each \(P^k\) preserves the L1 mass of a nonnegative row.

*Proof.* \(e^{QT}=e^{-\lambda T}e^{\lambda T(I+Q/\lambda)}=e^{-\lambda T}e^{(\lambda T)P}\), and the exponential series of \(P\) is the Poisson mixture. The omitted terms are a mixture of stochastic matrices against a nonnegative row, so they move at most the omitted Poisson mass in L1. ∎

The solver truncates at a declared tail and does not renormalize, so a deficit in the reported mass is visible. On the two-state rate matrix \(Q=\bigl(\begin{smallmatrix}-2&2\\1&-1\end{smallmatrix}\bigr)\), started at the first state, the second coordinate at time \(T=1\) equals \(2(1-e^{-3})/3\). The eigenvalue gap of \(Q\) is \(3\), and the stationary mass on the second state is \(2/3\), so the closed form is \(\tfrac23(1-e^{-3T})\) at \(T=1\). The truncation matches it to an absolute error below \(10^{-12}\) in the test file.

Architecture odds and \(\mathrm{band}(c)\) at a deadline are the same functionals applied to \(p_0 e^{QT}\), not to \(\pi\). They answer "what is occupied by time \(T\)". They are the wrong object for a stationary prediction, and \(\pi\) is the wrong object for a deadline.

### 4.5 From a physical bound to an odds bound

**Theorem (physics-to-selection composition; PROVED).** Let the selection ledger \(J\) be in the same units as the bounds below. Let \(L_B\) be a lower bound on \(J_i\) for every accessible microstate in architecture \(B\), and write \(\mu(B)=\sum_{i\in B}\mu_i\). Let \(a^\star\in A\) be one accessible microstate with \(J_{a^\star}\le U_A\) and \(\mu_{a^\star}\ge m_A>0\). Then

\[
\frac{P(B)}{P(A)}\;\le\;\frac{\mu(B)}{m_A}\exp\bigl(-\beta(L_B-U_A)\bigr).
\]

\(L_B\) may be a blind-bit bound, a Landauer erasure, or the noisy-sensor floor \(C\Phi_X(D)\), once that quantity has been converted into the ledger's units at the loss the class is holding. \(U_A\) must bound the whole ledger value \(J_{a^\star}\) of the constructed microstate, including every other staked loss the ledger carries, not only the charge of the construction; and a floor on one term of the ledger is a lower bound on \(J_i\) only when the remaining terms are nonnegative. If the conversion of units is not the identity, the inequality is not licensed.

*Proof.* For \(i\in B\), \(J_i\ge L_B\), so \(e^{-\beta J_i}\le e^{-\beta L_B}\) and

\[
W(B)=\sum_{i\in B}\mu_i e^{-\beta J_i}\le\mu(B)\,e^{-\beta L_B}.
\]

The denominator keeps one microstate:

\[
W(A)\ge\mu_{a^\star}e^{-\beta J_{a^\star}}\ge m_A e^{-\beta U_A}.
\]

Divide. ∎

A floor alone does not upper-bound the odds: without a positive \(m_A\) on some constructed state of \(A\), the denominator may be arbitrarily small. A construction alone does not upper-bound them either: without \(L_B\), states of \(B\) may be as cheap as the construction. The composition uses one of each, in one currency.

### 4.6 Four ways to read a miss

A **miss**, relative to a preregistered predicted set \(S\), is an observed heritable microstate \(i\notin S\). The default stationary prediction at level \(c\) is the band \(S=\{j:J_j\le J^\star+\mathrm{band}_\beta(c)\}\) of the free-energy calculation the preregistration named. The following tests use only objects fixed in that preregistration: the proposal graph, the initial support, the deadline \(T\) (or \(\infty\)), the neutral weights, the selection ledger \(J\), the design objective \(J^{\mathrm{des}}=c_u+wd_u\) with ruin kept as a cap, and the level \(c\).

**Theorem (four-way reading of a miss; PROVED as a classification).** Apply the tests in order and stop at the first success. At most one label is returned.

1. **Unreachable.** No directed path of positive proposal rate runs from the preregistered initial support to \(i\). The chain assigns \(i\) probability zero at every time. The support, not the strength \(\beta\), was wrong.
2. **Not yet mixed.** \(i\) is reachable, the preregistered horizon \(T\) is finite, and \(i\) lies in the level-\(c\) cost band of the time-\(T\) distribution \(p_0 e^{QT}\) while lying outside the stationary band. The stationary weight was applied before the chain had mixed.
3. **Multiplicity-dominated.** \(i\) is reachable, \(i\) lies outside the level-\(c\) band of excess over the global minimum \(J^\star\), and \(i\) belongs to an architecture \(B\) of minimal free energy, inside the level-\(c\) band of excess over \(J^\star_B\). The comparison that failed was a comparison to \(\arg\min J\), and \(\log(M_B/M_A)\ge\beta\Delta\) for the cheaper architecture \(A\). Minimum free energy permits a tie: equality is equal free energy and equal stationary mass, and the strict inequality is the case in which \(B\) carries more mass. The stationary theorem predicted \(B\), or a tie with \(A\) at equality.
4. **Objective mismatch.** Under the selection ledger \(J\), \(i\) is outside the predicted band, and under the design objective \(J^{\mathrm{des}}\) the same microstate is inside the band computed at the same \(\beta\), \(\mu\) and \(c\). The population was scored on a different objective from the one the designer minimized. Typical forms: a ruin penalty folded into \(J\) instead of kept as a cap, a heat bound added on top of a charge already paid, or a currency conversion that was not the identity.

If none of the four holds, the observation is a miss inside the model: the chain could reach \(i\), the horizon matches the distribution that was used, multiplicity does not put \(i\) in a free-energy winner, and the design objective agrees with the selection ledger that \(i\) is out of band. That remainder is not reclassified. Frequency dependence, strong mutation and a non-reversible proposal (which must be summed by the tree formula, not by \(F_\beta\)) sit outside the hypotheses of the stationary theorem; a miss traced to one of those is a miss of the hypotheses, and it is reported as such rather than forced into the four labels.

## 5. Scope

Every labeled proof above is a proof inside its hypotheses: finite alphabets and positive path weights for the bit bound; the channel and graph hypotheses for the sensor floor; a finite menu and a public draw for the supporting price; weak mutation, a reversible neutral proposal and a log-linear fitness map for the Gibbs weight; a declared deadline and a rate matrix for the horizon. The tree formula needs irreducibility and does not need reversibility.

None of these hypotheses is a description of a firm, a city, a cell or a software organization. Whether a particular organization meets them — a heritable unit, a cost-to-fitness map, a neutral proposal that is reversible and can be measured, a ledger in the same units as the physical bounds — is an empirical conjecture. It is the same conjecture as the hypothesis sentence. This note does not test it. No field result is claimed. The design curve \(V_\varepsilon\) can be computed for a specified organization without that conjecture; the occupation formulas cannot be promoted from the class to the organization without it.

T27 is unchanged. The exact band is a rule for a new preregistration. It is not a correction of an old one.
