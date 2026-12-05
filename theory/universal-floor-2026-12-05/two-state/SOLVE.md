# 1. Result

**THEOREM (exact size-free form, including asymmetric sensors and steering).** The infimum of resolved memory heat for the BSC benchmark is **1.714907135…**: C1 is true for every memory graph. More generally, for symmetric extreme log likelihood ratios and \(M_D=1-2D>\max(0,\kappa)\), it is exactly \((1-\kappa/M_D)\Psi_{\rm cont}(e_*,D)\). A finite stationary ladder sequence approaches this value with loss *exactly* \(D\). The elementary bound \(s_M\ge \coth^2(\Lambda/4)l_X\ge \coth^2(\Lambda/4)\Phi_\kappa(L)\) holds on cycles as well as trees, but is generally weaker.

**THEOREM (formula for the general fast channel).** Let \(h_L<h_H\) be the extreme \(\log(w_{1y}/w_{0y})\), \(h_*=(h_H+h_L)/2,\ \Lambda=(h_H-h_L)/2\). For finite extremes set
\[
b_\pm(z)=\exp\!\left[\pm2\operatorname{arsinh}\!\left(\frac{\cosh((z+h_*)/2)}{\sinh(\Lambda/2)}\right)\right].
\]
At fixed \(M=1-2L\ne\kappa\) optimize just \(P=\Pr(a=1)\). Define \(t_+=\kappa+(M-\kappa)/(2P)\), \(t_-=-\kappa-(M-\kappa)/(2(1-P))\), \(z_\pm=2\operatorname{artanh}t_\pm\). The value is
\[
\boxed{\displaystyle H_*(M)=
\inf_{\substack{0<P<1\\|t_\pm|<1}}
\ \max_{\beta\in\{b_+,b_-\}}\ 
\frac{M-\kappa}{2}\int_{z_-}^{z_+}\beta(z)\,dz .}
\]
Set \(H_*(\kappa)=0\). For \(L\le D\), minimize in the sense of infimum over \(M\in[-1,1]\), \(M\ge1-2D\). For **total steady EP**, minimize \(H_*(M)-(M-\kappa)\log((1+\kappa)/(1-\kappa))\) over that same interval. These are size-free values, not the optimum of a memory with only two physical states. Only the extreme readings enter; the proof constructs rates tied across hidden states for each reading. Zero sensor entries, uninformative channels and irreversible world rates have the conventions in §3. For fixed memory size, use the exact finite program there.

## 2. Claims table

|Label|Claim|
|---|---|
|THEOREM|Fact 7: sharp local inequality at zero marginal edge current; on general graphs a state potential cancels the obstruction. The constant inequality does not need the specific world rates.|
|THEOREM|Fact 2: \(s_M\ge l_X\ge\Phi_\kappa(L)\) and \(s_M\ge C l_X\) separately, even if \(l_X<0\).|
|THEOREM|Fact 3 / C1: exact size-free symmetric-channel infimum, approached in the corridor limit; near-minimizers concentrate on the two confidence values. No topology uniqueness. The linear-response coefficient is sharp.|
|THEOREM|Fact 4: just the LLR extremes determine the exact asymmetric formula; per-reading traffic speeds implement it.|
|THEOREM|Fact 5: exact scaling for symmetric extremes in the positive-correction regime. For nonsymmetric finite extremes the cost **per net correction** is strictly increasing with steering at fixed positive \(M\). The reciprocal branch gives the harvesting cost.|
|THEOREM|Observation-constrained total EP: exact finite-size traffic program; size-free value reduces to a convex optimization in \((M,P)\).|
|NUMERICALLY CHECKED|Both BACs, BSC, three-output binomial, KL comparison, steering and harvest; physical finite-ladder currents, stationarity and heat (command and output in §5).|

## 3. Proofs

The analytic statements in this section are **THEOREM** statements with proofs. The memory is finite in each physical design; only the infimum ranges over sizes. \(q_1=q,\ q_0=1-q\); \(h_y\) uses the hidden-1 over hidden-0 convention. The named world and memory are the only mechanisms charged.

### A cycle potential and an exact interpolation

