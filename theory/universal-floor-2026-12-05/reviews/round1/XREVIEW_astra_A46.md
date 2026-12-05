*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — hostile referee, SCOPE A

**Target:** `./TARGET/SOLVE.md` lines 34–50 and the constant-multiplier part of line 73  
**Claim under review:** all-graph bound \(s_M \ge \coth^2(\Lambda/4)\, \ell_X\), including \(s_M \ge \ell_X\) and \(s_M \ge C \ell_X\) when \(\ell_X < 0\).

**Scope (A1–A9):** interpolation \(M_x(\theta)\); \(I_y\) vs \(\ell_X\); heat identity; cycle potential \(G\); discriminant; zero-divergence on cyclic/steered/y-resolved graphs; positivity/boundary; sharpness; direct Monte Carlo of \(s_M - C \ell_X\).

**Status:** finished

## (1) Rating

**The all-graph bound \(s_M \ge C \ell_X\) with \(C=\coth^2(\Lambda/4)\) is CORRECT**, including on cyclic graphs, with steering, and with y-resolved rates. The same interpolation with multiplier \(1\) gives \(s_M \ge \ell_X\). Both inequalities hold when \(\ell_X<0\) (then \(C\ell_X\) is strictly weaker). Per-edge \(H_e \ge C I_e\) fails on cycles; the state potential cancels the obstruction by zero divergence of the marginal memory current. The local constant is sharp: a one-edge family with \(j_e=0\) has \(H_e/I_e \downarrow C\). Independent stationary-generator tests (320 random + 34 optimised) found \(\min(s_M-C\ell_X)=7.76\cdot10^{-11}\) (rest), no violation; raw edge slack \(\min(H_e-CI_e)=-1.74\).

## (2) Per-claim ratings

