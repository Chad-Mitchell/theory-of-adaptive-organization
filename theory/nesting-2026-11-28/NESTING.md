# Nesting: when β-potential structure composes across levels (N1–N7)

*Saturday 28 November 2026, evening America/New_York. Branch `nesting-coadaptation-2026-11-28` off `main` `d709b19`. Predictions locked first (`PREREG.md`, `LOCK.sha256`, commit `97e15c5`); helpers locked second (`checks/SHA256SUMS_toy`, `3cdaa8f`); full run from a fresh clone; misses in `DEVIATIONS.md`. A self-check by the author, not an independent read: an independent math read is required before merge. This page does not edit `README.md`, `CORE.md` or `THEORY.md`, and does not change the status of CX1, CX2, CT31, CT32 or CT34.*

The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.

Labels: **PROVED (in-model)** follows from definitions in this page and `theory/COADAPTATION.md` (CA), inside the stated class. **KNOWN** is published or already in this repo, and credited. **INTERPRETATION** reads a theorem onto something outside the class; the mapping is not proved. **OPEN** is a named miss on one route: *not shown yet*, with the next testable step. Checks are `CONSISTENCY_CHECK` (an identity of the derivation) unless a line says `TEST` (a size or a frequency the derivation does not fix).

## 0. Bottom line

The question: does the co-adaptation settling condition (CA1, CA1a, CA5) hold at every scale of a nested system, with the world one more level and not a privileged outside?