Use natural logarithms. Orient an unordered edge from \(s\) to \(t\), and fix one active reading \(y\); write \(a,b\) for its two rates. Interpolate the **two unnormalized hidden masses** \(M_x(\theta)=(1-\theta)a p_{xs}+\theta b p_{xt}\), \(0\le\theta\le1\). Let \(T=\sum_x w_{xy}M_x,\ U=\sum_x M_x,\ z=\log(M_1/M_0),\ q=\sigma(z),\ u=\sigma(z+h_y)\), with \(h_y=\log(w_{1y}/w_{0y})\) and \(\sigma\) logistic. Then \(Tu=w_{1y}M_1\). The resolved currents \(j=-T'\) and \(J_1=-(Tu)'=ju-Tu(1-u)z'\) are **constant**; a prime here denotes differentiation in \(\theta\). The endpoint \(z\)'s depend on the states, not on \(y\) or the rates. Write \(P_s=\sum_xp_{xs}\).

Let \(I_y\) be this reading's contribution to the edge information flow. Differentiating \(\log q_x\) along the interpolation gives
\[
I_y=\int (J_1-jq)z'\,d\theta.
\]
Also \((\log(T/U))'=(u-q)z'\), so \(H_y+j\log(P_s/P_t)=j\log(U(0)/U(1))=\int[j^2/T+j(u-q)z']\,d\theta\), with \(H_y=j\log(a/b)\).

Take \(h_*=(h_{\max}+h_{\min})/2,\ v=\sigma(z+h_*)\), and a single state potential \(G\) with \(dG/dz=(C-1)(q-v)\). On subtracting \(CI_y+j[G(z_t)-G(z_s)]\) from the last heat identity the integrand is exactly
\[
 j^2/T+(C-1)(v-u)jz'+CTu(1-u)(z')^2.
\]
It is nonnegative: \(|v-u|/\sqrt{u(1-u)}=2\sqrt{v(1-v)}|\sinh((h_y-h_*)/2)|\le\sinh(\Lambda/2)=2\sqrt C/(C-1)\). This is precisely the discriminant condition. Summing over readings gives \(H_e-CI_e\ge j_e[\log P_t+G(z_t)-\log P_s-G(z_s)]\). For \(j_e=0\) this is the proposed local lemma. Over any stationary memory graph marginal current has zero divergence (world jumps do not move memory), so the entire potential term sums to zero, without detailed balance. This proves the claimed all-graph inequality. All calculations use positive occupancies; for positive world flip rates each occupied memory state has both hidden masses positive. Inactive channels/edges contribute zero.

On a tree, cut any edge: the total marginal current across that cut is zero and there is no other crossing edge. **Sharpness of the local constant** follows from the one-edge construction below: take \(z=-h_*\), \(\delta\downarrow0\), \(K>0\). The marginal current is exactly zero, \(I_e=k\delta>0\), and \(H_e/I_e\to b_+(-h_*)=\coth^2(\Lambda/4)\). For infinite range one can approach 1: the zero-cell postprocessing argument below preserves \(I_e,j_e\) and does not increase \(H_e\), while the finite postprocessed range can be arbitrarily large. The constant need not be the best *world-specific* uniform ratio for an asymmetric channel.

### Posterior-dependent strengthening

Put \(S=\sinh(\Lambda/2)\). The pointwise largest multiplier in the preceding quadratic with the chosen center is
\[
b(z)=\left[d+\sqrt{1+d^2}\right]^2,\qquad d=\cosh((z+h_*)/2)/S.
\]
Indeed \(2\sqrt b/(b-1)=S/\cosh((z+h_*)/2)\). Define state functions \(V_x\) by \(dV_x/dz=b(z)(x-q)\), \(V_x(0)=0\), and now take \(dG/dz=(b(z)-1)(q-v)\). The identical integral proof, subtracting \(\sum_x J_{xy}\Delta V_x+j\Delta G\) instead of \(CI_y+j\Delta G\), has the same nonnegative quadratic with \(b(z)\) in place of \(C\). Stationarity of the joint process turns the summed memory current against \(V\) into minus the world current against \(V\). Writing \(W_s=p_{0s}r_{0s}-p_{1s}r_{1s}\), one obtains
\[
s_M\ \ge\ -\sum_s W_s B(z_s),\qquad B(z)=V_1(z)-V_0(z)=\int_0^z b(u)\,du.
\]
This works for asymmetric channels too; an additive constant in \(B\) has no effect because \(\sum_s W_s=0\).

There is a second endpoint multiplier \(b_-(z)=1/b(z)\); more generally any measurable multiplier between \(b_-\) and \(b_+=b\) satisfies the discriminant inequality \( |b-1| S/\cosh((z+h_*)/2)\le2\sqrt b\). For piecewise continuous choices take primitives as above. With \(A_-(m)=\int_0^{2\operatorname{artanh}m} b_-(z)\,dz\) the symmetric Jensen argument below applies as well: the logarithmic derivative of \(A_-'\) has the *minus* sign before \(1/\sqrt{1+S^2(1-m^2)}\). Thus the larger of \((m-\kappa)A_+(m)\) and \((m-\kappa)A_-(m)\) is a valid fixed-loss bound, even for negative correction current.

For symmetric extremes \(h_*=0\), \(B\) is odd. Define \(m_s=(2a(s)-1)(2q_s-1)\) and \(A(m)=B(2\operatorname{artanh}m)\). The last right hand side is exactly \(\sum_s P_s F_\kappa(m_s)\), \(F_\kappa(m)=(m-\kappa)A(m)\). This function is convex on \((-1,1)\) for every \(|\kappa|\le1\): \(A'>0\) is even and, for \(m\ge0\),
\[
0\le A''/A'=\frac{2m}{1-m^2}\left(1+\frac{1}{\sqrt{1+S^2(1-m^2)}}\right)
\le \frac{2}{1-m}.
\]
Thus \(F_\kappa''=2A'+(m-\kappa)A''\ge0\); reflection \((m,\kappa)\mapsto(-m,-\kappa)\) handles the other half. Jensen gives \(s_M\ge F_\kappa(1-2L)\), with no assumption that actions follow the posterior. \(F_\kappa\) is increasing for \(m\ge\max(0,\kappa)\), so in this regime \(L\le D\) allows replacement of \(L\) by \(D\).

**Fact 2 and the transfer condition.** Take multiplier 1: the quadratic has no cross term and yields \(s_M\ge l_X\). Stationarity gives \(l_X=-\sum W_s z_s=\sum P_s(m_s-\kappa)2\operatorname{artanh}m_s\). Jensen (the same convexity calculation with \(\beta=1\)) gives \(l_X\ge (M-\kappa)2\operatorname{artanh}M=\Phi_\kappa(L)\). Combining with the independent constant-\(C\) proof gives the stated channel times world floor. The identity \(W_s=P_s(\kappa d_s-t_s)\) implies the net world influx into the incorrect set is \(\sum P_s(m_s-\kappa)=M-\kappa\). If every occupied state has signed confidence \(m_s=M\ne0\), its steered \(W_s\) is \(1-\kappa/M\) times its unsteered \(W_s\). For a positive factor the same scaling of all rates preserves that distribution and scales both \(s_M,l_X\); a negative factor is not a valid construction. Equal-confidence *limiting* wells alone would not justify rescaling every finite ladder; the explicit construction supplies the missing upper bound.

### Identification with the corridor formula (C1)

Set \(e_*=(1+e^\Lambda)^{-1}\), \(\epsilon=1-2e_*\), \(\rho=4e_*(1-e_*)=1-\epsilon^2\); then \(S=\epsilon/\sqrt\rho\). Write \(m=1-2D>0,\ \lambda=2\operatorname{artanh}m,\ v_*=\operatorname{arsinh}(m\sqrt{\rho}/\sqrt{1-m^2})\). Direct integration yields
\[
\epsilon^2 A(m)=\lambda+2v_*+
\frac{2\rho m+2\sqrt{\rho}\,m\sqrt{1-\epsilon^2 m^2}}{1-m^2}.
\]
To see this, expand \(b(z)=1+2\cosh^2(z/2)/S^2+2\cosh(z/2)\sqrt{S^2+\cosh^2(z/2)}/S^2\). In the last integral substitute \(u=\sinh(z/2)\) and integrate \(\sqrt{1+S^2+u^2}\). On the corridor side write \(c=\lambda+2v\), \(v>0\). The bracket minimized in the mission becomes
\[
\lambda+2v+\frac{2\rho m}{1-m^2}(1+m\coth v).
\]
Its derivative is \(2-2\rho m^2\,\mathrm{csch}^2v/(1-m^2)\); its unique minimum is \(v_*\). Substitution gives exactly \(\epsilon^2 A(m)\). Hence \(\Psi_{\rm cont}=mA(m)\). In particular the unsteered lower bound holds over arbitrary finite graphs, rates and action maps; the given unsteered corridor upper sequence has the same limit.

For symmetric extremes \(P=1/2\) gives \(t_\pm=\pm M\); the ladder attains the symmetric Jensen bound on the maximizing branch. This proves sharpness also for the reciprocal branch at fixed loss. As \(M\downarrow0\) at \(\kappa=0\), \(\Psi_{\rm cont}/\Phi\to b_+(0)=C\); \(\epsilon^2 C=(1+2\sqrt{e_*(1-e_*)})^2\). For total EP at \(M\ge\max(0,\kappa)\), \(|\kappa|<1\), the derivative of \((M-\kappa)[A(M)-2\operatorname{artanh}\kappa]\) is nonnegative since \(A(M)\ge2\operatorname{artanh}M\). Thus in the stated positive-correction regime the total-EP infimum also occurs at the loss budget. If the rest loss \((1-\kappa)/2\) is feasible, the minimum total EP is zero by rest and steady EP nonnegativity; minimizing *memory heat* alone can instead favor a negative value.

**What “two wells” does and does not force.** At fixed \(0<M<1,\ |\kappa|<1,\ M>\kappa\) with symmetric finite extremes, the excess over the optimum dominates
\[
E\,[F_\kappa(m_s)-F_\kappa(M)-F_\kappa'(M)(m_s-M)].
\]
The integrand is strictly positive off \(M\) by strict convexity (the bound on \(F_\kappa''\) is strict for \(|\kappa|<1\)). Its infimum on \(|m_s-M|\ge\delta\) is positive for each admissible \(\delta>0\), by convexity on each side. Thus along any minimizing sequence \(m_s\to M\) in probability and, by boundedness, in mean absolute deviation. World balance \(E[d_s(m_s-\kappa)]=0\) now forces \(P\to1/2\). So mass concentrates at the two *posterior values*, half in each action, not necessarily in two physical states.

Moreover no single finite-rate design attains the positive-correction symmetric value for finite distinct extremes. Equality in Jensen would force \(t_s=d_s M\) at all occupied states. Nonzero net correction then needs a transition crossing actions, with distinct endpoint \(z\)'s. On any active reading of such an edge \(z\) varies strictly along the linear interpolation. Equality of its nonnegative \(b_+\)-quadratic would require \(|j|/T=\sqrt{b_+u(1-u)}\,|z'|\) throughout, hence \(j\ne0\) and \(J_1/j=u\pm\sqrt{u(1-u)/b_+}\) constant on an open \(z\)-interval, of fixed sign choice. Both candidate functions are real analytic and each tends to 0 at \(-\infty\) and 1 at \(+\infty\), because \(h_y\) is finite and \(b_+\ge1\). Neither is constant on any open interval. This rules out equality; it does not quantify the fixed-size infimum.

### Conditional Jensen reduction for asymmetric channels

Let \(t_s=2q_s-1,\ d_s=2a(s)-1,\ M=1-2L,\ P=\Pr(a=1)\). For either branch \(\beta=b_\pm\), put \(B_\beta(z)=\int_0^z\beta\), \(A_\beta(t)=B_\beta(2\operatorname{artanh}t)\). The world bound is the average of \(F_d(t)=(t-\kappa d)A_\beta(t)\). Each \(F_d\) is convex even for asymmetric extremes: \(|(\log\beta)'(z)|\le1\) by the explicit hyperbolic formula, hence
\[
-2/(1+t)\le A_\beta''/A_\beta'=\frac{2[t+(\log\beta)'(z)]}{1-t^2}\le 2/(1-t).
\]
If \(t-\kappa d\) is negative use the upper bound, otherwise use the lower bound in \(F_d''=2A_\beta'+(t-\kappa d)A_\beta''\). Conditional Jensen leaves just two means \(t_+,t_-\) for actions 1 and 0. Stationarity gives \(E[t]=\kappa E[d]\), and loss gives \(E[dt]=M\), so
\[
t_+=\kappa+\frac{M-\kappa}{2P},\qquad t_-=-\kappa-\frac{M-\kappa}{2(1-P)} .
\]
Consequently, for \(0<P<1,\ |t_\pm|<1\),
\[
s_M\ge \max_{\beta=b_+,b_-}\frac{M-\kappa}{2}\,[A_\beta(t_+)-A_\beta(t_-)].
\tag{*}
\]
For \(M=\kappa\) a constant action already has zero memory heat, and the bound is zero, also directly from conditional Jensen. The two-state reduction determines the lower bound for each \(P,M\) without presuming that a physical two-state memory is optimal.

The right hand side is jointly convex in \((P,M)\): for each branch it is \(P F_{+1}(t_+)+(1-P)F_{-1}(t_-)\), a sum of perspectives of convex functions applied to affine arguments (\(Pt_+\) and \((1-P)t_-\) are affine). Take the maximum of the two convex expressions. The domain \(|Pt_+|<P,\ |(1-P)t_-|<1-P\) is convex as well. Adding world heat is affine. This convex reduction is for *unbounded* size, not a purported convexity of the finite traffic constraints.

**Why steering scales exactly only for symmetric extremes.** Fix \(0<M<1,\ -1<\kappa<M\) and finite distinct extremes. Here \(t_+-t_-\ge2M>0\), so use \(\beta=b_+\) and abbreviate \(A=A_\beta\). The normalized optimum \(N(\kappa)=H_*(M)/(M-\kappa)\) minimizes \([A(t_+)-A(t_-)]/2\) over \(P\). The objective diverges at the feasible endpoints (\(t_+\to1\) or \(t_-\to-1\), \(b_+\ge1\)). Its second \(P\)-derivative is positive: each perspective term above contributes its mass times \(F_d''(t_d)(\partial_Pt_d)^2\); \(F_d''>0\) by the strict margin \(|\kappa|<1\). Thus the minimizer is interior, unique and smooth in \(\kappa\). Its first-order equation and the derivative of the optimum are
\[
\frac{A'(t_+)}{P^2}=\frac{A'(t_-)}{(1-P)^2}=:T>0,\qquad
N'(\kappa)=\frac{2P-1}{4}\left[\frac{A'(t_+)}P-\frac{A'(t_-)}{1-P}\right]
=\frac{T(2P-1)^2}{4}.
\]
The first identity is differentiation in \(P\); in the second the derivative via the minimizer vanishes by that identity. At \(P=1/2\) the first-order equation requires \(A'(M)=A'(-M)\), equivalently \(\cosh((z_M+h_*)/2)=\cosh((-z_M+h_*)/2)\), \(z_M=2\operatorname{artanh}M>0\). This holds exactly when \(h_*=0\). Hence for asymmetric extremes \(N'(\kappa)>0\): for negative steering the naive transfer overestimates the optimum, for positive steering below \(M\) it underestimates it. No numerical separation is needed to refute universal transfer.

### Attainment of (*) as a size-free infimum: explicit finite ladders

First suppose \(M\ne\kappa,\ z_+\ne z_-\), with \(z_\pm=2\operatorname{artanh}t_\pm\). Put a well of mass \(P\) at \(t_+\), action 1. Use action 0 on all other states. Subdivide the interval between the two prescribed well log odds in \(n\) equal steps; give the \(n-1\) interior states total mass \(\eta=n^{-2}\), evenly divided. Give the other well mass \(1-P-\eta\) and posterior coordinate \(t_0=((1-P)t_- -\eta\bar t_{\rm int})/(1-P-\eta)\). Thus *exactly* the prescribed mass, conditional means, loss, and world balance are preserved. For large \(n\) the well moves only \(O(\eta)\) outward, and \(|t_0|<1\). Order the states by increasing log odds. The stationary edge current of hidden state 1 required across a cut is the sum of \(W_s\) to its left, denoted \(K_i\); for state 0 it is \(-K_i\). Uniformly \(K_i=K+O(\eta)\), \(K=\operatorname{sgn}(z_+-z_-)(M-\kappa)/2\), by the two well masses and the bounded world rates. Set \(\beta=b_+\) if \(K>0\), \(\beta=b_-\) if \(K<0\), and \(\tau=\operatorname{sgn}(\beta-1)\).

Here is a local recipe for an edge from \(z\) to \(z+\delta\), \(\delta>0\). For the two extreme readings \(H,L\) put \(u_y=\sigma(z+h_y)\), \(s_y=\sqrt{u_y(1-u_y)}\), take marginal reading currents \(j_H=\tau,j_L=-\tau\), and use forward/backward **traffic** \(f_y=1/(\delta\sqrt{\beta(z)}s_y)\), \(g_y=f_y-j_y>0\) for small \(\delta\). Physical rates are \(f_y/p(y,\text{left})\) and \(g_y/p(y,\text{right})\): each is common to both hidden states as required. The resulting hidden-1 current \(k\) and heat \(h\) obey
\[
k=\tau(u_H-u_L)-(s_H+s_L)/\sqrt{\beta}+O(\delta),\quad
h=\delta[\tau(u_H-u_L)+\sqrt{\beta}(s_H+s_L)]+O(\delta^2).
\]
Indeed \(k=\sum_y[f_yu_y(z)-g_yu_y(z+\delta)]\); for heat use \(\sum_y j_y\log(f_y/g_y)+\sum_y j_y\Delta\log w_y(q)\), where \(w_y(q)=(1-q)w_{0y}+qw_{1y}\). State mass logs cancel and \(d\log w_y(q)/dz=u_y-q\). Both expansions are uniform on the compact well interval (and a small neighborhood). The midpoint logistic identity above gives
\((u_H-u_L)/(s_H+s_L)=S/\cosh((z+h_*)/2)=2\sqrt\beta/|\beta-1|\).
Thus the leading \(k\) has sign \(K\), bounded away from zero there, and \(h/k=\delta\beta(z)+O(\delta^2)\). Multiply both directions' rates at both readings by \(K_i/k>0\). This imposes exact stationarity at every hidden-memory state by the cut balances, with exact edge heat \(K_i h/k\). The sum tends by Riemann integration to \(K\int_{\min(z_-,z_+)}^{\max(z_-,z_+)}\beta(z)\,dz\), precisely the maximum in (*). No world dynamics were switched off on the corridor.

If \(z_+=z_-\), use just the two wells: choose opposite marginal currents \(j_H=-j_L\) to give \(j_H(u_H-u_L)=(M-\kappa)/2\) in the orientation from action 0 to 1. Take both forward traffics large and backward traffics equal to forward minus current. The state-mass terms cancel, \(\Delta\log w_y(q)=0\), so the heat tends to zero as required. If \(M=\kappa\), zero is attained for the fixed-loss infimum by a constant action in world equilibrium. Together these arguments prove equality after infimizing (*) over feasible \(P\), for \(-1<M<1,\ |\kappa|<1\) and finite distinct LLR extremes. For \(L\le D\), infimize also over \(M\ge1-2D\). The world heat is \(-(M-\kappa)\log((1+\kappa)/(1-\kappa))\), since the excess of correct-to-incorrect over incorrect-to-correct world flux is \(M-\kappa\); add it *before* minimizing to obtain total EP.

**Generalization to arbitrary positive world flip rates specified by the binary action.** For action \(d\), denote its rates by \(r_{0d},r_{1d}\), set \(c_d=(r_{0d}+r_{1d})/2\), \(u_d=(r_{0d}-r_{1d})/(r_{0d}+r_{1d})\). Use action masses \(P_d\) and conditional signed posteriors \(t_d\). Impose normalization, the prescribed linear loss constraint on the joint masses, and \(\sum_d W_d=0\) with \(W_d=P_dc_d(u_d-t_d)\). The exact size-free objective is
\[
\max_{\beta=b_\pm}\Big[-\sum_d W_d A_\beta(t_d)\Big]
       +\sum_d W_d\log(r_{0d}/r_{1d})
\]
for total EP (drop the last term for heat). Indeed the convexity proof for \(F_d\) needs only a coefficient \(u_d\in[-1,1]\) in place of \(\kappa d\); multiply it by \(c_d>0\). The same two-well construction preserves both conditional means and both action masses, hence exactly the new world balance and loss. Its limiting cut current is \(W_{\rm left}=-W_{\rm right}\), which picks the maximizing branch just as before. If the two \(W_d\) are zero, a stationary mixture of constant-action equilibria gives zero cost. This generalization assumes the fixed world rates depend on memory only through the specified action; the earlier constant-multiplier graph proof has no such restriction.

### Zero channel entries, no information, and endpoint steering

**THEOREM (zero cells).** For a finite informative channel, discard outputs of zero probability under both inputs; allow extreme \(h_L=-\infty\) and/or \(h_H=+\infty\). At each finite \(z\) define \(u_j=\sigma(z+h_j)\) and use the nonsingular expression
\[
d(z)=\frac{\sqrt{u_H(1-u_H)}+\sqrt{u_L(1-u_L)}}{u_H-u_L},\qquad b_\pm=\exp(\pm2\operatorname{arsinh}d).
\]
This agrees with the previous \(d\) at finite extremes. For both extremes infinite \(d=0\), so both branches equal 1. For just \(h_H=+\infty\), \(d=e^{(z+h_L)/2}\); for just \(h_L=-\infty\), \(d=e^{-(z+h_H)/2}\). The quadratic lower proof extends pointwise: take the limiting midpoint logistic \(v\) (1 or 0 for one infinite extreme; irrelevant for \(b=1\)). Its discriminant condition holds for all readings by continuity, in the undivided form \(|b-1|\,|v-u|\le2\sqrt{bu(1-u)}\). These branches still satisfy \(|(\log b)'|\le1\). For the constant inequality take \(C=1\) if the range is infinite.

For the upper bound garble the output with probability \(\alpha>0\) into an independent uniform output. The resulting positive channel \(w^\alpha\) converges to \(w\); its \(b_\pm\) converge uniformly on compact \(z\)-intervals by the displayed extreme-posterior formula. Any finite design for the garbled sensor can run on the original sensor: use the postprocessing matrix \(R\) to set \(k_y=\sum_i R_{yi}k_i^\alpha\). This reproduces the averaged generators exactly and costs **at most** the old heat. Indeed for each original reading and edge \((A a-B b)\log(a/b)\), \(A=p(y,s), B=p(y,t)\), is jointly convex in the rate pair \((a,b)\); it is a nonnegative linear combination of the two convex relative-entropy perspectives \(a\log(a/b), b\log(b/a)\). Jensen and summation over \(y\) give the assertion. One can first discard all non-extreme readings for the purpose of this upper proof: replace the rest by 'inactive' and mix **only the two active columns** by the binary stochastic matrix with diagonals \(1-\alpha\), off-diagonals \(\alpha\). Their masses need not sum to 1 in each row; all construction and convexity formulas use the unnormalized columns. This also proves extreme-readings-only sufficiency with zero cells. Taking \(\alpha\downarrow0\) in the upper bound gives (*).

In the discrete summation model, if there are countably many outputs and an extreme is not attained, use infimum/supremum LLRs. The lower proof holds reading by reading and sums for finite average rates and well-defined finite heat (the stationary resolved EP is a nonnegative sum). For the upper proof select two outputs tending to the extremes; their \(d(z)\) converge uniformly on the compact well intervals. Thus "only the extreme readings" in that case means arbitrarily close to the extremes.

**THEOREM (uninformative channel).** If all non-null LLRs are equal they are zero. The averaged memory generator \(Q\) is autonomous. Its stationary distribution is \(P_s\). Jensen/log-sum (or the reading-resolved stationary EP of the autonomous memory) gives \(s_M\ge0\). The reverse generator \(Q^*\) in this distribution satisfies \((2I-Q^*)t=2\kappa d\) by subtracting the two hidden-state balance equations. Taking the \(P\)-weighted inner product with \(t\) gives \(2\kappa M=2E[t^2]+\frac12\sum_{s,t'}P_s Q^*_{st'}(t_{t'}-t_s)^2\); Cauchy gives \(E[t^2]\ge M^2\). For \(\kappa\ne0\), \(M=0\) would force \(t=0\) and contradict the balance equation. Thus \(M\) lies between 0 (excluded) and \(\kappa\) (included); for \(\kappa=0\) only \(M=0\) is possible. The whole feasible range has zero minimum heat: use a fair two-state action chain switching at the same rate \(\gamma\) for both directions and all readings. The displayed equation gives \(M=\kappa/(1+\gamma)\); a constant action gives \(M=\kappa\). In particular the uninformative sensor cannot go below error .25 for away-1/toward-3, even with arbitrarily many states. There is no finite noise multiplier to interpret as \(\infty\cdot l_X\).

**THEOREM (endpoint conventions).** Nonnegative world rates mean \(|\kappa|\le1\). If \(M\ne\kappa\), any feasible design has both actions and \(|t_\pm|<1\): a deterministic action-conditional hidden bit would have zero outgoing world flux there (stationarity forbids entry into a zero cell), hence zero net world current on that action, whereas its required magnitude is \(|M-\kappa|/2\). For \(|\kappa|<1\) each occupied state's posterior is interior. For \(|\kappa|=1\), individual posteriors can be deterministic. To extend conditional Jensen rigorously, cap \(b_+\) at \(R>1\) (within the valid multiplier interval and still log-Lipschitz with constant 1); \(b_-\) is already bounded. Smooth the joint distribution by replacing \(q_s\) by \((1-\delta)q_s+\delta/2\) at fixed \(P_s\) and rates. The joint balance residuals are \(O(\delta)\); \(V_x,G\) and \(B\) for bounded multipliers are \(O(1+|\log\delta|)\) on these posteriors. Hence the edge proof and summation by parts give the world bound with an error tending to zero. Apply conditional Jensen *before* taking \(\delta\downarrow0\); the two conditional means are interior, so their two terms converge without singularities. Then take \(R\to\infty\). The constant-multiplier proof extends in the same way, with \(I\) having its usual zero-traffic convention: whenever a hidden state has positive traffic across an edge, both of its endpoint occupancies are positive by stationarity. These arguments only discard unoccupied memory states. The upper construction requires bounded world rates and interior conditional means, not strict positivity of world rates. If \(M=\kappa=\pm1\), every occupied state has zero world flux and a deterministic bit, and \(s_M\ge0\) by the stationary EP of its closed memory dynamics, with equality for constant action. At \(|\kappa|=1\) world heat and total EP are infinite for \(M\ne\kappa\) (positive unidirectional flux), zero world heat otherwise. An empty feasible set has value \(+\infty\).

### Exact finite-size program

Fix an action map, a reversible support for each reading, and positive recurrent-class occupancies \(p_{xs}\) (zero occupancies can instead be treated using the rate parametrization below). Set \(F_{xy,st}=p_{xs}w_{xy}k_{y,st}\) for \(s\ne t\). Impose this equality with a single nonnegative \(k_{y,st}\) for both \(x\)'s; zeros of \(w\) require zero traffic. Impose normalization, Hamming loss at most \(D\), and at each \((x,s)\) require that net incoming memory traffic plus net incoming world traffic be zero. World traffic out of \((x,s)\) is \(p_{xs}r_{xs}\), where \(r_{xs}=1-\kappa\) if \(x=a(s)\) and \(1+\kappa\) otherwise. Minimize the stated heat, \(\sum F_{xy,st}\log(k_{y,st}/k_{y,ts})\), over these variables and the action maps and supports. For total steady EP add \(\sum p_{xs}r_{xs}\log(r_{xs}/r_{1-x,s})\). These terms use the resolved-channel convention in the mission and omit the external cost of supplying the sensor. Infimize over sizes if size is free. Every design maps to a feasible point with identical objective, and conversely the common rates at any feasible point define that design, with stationary distribution \(p\) by the balance equations. Thus both infima are exact; they need not be attained at finite rates.

Equivalently, if \(\mathcal E(f,g)=(f-g)\log(f/g)\), minimize
\[
\sum_s\mathcal E(p_{0s}r_{0s},p_{1s}r_{1s})+
\sum_{s<t,x,y}\mathcal E(F_{xy,st},F_{xy,ts}).
\]
Splitting each log traffic ratio into the log rate ratio and log occupancy ratio gives the heat objective above: all occupancy terms cancel by joint stationarity, and the same \(w_{xy}\) occurs in both directions. Use \(\mathcal E(0,0)=0\), \(\mathcal E(f,0)=+\infty\) for \(f>0\), symmetrically. This shows nonnegativity of total EP. For each fixed \(p\) the inner flow minimization is convex (linear equal-rate constraints, convex \(\mathcal E\)); minimizing only the first term over balanceable \(p\) would omit the generally positive observation-constrained memory EP. This is precisely where the full-observation floor ceases to be exact.

## 4. Open

The numerical optimum at each *fixed* finite size is not identified by the size-free expression. No claim is made of uniqueness of a physical topology or of a full solution for arbitrary multistate worlds, finite-rate sensors, or additional fixed mechanisms.

## 5. Ledger

**NUMERICALLY CHECKED — command:** `python3 -B solve_code/check.py`. Selected output at \(D=.35\) (heat units per unit time, not total EP):

|Channel, steering|\(C\)|\(C\Phi_\kappa\)|Exact-formula heat|\(P\)|
|---|---:|---:|---:|---:|
|BSC(.2), 0|9|1.6714059|1.714907135|.50000000|
|BAC(.1,.3), 0|7.580754|1.4078351|1.491717216|.52102998|
|BAC(.05,.35), 0|5.719503|1.0621790|1.205797351|.53578021|
|3-output binomial (.3/.7), 0|6.25|1.1606985|1.188029171|.50000000|
|BAC(.1,.3), −.5|7.580754|3.7542270|3.967436353|.51686238|
|BSC(.2), +.5|9|−1.1142706|−.013414388|.50000000|

The unsteered BSC price is \(9.234240804\) times \(\Phi=.185711763\); reported finite heats at sizes 2 and 4 exceed the exact infimum by .502669 and .045306. Its linear-response ratio at \(M=.001\) is 9.0000024000. The supplied 1.000028 empirical minimum ratio is consistent with the proved lower ratio 1; the 1190 historical searches are not needed or claimed as rerun. The harvest prediction lies below the supplied feasible −.01339. The table gives fixed-loss values; for the displayed non-harvesting rows they are also the loss-budget values: \(H_*\) is convex by the perspective argument and projection. At \(M>\max(0,\kappa)\), \(t_+-t_-=2\kappa+(M-\kappa)/(2P(1-P))\ge2M>0\); hence \(H_*(M)\ge0=H_*(\kappa)\) and it is nondecreasing there.

- Read `MISSION.md`. Recorded the exact optimization before investigating the proposed bound.
- Derived the common cycle potential and the linear-in-flux interpolation; saved the all-graph and local proofs.
- Optimized the multiplier pointwise and proved the signed-confidence Jensen reduction. A first quadrature at \(e=.2,D=.35\) gives 1.7149071351.
- Identified the integral analytically with the optimized corridor expression, not just its linear-response tangent.
- Found the reciprocal endpoint of the allowed multiplier interval, relevant to memory heat extraction.
- Proved conditional Jensen for asymmetric channels, reducing the bound to one scalar at fixed loss and steering.
- Constructed a finite stationary sequence reaching the conditional bound with exact loss and both currents, for either branch and for asymmetric extreme readings.
- **NUMERICALLY CHECKED** (`python3 -B solve_code/check.py`): heat \(1.714907135,1.491717216,1.205797351\) for BSC and the two BACs; BAC1 at \(\kappa=-.5\) gives \(3.967436353\) absolute heat (the mission's 2.659644 is a ratio, not heat). BSC at \(\kappa=.5,L=.35\) gives \(-.013414388\). At 256 edges the respective BSC, steered BAC, and harvesting finite-ladder excesses over their predictions were \(2.52\,10^{-5},4.91\,10^{-5},7.27\,10^{-9}\); stationarity residual below \(2\,10^{-13}\). Interpreting “binomial k=3” as three Bernoulli trials gives \(C=3.168267\), heat .598315, *not* the quoted numbers; the interpretation as three outputs is checked below.
- **NUMERICALLY CHECKED** (same command): three **outputs** (two trials) gives \(C=6.25\), heat \(1.188029171\), KL-matched BSC heat \(2.131667\), matching all three supplied figures. The steered BAC1 ratios are \(2.659643739\) vs \(2.666666667\), and the independent minimization of the supplied BSC corridor expression agreed within \(5.68\,10^{-12}\) across 20 cases. The away-1/toward-3 example gives memory heat \(1.036064\), total EP \(0.464785\) in the noiseless limit.
- Extended the exact form to zero cells by stochastic postprocessing, treated no-information feasibility directly, and checked endpoint-steering conventions by bounded-potential regularization.
- Extracted the sharp local example, linear-response limit, world floor, transfer condition, and explicit convex reduced total-EP objective.
- **NUMERICALLY CHECKED** (`python3 -B solve_code/cycles.py`, fixed seed): 500 finite cyclic designs, directly solving their \(2n\)-state generators. Minimum raw edge slack \(H_e-CI_e=-1.360660\); after the potential correction \(+0.000389\). Minimum full heat minus (*) \(+0.665958\); maximum stationarity residual \(1.6\,10^{-15}\). A balanced BAC1 edge with log-odds step .1, .01, .001, .0001 gave ratios \(7.62257048,7.58116935,7.58075776,7.58075364\), approaching \(C=7.58075361\). Thus the mission's reported 7.580752 is slightly below the exact constant.
- Expressed the finite-size optimization as fixed-world EP plus a constrained convex inner memory EP, and extended the size-free two-action formula to arbitrary positive action-named flip rates.
- Proved analytically the direction and strictness of the failure of symmetric transfer for nonsymmetric finite LLR ranges.
- Sharpened the two-well statement to concentration for every symmetric minimizing sequence at fixed positive correction and nonattainment by any one finite-rate design.
- **NUMERICALLY CHECKED** (`python3 -B solve_code/check.py`): BAC1 derivatives \(d[H_*/(M-\kappa)]/d\kappa\) at \(-.5,0,.2\) were .02095824, .03272094, .04035005; centered differences .02095824, .03272094, .04035008. With irreversible world rates the 256-edge memory-heat gaps were \(4.99\,10^{-5}\) (BAC2, \(\kappa=-1\)) and \(1.52\,10^{-8}\) (BSC, \(\kappa=1\)); total EP is infinite in both non-rest cases.
