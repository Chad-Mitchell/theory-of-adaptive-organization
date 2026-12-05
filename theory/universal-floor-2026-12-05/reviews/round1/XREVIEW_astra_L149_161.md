*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — SOLVE_p_astra.md lines 149–161

Referee review of `TARGET/STEP.md` (zero channel cells, uninformative channel, endpoint conventions \(|\kappa|=1\)).

Status: complete

Scope of this step: the singular boundary of the binary-telegraph size-free form already proved for finite positive channels and \(|\kappa|<1\) in `TARGET/SOLVE_full.md:1–147`. It does not address arbitrary finite worlds, layers, or currency. Those remain outside the excerpt.

Independent checks live in `xreview_code/verify_step.py` and `xreview_code/limits.py`. They do not import `TARGET/code`.

## Claim table

| ID | Lines | Claim (short) | Rating |
|----|-------|----------------|--------|
| Z1 | 7–11 | Nonsingular \(d(z)\), \(b_\pm=\exp(\pm 2\operatorname{arsinh} d)\) after discarding double-zero outputs; extremes \(h_L=-\infty\), \(h_H=+\infty\) allowed | CORRECT |
| Z2 | 11 | Formula agrees with the previous finite-extreme \(d\) | CORRECT BUT KNOWN |
| Z3 | 11 | Both extremes infinite \(\Rightarrow d=0\), both branches \(=1\) | CORRECT |
| Z4 | 11 | One extreme: \(h_H=+\infty\Rightarrow d=e^{(z+h_L)/2}\); \(h_L=-\infty\Rightarrow d=e^{-(z+h_H)/2}\) | CORRECT |
| Z5 | 11–12 | Quadratic lower proof extends; undivided discriminant \(\lvert b-1\rvert\,\lvert v-u\rvert\le 2\sqrt{bu(1-u)}\) for all readings | CORRECT |
| Z6 | 12 | Branches satisfy \(\lvert(\log b)'\rvert\le 1\) | CORRECT |
| Z7 | 12 | Constant inequality: take \(C=1\) if the range is infinite | CORRECT |
| Z8 | 14 | \(\alpha\)-garble \(w^\alpha\to w\); \(b_\pm\) converge uniformly on compact \(z\)-intervals | CORRECT |
| Z9 | 14 | Garbled design runs on the original sensor via \(k_y=\sum_i R_{yi}k_i^\alpha\); same averaged generators; heat at most the old heat | CORRECT |
| Z10 | 14 | Edge form \((Aa-Bb)\log(a/b)\) is jointly convex in \((a,b)\) as a nonnegative combination of relative-entropy perspectives; Jensen + sum over \(y\) | CORRECT |
| Z11 | 14–16 | Non-extreme columns may be dropped; mix only the two active columns by the binary stochastic matrix; unnormalized columns are valid; \(\alpha\downarrow 0\) yields \((*)\) and extreme-only sufficiency with zero cells | CORRECT |
| Z12 | 16 | Countable outputs, extreme not attained: inf/sup LLRs; lower proof sums; upper proof uses outputs arbitrarily close to the extremes, uniform \(d(z)\) on compact wells | CORRECT |
| U1 | 18 | All non-null LLRs equal \(\Rightarrow\) they are zero | CORRECT |
| U2 | 18 | Averaged memory generator \(Q\) is autonomous; stationary distribution is \(P_s\); \(s_M\ge 0\) | CORRECT |
| U3 | 18 | Reverse generator: \((2I-Q^*)t=2\kappa d\); inner product identity \(2\kappa M=2E[t^2]+\frac12\sum P_s Q^*_{st'}(t_{t'}-t_s)^2\) | CORRECT |
| U4 | 18 | Cauchy \(E[t^2]\ge M^2\); for \(\kappa\neq 0\), \(M=0\) excluded; \(M\) between \(0\) (excluded) and \(\kappa\) (included); \(\kappa=0\Rightarrow M=0\) only | CORRECT |
| U5 | 18 | Feasible range has zero minimum heat via fair two-state chain: \(M=\kappa/(1+\gamma)\); constant action gives \(M=\kappa\) | CORRECT |
| U6 | 18 | Uninformative sensor cannot go below error \(0.25\) for away-1/toward-3, any number of states | CORRECT |
| U7 | 18 | No finite noise multiplier interprets \(\infty\cdot l_X\) | CORRECT |
| E1 | 20 | Nonnegative world rates mean \(\lvert\kappa\rvert\le 1\) | CORRECT |
| E2 | 20 | If \(M\neq\kappa\), both actions are used and \(\lvert t_\pm\rvert<1\); deterministic action-conditional bit has zero net world current, but required magnitude is \(\lvert M-\kappa\rvert/2\) | CORRECT |
| E3 | 20 | \(\lvert\kappa\rvert<1\): occupied posteriors interior; \(\lvert\kappa\rvert=1\): posteriors may be deterministic | CORRECT |
| E4 | 20 | Cap \(b_+\) at \(R>1\) (still log-Lipschitz constant 1); \(b_-\) already bounded | CORRECT |
| E5 | 20 | Smoothing \(q_s\mapsto(1-\delta)q_s+\delta/2\): balance residuals \(O(\delta)\); \(V_x,G,B=O(1+\lvert\log\delta\rvert)\) for bounded multipliers; world-bound error \(\to 0\) | CORRECT |
| E6 | 20 | Conditional Jensen before \(\delta\downarrow 0\); then \(R\to\infty\); constant-multiplier proof and zero-traffic convention for \(I\) extend; only unoccupied states discarded | CORRECT |
| E7 | 20 | Upper construction needs bounded world rates and interior conditional means, not strict positivity of world rates | CORRECT |
| E8 | 20 | \(M=\kappa=\pm 1\): zero world flux, deterministic bit, \(s_M\ge 0\) with equality for constant action | CORRECT |
| E9 | 20 | At \(\lvert\kappa\rvert=1\), world heat and total EP are infinite for \(M\neq\kappa\), zero world heat otherwise; empty feasible set has value \(+\infty\) | CORRECT |