1. **Depth adds no new kind of condition (PROVED (in-model), Theorem N, §3).** In a tree of levels where each party's cost is its stake times the cost of its own subtree (what a team's members and sub-teams cost, given what the ancestors set), the whole game is a weighted exact potential game. CA1's Boltzmann form holds for the whole hierarchy, whatever the clocks, if and only if \(\beta_a\omega_a=\beta_d\omega_d\) on every ancestor–descendant pair that is coupled; the stationary law is then \(\exp(-\sum_c\gamma_c\Phi_c)\) over the components of the coupling graph, with one \(\gamma\) when the graph is connected. The mismatch of one pair is an exact quantity, \((\beta_a\omega_a-\beta_d\omega_d)\,D_{ad}G_d\) (§3, checked to \(2.8\times10^{-14}\) and, for all ancestor–descendant pairs, \(3.6\times10^{-15}\)). Under one matched \(\gamma\), the excess is \(d/(2\gamma)\) for the whole, and it adds across levels (§5).
2. **The fold keeps the structure when the parent does not see the team outside the shared potential (PROVED (in-model), N3).** Folding a team by partial minimization (CT34) keeps a weighted potential game, with the folded potential \(\Phi^*=\min_y\Phi\). The exact criterion is on the reduced game \(\tilde h_p/\omega_p\), not "\(h_p\) free of \(y\)" as locked (D2 in `DEVIATIONS.md`). Folding by free energy (the exact marginal) keeps the same \(\gamma\) at every level, so the settling condition is a fixed point of the fold. The two folds differ by at most \(\gamma^{-1}\log|Y|\) in potential and by about \(\gamma^{-1/2}\) in total variation in the example that was run (D1, an open miss in my predicted rate).
3. **Where nesting fails, with a number each (PROVED (in-model), N5).** A mismatch at one level; a team-to-parent externality outside the shared potential (Stackelberg-type); a team that is monotone but not a potential game (the parent's marginal is not the Schur form and moves with the speed ratio); levels that each pass (team block and Schur complement strongly monotone) with a whole that is not (19.3% of the random candidates that already satisfy both monotone conditions), and a closed-form speed band where every level is stable and the whole is unstable (F2); a share mismatch (closed-form cost \(cF^*(x-1)^2/x\), zero iff aligned).
4. **CA5 composes in one direction (PROVED (in-model), N6).** A strongly monotone whole has strongly monotone folds with the same modulus at every level. The converse is false.
5. **The world as a node (PROVED (in-model) for the pair; the reading is an INTERPRETATION, N7).** A responding world is one more node. The pair is a weighted potential game iff the cross-curvatures match up to the weights (reciprocity). For F3's pair the world sits at the root of a top-down hierarchy with weight \(g\) and an own term \((1-g)\theta^2/(2g)\): gain \(g>1\) is the root's own term changing sign, so the potential still exists and is not confining. CORE's "the world is a party we chose not to model" (`CORE.md:129`) is the one-way limit of this node. That the real world is reciprocal or one-way is a measurement.
6. **What is not shown yet.** A settling bound for coupling that is neither a potential nor monotone (F1, F2, F4 are counterexamples, not a theory of that class); the noisy marginal of a non-potential nested system in closed form; time-varying stakes and strengths; non-tree nesting; a real swarm (`theory/applications/HALL_MONITOR_2026-11-28.md`).
7. **Is it new.** The components are known (§9): the four-cycle test, shared-factor potentials, quasi-potential hierarchical games, the potential of mean force, Schur complements of monotone operators. I did not find the packaged statement for selection chains (the exact pairwise \(\beta\)-mismatch identity, the two-sided stability band, nested shares and their closed-form cost). My odds that the package is new in the literature are 10–15%; that an expert reads it as a non-trivial theorem, 5% or less.

## 1. Setting

The model is `theory/COADAPTATION.md` §2 (CA-A to CA-E): finite move graphs, one party revising at a time, Moran or logit/Metropolis rates with the ratio \(q(x\to x')/q(x'\to x)=e^{-\beta_i\Delta J_i}\), any clocks \(u_i\). CA1 (`theory/COADAPTATION.md:53`): the chain is reversible iff the game \((\beta_iJ_i)\) is an exact potential game, then \(\pi\propto e^{-\Psi}\). CA1a (`:59`): with weights, \(\Delta_iJ_i=\omega_i\Delta_i\Phi\) and \(\beta_i\omega_i=\gamma\) give \(\pi\propto e^{-\gamma\Phi}\).

**Hierarchy.** A finite rooted tree \(\mathcal T\). Node \(v\) is a party with a finite menu \(X_v\); \(x=(x_v)\). A *team* is the subtree below a node; a *level* is a depth. **Top-down structure:** each node has an own term \(F_v(x_v;x_{\mathrm{anc}(v)})\) that depends on its own design and its ancestors' designs and on nothing else (parents pass parameters down; no upward or sideways dependence). The subtree cost is \(G_v=\sum_{u\in\mathrm{sub}(v)}F_u\). Party \(v\) bears \(J_v=\omega_vG_v\), its stake \(\omega_v>0\) times its subtree's cost. A party's cost may also carry a term \(h_v(x_{-v})\) that does not depend on its own design; it changes no unilateral difference and no \(D_{ad}\) of party \(a\)'s own cost, so everything below holds with \(J_v=\omega_vG_v+h_v(x_{-v})\) (N7 uses this).

**Mixed difference.** For a function \(f\) of the designs and two parties \(a\ne b\), \(D_{ab}f(x)=f(x_a',x_b')-f(x_a',x_b)-f(x_a,x_b')+f(x_a,x_b)\) with the other designs fixed. Monderer–Shapley (1996, Thm 2.8, KNOWN): a finite game is an exact potential game iff for every pair and every square \(D_{ab}J_a=D_{ab}J_b\). A weighted potential game with weights \(\omega\) is an exact potential game for \((J_i/\omega_i)\), so the test is \(D_{ab}(J_a/\omega_a)=D_{ab}(J_b/\omega_b)\). The \(\beta\)-scaled cycle sum of CA1a around a square in \((x_a,x_b)\) is \(D_{ab}(\beta_aJ_a)-D_{ab}(\beta_bJ_b)\).

## 2. N1: gluing (KNOWN; Lean)

**N1.** Split the parties into a block \(U\) and a block \(Y\). Suppose each block's game, with the other block's designs as a parameter, is a weighted potential game with weights \(\omega\): \(U\) with potential \(P(u,y)\), \(Y\) with potential \(Q(u,y)\). The whole is a weighted potential game with these weights iff \(P-Q=c(u)-d(y)\) for some \(c,d\), that is \(D_{uy}P=D_{uy}Q\) (reciprocity of cross-curvature). The potential is \(\Phi=P+d(y)=Q+c(u)\).

*Proof.* \(\Phi\) must satisfy \(\Delta_u\Phi=\Delta_uP\) and \(\Delta_y\Phi=\Delta_yQ\), so \(\Phi-P=:d(y)\) is a function of \(y\) and \(\Phi-Q=:c(u)\) a function of \(u\); equating the two expressions for \(\Phi\) gives \(P-Q=c(u)-d(y)\). Conversely, \(\Phi=P+d(y)\) has the right \(u\)-differences and, using \(P+d(y)=Q+c(u)\), the right \(y\)-differences. □

This is Monderer–Shapley's four-cycle test with the within-block squares already done; it is credited, not new. Lean: `glue_potential`, `glue_potential_eq` (`formal/lean/GTAO/Nesting.lean`). The content is in which hierarchies meet the cross-block condition.

## 3. Theorem N (the nesting theorem; PROVED (in-model))

**Theorem N (top-down hierarchies).** In the setting of §1:

1. **Potential.** \(\Phi=G_{\mathrm{root}}=\sum_uF_u\) satisfies \(J_v(x_v',x_{-v})-J_v(x)=\omega_v[\Phi(x_v',x_{-v})-\Phi(x)]\) for every party and every unilateral change. The whole is a weighted exact potential game with weights \(\omega_v\).
2. **Nash points and the organization's cost.** \(\Phi=\sum_uF_u\) is the organization's cost, each own term counted once. The Nash points are the points where no unilateral change lowers \(\Phi\), so the Nash set is the same for every choice of stakes \(\omega\), and every minimizer of \(\Phi\) (every joint optimum) is a Nash point. The two sets are equal when \(\Phi\) is jointly convex and differentiable on continuous menus, or has one Nash point; they differ in general: \(\Phi=(xy-1)^2\) is convex in each variable, its minimum is 0, and \((0,0)\) is a Nash point with \(\Phi=1\).
3. **Exact pairwise mismatch.** For an ancestor \(a\) and a descendant \(d\): \(D_{ad}G_a=D_{ad}G_d\). For two parties with neither an ancestor of the other, \(D_{ab}G_a=D_{ab}G_b=0\). Hence the \(\beta\)-scaled cycle sum around a square in \((x_a,x_d)\) is
\[
D_{ad}(\beta_aJ_a)-D_{ad}(\beta_dJ_d)=(\beta_a\omega_a-\beta_d\omega_d)\,D_{ad}G_d ,
\]
and zero for unrelated pairs.
4. **CA1 for the whole hierarchy.** The chain is reversible iff \(\beta_a\omega_a=\beta_d\omega_d\) for every ancestor–descendant pair with \(D_{ad}G_d\not\equiv0\) (a *coupled* pair), that is, iff \(\beta_v\omega_v\) is constant on each connected component of the coupling graph. Then \(\pi\propto\exp(-\sum_c\gamma_c\Phi_c)\) whatever the clocks \(u_v\), where \(c\) runs over the connected components of the coupling graph, \(\gamma_c\) is the common \(\beta_v\omega_v\) on \(c\), and \(\Phi=\sum_c\Phi_c\) (\(\Phi\) has no cross difference between components, so it splits). A single \(\gamma\), \(\pi\propto e^{-\gamma\Phi}\), holds when the coupling graph is connected (in particular when every parent–child pair is coupled) or when the \(\gamma_c\) agree; an uncoupled child with a different \(\beta\omega\) gives a reversible chain whose \(\pi\) is a product, not \(e^{-\gamma\Phi}\) for any one \(\gamma\).
5. **No new kind of condition arises with depth.** The condition is on pairs. A hierarchy of any depth satisfies it iff each coupled pair does; the number of ancestor–descendant pairs grows with depth, and the \(\gamma_c\) collapse to one \(\gamma\) when the coupling graph is connected.

