# Settling under mismatched β·ω on finite menus (S1–S3, M2)

*Sunday 29 November 2026, America/New_York. Branch `settle-mismatch-2026-11-29` off `main` `88daeee`. A sibling of [`NESTING.md`](NESTING.md) and [`TIME.md`](TIME.md). The author's result was read by a hostile non-author reader before this page was written, and every finding of that read is applied here (§9 lists the changes); independently read (PASS WITH FIXES → PASS, 29 Nov 2026). No prediction was locked: every numerical item is a `CONSISTENCY_CHECK` of a statement proved or cited on this page (`checks/settle_checks.py`, output `checks/settle_checks.out`). This page does not edit `README.md`, `CORE.md` or `THEORY.md`, and does not change the status of CX1, CX2, CT31, CT32 or CT34.*

Labels as in `NESTING.md:7`: **PROVED (in-model)**, **KNOWN** (published, credited), **INTERPRETATION**, **OPEN** (*not shown yet*, with the next testable step). "Not found in the cited literature" means what it says: the sources in §8 were read for it, and an expert may know a source.

## 0. Bottom line

The question: Theorem N (`NESTING.md:48`) and CA1a (`theory/COADAPTATION.md:59`) give the Boltzmann form \(\pi\propto e^{-\gamma\Phi}\) only when \(\beta_v\omega_v\) is matched on coupled pairs. What can be said, at finite strength and in the strong-selection limit, when the strengths are mismatched?

1. **One basin, finite strength.** S1 and S2 hold on any landscape; S3 under H1 (every state other than the global minimizer \(x^\star\) has a strictly better unilateral move), with \(\gamma_{\min}\) the weakest strength:
   - **S1** (PROVED (in-model); not found in the cited literature): a two-sided bracket on each \(\pi(x)/\pi(x^\star)\) by two walk functionals, each one linear solve; exact when matched; any landscape, any clocks.
   - **S2** (KNOWN: Maes & Netočný 2013, Corollary II.2, arXiv:1207.1122 numbering; the journal version is Corollary 2.2): the bracket by the largest and smallest \(\gamma\)-weighted climb along self-avoiding paths. Its rewriting against \(\gamma_{\min}\) and a path-free relaxation are in-model.
   - **S3, S3′** (PROVED (in-model); not found in the cited literature): with no unilateral ties and strong enough selection, \(\pi(x)/\pi(x^\star)\le e^{5\varepsilon_1\ell(x)}e^{-\gamma_{\min}\Delta(x)}\), with \(\varepsilon_0,\varepsilon_1\) explicit in the strengths, the clock ratio and the menu sizes. With matched strengths it is N2b(a)'s bound (`NESTING.md:55`). With a unilateral tie, H1 can hold while S3′ never applies (§5).
   - The plain bound \(\pi(x)/\pi(x^\star)\le e^{-\gamma_{\min}\Delta(x)}\) misses even with one basin (69 of 201 random single-basin draws in `checks/settle_checks.out`, F), so a correction that depends on the menu and the mismatch is needed; S2 and S3 supply one.
2. **Several basins, strong selection.** The winner minimizes the \(c\)-weighted stochastic potential of resistance trees (KNOWN: Young 1993; Freidlin & Wentzell; Kandori, Mailath & Rob 1993), and a worse basin can win under mismatch (KNOWN: Alós-Ferrer & Netzer 2010, Example 3 in the 2008 working paper; in the repo as F6, `theory/COADAPTATION.md:254–264`); selection is restored when \(\beta_iw_i\) is constant, under supermodularity, for local-potential maximizers (KNOWN: Okada & Tercieux 2012, Proposition 2 in the 2008 working paper). **M2** (PROVED (in-model); not found in the cited literature): every stochastically stable state satisfies \(J(x)-J^\star\le(c_{\max}/c_{\min}-1)\,\mathrm{SP}_1(x^\star)\), so the optimum is the unique winner when \(c_{\max}/c_{\min}<1+g/\mathrm{SP}_1(x^\star)\), with \(g\) the gap to the next value on a weak or strict local minimum (§6). M2 is the exact threshold on a stated subfamily of the \(2\times2\) family and can be loose outside it (counterexample and a dense sweep, §6).
3. **The two-node hierarchy.** F6's check s9 (`theory/COADAPTATION.md:264`) with \(J_B=0.1\) is a coupled two-node Theorem-N hierarchy whose strong-selection limit sits at the worse Nash point. The winner does not depend on the clocks. On this landscape the finite-strength masses barely move with the clocks at the strengths first checked, but they do depend on them at weak strength (§6; corrected 9 Dec 2026).
4. **Two clarifications in the repo** (line for line, no line moves): CA6(b) and P2 now state H1 (`theory/COADAPTATION.md:156`, `:192`), and Theorem N item 2 says that N2b's selection of the joint optimum is under the matched condition (`NESTING.md:42`).
5. **Is it new.** Lemma 0, S2, M1 and Lemma M are published. S1, S3/S3′ and M2 are elementary steps on top of them and were not found in the cited literature; my odds that an expert reads any of them as a new theorem are 10% or less.

