*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Scope A

Hostile referee audit of the all-graph bound \(s_M \ge \coth^2(\Lambda/4)\, l_X\).

## Scope

SOLVE.md lines 34–50, and the constant-multiplier part of line 73 (\(s_M \ge l_X\), \(s_M \ge C l_X\) even when \(l_X < 0\)). Claims A1–A9 only. The rest of SOLVE.md is ignored except for definitions.

## Rating

**The scoped bound stands.** On any finite memory graph (cycles included), with steering and with several readings per edge,
\[
s_M\ge \coth^2(\Lambda/4)\, l_X,
\]
and separately \(s_M\ge l_X\), for either sign of \(l_X\), whenever occupancies are positive and active edges are reversible (SOLVE.md lines 36–48 and the constant-multiplier sentence of line 73). Steps A1–A5 are identities; A6 is the divergence cancellation; A8 shows the constant is sharp; the stationary search in A9 produced no negative slack. No scoped step is wrong, overclaimed, or left with an open gap inside its stated hypothesis. \(|\kappa|=1\) can put a hidden mass at 0 and is outside that hypothesis.

## Per-claim ratings

| ID | Claim (SOLVE.md) | Rating |
|----|------------------|--------|
| A1 | Interpolation \(M_x(\theta)=(1-\theta)a p_{xs}+\theta b p_{xt}\); constancy of \(j=-T'\) and \(J_1=-(Tu)'=ju-Tu(1-u)z'\); endpoint \(z\) are state log-odds. Lines 34–38. | CORRECT |
| A2 | \(I_y=\int(J_1-jq)z'\,d\theta\) equals the reading-\(y\) edge contribution to information flow \(l_X\) (repository sign). Lines 38–40. | CORRECT |
| A3 | Heat identity \(H_y+j\log(P_s/P_t)=j\log(U(0)/U(1))=\int[j^2/T+j(u-q)z']\,d\theta\), with \(H_y=j\log(a/b)\). Lines 40–42. | CORRECT |
| A4 | Cycle potential \(G\), \(dG/dz=(C-1)(q-v)\), \(v=\sigma(z+h_*)\): subtracting \(C I_y+j[G(z_t)-G(z_s)]\) leaves \(j^2/T+(C-1)(v-u)jz'+CTu(1-u)z'^2\). Lines 42–46. | CORRECT |
| A5 | Discriminant: \(\lvert v-u\rvert/\sqrt{u(1-u)}=2\sqrt{v(1-v)}\lvert\sinh((h_y-h_*)/2)\rvert\le\sinh(\Lambda/2)=2\sqrt{C}/(C-1)\) with \(C=\coth^2(\Lambda/4)\); integrand \(\ge 0\) for every \(y\). Lines 46–48. | CORRECT |
| A6 | Zero-divergence: stationary memory-graph marginal current has zero divergence (world jumps do not move memory), so the potential term sums to zero without detailed balance — cycles, steering, \(y\)-resolved edges. Lines 48–49. | CORRECT |
| A7 | Positivity / boundary conventions (positive occupancies; inactive edges) and \(l_X<0\) cases. Line 48 and line 73 constant-multiplier part. | CORRECT |
| A8 | Sharpness of the local constant: one-edge construction \(H_e/I_e\to\coth^2(\Lambda/4)\). Line 50. | CORRECT |
| A9 | Direct test: \(\ge 300\) random and \(\ge 30\) optimised finite designs; min of \(s_M-\coth^2(\Lambda/4)\,l_X\). Line 49–50 / numerical claim. | CORRECT |

Status: complete

## Step-by-step audit

### A1 — CORRECT (SOLVE.md lines 36–37)

Restatement: \(M_x(\theta)=(1-\theta)a p_{xs}+\theta b p_{xt}\); \(T=\sum_x w_{xy}M_x\), \(U=\sum_x M_x\), \(z=\log(M_1/M_0)\), \(q=\sigma(z)\), \(u=\sigma(z+h_y)\), \(h_y=\log(w_{1y}/w_{0y})\); \(j=-T'\) and \(J_1=-(Tu)'\) are constant and \(J_1=ju-Tu(1-u)z'\); \(Tu=w_{1y}M_1\); endpoint \(z\) equal state log-odds \(\log(p_{1s}/p_{0s})\), \(\log(p_{1t}/p_{0t})\).

Evidence (`xreview_code/a1_interpolation.py`): sympy simplifies \(J_1-(ju-Tu(1-u)z')\) to 0, \(Tu-w_{1y}M_1\) to 0; \(j=w_0(ap_{0s}-bp_{0t})+w_1(ap_{1s}-bp_{1t})\) and \(J_1=w_1(ap_{1s}-bp_{1t})\) have no \(\theta\); \(z(0)=\log(p_{1s}/p_{0s})\), \(z(1)=\log(p_{1t}/p_{0t})\).

### A2 — CORRECT (SOLVE.md lines 39–40)

Restatement: \(I_y=\int_0^1(J_1-jq)z'\,d\theta\) is the reading-\(y\) piece of the edge contribution to \(l_X=\sum_{s\neq s'}\sum_x p(x,s)\bar K_x(s,s')\log(\pi(x|s')/\pi(x|s))\).

Evidence (`xreview_code/a2_information.py`): both directions of one reading collapse to \(J_{0,y}\log(\pi(0|t)/\pi(0|s))+J_{1,y}\log(\pi(1|t)/\pi(1|s))\). Sympy gives that closed form minus the endpoint evaluation of the integral identically 0. mpmath quad (dps 50) on three rate/occupancy points, including a non-monotone odds path, matches to \(\le 10^{-51}\). Sign matches MISSION.md fact 7 and the \(l_X\) definition (line 5).

### A3 — CORRECT (SOLVE.md line 42)

Restatement: \(H_y=j\log(a/b)\) and \(H_y+j\log(P_s/P_t)=j\log(U(0)/U(1))=\int_0^1[j^2/T+j(u-q)z']\,d\theta\), using \((\log(T/U))'=(u-q)z'\).

Evidence (`xreview_code/a3_heat.py`): sympy gives \((\log(T/U))'-(u-q)z'=0\); \(U(0)=a P_s\), \(U(1)=b P_t\), so the endpoint identity difference is 0; the integrand equals \(d/d\theta[j\log(U(0)/U(\cdot))]\) in the sense that \(-j(\log T)'+j(\log(T/U))'\) matches the integrand identically, and the evaluated primitive equals \(j\log(U(0)/U(1))\). \(H_y\) matches MISSION.md line 17.

### A4 — CORRECT (SOLVE.md lines 44–46)

Restatement: with \(dG/dz=(C-1)(q-v)\) and \(J_1=ju-Tu(1-u)z'\), the heat integrand minus \(C(J_1-jq)z'\) minus \(j(C-1)(q-v)z'\) equals \(j^2/T+(C-1)(v-u)jz'+CT u(1-u)(z')^2\).

Evidence (`xreview_code/a4_potential.py`): sympy difference of the two expressions is 0. This is an algebraic identity in \((j,T,u,q,v,z',C)\); nonnegativity is A5, summation is A6.

### A5 — CORRECT (SOLVE.md lines 46–48)

Restatement: \(\lvert v-u\rvert/\sqrt{u(1-u)}=2\sqrt{v(1-v)}\lvert\sinh((h_y-h_*)/2)\rvert\le\sinh(\Lambda/2)=2\sqrt{C}/(C-1)\) for \(C=\coth^2(\Lambda/4)\) and \(\lvert h_y-h_*\rvert\le\Lambda\), hence the quadratic integrand of A4 is nonnegative at every reading.

Evidence (`xreview_code/a5_identity.py`): sympy gives \((v-u)/\sqrt{u(1-u)}\big/(2\sqrt{v(1-v)})=-\sinh(\delta/2)\) exactly, and \(2\coth(\Lambda/4)/(\coth^2(\Lambda/4)-1)=\sinh(\Lambda/2)\). Since \(v(1-v)\le1/4\), the product is \(\le\lvert\sinh(\delta/2)\rvert\le\sinh(\Lambda/2)\). The quadratic in \(j\) has leading coefficient \(1/T>0\) and nonpositive discriminant precisely when that bound holds, so the integrand is \(\ge 0\). mpmath grid (`a5_discriminant.py`): BSC \(e=0.2\) gives \(C=9\) exactly, matching \(g(e)/\varepsilon^2\); worst discriminant slack on the grid is \(0\) up to \(10^{-37}\) rounding. Finite positive \(h_y\) is assumed (finite \(\Lambda\)).

### A6 — CORRECT (SOLVE.md line 48)

Restatement: for \(\psi_s=\log P_s+G(z_s)\) and \(j_{s\to t}\) the net marginal memory current, \(\sum_{s<t} j_{s\to t}(\psi_t-\psi_s)=0\) at stationarity, on graphs with cycles, with steering, and with several readings per edge. Detailed balance is not used.

One-line proof: world jumps change \(x\) only, so \(\partial_t P_s=-\sum_{t\neq s}j_{s\to t}\). Stationarity gives \(\sum_{t\neq s}j_{s\to t}=0\). Then \(\sum_{s\neq t}j_{s\to t}(\psi_t-\psi_s)=\sum_t\psi_t\sum_{s\neq t}j_{s\to t}-\sum_s\psi_s\sum_{t\neq s}j_{s\to t}=0\). Readings collapse first because \(\psi\) does not depend on \(y\): \(\sum_y j_y\Delta\psi=j_e\Delta\psi\). Steering sits only in the \(x\)-flip rates.

Evidence (`xreview_code/a6_divergence.py`, independent \(2n\)-state generator, seed 20261205): 80/80 irreducible cyclic designs (n=3..6, \(\kappa\in\{-0.5,0,0.5\}\), BSC/BAC/3-output, per-reading rates). Max \(|\sum j\Delta\psi|=8.2\times10^{-15}\), max divergence \(5.0\times10^{-16}\), max generator residual \(5.3\times10^{-16}\). Max triangle circulation 1.61 (not detailed balance). On 20/80 graphs some edge has \(H_e-CI_e<0\) while the global potential sum is still \(0\), so the cycle correction is necessary. Both hidden masses stayed \(\ge 0.017\).

### A7 — CORRECT (SOLVE.md line 48; constant-multiplier sentence of line 73)

Restatement: positive world flip rates force both hidden masses of every occupied memory state to be positive; inactive edges contribute 0; \(s_M\ge l_X\) and \(s_M\ge C l_X\) hold with either sign of \(l_X\).

One-line occupancy proof: if \(\pi_i>0\) and \(q_{ij}>0\) then \(\pi_j>0\), because stationarity equates inflow and outflow of \(j\). For \(|\kappa|<1\) the flip \((x,s)\to(1-x,s)\) has rate \(1\pm\kappa>0\).

The sign does not enter the proofs: multiplier \(C\) gives \(s_M-C l_X\ge 0\), and multiplier 1 gives a cross-term-free quadratic \(j^2/T+Tu(1-u)(z')^2\ge 0\) with \(G\) constant, hence \(s_M-l_X\ge 0\). Since \(C=\coth^2(\Lambda/4)\ge 1\), the second bound is the tighter one whenever \(l_X<0\). Multiplier 1 is the bipartite second law (Horowitz–Esposito, Phys. Rev. X 4, 011015 (2014); MISSION.md fact 2), re-derived here.

Evidence (`xreview_code/a7_boundary.py`): 200/200 designs with \(|\kappa|<1\), minimum occupied hidden mass \(0.0093\). Of 110 designs with \(l_X<0\), \(\min(s_M-l_X)=0.155\) and \(\min(s_M-C l_X)=0.674\) (example: BAC, \(\kappa=0.5\), \(l_X=-0.117\), \(s_M=0.0385\), \(C=5.44\)). Zeroing one reading on one edge leaves a finite stationary slack. At \(|\kappa|=1\) a conditional hidden mass can be 0 (observed); line 48 does not claim that boundary, and the interpolation uses finite log-odds.

### A8 — CORRECT (SOLVE.md line 50)

Restatement: the one-edge traffic with \(z=-h_*\), \(\delta\downarrow 0\), opposite extreme-reading currents (marginal current 0) has \(I_e>0\) and \(H_e/I_e\to b_+(-h_*)=\coth^2(\Lambda/4)\).

Evidence (`xreview_code/a8_sharpness.py`, dps 40): \(b_+(-h_*)-C=0\) at \(\Lambda\in\{\log 4,1,0.3,5\}\). Direct rates (not the series): marginal current \(0\), and \(H/I-C\) for \(\delta=10^{-1},10^{-2},10^{-3},10^{-4}\) is, BSC \(e=0.2\): \(0.0605,\ 6.0\times 10^{-4},\ 6.0\times 10^{-6},\ 6.0\times 10^{-8}\) (limit \(C=9\)); BAC\((0.1,0.3)\): \(0.0418,\ 4.16\times 10^{-4},\ 4.16\times 10^{-6},\ 4.16\times 10^{-8}\) (limit \(C=7.580753605\)); BAC\((0.05,0.35)\): down to \(2.25\times 10^{-8}\) (limit \(C=5.719503088\)). Any larger uniform constant is missed at small \(\delta\). The approach is from above.

Line 50’s tree sentence is the same divergence identity: every edge of a path is a cut, so each net marginal current vanishes (`xreview_code/a8b_tree_post.py`, four-state path, \(\kappa=0.5\), BAC-like channel: \(|j|\le 1.2\times 10^{-16}\)).

Line 50’s infinite-range sentence: \((Aa-Bb)\log(a/b)=A\,a\log(a/b)+B\,b\log(b/a)\) with \(A,B\ge 0\), hence convex, so a stochastic postprocessing of rates does not raise heat. On a zero-cell channel garbled by \(\alpha=0.05\), the implemented edge matched the virtual edge to \(10^{-16}\) in \(j\) and \(I\) and lowered heat by \(0.0148\). Together with \(C\downarrow 1\) as \(\Lambda\to\infty\) and the sharp finite-range edge, the ratio is squeezed to 1.

### A9 — CORRECT (numerical test of the bound)

Independent \(2n\)-state generator (`xreview_code/a9_sweep.py`, `a9_ratio.py`; directed and undirected formulas for \(s_M,l_X\) agreed on every accepted sample).

| ensemble | n | min \(s_M-C l_X\) |
|---|---|---|
| random cyclic, \(\kappa\in\{-0.5,0,0.5\}\), BSC/BAC/3-output, n=3..6 | 400 (0 failures) | \(+0.01935\) |
| same, restricted to \(\lvert l_X\rvert>10^{-3}\) | 384 | \(+0.04666\) |
| L-BFGS, rate-sum fixed at 1 | 36 (0 failures) | \(+7.04\times 10^{-11}\) |
| L-BFGS ratio attack, \(l_X>10^{-4}\), memory up to \(e^{6}\) | 30 | \(+1.73\times 10^{-7}\) |

No sample had slack \(<0\). Among 226 random designs with \(l_X>10^{-3}\), \(\min(s_M/l_X)/C=1.222\). The closest ratio attack was \((s_M/l_X)/C=1.0000259\) (BSC \(e=0.2\), \(C=9\), \(\kappa=-0.5\), 2 states, \(l_X=0.00308\), slack \(+7.20\times 10^{-7}\)). Generator residuals stayed \(\le 10^{-7}\) by rejection, and were \(\sim 10^{-15}\) on the near-sharp runs. Of 159 random designs with \(l_X<0\), \(\min(s_M-l_X)=0.083\) and \(\min(s_M-C l_X)=0.242\).

## Objections

None that touch the scoped inequality under its hypotheses.

- Examined and dropped: per-edge \(H_e-CI_e\) is negative on 20/80 cyclic samples in A6 (down to the sign only; global slack stays positive). That is why the potential is there. Circulation on those graphs reaches \(O(1)\), so the cancellation is not detailed balance.
- Boundary not claimed on line 48: at \(|\kappa|=1\) an occupied state can have a zero hidden mass (A7, 40 trials). The interpolation then hits an infinite log-odds. Line 161, outside this scope, sketches a cap-and-smooth limit; it was not re-proved here.
- When \(l_X<0\) and \(C>1\), \(C l_X<l_X\), so \(s_M\ge C l_X\) is weaker than \(s_M\ge l_X\). Line 73 says the two bounds hold separately, which is right, and does not claim the \(C\)-bound is the tight one in the harvesting regime.

## Ledger of scripts and outputs

| Script | Output used |
|---|---|
| `xreview_code/a1_interpolation.py` | \(J_1-(ju-Tu(1-u)z')=0\); \(j,J_1\) independent of \(\theta\); \(z(0)=\log(p_{1s}/p_{0s})\), \(z(1)=\log(p_{1t}/p_{0t})\). |
| `xreview_code/a2_information.py` | Endpoint formula minus repository \(I_y\) is 0. Quadrature error \(\le 10^{-51}\) (dps 50), three occupancy points. |
| `xreview_code/a3_heat.py` | \((\log(T/U))'=(u-q)z'\); \(U(0)=aP_s\), \(U(1)=bP_t\); integrand primitive matches. All sympy diffs 0. |
| `xreview_code/a4_potential.py` | Heat integrand minus \(CI_y\) minus \(j\Delta G\) minus the claimed quadratic is 0. |
| `xreview_code/a5_identity.py`, `a5_discriminant.py` | \((v-u)/(2\sqrt{v(1-v)u(1-u)})=-\sinh(\delta/2)\); \(2\coth(\Lambda/4)/(\coth^2(\Lambda/4)-1)=\sinh(\Lambda/2)\). BSC \(e=0.2\): \(C=9=g(e)/\varepsilon^2\). Grid discriminant slack \(0\) up to \(10^{-37}\). |
| `xreview_code/a6_divergence.py` | 80 cyclic steered graphs. \(\max\lvert\sum j\Delta\psi\rvert=8.2\times 10^{-15}\), max divergence \(5\times 10^{-16}\), max circulation \(1.61\), 20 edges with \(H_e-CI_e<0\). |
| `xreview_code/a7_boundary.py` | 200 designs, min occupied hidden mass \(0.0093\). 110 with \(l_X<0\): \(\min(s_M-l_X)=0.155\), \(\min(s_M-Cl_X)=0.674\). Inactive reading stays finite. \(\lvert\kappa\rvert=1\) can zero a conditional mass. |
| `xreview_code/a8_sharpness.py` | \(b_+(-h_*)-C=0\). \(H/I-C\) at \(\delta=10^{-4}\): BSC \(6.0\times 10^{-8}\) (limit 9); BAC(0.1,0.3) \(4.16\times 10^{-8}\) (limit \(7.580753605\)); BAC(0.05,0.35) \(2.25\times 10^{-8}\) (limit \(5.719503088\)). Marginal current 0, \(I>0\). |
| `xreview_code/a8b_tree_post.py` | Path-graph currents \(\sim 10^{-16}\). Convexity split residual 0. Postprocessing: \(\Delta j,\Delta I\sim 0\), heat drops by \(0.0148\). |
| `xreview_code/a9_sweep.py` | 400 random, min slack \(+0.01935\); 36 optimised, min slack \(+7.04\times 10^{-11}\); 0 mismatches, 0 negatives. |
| `xreview_code/a9_ratio.py` | 30 ratio attacks with \(l_X>10^{-4}\). \(\min(s_M/l_X)/C=1.0000259\). 0 below 1. |
