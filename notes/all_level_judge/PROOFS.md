# Proofs for the all-level judge

*14 December 2026. Two arguments the notes left open, plus the tie-break test and the renewal example they rest on. This file does not edit `CORE.md`, the ledger, or any status outside this directory.*

Labels match `NOTE.md`. **PROVED-IN-CLASS** is a proof under the hypotheses stated here. **NUMERICALLY CHECKED** is an exact fraction in `proofs_checks.py`. A float is marked **NUMERICAL** in that script and is not used as a proof. The designer is the single party who minimizes the team's cost.

## Lemma (hyperbolic comparison)

**PROVED-IN-CLASS.** For \(u>0\), \(\sinh u>u\), \(\sinh u/u\) is strictly increasing, and \(u\coth u>1\).

Let \(q(u)=u\cosh u-\sinh u\). Then \(q(0)=0\) and \(q'(u)=u\sinh u\). The exponential is strictly increasing and \(\exp(0)=1\), so \(u>0\) gives \(\exp(u)>1>\exp(-u)\) and \(\sinh u>0\). Thus \(q'(u)>0\) and \(q(u)>0\).

- \(\sinh u-u\) has derivative \(\cosh u-1\). The derivative of \(\cosh u-1\) is \(\sinh u\), which is positive for \(u>0\), and \(\cosh 0-1=0\), so \(\cosh u>1\) and therefore \(\sinh u>u\).
- The derivative of \(\sinh u/u\) has numerator \(q(u)>0\).
- \(u\coth u-1=q(u)/\sinh u>0\).

## Theorem A. The tie-break test

**Setting.** Finite product menus, H-add and H-one as in `NOTE.md`, one feasible ex ante cap, free mixing, and a supporting price \(\lambda^*\). The designer has already computed \(\lambda^*\). Each block reports
\[
C_v=\min_{a_v}\bigl(J_v(a_v)+\lambda^* r_v(a_v)\bigr)
\]
and the least and greatest risks \(L_v,U_v\) among the actions that attain that minimum. Write \((C,L,U)\) for the sums of those three numbers over blocks.

**Theorem A. PROVED-IN-CLASS.** \(C\) is the joint priced minimum, every risk of a joint minimizer lies in \([L,U]\), both endpoints are attained, and \(V_\epsilon=C-\lambda^*\epsilon\). Every selection of local minimizers attains \(V_\epsilon\) if and only if
\[
U\le\epsilon\quad(\lambda^*=0),\qquad L=U=\epsilon\quad(\lambda^*>0).
\]
If the test fails and a feasible minimizer exists, the designer attains \(V_\epsilon\) by randomizing in at most one block, between that block's lowest-risk and highest-risk minimizing actions.

**Proof.** H-add writes the priced score as a sum of functions of single blocks, so the joint minimum is the sum of the local minima, and a joint minimizer is a tuple of local minimizers. The smallest joint risk on that product is the sum of the local minima, and the largest is the sum of the local maxima. A convex combination inside one block, with the others held fixed, fills every intermediate value, so the attainable risks are exactly \([L,U]\). Theorem Pε gives \(V_\epsilon=C-\lambda^*\epsilon\), support on the minimizing face, feasibility, and \(\lambda^*(r-\epsilon)=0\).

Those three conditions hold for every selection precisely when every attainable risk is allowed by them. At \(\lambda^*=0\), slackness is free and feasibility is \(r\le\epsilon\), so the binding constraint is \(U\le\epsilon\). A supporting price of zero already forces \(L\le\epsilon\), because otherwise no minimizer would meet the cap and the dual value would not be attained. At \(\lambda^*>0\), slackness forces \(r=\epsilon\). Every selection has that risk if and only if \(L=U=\epsilon\).

Suppose the test fails and \(L\le\epsilon\), with \(\epsilon\le U\) as well when \(\lambda^*>0\). Order the blocks. Start each block at a minimizing action of risk \(L_v\). The total is \(L\le\epsilon\). Move one block at a time from its lowest-risk minimizing action to its highest-risk minimizing action. The total risk is nondecreasing and ends at \(U\ge\epsilon\). At the block where the total reaches or passes \(\epsilon\), mix that block alone between those two actions. Both actions minimize the priced score, so the mixture does too. Every other block stays on a pure minimizing action. The mixture hits \(\epsilon\) when \(\lambda^*>0\), and it stays at most \(\epsilon\) when \(\lambda^*=0\) (in that case the designer can stop at the all-minimum selection). One block randomizes. The walk uses additive charge and additive ruin. Without them the construction fails. On CE2a the ruin event is a union, the supporting face is both-safe together with both-cheap, and the public coin costs 1 at risk \(1/2\). Every randomization of a single block that meets the cap has charge squared at least 2. ∎