## 1. Setting

The setting is `NESTING.md` §1 (`:23–25`) and `theory/COADAPTATION.md` §2 (`:36–49`).

- **Menus and moves.** \(X=\prod_iX_i\) is finite. Party \(i\) moves along a connected undirected graph \(\mathcal G_i\), one party at a time.
- **Rates.** A move \(z\to y\) by party \(i\) has rate \(q(z\to y)=u_i\varphi(\gamma_i(J(y)-J(z)))\) with \(\varphi(s)/\varphi(-s)=e^{-s}\): Metropolis \(\varphi=\min(1,e^{-s})\), logit \(\varphi=1/(1+e^s)\), or Moran fixation.
- **Mapping.** For a weighted potential game or a Theorem-N hierarchy, \(J=\Phi\) and \(\gamma_v=\beta_v\omega_v\) (`NESTING.md:48`; `theory/COADAPTATION.md:59`).
- **Notation.** \(x^\star\) is the unique global minimizer, \(\Delta(x)=J(x)-J^\star\), \(r(z)=\sum_yq(z\to y)\), and the jump chain is \(p=q/r\). \(\gamma_{\min}=\min_i\gamma_i\), \(\gamma_{\max}=\max_i\gamma_i\), \(\delta_i=\gamma_i-\gamma_{\min}\), \(\eta_i=\gamma_{\max}-\gamma_i\).
- **H1 (one basin).** Every \(z\ne x^\star\) has a neighbour with strictly lower \(J\). With ties this is stronger than "a unique strict local minimum": a plateau of weak minima satisfies the second and not the first (§7, I1).
- **Ties.** A *unilateral tie* is a move \(z\to y\) with \(J(y)=J(z)\).

## 2. Lemma 0: the ratio as a loop-erased path average (KNOWN)

**Lemma 0.** For every \(x\),
\[
\frac{\pi(x)}{\pi(x^\star)}=\mathbb E_x\Bigl[\exp\Bigl(\sum_{e\in\mathrm{LE}}\gamma_{i(e)}\,\Delta J_e\Bigr)\Bigr],
\]
where LE is the loop-erasure of the jump chain started at \(x\) and stopped at \(x^\star\), and \(\Delta J_e\) is \(J(\text{head})-J(\text{tail})\) along the direction of travel.

*Proof.* By the Markov chain tree theorem, \(\pi(x)\propto\) the sum over in-trees rooted at \(x\) of \(\prod_{e\in T}q(e)\). Reversing the tree path from \(x^\star\) to \(x\) is a bijection between trees rooted at \(x\) and trees rooted at \(x^\star\); each reversed edge \(a\to b\) contributes \(q(b\to a)/q(a\to b)=e^{\gamma_i(J(b)-J(a))}\), because both directions of an edge belong to one party. Under the weight \(\prod q\) normalized over trees rooted at \(x^\star\), the tree has the distribution Wilson's algorithm produces for any irreducible chain (Propp & Wilson 1998), and its first branch from \(x\) is the loop-erased walk. □

*Credit.* The tree-reversal form is Maes & Netočný 2013, Proposition II.1 (arXiv:1207.1122 numbering; the journal version is Proposition 2.1), and Çetiner & Gunawardena 2022, Eqs. (7)–(8); the loop-erased form is Çetiner, arXiv:2410.10691 (2024, a preprint), Eq. (4). The ingredients are the Markov chain tree theorem (Freidlin & Wentzell, Ch. 6; Anantharam & Tsoucas 1989) and Wilson 1996 / Propp & Wilson 1998. *Check A:* the tree form equals the exact stationary ratio on 534 (state, chain) pairs over 120 random chains and three rules, \(|\log\) error\(|<10^{-9}\).

## 3. Theorem S1: a bracket on each state (PROVED (in-model); not found in the cited literature)

Run the jump chain from \(x\) until it hits \(x^\star\) (time \(\tau\)). Let
\[
U_x=\mathbb E_x\Bigl[\exp\Bigl(\sum_{n<\tau}\delta_{i_n}(\Delta J_n)_+\Bigr)\Bigr],\qquad M_x=\mathbb E_x\Bigl[\sum_{n<\tau}\eta_{i_n}(\Delta J_n)_+\Bigr].
\]
Then for every \(x\), on any landscape and at any clocks,
\[
\exp\bigl(-\gamma_{\max}\Delta(x)-M_x\bigr)\le\frac{\pi(x)}{\pi(x^\star)}\le\exp\bigl(-\gamma_{\min}\Delta(x)\bigr)\,U_x .
\]
\(U\) is the minimal nonnegative solution of \(U=\tilde PU\) off \(x^\star\), \(U(x^\star)=1\), with \(\tilde P(z,y)=p(z,y)e^{\delta_i(\Delta J)_+}\); \(M\) solves \((I-P)M=c\) off \(x^\star\), \(c(z)=\sum_yp(z,y)\eta_i(\Delta J)_+\). Matched strengths give \(U\equiv1\), \(M\equiv0\), and both sides equal \(e^{-\gamma\Delta(x)}\). \(U_x\) can be infinite, and then the upper half says nothing.