| ID | Claim | Rating | Evidence (one line) |
|----|--------|--------|---------------------|
| A1 | Interpolation \(M_x(\theta)=(1-\theta)a p_{xs}+\theta b p_{xt}\); constancy of \(j=-T'\), \(J_1=-(Tu)'=ju-Tu(1-u)z'\); endpoint \(z\) = state log-odds | CORRECT | sympy: \(j,J_1\) independent of \(\theta\); \(J_1=ju-Tu(1-u)z'\); \(z(0)=\log(p_{1s}/p_{0s})\), \(z(1)=\log(p_{1t}/p_{0t})\) |
| A2 | \(I_y=\int(J_1-jq)z'\,d\theta\) equals reading-\(y\) edge contribution to \(\ell_X\) (repo sign convention) | CORRECT | integrand \(=\partial_\theta[J_1\log q+J_0\log(1-q)]\); equals \(\sum_x J_x\log(\pi(x\mid t)/\pi(x\mid s))\) matching MISSION \(\ell_X\) |
| A3 | Heat identity \(H_y+j\log(P_s/P_t)=j\log(U(0)/U(1))=\int[j^2/T+j(u-q)z']\,d\theta\), \(H_y=j\log(a/b)\) | CORRECT | \(U(0)=aP_s\); \((\log(T/U))'=(u-q)z'\) \(\Rightarrow\) integrand \(=-j(\log U)'\) |
| A4 | Cycle potential \(G\), \(dG/dz=(C-1)(q-v)\); subtracting \(C I_y+j[G(z_t)-G(z_s)]\) leaves \(j^2/T+(C-1)(v-u)jz'+C T u(1-u)z'^2\) | CORRECT | sympy: identity uses only \(J_1=ju-Tu(1-u)z'\) and \(dG=(C-1)(q-v)dz\) |
| A5 | Discriminant: \(\lvert v-u\rvert/\sqrt{u(1-u)}=2\sqrt{v(1-v)}\lvert\sinh((h_y-h_*)/2)\rvert\le\sinh(\Lambda/2)=2\sqrt{C}/(C-1)\); integrand \(\ge 0\) | CORRECT | rational identity in \(e^z,e^{h_y}\); \(2\sqrt{C}/(C-1)=\sinh(\Lambda/2)\); equality at \(v=1/2\) and extreme \(h_y\) (BSC: both \(=0.75\), \(C=9\)) |
| A6 | Zero-divergence: \(\sum_{e,y} j_e[\log P_t+G(z_t)-\log P_s-G(z_s)]=0\) on cyclic, steered, y-resolved graphs | CORRECT | one-line: \(\sum_e j_e\Delta\phi=-\phi\cdot\mathrm{div}j=0\); 480 cyclic steered y-resolved joints: \(\max|\mathrm{div}j|=2.2\cdot10^{-15}\), \(\max|\sum j\Delta\phi|=4\cdot10^{-15}\), circulation median \(\lvert j_e\rvert=1.17\) |
| A7 | Line 48 positivity/boundary (positive occupancies; inactive edges); \(\ell_X<0\) cases | CORRECT | \(\lvert\kappa\rvert<1\Rightarrow p(x,s)>0\) on occupied \(s\); inactive rates contribute 0; \(\ell_X<0\) (incl. \(s_M<0\)) obeys both inequalities, \(C\ell_X\) weaker |
| A8 | Sharpness of local constant (line 50): one-edge \(H_e/I_e\to\coth^2(\Lambda/4)\) | CORRECT | saturating kernel \(\lvert j\rvert/T=\sqrt{C u(1-u)}\,\lvert z'\rvert\), \(j_e=0\), \(z=-h_*\); mpmath dps=40: BSC \(H/I-C=6\cdot10^{-12}\) at \(\delta=10^{-6}\); BAC \(\to 7.58075360500=C\) |
| A9 | Direct test: \(\ge 300\) random + \(\ge 30\) optimised designs; min of \(s_M-C\ell_X\) | CORRECT | 320 random + 34 optimised, independent generator; \(\min(s_M-C\ell_X)=7.76\cdot10^{-11}\); \(\min(s_M-\ell_X)=1.50\cdot10^{-10}\); per-edge \(\min=-1.74\) |
| L73 | Constant-multiplier part of line 73: \(s_M\ge\ell_X\), \(s_M\ge C\ell_X\) even when \(\ell_X<0\) | CORRECT | \(C=1\Rightarrow G\equiv\mathrm{const}\), integrand \(j^2/T+Tu(1-u)z'^2\ge0\); \(C>1\) as A4–A6, no sign assumption; 95 joints with \(\ell_X<0\) (5 with \(s_M<0\)) all satisfy both |

## (3) Step-by-step audit

### A1 — SOLVE.md L36–38

**Restate.** Orient edge \(s\to t\), fix reading \(y\) with rates \(a,b>0\). Set \(M_x(\theta)=(1-\theta)a p_{xs}+\theta b p_{xt}\), \(T=\sum_x w_{xy}M_x\), \(U=\sum_x M_x\), \(z=\log(M_1/M_0)\), \(q=\sigma(z)\), \(u=\sigma(z+h_y)\), \(h_y=\log(w_{1y}/w_{0y})\). Claim: \(j=-T'\) and \(J_1=-(Tu)'\) are \(\theta\)-independent, \(J_1=ju-Tu(1-u)z'\), and \(z(0),z(1)\) are the state log-odds.

**Check.** \(M_x\) is affine in \(\theta\), so \(T'=w_{0y}M_0'+w_{1y}M_1'\) is constant, hence \(j\) is constant. \(Tu=w_{1y}M_1\) (logistic identity; sympy), so \(J_1=-w_{1y}M_1'\) is constant. Logistic derivative \(\sigma'=\sigma(1-\sigma)\) gives \(u'=u(1-u)z'\), hence \(J_1=ju-Tu'\). Endpoints: \(M_x(0)=a p_{xs}\) so \(z(0)=\log(p_{1s}/p_{0s})\) independent of \(a\) and of \(y\); likewise \(z(1)=\log(p_{1t}/p_{0t})\). Script `a1_interpolation.py`: **PASS**.

**Rating:** CORRECT.

### A2 — SOLVE.md L39–41

**Restate.** \(I_y=\int(J_1-jq)z'\,d\theta\) is this reading's contribution to the edge information flow, with the repository sign \(\ell_X=\sum_{s\neq s'}\sum_x p(x,s)\bar K_x(s,s')\log(\pi(x\mid s')/\pi(x\mid s))\).

**Check.** Let \(F=J_1\log q+J_0\log(1-q)\) with \(J_0=j-J_1\) constant. Then \(F'=(J_1-jq)z'\) (sympy). So \(I_y=F(1)-F(0)=J_1\log(\pi(1\mid t)/\pi(1\mid s))+J_0\log(\pi(0\mid t)/\pi(0\mid s))\). The physical y-currents are \(J_x=w_{xy}(a p_{xs}-b p_{xt})\), equal to the interpolation currents. Splitting MISSION \(\ell_X\) onto unordered \(\{s,t\}\) and reading \(y\) produces exactly \(\sum_x J_x\log(\pi(x\mid t)/\pi(x\mid s))\). Sign matches. Script `a2_Iy.py`: **PASS**.

**Rating:** CORRECT.

### A3 — SOLVE.md L42

**Restate.** \(H_y=j\log(a/b)\) (y-resolved memory heat as in MISSION.md) and \(H_y+j\log(P_s/P_t)=j\log(U(0)/U(1))=\int[j^2/T+j(u-q)z']\,d\theta\).

**Check.** \(U(0)=a P_s\), \(U(1)=b P_t\), so \(j\log(U(0)/U(1))=j\log(a/b)+j\log(P_s/P_t)=H_y+j\log(P_s/P_t)\). Next \((\log(T/U))'=(u-q)z'\) (sympy). Combined with \(T'=-j\), one gets \(-j(\log U)'=j^2/T+j(u-q)z'\). Fundamental theorem: \(j\log(U(0)/U(1))=\int_0^1[j^2/T+j(u-q)z']\,d\theta\). Script `a3_heat.py`: **PASS**. \(H_y=j\log(a/b)\) is exactly \(\sum_x w_{xy}[p(x,s)a-p(x,t)b]\log(a/b)\), the y-summand of \(s_M\) on this edge.

**Rating:** CORRECT.

### A4 — SOLVE.md L43–47

**Restate.** \(v=\sigma(z+h_*)\), \(dG/dz=(C-1)(q-v)\). Subtracting \(C I_y+j[G(z_t)-G(z_s)]\) from the A3 identity leaves integrand \(j^2/T+(C-1)(v-u)jz'+C T u(1-u)(z')^2\).

**Check.** Closed form \(G(z)=(C-1)[\log(1+e^z)-\log(1+e^{z+h_*})]\) has the stated derivative (sympy, `a9_diag.py`). Integrand algebra, using only \(J_1=ju-Tu(1-u)z'\):

\[
\begin{aligned}
&j^2/T+j(u-q)z'-C(J_1-jq)z'-j(C-1)(q-v)z'\\
&\qquad=j^2/T+(C-1)(v-u)jz'+C T u(1-u)(z')^2.
\end{aligned}
\]

Script `a4_potential.py`: **PASS**. Summing over \(y\) (the potential difference is \(y\)-independent) yields \(H_e-C I_e\ge j_e[\log P_t+G(z_t)-\log P_s-G(z_s)]\) once the integrand is nonnegative (A5), with \(j_e=\sum_y j_y\).

**Rating:** CORRECT.

### A5 — SOLVE.md L47

**Restate.** \(\lvert v-u\rvert/\sqrt{u(1-u)}=2\sqrt{v(1-v)}\lvert\sinh((h_y-h_*)/2)\rvert\le\sinh(\Lambda/2)=2\sqrt{C}/(C-1)\) for \(C=\coth^2(\Lambda/4)\), hence the A4 quadratic is nonnegative for every reading \(y\).

**Check.** With \(A=e^{h_y}\), \(B=e^{h_*}\), \(E=e^z\), the identity \((u-v)^2/(u(1-u))=4v(1-v)\sinh^2((h_y-h_*)/2)\) is rational and simplifies to 0. Also \(1-4v(1-v)=(2v-1)^2\ge0\), so \(2\sqrt{v(1-v)}\le1\). For \(\Lambda>0\), \(t=e^{\Lambda/4}>1\), \(2\coth(\Lambda/4)/(\coth^2(\Lambda/4)-1)=\sinh(\Lambda/2)\). If \(\lvert h_y-h_*\rvert\le\Lambda\), then \(\lvert\sinh((h_y-h_*)/2)\rvert\le\sinh(\Lambda/2)\). Discriminant of \(X^2+(C-1)(v-u)XY+C u(1-u)Y^2\) is nonpositive iff \(\lvert v-u\rvert/\sqrt{u(1-u)}\le 2\sqrt{C}/(C-1)\). Equality at \(v=1/2\) and extreme reading: BSC \(\Lambda=\log 4\), \(C=9\) exactly, ratio \(=\sinh(\Lambda/2)=3/4\). Script `a5_discriminant.py`: **PASS**.

**Rating:** CORRECT.

### A6 — SOLVE.md L47–48

**Restate.** “Over any stationary memory graph marginal current has zero divergence (world jumps do not move memory), so the entire potential term sums to zero, without detailed balance.” Scoped on graphs with cycles, steering, and y-resolved edges.

**One-line proof.** Let \(\phi_s=\log P_s+G(z_s)\) and \(j_{st}=\sum_y j_y(s\to t)=\sum_x\bigl(p(x,s)\bar K_x(s,t)-p(x,t)\bar K_x(t,s)\bigr)\). Joint stationarity plus bipartiteness (world jumps preserve \(s\)) imply \(\sum_t j_{st}=0\) at every \(s\). Then \(\sum_{\{s,t\}} j_{st}(\phi_t-\phi_s)=-\sum_s\phi_s(\mathrm{div}\,j)_s=0\). Detailed balance is not used; a divergence-free flow against a vertex potential vanishes on any finite graph, cyclic or not. Steering changes world rates \(1\pm\kappa\) but not the bipartite split. Y-resolution: \(\sum_{e,y} j_y\Delta\phi=\sum_e j_e\Delta\phi\).

**Numeric.** Independent \(2n\)-state generator (not TARGET code), 480 trials: \(n\in\{3,\ldots,7\}\), \(\kappa\in\{-0.5,0,0.5\}\), random/BSC/BAC/3-output channels, directed-cycle rate boost. \(\max\lvert\mathrm{div}\,j\rvert=2.22\cdot10^{-15}\), \(\max\lvert\sum j_e\Delta\phi\rvert=3.11\cdot10^{-15}\), \(\max\lvert\sum_{e,y}j_y\Delta\phi\rvert=4.00\cdot10^{-15}\), stationarity residual \(1.96\cdot10^{-15}\). Circulation is present: \(\mathrm{median}\,\max_e\lvert j_e\rvert=1.17\), so this is not a tree / not detailed balance. Algebraic identity \(\sum j\Delta\phi=-\phi\cdot\mathrm{div}\) checked on a toy \(K_5\). Script `a6_divergence.py`: **PASS**.

**Rating:** CORRECT.

### A7 — SOLVE.md L48; \(\ell_X<0\)

**Restate.** Positive occupancies; inactive channels/edges contribute zero; inequalities when \(\ell_X<0\).

**Occupancies.** If \(\lvert\kappa\rvert<1\), both world flip rates \(1\pm\kappa\) are positive. If \(P_s>0\) then some \((x,s)\) has positive mass; the world jump \((x,s)\to(1-x,s)\) has positive rate, so on a finite stationary chain both hidden masses at \(s\) are positive. Thus \(z_s\) is finite on occupied states. 150/150 random joints with \(\lvert\kappa\rvert\le0.9\) had \(p_{\min}>0\) (observed min \(4.8\cdot10^{-3}\)).

**Inactive edges.** If \(a_y=b_y=0\) then \(j_y=H_y=I_y=0\); the interpolation is skipped (\(T=0\)). MISSION reversible support excludes \(a>0,b=0\) (heat \(+\infty\) unless current vanishes). Numeric: stopped edge/reading, remaining \(H,I\) finite.

**\(\ell_X<0\).** The A4 quadratic does not use \(\mathrm{sign}(I_y)\). After A6, \(s_M-C\ell_X\ge0\) unconditionally. For \(C>1\) and \(\ell_X<0\), \(C\ell_X<\ell_X<0\), so \(s_M\ge C\ell_X\) is valid and strictly weaker than \(s_M\ge\ell_X\). Harvesting joints in A7/A9: 95 designs with \(\ell_X<0\), 5 with \(s_M<0\) (min \(s_M=-1.93\cdot10^{-2}\), corresponding \(\ell_X=-0.124\)); both slacks positive.

**Rating:** CORRECT.

### A8 — SOLVE.md L50

**Restate.** One-edge construction: \(z=-h_*\), \(\delta\downarrow0\), \(K>0\); marginal current exactly zero; \(I_e=k\delta>0\); \(H_e/I_e\to b_+(-h_*)=\coth^2(\Lambda/4)\).

**Check.** \(b_+(-h_*)=\exp\bigl(2\,\mathrm{arsinh}(1/\sinh(\Lambda/2))\bigr)=\coth^2(\Lambda/4)\) (algebraic: \((1+\sqrt{1+S^2})/S=\coth(\Lambda/4)\)). Equality case of A5: \(\lvert j\rvert/T=\sqrt{C u(1-u)}\,\lvert z'\rvert\). Construction: two states, \(z_s=-h_*\), \(z_t=-h_*+\delta\), extreme readings only, \(j_H=+K\), \(j_L=-K\) so \(j_e=0\), traffic \(T_y=1/(\lvert\delta\rvert\sqrt{C u_y(1-u_y)})\). Then \(I_e=\Theta(\delta)>0\). mpmath dps=40:

| channel | \(C\) | \(H/I-C\) at \(\delta=10^{-6}\) |
|---------|------|-------------------------------|
| BSC \(e=.2\) | \(9\) exactly | \(6.00\cdot10^{-12}\) |
| BAC\((.1,.3)\) | \(7.58075360500\) | \(4.16\cdot10^{-12}\) |
| BAC\((.05,.35)\) | \(5.71950308805\) | \(2.25\cdot10^{-12}\) |
| 3-output | \(6.25\) | \(2.73\cdot10^{-12}\) |

Approach is from above. World-stationary 2-state designs also reach the constant: BSC \(H/I=9.0023\) at \(I=0.01\). SOLVE.md does not write the rates explicitly (“construction below”); the saturating kernel plus \(j_e=0\) determines them, and the limit is \(C\). Script `a8_sharpness.py`: **PASS**.

**Rating:** CORRECT. (Writeup of rates is a sketch, not a gap in the claim.)

### A9 — direct test

**Restate.** On \(\ge300\) random and \(\ge30\) optimised finite designs (cycles allowed, \(\kappa\in\{-0.5,0,0.5\}\), BSC/BAC/3-output), solve the stationary generator independently and report \(\min(s_M-C\ell_X)\).

**Method.** Joint generator on \((x,s)\): memory block \(\bar K_x=\sum_y w_{xy}K_y\), world flip \(x\to1-x\) at \(1+\kappa(2\cdot1_{a(s)\neq x}-1)\). Solve \(pR=0\), \(\sum p=1\). Heat and flow as MISSION. Independent of `TARGET/solve_code/`.

**Results.**

| set | N | \(\min(s_M-C\ell_X)\) | \(\min(s_M-\ell_X)\) | \(\min(H_e-CI_e)\) |
|-----|---|----------------------|---------------------|-------------------|
| random cyclic | 320 | \(1.567\) | \(1.590\) | \(-1.744\) |
| optimised | 34 | \(7.76\cdot10^{-11}\) | \(1.50\cdot10^{-10}\) | \(-8.51\cdot10^{-2}\) |
| all | 354 | \(7.76\cdot10^{-11}\) | \(1.50\cdot10^{-10}\) | \(-1.744\) |

Optimised: L-BFGS on log-rates (adversarial slack, 2-state heat at \(D\approx0.35\)), plus ladders and near-chance 2-state; all four channels; all three \(\kappa\). Max stationarity residual \(9\cdot10^{-15}\). The \(7.76\cdot10^{-11}\) design is the rest point \(H=I=0\). Among 120 further cyclic joints, min *repaired* slack \(H-CI-\sum j\Delta\phi=0.456\), \(\max\lvert\sum j\Delta\phi\rvert=8.4\cdot10^{-16}\). Per-edge \(H_e\ge C I_e\) is **false** on cycles (min \(-1.74\)); the potential is necessary and sufficient. \(\ell_X<0\): 95 designs; \(s_M<0\): 5 (min \(-0.0193\)). No violation. Scripts `a9_direct.py`, `a9_diag.py`, `a9_ratio.py`.

**Rating:** CORRECT.

### L73 — SOLVE.md L73, constant-multiplier part only

**Restate.** Multiplier \(1\) yields \(s_M\ge\ell_X\); combining with the constant-\(C\) proof yields \(s_M\ge C\ell_X\); both even if \(\ell_X<0\). (Ignore \(\Phi_\kappa\) / Jensen, out of scope.)

**Check.** Set \(C=1\): then \(dG/dz=0\), A4 integrand \(=j^2/T+T u(1-u)(z')^2\ge0\) with no cross term. Sum: \(s_M+\sum_e j_e\log(P_s/P_t)\ge\ell_X\). The \(\log P\) potential sums to 0 by A6. For general \(C\), A4–A6 give \(s_M\ge C\ell_X\). Neither argument uses \(\mathrm{sign}(\ell_X)\). Numeric: A9, 95 joints with \(\ell_X<0\), min \(s_M-\ell_X=8.1\cdot10^{-5}\), min \(s_M-C\ell_X=1.6\cdot10^{-4}\) on that subset; when \(s_M=-0.0193<0\) one has \(\ell_X=-0.124<s_M/C\).

**Rating:** CORRECT.

## (4) Objections

No objection that breaks the scoped theorem. Notes only:

1. **SOLVE.md L50** says “the one-edge construction below” but never writes \(a_y,b_y\). The saturating kernel is implied by A5 equality; we reconstructed it and confirmed the limit. Not UNPROVED.
2. **L47 wording** “sum over edges and readings of \(j_e[\cdots]\)”: if \(j_e\) is the total edge current, summing also over readings merely multiplies by \(\lvert Y\rvert\) and still vanishes. The identity used in the proof is \(\sum_e j_e\Delta\phi=0\) with \(j_e=\sum_y j_y\).
3. **When \(\ell_X<0\)**, \(s_M\ge C\ell_X\) is true and strictly weaker than \(s_M\ge\ell_X\). Line 73 claims both separately; that is accurate, not an overclaim of tightness.
4. **Per-edge lemma is false on cycles** (\(\min H_e-CI_e=-1.74\)). The text already says the potential is needed there. Confirmed.

## (5) Ledger of scripts and outputs

All scripts under `./xreview_code/`. Independent of `TARGET/solve_code/` except as a writeup comparison.

| script | result (printed) |
|--------|------------------|
| `a1_interpolation.py` | A1 PASS. \(j,J_1\) \(\theta\)-free; \(J_1=ju-Tu(1-u)z'\); \(z(0)=\log(p_{1s}/p_{0s})\) |
| `a2_Iy.py` | A2 PASS. \(I_y=\sum_x J_x\log(\pi(x\mid t)/\pi(x\mid s))\); MISSION sign |
| `a3_heat.py` | A3 PASS. \(H_y=j\log(a/b)\); \((\log(T/U))'=(u-q)z'\) |
| `a4_potential.py` | A4 PASS. claimed quadratic identity |
| `a5_discriminant.py` | A5 PASS. rational identity; BSC \(C=9\), equality ratio \(=0.75=\sinh(\Lambda/2)\) |
| `a6_divergence.py` | 480 trials; \(\max\lvert\mathrm{div}j\rvert=2.220\cdot10^{-15}\); \(\max\lvert\sum j\Delta\phi\rvert=3.109\cdot10^{-15}\); median \(\max\lvert j_e\rvert=1.172\); min repaired slack \(0.741\) |
| `a7_boundary.py` | occupancy min \(p=4.79\cdot10^{-3}\) (150/150); 12/12 \(\ell_X<0\) with \(s_M-\ell_X\ge0.035\), \(s_M-C\ell_X\ge0.106\) |
| `a8_sharpness.py` | mpmath dps=40; BSC/BAC/BAC2/bin3 \(H/I\to C\) from above; \(\lvert H/I-C\rvert\sim10^{-12}\) at \(\delta=10^{-6}\) |
| `a9_direct.py` | 320 random + 34 opt; \(\min(s_M-C\ell_X)=7.755\cdot10^{-11}\); \(\min(s_M-\ell_X)=1.501\cdot10^{-10}\); raw edge \(-1.744\); 5 harvests, min \(s_M=-0.01931\) |
| `a9_diag.py` | \(G'=(C-1)(q-v)\); 120 cyclic min repaired \(0.456\), \(\max\lvert\mathrm{pot}\rvert=8.4\cdot10^{-16}\); near-zero cell \(w_{10}=10^{-8}\) slack \(0.759>0\) |
| `a9_ratio.py` | 2-state min \(H/I\): BSC \(9.0023\) (\(C=9\)) at \(I=0.01\); BAC \(7.5831\) (\(C=7.58075\)) |