*Proof.* (1) \(F_u\) contains \(x_v\) iff \(u=v\) or \(v\) is an ancestor of \(u\), that is, iff \(u\in\mathrm{sub}(v)\). So \(\Delta_v\Phi=\Delta_v\sum_{u\in\mathrm{sub}(v)}F_u=\Delta_vG_v\), and \(\Delta_vJ_v=\omega_v\Delta_v\Phi\). (2) A weighted potential game with positive weights has the same unilateral improvement structure as \(\Phi\); its Nash points are the points where no unilateral change lowers \(\Phi\), a set that does not depend on \(\omega\) and contains every minimizer of \(\Phi\). (3) A term \(F_u\) contains both \(x_a\) and \(x_d\) (with \(a\) an ancestor of \(d\)) iff \(u\in\mathrm{sub}(d)\): \(u=d\) or a descendant of \(d\) contains \(x_d\) and \(x_a\); a node strictly between \(a\) and \(d\) contains \(x_a\) but not \(x_d\) (\(d\) is its descendant); nodes outside \(\mathrm{sub}(a)\) contain neither. So \(D_{ad}G_a=D_{ad}\sum_{u\in\mathrm{sub}(d)}F_u=D_{ad}G_d\). For unrelated \(a,b\) no \(F_u\) contains both. The displayed identity follows from \(J_a=\omega_aG_a\), \(J_d=\omega_dG_d\). (4) Kolmogorov's criterion (as in CA1's proof, `theory/COADAPTATION.md:55`): reversible iff every cycle sum vanishes; on the Cartesian product of connected move graphs the edge squares generate all cycles, so it suffices that \((\beta_a\omega_a-\beta_d\omega_d)D_{ad}G_d=0\) on every square of every coupled pair. If \(D_{ad}G_d\) is nonzero on some square, the factor must vanish. If every cycle sum vanishes, CA1 gives \(\pi\propto e^{-\Psi}\) with \(\Psi=\sum_c\gamma_c\Phi_c\): \(D_{ab}\Phi=D_{ab}G_d=0\) for parties in different components (item 3), so \(\Phi=\sum_c\Phi_c\) with \(\Phi_c\) a function of the designs in \(c\), and \(\Delta_v\Psi=\gamma_c\Delta_v\Phi=\beta_v\omega_v\Delta_v\Phi=\beta_v\Delta_vJ_v\) for \(v\in c\) (CA1a on each component). (5) is (3) and (4). □

*Checks.* P1 (CONSISTENCY_CHECK): 300 random trees with 3–6 nodes, random tables and weights; maximum four-cycle residual \(4.4\times10^{-15}\), maximum potential residual \(7.1\times10^{-15}\), threshold \(10^{-12}\) (`checks/nest_checks.out`). The parent–child identity of (3) held to \(2.8\times10^{-14}\) (INFO `N2_mismatch_identity`) and the all-pairs version, with unrelated pairs zero, to \(3.6\times10^{-15}\) over 150 trees (`checks/post_lock_checks.out`, C1a). P3_three_levels: a four-node tree (root, a middle node, two leaves below it), matched \(\gamma\), three clock settings (1:1:1:1, 1:20:400:400, 400:20:1:1): total variation of the exact stationary vector from \(e^{-\gamma\Phi}\) at most \(4.4\times10^{-12}\). P4: detailed balance holds to \(5.7\times10^{-14}\) at clock ratios 1, 20, 1000. P5, the mismatch case, is in N5.

*Status.* PROVED (in-model). KNOWN in substance: a game built from shared factors is a potential game (identical-interest games and dummy terms; Monderer–Shapley 1996), and hierarchical games with a shared or private lower-level term are potential (§9). The pairwise \(\beta\)-mismatch identity and the exact reversibility criterion for this tree family are the part I did not find stated.

**Two accountings.** Theorem N is the *subtree-cost* family: every joint optimum is a Nash point, for every stake (item 2). The *shared-driver* family of CT31 (`THEORY.md:491`) has parties paying shares of a common cost while bearing their own stake on a shared outcome; its potential exists for any shares, and alignment is a separate condition on the shares (N5, nested shares). Both families are weighted potential games; they differ in whether the organization's cost is the potential.

## 4. N3: folding a team into its parent

**Setting.** Parent parties \(p\) with joint design \(u\); a team with joint design \(y\). The team's game given \(u\) has potential \(\Phi(u,\cdot)\). The team responds by some rule \(y(u)\in\arg\min_y\Phi(u,y)\) (CT34's fold; any selection of a team Nash point gives the same algebra). Parent costs \(J_p=\omega_p\Phi+h_p(u_{-p},y)\). (This is the general weighted-potential form: \(J_p-\omega_p\Phi\) does not depend on \(u_p\) holding \(y\) fixed; it may depend on \(y\).) The folded costs are \(\tilde J_p(u)=J_p(u,y(u))\).

**Proposition N3a (fold by partial minimization; PROVED (in-model)).** \(\tilde J_p=\omega_p\Phi^*+\tilde h_p\) with \(\Phi^*(u)=\Phi(u,y(u))=\min_y\Phi(u,y)\) and \(\tilde h_p(u)=h_p(u_{-p},y(u))\). The folded game is a weighted potential game with weights \(\omega_p\) iff the game with costs \(\tilde h_p/\omega_p\) is an exact potential game. Sufficient cases:

- (i) \(h_p\) does not depend on \(y\), or \(y(u)\) does not depend on \(u_p\): \(\tilde h_p\) does not depend on \(u_p\), and the potential is \(\Phi^*\).
- (ii) a common team term, \(h_p=\omega_pd(y)+k_p(u_{-p})\): the potential is \(\Phi^*(u)+d(y(u))\), not \(\Phi^*\).
- (iii) the team's response does not depend on \(u\).

*Proof.* The substitution \(y\to y(u)\) is exact, so \(\tilde J_p=\omega_p\Phi(u,y(u))+h_p(u_{-p},y(u))\). Costs \(\omega_p\Phi^*+\tilde h_p\), divided by \(\omega_p\), are \(\Phi^*+\tilde h_p/\omega_p\): a common function added to every party's cost. That game is an exact potential game iff the game \((\tilde h_p/\omega_p)\) is (add or subtract \(\Phi^*\) from the potential). In (i) each \(\tilde h_p\) is free of \(u_p\), so that game has potential \(0\). In (ii) \(\tilde h_p/\omega_p=d(y(u))+k_p/\omega_p\), potential \(d\circ y\). In (iii) \(y\) is a constant. □

*Reading in a top-down hierarchy.* Fold the subtree of any node \(t\). For an ancestor \(p\) of \(t\), \(h_p\) is free of the team's designs; for a party that is not an ancestor, \(y(u)\) does not depend on \(u_p\) (the team's cost depends on its ancestors' designs and on nothing else above it). Both are case (i), so the folded game is again a top-down hierarchy with the same weights and potential \(\Phi^*\): folding preserves the form of Theorem N, level by level (checks below).

*Where it fails.* A parent whose own cost reads the team's state through a term the team's potential does not contain, while the team's response depends on that parent's design: a Stackelberg leader with an externality of its own. Then \(\tilde h_p\) depends on \(u_p\) through \(y(u)\), generically the game \((\tilde h_p/\omega_p)\) is not a potential game, and the folded game is not (N5, C2).

*Checks.* P2a (TEST): \(h_p\) free of \(y\): residual \(\le2.0\times10^{-15}\) in 300 of 300 draws (threshold \(10^{-12}\)), HIT. P2b (TEST): generic \(y\)-dependence: residual above \(10^{-6}\) in 300 of 300 (threshold 90%), HIT. Refinements (INFO): common team term, residual \(2.7\times10^{-15}\) against \(\Phi^*+d\circ y\) and failure against \(\Phi^*\) in 100% of draws; a team blind to \(u\), potential in 300 of 300. `post_lock_checks.out`: the folded subtree of a random top-down hierarchy is a weighted potential game with potential \(\Phi^*\), residual \(5.3\times10^{-15}\), 150 folds (C1b); the four-cycle test of the folded game agrees with the four-cycle test of the reduced game \((\tilde h_p/\omega_p)\) in 200 of 200 draws, 61 of them not potential (C4). *Locked statement refined:* P2 said "iff \(h_p\) does not depend on \(y\)"; the exact criterion is the reduced-game one above (D2).

**Proposition N3b (fold by free energy; the marginal; PROVED (in-model)).** Let the whole be a weighted potential game with matched \(\beta_v\omega_v=\gamma\), so \(\pi\propto e^{-\gamma\Phi}\) (Theorem N, CA1a).

1. The marginal on \(u\) is \(\pi(u)\propto e^{-\gamma\Phi_F(u)}\), \(\Phi_F(u)=-\gamma^{-1}\log\sum_ye^{-\gamma\Phi(u,y)}\) (the team's free energy), and given \(u\) the team is \(e^{-\gamma\Phi(u,\cdot)}/Z(u)\).
2. **Same \(\gamma\) at every level.** Marginalization composes: for levels \(1,\dots,L\), the marginal on levels \(\le\ell\) is \(\propto e^{-\gamma\Phi_F^{(\ell)}}\) with \(\Phi_F^{(\ell)}=-\gamma^{-1}\log\sum_{x_{\ell+1}}e^{-\gamma\Phi_F^{(\ell+1)}}\). The settling condition does not rescale under the fold.
3. **Averaged chain.** Let \(\bar q(u\to u')=\sum_y\pi(y\mid u)\,q((u,y)\to(u',y))\), the parent's rates averaged over the team's conditional distribution (the effective parent chain when the team is fast). It satisfies detailed balance with respect to the marginal, for every ratio of clocks.
4. **The two folds.** For finite \(Y\), \(\Phi^*-\gamma^{-1}\log|Y|\le\Phi_F\le\Phi^*\). So the minimization fold is the \(\gamma\to\infty\) limit of the free-energy fold, with an explicit bound.

*Proof.* (1) is the sum over \(y\). (2) is associativity of summation. (3) \(\pi(u)\bar q(u\to u')=\sum_y\pi(u,y)q((u,y)\to(u',y))=\sum_y\pi(u',y)q((u',y)\to(u,y))=\pi(u')\bar q(u'\to u)\) by detailed balance of the whole chain. (4) \(1\le\sum_ye^{-\gamma(\Phi-\Phi^*)}\le|Y|\). □

*Checks.* P3_identity (TEST): exact stationary marginal against \(e^{-\gamma\Phi_F}\): total variation \(1.0\times10^{-11}\), threshold \(10^{-10}\), HIT. P4: averaged-chain detailed balance \(1.4\times10^{-16}\) at clock ratios 1, 20, 1000, HIT. P3_LQ (TEST): in the linear–quadratic class (Hessian \(S\), any speeds) the parent's marginal covariance equals the inverse of the Schur complement of \(S\) to a relative \(2.4\times10^{-14}\) in 300 draws, HIT, so for a team Hessian that does not depend on \(\theta\) the two folds coincide exactly.