*Proof.* Upper: \(\sum_{\mathrm{LE}}\gamma\Delta J=-\gamma_{\min}\Delta(x)+\sum_{\mathrm{LE}}\delta\Delta J\le-\gamma_{\min}\Delta(x)+\sum_{\mathrm{LE}}\delta(\Delta J)_+\). In chronological loop erasure each LE edge is an actual step of the walk with the same party, so the last sum is at most \(\sum_{n<\tau}\delta(\Delta J_n)_+\); apply Lemma 0. Lower: \(\sum_{\mathrm{LE}}\gamma\Delta J=-\gamma_{\max}\Delta(x)-\sum_{\mathrm{LE}}\eta\Delta J\ge-\gamma_{\max}\Delta(x)-\sum_{n<\tau}\eta(\Delta J_n)_+\), then Jensen, \(\mathbb Ee^{-S}\ge e^{-\mathbb ES}\). □

**Corollary S1′ (normalized tail and mean).** With \(D=1+\sum_{y\ne x^\star}e^{-\gamma_{\max}\Delta(y)-M_y}\), \(\pi(x^\star)\le1/D\), so \(\pi\{J-J^\star\ge\Delta\}\le D^{-1}\sum_{\Delta(x)\ge\Delta}e^{-\gamma_{\min}\Delta(x)}U_x\) and \(\mathbb E_\pi[J-J^\star]\le D^{-1}\sum_x\Delta(x)e^{-\gamma_{\min}\Delta(x)}U_x\). Matched, these are the Gibbs tail and the Gibbs mean. They do not contradict the refuted expectation bracket (`theory/COADAPTATION.md:158–180`): the normalizer is a mismatched lower bound, not the matched Gibbs normalizer.

*Check B:* 400 random chains (2–3 parties, path or complete graphs, three rules, \(\gamma\in[0.2,8]\), clocks \(e^{\pm3}\)): no violation of the upper half on 1,083 states with \(U\) finite (median slack 0.61 nats), none of the lower half on 2,208 states.

## 4. S2: the self-avoiding-path bracket (KNOWN: Maes & Netočný 2013, Corollary II.2, arXiv:1207.1122 numbering; the journal version is Corollary 2.2)

\[
\exp\Bigl(\min_{\text{paths}}\sum\gamma_i\Delta J_e\Bigr)\le\frac{\pi(x)}{\pi(x^\star)}\le\exp\Bigl(\max_{\text{paths}}\sum\gamma_i\Delta J_e\Bigr),
\]
over self-avoiding paths \(x\to x^\star\). This is Maes & Netočný's Corollary II.2 (arXiv:1207.1122 numbering; the journal version is Corollary 2.2), with their heat function \(\beta q(z\to y)=\log[k(z\to y)/k(y\to z)]=-\gamma_i(J(y)-J(z))\), which is not a gradient when the strengths are mismatched. The proof is one line: LE is a self-avoiding path. *In-model rewriting:* the upper end is \(-\gamma_{\min}\Delta(x)+A(x)\), \(A(x)=\max_{\text{paths}}\sum\delta_i\Delta J_e\le\Lambda_\delta:=\sum_{z\ne x^\star}\max_{y\sim z}\delta_{i(z,y)}(J(y)-J(z))_+\), so \(\pi\{\text{excess}\ge\Delta\}\le N_\Delta e^{-\gamma_{\min}\Delta+\Lambda_\delta}\), with \(N_\Delta\) the number of states with excess at least \(\Delta\). It holds at every strength and is clock-free; it is loose. CA6(a) (`theory/COADAPTATION.md:150`) and Candogan, Ozdaglar & Parrilo 2013 (Theorem 4.1) are the same tree-perturbation family. *Check C:* 1,584 states on chains of at most 8 states, no violation of either end, median upper slack 1.32 nats.

## 5. Theorem S3: one basin, explicit constants (PROVED (in-model); not found in the cited literature)

**Assumptions.** H1. Let \(\ell(z)\) be the number of steps of the longest strictly descending path from \(z\) (\(\ell(x^\star)=0\)) and \(L=\max\ell\). For \(z\ne x^\star\): \(D(z)=\sum_{J(y)<J(z)}q(z\to y)\), \(U(z)=\sum_{J(y)\ge J(z)}q(z\to y)\) (ties included), \(E(z)=\sum_{J(y)>J(z)}q(z\to y)(e^{\delta_i(J(y)-J(z))}-1)\).

**Statement.** If \(a\ge1\) satisfies, at every \(z\ne x^\star\),
\[
(\star)\qquad E(z)\,a^{L-\ell(z)}+U(z)\bigl(a^{L-\ell(z)}-1\bigr)\le D(z)\,(1-1/a),
\]
then \(\pi(x)/\pi(x^\star)\le a^{\ell(x)}e^{-\gamma_{\min}\Delta(x)}\). Matched strengths give \(E\equiv0\), so \(a=1\) works and the bound is N2b(a)'s exact per-state bound (`NESTING.md:55`).

