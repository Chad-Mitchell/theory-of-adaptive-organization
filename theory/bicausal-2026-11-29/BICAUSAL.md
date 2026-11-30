# BICAUSAL, paper step: one two-way pair, its two-bath heat account, the design-level response, and a finite-capacity boundary

*Sunday 29 November 2026 (America/New_York). Branch `bicausal-2026-11-29`, from `main` `24f9d5d`. Work order: the BICAUSAL row of the README's ranked gaps (`README.md:80`); the STOP-COPY row (`README.md:81`) is folded in here as worked cases (§6). Paper work: closed forms, a proof assembled from results already on `main`, and local numerical checks at named points. No test is locked or scored here, and no real-world data is used. `THEORY.md`, `CORE.md` and every locked blob are unchanged, and T61's fixed-noise statements (`theory/FEEDBACK_FLOOR_2026-11-23.md` §5) are left as they are.*

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

(Byte for byte from `CORE.md:7`.) Labels: **KNOWN** is published and credited; **PROVED (in-model)** is proved inside the stated model here or in the cited note; **PAPER** is a value from a closed form or a local check at a named point. Nothing here gives \(\hbar\), \(c\) or \(G\), and nothing here derives general relativity, quantum mechanics, holography or a force.

## 0. Bottom line

1. **The pair.** One linear bipartite pair (class BL, §1) covers the world-and-memory model W2 of the two-route prereg and the two judges of STOP-COPY. Its two bath heats, its entropy production and both information flows have closed forms, and each carries a factor of one number, the stationary current \(\kappa=T_Xk_M-T_Mk_X\), so all vanish together (Proposition BL-H, §2). Each bath pays at least its temperature times its own information flow. These are KNOWN results (Horowitz and Esposito 2014; Horowitz and Sandberg 2014; Loos and Klapp 2020), re-derived here in closed form for BL.
2. **The boundary.** If the net learning rate across the cut is capped by a capacity \(C\), the total heat of the pair is at least \(-\lvert T_X-T_M\rvert C\) (Proposition BL-C). This is a two-line consequence of the KNOWN per-bath inequalities. The capacity bounds a flow, not a stock: a frozen record is not capped, and no area cap on frozen stock is claimed.
3. **Three design-level results, kept apart.** CA1's rate ratio (reversibility iff a \(\beta\)-scaled exact potential), COAD-F3's copy gain (in BL, a stationary state exists iff \(gc<1\)), and COAD-F4's delayed push-back (in BL with a delayed read, every delay is stable iff \(-1\le gc<1\); for \(gc<-1\) the first unstable delay tends to the Hayes bound of COAD-F4 in the limit of a fast memory, and is not monotone in the memory's speed on the way) are stated separately in §3.
4. **When they are one object.** Under time-scale separation, a stationary state at every reachable design (\(-1\le gc<1\), or \(gc<-1\) and \(\tau<\tau_c\)), a capacity-restricted design graph that stays connected, and, on an unbounded design set, a confining potential, the design chain is reversible, with \(\pi\propto e^{-\Psi}\) for the same \(\Psi\) whatever the clocks, **iff** the \(\beta\)-scaled design game is an exact potential; that is what "one object" means here (Proposition BL-ONE, §4; CA1 applied to BL).
5. **When they are not.** BA-T1 is one counterexample (own-party costs; no weighted potential on any open set). A second one is new here: with unequal temperatures and a shared cost the potential exists, but the cost falls without bound as both speeds grow, so there is no Boltzmann form on the unbounded design set; a finite capacity restores a lower bound (§5).
6. **STOP-COPY, folded in (§6).** Unequal temperatures force the direction: the hotter judge copies more. The no-heat rival R1 (rational inattention) sits on the zero-current line and gives the same direction, so the direction does not tell the two apart; the heat-priced size is set by the box. A read that disturbs the read state, applied to both judges, leaves the cost exchange-symmetric, so it names no judge as the copier. A one-sided delay is the one window where the optima found so far have different sizes, of the same sign: at \(\gamma_{\rm cap}\tau=0.3\) the heat-priced local minimum on the cap has \(s\approx-0.022\) against R1's global \(s\approx-0.149\); whether the two costs differ is not shown yet. Both optima nearly stop copying there (copy level about 0.003 heat-priced and 0.0008 for R1, against 0.730 with no delay), so \(s\) is a ratio of small copy rates. No test is locked here.