*Miss (D1).* The minimization fold and the free-energy marginal differ in total variation. I predicted total variation \(\propto\gamma^{-1}\) (slope in \([-1.3,-0.7]\)). The run gives slope \(-0.480\) over \(\gamma\in[8,64]\) (values 0.0337, 0.0243, 0.0174, 0.0124): an **open miss**, with the cause analytic. In the example the marginal is the minimum-fold density times \(k(u)^{-1/2}\), an \(O(1)\) factor that varies over the \(\gamma^{-1/2}\) width of the distribution, so the rate is \(\gamma^{-1/2}\). The rate for a general smooth team curvature is not shown yet (next step: Laplace expansion of the marginal). `theory/COADAPTATION.md:238` (CA4 (2)) already gives the one-level, equal-strength form: the parent sees the team through its free energy and the correction to its argmin is \(O(1/\beta)\); the argmin and the distribution are different objects.

*Status.* PROVED (in-model); 3 and 4 are elementary. KNOWN in substance: the potential of mean force (Kirkwood 1935), effective dynamics reversible with respect to the marginal (Legoll & Lelièvre 2010), stochastic complementation (Meyer 1989).

## 5. N4: the excess adds across levels

**Proposition N4 (PROVED (in-model); CA1b and CA7 lifted).** (a) Under the matched condition of Theorem N (item 4), per party, \(\pi(x_v\mid x_{-v})\propto e^{-\beta_vJ_v}\) exactly, so for a quadratic well in \(d_v\) whitened coordinates \(\mathbb E[R_v]=d_v/(2\beta_v)\) (CA1b (1), `theory/COADAPTATION.md:65`); this holds at every node of the hierarchy. (b) If \(\Phi\) is a quadratic well in \(d=\sum_vd_v\) coordinates, \(\mathbb E[\Phi]-\Phi^\star=d/(2\gamma)\). With the team folded by free energy, \(\mathbb E[\Phi_F]-\Phi_F^\star=d_P/(2\gamma)\) for the parent coordinates and, given \(u\), the team's conditional excess is \(d_T/(2\gamma)\); the budgets add: \(d/(2\gamma)=d_P/(2\gamma)+d_T/(2\gamma)\). (c) With drift (CA7, `theory/COADAPTATION.md:216`), the whole hierarchy in the linear–quadratic class is one CA7 system, and \(\mathbb E[\Psi]-\Psi^\star=\tfrac12(d+\sum_i\mathrm{Tr}Q_{ii}/v_i)\) for any antisymmetric \(A\) and any speeds.

*Proof.* (a) CA1b (1). (b) SA1b for \(\Phi\) at \(\gamma\), and the Gaussian marginal and conditional of a quadratic form: the marginal on \(u\) has precision \(\gamma\tilde S\) (Schur complement), and each Gaussian of dimension \(d'\) with precision \(\gamma\)(Hessian) has potential excess \(d'/(2\gamma)\). (c) CA7 applied to the stacked system. □

*Check.* P3_LQ: the identity \(\mathrm{Tr}(S\Sigma)=d\) behind (b) holds to \(1.2\times10^{-14}\) over 300 draws (INFO `P3_LQ_excess`). P7: with \(K=S+A\) and \(A\) antisymmetric inside the team block, \(\mathrm{Tr}(S\Sigma)=d\) holds to \(3.6\times10^{-15}\) (c).

*Scope.* "Non-stationary" here is CA7's drifting world with a constant drift covariance. Time-varying \(\beta\), \(\omega\), shares, or drift are not shown yet.

## 6. N5: where nesting fails (PROVED (in-model), each with a number)

**C1. Mismatch at one level.** If \(\beta_a\omega_a\ne\beta_d\omega_d\) for a coupled pair, the chain is not reversible and the stationary distribution moves with the clock ratio (Theorem N (3), (4)). *Check P5* (CONSISTENCY_CHECK): a parent with a two-member team whose strengths are tripled: total variation between clock ratios 1 and 20 is \(0.1706\) (threshold \(10^{-3}\)); the log cycle sum equals \((\beta_a\omega_a-\beta_d\omega_d)D_{ad}G_d\) to \(3.6\times10^{-15}\); the matched control moves by \(1.0\times10^{-14}\). Over random mismatched draws (INFO `P5_context_draws`) the median total variation is \(0.012\) and the minimum \(6\times10^{-7}\): small mixed differences give small effects, as the identity says.

**C2. A team-to-parent externality outside the shared potential.** Case "Where it fails" of N3a. P2b above: 300 of 300 draws not a potential game after the fold. This is the Stackelberg-type structure; it is the situation "the swarm reacts to the parent's move, and the parent also pays for the swarm's state through a term the swarm does not carry".

**C3. A team that is strongly monotone but not a potential game.** Take \(K=S+A\), \(S\succ0\), \(A\) antisymmetric inside the team block, linear–quadratic diffusion with any speeds. The potential excess is exactly \(d/2\) (N4 (c)), yet the parent's marginal covariance is not \(\tilde S^{-1}\) (relative deviation above \(10^{-3}\) in 99% of 300 draws, median \(0.124\)) and moves with the speed ratio (94.7% of draws above \(10^{-3}\)). *Check P7* (TEST), HIT (threshold 90%). The deterministic reduced operator is still strongly monotone (N6); the noisy marginal is not the Schur form.