*Proof.* Let \(g=a^\ell\). A strictly lower neighbour has \(\ell(y)\le\ell(z)-1\), and every other neighbour has \(\ell(y)\le L\); splitting each climb's weight as \(q e^{\delta\Delta J}=q+q(e^{\delta\Delta J}-1)\) gives \(r\tilde Pg(z)\le D a^{\ell(z)-1}+(U+E)a^L\), and \((\star)\) is exactly \(\tilde Pg\le g\) off \(x^\star\). So \(g(X_{n\wedge\tau})\exp(S_{n\wedge\tau})\) is a nonnegative supermartingale; \(\tau<\infty\) almost surely and \(g(x^\star)=1\), so Fatou gives \(U_x\le a^{\ell(x)}\). Apply S1. □

**Corollary S3′ (explicit).** Let \(\varepsilon_0=\max_{z\ne x^\star}U(z)/D(z)\) and \(\varepsilon_1=\max_{z\ne x^\star}E(z)/D(z)\). If \(L\varepsilon_0\le1/4\) and \(L\varepsilon_1\le1/10\), then \((\star)\) holds with \(a=1+5\varepsilon_1\), so \(\pi(x)/\pi(x^\star)\le e^{5\varepsilon_1\ell(x)-\gamma_{\min}\Delta(x)}\), \(\pi\{\text{excess}\ge\Delta\}\le N_\Delta e^{5\varepsilon_1L}e^{-\gamma_{\min}\Delta}\) and \(\mathbb E[\text{excess}]\le e^{5\varepsilon_1L}\sum_x\Delta(x)e^{-\gamma_{\min}\Delta(x)}\). The last two use \(\pi(x^\star)\le1\): valid, not normalized. *Algebra.* With \(\eta=5\varepsilon_1\), \(L\eta\le1/2\), so \(a^L\le e^{1/2}\) and, by convexity, \(a^L-1\le1.2974\,L\eta\); the left side of \((\star)\) over \(D\) is at most \(0.3297\eta+0.3244\eta=0.6541\eta\), below \(\eta/(1+\eta)\ge0.6667\eta\).

**Ties.** With no unilateral ties and Metropolis rates, \(U(z)=\sum_{\text{uphill}}u_ie^{-\gamma_i\Delta J}\), \(E(z)=\sum_{\text{uphill}}u_i(e^{-\gamma_{\min}\Delta J}-e^{-\gamma_i\Delta J})\) and \(D(z)\ge u_{\min}\), so
\[
\varepsilon_1\le\deg_{\max}\frac{u_{\max}}{u_{\min}}\sup_{t\ge t_{\min}}\bigl(e^{-\gamma_{\min}t}-e^{-\gamma_{\max}t}\bigr),\qquad\varepsilon_0\le\deg_{\max}\frac{u_{\max}}{u_{\min}}e^{-\gamma_{\min}t_{\min}},
\]
with \(t_{\min}\) the smallest uphill step, \(\deg_{\max}\le\sum_i(m_i-1)\) and \(L\le|X|-1\); with \(\gamma=\lambda c\), both go to 0 exponentially in \(\lambda\). **A unilateral tie stops this:** a tie move has rate \(u_i\varphi(0)\) at every strength and counts in \(U(z)\). On \(J=\begin{pmatrix}0&1&1\\2&3&3\end{pmatrix}\), party 2 on the complete graph, \(c=(1,3)\), H1 holds and \(\varepsilon_0=1\) at \(\lambda=10,100,1000\), so S3′ never applies; with the tie broken (\(J=\begin{pmatrix}0&1&1.5\\2&3&3.5\end{pmatrix}\)), \(\varepsilon_0=3.1\times10^{-7}\) at \(\lambda=10\) and decays (*check E*). \(\varepsilon_1\) is unaffected (\(E\) counts only strict climbs), and so is S1's \(U\to1\).

**Strong-selection reading (KNOWN application).** With \(\gamma=\lambda c\), Freidlin–Wentzell gives \(\pi_\lambda(x)\approx e^{-\lambda V(x)}\), \(V(x)\) the least \(c\)-weighted climb from \(x^\star\) to \(x\); under H1, \(c_{\min}\Delta(x)\le V(x)\le c_{\max}\Delta(x)\). S3's exponent \(\gamma_{\min}\Delta(x)\) is the lower end; it is attained when the weakest-selected party can make every climb, and not in general.

**Finite-strength reading of CA6(b).** CA6(b) (`theory/COADAPTATION.md:156`) is a limit: \(\pi_\lambda(x^\star)\to1\). **With no unilateral ties**, S3′ applies once \(\lambda\) is large and gives \(1-\pi_\lambda(x^\star)\le e^{5\varepsilon_1L}\sum_{x\ne x^\star}e^{-\lambda c_{\min}\Delta(x)}\), a finite-\(\lambda\) form with explicit constants. With a tie the limit still holds (it needs only H1), and a finite-\(\lambda\) form is not shown yet.