## Rating

All 29 claims check. One identity (Z2) is already in the reviewed finite-channel argument. No claim is wrong, overclaimed, or left with an open gap. The three Lean files typecheck and do not formalize these theorems.

## Zero cells (Z1–Z12)

Notation matches `SOLVE_full.md:36–46`: \(u=\sigma(z+h)\), \(s=\sqrt{u(1-u)}\), \(\sigma\) logistic, and
\[
d_{\mathrm{old}}(z)=\frac{\cosh((z+h_*)/2)}{\sinh(\Lambda/2)},\qquad
b_\pm=\exp(\pm 2\operatorname{arsinh} d).
\]
Double-zero outputs are undefined (\(\log(0/0)\)) and carry no traffic. Discarding them is the right domain (Z1).

**Z2 — CORRECT BUT KNOWN.** With \(a=(z+h_H)/2\), \(b=(z+h_L)/2\),
\[
s_H+s_L=\frac{\cosh a+\cosh b}{2\cosh a\cosh b},\qquad
u_H-u_L=\frac{\sinh(a-b)}{2\cosh a\cosh b}.
\]
The ratio collapses by sum-to-product:
\[
\frac{s_H+s_L}{u_H-u_L}=\frac{\cosh((a+b)/2)}{\sinh((a-b)/2)}=d_{\mathrm{old}}.
\]
This is the midpoint identity already stated at `SOLVE_full.md:135`. Float check: \(\max|d_{\mathrm{new}}-d_{\mathrm{old}}|=4.1\times 10^{-12}\) on 200 random finite extremes (roundoff, not a counterexample).

**Z3.** If \(h_H=-h_L=H\to\infty\), then \(d_{\mathrm{old}}=\cosh(z/2)/\sinh(H/2)\to 0\) for each finite \(z\), uniformly on compacts. Measured max on \(\{-3,-1,0,1,3\}\): \(2.1\times 10^{-4}\) at \(H=20\), \(9.7\times 10^{-9}\) at \(H=40\), \(2.0\times 10^{-17}\) at \(H=80\). Thus \(b_\pm\to\exp(0)=1\). The nonsingular plug-in \((0+0)/(1-0)=0\) agrees.