**C4. Monotone pieces, whole not; stability depends on the speed ratio.** For \(K\) with the team block and the Schur complement both monotone, the whole \(K\) fails monotonicity in 1010 of 5235 random candidates (19.3%; *P6b* TEST, threshold 0.5%, HIT; `checks/nest_checks.out`). A closed-form instance is F2 (`theory/COADAPTATION.md:250`): \(J_i=\tfrac12(x_i+cx_{i+1})^2\), indices mod 3, \(K=I+cP\); parent \(x_1\), team \(\{x_2,x_3\}\), speeds \(V=\mathrm{diag}(1,\rho,\rho)\). The characteristic polynomial of \(-VK\) is \(s^3+(1+2\rho)s^2+(2\rho+\rho^2)s+\rho^2(1+c^3)\), and Routh–Hurwitz gives **stability iff \(2\rho^2+(4-c^3)\rho+2>0\)**. For \(c>2\) this fails on the band \(\rho\in(\rho_-,\rho_+)\), \(\rho_\pm=\bigl[(c^3-4)\pm\sqrt{(c^3-4)^2-16}\bigr]/4\), \(\rho_-\rho_+=1\). At \(c=3\): unstable on \((0.0876242,\,11.4124)\), numerical thresholds equal the closed form to \(10^{-6}\) relative; at \(\rho=1\) unstable (the F2 threshold \(c>2\) is \(8-c^3<0\)). The team's own game is stable at every speed (its block is triangular with unit diagonal, though not strongly monotone at \(c=3\)), and the reduced parent operator is positive (\(1+c^3=28\) at \(c=3\)). *Check P8* (TEST), HIT as scored; *the band is two-sided* (D3): the team must be much faster, or much slower, than the parent. Of 1708 random three-player candidates with all levels monotone and the whole not monotone, 9 are unstable at some speed ratio (INFO).