*Check D:* 219 random single-basin draws with no ties (rank-spaced landscapes, \(\lambda\in\{15,\dots,240\}\), \(c\in[1,2]\)); S3′ applies to 196, with no bound violation and \((\star)\) holding at \(a=1+5\varepsilon_1\) in every case. The regime is genuinely low temperature: \(\lambda\) times the smallest climb must be well above the log of the clock ratio times the degree.

## 6. Several basins: M1, Lemma M, M2, and the two-node hierarchy

**M1 (KNOWN: Young 1993, Theorem 4; Kandori, Mailath & Rob 1993; Freidlin & Wentzell, Ch. 6; Catoni 1999).** With \(\gamma_i=\lambda c_i\), resistances are \(r_c(z\to y)=c_i(J(y)-J(z))_+\) under all three rules, and \(\pi_\lambda\) concentrates on the minimizers of \(\mathrm{SP}_c(x)\), the least total resistance of an in-tree at \(x\). The clocks do not enter \(\mathrm{SP}_c\). Stochastically stable states lie in recurrent classes of the zero-resistance chain (moves with \(\Delta J\le0\), ties included; Young 1993). This is F6 / P4 (`theory/COADAPTATION.md:254–262`).

**Lemma M (KNOWN: Catoni 1999, Proposition 4.1, the case of a rate function induced by a potential).** \(\mathrm{SP}_1(x)-\mathrm{SP}_1(y)=J(x)-J(y)\). *Proof.* \(r_1(e)-r_1(\bar e)=\Delta J_e\); reversing the path from \(x\) to \(y\) inside a minimum tree at \(y\) gives a tree at \(x\) costing \(\mathrm{SP}_1(y)+J(x)-J(y)\), and symmetrically. □ *Check G:* exact on 189 random multi-basin instances.

**Theorem M2 (PROVED (in-model); elementary; not found in the cited literature).** Every stochastically stable \(x\) satisfies
\[
J(x)-J^\star\le\Bigl(\frac{c_{\max}}{c_{\min}}-1\Bigr)\mathrm{SP}_1(x^\star).
\]
*Proof.* \(c_{\min}r_1\le r_c\le c_{\max}r_1\) edge by edge, so \(c_{\min}\mathrm{SP}_1\le\mathrm{SP}_c\le c_{\max}\mathrm{SP}_1\). A stochastically stable \(x\) has \(\mathrm{SP}_c(x)\le\mathrm{SP}_c(x^\star)\), so \(c_{\min}(\mathrm{SP}_1(x^\star)+J(x)-J^\star)\le c_{\max}\mathrm{SP}_1(x^\star)\) by Lemma M. □

**Corollary (gap over weak minima).** Let \(g\) be the smallest \(J(x)-J^\star\) over states \(x\ne x^\star\) in recurrent classes of the zero-resistance chain, that is, over weak or strict local minima, plateaus included. If \(c_{\max}/c_{\min}<1+g/\mathrm{SP}_1(x^\star)\), the optimum is the unique strong-selection winner. Under H1 there is no such \(x\), \(\mathrm{SP}_1(x^\star)=0\), and this is CA6(b). A gap taken over strict minima only is wrong: on \(J=\begin{pmatrix}0&10&10\\1&0.1&0.1\end{pmatrix}\) (path graphs) \((0,0)\) is the only strict local minimum, yet at \(c=(1,3)\) the plateau \(\{(1,1),(1,2)\}\) wins; over weak minima \(g=0.1\), \(\mathrm{SP}_1(x^\star)=0.9\), and the hypothesis needs \(c_{\max}/c_{\min}<1.11\). *Check G:* on 189 instances (\(c\) ratio up to 6), 26 winners are worse than the optimum, M2 holds at every winner (largest \((J-J^\star)/\)bound 0.71), and wherever the corollary's hypothesis held (86 instances) the optimum was the unique winner.

**When M2 is the exact threshold.** Take the \(2\times2\) family \(J=\begin{pmatrix}0&H\\h&\varepsilon\end{pmatrix}\), \(0<\varepsilon<h\le H\): \(A=(0,0)\) is the optimum, \(B=(1,1)\) a strict local minimum, \((1,0)\) the low corner. With \(c=(c_1,c_2)\),
\[
R(A\to B)=\min(c_1h,\;c_2H),\qquad R(B\to A)=\min\bigl(c_2(h-\varepsilon),\;c_1(H-\varepsilon)\bigr),
\]
and B wins iff \(R(B\to A)>R(A\to B)\); \(\mathrm{SP}_1(A)=h-\varepsilon\).
- *Weak party makes A's exit* (\(c_1<c_2\)), on the subfamily \(H-\varepsilon\ge(c_2/c_1)(h-\varepsilon)\): \(R(A\to B)=c_1h\) and \(R(B\to A)=c_2(h-\varepsilon)\), so B wins iff \(\varepsilon<h(1-c_1/c_2)\), which is exactly M2's bound. There M2 is attained.
- *Outside that subfamily* (\(H-\varepsilon<(c_2/c_1)(h-\varepsilon)\)), B's cheaper exit is over the high corner, and M2 can be loose. Counterexample: \(h=1.9711\), \(H=2.9819\), \(\varepsilon=1.0253\), \(c=(1,6.537)\). Here \(\varepsilon<h(1-c_1/c_2)=1.670\) and M2's bound is 5.237, so both allow B, yet \(R(B\to A)=H-\varepsilon=1.957<R(A\to B)=1.971\), and A wins: exact numerics give \(\lambda^{-1}\log(\pi_B/\pi_A)=-0.0145\) at \(\lambda=10,40,160\).
- *Strong party makes A's exit* (\(c_1>c_2\)): B never wins, since \(R(B\to A)\le c_2(h-\varepsilon)<c_2h\le R(A\to B)\), while M2 still allows B.

