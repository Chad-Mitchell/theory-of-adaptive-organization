# Derivation: the two-way chain of stores at a fixed cutoff

*Saturday 28 November 2026 (America/New_York). Written after the lock (`PREREG.md`, sha256 and lock commit in `LOCK.txt`). Checks: `checks/twoway_checks.py`, output `checks/twoway_checks.out` and `checks/zeta_table.csv` (nice 19, one thread per process, about 3 minutes); post-lock diagnostics `checks/diag_limit.py`, `checks/diag_limit.out`. Lean: `lean/TwoWay.lean`. Same-agent work, no independent read yet. Deviations: none (`DEVIATIONS.md` has no lines).*

## 0. Symbols and units

Everything is as in `PREREG.md` section 1; the table repeats what the formulas below use.

| Symbol | Meaning | Unit |
|---|---|---|
| \(x_k,\ y_k=\dot x_k\) | level and flow of store \(k=1..n\) | \(z\), \(z\,\mathrm{s}^{-1}\) |
| \(\kappa\) | exchange stiffness (two-way pull between neighbours) | \(\mathrm{s}^{-2}\) |
| \(R=2\sqrt\kappa\) | cutoff: edge of the open-loop band | \(\mathrm{s}^{-1}\) |
| \(\lambda_j=4\kappa\sin^2\frac{j\pi}{2(n+1)}\) | open-loop mode, \(\omega_j=\sqrt{\lambda_j}<R\) | \(\mathrm{s}^{-2}\) |
| \(u\) | actuation | \(z\,\mathrm{s}^{-2}\) |
| \(r,\ w,\ p\) | drag price of \(u\); stake on level; price on flow | \(\mathrm{J\,s^3\,z^{-2}}\), \(\mathrm{J\,s^{-1}\,z^{-2}}\), \(\mathrm{J\,s\,z^{-2}}\) |
| \(c_0=\sqrt{w/r}\) | stake-to-drag ratio | \(\mathrm{s}^{-2}\) |
| \(\eta=c_0/R^2\), \(\theta=w/(r\kappa^2)=16\eta^2\), \(\pi_p=p/(rR)\) | dimensionless groups | 1 |
| \(P,\ K=r^{-1}B^\top P\) | stabilizing Riccati solution; gain | |
| \(s_i,\ \zeta_i=-\mathrm{Re}\,s_i/|s_i|,\ a_i=-\mathrm{Re}\,s_i\) | closed-loop pole, damping ratio, decay rate | \(\mathrm{s}^{-1}\), 1, \(\mathrm{s}^{-1}\) |

The cost rate is \(J=r\,\mathbb E\|u\|^2+w\,\mathbb E\sum x_k^2+p\,\mathbb E\sum y_k^2\) (arms D, E; arm F: \(w\,\mathbb E x_1^2\) alone, \(p=0\)): drag heat plus stake, the long-run \(J\) of `CORE.md:27`, with the ruin cap slack and sensing free (S-INFO, `theory/osc-structure-2026-11-28/PREREG.md:23`). Dimensional check of \(c_0\): \(\sqrt{(\mathrm{J\,s^{-1}\,z^{-2}})/(\mathrm{J\,s^3\,z^{-2}})}=\mathrm{s}^{-2}\), the unit of \(\lambda\), so \(\eta\) is a pure number. \(\theta\): \(w/r\) is \(\mathrm{s}^{-4}\), \(\kappa^2\) is \(\mathrm{s}^{-4}\), so \(\theta\) is a pure number. In units \(R=1\), \(r=1\): \(\kappa=1/4\), \(c_0=\sqrt w\), \(\theta=16w\).

## 1. Arm D: every store has its own actuator and stake (bounded)

