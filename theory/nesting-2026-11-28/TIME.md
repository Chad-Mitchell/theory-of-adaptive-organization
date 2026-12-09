# Nesting in time: escape time, and worlds that change (T0–T4)

*Saturday 28 November 2026, night America/New_York. Branch `nesting-time-2026-11-28` off `main` `5192a02`. A sibling of [`NESTING.md`](NESTING.md); it does not edit `README.md`, `CORE.md`, `THEORY.md` or Theorem N. Independently read (PASS, 29 Nov 2026) and merged in [PR #323](https://github.com/Chad-Mitchell/theory-of-adaptive-organization/pull/323); the author's self-check came first. No prediction was locked: every numerical item is a `CONSISTENCY_CHECK` (`process/PREREG_GATE.md` §2, G2), because each value follows from a cited theorem or a proof on this page. Checks: `checks/time_checks.py` (toy output `checks/time_toy.out`, full output `checks/time_checks.out`, hashes `checks/SHA256SUMS_time`), DOIs `checks/crossref_time.out` (15 of 15 resolve). Lean: `formal/lean/GTAO/NestingTime.lean`.*

The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.

Labels as in `NESTING.md:7`: **PROVED (in-model)**, **KNOWN** (published, credited), **INTERPRETATION**, **OPEN** (*not shown yet*, with the next testable step).

## 0. Bottom line

The question: N2b (`NESTING.md:55`) says the long-run distribution of the matched dynamics, \(\pi\propto e^{-\gamma\Phi}\), puts almost all its mass on the joint optimum at strong selection. How long does a hierarchy stuck at a worse Nash point take to leave it, and what holds when the world, the stakes or the strength change in time?

**Two senses of "stationary".** N2b is a statement about the *stationary distribution of the selection dynamics* (the distribution the chain settles into when its rates do not change). That is a different thing from a *stationary world* (one whose statistics do not change). A drifting world can still give a dynamics with a stationary distribution: N4 (c) (`NESTING.md:98`) is exactly that case, a Brownian world, which has no stationary distribution of its own. This page keeps the two apart (`process/VOCABULARY.md` §9b).

**Scope in time, result by result.**

| Result | Holds when the world, stakes or strengths change in time? | Where |
|---|---|---|
| N1, Theorem N items 1–3 (potential, Nash set, exact mismatch) | Yes, at every instant: they are identities of the costs at fixed \(t\), so \(\Phi_t=\sum_uF_u(\cdot;t)\) is the potential whatever \(\omega_v(t)\) and \(F_u(\cdot;t)\) do | T0 |
| N2a (convex: Nash set = argmin) | Yes, at every instant (a property of \(\Phi_t\)) | T0 |
| Theorem N item 4, N2b (the Boltzmann distribution and its concentration) | A statement about the long-run distribution under rates that do not change. With matched strengths at each instant, the frozen generator at time \(t\) is reversible with respect to \(e^{-\gamma_t\Phi_t}\), whatever the clocks and the stakes | T0 |
| N4 (c), CA7, DS1, DS2 | Already on `main` for drifting worlds: Brownian or OU translation of the optimum, constant velocity, and the speed limit of the exact chain | `NESTING.md:98`, `theory/COADAPTATION.md:216`, `theory/DRIFT_SELECTION.md:68`, `:120` |
| T1 escape time | Rates that do not change; gives the time scale on which N2b's long-run distribution is reached | §1 |
| T2 annealing | Strength that grows in time, stakes that vary in time, matched at each instant | §2 |
| T3 tracking | Any smooth change of \(\Phi_t\), \(\gamma_t\), stakes, on finite menus | §3 |
| T4 speed limit | Any change; a lower bound on the lag | §4 |

1. **T1, escape time (KNOWN, applied here).** In the matched diffusion \(dX=-\gamma M\nabla\Phi\,dt+\sqrt{2M}\,dW\) (CA-D with clocks \(M\)), the mean time to leave a worse local minimum \(m\) for the deeper minima is the Eyring–Kramers time
\[
\mathbb E_m\tau=\frac{2\pi}{\gamma\,|\mu_s|}\sqrt{\frac{|\det\nabla^2\Phi(s)|}{\det\nabla^2\Phi(m)}}\;e^{\gamma[\Phi(s)-\Phi(m)]}\bigl(1+o(1)\bigr),\qquad\gamma\to\infty,
\]
where \(s\) is the saddle that separates \(m\) from the deeper minima and \(\mu_s<0\) is the negative eigenvalue of \(M\nabla^2\Phi(s)\). The exponent \(\gamma\,[\Phi(s)-\Phi(m)]\) does not depend on the clocks; the prefactor does. On finite menus the same exponent holds at log scale, \(\gamma^{-1}\log\mathbb E\tau\to H(m)\), the depth of \(m\). The relaxation time of the whole hierarchy is the escape time of its deepest worse well, \(t_{\mathrm{rel}}=e^{\gamma d^*+o(\gamma)}\).
2. **T2, annealing (KNOWN, applied to the hierarchy; PROVED (in-model) for the reduction).** If strengths and stakes change in time but stay matched, \(\beta_v(t)\omega_v(t)=\gamma_t\) on the coupling graph, the hierarchy is one annealing chain on \(\Phi\). On finite menus it reaches the joint optimum in probability iff \(\sum_k e^{-d^*\gamma_k}=\infty\) (Hajek 1988); for \(\gamma_k=\log(k+1)/c\) that is \(c\ge d^*\) (Lean). Strength that grows faster than \(\log t/d^*\) can leave the hierarchy at a worse Nash point forever.
3. **T3, tracking a world that changes (PROVED (in-model); the entropy method is KNOWN).** On finite menus, with matched strengths at each instant, the distribution \(\rho_t\) of the hierarchy and the instantaneous Gibbs distribution \(\pi_t\propto e^{-\gamma_t\Phi_t}\) obey
\[
\sqrt{\mathrm{KL}(\rho_t\|\pi_t)}\le e^{-2\int_0^t\alpha}\sqrt{\mathrm{KL}(\rho_0\|\pi_0)}+\int_0^te^{-2\int_s^t\alpha}\,\frac{\nu_s}{2\sqrt2}\,ds ,
\]
with \(\alpha_t\) the log-Sobolev constant of the frozen dynamics and \(\nu_t\) the spread over designs of \(\partial_t(\gamma_t\Phi_t)\). So the lag in total variation is at most \(\nu/(8\alpha)\) once transients pass: the world must change slowly compared with the relaxation rate, which is \(e^{-\gamma d^*}\) small when \(\Phi\) has worse wells (T1). The lag has a price: the known dissipation–lag identity \(\gamma(W-\Delta F)=\Delta\mathrm{KL}+\int\sigma\), with entropy production \(\sigma_t\ge4\alpha_t\,\mathrm{KL}(\rho_t\|\pi_t)\).
4. **T4, when the world outruns the hierarchy (PROVED (in-model)).** With total exit rate at most \(\bar q\) (for edge-rule logit or Metropolis revision with per-edge clocks, as in CA-E, \(\bar q\le\sum_vu_v\delta_v\), \(\delta_v\) the largest degree of party \(v\)'s move graph; \(\bar q\le\sum_vu_v\) when party \(v\) fires at total rate \(u_v\) and proposes one neighbour), the distribution moves at most \(\bar q\) per unit time in total variation. If the instantaneous Gibbs distribution moves by \(D\) in a window of length \(\tau\) with \(\bar q\tau<D\), the hierarchy lags it by at least \((D-\bar q\tau)/2\) at one end of the window.
5. **Not shown yet.** Time-varying strengths that are *mismatched* (the frozen generator is then not reversible, Theorem N item 4); a lag lower bound sharpened by the barrier (rate \(e^{-\gamma d^*}\) in place of \(\bar q\)); T3 on continuous, non-compact menus outside the linear–quadratic class; finite-time annealing rates in the nested setting; a real swarm. §5 lists the next steps.

## T0. What is pointwise in time (PROVED (in-model); immediate)

Let the own terms \(F_u(x_u;x_{\mathrm{anc}(u)};t)\), the stakes \(\omega_v(t)>0\) and the strengths \(\beta_v(t)>0\) depend on time. At each fixed \(t\) the setting of `NESTING.md` §1 holds, so Theorem N items 1–3, N1 and N2a hold at each \(t\) with \(\Phi_t=\sum_uF_u(\cdot;t)\). The stakes do not enter \(\Phi_t\) (`NESTING.md:41`), so stakes that change in time change no potential and no Nash set. Item 4 is a statement about a chain with fixed rates; applied to the frozen rates at time \(t\) it says: the frozen generator \(L_t\) is reversible iff \(\beta_v(t)\omega_v(t)\) is constant on each component of the coupling graph, and then its invariant distribution is \(\pi_t\propto\exp(-\sum_c\gamma_c(t)\Phi_{c,t})\), whatever the clocks. *Proof.* Fix \(t\) and apply `NESTING.md` §3. □

What T0 does not give is the distribution of the time-inhomogeneous chain; that is T2–T4.

## 1. T1: escape time and relaxation (KNOWN; applied)

**Setting (E).** Continuous designs \(x\in\mathbb R^d\), matched strengths \(\beta_v\omega_v=\gamma\) on a connected coupling graph, clocks \(M=\mathrm{diag}(m_1,\dots,m_d)\succ0\) (one per design coordinate, constant within a party), and the CA-D diffusion
\[
dX=-\gamma M\nabla\Phi(X)\,dt+\sqrt{2M}\,dW ,
\]
which is reversible with respect to \(e^{-\gamma\Phi}\) for every \(M\). Assume:

- (E1) \(\Phi\in C^3\), and the growth conditions of Bovier, Eckhoff, Gayrard & Klein 2004 (H.1) hold for the function the theorem is applied to, \(\tilde\Phi(y)=\Phi(M^{1/2}y)\): \(|\nabla\tilde\Phi(y)|\to\infty\) and \(|\nabla\tilde\Phi(y)|-2\Delta\tilde\Phi(y)\to\infty\) as \(|y|\to\infty\), where \(|\nabla\tilde\Phi|=|M^{1/2}\nabla\Phi|\) and \(\Delta\tilde\Phi=\mathrm{tr}(M\nabla^2\Phi)\). A sufficient condition that does not depend on \(M\): \(|\nabla\Phi(x)|\to\infty\) and \(\|\nabla^2\Phi(x)\|/|\nabla\Phi(x)|\to0\) as \(|x|\to\infty\) (then \(|M^{1/2}\nabla\Phi|\ge m_{\min}^{1/2}|\nabla\Phi|\) and \(|\mathrm{tr}(M\nabla^2\Phi)|\le d\,m_{\max}\|\nabla^2\Phi\|=o(|\nabla\Phi|)\));
- (E2) finitely many critical points, all nondegenerate (a Morse function);
- (E3) \(m\) is a local minimum that is not global; \(B\) is the union of small balls around the local minima with \(\Phi<\Phi(m)\); the communication height \(\hat\Phi(m,B)=\inf_{\text{paths }m\to B}\max\Phi\) is attained at a unique saddle \(s\), of index one (one negative Hessian eigenvalue); and \(m\) is a metastable point in the sense of BEGK 2004 (its depth \(\hat\Phi(m,B)-\Phi(m)\) exceeds the depth of every other local minimum outside \(B\) relative to \(B\cup\{m\}\)). For a double well (two minima, one index-one saddle) (E3) holds automatically.

**Theorem T1 (KNOWN: Kramers 1940; sharp form Bovier, Eckhoff, Gayrard & Klein 2004, Thm 3.2; small eigenvalues Bovier, Gayrard & Klein 2005).** Under (E1)–(E3), as \(\gamma\to\infty\),
\[
\mathbb E_m\tau_B=\frac{2\pi}{\gamma\,|\mu_s|}\sqrt{\frac{|\det\nabla^2\Phi(s)|}{\det\nabla^2\Phi(m)}}\;e^{\gamma[\Phi(s)-\Phi(m)]}\Bigl(1+O\bigl(\gamma^{-1/2}|\log\gamma|^{3/2}\bigr)\Bigr),
\]
with \(\mu_s\) the negative eigenvalue of \(M\nabla^2\Phi(s)\). Under the assumptions of Bovier, Gayrard & Klein 2005 on the whole landscape (a nondegenerate metastable hierarchy of all the minima, and BEGK's nondegeneracy condition for every pair of minima), not (E3) at \(m\) alone, the spectral gap \(\lambda_1\) of the generator satisfies \(\lambda_1=(1+o(1))/\mathbb E_{m^*}\tau\), where \(m^*\) is the worse minimum of largest depth \(d^*=\max_m[\hat\Phi(m,B_m)-\Phi(m)]\); so \(t_{\mathrm{rel}}=1/\lambda_1=e^{\gamma d^*+O(\log\gamma)}\).

*The clocks.* With \(Y=M^{-1/2}X\), \(dY=-\gamma\nabla_Y\tilde\Phi\,dt+\sqrt2\,dW\) with \(\tilde\Phi(y)=\Phi(M^{1/2}y)\); then \(\nabla^2\tilde\Phi=M^{1/2}\nabla^2\Phi M^{1/2}\), whose determinant ratio between \(s\) and \(m\) equals that of \(\nabla^2\Phi\) and whose negative eigenvalue equals that of \(M\nabla^2\Phi(s)\) (similar matrices). Time is unchanged. The BEGK formula for \(dY\) at noise \(\varepsilon=1/\gamma\), after the time change \(t\mapsto\gamma t\), is the display. So **the exponent \(\gamma[\Phi(s)-\Phi(m)]\) is the same for every assignment of clocks across levels; the clocks enter the prefactor alone**, through \(\mu_s\). A slow parent above a fast team waits the same exponential time as a fast parent above a slow team, up to the factor \(1/|\mu_s|\).

*Finite menus.* For the matched chain of `NESTING.md` §1 with the edge rules of CA-E (Metropolis, edge logit or Moran fixation along one edge; connected move graphs, any clocks), the rates are \(e^{-\gamma V(x,y)+O(1)}\) with \(V(x,y)=(\Phi(y)-\Phi(x))^+\) up to bounded factors, the class of Markov chains with rare transitions. Then \(\lim_{\gamma\to\infty}\gamma^{-1}\log\mathbb E_x\tau=H(x)\), where \(H(x)=\min_{\text{paths to }\{\Phi<\Phi(x)\}}\max\Phi-\Phi(x)\) is the depth of \(x\) (Freidlin & Wentzell 2012, ch. 6; Catoni 1992), and \(\lim\gamma^{-1}\log t_{\mathrm{rel}}=d^*=\max_{x\notin\arg\min\Phi}H(x)\) (Holley & Stroock 1988; Holley, Kusuoka & Stroock 1989). The clocks change the rates by bounded factors, so they leave the exponent alone. A sharp prefactor on a finite graph depends on the graph near the saddle and is not restated here.

*Mixing.* For a reversible finite chain, \(\mathrm{TV}(\rho_t,\pi)\le\tfrac12\sqrt{\chi^2(\rho_0\|\pi)}\,e^{-\lambda_1t}\) and \(\chi^2(\delta_x\|\pi)=1/\pi(x)-1\). With \(\pi_\star=\min\pi\ge e^{-\gamma\,\mathrm{osc}\,\Phi}/|X|\),
\[
t_{\mathrm{rel}}\log\frac1{2\delta}\;\le\;t_{\mathrm{mix}}(\delta)\;\le\;t_{\mathrm{rel}}\Bigl(\tfrac12\gamma\,\mathrm{osc}\,\Phi+\tfrac12\log|X|+\log\frac1{2\delta}\Bigr)
\]
(the lower bound is the standard eigenfunction bound for continuous-time reversible chains). Mixing is relaxation times a factor linear in \(\gamma\).

**What this adds to N2b.** N2b: at a worse Nash point the long-run mass is at most \(e^{-\gamma\Delta}\). T1: started there, the hierarchy stays for a time of order \(e^{\gamma H}\). The same \(\gamma\) does both. So N2b's "almost all the time at the joint optimum" holds on time scales long compared with \(t_{\mathrm{rel}}=e^{\gamma d^*+o(\gamma)}\), and stronger selection makes worse Nash points stickier at the same rate it makes them rarer. When \(\Phi\) is jointly convex (N2a) there is no worse minimum, \(d^*=0\), and relaxation is polynomial: under \(\nabla^2\Phi\succeq\kappa I\) and \(M\succeq m_{\min}I\), Bakry–Émery gives \(\mathrm{Ent}_\pi(f^2)\le\frac{2}{\gamma\kappa m_{\min}}\int\nabla f\cdot M\nabla f\,d\pi\) (KNOWN), a relaxation rate of order \(\gamma\kappa m_{\min}\).

*Checks* (`checks/time_checks.out`, CONSISTENCY_CHECK). One dimension, \(\Phi=(x^2-1)^2+0.3x\), barrier 0.717136: the exact mean passage time (quadrature of the one-dimensional formula) over the Eyring–Kramers time is 1.176, 1.076, 1.032, 1.015, 1.0074 at \(\gamma=4,8,16,32,64\), with \(\gamma\,(\text{ratio}-1)\to0.47\) (the \(O(1/\gamma)\) correction); the fitted exponent of \(\gamma\,\mathbb E\tau\) is 0.716896. Spectral gap of a fine reversible discretization times the exact mean time: 1.159, 1.013, 1.0011, 1.00012 at \(\gamma=4,8,12,16\). Two dimensions, a parent \(x\) and a child \(y\) with \(\Phi=(x^2-1)^2+0.3x+(y-x/2)^2\) and clocks \((m_x,m_y)\in\{(1,1),(1,10),(10,1)\}\): grid passage time over the Eyring–Kramers time 1.030, 1.027, 1.036 at \(\gamma=18\); the ratio of times between clocks (1,1) and (10,1) is 9.53 against the prefactor ratio 9.58.

## 2. T2: annealing, strength that grows in time (KNOWN; the reduction PROVED (in-model))

**Setting (A).** Finite menus and connected move graphs as in `NESTING.md` §1. Discrete time: at step \(k\) party \(v\) is picked with probability \(u_v/\sum u\) (fixed clocks), proposes a neighbour \(x'_v\), and accepts with probability \(\exp(-\beta_v(k)[\Delta_vJ_v(k)]^+)\), with \(J_v(k)=\omega_v(k)G_v\) and stakes \(\omega_v(k)>0\) that may vary.

**Lemma T2a (PROVED (in-model)).** If \(\beta_v(k)\omega_v(k)=\gamma_k\) for every party at every step, the chain is Hajek's annealing chain on \(\Phi\) at temperature \(1/\gamma_k\): acceptance \(\exp(-\gamma_k[\Delta\Phi]^+)\), the stakes having dropped out. *Proof.* \(\Delta_vJ_v=\omega_v\Delta_v\Phi\) (Theorem N item 1), so \(\beta_v[\Delta_vJ_v]^+=\beta_v\omega_v[\Delta_v\Phi]^+=\gamma_k[\Delta_v\Phi]^+\). The proposal graph is symmetric (a proposal \(x\to x'\) exists iff \(x'\to x\) does), so it is irreducible and weakly reversible. □ If the coupling graph has several components with their own \(\gamma_{c,k}\), each component's marginal is itself such a chain on \(\Phi_c\) (moves in other components do not change its coordinates or its acceptance), and the statement below holds per component.

**Theorem T2 (KNOWN: Hajek 1988, Thm 1).** In setting (A) with Lemma T2a, let \(\gamma_k\) be nondecreasing with \(\gamma_k\to\infty\), and \(d^*\) the largest depth of a local minimum of \(\Phi\) that is not global. Then \(P(X_k\in\arg\min\Phi)\to1\) from every start iff
\[
\sum_{k\ge1}e^{-d^*\gamma_k}=\infty .
\]
For \(\gamma_k=\log(k+1)/c\), \(c>0\), the sum diverges iff \(c\ge d^*\) (Lean `log_schedule_sum_diverges_iff`).

*Continuous designs* (KNOWN). For \(dX=-\nabla\Phi\,dt+\sqrt{2T(t)}\,dW\) on a compact manifold with \(T(t)=c/\log t\) for large \(t\), the distribution concentrates on the global minimizers when \(c>d^*\) and fails to from the worse well when \(c<d^*\) (Holley, Kusuoka & Stroock 1989); on \(\mathbb R^d\) under growth conditions, Chiang, Hwang & Sheu 1987. Constant diagonal clocks reduce to this by the coordinate change of §1 on \(\mathbb R^d\) or a flat torus (where the linear change \(M^{1/2}\) is defined). The boundary \(c=d^*\) is in those papers and is not restated here.

**Reading in the hierarchy.** The selection strength may grow as fast as \(\log t/d^*\) and no faster, if the hierarchy is to reach the joint optimum from any start: \(d^*\) is set by the worst trap of the whole tree, and the stakes may change freely as long as the strengths move with them (\(\beta_v\omega_v=\gamma_t\)). Strengthening faster (\(c<d^*\)) leaves the hierarchy, with positive probability, in a worse well of depth greater than \(c\), from a start inside it (Hajek's converse); wells of depth at most \(c\) are still left.

*Checks* (CONSISTENCY_CHECK). A path of nine designs with \(d^*=1.7\), started in the worse well, \(10^6\) exact steps: with \(c=d^*/2\) the worse well keeps mass 0.9283 from step \(10^3\) to \(10^6\) (change below \(10^{-3}\)); with \(c=d^*\) its mass falls 0.389, 0.234, 0.136, 0.078; with \(c=2d^*\), 0.188, 0.114, 0.068, 0.039. A nested parent (8 designs) and child (5 designs), \(\Phi=A(x)+\tfrac12(y-\lfloor x/2\rfloor)^2\), worse Nash point of depth \(d^*=1.8\), stakes varying in time and strengths matched: the kernel built from the parties' own costs equals Metropolis on \(\Phi\) to \(3.3\times10^{-16}\) over 200 random draws of \(\gamma\), stakes and clocks; after \(2\times10^5\) steps the worse side keeps 0.844 at \(c=d^*/2\) against 0.216 at \(c=2d^*\). These finite-time masses are not fixed by Hajek's asymptotic theorem; they illustrate the direction of the split and do not check its values.

## 3. T3: tracking a world that changes (PROVED (in-model); the method KNOWN)

**Setting (T).** Finite design set \(X\), continuous time. Frozen generators \(L_t\) with rates \(q_t(x,y)\), bounded and piecewise continuous in \(t\), each irreducible and reversible with respect to \(\pi_t\propto e^{-\Psi_t}\), with \(t\mapsto\Psi_t(x)\) continuously differentiable. In the hierarchy, \(\Psi_t=\gamma_t\Phi_t\) under matched strengths at each instant (T0), with any clocks, any stakes, and own terms \(F_u(\cdot;t)\) that move with the world. Write \(\mathcal E_t(f,g)=\tfrac12\sum_{x,y}\pi_t(x)q_t(x,y)(f(y)-f(x))(g(y)-g(x))\), \(\alpha_t\) for the log-Sobolev constant (\(\mathcal E_t(g,g)\ge\alpha_t\,\mathrm{Ent}_{\pi_t}(g^2)\), the normalization of Diaconis & Saloff-Coste 1996), \(\nu_t=\max_x\partial_t\Psi_t(x)-\min_x\partial_t\Psi_t(x)\), and \(\rho_t\) for the distribution of the chain.

**Theorem T3.** (a) For all \(t\ge0\),
\[
\sqrt{\mathrm{KL}(\rho_t\|\pi_t)}\le e^{-2\int_0^t\alpha_r dr}\sqrt{\mathrm{KL}(\rho_0\|\pi_0)}+\int_0^te^{-2\int_s^t\alpha_rdr}\,\frac{\nu_s}{2\sqrt2}\,ds,
\]
and \(\mathrm{TV}(\rho_t,\pi_t)\le\sqrt{\mathrm{KL}(\rho_t\|\pi_t)/2}\). If \(\alpha_t\ge\alpha>0\) and \(\nu_t\le\nu\), then \(\limsup_t\mathrm{TV}(\rho_t,\pi_t)\le\nu/(8\alpha)\).

(b) (The identity is integrated here; its inequality form \(\langle W\rangle-\Delta F\ge kT\,\mathrm{KL}\) is KNOWN, Vaikuntanathan & Jarzynski 2009.) With \(h_t=\rho_t/\pi_t\), \(\sigma_t=\mathcal E_t(h_t,\log h_t)\ge0\) and \(Z_t=\sum_xe^{-\Psi_t(x)}\),
\[
\int_0^t\mathbb E_{\rho_s}[\partial_s\Psi_s]\,ds+\log\frac{Z_t}{Z_0}=\mathrm{KL}(\rho_t\|\pi_t)-\mathrm{KL}(\rho_0\|\pi_0)+\int_0^t\sigma_s\,ds,
\]
and \(\sigma_t\ge4\alpha_t\,\mathrm{KL}(\rho_t\|\pi_t)\). With \(\Psi=\gamma\Phi\), \(\gamma\) constant, \(W=\int\mathbb E_\rho[\partial_s\Phi_s]ds\) and \(F=-\gamma^{-1}\log Z\), the left side is \(\gamma(W-\Delta F)\).

(c) A usable lower bound on \(\alpha_t\): \(\alpha_t\ge\lambda_t\,(1-2\pi_{\star,t})/\log(1/\pi_{\star,t}-1)\), with \(\lambda_t\) the spectral gap and \(\pi_{\star,t}=\min\pi_t<1/2\) (Diaconis & Saloff-Coste 1996, Thm A.1, by comparison with the chain that jumps straight to \(\pi\)); and \(\alpha_t\le\lambda_t/2\).

*Proof.* (a) \(\rho_t>0\) for \(t>0\) (irreducibility), so \(\mathrm{KL}_t=\sum\rho_t\log(\rho_t/\pi_t)\) is differentiable. Using \(\partial_t\rho_t=\rho_tL_t\), \(\sum_x\partial_t\rho_t(x)=0\) and \(\partial_t\log\pi_t=-(\partial_t\Psi_t-\mathbb E_{\pi_t}\partial_t\Psi_t)\):
\[
\tfrac{d}{dt}\mathrm{KL}_t=\sum_x(\rho_tL_t)(x)\log h_t(x)-\sum_x\rho_t\,\partial_t\log\pi_t=-\mathcal E_t(h_t,\log h_t)+\bigl(\mathbb E_{\rho_t}-\mathbb E_{\pi_t}\bigr)[\partial_t\Psi_t],
\]
where the first term uses reversibility (\(\sum_x(\rho L)(x)f(x)=-\mathcal E(h,f)\)). From \((a-b)(\log a-\log b)\ge4(\sqrt a-\sqrt b)^2\), \(\mathcal E(h,\log h)\ge4\mathcal E(\sqrt h,\sqrt h)\ge4\alpha\,\mathrm{Ent}_\pi(h)=4\alpha\,\mathrm{KL}\) (log-Sobolev with \(g=\sqrt h\), \(\sum\pi g^2=1\)). The second term is at most \(\nu_t\,\mathrm{TV}\le\nu_t\sqrt{\mathrm{KL}/2}\) (Pinsker). So \(\tfrac d{dt}\mathrm{KL}\le-4\alpha\mathrm{KL}+\nu\sqrt{\mathrm{KL}/2}\). For \(u_\epsilon=\sqrt{\mathrm{KL}+\epsilon}\): \(u_\epsilon'\le-2\alpha u_\epsilon+2\alpha\epsilon/u_\epsilon+\nu/(2\sqrt2)\); Grönwall and \(\epsilon\to0\) give the display. The limsup follows with \(\mathrm{TV}\le u/\sqrt2\). (b) Integrate the derivative identity: \(\int_0^t\mathbb E_{\pi_s}[\partial_s\Psi_s]ds=-\log(Z_t/Z_0)\). The lower bound on \(\sigma\) is the step above. (c) \(\mathcal E_t(f,f)\ge\lambda_t\mathrm{Var}_{\pi_t}(f)\), and \(\mathrm{Var}_\pi\) is the Dirichlet form of the chain with rates \(q(x,y)=\pi(y)\), whose log-Sobolev constant is \((1-2\pi_\star)/\log(1/\pi_\star-1)\) (DSC 1996, Thm A.1); \(\alpha\le\lambda/2\) by linearizing at \(g=1+\epsilon f\). □

**Reading.** The world may move the joint optimum, the stakes and the strength, and the hierarchy stays close to the instantaneous Boltzmann distribution as long as the world's rate of change \(\nu\) is small against the relaxation rate. With worse wells, that rate is \(\alpha\le\lambda/2\approx1/(2\,\mathbb E_{m^*}\tau)=e^{-\gamma d^*+o(\gamma)}\) (T1): a deep trap makes a hierarchy slow to follow, and the threshold is exponential in \(\gamma d^*\). With no worse well (\(d^*=0\)) the threshold is polynomial in \(\gamma\). Being behind costs entropy production at rate at least \(4\alpha\,\mathrm{KL}\); in the periodic regime of a periodic world (\(\rho\) periodic, which the chain approaches), over one period the identity reads \(\gamma\oint\mathbb E_\rho[\partial_s\Phi]\,ds=\oint\sigma\ge0\), zero iff the hierarchy is at \(\pi_t\) throughout.

**INTERPRETATION (not proved).** When \(\gamma=1/kT\) and \(\Phi\) is an energy, \(W-\Delta F\) is the dissipated work, which leaves as heat: the cost of lagging a changing world appears in the heat term \(\dot Q\) of the cost (`CORE.md:66`; the floor is `CORE.md:70`). In selection, \(\gamma\) is a selection strength, not an inverse temperature, and the identity is a statement about the selection chain; that this "selection work" is paid as physical heat is not shown.

*Relation to results on `main`.* In the linear–quadratic class the lag is exact: DS1 gives \(\overline{J-J^\star}=d/(2\beta)+\tfrac12\mathrm{Tr}[H(D_m\beta H+\gamma I)^{-1}Q]\) for an OU optimum (`theory/DRIFT_SELECTION.md:68`), and CA7 / N4 (c) give \(\tfrac12(d+\sum_i\mathrm{Tr}Q_{ii}/v_i)\) for the whole hierarchy under Brownian translation drift (`theory/COADAPTATION.md:216`, `NESTING.md:98`). T3 is the general finite-menu statement: any smooth change, a bound rather than an exact value.

*Checks* (CONSISTENCY_CHECK). The nine-design path with a tilt \(0.6\sin(\omega t)\) times a linear profile: over \(1.5\) periods, at \(\gamma=1\) (\(\lambda=0.054\)) and \(\omega=0.001,0.01,0.1,1\), and at \(\gamma=3\) (\(\lambda=0.0027\)) and \(\omega=0.0002,0.2\), the exact total variation never exceeded the bound (worst ratio 0.46), KL never exceeded its bound, and \(\sigma\ge4\alpha\,\mathrm{KL}\) held at every step with \(\alpha\) from (c). In the adiabatic runs the bound is informative: max TV 0.0027 against an end bound of 0.012 (\(\gamma=1\), \(\omega=0.001\)). The identity (b) held to a relative \(1.9\times10^{-5}\) (time step). The nested parent–child chain (clocks 1 and 5) with the child's target moving as \(0.8\sin(\omega t)\), \(\omega=0.003,0.03,0.3\): the bound held, worst ratio 0.19.

## 4. T4: when the world outruns the hierarchy (PROVED (in-model))

**Theorem T4.** In setting (T) without reversibility, let \(\bar q=\sup_{t,x}\sum_{y\ne x}q_t(x,y)\). Then (a) \(\mathrm{TV}(\rho_s,\rho_t)\le\bar q\,|t-s|\); (b) for every \(s<t\),
\[
\mathrm{TV}(\rho_s,\pi_s)+\mathrm{TV}(\rho_t,\pi_t)\ge\mathrm{TV}(\pi_s,\pi_t)-\bar q\,(t-s),
\]
so at one end of the window the lag is at least \(\tfrac12[\mathrm{TV}(\pi_s,\pi_t)-\bar q(t-s)]\). (c) For the hierarchy with edge-rule logit or Metropolis revision and per-edge clocks (CA-E: every edge of party \(v\)'s move graph carries clock \(u_v\)), \(\bar q\le\sum_vu_v\delta_v\), with \(\delta_v\) the largest degree of party \(v\)'s move graph; when party \(v\) instead fires at total rate \(u_v\) and proposes one neighbour (the convention of setting (A)), \(\bar q\le\sum_vu_v\).

*Proof.* (a) \(\|\rho L\|_1\le\sum_x\rho(x)\sum_y|L(x,y)|\le2\bar q\), so \(\tfrac{d}{dt}\) of \(\tfrac12\|\rho_t-\rho_s\|_1\) is at most \(\bar q\). (b) Triangle inequality, \(\mathrm{TV}(\pi_s,\pi_t)\le\mathrm{TV}(\pi_s,\rho_s)+\mathrm{TV}(\rho_s,\rho_t)+\mathrm{TV}(\rho_t,\pi_t)\), and (a) (Lean `tv_lag_lower_bound` for the arithmetic step). (c) From \(x\), party \(v\) has at most \(\delta_v\) neighbouring moves, each attempted at rate \(u_v\) under per-edge clocks and accepted with probability at most 1, so its exit rate is at most \(u_v\delta_v\); with one proposal per firing it is at most \(u_v\). Sum over parties. □

**Reading.** The whole organization's distribution changes no faster than its total exit rate \(\bar q\le\sum_vu_v\delta_v\) (the clocks times the move-graph degrees; the clock sum when each firing proposes one move). If the world swings the Gibbs distribution by \(D\) (near 1 when the joint optimum jumps at strong selection) in less time than \(D/\bar q\), the hierarchy is behind by a fixed amount, whatever its structure. This is DS2's speed limit (`theory/DRIFT_SELECTION.md:120`) for any finite matched hierarchy. With worse wells the real limit is much slower: the T3 runs at \(\gamma=3\), \(\omega=0.2\) (fast against \(\lambda=0.0027\), slow against \(\bar q=2\)) lag by up to TV 0.29, where T4 gives nothing. A lower bound at rate \(e^{-\gamma d^*}\) is not shown yet (§5).

*Check* (CONSISTENCY_CHECK). Tilt amplitude 3, \(\omega=40\), \(\gamma=1\): the observed total exit rate equals the per-edge bound \(u\delta=1\cdot2=2\), the distribution's speed never exceeded \(\bar q=2\) (max 0.205), (b) held on every half-period window, and its best window forces a lag of at least 0.371 (observed maximum 0.593).

## 5. What is not shown yet

1. **Mismatched strengths that change in time.** The frozen generator is then not reversible (Theorem N item 4), \(\pi_t\) is not a Boltzmann distribution, and T3's entropy step needs a different reference distribution. Next step: T3 for non-reversible frozen generators with the log-Sobolev constant of the additive symmetrization, tested on the C1 mismatch example (`NESTING.md:108`) with a moving target.
2. **A lag lower bound sharpened by the barrier.** T4 uses the total clock rate; the T3 runs show lags set by \(e^{-\gamma d^*}\). Next step: a bottleneck (capacity) bound across the saddle cut, compared on the nine-design path at \(\gamma=3\).
3. **T3 on continuous menus outside the linear–quadratic class.** On a compact set the proof goes through with \(\nu\) the oscillation of \(\partial_t\Psi_t\); on \(\mathbb R^d\) with an unbounded \(\partial_t\Psi_t\) (a moving quadratic) a weighted bound is needed. DS1 and CA7 cover the quadratic case exactly. Next step: replace \(\nu\,\mathrm{TV}\) by \(\sqrt{\mathrm{Var}_\pi(\partial_t\Psi)}\sqrt{\chi^2}\) and close the inequality in \(\chi^2\).
4. **Finite-time annealing in the hierarchy.** T2 is asymptotic. Next step: Catoni's finite-horizon rates applied to the tree, with \(d^*\) computed level by level.
5. **Escape from a worse point that is a saddle of the joint dynamics but a Nash point** (degenerate cases outside (E2)), and the sharp discrete prefactor. Next step: the capacity formula of Bovier and coauthors on the menu graph.
6. **A real swarm.** As in `NESTING.md` §10 item 7 and `theory/applications/README.md` (hall monitor section; the full measurement is in the archived note `archive/applications/HALL_MONITOR_2026-11-28.md`); T1 and T4 add two measurable time scales (dwell time at a worse point against \(e^{\gamma H}\); lag against the total exit rate \(\bar q\le\sum_vu_v\delta_v\)).

## 6. Prior art (searched 28 November 2026) and odds

| Piece | Source | DOI (all resolve, `checks/crossref_time.out`) |
|---|---|---|
| Rate theory, escape over a barrier | Kramers 1940; Hänggi, Talkner & Borkovec 1990 (review) | 10.1016/S0031-8914(40)90098-2, 10.1103/RevModPhys.62.251 |
| Sharp Eyring–Kramers formula, exit times | Bovier, Eckhoff, Gayrard & Klein 2004 | 10.4171/JEMS/14 |
| Small eigenvalues = inverse escape times | Bovier, Gayrard & Klein 2005 | 10.4171/JEMS/22 |
| Large deviations, depth, exit from cycles (diffusions and finite chains) | Freidlin & Wentzell 2012 (3rd ed.); Catoni 1992 | 10.1007/978-3-642-25847-3, 10.1214/aop/1176989682 |
| Annealing: the iff for finite chains | Hajek 1988 | 10.1287/moor.13.2.311 |
| Annealing in continuous space; spectral gap asymptotics | Holley & Stroock 1988; Holley, Kusuoka & Stroock 1989; Chiang, Hwang & Sheu 1987 | 10.1007/BF01224127, 10.1016/0022-1236(89)90023-2, 10.1137/0325042 |
| Log-Sobolev constants of finite chains | Diaconis & Saloff-Coste 1996 | 10.1214/aoap/1034968224 |
| Log-Sobolev in multi-well landscapes | Menz & Schlichting 2014 | 10.1214/14-aop908 |
| Dissipation and lag | Vaikuntanathan & Jarzynski 2009; Sivak & Crooks 2012 (slow driving) | 10.1209/0295-5075/87/60005, 10.1103/PhysRevLett.108.190602 |
| Laplace concentration (N2b) | Hwang 1980 | 10.1214/aop/1176994579 |

**What is new here.** Nothing in T1 or T2 is new mathematics: they are cited theorems placed on the hierarchy, with two in-repo steps (the clocks enter the prefactor and leave the exponent, by a linear change of coordinates; matched time-varying stakes drop out of the annealing chain, Lemma T2a). T3 (a) is the standard relative-entropy method for time-inhomogeneous chains; I did not find it stated with the oscillation of \(\partial_t\Psi\) and the DSC constant, but the method is textbook. T4 is elementary. Odds that an expert reads any of T1–T4 as a new theorem: under 5%. The use is scope: N2b's long-run statement now carries its time scale, and the nesting results carry a statement for worlds, stakes and strengths that change.

## 7. Checks and reproduction

| Check | Label | Outcome (`checks/time_checks.out`) |
|---|---|---|
| T1_1d_ratio_to_1, T1_1d_exponent | CONSISTENCY_CHECK | OK, ratio 1.0074 at \(\gamma=64\); exponent 0.716896 vs 0.717136 |
| T1_gap_times_tau | CONSISTENCY_CHECK | OK, 1.00012 at \(\gamma=16\) |
| T1_2d_ratio, T1_2d_clock_prefactor | CONSISTENCY_CHECK | OK, worst \(\lvert\text{ratio}-1\rvert=0.036\) at \(\gamma=18\); 9.53 vs 9.58 |
| T2_depth, T2_path_hajek_split | CONSISTENCY_CHECK | OK |
| T2_nested_matched_is_annealing_on_phi, T2_nested_split | CONSISTENCY_CHECK | OK, \(3.3\times10^{-16}\); 0.844 vs 0.216 |
| T3_adiabatic_bound_holds, T3_dissipation_lag_identity, T3_nested_bound_holds | CONSISTENCY_CHECK | OK, OK (\(1.9\times10^{-5}\)), OK |
| T4_speed_limit, T4_bound_bites, T4_qbar_per_edge_clock_bound, T4_nested_qbar_per_edge_clock_bound | CONSISTENCY_CHECK | OK, lower bound 0.371; \(\bar q=2\le u\delta=2\); nested \(\bar q=8.84\le\sum_vu_v\delta_v=12\), above the clock sum 6 |

FAILS 0. Reproduce: `nice -n 19 python3 theory/nesting-2026-11-28/checks/time_checks.py` (about one minute, one thread; output equals `checks/time_checks.out`); `toy` as the first argument gives `checks/time_toy.out`. Lean: `formal/lean/GTAO/NestingTime.lean` (`log_schedule_summable_iff`, `log_schedule_sum_diverges_iff`, `tv_lag_lower_bound`), compiled with `lake env lean` from `/tmp/gtao-lean/formal/lean`; axioms in `checks/lean_axioms_time.out` are `propext`, `Classical.choice`, `Quot.sound`; not imported by `GTAO.lean`, like `Nesting.lean`. The theorems T1–T4 themselves are not formalized.

## 8. Status

- T0, Lemma T2a, T3 (a), (c), T4: PROVED (in-model); independently read (PASS, 29 Nov 2026) and merged in [PR #323](https://github.com/Chad-Mitchell/theory-of-adaptive-organization/pull/323).
- T1, T2, T3 (b): KNOWN, credited, applied to the hierarchy.
- The reading of T3 (b) as heat in the cost: INTERPRETATION.
- Open: §5.
- This page is not a test of the hypothesis sentence and changes no locked file, bar or status of CX1, CX2, CT31, CT32 or CT34.