## 1. The pair, the noise, the boundary, and the update rule

**Class BL.** State \((x,y)\), world \(x\) and memory \(y\), each coordinate with its own bath, unit mobility and Einstein temperature:

\[dx=-a\,(x-g\,y)\,dt+\sqrt{2T_X}\,dW_x,\qquad dy=-b\,(y-c\,x)\,dt+\sqrt{2T_M}\,dW_y,\]

with independent noises (bipartite: the two do not jump together, `theory/FEEDBACK_FLOOR_2026-11-23.md:43`). Write \(k_X=ag\) and \(k_M=bc\) for the two copy rates. Heat into bath \(i\) is the Sekimoto heat \(\dot Q_i=\mathbb E[f_i^2]+T_i\,\mathbb E[\partial_if_i]\) (Stratonovich, unit mobility).

- **W2** of `theory/two-route-2026-11-25/PREREG.md:53-62` is BL with \(T_X=D\), \(T_M=D_M\), \(b=\gamma\). At \(g=0\) it is T61's passive plant at fixed noise (A-C1, `theory/two-route-2026-11-25/RESULTS.md:11`).
- **The two judges** of `theory/stop-copying-2026-11-25/PREREG.md:27-37` are BL with judge A as \(x\) (\(a=\gamma_A\), \(g=c_A\), \(T_X=T_A\)) and judge B as \(y\) (\(b=\gamma_B\), \(c=c_B\), \(T_M=T_B\)); each judge is the other's whole world.

**Fixed noise.** \(T_X\) and \(T_M\) do not depend on any design. A design that changes a noise intensity is the CL11 lever (`README.md:84`), outside BL.

**Finite boundary capacity.** The cut between \(x\) and \(y\) is the boundary. Its capacity is a cap on the net learning rate across it, \(\lvert l_M\rvert\le C\) in nats per unit time (`theory/two-route-2026-11-25/PREREG.md:65`). In the STOP-COPY box the speed cap \(\ln\gamma\le5\) plays this part (`theory/stop-copying-2026-11-25/PREREG.md:33`): at fixed copy levels the learning rate grows in proportion to the speeds (§2).