With \(B=I\) and one price triple for every store, the cost is invariant under the orthogonal change to the modes of \(L=\kappa\,\mathrm{tridiag}(-1,2,-1)\): the open-loop eigenvectors are \(v^{(j)}_k=\sin(kj\pi/(n+1))\) and \(\lambda_j=4\kappa\sin^2\frac{j\pi}{2(n+1)}\) (Lean `chain_eigen`, `chain_walls`, `chain_eig_bounds`: the shape solves the chain equation, vanishes at stores \(0\) and \(n+1\), and \(0\le\lambda_j\le4\kappa=R^2\)). The \(2n\)-state Riccati equation splits into \(n\) problems \(\ddot q=-\lambda q+u\) (the decoupling of an LQ problem by a symmetry of the plant and cost: Bamieh, Paganini and Dahleh 2002). Their Riccati equation, \(A=\begin{pmatrix}0&1\\-\lambda&0\end{pmatrix}\), \(B=(0,1)^\top\), \(Q=\mathrm{diag}(w,p)\), has the components
\[
w-2\lambda P_{12}-P_{12}^2/r=0,\qquad P_{11}-\lambda P_{22}-P_{12}P_{22}/r=0,\qquad 2P_{12}+p-P_{22}^2/r=0,
\]
satisfied by \(P_{12}=rk_1\), \(P_{22}=rk_2\), \(P_{11}=rk_2\omega^2\) with
\[
\omega^2=\sqrt{\lambda^2+c_0^2},\qquad k_1=\omega^2-\lambda,\qquad k_2=\sqrt{2k_1+p/r}
\]
(Lean `riccati_mode`: all three components vanish; `om2_sq`: \(\omega^4=\lambda^2+c_0^2\)). The gain is \(K=(k_1,k_2)\), the closed loop is \(\ddot q+k_2\dot q+\omega^2q=0\), Hurwitz because \(k_2>0\), \(\omega^2>0\) (Lean `mode_hurwitz` is the generic fact for any \(a,b>0\); that the mode's closed-loop polynomial is \(s^2+k_2s+\omega^2\) is by hand, not in Lean). At \(\lambda=0\), \(p=0\) it is #310's B2 (\(c_0=\sqrt{w/r}\), \(c_1=\sqrt{2c_0}\), \(\zeta=1/\sqrt2\), `theory/osc-structure-2026-11-28/DERIVATION.md:36`).

**Damping ratio.** \(\zeta^2=k_2^2/(4\omega^2)\), so (Lean `zeta_sq_mode`)
\[
\zeta^2(\lambda)=\tfrac12\Big(1-\frac{\lambda}{\sqrt{\lambda^2+c_0^2}}\Big)+\frac{p}{4r\sqrt{\lambda^2+c_0^2}},\qquad \zeta(\lambda)\big|_{p=0}=\sin\!\big(\tfrac12\arctan(c_0/\lambda)\big).
\]
Both terms decrease as \(\lambda\) grows, and the second increases with \(p\). So the least damped mode is the top one, \(\lambda_n=R^2\sin^2\frac{n\pi}{2(n+1)}<R^2\), and for every \(n\) and every \(p\ge0\), \(\zeta_{\min}^2(n)\ge\tfrac12\big(1-R^2/\sqrt{R^4+c_0^2}\big)\) (Lean `zeta_sq_lower` and `armD_uniform`, which carry the bound over all chain modes, independent of \(n\)). In dimensionless form \(\zeta_{\min}(n)\ge\sin(\tfrac12\arctan\eta)\) at \(p=0\), and \(\zeta_{\min}(n)\downarrow\sin(\tfrac12\arctan\eta)\) as \(n\to\infty\). Values at \(R=1\): \(\eta=0.1\): 0.0498; \(\eta=1\): \(\sin(\pi/8)=0.3827\); \(\eta=10\): 0.6710 (`checks/twoway_checks.out`, \(n=128\)).

**What sends \(\zeta\) to 0 in D.** Not \(n\). For \(\eta\ll1\), \(\zeta_{\min}\approx\eta/2\): the least damped mode is the top of the band with the weakest stake relative to its stiffness. The limit \(\zeta\to0\) needs \(\eta\to0\), a vanishing stake at the cutoff. That is the vehicle-platoon ill-posedness (an LQR that penalizes relative errors alone has \(w\to0\); Jovanović and Bamieh 2005 and Bamieh, Jovanović, Mitra and Patterson 2012 found slow underdamped modes there), here with an absolute stake \(w>0\) (their suggested well-posed fix) the damping is bounded below. Two other scalings are different limits and are not the fixed-\(R\) question: (i) letting the per-store drag price grow with the chain, \(r_k=n\,r_1\) (the actuators get dearer as \(n\) grows), gives \(c_0=\sqrt{w/(nr_1)}\) and \(\zeta_{\min}\approx c_0/2\propto n^{-1/2}\) (diagnostic (6): \(\sqrt n\,\zeta_{\min}\to0.4986\) at \(n=128\), closed form and Riccati agree to \(10^{-5}\)); (ii) the continuum wave scaling \(\kappa=c^2n^2/L^2\), where \(R\to\infty\) and the modes at fixed \(j\) keep \(\zeta(\lambda_j)\) with \(\lambda_j\to(cj\pi/L)^2\) while the top modes have \(\zeta\approx c_0/(2\lambda)\to0\) (the telegraph-equation damping of short waves). The claim "bounded" is therefore for per-store (extensive) prices at fixed \(R\), and it is a statement about where the damping is bought: at each store.

## 2. Arm F: one end actuator, stake on the far store (vanishes), in closed form

One input at store \(n\) (\(B=e_n\)), output \(x_1\), \(p=0\). The transfer function is \(G(s)=x_1/u=[(s^2I+L)^{-1}]_{1n}=\kappa^{n-1}/a(s)\), because the \((1,n)\) cofactor of a tridiagonal matrix with off-diagonal entries \(-\kappa\) is \(\kappa^{n-1}\), and \(a(s)=\det(s^2I+L)=\prod_j(s^2+\lambda_j)\). With \(z=s^2\) and \(D_n=\det\) of the \(n\times n\) tridiagonal matrix with diagonal \(z+2\kappa\): \(D_n=(z+2\kappa)D_{n-1}-\kappa^2D_{n-2}\), \(D_0=1\), \(D_1=z+2\kappa\). With \(x=(z+2\kappa)/(2\kappa)\) this is the Chebyshev recurrence \(U_n=2xU_{n-1}-U_{n-2}\), so \(a(s)=\kappa^nU_n(x)\). For a plant \(b/a\) and cost \(r u^2+w y^2\) the closed-loop polynomial satisfies the return-difference identity \(p(s)p(-s)=a(s)a(-s)+(w/r)\,b(s)b(-s)\) (Kalman 1964; the symmetric root locus, Chang 1961; Kwakernaak 1976), and \(a(-s)=a(s)\) here, so
\[
p(s)\,p(-s)=\kappa^{2n}\big(U_n(x)^2+\theta\big),\qquad \theta=\frac{w}{r\kappa^2}.
\]
This is the two-way counterpart of #310's \((-1)^ns^{2n}+w/r\) (`theory/osc-structure-2026-11-28/DERIVATION.md:46`). The identity was checked to \(10^{-12}\) (OW-F2: ARE poles against the left-half roots of \(U_n^2+\theta\) at 60 digits, \(n=2..48\), three settings).

Put \(x=\cos\varphi\): \(U_n=\sin((n+1)\varphi)/\sin\varphi\), \(s^2=2\kappa(x-1)=-4\kappa\sin^2(\varphi/2)\), \(s=\pm iR\sin(\varphi/2)\). The poles solve \(\sin(N\varphi)=\pm i\sqrt\theta\sin\varphi\), \(N=n+1\). Write \(\varphi=\varphi_r+i\varphi_i\), \(\varphi_i>0\):
\[
\mathrm{Re}\,s=-R\cos\tfrac{\varphi_r}{2}\sinh\tfrac{\varphi_i}{2},\qquad |\mathrm{Im}\,s|=R\sin\tfrac{\varphi_r}{2}\cosh\tfrac{\varphi_i}{2},
\]
so \(\varphi_r\) is the wave number per store and \(R\sin(\varphi_r/2)\) the lattice dispersion; the group velocity is \(v_g=\tfrac R2\cos(\varphi_r/2)\) stores per second.

**Leading order (asymptotic argument, checked numerically, not proved).** Write \(\varphi=\varphi_r+i\varphi_i\) with \(\varphi_i=O(1/N)\). Then \(\sin N\varphi=\sin(N\varphi_r)\cosh(N\varphi_i)+i\cos(N\varphi_r)\sinh(N\varphi_i)\) and \(\sin\varphi=\sin\varphi_r+O(1/N)\). The root equation \(\sin N\varphi=\pm i\sqrt\theta\sin\varphi\) then gives, at leading order, resonance \(N\varphi_r=m\pi\) and
\[
\sinh(N\varphi_i)=\sqrt\theta\,\sin\varphi_r,\qquad\text{so}\qquad \varphi_i\approx\frac{\operatorname{arcsinh}(\sqrt\theta\,\sin\varphi_r)}{N},\qquad a\approx v_g\,\frac{\operatorname{arcsinh}(\sqrt\theta\,\sin\varphi_r)}{N}.
\]
The \(O(1/N)\) corrections are not bounded here, so this is a leading-order derivation, not a proof. For \(2\sqrt\theta\sin\varphi_r\gg1\) it reduces to \(\ln(2\sqrt\theta\sin\varphi_r)/N\), and for \(\sqrt\theta\sin\varphi_r\ll1\) to \(\sqrt\theta\sin\varphi_r/N\). (An earlier version of this file stated the logarithmic form as the general leading order, from \(|\sin N\varphi|\approx\tfrac12e^{N\varphi_i}\); that holds only when \(N\varphi_i\) is large, and it is a miss logged in `process/FAILURES.md` as `TWOWAY-LOGLIMIT-1`. The independent reader found the \(\operatorname{arcsinh}\) form.) The decay rate of a fixed-frequency mode falls like \(1/N\), the transit time over \(v_g\). Mid-band (\(\varphi_r=\pi/2\)), \(\zeta_{\mathrm{mid}}\approx\varphi_i/2\), so \(N\zeta_{\mathrm{mid}}\to\tfrac12\operatorname{arcsinh}\sqrt\theta\) at every \(\theta\): derived at leading order above, and observed numerically with the exact roots of \(\sin^2N\varphi+\theta\sin^2\varphi=0\) to \(n=8191\) (own re-run of the independent reader's script `rd_arm_f_asym.py`: \(n\zeta_{\mathrm{mid}}=0.19499,0.24058,0.44063,1.04723,2.19082\) at \(\theta=0.16,0.25,1,16,1600\), against \(\tfrac12\operatorname{arcsinh}\sqrt\theta=0.19502,0.24061,0.44069,1.04736,2.19109\)). It is not proved that the limit exists. Numbers at \(R=1\) for the pole nearest \(\mathrm{Im}\,s=0.707R\) (a different pole at each \(n\), so these are not a clean sequence): \(\theta=1600\): measured \(n\zeta_{\mathrm{mid}}=2.245,2.224,2.209\) at \(n=16,32,64\) against 2.191; \(\theta=16\): 1.080, 1.065, 1.056 against 1.047; \(\theta=0.16\): 0.167, 0.180, 0.187 against 0.195 (`checks/twoway_checks.out`, OW-F3), so \(n\zeta_{\mathrm{mid}}\) at \(n=64\) is within 1% to 4% of its large-\(n\) value. Sampled exactly at \(\varphi_r=\pi/2\) (\(n=15,31,63,127\), \(\theta=16\)) the product is 0.982, 1.015, 1.031, 1.039, rising toward 1.047. The decay-rate formula in its logarithmic form against the exact poles where \(2\sqrt\theta\sin\varphi_r>1\), \(n=64,128\), \(\theta=1600\): median error 1.4% and 0.7%; \(\theta=16\): median 0.7% and 0.3%, worst 7.6% (`checks/diag_limit.out` (3)). Near the band top (\(\varphi_r\to\pi\)) \(\cos(\varphi_r/2)\to0\): the group velocity vanishes, so energy reaches the actuator slowly and \(a\) falls faster than \(1/N\). The least damped pole sits at \(|\mathrm{Im}\,s|/R=0.99971\) (\(w=1\)) and 0.99984 (\(w=100\)) at \(n=64\) (`diag_limit.out` (1)). \(\zeta_{\min}\) falls with a log-log slope of \(-2.4\) to \(-2.9\) over \(n=16..128\) (\(-2.95\) between \(n=64\) and \(128\) at \(\theta=16\)). With \(\varphi_r=\pi-\pi k/N\) the \(\cos^2(\varphi_r/2)\) factor gives \(n^{-3}\); the independent reader's exact roots (\(n\le4096\)) give slopes of \(-2.99\) to \(-3.00\) at \(\theta=0.16\) and \(16\) and \(-2.99\) at \(\theta=1600\) (between 1024 and 4096), so \(n^{-3}\) is observed asymptotically and the \(-2.4\) to \(-2.9\) is the range before it sets in. Not proved.

The limit at fixed \(R\) and fixed \(\theta\) is a lattice wave, \(\omega=R\sin(\varphi/2)\), with a dissipator at one end: the per-mode damping ratio goes to 0 like \(1/n\) in mid-band and faster at the band top. The bulk is undamped because no actuator is placed there (\(B=e_n\): the equations of stores \(1..n-1\) have no control term at any \(n\)); that is a property of the placement, not a result of \(J\). The numerical result is how the damping through the end actuator depends on \(n\). Every finite \(n\) stays hyperbolic and \(\zeta_i>0\) for all \(2n\) poles.

## 3. Arm E: one end actuator, stake on every store (vanishes; numerical)

No closed form was found. With \(B=e_n\) and \(Q=\mathrm{diag}(wI,pI)\) the poles are the stable eigenvalues of the Hamiltonian matrix, computed two ways (the Riccati solution and the Hamiltonian eigenvalues agree to \(4\times10^{-12}\), `checks/twoway_checks.out`). Results: \(\zeta_{\min}(n)\) falls with a log-log slope of \(-1.75\) to \(-1.98\) (\(n=16..128\); \(-1.99\) between 64 and 128 at \(w\ge1\)); the least damped pole is at \(|\mathrm{Im}\,s|/R=0.99991\) at \(n=128\) (the band top), \(\zeta_{\min}\) and \(a_{\min}\) agree to 4 digits there (\(\zeta=a/|s|\), \(|s|\approx R\)). At \(w\ge1\) \(\zeta_{\min}\) is insensitive to \(w\) and \(p\) (\(n=16\): 0.004747, 0.004761, 0.004776 across \(w=1\) with \(p=0,1\) and \(w=100\)): the optimal loop already acts as a strong absorber, and the geometry (transit time and the vanishing group velocity at the band top) sets the damping. Letting the per-store stake fall as \(w_k=1/n\) (a fixed total stake) gives \(\zeta_{\min}=0.00424,0.00028,0.00007\) at \(n=16,64,128\): the same fall (`checks/diag_limit.out` (6)). The mid-band product \(n\zeta_{\mathrm{mid}}\) in E is 1.0 to 1.4 and still rising slowly at \(n=64\) (ratio 64/16 up to 1.84 at \(w=0.01\)), against F where it is within a few percent of its large-\(n\) value; the E collapse of \(n\,a\) against frequency between \(n=64\) and \(128\) moves by about 15% (`checks/diag_limit.out` (2)), so a limiting curve exists but E is not converged at \(n=128\). Whether E's mid-band limit is finite is not shown yet.

The J-optimal full-state feedback is not the cause of the vanishing: a plain end dashpot \(u=-c\,y_n\), scanned over \(c\), reaches a best \(\zeta_{\min}\) of \(2.8\times10^{-4}\) at \(n=16\), seventeen times lower than the J-optimal 0.00475 (`diag_limit.out` (5)); the J-optimal loop does better and still falls like \(n^{-2}\).

## 4. Against the one-way chain of #310

| | one-way chain (#310) | two-way chain, arms E, F |
|---|---|---|
| least damping | \(\zeta_n=\sin(\pi/2n)\approx\pi/2n\) at fixed \(R\) | \(\zeta_{\min}\sim n^{-2}\) (E), \(n^{-3}\) (F), band top; mid-band \(\sim1/n\) |
| what travels | a one-way signal, a delay line \(\partial_tX=\partial_\xi X\); DC delay \(1/(R\sin(\pi/2n))\) | waves both ways at \(v_g=\tfrac R2\cos(\varphi/2)\), reflected at the wall, absorbed at the actuator |
| limit object | ideal low-pass with delay \(\propto n\) (open miss for a conservative swing) | a lattice wave with one dissipator, bulk undamped by placement |
| closed form | Butterworth, \(|p|^2=\nu^{2n}+w/r\) | \(p\tilde p=\kappa^{2n}(U_n^2+\theta)\) (F) |

At \(n=16\): \(\sin(\pi/32)=0.0980\) against F's \(\zeta_{\min}=0.0017\) (\(\theta=16\)): the two-way chain with an end actuator is far less damped at its worst mode than the one-way chain, because a two-way chain traps the wave between the wall and the actuator, while a one-way chain passes it along once. With an actuator at every store (arm D) the worst mode is 0.38 at the same stake and there is no \(n\)-dependence.

## 5. Assumptions and limits

Linear-Gaussian, full free state (S-INFO), drag heat quadratic in \(u\), ruin cap slack, Dirichlet ends, unit inertia, identical springs, per-store (extensive) prices held fixed as \(n\) grows. Heat of information and clock heat are not charged; as in #310 they would add dissipation and are not argued here to create a restoring term. Where the actuators sit is a design input of the class; the cost does not choose it here. Nothing here bears on quantum theory, gravity or any force; no real system is tested.