**C5. Share mismatch, and nested shares.** Shared-driver family (CT31): party \(k\) pays \(e_kc\,f_k\)-type shares of a read cost \(R=c\sum f\) and bears \(w_kg(F)\), \(F=\sum f\), \(g(F)=q/2F\). With \(\Phi=\sum_k(e_kc/w_k)f_k+g(F)\), \(J_k(f_k',f_{-k})-J_k(f)=w_k[\Phi(f')-\Phi(f)]\) for **any** shares \(e\): a weighted potential game (Lean `shared_driver_weighted_potential`; check `NS_potential_any_shares`, residual \(1.2\times10^{-15}\)). So the Boltzmann form needs matched \(\beta_kw_k\) and nothing about the shares, and the shares decide something else: alignment. With a tree of cost sharing (each node splits its subtree's reads among its members in shares summing to 1), the effective share of a leaf is the product of the shares along its path (Lean `nested_share_product`, `nested_share_sum`). Let \(\epsilon_k=e_kW/w_k\). The Nash point is the party with the smallest \(e_k/w_k\) reading alone, at total \(F_N=F^*\epsilon_{\min}^{-1/2}\), \(F^*=\sqrt{Wq/2c}\), and the **cost of the mismatch is \(cF^*(x-1)^2/x\) with \(x=\epsilon_{\min}^{-1/2}\)** (Lean `share_gap_identity`, `share_gap_nonneg`, `share_gap_eq_zero_iff`). Since \(\sum_ke_k=\sum_kw_k/W=1\), \(\epsilon_{\min}\le1\) with equality iff every \(\epsilon_k=1\): the gap is zero iff \(e=w/W\), and aligned at the leaves iff aligned at every level (summing the leaf shares of a subtree gives \(W_c/W_v\) at each node). *Checks P9* (TEST), HIT: gap 0 at alignment, \(0.489\) at \(2\times\) the parent's share, \(0.192\) at \(0.5\times\); the ratio of the gap at \(1.1\times\) to the gap at \(1.05\times\) is \(4.14\) (threshold \([3.2,4.8]\); second order). Closed form against the computed Nash gap on 400 random trees, error \(3.6\times10^{-15}\); \(\epsilon_{\min}\le1\) in all (`post_lock_checks.out`, C2). This is the stake-share \(s=w/W\) of CT29 at each level.

**C6. Gain and delay.** A world that copies the design with gain \(g>1\) runs away (F3); delayed push-back with gain \(g<-1\) makes \(k\tau<\arccos(1/g)/\sqrt{g^2-1}\) the stability bound (F4). Both are in `theory/COADAPTATION.md` §9; N7 below places F3 in the hierarchy.

## 7. N6: strong monotonicity under the fold (PROVED (in-model))

Stack \(F(x)=(\beta_i\nabla_iJ_i)\) as in CA5 (`theory/COADAPTATION.md:118`), \(m\)-strongly monotone in the Euclidean norm. Split \(z=(u,y)\), the parents \(u\) and a team \(y\).

**Proposition N6.** (a) For every \(u\) the team's field \(F_y(u,\cdot)\) is \(m\)-strongly monotone, so \(F_y(u,y)=0\) has a unique solution \(y_N(u)\). The folded field \(\tilde F(u)=F_u(u,y_N(u))\) is \(m\)-strongly monotone with the **same** \(m\). In the linear case \(F=Kz\), \(\tilde K=K_{uu}-K_{uy}K_{yy}^{-1}K_{yu}\) has \(\tilde K+\tilde K^\top\succeq2mI\). (b) Iterating, every level's reduced operator is \(m\)-strongly monotone. (c) The converse is false (C4). (d) The noisy marginal of the whole is not the reduced diffusion's distribution in general (C3).

*Proof.* (a) \(\langle y-y',F_y(u,y)-F_y(u,y')\rangle\ge m|y-y'|^2\) gives uniqueness and existence (Minty–Browder). Let \(z=(u,y_N(u))\), \(z'=(u',y_N(u'))\); the \(y\)-blocks of \(F(z)\), \(F(z')\) vanish, so \(\langle z-z',F(z)-F(z')\rangle=\langle u-u',\tilde F(u)-\tilde F(u')\rangle\ge m|z-z'|^2\ge m|u-u'|^2\). (b) induction. □ Lean: `monotone_transfer` states (a) for the \(m\)-modulus on a finite sum type with the second block of \(F\) vanishing at both points.

*Checks.* P6a (TEST): the Schur complement of 10,000 random \(K=S+A\) keeps the modulus: 0 violations at tolerance \(10^{-9}\), HIT (the folded modulus exceeded \(m\) on every draw, by at least \(7.4\times10^{-3}\): the fold loses nothing and gains). P6c (TEST): the nonlinear field \(F(z)=Kz+C^\top\tanh(Cz)\), team solved by `fsolve`: no violation, margin \(8.1\times10^{-6}\) against tolerance \(10^{-8}\), HIT.

*Status.* PROVED (in-model); elementary. KNOWN in substance: Schur complements of matrices with positive-definite Hermitian part (e.g. Güdücü, Liesen, Mehrmann & Szyld 2022) and the monotonicity-preserving operations of Spingarn's partial inverse (1983), a related but different operation.

## 8. N7: the world as one more node (the pair PROVED (in-model); the reading INTERPRETATION)

**Proposition N7.** Add a world node \(w\) to a system \(s\), costs \(J_s,J_w\), weights \(\omega_s,\omega_w\). The pair is a weighted potential game iff \(D_{sw}(J_s/\omega_s)=D_{sw}(J_w/\omega_w)\) (N1: reciprocity). For F3's pair (`theory/COADAPTATION.md:251`), \(J_s=\tfrac12(x-\theta)^2\), \(J_w=\tfrac12(\theta-gx)^2\):

1. it is the top-down hierarchy with the world at the root: \(\Phi=F_w(\theta)+F_s(x;\theta)\), \(F_s=\tfrac12(x-\theta)^2\), \(F_w=(1-g)\theta^2/(2g)\), \(\omega_s=1\), \(\omega_w=g\), with \(J_w=g\Phi+h_w(x)\);
2. \(\det\nabla^2\Phi=(1-g)/g\), so for \(g>0\) (the weight \(\omega_w=g\) must be positive) the potential is convex iff \(g<1\);
3. matched strengths are \(\beta_w=\beta_s/g\);
4. at \(g>1\) the structure of Theorem N is intact (a weighted potential) and the potential is a saddle: the root's own term has changed sign, \(e^{-\gamma\Phi}\) is not normalizable, and the coupled system runs away (F3). At \(g=1\) the determinant is zero.

*Proof.* (1) \(g\Phi=(1-g)\theta^2/2+\tfrac g2(x-\theta)^2=\tfrac12(\theta-gx)^2+\tfrac{g(1-g)}{2}x^2\); so \(J_w-g\Phi=-\tfrac{g(1-g)}2x^2\), free of \(\theta\). \(J_s=\Phi-F_w(\theta)\) differs from \(\Phi\) by a function of \(\theta\) alone. (2) The Hessian of \(\Phi\) in \((x,\theta)\) is \(\begin{pmatrix}1&-1\\-1&1+(1-g)/g\end{pmatrix}\), determinant \((1-g)/g\). (3) CA1a: \(\beta_w\omega_w=\beta_s\omega_s\). □

*Check* (post-lock C3, CONSISTENCY_CHECK): \(\Delta J_s=\Delta\Phi\) and \(\Delta J_w=g\Delta\Phi\) to \(6.4\times10^{-14}\) over 400 draws of \(g\in[0.05,4]\); the determinant matches \((1-g)/g\) to \(3.6\times10^{-15}\) and its sign matches \(g<1\) in every draw.

**INTERPRETATION (not proved).** In this model a world that responds is not a different kind of object from a parent or a team: it is a node, it enters the hierarchy through the same reciprocity condition and the same matched \(\beta\omega\), and what looked like "external" is the next level up. The one-way world (the coupling does not run back) is the \(g\to0\) limit of this family with \(\omega_w=g\to0\) and \(\beta_w=\beta_s/g\to\infty\); that is the choice `CORE.md:129` calls "a party we chose not to model as a player". Whether a real world is reciprocal, one-way, or neither is a measurement of its cross-curvatures, and nothing in this page measures one. This reading says nothing about physics beyond the model.

## 9. Prior art (searched 28 November 2026) and honest odds

Four searches (hierarchical and Stackelberg potential games; nested potential games with log-linear learning; partial inverses and Schur complements of monotone operators; effective dynamics under marginalization), and the repo's own CA4. Every DOI below resolved on Crossref in `checks/crossref.out` (17 of 17).

| Piece | What exists | Credit |
|---|---|---|
| Potential games, four-cycle test, weighted potentials | Monderer & Shapley 1996 | doi 10.1006/game.1996.0044 |
| Log-linear learning gives the Gibbs distribution on potential games | Blume 1993 | doi 10.1006/game.1993.1023 |
| Aggregative and shared-driver potentials | Dubey, Haimanko & Zapechelnyuk 2006; Jensen 2010 (vol. 43; online 2008); Voorneveld 2000 | doi 10.1016/j.geb.2004.10.007, 10.1007/s00199-008-0419-8, 10.1016/S0165-1765(99)00196-2 |
| Decomposition of a game into potential, harmonic, nonstrategic parts | Candogan, Menache, Ozdaglar & Parrilo 2011 | doi 10.1287/moor.1110.0500 |
| Monotone (stable) games | Rosen 1965; Hofbauer & Sandholm 2009 | doi 10.2307/1911749, 10.1016/j.jet.2009.01.007 |
| **Hierarchical (leader–follower) games with a potential:** a lower-level term that is common or private keeps the potential; follower equilibria are potential minimizers; quasi-potential games (common \(h(x,y)\)) | Kulkarni & Shanbhag 2015; Steffensen et al. 2021; Cui & Shanbhag 2022 (Prop. 2) | doi 10.1109/tac.2015.2423891, 10.1051/proc/202171155, 10.1007/s10107-022-01897-2 |
| Partial minimization as projection, hierarchical decomposition | Geoffrion 1970 | doi 10.1287/mnsc.16.11.652 |
| Partial inverse of a monotone operator (monotonicity preserved) | Spingarn 1983 | doi 10.1007/BF01448388 |
| Schur complement of a matrix with positive-definite Hermitian part | Güdücü, Liesen, Mehrmann & Szyld 2022 | doi 10.1137/21m1458594 |
| Potential of mean force; effective dynamics reversible with respect to the marginal | Kirkwood 1935; Legoll & Lelièvre 2010 | doi 10.1063/1.1749657, 10.1088/0951-7715/23/9/006 |
| Stochastic complementation (reduced chains) | Meyer 1989 | doi 10.1137/1031050 |

**What this changes.** The "if" half of the fold condition (N3a (i), (ii)) is in the hierarchical-games literature: Kulkarni–Shanbhag's quasi-potential structure is my case (ii), and Cui–Shanbhag's Proposition 2 is my case (i), for continuous leader–follower games. I credit them. N3b is the potential of mean force with CA4 (2) as the in-repo one-level form. N6 is a standard fact about reduced monotone operators. The top-down tree with weights, and Boltzmann/CA1 consequences, follow from Monderer–Shapley plus Blume.

**Not found in four searches (absence of evidence, not a claim of priority):** (1) the exact pairwise identity \((\beta_a\omega_a-\beta_d\omega_d)D_{ad}G_d\) and the reversibility criterion "matched on coupled ancestor–descendant pairs" for selection chains with different clocks; (2) the closed-form two-sided stability band of the 3-ring hierarchy in the speed ratio; (3) the nested share product with the closed-form misalignment cost; (4) the package in one statement with the failure catalogue.

**Odds.** Components new in the literature: under 5% each. The package as a theorem not already stated: 10–15%. That an expert reads it as a non-trivial new theorem (as opposed to a careful consolidation): 5% or less. The statements are elementary on purpose; the use is grounding GTAO's co-adaptation claims at depth, with every failure given a number.

## 10. What is open (not shown yet)

1. **Non-monotone, non-potential coupling across levels.** F1 (opposed coupling cycles), F2 (spiral, closed-form band above), F4 (delay) are counterexamples. A settling bound for that class is not shown yet; the next testable step is a class with a Lyapunov function that is neither a potential nor monotone (for instance a Hodge-split game, Candogan et al. 2011, with a bounded harmonic part), and the question whether the excess in C3 is bounded by the harmonic part's norm.
2. **Noisy marginals of non-potential nested systems** in closed form (C3 gives the failure, not the formula). Next step: the Lyapunov solution for a team block with antisymmetric part in terms of speeds.
3. **The rate** of the minimum fold against the free-energy marginal for a general smooth team curvature (D1).
4. **Time-varying** stakes, strengths and drift; shares that adapt.
5. **Non-tree nesting** (overlapping teams, a member in two teams). The four-cycle criterion (N1) is exact on any graph; the top-down construction needs ancestors.
6. **Lean** covers algebra (N1, shares, \(m\)-transfer, weighted potential step); the theorem statements N, N3, N6 are checked in prose and numerically, not formalized.
7. **A real swarm.** Qualification and one preregistrable measurement are in `theory/applications/HALL_MONITOR_2026-11-28.md`.

## 11. Checks and reproduction

| Prediction or check | Label | Outcome (full run, `checks/nest_checks.out`) |
|---|---|---|
| P1 top-down hierarchy is a weighted potential | CONSISTENCY_CHECK | HIT, residual \(7.1\times10^{-15}\) |
| P2a, P2b fold of a weighted potential | TEST | HIT, HIT (refinement D2) |
| P3_identity marginal equals free-energy fold | TEST | HIT, \(1.0\times10^{-11}\) |
| P3_three_levels | CONSISTENCY_CHECK | HIT, \(4.4\times10^{-12}\) |
| P3_slope TV rate | TEST | **MISS**, slope \(-0.480\) (D1) |
| P3_LQ Schur identity | TEST | HIT, \(2.4\times10^{-14}\) |
| P4 separated clocks | CONSISTENCY_CHECK | HIT, \(5.7\times10^{-14}\) |
| P5 mismatch at one level | CONSISTENCY_CHECK | HIT, TV 0.1706 |
| P6a, P6b, P6c monotone fold | TEST | HIT, HIT, HIT |
| P7 monotone, not potential | TEST | HIT, 99% |
| P8 stability needs separation | TEST | HIT (two-sided band, D3) |
| P9 share mismatch | TEST | HIT, ratio 4.14 |
| `post_lock_checks.py` C1–C4; `post_review_checks.py` B1–B3 | CONSISTENCY_CHECK | 4 OK, FAILS 0 (D4); 4 OK, FAILS 0 (D6) |

Tally: 15 HIT, 1 MISS. Reproduce: `nice -n 19 python3 theory/nesting-2026-11-28/checks/nest_checks.py` (output equals `checks/nest_checks.out`; `tools/test_nesting_checks.py` compares); `post_lock_checks.py` likewise. Lean: `formal/lean/GTAO/Nesting.lean`, compiled with `lake env lean` from `/tmp/gtao-lean/formal/lean`; axioms in `checks/lean_axioms.out` are `propext`, `Classical.choice`, `Quot.sound`; not imported by `GTAO.lean` (see `DEVIATIONS.md` D5).

## 12. Status

- Theorem N, N3a, N3b, N4, N5 (C1–C5), N6, N7 (pair): PROVED (in-model); self-check; an independent read is required before merge.
- N1, the fold's "if" half, the potential of mean force, the Schur lemma: KNOWN in substance, credited above.
- N7's reading ("the world is a node; one-way is a limit"): INTERPRETATION.
- Open: §10.
- This page is not a test of the hypothesis sentence and does not change CX2 (classified, no general theorem), CT31, CT32 or CT34.