*Check I (a dense adversarial sweep):* with \(h=1\), \(\varepsilon\) on 50 points in \([0.01,0.99]\), \(H\) on 100 points in \([1,40]\), \(c_2/c_1\) on 80 points in \([1.01,40]\), both orientations (400,000 points each): B wins only where M2 allows it; on the subfamily the threshold \(\varepsilon<h(1-c_1/c_2)\) is exact at all 262,341 points; outside it, M2 allows B and A wins at 27,442 of 137,659 points; with the strong party at A's exit, B wins at 0 points and M2 allows B at 293,900. Exact stationary distributions at 200 sampled points, away from resistance ties, agree in sign with the resistance prediction at all 200.

**The two-node hierarchy: F6 s9 with \(J_B=0.1\).** On \(J=\begin{pmatrix}0&10\\1&0.1\end{pmatrix}\) with \(c=(1,3)\): \(R(A\to B)=\min(1\cdot1,3\cdot10)=1\) and \(R(B\to A)=\min(3\cdot0.9,1\cdot9.9)=2.7\), so the worse state B wins, and exact numerics give \(\lambda^{-1}\log(\pi_B/\pi_A)=1.7000\) at \(\lambda=5,10,20,40\), under Metropolis, logit and Moran, at clocks (1,1), (1,50) and (30,1); matched, \(-0.1000\). This is F6's own check s9 (`theory/COADAPTATION.md:264`, \(J_B=0.3\), slope 1.1000) with \(J_B\) moved to 0.1; it adds no new phenomenon. What it adds is the reading: take party 1 as the parent with \(F_a\equiv0\) and party 2 as the child with \(F_d=J\). This is a two-node Theorem-N hierarchy, coupled (\(D_{ad}G_d=0-10-1+0.1=-10.9\ne0\)), with the child selected three times harder in \(\beta\omega\), and in the strong-selection limit it sits at the worse Nash point B. Out of A the weakly selected party makes the climb; out of B the strongly selected party must ("gatekeepers", F6).

*Clocks, stated as they are.* Which basin wins does not depend on the clocks (M1). On this particular landscape the finite-strength masses barely depend on them at the strengths checked: total variation between clocks (1,1), (1,100) and (100,1) is below \(10^{-15}\) at every rule and every \(\lambda\) checked (\(\lambda=5,10,20,40\)). They do depend on them: under Metropolis at weak strength \(\lambda=10\log(101/100)\approx0.0995\), clocks (1,1) vs (1,100) give total variation \(0.066888\) (exact stationary distributions; corrected 9 Dec 2026, Astra run, re-computed in `tools/test_deadline.py`), and no single distribution can be stationary for two non-proportional clock vectors unless it is stationary for each party's moves separately (proportional clocks only rescale time). Near-independence at high strength is a property of this landscape, not of \(2\times2\) chains: on 200 random \(2\times2\) landscapes with mismatched strengths the masses move with the clocks in all 200 (largest total variation 0.147). So this example shows finite-strength clock dependence only at weak strength; NESTING C1/P5 (`NESTING.md:108`, total variation 0.1706 between clock ratios 1 and 20) shows it at the strengths used there.

**Prior art for the worse basin.** Alós-Ferrer & Netzer 2010 (Example 3 in the 2008 working paper; the GEB numbering is not confirmed here) give a weighted potential game whose potential maximizer is not stochastically stable under logit, which is mismatched \(\beta\omega\). Okada & Tercieux 2012 cite that example and show that, under a supermodularity condition, the stochastically stable states lie in the local-potential-maximizer set when \(\beta_i\) is inversely proportional to the weight \(w_i\) (Proposition 2 in the 2008 working paper: \(b=(\beta/w_1,\dots,\beta/w_I)\); the JET numbering is not confirmed here), that is, \(\beta_iw_i\) constant, which is our matched condition \(\beta_i\omega_i=\gamma\). The repo's B-T2′ hit (24% of two-basin \(3\times3\) draws settle in the worse basin; `README.md:84`) is a size for one landscape family.

**Scope.** Under any mismatch, however small, a worse basin can win when its potential gap is small against the barrier, as the subfamily above shows; M2 gives the sufficient condition for the optimum to win.

## 7. Statements in NESTING and COADAPTATION