**NUMERICALLY CHECKED.** At price \(0\), costs \(0\) and \(0\) with risks \(0\) and \(1/4\), cap \(1/2\): \(U=1/4\le 1/2\), and both selections attain cost \(0\). The face is not a singleton. At price \(1\), one block with safe \((1,0)\) and cheap \((0,1)\), cap \(1/2\): \(L=0\), \(U=1\), least risk costs \(1\), and weight \(1/2\) costs \(1/2\). Two blocks with safe \((1,0)\) and cheap \((0,1/2)\) at price \(2\), target risk \(3/4\): the designer puts one block on its high-risk action and mixes the other halfway. Only one block randomizes, and the cost is \(1/2\), matching \(C-\lambda\epsilon=2-2\cdot(3/4)\).

## Proposition. When a shared coin is necessary

**Setting.** The designer faces a finite product of local action menus. A distribution \(q\) over pure profiles has charge \(J(q)\) and ruin probability \(r(q)\), both linear in \(q\). One ex ante cap \(r\le\epsilon\) is feasible. Private coins implement exactly the product distributions. A public coin implements an arbitrary \(q\). \(V_\epsilon\) is the minimum of \(J\) over distributions that meet the cap. No other coupling is present: the score does not depend on a further shared constraint, and the decoders for the two pure profiles in a two-row optimum are already installed.

**Proposition. PROVED-IN-CLASS.** Common randomness is necessary to attain \(V_\epsilon\) if and only if no product distribution is optimal. When no product is optimal, one shared coin, with a single bias, attains \(V_\epsilon\).

**Proof.** Private coins are the product distributions, so they attain \(V_\epsilon\) exactly when some product is optimal. That is the equivalence.

For the coin: the designer minimizes a linear function of \(q\) on the simplex cut by one linear inequality \(r\cdot q\le\epsilon\). The feasible set in the \((r,J)\) plane is the convex hull of finitely many points, cut by a half-plane. A minimum of \(J\) on that set is a vertex or a point of an edge. A vertex is one pure profile. An edge is a mixture of two pure profiles. The designer installs those two profiles and draws one coin with the edge's weight. Pε's complementary slackness is the same arithmetic: if the cap binds, the weight is \((\epsilon-r_1)/(r_2-r_1)\). ∎

The marginal test is a different statement, and it is false. In CE2c of `NOTE.md`, profile CS is a product and attains cost \(1\) at risk \(1/2\). The two pairings of the marginal "each safe with probability \(1/2\)" have risks \(1/2\) and \(3/4\). So \((J,r)\) is not a function of the marginals, and a shared coin is not required. Under H-add the product of the marginals preserves \((J,r)\), which is why Theorem AL never needs the coin. CE2a is the opposite menu: every product that meets the cap has charge squared at least \(2\), while the public coin attains charge \(1\).

**NUMERICALLY CHECKED.** CE2a: \((u+v)^2=(u-v)^2+4uv\ge 2>1\) whenever \(uv\ge 1/2\). CE2c: CS is \((1,1/2)\); the crossed pairing has risk \(3/4\); after A's safe cost rises to \(2\), own-failure price \(3\) scores A's cheap action at \(3/2<2\) and B's safe action at \(1<3\).

## Theorem B. The continuation price, and which caps it reaches

**Setting.** One observed driftless Brownian gap, variance rate \(\sigma^2>0\), flow \(w x^2\) with \(w>0\), killed at an independent exponential time of rate \(\rho>0\) or at ruin. Ruin occurs only when a reset fails. At a stopping time the designer calls a finite menu of resets. Action \(a\) costs \(k_a>0\) and fails with conditional probability \(p_a\in[0,1]\); otherwise the gap restarts at \(0\) and the exponential clock, being memoryless, starts again. Mixtures are free. On a product menu the conditional failure probability and the reset charge add across blocks and the sum of the failure probabilities lies in \([0,1]\). These are the only interventions. The cap is one ex ante bound on the probability of ruin before the deadline.

