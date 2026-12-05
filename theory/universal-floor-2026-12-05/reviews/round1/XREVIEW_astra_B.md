*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Scope B

Hostile referee report on `TARGET/SOLVE.md` (code in `TARGET/solve_code/`).
Repository material is reference only. Scope B only.

## Scope

Take the all-graph interpolation identity of SOLVE.md lines 34–48 as given (reviewed separately).

Check, step by step:

- **B1.** Posterior-dependent multiplier \(b(z)=[d+\sqrt{1+d^2}]^2\), \(d=\cosh((z+h_*)/2)/S\), \(S=\sinh(\Lambda/2)\): pointwise largest multiplier of the discriminant inequality \(|b-1|S/\cosh((z+h_*)/2)\le 2\sqrt{b}\); every multiplier between \(b_-=1/b\) and \(b_+\) satisfies it; replacing \(C\) by \(b(z(\theta))\) with \(V_x,G\) given by \(dV_x/dz=b(x-q)\), \(dG/dz=(b-1)(q-v)\) yields the same nonnegative quadratic pointwise along the interpolation.
- **B2.** Stationarity step: summed memory current against \(V\) becomes minus the world current against \(V\), giving \(s_M\ge -\sum_s W_s B(z_s)\), \(W_s=p_{0s}r_{0s}-p_{1s}r_{1s}\) (steering and cycles). Additive-constant remark \(\sum_s W_s=0\).
- **B3.** Symmetric case: \(-\sum W_s B(z_s)=\sum_s P_s F_\kappa(m_s)\), \(F_\kappa(m)=(m-\kappa)A(m)\); convexity of \(F_\kappa\) on all of \((-1,1)\) for every \(|\kappa|\le 1\) (lines 66–71; \(A''/A'\) formula and bound); Jensen to \(F_\kappa(1-2L)\) with no assumption that actions follow the posterior; monotonicity of \(F_\kappa\) for \(m\ge\max(0,\kappa)\) so \(L\le D\) may be replaced by \(L=D\). Exact regime \(M_D=1-2D>\max(0,\kappa)\). Compare with the known limit that \(\Phi_\kappa(D)\) is the \(\ell_X\) floor only for \(D\le e_*(\kappa)=\arg\min g(D)=(1-2D-\kappa)\ln((1-D)/D)\).
- **B4.** \(F_0(1-2D)=\Psi_{\mathrm{cont}}\) (lines 75–86): closed form for \(\varepsilon^2 A(m)\) and equality with the minimised corridor bracket. Numerically \(\Psi_{\mathrm{cont}}(e=0.2,D=0.35)=1.71490713525\).
- **B5.** Lines 88–96: total-EP monotonicity; concentration on two posterior values; non-attainment by any single finite design.
- **B6.** Asymmetric case (lines 98–123): convexity of \(F_d\) via \(|(\log\beta)'|\le 1\); conditional Jensen; means \(t_\pm\); inequality \((*)\); joint convexity in \((P,M)\); \(N'(\kappa)>0\) argument that steering scales exactly only for symmetric extremes.
- **B7.** Attainability (lines 125–145): explicit finite ladder; preserves loss exactly \(D\) and stationarity exactly; heat converges to the value in \((*)\). Rerun `python3 -B solve_code/check.py` and `cycles.py` from `./TARGET` and compare with SOLVE.md section 5.
- **B8.** Exact finite-size program (lines 163–172): stated correctly; flag anything claimed there that is unproved.
- **B9.** Direct test: \(\ge 300\) random and \(\ge 30\) optimised finite designs (any graph, including cycles, steering, BSC/BAC/3-output). Solve the stationary generator; report \(\min(s_M+\sum_s W_s B(z_s))\) for both branches, and \(\min(s_M-F_\kappa(1-2L))\) for symmetric channels.

## Rating

The scope-B argument is correct. The posterior-dependent multiplier, the world-current lower bound, symmetric and asymmetric Jensen reductions, the corridor identification \(\Psi_{\rm cont}(0.2,0.35)=1.71490713525\), non-attainment, the ladder, and the finite traffic program all check. Direct stationary solves (358 random designs, 34 optimised designs, both branches) never drive \(s_M+\sum W_s B(z_s)\) or, on symmetric channels, \(s_M-F_\kappa(1-2L)\) negative beyond roundoff.

One explanatory sentence is overclaimed: SOLVE.md line 172 says the full-observation floor fails “precisely” because one drops the memory-EP term. The observation constraint also shrinks the set of balanceable distributions. That sentence is not used by the theorems in lines 1–16.

`check.py` and `cycles.py` reproduce section 5 with no mismatch. Exit codes 0.

## Per-claim ratings

| ID | Claim (SOLVE.md) | Rating |
|----|------------------|--------|
| B1a | \(b(z)=[d+\sqrt{1+d^2}]^2\) is the pointwise largest multiplier of \(\|b-1\|S/\cosh((z+h_*)/2)\le 2\sqrt{b}\) | CORRECT |
| B1b | Every multiplier in \([b_-,b_+]\) with \(b_-=1/b\) satisfies the discriminant inequality | CORRECT |
| B1c | Replacing \(C\) by \(b(z(\theta))\) with the stated \(V_x,G\) keeps the quadratic nonnegative pointwise | CORRECT |
| B2a | Stationarity converts \(\sum\) memory current against \(V\) into \(-\) world current against \(V\) (steering, cycles) | CORRECT |
| B2b | \(s_M\ge -\sum_s W_s B(z_s)\), \(W_s=p_{0s}r_{0s}-p_{1s}r_{1s}\) | CORRECT |
| B2c | Additive-constant remark: \(\sum_s W_s=0\) | CORRECT |
| B3a | \(-\sum W_s B=\sum_s P_s F_\kappa(m_s)\), \(F_\kappa(m)=(m-\kappa)A(m)\) | CORRECT |
| B3b | \(A''/A'\) formula and the bound used for convexity | CORRECT |
| B3c | \(F_\kappa\) convex on all of \((-1,1)\) for every \(\|\kappa\|\le 1\) | CORRECT |
| B3d | Jensen to \(F_\kappa(1-2L)\) with no posterior-following assumption | CORRECT |
| B3e | Monotonicity for \(m\ge\max(0,\kappa)\); \(L\le D\) replaced by \(L=D\); regime \(M_D>\max(0,\kappa)\) | CORRECT |
| B3f | Comparison with \(\Phi_\kappa(D)\) as \(\ell_X\) floor only for \(D\le e_*(\kappa)\) | CORRECT |
| B4a | Closed form \(\varepsilon^2 A(m)\) equals the minimised corridor bracket | CORRECT |
| B4b | \(F_0(1-2D)=\Psi_{\mathrm{cont}}\) | CORRECT |
| B4c | \(\Psi_{\mathrm{cont}}(0.2,0.35)=1.71490713525\) | CORRECT |
| B5a | Total-EP monotonicity (lines 88–96) | CORRECT |
| B5b | Concentration on two posterior values | CORRECT |
| B5c | Non-attainment by any single finite design | CORRECT |
| B6a | Convexity of \(F_d\) via \(\|(\log\beta)'\|\le 1\) | CORRECT |
| B6b | Conditional Jensen and means \(t_\pm\) | CORRECT |
| B6c | Inequality \((*)\) | CORRECT |
| B6d | Joint convexity in \((P,M)\) | CORRECT |
| B6e | \(N'(\kappa)>0\); steering scales exactly only for symmetric extremes | CORRECT |
| B7a | Explicit finite ladder preserves loss \(D\) and stationarity | CORRECT |
| B7b | Ladder heat converges to the value in \((*)\) | CORRECT |
| B7c | `check.py` / `cycles.py` match SOLVE.md section 5 | CORRECT |
| B8a | Finite-size program (lines 163–172) is stated correctly | CORRECT |
| B8b | Nothing in lines 163–172 is claimed beyond what is proved | OVERCLAIMED |
| B9a | Direct test: \(\min(s_M+\sum W_s B(z_s))\ge 0\) on both branches | CORRECT |
| B9b | Direct test: \(\min(s_M-F_\kappa(1-2L))\ge 0\) on symmetric channels | CORRECT |

## Step-by-step audit

### B1. Posterior-dependent multiplier (SOLVE.md 54–64)

Restated. Lines 54–56 define \(b(z)=[d+\sqrt{1+d^2}]^2\), \(d=\cosh((z+h_*)/2)/S\), \(S=\sinh(\Lambda/2)\), and assert \(2\sqrt{b}/(b-1)=S/\cosh((z+h_*)/2)\). Lines 63–64: \(b_-=1/b\) and every multiplier between them obeys \(|b-1|S/\cosh((z+h_*)/2)\le 2\sqrt{b}\). Lines 58–60: state functions \(dV_x/dz=b(x-q)\), \(dG/dz=(b-1)(q-v)\) reproduce the nonnegative quadratic of line 46 with \(C\) replaced by the local \(b(z(\theta))\).

Check.
- Let \(x=\sqrt{b}>0\). The discriminant inequality is \(|x-1/x|\le 2d\). The function \(x-1/x\) is strictly increasing on \((0,\infty)\), so the solution set is the closed interval between the roots of \(x-1/x=\pm 2d\). The larger root is \(x=d+\sqrt{d^2+1}\), hence the largest multiplier is \(b_+=[d+\sqrt{1+d^2}]^2\). The smaller root is \(1/x\), hence \(b_-=1/b_+\). Any value strictly outside fails the inequality. (`b1_multiplier.py`: \(2\sqrt{b}/(b-1)-1/d=0\) and both endpoint identities \(0\).)
- \(b_+=\exp(2\operatorname{arsinh} d)\) to 50 digits (`asinh` residuals \(\sim 10^{-50}\)); sympy’s `asinh` rewriter does not cancel the symbol, the exponential definition does.
- Logistic identity, proved by rewriting in exponentials (`logistic` difference `0`): \(|v-u|/\sqrt{u(1-u)}=2\sqrt{v(1-v)}\,|\sinh((h_y-h_*)/2)|\). And \(2\sqrt{v(1-v)}=1/\cosh((z+h_*)/2)\) (`sech rewrite` `0`). Therefore the worst reading at fixed \(z\) is an extreme one and the max ratio is exactly \(S/\cosh((z+h_*)/2)\). High-precision scan: worst absolute error \(<10^{-49}\).
- Quadratic \(j^2/T+(b-1)(v-u)jz'+b\,T u(1-u)(z')^2\) has discriminant \((z')^2[(b-1)^2(v-u)^2-4bu(1-u)]\). Nonnegative for all real \((j,z')\) iff the stated inequality. Milder readings have a smaller ratio, so a multiplier legal for the extremes is legal for every reading.
- Integrand reduction is an identity: heat integrand minus \(b(J_1-jq)z'\) minus \(j(b-1)(q-v)z'\) equals that quadratic (`integrand - target = 0`). And \(\sum_x J_x\partial_z V_x=b(J_1-jq)\), \(\partial_z(V_1-V_0)=b\) (both `0`). Chain rule in \(\theta\) does not need \(z(\theta)\) monotone. Same algebra for every measurable selection between \(b_-\) and \(b_+\).

Rating: B1a CORRECT, B1b CORRECT, B1c CORRECT.

### B2. Stationarity and the world current (SOLVE.md 59–62)

Restated. Summing the edge inequality and using stationarity replaces \(\sum J\,\Delta V\) by \(-\sum_s W_s B(z_s)\), with \(B=\int_0^z b\) and \(W_s=p_{0s}r_{0s}-p_{1s}r_{1s}\), and \(\sum_s W_s=0\).

Check. Lines 34–48 (given) already give zero divergence of the marginal memory current, so \(\sum_e j_e\Delta G=0\) for any state function of \(z\), on trees and on cycles, with or without steering. The hidden-resolved potential is different: \(V_x\) depends on the hidden label. Joint balance at each \((x,s)\) says net memory current plus net world current is zero. Weighting by \(V_x(z_s)\) and summing,
\[
\sum_{\text{memory edges}}\sum_x J_x\Delta V_x+\sum_s W_s(V_1-V_0)=0.
\]
The world piece is \(W_s B(z_s)\) because the \(0\to 1\) flux is \(p_{0s}r_{0s}\) and the \(1\to 0\) flux is \(p_{1s}r_{1s}\). Memory jumps do not change \(x\), so cycles in the memory graph do not affect the identity. Steering only makes \(r_{xs}\) depend on \(a(s)\). Therefore \(s_M=\sum H_e\ge -\sum_s W_s B(z_s)\). Global balance of \(P(X=1)\) is \(\sum_s W_s=0\), so an additive constant in \(B\) drops out. (Numerical stress test is B9; a sign error would show up there as a negative slack.)

Rating: B2a CORRECT, B2b CORRECT, B2c CORRECT.

### B3. Symmetric Jensen (SOLVE.md 65–74, and the regime in line 3)

Restated. For \(h_*=0\), \(m_s=(2a(s)-1)(2q_s-1)\), \(A(m)=B(2\operatorname{artanh} m)\), and \(-\sum W_s B(z_s)=\sum P_s F_\kappa(m_s)\) with \(F_\kappa(m)=(m-\kappa)A(m)\). Lines 68–70: for \(m\ge 0\),
\[
0\le A''/A'=\frac{2m}{1-m^2}\Big(1+\frac{1}{\sqrt{1+S^2(1-m^2)}}\Big)\le\frac{2}{1-m},
\]
hence \(F''\ge 0\), and reflection covers \(m<0\). Jensen gives \(s_M\ge F_\kappa(1-2L)\) with no posterior-following assumption. Monotonicity on \(m\ge\max(0,\kappa)\) lets \(L\le D\) become \(L=D\) when \(M_D>\max(0,\kappa)\).

Check.
- Steering rates: toward the action at \(1+\kappa\), away at \(1-\kappa\). Then \(W_s=P_s(\kappa d_s-t_s)\). With \(B\) odd (because \(b\) is even at \(h_*=0\)) one gets \(-W_s B(z_s)=P_s(m_s-\kappa)A(m_s)\) on both actions. Identity, not an inequality.
- \((\log b_+)'(z)=m/\sqrt{1+S^2(1-m^2)}\) for \(m=\tanh(z/2)\) of either sign, so \(A''/A'=2(m+(\log b)')/(1-m^2)\) equals the displayed formula (`A''/A' - claimed = 0`). The minus branch replaces the inner sign by a minus (`0` as well) and stays nonnegative for \(m\ge 0\).
- The upper bound is \([m/(1+m)](1+1/\sqrt{\cdot})\le 1\), i.e. \(m^2\le 1\), strict on \((-1,1)\). So \(0\le A''/A'<2/(1-m)\). Then \(m-\kappa\ge m-1\), and \((m-1)\cdot 2/(1-m)=-2\), so \(F''/A'\ge 0\). Grid on both branches, \(|\kappa|\le 1\), \(S\in\{10^{-3},0.2,1,8\}\), \(m=\pm i/200\): minimum of \(F''/A'\) is \(0.005>0\) (the mesh does not reach the endpoint). Same bound with \(|(\log b_-) '|\) gives convexity of the reciprocal branch, so \(\max\{(m-\kappa)A_+,(m-\kappa)A_-\}\) is a lower bound.
- Reflection: \(F_{-\kappa}(-m)=F_\kappa(m)\) and the chain rule gives \(F_\kappa''(-m')=F_{-\kappa}''(m')\). Full-interval convexity follows. Jensen uses only \(\sum P_s=1\) and \(E[m_s]=E[(2a-1)(2X-1)]=1-2L\). Actions may oppose the posterior.
- On \(m\ge\max(0,\kappa)\), \(A(m)\ge 0\) and \(m\ge\kappa\), so \(F'=A+(m-\kappa)A'\ge 0\). Hence if \(M_D>\max(0,\kappa)\), every feasible design has \(M\ge M_D\) and \(s_M\ge F(M)\ge F(M_D)\). This cutoff is sufficient, not the first point where \(F'\) changes sign. For the BSC at \(\kappa=0.5\), \(F'(0.2)<0<F'(0.35)\) while \(\max(0,\kappa)=0.5\); at \(\kappa=-0.5\), \(F'\) is already positive at \(m=-0.1<0\). The constrained infimum of \(F\) is still \(F(M_D)\) on the larger set \(M_D\ge m_*(\kappa)\). Line 71 does not claim the cutoff is sharp, and line 3 states the theorem inside the proved regime. Samples of \(F'\) are in the ledger note below.
- Comparison, computed in `b3_b4_grid.py`. \(g(D)=(1-2D-\kappa)\ln((1-D)/D)\) has strictly increasing derivative and a unique minimizer \(e_*(\kappa)\). \(g\) decreases on \((0,e_*]\) and increases after, and equal-confidence designs approach \(l_X=g(L)\). Therefore \(g(D)\) is a lower bound for every design with \(L\le D\) if and only if \(D\le e_*(\kappa)\). Values: \(\kappa=0\Rightarrow e_*=1/2\); \(\kappa=0.5\Rightarrow e_*\approx 0.37218>(1-\kappa)/2=0.25\); \(\kappa=-0.5\Rightarrow e_*\approx 0.62782>1/2\); \(\kappa=0.9\Rightarrow e_*\approx 0.25410>0.05\). Mission fact 2 only quotes the smaller interval \(D<(1-\kappa)/2\). SOLVE’s \(F\)-regime \(D<(1-\max(0,\kappa))/2\) sits inside \(D\le e_*\) and is the regime in which the heavier weight \(A\) was proved increasing. Line 3 keeps \(\Phi_\kappa(L)\) at the design’s own loss, which convexity justifies for every \(L\in(0,1)\).

Rating: B3a–B3f CORRECT.

### B4. Corridor identification (SOLVE.md 75–86)

Restated. \(\varepsilon^2 A(m)\) equals the displayed closed form, the corridor bracket in \(v\) is minimized at \(v_*=\operatorname{arsinh}(m\sqrt{\rho}/\sqrt{1-m^2})\), and the minimum equals \(\varepsilon^2 A(m)\), so \(\Psi_{\rm cont}=m A(m)\). In particular \(\Psi_{\rm cont}(0.2,0.35)=1.71490713525\).

Check. \(b=1+2\cosh^2(z/2)/S^2+2\cosh(z/2)\sqrt{S^2+\cosh^2(z/2)}/S^2\) is the square \([d+\sqrt{1+d^2}]^2\). Bracket derivative \(2-2\rho m^2\mathrm{csch}^2 v/(1-m^2)\) has one zero at the stated \(v_*\), and substituting \(\coth v_*\) reproduces the closed form’s rational term exactly. High precision (`dps=25`): worst \(|\varepsilon^2 A_{\mathrm{closed}}-\int b|\) over 16 pairs \((e,m)\) is \(1.2\times 10^{-24}\). At \(e=0.2\), \(D=0.35\), \(\Psi_{\rm cont}=1.71490713525474\), which agrees with \(1.71490713525\) to every printed digit (next digit 4). Bracket minus integral \(5\times 10^{-26}\), bracket derivative \(0\). Also \(\varepsilon^2 C=(1+2\sqrt{e(1-e)})^2=3.24\) and \(C=9=\coth^2(\Lambda/4)\). Since \(b(z)\ge b(0)=C\), one has \(A(M)\ge C\cdot 2\operatorname{artanh} M\), so the constant-multiplier floor is strictly weaker for \(M>0\).

Rating: B4a–B4c CORRECT.

### B5. Total EP, concentration, non-attainment (SOLVE.md 88–97)

Restated. For \(M\ge\max(0,\kappa)\) and \(|\kappa|<1\), the derivative of \((M-\kappa)[A(M)-2\operatorname{artanh}\kappa]\) is nonnegative. Minimizing sequences concentrate on two posterior values. No finite-rate design attains the positive symmetric value.

Check.
- \(b\ge 1\), so \(A(M)\ge 2\operatorname{artanh} M\). In the stated regime \(M\ge\kappa\), hence \(A(M)\ge 2\operatorname{artanh}\kappa\), and \((M-\kappa)A'\ge 0\). The derivative is a sum of nonnegative terms. If the rest loss \((1-\kappa)/2\) is feasible, constant action has total EP \(0\), and total EP is a sum of relative-entropy perspectives, so the minimum is \(0\).
- Strict convexity for \(|\kappa|<1\): the bound \(A''/A'<2/(1-m)\) is strict, so \(F''>0\). The excess \(\varphi(m)=F(m)-F(M)-F'(M)(m-M)\) satisfies \(\varphi(m)\ge\varphi(M+\delta)\) for \(m\ge M+\delta\) by increasing difference quotients (the writeup says “by convexity on each side”; this is the missing one-line estimate, and it closes). Thus \(E\varphi\to 0\) forces \(m_s\to M\) in probability and, by \(|m_s|<1\), in mean absolute deviation. \(E[d_s(m_s-\kappa)]=0\) and \(M\neq\kappa\) force \(E[d]\to 0\), i.e. \(P\to 1/2\). Two posterior values \(t=\pm M\), not two physical states. The text says exactly that.
- Equality in Jensen forces \(t_s=d_s M\) on the occupied support, so a nonzero cut current crosses distinct log-odds. On that edge the \(b_+\) quadratic vanishes only if \(J_1/j=u\pm\sqrt{u(1-u)/b_+(z)}\). Sympy: the perfect-square ratio equals those two functions (`b5_b6_b7.py`, difference is exactly \(\pm 2\sqrt{u(1-u)/b}\), i.e. the sign in the checker was the only mismatch). Both tend to \(0\) at \(-\infty\) and \(1\) at \(+\infty\) (50-digit limits) and are real analytic, and a numerical span on \([-3,3]\) is \(>0.75\). An analytic nonconstant function is not constant on any interval. Resolved currents are constant, \(z(\theta)\) is a ratio of linear functions, so equality is impossible for finite distinct extremes. Finite-rate zero-mass relays cannot carry current.

Rating: B5a–B5c CORRECT.

### B6. Asymmetric reduction (SOLVE.md 98–123)

Restated. \(|(\log\beta)'|\le 1\) implies the bound on \(A''/A'\) and convexity of each \(F_d\). Conditional Jensen leaves \(t_\pm\). Stationarity and loss give the displayed means and \((*)\). The right-hand side is jointly convex in \((P,M)\). For asymmetric extremes \(N'(\kappa)>0\).

Check.
- \((\log b_+)'=\sinh\psi/\sqrt{S^2+\cosh^2\psi}\), \(\psi=(z+h_*)/2\), and its square is \(\tanh^2\psi\) minus \((\cosh\Lambda-1)\sinh^2\psi/\cosh^2\psi\ge 0\) in the gap. So \(|(\log\beta)'|\le|\tanh\psi|<1\). Sampled maximum \(0.999995<1\). The endpoint substitutions \(L=\pm 1\) reproduce \(\pm 2/(1\mp t)\) exactly (`at L=1: 0`, `at L=-1: 0`). The worst-case product \((t-\kappa d)(A''/A')\) is at least \(-2\), so \(F_d''\ge 0\). Sampled asymmetric \(F''/A'\) stays positive.
- Adding and subtracting \(E[t]=\kappa E[d]\) and \(E[dt]=M\) produces the displayed \(t_\pm\). Then \(P(t_+-\kappa)=(M-\kappa)/2\) and \((1-P)(t_-+\kappa)=-(M-\kappa)/2\), which is \((*)\). For \(M=\kappa\) the bound is \(0\).
- \(P t_+=\kappa P+(M-\kappa)/2\) and \((1-P)t_-=-\kappa(1-P)-(M-\kappa)/2\) are affine. Each term is a perspective of a convex function of an affine argument. The maximum of the two branches is convex, and \(|t_\pm|<1\) is a convex constraint. This is for unbounded size.
- In the positive-correction regime \(t_+-t_-\ge 2M>0\), so the maximizing branch is \(b_+\). The objective diverges at \(t_+\to 1\) and \(t_-\to-1\). Envelope differentiation gives
  \(N'=T(2P-1)^2/4\) with \(T=A'(t_+)/P^2=A'(t_-)/(1-P)^2\). A BAC(\(.1,.3\)) check at \(M=0.3\), \(\kappa=-0.2\): the two expressions for \(T\) agree to \(3\times 10^{-11}\), and the analytic \(N'\) agrees with a finite difference to \(6\times 10^{-11}\). At \(P=1/2\) the stationarity condition is \(b(z_M)=b(-z_M)\), i.e. \(h_*=0\). Numerically \(b(0.3)\neq b(-0.3)\) for that BAC (\(9.30\) vs \(7.64\)) and they match when \(h_*=0\). Thus \(P\neq 1/2\) and \(N'>0\) for asymmetric finite extremes. Naive transfer keeps \(N\) constant, so it overestimates optimal heat for \(\kappa<0\) and underestimates it for \(0<\kappa<M\).
- The sentence that the second \(P\)-derivative “is the mass times \(F''(t_d)(\partial_P t_d)^2\)” matches a centered second difference of \(Q\) to relative error \(8\times 10^{-8}\) at that minimizer (difference \(4\times 10^{-6}\) on a value \(47.6\)). Strict convexity of the perspective also gives \(Q''>0\) without that expansion. Unique smooth minimizer follows.

Rating: B6a–B6e CORRECT.

### B7. Ladder and section 5 (SOLVE.md 125–145, ledger 180–209)

Restated. For \(M\neq\kappa\) and \(z_+\neq z_-\), wells of masses \(P\) and \(1-P-\eta\) with \(\eta=n^{-2}\), interior mass \(\eta\), and conditional means exactly \(t_\pm\), preserve loss and world balance. Edge traffics on the two extreme readings, scaled by \(K_i/k\), are stationary, and the heat tends to the integral in \((*)\).

Check.
- The local expansion was derived from \(k=\sum(f u(z)-g u(z+\delta))\) and from heat \(=\sum j\log(f/g)+\sum j\Delta\log w_y(q)\) after \(\sum j=0\) cancels the state-mass log. At a BAC edge with \(\delta=10^{-3}\), \((h/k)/\delta-\beta=O(\delta)\) (`b5_b6_b7.py`). Both signs give \(h/k\to\delta\beta\) symbolically (`h/k factor - beta = 0`), and the leading \(k\) has the sign of \(\beta-1\).
- Independent ladders (`b7_b9_direct.py`), stationary distribution recomputed from the generator: BSC \(n=48,96\) gaps \(7.2\times 10^{-4}\), \(1.8\times 10^{-4}\) over target \(1.71490714\); \(|\Delta M|\le 3\times 10^{-14}\); balance \(\le 10^{-13}\); \(\sum W=0\) to \(10^{-14}\). BAC and steered BAC gaps \(\sim 5\times 10^{-4}\). Harvest \(n=48\) sits on the minus branch (slack \(7.7\times 10^{-8}\)) with heat \(-0.01341418\) against target \(-0.01341439\). Edge-accounted heat and stationary heat agree.
- `python3 -B solve_code/check.py` (exit 0) matches the table and the narrative in section 5 digit-for-digit, including heats \(1.714907135\), \(1.491717216\), \(1.205797351\), \(1.188029171\), \(3.967436353\), \(-0.013414388\); ladder gaps \(2.52\times 10^{-5}\), \(4.91\times 10^{-5}\), \(7.27\times 10^{-9}\); irreversible gaps \(4.99\times 10^{-5}\) and \(1.52\times 10^{-8}\); KL-matched heat \(2.131667\); away-1/toward-3 \(1.036064\) and \(0.464785\). The phrase “stationarity residual below \(2\times 10^{-13}\)” refers to the BSC, steered BAC, and harvest ladders (largest of those is \(1.2\times 10^{-13}\)).
- `python3 -B solve_code/cycles.py` (exit 0) prints raw edge slack \(-1.360660\), potential-corrected \(+0.000389\), heat minus \((*)\) \(+0.665958\), residual \(1.6\times 10^{-15}\), and BAC ratios \(7.62257048,\ldots,7.58075364\) against \(C=7.58075361\). Same figures as lines 204–205.

Rating: B7a–B7c CORRECT.

### B8. Finite-size program (SOLVE.md 163–172)

Restated. Equal memory rates across the hidden bit, balance of memory flux plus world flux, heat \(\sum F\log(k_{st}/k_{ts})\), and the equivalent objective \(\sum\mathcal E(p_0 r_0,p_1 r_1)+\sum\mathcal E(F,F^{\mathrm{rev}})\).

Check. World rate \(1-\kappa\) on the matching bit and \(1+\kappa\) on the mismatch is the mission’s steering rule. Summing \(\mathcal E\) over ordered hidden-resolved traffics reproduces the heat once \(\log(F_{st}/F_{ts})\) is split into a rate ratio and an occupancy ratio: the channel weight \(w_{xy}\) cancels, and occupancy logs cancel because every node’s inflow equals its outflow. A 3-state numerical check gives \(|\mathcal E_{\mathrm{total}}-(s_M+\text{world EP})|=8\times 10^{-17}\). Nonnegativity of total EP is \(\mathcal E\ge 0\). For fixed \(p\) the equal-rate constraints are linear in \(F\) and \(\mathcal E\) is convex, so the inner flow problem is convex. The design/feasible-point bijection is the standard transcription and is complete for positive occupancies; zeros are sent to the \(\mathcal E(f,0)=\infty\) convention. Both infima are therefore exact, and the text correctly says they need not be attained at finite rates.

The last sentence of line 172 is not exact. Dropping the memory-EP term on the observation-constrained set is one gap. The full-observation floor also minimises world EP over a larger set of distributions (rates may depend on \(X\) directly). “Precisely” overstates what was shown.

Rating: B8a CORRECT. B8b OVERCLAIMED (line 172 only).

### B9. Direct stationary test

`xreview_code/b7_b9_direct.py`. Channels: BSC(\(0.2\)), BAC(\(0.1,0.3\)), BAC(\(0.05,0.35\)), three-output binomial, plus random positive rows. Graphs: paths, cycles, and chords. Steering in \((-0.85,0.85)\). Stationary distribution from the \(2n\times 2n\) generator. \(B_\pm(z)=\int_0^z b_\pm\) by a trapezoid table on \([-16,16]\).

- Rest state: heat \(0\), \(\sum W=0\), \(M=\kappa\).
- Random: 358 accepted designs (163 symmetric). \(\min(s_M+\sum W B_+)=9.0\times 10^{-3}\), \(\min(s_M+\sum W B_-)=1.1\times 10^{-4}\), \(\min(s_M-F_\kappa(1-2L))=1.3\times 10^{-2}\). \(\max|\sum W|=5\times 10^{-16}\). Symmetric identity \(-\sum WB_+=\sum P_s F_\kappa(m_s)\) holds to \(6\times 10^{-15}\).
- Optimised: 34 L-BFGS-B runs on log-rates (n = 2 or 3, cycles included), objectives slack\(_+\), slack\(_-\), and \(s_M-F\). Minima \(2.6\times 10^{-12}\), \(5.6\times 10^{-12}\), \(1.8\times 10^{-14}\). These are degeneracies at zero cost (\(M\) near \(0\) or near \(\kappa\)), not sign violations.

Rating: B9a CORRECT, B9b CORRECT.

### Statements in lines 1–16

The BSC infimum \(1.714907135\ldots\), the factor \((1-\kappa/M_D)\Psi_{\rm cont}\) for symmetric extremes when \(M_D>\max(0,\kappa)\), the boxed \(H_*(M)\), and the cycle-valid bound \(\coth^2(\Lambda/4)\,l_X\) are what B1–B7 prove. The constant equals \(\coth^2(\Lambda/4)\) (exponential rewrite gives \(0\)). It is strictly weaker than \(F_\kappa\) for \(M>0\) because \(b(z)\ge b(0)\) and the inequality is strict off \(z=-h_*\). “Size-free, not a two-state optimum” matches non-attainment. No statement in lines 1–16 fails.

## Objections

1. SOLVE.md line 172: “This is precisely where the full-observation floor ceases to be exact.” The memory-EP term is omitted by that reduced objective, and on the designs tested it is positive, but the full-observation feasible set is also larger. The finite program and the size-free theorems do not depend on this sentence.

## Ledger of scripts and outputs

- `xreview_code/b1_multiplier.py`: endpoint identities and integrand reduction are symbolic `0`. Discriminant printed. Both branches give heat/current ratio \(\beta\) (`h/k factor - beta = 0`). Leading \(k\) has the sign of \(\beta-1\).
- Follow-up exact rewrites: logistic difference `0`, sech difference `0`, \((1+\cosh x)/\sinh x=\coth(x/2)\) after `rewrite(exp)` gives `0`, \(\sqrt{1+1/S^2}-\cosh/S=0\). Hence \(b_+(-h_*)=\coth^2(\Lambda/4)\).
- 50-digit spot check of `asinh`, logistic ratio, \((u_H-u_L)/(s_H+s_L)=S/\cosh\), and coth identity: all residuals \(<10^{-48}\).
- `xreview_code/b3_b4_convex_psi.py`, `b3_b4_grid.py`: \(A''/A'\) identities `0`; \(F''/A'\) grid minimum \(0.005\); \(|(\log b)'|\) sample max \(0.999995\); \(e_*(\kappa)\) as quoted above; \(\Psi_{\rm cont}=1.71490713525474\); closed-form error \(1.2\times 10^{-24}\).
- \(F'\) sign samples (BSC \(e=0.2\)): \(\kappa=0.5\) has \(F'(0.2)<0<F'(0.35)\); \(\kappa=-0.5\) has \(F'(-0.3)<0<F'(-0.1)\).
- `xreview_code/b5_b6_b7.py`: candidate limits \(0\) and \(1\); BAC \(N'\) finite-difference error \(6\times 10^{-11}\); edge at \(\delta=10^{-3}\), \((h/k)/\delta-\beta=1.3\times 10^{-3}=O(\delta)\).
- `xreview_code/check.out`: `python3 -B solve_code/check.py` exit 0. Table and ladder gaps match SOLVE.md §5 (see B7).
- `xreview_code/cycles.out`: `python3 -B solve_code/cycles.py` exit 0. Raw slack \(-1.360660\), corrected \(+0.000389\), heat minus \((*)\) \(+0.665958\), residual \(1.6\times 10^{-15}\), \(C=7.58075361\).
- `xreview_code/b7_b9_direct.py`: 358 random and 34 optimised designs; minima quoted in B9. Independent ladders quoted in B7. Rest state heat \(0\), \(\sum W=0\).
- One-design EP split: \(|\sum\mathcal E-(s_M+\mathrm{world\ EP})|=8\times 10^{-17}\).