| # | where | statement | status |
|---|---|---|---|
| I1 | `theory/COADAPTATION.md:156` (CA6(b)); `:192` (P2) | "a unique (strict) unilateral local minimum" / "a single unilateral local minimum" | Read as "a unique local minimum, and it is strict" (H1) the results hold; read as "a unique strict local minimum" they do not. On \(J=\begin{pmatrix}0&10&10\\1&0.1&0.1\end{pmatrix}\) (path graphs, \(c=(1,3)\)), \(\pi_\lambda(x^\star)=1.0\times10^{-4},\,2.1\times10^{-8},\,8.6\times10^{-16},\,1.5\times10^{-30}\) at \(\lambda=5,10,20,40\) (matched: 0.45 to 0.96), and P2's \(\theta\) is 0 at the plateau state \((1,2)\), so P2's bound is vacuous there, not false. **Fixed in this PR:** both lines now state H1, "every other state has a strictly better unilateral move", one line each, with the old wording quoted |
| I2 | `theory/COADAPTATION.md:150–155` | worst-case TV is \(\tanh(a/2)\) | True (TV is convex in the distribution of \(W_1/W_0\), so the extreme is two-point); *check J*, 2,000 draws |
| I3 | `NESTING.md:51`; `theory/COADAPTATION.md:55` | the edge squares generate every cycle of the product move graph | True with the fibre cycles inside one party's graph added (they carry a zero \(\beta\)-scaled sum), and KNOWN (cycle space of Cartesian products; Imrich & Klavžar); no citation yet |
| I5 | `NESTING.md:108` | "small mixed differences give small effects, as the identity says" | Provable with a factor of the state count through CA6(a) (TV \(\le\tanh(a/2)\), \(a=(\lvert S\rvert-1)\eta\)); a form free of the state count is not shown yet |
| I6 | `NESTING.md:42` | "noise selects the joint optimum as \(\gamma\to\infty\)" | Holds under the matched condition of item 4, which N2b already assumes (`:55` opens "Under the Boltzmann form of item 4"); the \(2\times2\) of §6 is a coupled mismatched pair outside that hypothesis. **Clarified in this PR:** one clause at `:42`; `:55` is unchanged |
| I8 | `NESTING.md:13` | "under one matched \(\gamma\), the excess is \(d/(2\gamma)\)" | For quadratic wells on continuous menus (N4); on finite menus the excess is the Gibbs mean. A scope note, no edit |
| I10 | `theory/COADAPTATION.md:184–190` (P1) | separable \(J\) gives the Gibbs bracket globally | True: the chain is a product of independent Gibbs factors, each monotone in its own \(\gamma_i\) |
| I11 | `theory/COADAPTATION.md:258–262` (F6) | \(R_c(A\to B)=\sum_ic_ia_i\) for two basins | True for exactly two recurrent classes; with three or more, full trees are needed, which the \(\mathrm{SP}_c\) definition at `:255–257` covers |

Not carried here: the clock-independence statement of the author's scratch analysis ("Lemma CI") and an exact \(\sum_id_i/(2\gamma_i)\) excess identity for continuous menus; both rest on a separate scratch analysis outside this PR and its checks. COADAPTATION:9 ("clock speeds drop out") is already scoped "under strong selection" and is not a defect.

## 8. Prior art and credit

| piece | status | credit |
|---|---|---|
| Markov chain tree theorem; Wilson's algorithm | KNOWN | Freidlin & Wentzell 1984/2012, Ch. 6; Anantharam & Tsoucas 1989; Wilson 1996 (STOC, doi 10.1145/237814.237880); Propp & Wilson 1998 (doi 10.1006/jagm.1997.0917) |
| Lemma 0, tree form | KNOWN | Maes & Netočný 2013, Proposition II.1 (arXiv:1207.1122 numbering; the journal version, *Ann. Henri Poincaré* 14:1193–1202, doi 10.1007/s00023-012-0214-8, is Proposition 2.1); Çetiner & Gunawardena 2022, Eqs. (7)–(8) (*Phys. Rev. E* 106:064128, doi 10.1103/PhysRevE.106.064128) |
| Lemma 0, loop-erased form | KNOWN | Çetiner, arXiv:2410.10691 (2024; a preprint), Eq. (4) |
| S2, the self-avoiding-path bracket | KNOWN | Maes & Netočný 2013, Corollary II.2 (arXiv:1207.1122 numbering; the journal version is Corollary 2.2); restated by Çetiner & Gunawardena 2022, who cite the journal as Corollary 2.2 |
| Near-potential stationary bound | KNOWN | Candogan, Ozdaglar & Parrilo 2013, Theorem 4.1 / Corollary 4.2 (doi 10.1016/j.geb.2013.07.001); vacuous at P5 (`NESTING.md:174`) |
| Strong-selection basin selection; clocks drop out of the winner | KNOWN | Young 1993 (doi 10.2307/2951778); Kandori, Mailath & Rob 1993 (doi 10.2307/2951777); Freidlin & Wentzell; Catoni 1999 (doi 10.1007/BFb0096510; rare-transition framework, including the generalized Metropolis rate \(c_i(\Delta J)_+\), Proposition 4.1 / Corollary 4.1) |
| Lemma M | KNOWN | Catoni 1999, Proposition 4.1 |
| A worse basin wins under mismatched \(\beta\omega\) | KNOWN | Alós-Ferrer & Netzer 2010, Example 3 in the 2008 working paper (*GEB* 68:413–427, doi 10.1016/j.geb.2009.08.004; the journal numbering is not confirmed here) |
| Selection restored when \(\beta_iw_i\) is constant | KNOWN | Okada & Tercieux 2012, Proposition 2 in the 2008 working paper (*JET* 147:1140–1164, doi 10.1016/j.jet.2012.01.011; the journal numbering is not confirmed here), under supermodularity, for local-potential maximizers; Rajab, Anubi & Vasconcelos 2025 (two-player closed form, `theory/COADAPTATION.md:278`) |
| Foster–Lyapunov certificate (the method of S3) | KNOWN technique | standard |
| S1, S1′, S3, S3′, M2 and its corollary with weak minima | PROVED (in-model) | Not found in the cited literature (the sources above, plus Ellison 2000, Blume 1993 and Sandholm 2010 as searched by the reader). Odds that an expert reads any of them as a new theorem: 10% or less; they are careful consolidations with constants |