**Update rule.** The designs \((a,g)\) of the world and \((b,c)\) of the memory move by the CA1 substitution chain (`theory/COADAPTATION.md:11-22`, `:49`, `:53`): party \(i\)'s move from design \(\theta_i\) to \(\theta_i'\) and back has rate ratio \(e^{-\beta_i[J_i(\theta_i',\theta_{-i})-J_i(\theta_i,\theta_{-i})]}\), on clocks slower than the state relaxation by a factor \(\varepsilon\) (`theory/two-route-2026-11-25/PREREG.md:67`). Each \(J_i\) is read off the stationary state of BL at the current designs.

## 2. The two-bath account (Proposition BL-H)

**Proposition BL-H (closed forms; KNOWN in general, re-derived here for BL; checked by `checks/bl_closed_forms.py`).** BL has a stationary state iff \(gc<1\) (drift-matrix determinant \(ab(1-gc)\), trace \(a+b>0\)). There, with \(\kappa=T_Xk_M-T_Mk_X\):

\[\dot Q_X=-\frac{k_X\,\kappa}{a+b},\qquad \dot Q_M=+\frac{k_M\,\kappa}{a+b},\qquad \dot\Sigma=\frac{\dot Q_X}{T_X}+\frac{\dot Q_M}{T_M}=\frac{\kappa^2}{T_XT_M\,(a+b)}\ \ge 0,\]

\[l_M=\frac{\kappa\,(T_Ma^2g+T_Xb^2c)}{T_M^2a^2g^2+T_MT_X(a+b)^2-2T_MT_Xabcg+T_X^2b^2c^2},\qquad l_X=-l_M,\]

where \(l_M=\int J_y\,\partial_y\ln p(x\mid y)\) is the information flow of the memory's own motion (`theory/FEEDBACK_FLOOR_2026-11-23.md:61`). Each bath pays at least its own flow,

\[\frac{\dot Q_M}{T_M}-l_M\ge0,\qquad \frac{\dot Q_X}{T_X}-l_X\ge0,\]

and each gap equals \(\kappa^2\) times a positive factor on the stable set (`checks/bl_closed_forms.out`), so both hold with equality exactly on the zero-current line \(\kappa=0\), the joint-equilibrium condition \(agD_M=\gamma cD\) of A-C4 (`theory/two-route-2026-11-25/PREREG_2.md:14`).

This is the symmetric entropy production on both baths that the work order asks for: the same formula charges both sides, and neither side is the exogenous one. Three readings:

- **The one-way limit is T61, unchanged.** At \(g=0\): \(\dot Q_X=0\) and \(\dot Q_M=T_Xb^2c^2/(a+b)\). At the logged W2 design (\(a=T=1\), \(b=6.884105\), \(c=0.592273\)) the closed form gives \(\dot Q_M=2.108562\) at \(g=0\) and \(1.849987\) at \(g=0.5\), the values in `theory/two-route-2026-11-25/DEVIATIONS.md:10-11`, and learning rate \(1.4526\) (`RESULTS.md:18` logs about 1.453).
- **Where the A-T2 miss came from.** A responding world (\(g>0\)) moves heat between the baths: \(\dot Q_X\) has the sign of \(-\kappa\) and goes negative when the memory copies harder than the world (\(\kappa>0\)), which is the shift seen in the A-T2 run (`theory/two-route-2026-11-25/RESULTS.md:18`). The RI correction (\(\rho_{\rm RI}=0.877\), `DEVIATIONS.md:12`) is the same closed form at RI's held design.
- **Prior art.** The two-subsystem split of entropy production into per-bath heats and information flows, with each flow bounding that side, is KNOWN for bipartite jump processes (Horowitz and Esposito 2014, *Phys. Rev. X* 4:031015, doi 10.1103/PhysRevX.4.031015, eqs. (10)–(11); Hartich, Barato and Seifert 2014, doi 10.1088/1742-5468/2014/02/P02016) and for additive-noise diffusions (Horowitz and Sandberg 2014, *New J. Phys.* 16:125007, doi 10.1088/1367-2630/16/12/125007). That non-reciprocal linear coupling alone drives a steady heat flow, can draw heat from one bath, and comes with a nonzero information flow is KNOWN (Loos and Klapp 2020, *New J. Phys.* 22:123051, doi 10.1088/1367-2630/abcc1e). What is written here is the closed form for BL in the repository's variables.

**Proposition BL-C (finite capacity bounds the two-bath engine; an immediate corollary of the KNOWN per-bath inequalities).** For any bipartite pair in a steady state for which the per-bath inequalities \(\dot Q_i\ge T_il_i\) and \(l_X=-l_M\) hold (bipartite jump processes and additive-noise diffusions, as credited above),

\[\dot Q_X+\dot Q_M\ \ge\ (T_M-T_X)\,l_M\ \ge\ -\lvert T_X-T_M\rvert\,\lvert l_M\rvert,\]

so under a boundary capacity \(\lvert l_M\rvert\le C\) the total heat is at least \(-\lvert T_X-T_M\rvert C\). *Proof.* Add \(\dot Q_M\ge T_Ml_M\) and \(\dot Q_X\ge T_Xl_X=-T_Xl_M\). ∎ At equal temperatures it reduces to \(\dot Q_X+\dot Q_M\ge0\). In BL the bound appears tight: over random stable designs the largest engine output seen is \(0.9973\) of it in 20,000 draws and \(0.9998\) in a further 200,000 (`checks/bl_checks.out`, lines 2 and 16). The cap is on a rate. A record of a frozen world has \(l_M=0\) and is not capped (`CORE.md:78`, `:104`); nothing here is an area cap on stored information.

## 3. The design-level results, kept separate

- **CA1, the rate ratio.** Under CA-A, CA-B, CA-C and CA-E on connected move graphs, the joint design chain is reversible iff the game with costs \(\beta_iJ_i\) is an exact potential game, and then \(\pi\propto e^{-\Psi}\) whatever the clocks (`theory/COADAPTATION.md:53`; corollary CA1a for weighted potentials, `:59`). This is a statement about reversibility and the Boltzmann form, not about settling (`process/FAILURES.md`, `SETTLE-WORD-1`).
- **COAD-F3, the copy gain.** In COADAPTATION's state-level model a world that copies the design with gain \(g\) gives a potential that is a saddle for \(g>1\), and runs away (`theory/COADAPTATION.md:251`). In BL the same line is the determinant \(ab(1-gc)\): for \(gc\ge1\) there is no stationary state, so the two-bath account of §2 has no value (A-C2, `theory/two-route-2026-11-25/RESULTS.md:12`). This copy gain is a drift target, not a noise intensity; it is not CL11.
- **COAD-F4, delayed push-back.** \(\dot x=-k(x(t)-g\,x(t-\tau))\) with \(g<-1\) is stable iff \(k\tau<\arccos(1/g)/\sqrt{g^2-1}\) (Hayes 1950, *J. London Math. Soc.* s1-25:226, doi 10.1112/jlms/s1-25.3.226; `theory/COADAPTATION.md:252`). In BL with a delayed read, \(dy=-b(y-c\,x(t-\tau))\,dt+\dots\), the characteristic equation is \((s+a)(s+b)=ab\,gc\,e^{-s\tau}\). On the imaginary axis the left side has modulus at least \(ab\), with equality only at \(\omega=0\), where the right side is \(ab\,gc\); so **every delay is stable iff \(-1\le gc<1\)** (at \(gc=-1\) the one touching point gives \(ab=-ab\), no root; noiseless Euler runs at \(gc=-1\), \(a\tau=2,5,20\), \(b=1,10\) all decay, `checks/bl_checks.out`, lines 17-23). For \(gc<-1\) (push-back) the first unstable delay \(\tau_c(b)\) solves \((a^2+\omega^2)(b^2+\omega^2)=a^2b^2(gc)^2\), \(\omega\tau_c=\pi-\arctan(\omega/a)-\arctan(\omega/b)\); as \(b\to\infty\) (the memory slaved to its delayed read, \(y=c\,x(t-\tau)\)) it tends to F4's Hayes bound with \(k=a\) and gain \(gc\), but only in that limit: \(\tau_c\) is not monotone in \(b\). At \(gc=-2\), \(a\tau_c=1.5708,\ 1.1383,\ 1.1995,\ 1.2091\) at \(b=1,10,100,10^4\), against Hayes \(1.2092\); an Euler run at \(b=10\) decays at \(0.8\tau_c\) and grows at \(1.2\tau_c\) (`checks/bl_checks.out`, lines 12-15). So F4 is the push-back corner \(gc<-1\) of one delayed BL, and the STOP-COPY delay (§6.3), with \(0\le gc<1\), is the stable corner of the same object.

## 4. Conditions for one object (Proposition BL-ONE)

"One object" sharpens the reading of `theory/two-route-2026-11-25/PREREG.md:73` to what CA1 proves: the joint design chain is reversible, with \(\pi\propto e^{-\Psi}\) for one potential \(\Psi\) on designs, the same whatever the clocks, whose value at each design is built from the stationary two-bath heats and task losses of §2.

**Proposition BL-ONE (PROVED (in-model), from CA1; not formalized in Lean).** Take designs on finite or countable grids, the update rule of §1, and party costs \(J_i\) that are functions of the stationary heats and losses of BL. Assume

- **S1** time-scale separation: each design move sees the stationary state at the current designs (the limit \(\varepsilon\to0\));
- **S3** confinement of the state: every reachable design has \(gc<1\) (F3);
- **S4** with a delayed read, every reachable design has \(-1\le gc<1\), or \(gc<-1\) and \(\tau<\tau_c\) (F4, §3);
- **S5** the designs allowed by the capacity, \(\lvert l_M\rvert\le C\), form a connected design graph, so the restricted joint chain is irreducible.

Then the design chain is reversible, with \(\pi\propto e^{-\Psi}\) for the same \(\Psi\) whatever the clocks (one object), **iff**

- **S2** the game with costs \(\beta_iJ_i\), restricted to the allowed designs, is an exact potential game; then \(\Psi\) is its potential, whatever the clocks.

On an unbounded design set add **S6**: \(e^{-\Psi}\) is integrable (the confinement assumption of CA1b, `theory/COADAPTATION.md:63`).

*Proof.* Under S1, S3 and S4 each \(J_i\) is a well-defined function on the reachable designs; without S3 or S4 there is no stationary state at some design, and the account is not defined there (F3, F4). Under S5 the restricted chain is irreducible, with a unique stationary distribution once one exists (S6 on a countable set). CA1's criterion is Kolmogorov's: reversibility iff the \(\beta\)-scaled cost differences sum to zero around every cycle of the move graph (`theory/COADAPTATION.md:53`, `:59`); applied to the restricted graph it gives reversibility, with \(\pi\propto e^{-\Psi}\), iff S2. On an unbounded set the Boltzmann form exists iff S6. ∎

Three remarks. First, S5 replaces the earlier "finite capacity enters as a convex constraint" (`theory/two-route-2026-11-25/PREREG.md:71`): the argument needs connectivity of the allowed designs, not convexity. Second, the size of the correction at small but positive \(\varepsilon\) is not shown yet; S1 is taken as given, as BA-T1 did (`theory/bicausal-a-2026-11-27/RESULTS.md:18`). Third, a sufficient case for S2 is CA1c: if each party bears a share of one shared cost, \(J_i=s_iJ_T+h_i(\theta_{-i})\), with equal \(\beta_is_i\) (`theory/COADAPTATION.md:75`). The STOP-COPY closure \(J_{\rm tot}=J_A+J_B\) is that case with both judges selected on the sum.

## 5. Counterexamples: where they are not one object

- **CE1, own-party costs (BA-T1).** W2 with each party paying its own bath heat and loss meets S1, S3, S4 and S5 and is a weighted potential game on no open subset of its domain, with heats alone too (`theory/bicausal-a-2026-11-27/RESULTS.md:9`, `:14-18`; ledger BAT1). S2 fails: there is no one cost that both parties' selection minimizes.
- **CE2, unequal temperatures with a shared cost (new here).** S2 holds by construction (\(\Psi=\beta J_{\rm tot}\)), and S3 and S4 hold in the STOP-COPY box. Scale both speeds by \(\lambda\) at fixed copy levels: the losses scale as \(1/\lambda\) and the heats as \(\lambda\), so \(J_{\rm tot}=\lambda H(c)+L(c)/\lambda\). Whenever \(T_A\ne T_B\) some copy levels have \(H<0\) (§6.1), so \(J_{\rm tot}\to-\infty\) as \(\lambda\to\infty\) and S6 fails on the unbounded design set: there is no Boltzmann form. At \(T_A/T_B=2\), \(c_A=0.999\), \(c_B=0.749\), \(J_{\rm tot}=-5.83\) at \(\lambda=100\) and \(-623.7\) at \(\lambda=10^4\) (`checks/bl_checks.out`, lines 3-8). A finite capacity restores a lower bound, by BL-C: on the same line, the least \(J_{\rm tot}\) with \(\lvert l_B\rvert\le C\) is \(5.77\), \(-3.50\), \(-41.2\) at \(C=1,10,100\), each above \(-\lvert T_A-T_B\rvert C\) (lines 9-11). So in this case the capacity is the piece that lets the two-bath account and the design-level response be one object at all; inside a finite box the object exists, but its mode sits on the box edge (§6.1). CE2 counts heat drawn from a bath as a credit; with a nonnegative heat price per bath it changes, and that cost needs its own paper step (§7).
- **CE3, copy gain at or above one.** \(gc\ge1\): no stationary state (F3; candidate CE-b of `theory/two-route-2026-11-25/PREREG.md:75`).
- **CE4, delayed push-back past the crossing.** \(gc<-1\) and \(\tau>\tau_c\): no stationary state (F4; candidate CE-a, same line).

## 6. Worked cases: STOP-COPY, with one asymmetric ingredient

The 25 November test was a clean miss: with equal temperatures and no delay, the joint minimum stayed on the reciprocal, detailed-balance set, where both heats vanish (`theory/stop-copying-2026-11-25/RESULTS.md:22-31`; ledger WC1, WC2). In BL terms, at equal temperatures the reciprocal line \(k_A=k_B\) is the zero-current line, and \(\dot Q_A+\dot Q_B=\kappa^2/(T(a+b))\) is smallest there. The work order named three ingredients that break the symmetry (`README.md:81`). Each was worked out by calculation on 29 November, and every number below was rerun on a fresh copy of the scripts on 29 November (`checks/`; the reruns reproduced the earlier outputs byte for byte where those had finished, and completed the two that had been cut short). Signed copy index \(s=(k_A-k_B)/(k_A+k_B)\); temperature split \(d=(T_A-T_B)/(T_A+T_B)\). The rival is R1, rational inattention without heat (Sims 2003, *J. Monetary Econ.* 50:665, doi 10.1016/S0304-3932(03)00029-1), as defined for the 25 November test (`theory/stop-copying-2026-11-25/PREREG.md:65`; the R1 rival of `PREREG_2.md:17`).

### 6.1 Unequal temperatures: direction forced, the rival agrees, the box sets the size

From §2 with \(k_A=k(1+u)\), \(k_B=k(1-u)\), \(T_A=T(1+d)\), \(T_B=T(1-d)\), \(\Gamma=\gamma_A+\gamma_B\): \(\dot Q_A+\dot Q_B=-4Tk^2u(d-u)/\Gamma\), negative iff \(u\) is strictly between 0 and \(d\), and least at \(u=d/2\) (`checks/paper_temperature.out:1-5`). Wherever the heat term pays, **the hotter judge copies more and the colder judge is copied.** Between the zero-current line (\(u=d\)) and the reciprocal line (\(u=0\)) the pair runs as an engine on two baths, the Brownian gyrator (KNOWN: Filliger and Reimann 2007, *Phys. Rev. Lett.* 99:230602, doi 10.1103/PhysRevLett.99.230602).

- **The rival gives the same direction.** R1 sits on the zero-current line: \(s/d\) between 0.989 and 0.9999 at \(T_A/T_B\in\{1.5,2,3\}\), for \(\lambda\in\{0.25,1,4\}\), at every 25 November setting (`checks/paper_temperature.out`, rows `ri`). The zero-current line has the hotter judge copying more too. So the direction does not separate the heat-priced cost from R1.
- **The heat-priced size is set by the box.** With no capacity, the heat-priced cost has no minimum (CE2). Inside the box, on the speed cap, the hot judge's copy level sits on the 0.999 guard at every setting and ratio checked, with \(J_{\rm tot}<0\), and the cold judge's one-sided speed derivative has the sign that makes the cap not a KKT point (`checks/paper_temperature.out`, rows `heat`). A test there would measure the box, not the physics. No test is aimed at this ingredient.

### 6.2 A read that disturbs the read state (\(P_D>0\)): names no judge

The stand-in: judge \(i\)'s read of \(j\), at copy rate \(k_i\), heats \(j\)'s bath to \(1+\eta k_i\) (`checks/paper_pd.py`). It is a classical model of a disturbing read and claims nothing about quantum mechanics. Applied to both judges the cost is exchange-symmetric for every \(\eta\), so a broken minimum would come with its mirror image, and the label "copier" would come from the result, not the model. The heat sum is \((k_A-k_B)^2(1+\eta(k_A+k_B))/\Gamma\ge0\), zero iff \(k_A=k_B\): this ingredient pushes toward reciprocity (`checks/paper_pd.out:1`; symmetric copying stops from \(\eta=10^{-2}\) at the reference, lines 3-6). Applied to one judge it is a temperature split and returns to §6.1, with the disturbed judge copying more (`checks/paper_pd.out:2`). No test is aimed at this ingredient.

### 6.3 A one-sided read delay: the one window where the costs may separate

Judge A reads \(x_B(t-\tau)\). In BL terms \(0\le gc<1\), so every delay is stable (§3), and the delay acts through heat, not through stability: a delayed reciprocal coupling is out of equilibrium and pays heat. At the reference on the cap, the best symmetric copy level falls from 0.730 at \(\tau=0\) to 0.0030 at \(\gamma_{\rm cap}\tau=0.3\) (`checks/paper_delay_cont.out`). The heat of a time-delayed force is KNOWN to be finite and computable (Loos and Klapp 2019, *Sci. Rep.* 9:2491, doi 10.1038/s41598-019-39320-0). Moments by two routes agree to about \(10^{-11}\) in the heats and match the undelayed Lyapunov solution at \(\tau=0\) (`checks/paper_delay_chain.out`); an Euler run agrees within its sampling error (`checks/paper_delay_sim.out`).

| \(\gamma_{\rm cap}\tau\) | 0.01 | 0.1 | 0.3 | 0.5 | 1.0 |
|---|---|---|---|---|---|
| heat-priced \(s\), cap slice, local | −0.0000 | −0.0025 | −0.0223 | −0.0602 | −0.2139 |
| R1 \(s\), cap slice, local | −0.0050 | −0.0500 | −0.1491 | −0.2452 | −0.4623 |

(Setting \((w,w_x)=(10,0.5)\); `checks/paper_delay_heat.out`, `checks/paper_delay_ri.out`.) In both costs the delayed judge copies less, so the sign does not separate them; whether the size does is not shown yet. At \(\gamma_{\rm cap}\tau=0.3\):

- **heat-priced:** \(s=-0.0222\) to \(-0.0226\) at all five settings, a strict local minimum on the cap slice (Hessian eigenvalues about 38.5–39.2 and 258.4–258.5) with both inward one-sided speed derivatives positive, so a KKT point of the full four-dimensional problem (`checks/paper_delay_local.out`). Its global minimum is not computed: the box holds slower pairs, one-way designs and unequal speeds, and a distant basin with a different \(s\) is not excluded.
- **R1, global:** \(s=-0.1489\) to \(-0.1497\) at all five settings and at \(\lambda\in\{0.25,1,4\}\), with nearly every multi-start ending at the same design (`checks/rival_*.out`).

So the delay is the one ingredient where the two costs' optima found so far give different values of the same quantity: the heat-priced local minimum on the cap \(\approx-0.022\) against R1's global \(\approx-0.149\); whether the two costs differ is not shown yet. Both optima nearly stop copying at \(\gamma_{\rm cap}\tau=0.3\): copy levels about 0.003 heat-priced (0.002963, 0.003098) and 0.0008 for R1 (0.000671, 0.000907) at \((w,w_x)=(10,0.5)\) (`checks/paper_delay_local.out`, `checks/rival_w10_wx0.5_lam1.out`); the about-0.003 heat-priced figure holds at \(w=10\) (\(\approx0.0009\) at \(w=3\), \(\approx0.0088\) at \(w=30\), `checks/paper_delay_local.out`); against a best symmetric 0.730 with no delay at the reference \((10,1)\) (`checks/paper_delay_cont.out`); and the heat-priced \(J\) is only 0.13% below the no-copy design (0.275899 against 0.276256 at \((10,0.5)\), `checks/no_copy.out`), so \(s\) is a ratio of small copy rates. Within BICAUSAL it is the stable corner of the delayed pair whose push-back corner is COAD-F4 (§3). No test is locked here. A test of this window needs its own prereg, locked and gate-read before any run, that computes the heat-priced global minimum and names the miss line against R1's \(-0.149\); a plain reciprocity null (\(s=0\)) sits near the heat-priced value and would also need a place in it.

## 7. What this does not do, and what is not shown yet

- It locks and scores nothing, and moves no scored row. The A-T2 miss, the A-T1‴ boundary-hit miss and the WC1/WC2 clean misses stand as logged.
- It does not change T61: the fixed-noise statements and the passive-plant limit are used as they are.
- Not shown yet: the size of the correction to BL-ONE at small positive \(\varepsilon\); whether S6 holds on the capacity-capped set for a general shared cost (it holds on any finite grid); the heat-priced global minimum in the delay window; a nonlinear or many-party version of BL; and the sign convention for heat drawn from a bath. The cost display prices "the heat the memory's bath gives off" (`README.md:21-23`) and does not say whether heat drawn in counts against it; CE2 and §6.1 count it with its sign, and with a nonnegative price per bath the engine credit is gone and the two-temperature answer changes.
- It derives no stake, no link price and no ruin cap, and no physical constant.

## 8. Checks and how to rerun them

All in `checks/`, Python 3 with numpy, scipy and sympy, one BLAS thread; run from that folder. `bl_closed_forms.py` (sympy closed forms of §2 and the logged W2 values; about two minutes), `bl_checks.py` (BL-C, CE2, the delayed crossing and the \(gc=-1\) runs; under a minute), `no_copy.py` (seconds), `paper_temperature.py`, `paper_pd.py`, `paper_delay_cont.py`, `paper_delay_chain.py`, `paper_delay_sim.py`, `paper_delay.py heat`, `paper_delay.py ri`, `paper_delay_local.py` (about 15 minutes), and `rival_delay.py W WX LAM` (one setting per process, about 10–15 CPU-minutes each). `delay_model.py` is the shared model code. Each `.out` beside a script is its output. DOIs were checked on the Crossref API on 29 November 2026 (`checks/crossref.out`), Loos and Klapp 2020 included.

## 9. References

- Filliger, R. and Reimann, P. 2007. Brownian Gyrator: A Minimal Heat Engine on the Nanoscale. *Phys. Rev. Lett.* 99:230602. doi 10.1103/PhysRevLett.99.230602.
- Hartich, D., Barato, A. C. and Seifert, U. 2014. Stochastic thermodynamics of bipartite systems: transfer entropy inequalities and a Maxwell's demon interpretation. *J. Stat. Mech.* P02016. doi 10.1088/1742-5468/2014/02/P02016.
- Hayes, N. D. 1950. Roots of the Transcendental Equation Associated with a Certain Difference-Differential Equation. *J. London Math. Soc.* s1-25:226–232. doi 10.1112/jlms/s1-25.3.226.
- Horowitz, J. M. and Esposito, M. 2014. Thermodynamics with Continuous Information Flow. *Phys. Rev. X* 4:031015. doi 10.1103/PhysRevX.4.031015.
- Horowitz, J. M. and Sandberg, H. 2014. Second-law-like inequalities with information and their interpretations. *New J. Phys.* 16:125007. doi 10.1088/1367-2630/16/12/125007.
- Loos, S. A. M. and Klapp, S. H. L. 2019. Heat flow due to time-delayed feedback. *Sci. Rep.* 9:2491. doi 10.1038/s41598-019-39320-0.
- Loos, S. A. M. and Klapp, S. H. L. 2020. Irreversibility, heat and information flows induced by non-reciprocal interactions. *New J. Phys.* 22:123051. doi 10.1088/1367-2630/abcc1e.
- Monderer, D. and Shapley, L. S. 1996. Potential Games. *Games Econ. Behav.* 14:124–143. doi 10.1006/game.1996.0044.
- Sims, C. A. 2003. Implications of rational inattention. *J. Monetary Econ.* 50:665–690. doi 10.1016/S0304-3932(03)00029-1.