**Z4.** At \(u_H=1\), \(d=s_L/(1-u_L)=\sqrt{u_L/(1-u_L)}=e^{(z+h_L)/2}\), since \(u/(1-u)=e^{z+h}\). The other side is \(\sqrt{(1-u_H)/u_H}=e^{-(z+h_H)/2}\). Algebraic residual \(7\times 10^{-15}\). Approach from finite \(H\): max error \(2\times 10^{-4}\) at \(H=20\), \(3\times 10^{-15}\) at \(H=80\).

**Z5.** The integrand identity in `SOLVE_full.md:44–46` holds for an arbitrary center \(v(z)\), not only the finite midpoint. Subtracting \(b(z)I_y+j\Delta G\) with \(dG/dz=(b-1)(q-v)\) produces
\[
\frac{j^2}{T}+(b-1)(v-u)\,j z'+b\,T u(1-u)(z')^2.
\]
Nonnegativity for all \((j,z')\) is exactly \(|b-1|\,|v-u|\le 2\sqrt{bu(1-u)}\). Direct check, not only continuity:

- Finite extremes: the form is \(\ge 0\) on 100 random channels; equality slack on the extreme readings is \(1.9\times 10^{-14}\).
- One infinite extreme, say \(h_H=+\infty\), \(v\equiv 1\), \(d=e^{(z+h_L)/2}\), \(b=(d+\sqrt{1+d^2})^2\). Then \(b-1=2d\sqrt{b}\). At the surviving finite extreme, \(\sqrt{u/(1-u)}=d\), so the undivided form is an equality. For every larger LLR the right-hand side grows. A reading below \(h_L\) violates it (9/9 samples), so the extreme is sharp.
- The infinite reading itself has \(u=v\in\{0,1\}\), both sides zero. Re-derived from \(T=w_{0y}M_0\) or \(T=w_{1y}M_1\): the \((z')^2\) coefficient vanishes with \(u(1-u)\), and the cross term vanishes because \(v=u\), leaving \(j^2/T\ge 0\).
- Both extremes infinite: \(b=1\), cross term absent, integrand \(j^2/T+T u(1-u)(z')^2\ge 0\) for every reading. The center \(v\) drops out.
- 200 random \((j,z')\) samples of the one-sided quadratic: no negative values.

**Z6.** \(\frac{d}{dz}\log b=2 d'/\sqrt{1+d^2}\). Finite case: this equals \(\sinh x/\sqrt{S^2+\cosh^2 x}\) with \(x=(z+h_*)/2\), hence absolute value \(\le|\tanh x|<1\). Already at `SOLVE_full.md:102`; rechecked, max \(|\cdot|=0.99946\) on 300 samples. One-sided: \(d'= \pm d/2\), so the derivative equals \(\pm d/\sqrt{1+d^2}\in(-1,1)\). Both infinite: derivative 0.

**Z7.** \(\coth^2(\Lambda/4)\to 1\) as \(\Lambda\to\infty\) (value \(1+10^{-6}\) already at \(\Lambda=40\)). One-sided \(b_+(z)\downarrow 1\) as \(z\) runs toward the infinite end (min on \([-30,5]\) is \(1.000001\)), so no constant larger than 1 sits in every \([b_-(z),b_+(z)]\). Multiplier \(1\) removes the cross term and is admissible on the extended domain. Matches the remark at `SOLVE_full.md:50`.

**Z8.** Garble \(w^\alpha=(1-\alpha)w+\alpha/n\) has finite positive entries, and \(h_L\le h_L(\alpha)\le 0\le h_H(\alpha)\le h_H\) when the original extremes are finite and nonnegative-max / nonpositive-min (forced by \(\sum_y w(y|1)=\sum_y w(y|0)\)). The original maximizing output’s mixture LLR tends to \(h_H\), so the extremes converge, and \(d\) is continuous in them. Uniformity on a compact \(z\)-set follows. Measured sup-norm of \(b\) on \(\{-3,-1,0,1,3\}\):

| Channel | \(\alpha\) | \(\sup\|b_\alpha-b\|\) |
|---|---:|---:|
| BAC(.1,.3) | \(10^{-3}\) | \(1.3\times 10^{-1}\) |
| BAC(.1,.3) | \(10^{-6}\) | \(1.3\times 10^{-4}\) |
| Z-channel (one zero cell) | \(10^{-4}\) | \(2.2\times 10^{-1}\) |
| Z-channel | \(10^{-8}\) | \(2.2\times 10^{-3}\) |
| Z-channel | \(10^{-12}\) | \(2.2\times 10^{-5}\) |
| perfect bit | \(10^{-4}\) | \(6.9\times 10^{-2}\) |
| perfect bit | \(10^{-8}\) | \(6.7\times 10^{-4}\) |

Zero-cell convergence is only logarithmic (\(h_H(\alpha)\sim\log(1/\alpha)\): 19.0 at \(10^{-8}\), 28.2 at \(10^{-12}\)), but the sup-norm on the compact does go to 0. A rare extreme output (LLR 4, small mass) at \(\alpha=10^{-6}\) has sup error \(2.5\times 10^{-3}\) and the same limit.

**Z9–Z10.** If \(R(i\mid y)\) is the garble and \(k_y=\sum_i R(i\mid y)\,k_i^\alpha\), then
\[
\sum_y w(y\mid x)\,k_y=\sum_i w^\alpha(i\mid x)\,k_i^\alpha.
\]
Averaged generators match. Heat of one edge is
\[
(Aa-Bb)\log(a/b)=A\,a\log(a/b)+B\,b\log(b/a),
\]
with \(A=p(y,s)\), \(B=p(y,t)\) independent of the rates. Identity residual \(1.8\times 10^{-15}\). The analytic Hessian quadratic form is
\[
A\Bigl(\frac{x}{\sqrt a}-\sqrt a\,\frac{y}{b}\Bigr)^2+B\Bigl(\sqrt b\,\frac{x}{a}-\frac{y}{\sqrt b}\Bigr)^2\ge 0
\]
(minimum eigenvalue \(-8.9\times 10^{-16}\) on 500 random points; a finite-difference Hessian that dipped to \(-3\times 10^{-3}\) was differentiation noise). Jensen on each original symbol, then summation over \(y\), gives original heat \(\le\) garbled heat. On 40 random positive channels the gap \(\mathrm{heat}_{\mathrm{garbled}}-\mathrm{heat}_{\mathrm{original}}\) had minimum \(+7.4\times 10^{-3}\) and no sign violation.

**Z11.** The ladder identities use only per-reading posteriors \(\sigma(z+h_y)\). They never require the selected columns to sum to 1. Mixing just the two extreme columns by \(\begin{psmallmatrix}1-\alpha&\alpha\\\alpha&1-\alpha\end{psmallmatrix}\) keeps the averaged-generator identity and the convexity argument. One hundred random substochastic pairs, including a structural zero, gave no Jensen violation (minimum gap \(+1.8\times 10^{-6}\)). For each \(\alpha>0\) the garbled extremes are finite and positive, so the already-proved positive-channel upper bound applies. Uniform convergence of \(b_\pm\) on the compact well interval sends that upper bound to \((*)\). Combined with Z5, the size-free infimum equals \((*)\), using only the extreme columns.

**Z12.** If \(h_H=\sup h_y\) is not attained, every actual reading still obeys the discriminant for the sup/inf multiplier, so each edge’s quadratic remainder is nonnegative. Under the stated finite-heat hypothesis the sum of those inequalities is the claimed bound (nonnegative summands, Tonelli). For the upper bound, \(d(z)\) is continuous in the two endpoint LLRs, uniformly on compacts: errors \(0.55\), \(0.040\), \(0.0039\) as the high LLR sits \(1\), \(0.1\), \(0.01\) below a finite target. A geometric family with LLR \(=y\log(3/2)\), extreme not attained, approaches the one-sided \(d\) with errors \(1.09\), \(0.123\), \(2.1\times 10^{-3}\), \(6.3\times 10^{-7}\) at \(y_{\max}=10,20,40,80\). “Only the extreme readings” therefore means readings arbitrarily close to the sup and the inf.

## Uninformative channel (U1–U7)

**U1.** Non-null outputs obey \(w(y\mid 1)=e^{h}w(y\mid 0)\). Summing gives \(e^{h}=1\). An infinite common value would put one input’s total mass at 0. So the common value is 0, and \(w(\cdot\mid 1)=w(\cdot\mid 0)\).

**U2.** The averaged memory rates \(\sum_y w(y)k_{y,st}\) do not depend on the hidden bit, so the memory marginal is Markov with that generator \(Q\) and its stationary distribution is the memory marginal \(P\). Memory heat equals \(\sum(f-g)\log(f/g)\) after the occupancy telescope cancels by \(PQ=0\), hence \(s_M\ge 0\). On 180 random autonomous chains (4 states, \(\kappa\in\{0,\pm 0.3,\pm 0.4,0.8,\pm 1\}\)) no heat was negative.

**U3.** World rates \(r=1-\kappa\) on a match and \(1+\kappa\) on a mismatch give \(W_s=P_s(\kappa d_s-t_s)\) (`SOLVE_full.md:74`, already reviewed). Autonomy gives \((\pi_1 Q)_s+W_s=0\) and \((\pi_0 Q)_s-W_s=0\). Subtraction, \(\pi_1-\pi_0=Pt\), and \(Q^*_{su}=(P_u/P_s)Q_{us}\) produce \((2I-Q^*)t=2\kappa d\). The Dirichlet identity
\[
\sum_{s,u}P_s Q^*_{su}(t_u-t_s)^2=-2\sum_s P_s t_s(Q^*t)_s
\]
then gives exactly the displayed inner product. Max residual on the same 180 chains: \(3.6\times 10^{-15}\). No reversibility was used.

**U4.** Cauchy–Schwarz with \(d_s=\pm 1\): \(M^2=(E[dt])^2\le E[t^2]\). The Dirichlet term is nonnegative, so \(\kappa M\ge E[t^2]\ge M^2\). Thus \(M\) lies between 0 and \(\kappa\). If \(\kappa\neq 0\) and \(M=0\), then \(t\equiv 0\), so the balance equation reads \(0=2\kappa d\), which is impossible. If \(\kappa=0\), then \(E[t^2]=0\), so \(M=0\) is the only possibility. Zero violations of the interval on the 180 chains. Finite \(\gamma\) never reaches \(M=0\): at \(\gamma=10^6\), \(\kappa=1/2\), \(M=5\times 10^{-7}\).

**U5.** Two actions, switch rate \(\gamma\) both ways, all readings. Symmetry \(t_+=-t_-=t\), \(P=1/2\), and the balance \((1/2)(\kappa-t)-(\gamma t)/2=0\) give \(t=\kappa/(1+\gamma)\). Then \(M=E[dt]=t\). The same value falls out of \((2I-Q^*)t=2\kappa d\). Equal forward and backward rates give heat 0. Constant action is \(\gamma=0\), \(t=\kappa\), \(M=\kappa\), heat 0. Direct 4-state solves for \(\kappa\in\{0.2,0.5,-0.7,0.9\}\) and \(\gamma\in\{0,0.3,1,4,20\}\) match to \(2.2\times 10^{-15}\). Every feasible \(M\) is hit.

**U6.** Away-1 / toward-3 is the telegraph with those rates. The stationary bias is \((3-1)/(3+1)=1/2\), which is \(\kappa\) in the unit-speed normalization (`TARGET/code/check.py:138` calls the physical system twice the \(\kappa=1/2\) model; the factor 2 scales time, not the bias). Hence \(M\le 1/2\) and Hamming error \(L=(1-M)/2\ge 1/4\). The Dirichlet argument never uses the number of states. A faster world with the same rate ratio cannot push \(|M|\) past \(\kappa\); slowing the memory only shrinks \(|M|\).

**U7.** At \(\Lambda=0\) the finite-channel multiplier \(\coth^2(\Lambda/4)\) diverges, and \(S=\sinh(\Lambda/2)=0\) makes \(d_{\mathrm{old}}\) undefined. On the fair chain, \(l_X=-\sum W_s z_s<0\) while \(s_M=0\), so \(\infty\cdot l_X\) is not a finite lower bound and does not encode the restriction on \(M\). The theorem replaces that product by \(s_M\ge 0\) on the interval of U4.

## Endpoint conventions (E1–E9)

**E1.** Match rate \(1-\kappa\), mismatch rate \(1+\kappa\) (`SOLVE_full.md:165`). Both are nonnegative if and only if \(|\kappa|\le 1\).

**E2.** One action forces \(\sum W_s=P(\kappa d-t)=0\), so \(t=\kappa d\) and \(M=\kappa\). Thus \(M\neq\kappa\) uses both actions. Action-1 world current is
\[
\sum_{a=1}W_s=P(\kappa-t_+)=-(M-\kappa)/2,
\]
residual 0 on five \((M,\kappa,P)\) samples, including \(\kappa=\pm 1\). If the action-conditional bit were deterministic, every state of that action would be a point mass. Stationarity forbids positive inflow into the empty hidden cell, so that action’s world current would be 0, contradicting \(|M-\kappa|/2\neq 0\). At \(|\kappa|<1\) the exit rate is positive, so a deterministic occupied state is already impossible (E3); the current contradiction still applies. At \(\kappa=1\), \(t_+=1\) forces \(M=1\) from the conditional-mean formula.

**E3.** For \(|\kappa|<1\) every exit rate is at least \(1-|\kappa|>0\). An empty hidden cell at an occupied memory state would have positive world inflow and no outflow. This is `SOLVE_full.md:48`. At \(|\kappa|=1\) the match rate is 0, so a deterministic matching bit has no world flux and is stationary. Constant action attains it.

**E4.** \(d>0\) so \(b_+=\exp(2\operatorname{arsinh} d)>1\) and \(b_-=1/b_+\in(0,1)\). For \(b>1\), \((b-1)/\sqrt{b}\) is increasing, so every value in \([b_-,b_+]\) meets the discriminant (`SOLVE_full.md:64`). Hence \(\min(b_+,R)\) with \(R>1\) is an admissible multiplier. \(\log b_+\) is 1-Lipschitz by Z6, and the minimum of a 1-Lipschitz function and a constant is 1-Lipschitz. On a BAC with the cap set at the median of \(\log b\), finite-difference slopes were 0.964 uncapped and 0.672 capped.

**E5.** Write \(p'_{x s}=(1-\delta)p_{xs}+(\delta/2)P_s\). Memory fluxes are linear in \(p\), and
\[
W'_s=(1-\delta)W_s+(\delta/2)P_s(r_{0s}-r_{1s}).
\]
The balance residual is exactly \((\delta/2)\) times a \(\delta\)-independent generator applied to \(P\). On the fair chain at \(\kappa=0.6\), \(\gamma=1\), the unsmoothed residual was \(2\times 10^{-16}\) and \(\mathrm{residual}/\delta\) stayed \(0.300\) at \(\delta=10^{-2},10^{-3},10^{-4}\). Smoothed posteriors lie in \([\delta/2,1-\delta/2]\), so \(|z|\le\log(2/\delta-1)\). A multiplier capped by \(R\) gives \(|V_x|,|G|,|B|\le R|z|=O(1+|\log\delta|)\). Pairing the \(O(\delta)\) residual current with that potential leaves an \(O(\delta|\log\delta|)\) error, which tends to 0 for each fixed finite-rate design. Heat itself moves by \(O(\delta)\) because the log rate ratios stay fixed. Designs that already have \(E(f,0)=+\infty\) satisfy the bound trivially.

**E6.** Capping first keeps the multiplier admissible and 1-Lipschitz, so each \(F_d(t)=(t-\kappa d)A_R(t)\) is convex on \((-1,1)\) by the same derivative test as `SOLVE_full.md:102–104`. Smoothing multiplies every \(t_s\) by \(1-\delta\), so conditional means stay interior. Apply conditional Jensen at positive \(\delta\), then send \(\delta\to 0\): E2 keeps the limiting \(|t_\pm|<1\), and \(A_R\) is continuous there. Then \(R\to\infty\). On the compact interval between those finite \(z_\pm\), \(b_+\) is bounded, so for large \(R\) the cap does not bind and the integral increases to the uncapped one. The constant-multiplier proof is the same with \(b\equiv C\). Positive hidden-state traffic into an endpoint forces that endpoint’s occupancy to be positive: otherwise the master equation has a positive inflow and zero outflow. Empty memory states (\(P_s=0\)) are the only states dropped.

**E7.** The ladder of `SOLVE_full.md:126–136` uses world rates only through the bounded weights \(W_s=P_s(\kappa d_s-t_s)\). Boundedness, not strict positivity, gives \(K_i=K+O(\eta)\). Interior conditional means are exactly E2’s \(|t_\pm|<1\), so the wells sit at finite \(z\) even when a match rate is 0. Author’s ladder, rerun here, at \(M=.3\):

| Case | \(n=256\) heat gap | balance |
|---|---:|---:|
| BAC(.05,.35), \(\kappa=-1\) | \(4.99\times 10^{-5}\) | \(2.9\times 10^{-13}\) |
| BSC(.2), \(\kappa=+1\) | \(1.52\times 10^{-8}\) | \(1.6\times 10^{-13}\) |

Same digits as `SOLVE_full.md:208`. No mismatch.

**E8.** \(|M|=1\) and \(|d_s t_s|\le 1\) force \(d_s t_s=1\) at every occupied state, so the bit is the action and \(W_s=P_s(\kappa d_s-t_s)=0\). The hidden bit is a function of the memory state and the world flux is zero, so the occupied class is a closed Markov chain. Its stationary entropy production is \(\ge 0\). A single constant-action state has no jumps, so the minimum is 0.

**E9.** At \(\kappa=1\) the mismatch rate is 2 and the match rate is 0. E2 says \(M\neq 1\) produces positive one-way flux. The convention `SOLVE_full.md:171`, \(E(f,0)=+\infty\) for \(f>0\), makes world heat and total EP infinite. Memory heat stays above the finite value \((*)\) because \(|t_\pm|<1\), so it cannot cancel the infinity. When \(M=\kappa\) there is no flux; the \(0\log 0\) terms are 0, so world heat is 0. The infimum over the empty set is \(+\infty\) by the usual convention (infeasible loss, or \(M\) outside the interval of U4).

## Commands rerun

`python3 -B TARGET/code/check.py` exited 0. Heats match `SOLVE_full.md:184–190` and `:208` to the printed digits, including BSC \(1.714907135\), BAC1 \(1.491717216\), BAC2 \(1.205797351\), binomial-output \(1.188029171\), \(\kappa=\pm 1\) ladder gaps \(4.99\times 10^{-5}\) and \(1.52\times 10^{-8}\), and away-1/toward-3 noiseless heat \(1.036064\), total EP \(0.464785\). No assert fired.

`python3 -B TARGET/code/cycles.py` exited 0. Minimum raw edge slack \(-1.360660\); potential-corrected \(+0.000389\); minimum heat minus \((*)\) \(+0.665958\); stationarity residual \(1.6\times 10^{-15}\). Local BAC ratios \(7.62257048\), \(7.58116935\), \(7.58075776\), \(7.58075364\) against \(C=7.58075361\). Same digits as `SOLVE_full.md:204`. This script tests the already-reviewed cycle bound (\(|\kappa|\le 0.95\), positive channels), not the zero-cell extension.

## Lean

`cd TARGET/lean_work_link && lake env lean` accepted `GTAO/Universal/Gap.lean`, `Transport.lean`, and `Certificates.lean` (exit 0).

None of the three files states the nonsingular \(d\), the garble limit, the uninformative interval, or the \(\delta\)-smoothing. `Transport.lean:9–26` `merge_rate_pairs` is a positive-rate log-sum inequality in the same family as Z10; it assumes strictly positive summands and does not reach zero cells or \(\alpha\downarrow 0\). `Certificates.lean:37–45` `cancel_potential` is the finite-state telescope used in the earlier graph proof, not the endpoint residual estimate. Treat the Lean as compiled side lemmas, not as a formalization of this step.

## Novelty

Searched the repo outside `TARGET/` for the nonsingular \(d\), the uninformative feasible interval, and the \(|\kappa|=1\) smoothing. No prior proof. Z2 repeats `SOLVE_full.md:135`. The interior-posterior half of E3 repeats `SOLVE_full.md:48`. The finite-extreme half of Z6 repeats `SOLVE_full.md:102`. The perspective decomposition in Z10 is classical; its use as the garble comparison is part of this step.

## Check log

- Review file opened with all claims PENDING.
- Algebra of \(d\), the discriminant, \((\log b)'\), the Dirichlet form, and the fair chain closed before numerics.
- `verify_step.py` and `limits.py` confirm the limits, the Hessian, the unnormalized Jensen gap, and 180 random chains.
- `check.py` and `cycles.py` reproduce the ledger with no mismatches.
- Lean files typecheck and do not prove the excerpt.