Price ruin at \(\lambda\ge 0\), and write \(H\) for the minimized priced cost. A successful reset continues from priced cost \(H(0)\). The designer compares
\[
k_a+p_a\lambda+(1-p_a)H(0)=H(0)+(k_a+d\,p_a),\qquad d=\lambda-H(0).
\]
So \(d\) prices conditional failure, not lifetime risk. The separated minimum is \(K(d)=\min_a(k_a+d\,p_a)\), a sum across blocks when the menu is a product. The scalar that crosses levels unchanged is \(d\). It is not \(\lambda\), because \(\lambda=d+H(0)\) still contains the continuation value at the reset point.

Inside a band \((-b,b)\) the priced cost solves \((\sigma^2/2)H''-\rho H+w x^2=0\). The even solution with smooth fit \(H'(b)=0\) is
\[
H(x)=\frac{w}{\rho}\left[x^2+\frac{\sigma^2}{\rho}-\frac{2b\cosh(zx)}{z\sinh(zb)}\right],\qquad z=\sqrt{2\rho}/\sigma,
\]
constant for \(|x|\ge b\). Then \(H(b)-H(0)=F(b)\) with
\[
F(b)=\frac{w}{\rho}\left[b^2-\frac{2b}{z}\tanh\frac{zb}{2}\right],
\]
and the band is the \(b\) with \(F(b)=K(d)\), when that \(b\) exists. Write \(c(u)=(e^u+e^{-u})/2\) and \(s(u)=(e^u-e^{-u})/2\). Then \(c(u)-1=2s(u/2)^2\) and \(s(u)=2s(u/2)c(u/2)\), so \((c(u)-1)/s(u)=s(u/2)/c(u/2)\). That is the half-angle reduction, and it gives \(H(b)-H(0)=F(b)\). The same definitions give \(\cosh(2u)=2\cosh^2 u-1\) and \(\sinh(2u)=2\sinh u\cosh u\), which the derivative below uses.

**The band equation. PROVED-IN-CLASS.** \(F\) maps \((0,\infty)\) onto \((0,\infty)\) and is strictly increasing. Hence every \(K>0\) determines a unique \(b>0\).

**Proof.** Set \(u=zb/2\), so \(b=2u/z\) and
\[
F(b)=\frac{w}{\rho}\cdot\frac{4}{z^2}\,\varphi(u),\qquad \varphi(u)=u^2-u\tanh u.
\]
The comparison lemma gives \(u>\tanh u\) for \(u>0\), so \(\varphi(u)>0\). Also \(\varphi(u)<u^2\), so \(0<F(b)<(w/\rho)b^2\). Thus \(F(b)\to 0\) as \(b\to 0\). As \(b\to\infty\), \(\tanh\) stays below \(1\) and the \(b^2\) term sends \(F\) to infinity.

For the derivative, \(\varphi'(u)\cosh^2 u=N(u)\) with
\[
N(u)=2u\cosh^2 u-\sinh u\cosh u-u.
\]
Then \(N(0)=0\) and
\[
N'(u)=2\cosh^2 u+2u\sinh(2u)-\cosh(2u)-1.
\]
The double-angle identity \(\cosh(2u)=2\cosh^2 u-1\) cancels every term that does not contain the factor \(u\), and \(4u\cosh u\sinh u=2u\sinh(2u)\), so \(N'(u)=2u\sinh(2u)\). For \(u>0\) this is positive, so \(N(u)>0\) and \(\varphi'(u)>0\). Therefore \(F\) is strictly increasing. ∎

**Lifetime risk. PROVED-IN-CLASS.** The chance of hitting \(\pm b\) before the deadline, starting from \(0\), is \(s=\operatorname{sech}(zb)\). It solves \(u''=z^2 u\) with \(u(\pm b)=1\). If each reset fails with probability \(p\), independently, the lifetime ruin probability is
\[
R=\frac{sp}{1-s(1-p)}.
\]
The denominator is the sum of a geometric series of successful resets. \(R\) is strictly increasing in \(p\in[0,1]\) and in \(s\in(0,1]\), with \(R(s,0)=0\) and \(R(s,1)=s\).

**Cap coverage. PROVED-IN-CLASS.** For every cap \(\epsilon>0\) there is a continuation price \(d\) with \(\lambda=d+H(0)\ge 0\) whose band policy meets the cap and attains the minimum in this menu.

- If \(\epsilon\) is at least the ruin probability of a priced minimizer at \(\lambda=0\), that policy meets the cap with slack, or on the nose, and it minimizes charge with no penalty.
- If \(\epsilon\) is smaller, some \(d\) with \(\lambda>0\) attains lifetime risk exactly \(\epsilon\).
- If some reset has \(p_a=0\), the same holds at cap \(0\), at a finite \(d\).
- If every reset has \(p_a\ge p_{\min}>0\), cap \(0\) is met only by never resetting, and no finite price supports that policy.

**Proof.** \(K(d)=\min_a(k_a+d p_a)\) is continuous, concave, and nondecreasing. Its slope on each linear piece is the conditional failure probability of a minimizing action, and that slope weakly falls as \(d\) rises. At a tie the designer may mix, so the attainable failure probabilities at that single \(d\) fill the interval between the tied slopes. \(K(0)=\min_a k_a>0\). If any \(p_a>0\), then \(K(d)\to-\infty\) as \(d\to-\infty\), so there is a finite \(d_-<0\) with \(K(d_-)=0\) and \(K(d)>0\) for \(d>d_-\). If every \(p_a=0\), then \(K\) is the cheapest reset cost for every \(d\), the band is fixed, and \(R=0\). Every cap is met by that safe reset. The rest of the argument treats the case with some \(p_a>0\).

For \(d>d_-\), set \(b(d)\) by \(F(b)=K(d)\). Then \(b\) is continuous, and it is strictly increasing on any interval where \(K\) is strictly increasing. From the solved \(H\),
\[
H(0)=\frac{w}{\rho}\left[\frac{\sigma^2}{\rho}-\frac{2b}{z\sinh(zb)}\right].
\]
The comparison lemma gives \(\sinh(zb)>zb\), so the subtracted term is smaller than \(\sigma^2/\rho\) and \(H(0)>0\) for finite \(b>0\). The same lemma makes \(u/\sinh u\) strictly decreasing, so \(H(0)\) is strictly increasing in \(b\), from \(0\) at \(b=0+\) up to the limit \(w\sigma^2/\rho^2\). That limit is the expected discounted flow of never resetting: the bounded solution of the ODE on the whole line is \((w/\rho)(x^2+\sigma^2/\rho)\).

Thus \(\lambda(d)=d+H(0)(b(d))\) is continuous on \((d_-,\infty)\). It is strictly increasing: \(d\) itself increases, and \(H(0)\) does not fall. As \(d\downarrow d_-\), one has \(b\downarrow 0\), \(H(0)\downarrow 0\), and \(\lambda\downarrow d_-<0\). As \(d\to\infty\), \(\lambda\to\infty\). Exactly one root \(d_0\) has \(\lambda(d_0)=0\).

Along \(d\ge d_0\), a continuous selection of the conditional failure probability \(p(d)\) is nonincreasing (mixtures fill the drops at ties), and \(s(d)=\operatorname{sech}(zb(d))\) is nonincreasing. Therefore \(R(d)\) is continuous and nonincreasing. Write \(R_0\) for the smallest lifetime risk among priced minimizers at \(d_0\). On a tie the band is the same for every tied action, and \(R\) increases in the conditional failure probability, so the smallest risk uses the smallest conditional failure. Every other risk on that face has the same charge, because the penalty term is zero. For every \(\epsilon\ge R_0\) the designer uses a \(\lambda=0\) minimizer with risk at most \(\epsilon\).

The infimum of \(R(d)\) as \(d\to\infty\) is \(0\). If the smallest conditional failure probability on the menu is \(0\), then for all large \(d\) the minimizer has \(p=0\) and \(R=0\). If every action has \(p_a\ge p_{\min}>0\), then \(K(d)\ge \min_a k_a + d\,p_{\min}\to\infty\), so \(b\to\infty\), \(s\to 0\), and \(R\to 0\), while \(R(d)>0\) at every finite \(d\). In either case the image of \(R\) on \([d_0,\infty)\), including mixtures, is \((0,R_0]\) or \([0,R_0]\). Every \(\epsilon\in(0,R_0]\) equals \(R(d)\) for some admissible \(d\).

**Obstacle. PROVED-IN-CLASS.** The comparison lemma says \(\sinh u/u\) is strictly increasing. For \(0\le x\le b\),
\[
\frac{\sinh(zx)}{zx}\le\frac{\sinh(zb)}{zb},
\]
so \(\sinh(zx)/\sinh(zb)\le x/b\). The solved derivative is
\[
H'(x)=\frac{w}{\rho}\left(2x-\frac{2b\sinh(zx)}{\sinh(zb)}\right),
\]
hence \(H'(x)\ge 0\) on \([0,b]\), with \(H'(b)=0\). Therefore \(H(x)\le H(b)\) inside the band. The intervention value does not depend on the current gap, and it equals \(H(b)\). Resetting at an interior point does not improve on continuing.

A policy that meets the cap and minimizes \(J+\lambda(R-\epsilon)\) with \(\lambda(R-\epsilon)=0\) attains the constrained minimum: any competitor with risk \(R'\le\epsilon\) has charge at least \(H(0)-\lambda R'\ge H(0)-\lambda\epsilon\). The generator check that the band attains \(H\) is the ODE above, the obstacle inequality just shown, smooth fit \(H'(b)=0\), and \(H''(b)<0\) for \(b>0\). The last inequality is \((2w/\rho)(1-zb\coth(zb))<0\), from the comparison lemma. Outside the band the priced generator is \(w x^2-\rho H(b)\), which at \(x=b\) equals \(-(\sigma^2/2)H''(b)>0\) and is larger for \(|x|>b\). This is the verification for a discounted impulse problem on this menu. It is not a theorem about other controls.

Cap \(0\) with \(p_{\min}>0\) is different. Every finite \(d\) has \(R(d)>0\), so it is infeasible. Never resetting has risk \(0\) and charge \(w\sigma^2/\rho^2\). For any finite \(\lambda\), the priced minimizer has finite \(K\) and finite \(b\), hence \(H(0)<w\sigma^2/\rho^2\), and that minimizer is infeasible for the cap. No finite price supports cap \(0\). This is CORE's caveat that a compact curved frontier can lack a finite endpoint price. The policy set here is a set of stopping times, not a finite menu, so the exception does not contradict Theorem Pε. A zero-failure reset avoids the exception: large \(d\) selects it, \(R=0\), and the band stays finite. ∎

**Related prior.** Piunovskiy and Zhang, "Primal-dual programs for the constrained optimal impulse control: discounted model", arXiv:2504.18387 (25 April 2025; accepted, *Journal of Convex Analysis*), treat a deterministic semiflow with discounted running and impulse costs. They give occupation-measure primal programs, a Lagrange dual, absence of a duality gap under their conditions, and optimal \((J+1)\)-mixed strategies, \(J\) the number of constraints. That is a prior for one extra mixture weight and for a positive cap with a Slater-type condition. It does not contain the Brownian band, the identity \(d=\lambda-H(0)\), or the failure of a finite price at cap \(0\) when every reset fails with positive probability. Those three statements are proved in this section. The static price \(\lambda^*\) is not this \(d\).

The sketch that sent \(K\) to zero and called the resulting price zero is not the root used here. At \(d_-\) one has \(\lambda=d_-<0\). Negative prices are not supporting prices for an upper cap. They can produce lifetime risks above \(R_0\). Those risks are not needed: every cap above \(R_0\) is already met at \(\lambda=0\).

### The exact renewal example

**PROVED-IN-CLASS for the rational identities; NUMERICAL for the ODE residual.**

Take \(\rho=1\), \(\sigma^2=2\), so \(z=1\), and \(b=\log 2\). Then
\[
\cosh b=\frac{5}{4},\qquad \sinh b=\frac{3}{4},\qquad \operatorname{sech} b=\frac{4}{5},\qquad \tanh\frac{b}{2}=\frac{1}{3}.
\]
The half-angle value is \((\cosh b-1)/\sinh b=(1/4)/(3/4)=1/3\). Also \(\cosh(2b)=\cosh(\log 4)=17/8\) and \(\sinh(2b)=15/8\), which matches \(2\cosh^2 b-1\) and \(2\sinh b\cosh b\).

Normalize \(w=1/(b(b-2/3))\), so \(F(b)=w b(b-2/3)=1\). This \(w\) is positive because \(b>2/3\): equivalently \(\exp(2/3)<2\), which the series bound in `proofs_checks.py` checks in exact arithmetic. The comparison lemma then gives \(H(0)>0\).

Safe reset \((k,p)=(1,0)\) and cheap reset \((1/2,1/2)\) tie at \(d=1\): both score \(1\), and \(K(1)=1=F(b)\). The raw price is \(\lambda=1+H(0)>1\). At any price strictly above \(1\), safe scores \(1\) and cheap scores \(1/2+\lambda/2>1\), so safe wins strictly. Passing \(\lambda\) instead of \(d\) drops the cheap reset.

With \(s=4/5\):

- Always cheap, \(p=1/2\): \(R=(4/5)(1/2)/(1-(4/5)(1/2))=(2/5)/(3/5)=2/3\).
- A fresh coin of weight \(1/2\) on cheap at every reset: conditional failure \(p=1/4\), and \(R=(1/5)/(2/5)=1/2\).
- One coin of weight \(3/4\), drawn once, that commits the whole policy to always-cheap or always-safe: lifetime risk \((3/4)\cdot(2/3)=1/2\).
- Reusing weight \(3/4\) as a fresh coin at every reset: conditional failure \(p=3/8\), and \(R=(3/10)/(1/2)=3/5\).

Cap \(1/2\) is therefore met by the fresh weight \(1/2\) and by the one-time weight \(3/4\). The reused weight \(3/4\) misses it. The price and the band can stay fixed while the timing of the coin changes the risk. The signal that crosses levels is \(d\), together with the selection data of Theorem A applied to the conditional failure probability, together with the time at which any shared coin is drawn.

For a binding cap \(\epsilon\in(0,2/3)\) and this \(s\), the fresh cheap weight that hits the cap is
\[
q(\epsilon)=\frac{\epsilon}{2(1-\epsilon)}.
\]
It is strictly increasing, so distinct caps demand distinct weights.

**NUMERICAL.** On a grid, the solved \(H\) at these parameters satisfies the ODE inside the band to a residual below \(10^{-12}\), \(H'(b)\) is below \(10^{-12}\), \(H''(b)<0\), and \(H\) increases on \([0,b]\). The same grid, on this menu and on a menu whose only reset fails surely, shows lifetime risk falling toward \(0\) once \(\lambda\ge 0\). The risky-only grid stays strictly positive at every finite price.

## Scoped converse

**Setting.** A cooperative team. The parent sees a hidden context \(c\) from a finite set. The child has a fixed record and an installed decoder. The parent sends one deterministic message. Context \(c\) accepts a set \(D_c\) of responses. A protocol is successful when the decoded response lies in \(D_c\) for every \(c\).

**Proposition. PROVED-IN-CLASS.** The smallest message alphabet has size equal to the smallest set that intersects every \(D_c\).

**Proof.** Each symbol is decoded to one response, so the responses the decoder actually produces must hit every \(D_c\). Conversely, the designer gives each member of a hitting set its own symbol, decodes that symbol to that response, and on context \(c\) sends a symbol whose response lies in \(D_c\). The construction uses the installed decoder and the parent's knowledge of \(c\). It is not a bound on an arbitrary encoding of a plan into one unrestricted real number, and it says nothing about a self-interested part. ∎

In the renewal example, \(n\) hidden binding caps in \((0,2/3)\) have \(n\) distinct fresh weights \(q(\epsilon)\). If each context accepts only its own weight, the smallest hitting set has size \(n\), so the parent sends \(n\) messages to name the weight. Installing the chosen weight once removes any later traffic; the bound counts the message that selects among hidden contexts.

**NUMERICALLY CHECKED.** At \(s=4/5\), the weights at caps \(1/5\), \(1/2\), and \(3/5\) are \(1/8\), \(1/2\), and \(3/4\).

## Checks

From the repository root:

```sh
python3 -B notes/all_level_judge/proofs_checks.py
```

Rational blocks use `fractions.Fraction`. The band sweep and the ODE residual are the only **NUMERICAL** block. The pass line is `proofs_checks: 8 blocks passed`.