DOIs resolved on Crossref on 29 November 2026 (`checks/crossref_settle.out`, 11 of 11).

## 9. What changed after the hostile read

The author's result was read by a non-author before this page was written. Applied, all of it:

1. S2 relabeled KNOWN (Maes & Netočný 2013, Corollary II.2, arXiv:1207.1122 numbering); it had been labeled "PROVED here".
2. "No unilateral ties" added to the claim that \(\varepsilon_0\to0\), to the Metropolis closed form and to the finite-strength reading of CA6(b), with the tie counterexample (§5).
3. The M2 corollary's gap is taken over weak minima, with the plateau example (§6).
4. The tightness claim is replaced. The result had said that in the \(2\times2\) family "B wins iff \(\varepsilon<h(1-c_1/c_2)\), which is exactly M2's bound (200/200)"; that holds only on the subfamily \(H-\varepsilon\ge(c_2/c_1)(h-\varepsilon)\), and the 200 draws missed the rest. The counterexample and a dense sweep are in §6.
5. The \(2\times2\) is presented as F6 s9 with \(J_B=0.1\), and its near clock-independence at high strength is stated as measured; at weak strength its masses do depend on the clocks (§6, corrected 9 Dec 2026).
6. Credits added: Maes & Netočný 2013 (Proposition II.1, Corollary II.2, arXiv:1207.1122 numbering), Çetiner & Gunawardena 2022, Alós-Ferrer & Netzer 2010 (Example 3 in the 2008 working paper), Catoni 1999 (Proposition 4.1). The Okada–Tercieux direction is fixed: \(\beta_iw_i\) constant, not \(\beta_i\) proportional to \(w_i\).
7. The proposed edit to COADAPTATION:9 (I7) is dropped; the I6 clarification is one clause at `NESTING.md:42` only; the citation slips are fixed (`NESTING.md:51`, `theory/COADAPTATION.md:184–190`).
8. S1, S3 and M2 are described as not found in the cited literature, never as new.

One wording point where this page differs from the reader: the reader describes Maes & Netočný's setting as a different temperature per edge. Their paper works in an isothermal setting with a general heat function \(q\), which need not be a gradient; the mismatched strengths enter through \(\beta q=-\gamma_i\Delta J\). The credit stands either way.

## 10. Not shown yet

1. An explicit single-basin bound that is exact when matched and useful at moderate strength with a prefactor free of the menu size. S3′ is low-temperature, S2 holds always and is loose, S1 is computable rather than closed-form. Next step: replace S3's global weight \(a^\ell\) with per-state weights found by a small linear program on \(\log g\) (the optimal certificate is \(U\) itself), and test coverage at \(\lambda=2\)–16.
2. A finite-strength form of CA6(b) for landscapes with unilateral ties.
3. Finite-strength basin masses across several basins with explicit constants under mismatch; M2 is a strong-selection statement.
4. All of this for coupling that is neither a potential nor monotone (`NESTING.md:174`).

## 11. Checks and reproduction

`checks/settle_checks.py` (helpers `checks/settle_lib.py`) runs sections A–J above in about 5 s; every line is a `CONSISTENCY_CHECK`. Output: `checks/settle_checks.out`, ending `FAILS 0`; `tools/test_settle_checks.py` reruns it and compares byte for byte. Reproduce: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 nice -n 19 python3 theory/nesting-2026-11-28/checks/settle_checks.py`. `checks/crossref_settle.py` needs the network and is run by hand; its output is `checks/crossref_settle.out`.

## 12. Status

- Lemma 0, S2, M1, Lemma M: KNOWN, credited in §8.
- S1, S1′, S3, S3′, M2 and its corollary: PROVED (in-model); not found in the cited literature; read by a hostile non-author reader (its findings applied, §9); independently read (PASS WITH FIXES → PASS, 29 Nov 2026).
- This page is not a test of the hypothesis sentence and does not change CX2 (classified, no general theorem), CT31, CT32 or CT34.
