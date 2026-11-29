# Derivation: what the cost-of-judgment minimum gives for Jacobson's two assumptions

*Saturday 28 November 2026 (America/New_York). Written after the lock (`LOCK.txt`) and after the scored run (`checks/jr_score.out`, from a fresh clone at `136e82d1f7ed58202ef587e12cb85d98e015a033`). Every statement carries a label from `process/VOCABULARY.md`. Nothing here derives general relativity, quantum mechanics, forces or holography. Where a step needs an input, the input is named. Scores are in `RESULTS.md`.*

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

(Byte for byte from `CORE.md:7`.)

## 0. Setting, and what is known before this note

World \(X\): the crossing flux of a local causal horizon, modeled (a modeling input, not shown to be what a Rindler horizon sees) as a symmetric telegraph with flip rate \(r\). Memory \(M\): the horizon as a boundary memory, bipartite jump with local detailed balance at one bath temperature \(T\) (\(T\) is the Unruh temperature when the bath is the horizon; that is an input, section 5). \(J=\dot Q+w\,E[\ell]\), \(\ell\) the error indicator, ruin constraint inactive.

KNOWN or PROVED (in-model) on `main`, used below:

- \(\dot Q\ge kT\,\dot I_M\) (`CORE.md:70`, JP-heat, KNOWN, Horowitz–Esposito 2014).
- \(\dot I_M\ge r\,L(\varepsilon)\) for any finite memory tracking the telegraph, with equality at the symmetric two-state copy (`theory/GENERAL_FLOOR_FINITE_2026-11-23.md:113`, PROVED (in-model)); hence \(\dot Q\ge kT\,rL(\varepsilon)\) (`CORE.md:74`).
- The floor is approached as rates diverge and is not attained at a finite design (`theory/GENERAL_FORM_PHYSICS_2026-11-22.md:66`; `theory/speed-cost-2026-11-27/RESULTS.md`, SC-B1).
- Class AL (`theory/AREA_LAW_PROBE_2026-11-23.md:101-117`): \(\dot I_M\le C_B\le\varphi A\) with a packing input; frozen stock is not capped (AL-stock-free); a volumetric world costs volume (AL-volume-track).
- Class RF (`theory/RECORD_REPAIR_FLOOR_2026-11-23.md:21-29, 107-113`): repair floor \(4kT\Gamma(\ln2-h(\varepsilon))\) per record, cap \(N\le qA/(kT\Gamma g)\) given a shed-flux input \(q\); classical cooperative media in 2D and 3D evade it.
- Jacobson 1995 as an implication: if \(\delta Q=T\,\delta S\) holds on every local Rindler horizon through every point and every null direction, with \(S=\eta A\), \(T\) the Unruh temperature, local equilibrium, and a conserved symmetric stress tensor, then \(R_{ab}k^ak^b=(2\pi/\hbar\eta)T_{ab}k^ak^b\) for all null \(k\), and the Einstein equation follows with \(\Lambda\) an integration constant and \(\eta=c^3/4G\hbar\) read off (KNOWN).

## 1. (a) Clausius equality

**Lemma A (ELEMENTARY, given the two inequalities above).** For the telegraph world and any finite bipartite memory with local detailed balance, let \(\rho=\dot Q/(kT\,\dot I_M)-1\) and \(E=\dot Q/(kT\,rL(\varepsilon))-1\). Then \(0\le\rho\le E\). (The telegraph floor is positive for \(\varepsilon<\tfrac12\), so \(\dot I_M\ge rL(\varepsilon)>0\) and \(\rho\) is defined.)

*Proof.* \(\rho\ge0\) is \(\dot Q\ge kT\dot I_M\). \(\dot I_M\ge rL(\varepsilon)\) gives \(\dot Q/(kT\dot I_M)\le\dot Q/(kT\,rL)\). \(\square\)

**Corollary A1 (ELEMENTARY).** Let \(J_\infty(w)=\min_\varepsilon[\,kT\,r\,L(\varepsilon)+w\varepsilon]\), the infimum of \(J\) over all finite designs (it is attained in the limit of diverging rates, not at a finite design, `CORE.md:74`). For \(0<w\) and \(\delta<w/2-J_\infty\), every design with \(J\le J_\infty+\delta\) has \(\varepsilon\le\varepsilon_{\max}<\tfrac12\) (the function \(rL+w\varepsilon\) equals \(w/2\) at \(\varepsilon=\tfrac12\), above \(J_\infty+\delta\), and is continuous), and \(\rho\le\delta/(kT\,r\,L(\varepsilon_{\max}))\). So **at the \(J\) minimum the Clausius ratio tends to 1 as the rate cap goes to infinity, for every memory design in the class, beyond the two-state copy.** The speed-cap study supplies the rate: the excess \(E\) of the best capped memory with \(n\le4\) states was found positive at all 13 grid points and its two-state closed form falls as \(1/g\) at fixed error (`theory/speed-cost-2026-11-27/RESULTS.md`, SC-B1, SC-B3: 13 points and one ratio, not a proof for every cap), and \(\rho\le E\). That \(E>0\) at every finite cap for every \(n\) is not shown yet; it is not needed for \(\rho\le E\).

**Capped two-state numbers (CONSISTENCY_CHECK, `checks/jr_score.out:16-52, 98-99`).** At the \(J\) minimum of the two-state copy, \(\rho>0\) at all 35 grid points, and \(\rho\,G\ln w/w\) lies between 0.81 and 0.99 at the seven points with \(G\ge100\,w\), \(w\ge30\) (so \(\rho\approx0.9\,w/(G\ln w)\); for example \(G=10^6\), \(w=10^3\): \(\rho=1.4\times10^{-4}\), line 51). The closed form and an exact four-state solve agree to \(1.6\times10^{-11}\) (line 98).

**Conditions (A2), each with a reason.**

- C1, exogenous world. With steering, the thermodynamic step \(\dot Q\ge kT\dot I_M\) still holds (`CORE.md:70`; `theory/FEEDBACK_FLOOR_2026-11-23.md:13`). What fails is the informational step \(\dot I_M\ge rL(\varepsilon)\): with feedback \(\dot I_M\) can be below \(rL(\varepsilon)\) or negative, and a conservative trap holds a record at zero ongoing heat, so \(\dot Q\) and \(\dot I_M\) are both near 0, \(\rho\) is undefined or unbounded, and \(E\) no longer bounds it (`theory/FEEDBACK_FLOOR_2026-11-23.md:13-35`, T61, PROVED (in-model)). The sandwich of Lemma A fails at its second inequality. Needed for the bound as stated (argued, from T61).
- C2, one bath temperature. With baths at two temperatures the second law reads \(\sum_k\dot Q_k/T_k\ge\dot I_M\), and "heat equals \(T\) times information" has no single \(T\). This changes the form of the statement; **necessity of C2 is not shown yet** (no counterexample is computed here, and a two-bath memory may still satisfy a bound of the form \(\dot Q\ge kT_{\rm eff}\dot I_M\)). That the bath of a horizon memory is at the Unruh temperature is an input (section 5).
- C3, a limit. For the two-state copy \(\rho>0\) at every finite cap (analytic: \(a_-<\varepsilon G/(1-\varepsilon)\) gives \(G/a_->(1-\varepsilon)/\varepsilon\); and the 35-point A1 table). For an arbitrary finite memory \(0\le\rho\le E\) is what is shown; strict \(\rho>0\) is not shown yet. Equality is the \(g/r\to\infty\) limit (A1 table; `CORE.md:74`), already on `main`. Argued needed.
- C4, flux, not stock. In every stationary design checked, \(\dot I_M=+rL>0\), \(\dot I_X=-rL\), and \(dI(X;M)/dt=0\) to \(10^{-11}\) or better (`checks/jr_score.out:3-15`): the stock \(I(X;M)\) is constant while the learning flow is positive. So Clausius holds with \(\delta S\equiv\int\dot I_M\,dt\) and not with the stock. Argued needed (a numerical identity in the designs checked, not a proof for every memory).

**Result A2 (sufficiency PROVED (in-model) for the telegraph world; scored HIT for the sufficiency half).** Under C1–C4 the equality \(\dot Q=kT\dot I_M\) holds at the \(J\) minimum as a limit, with ratio \(1+\rho\) and \(0\le\rho\le E\) for every finite bipartite memory with local detailed balance; \(\rho>0\) is shown for the two-state copy. Necessity: C1, C3 and C4 are argued above, **necessity of C2 is not shown yet**. The locked bar (`PREREG.md:82`) asks for necessity of each of C1–C4 as proved or by counterexample; by its own terms that half is open, and the HIT is the sufficiency half. The relaxed score of 1 (section 6) rests on sufficiency. What this does not show: that a Rindler horizon's crossing flux is a telegraph; that the limit \(g/r\to\infty\) corresponds to Jacobson's local equilibrium (\(\theta=\sigma=0\)), which is a geometric condition; that the entropy-production term of Eling–Guedens–Jacobson and Chirco–Liberati is the same quantity as \(\rho\) (not shown yet).

## 2. (b) Area scaling

**Derived capacity (CONSISTENCY_CHECK).** A speed-capped two-state site has a learning rate bounded by its value at the wall error: \(c(g,r)=rL(r/(g+2r))\approx r\ln(g/r)\). The \(J\) minimizer approaches it as \(w\to\infty\) and not at a finite stake, because the heat diverges logarithmically at the wall. The stake that puts it within 10% of \(c\): \(w_{90}/G=2.05,\ 0.67,\ 0.34\) at \(G=10^2,10^4,10^6\) (`checks/jr_score.out:88-90`). So **saturation of a per-channel capacity costs a stake of order \(kT\,g\)**, and at that point \(\rho=0.25,\ 0.061,\ 0.023\): saturation and Clausius equality pull against each other, and both improve slowly as \(g\) grows.

**Area (TEST B1).** With \(N\) such channels on a boundary, \(\dot I=N\,\dot I_{\rm site}\le N\,c(g,r)\). To get \(\dot I\propto A\) one needs \(N\propto A\). Routes in the register:

1. Packing density, \(C_B\le\varphi A\) (T62, `theory/AREA_LAW_PROBE_2026-11-23.md:109`): an input that carries area.
2. Shed flux \(q\) (T63 RF-cap, `theory/RECORD_REPAIR_FLOOR_2026-11-23.md:29`): an input that carries area.
3. A lattice cutoff \(\nu\sim c/\ell_p\) (T65/T66, `theory/BARRIER_MASS_FIELD_THEORY_2026-11-23.md`): an input that carries area.
4. A blanket-site count (T44, `theory/BOUNDARY_SUFFICIENCY_2026-11-22.md`): a geometric count of cut sites; carries area through the lattice.
5. Cell spacing \(a_0=c/g\) (a causal-independence guess): not shown yet. If it held it would trade the density input for an identification of \(c\) with the signal speed and would leave \(g\) free; it is not derived here.

The \(J\) minimum itself fixes the per-channel rate (new, section 6) and a stake threshold; it does not fix \(N\). In the demand-limited regime the total is \(N_{\rm demand}\,rL(\varepsilon^*)\), proportional to the number of world sites, that is to volume (AL-volume-track). **Result B1: open miss.** Area enters through an input in every route found; the rung-2 fail rule of `theory/PHYSICS_CHAIN_2026-11-23.md:116` applies.

**Universality of \(\eta\) (CONSISTENCY_CHECK B2).** Define the effective coefficient by \(\eta_{\rm eff}\equiv\delta S_{\rm flow}/\delta A\). In the demand-limited regime \(\dot I_{\rm site}=rL(\varepsilon^*(w))\) depends on the world rate \(r\) and the stake \(w\): not universal, which in Jacobson's setting gives the \(f(R)\)-type outcome (Eling–Guedens–Jacobson 2006). In the saturated regime the rate is \(c(g,r)\approx r\ln(g/r)\), still proportional to \(r\): the capacity \(c(10)/c(0.1)=17.4\) at \(g=10^3\) (`checks/jr_score.out:91-95`). Universality holds when the channel capacity is an external constant independent of the flux (the T62 input \(c_i\)) and the memory is saturated. So universality of \(\eta\) is a condition on the regime (saturated) plus an input (capacity independent of \(r\)), not a consequence.

## 3. The flux–area bridge (TEST B3)

Clausius with the flux reading gives, in the saturated regime, \(\dot Q=kT\,\varphi A\) and over an interval \(Q=kT\,\varphi A\,\Delta t\): proportional to the area \(A\) and independent of the matter flux. Jacobson's relation is \(\delta Q=T\eta\,\delta A\) with \(\delta Q\propto T_{kk}\) the matter boost-energy flux and \(\delta A\) the area *change* from Raychaudhuri focusing. Three mismatches, each shown: (i) \(Q\propto A\Delta t\), not \(\delta A\) (the flux reading gives a heat proportional to the area itself); (ii) \(Q\) does not depend on \(T_{kk}\) (A3: by construction. The model has no energy coupling, so the relabeling check in `checks/jr_study.py` builds the same memory for every energy assignment and has no way to fail; it records that \(J\) is a function of probabilities and the stake, and the matter energy flux it prints changes by a factor 9 while \(Q\), \(\dot I_M\) and \(\varepsilon\) are identical, `checks/jr_score.out:53-57`); (iii) turning the flux into a stock \(S=\eta A\) needs either a time scale \(\tau\) (\(\eta=\varphi\tau\)) or a definition \(\eta_{\rm eff}\equiv\delta S_{\rm flow}/\delta A\), which is an identity and not shown constant. The stock reading removes (i) but fails C4's exactness (section 4). **Result B3: open miss.**

## 4. (c) The free-storage loophole

**Flux reading (CONSISTENCY_CHECK C1).** The floors \(\dot Q\ge kT\dot I_M\) and \(\dot Q\ge rL(\varepsilon)\) held for 30 random 2- and 3-state memories (minimum margins 0.0017 and 0.011) and four three-spin cooperative blocks (`checks/jr_score.out:58-64`). T60 proves it for any finite joint Markov memory, so a cooperative medium does not evade the floor while *tracking*. The loophole of T63 is about *holding* a record of something gone (zero ongoing heat), which is a stock. The horizon-as-tracker survives the loophole in the flux reading.

**Stock reading (TEST C2).** For a stock \(S\) held with a leak of \(\lambda\) per nat per unit time, the heat over \(\Delta t\) is \(kT(\delta S+\lambda S\Delta t)\), so, **when the steady maintenance heat \(\lambda S\Delta t\) is counted inside \(\delta Q\)** (the accounting of the locked bar's phrase "zero repair heat"), the Clausius factor is \(1+\lambda S\Delta t/\delta S\) (identity under that accounting; table at `checks/jr_score.out:65-71`: for \(S/\delta S=10^6\) and \(\lambda\Delta t=10^{-3}\) the factor is 1001). In Jacobson's local limit \(\delta S/S\to0\), so exactness needs \(\lambda S\Delta t/\delta S\to0\): zero effective leak under that accounting. **With the vacuum (stationary) baseline subtracted**, as in Jacobson's \(\delta Q\) (the matter energy flux across the horizon, an increment above the baseline), the incremental factor is \(1+\lambda\Delta t\), which tends to 1 locally and needs no zero-leak medium; baseline subtraction is then a named input (register) and the statement becomes: exact, given baseline subtraction. A medium with exponentially small \(\lambda(m)\) is exactly T63's self-correcting loophole (`theory/RECORD_REPAIR_FLOOR_2026-11-23.md:21, 113`), and in it the repair heat that RF-cap uses to cap the record count is zero. **Dilemma (identity under the stated accounting, not a proof about every accounting):** the flux reading has exact Clausius and area from an input; the stock reading has area as a count of records, but exact Clausius with maintenance heat inside \(\delta Q\) needs the loophole, which removes the heat cap on the record count; with baseline subtraction the loophole is not needed and the input is the subtraction itself. The heat cost alone fixes neither.

**What property of a horizon could block the loophole?** Candidates checked:

- Unruh temperature above the ordering temperature of the medium (`checks/jr_score.out:72-77`): \(T_U=4.0\times10^{-20}\) K at \(9.8\ \mathrm{m/s^2}\) and \(2.7\times10^{-30}\) K at \(cH_0\); the acceleration at which \(T_U\) reaches \(T_c=300\) K is \(7.4\times10^{22}\ \mathrm{m/s^2}\). Not a universal blocker; it acts above \(a_c(T_c)\).
- The area theorem (\(\delta A\ge0\), no erasure): supplies zero leak, which is the loophole, and is a geometric statement of general relativity, so using it would assume part of what is to be derived.
- Finite signal speed (T44, `theory/BOUNDARY_SUFFICIENCY_2026-11-22.md`): blanket thickness is horizon times speed; a continuous-time kernel has no finite shell; not a blocker of free storage.

**Result C2: open miss under the locked bar's accounting (steady maintenance heat inside \(\delta Q\))** (no G-free, cost-derived horizon property found; not shown yet that none exists). The quantum 3D case is not covered by `theory/RECORD_REPAIR_FLOOR_2026-11-23.md:113` and is not shown yet here.

## 5. (d) Einstein equation: what stays as input

Given Clausius with the Unruh \(T\) explicit, \(S=\eta A\) with universal \(\eta\), local equilibrium, and a conserved symmetric \(T_{ab}\), Jacobson's argument gives the Einstein equation, and \(G=c^3/(4\hbar\eta)\) is a read-off (KNOWN; the null-vector step, that a symmetric \(S_{ab}\) vanishing on all null vectors is \(f\eta_{ab}\), is formalized in `lean/NullLemma.lean` with `lean/NullLemma.out`, axioms propext, Classical.choice, Quot.sound; it proves nothing about the cost or about gravity). \(\eta\) is not fixed by the cost: \(\eta=\varphi\tau\) with \(\varphi\) and \(\tau\) free gives any \(G\) with the same \(J\) design (`checks/jr_score.out:78-86`).

**Register of what stays an input**, with whether the cost delivers it:

| Input | Delivered by the cost? |
|---|---|
| Unruh temperature (bath of the horizon memory at \(T_U\)); \(\hbar\); \(c\); \(k_B\) | no; the bath temperature is not derived |
| Equivalence principle: local flatness, local Rindler horizons through every point and every null direction | no |
| Local Lorentz symmetry (boost flow, Unruh effect; the field is called `Killing`) | no |
| Lorentzian metric, Levi-Civita connection, Raychaudhuri focusing | no |
| Local equilibrium (\(\theta=\sigma=0\) at the point) | not shown yet; the limit \(g/r\to\infty\) is a thermodynamic condition on the memory (section 1) |
| Conserved symmetric stress tensor, definition of \(T_{ab}\) | no |
| Memory heat = matter boost-energy flux (EDI) | no; A3 (by construction): the cost is blind to energy labels |
| Flux reading with \(\delta S\equiv\int\dot I\,dt\) identified with \(\delta S\) of the area law | no (section 3) |
| Area scaling: channel density or cutoff (and a time scale \(\tau\)) | no (section 2) |
| Universality of \(\eta\) across horizons and states | no (section 2; needs saturation and a capacity independent of \(r\)) |
| Small patch (\(\ell\ll\) curvature radius) | no |
| The horizon crossing flux is a symmetric telegraph with flip rate \(r\) | not delivered by the cost; a modeling input |
| The horizon is a one-bath bipartite jump memory with local detailed balance, in a steady state (C2) | not delivered by the cost |
| Stake \(w\), the error loss \(\ell\), and the ruin cap \(\varepsilon\) in \(J=\dot Q+w\,E[\ell]\) | not delivered by the cost; assumptions of the cost itself (`CORE.md:7`) |
| Heat accounting: whether the steady maintenance heat, or the increment above the vacuum baseline, counts as \(\delta Q\) | not delivered by the cost; the C2 outcome depends on it (section 4) |
| The two-state copy standing for all memories (evidence for \(n\le4\) is SC-B2, not rerun here) | not delivered; a class restriction |
| \(\Lambda\) as an integration constant | Jacobson's output, not ours |
| \(G\) | read off \(\eta\); relabeling |

**Result D1: open miss.** The hypothesis (nothing beyond Unruh \(T\), \(\hbar\), \(c\), equivalence principle, local Lorentz symmetry) is not met: the five model inputs in the last rows of the register (telegraph flux, one-bath steady memory, stake and loss and ruin cap, heat accounting, class restriction), EDI, the flux–stock identification, the area-density and time-scale input, universality of \(\eta\), the conserved \(T_{ab}\) and the metric structure stay.

## 6. Scoring against the relabeling rival; what is new

\(S_{\rm conv}\), strict (no limit, no new input): **0**. Clausius equality needs the limit and EDI; \(S=\eta A\) needs a density and a time scale. \(S_{\rm conv}\), relaxed (limit allowed, one named identification): **1** for Clausius equality in the flux reading (resting on the sufficiency half of A2, `DERIVATION.md:39`), **0** for \(S=\eta A\). The relaxed 1 is for a flux \(S\); the second assumption is a stock; so the two are not converted for the same \(S\): **joint 0**. The relabeling rival is not beaten on (b), (c) or (d), and is matched on (a) apart from candidates N1–N4.

**What is candidate-new (none is a derivation of GR):**

- N1. \(\rho(w,g)\) at the \(J\) minimum and the saturation stake \(w_{90}\sim kT\,g\) (section 1, 2). Exploratory, not scored (`checks/jr_extension.out`, written after the run, DEVIATIONS.md): at fixed stake ratio \(w/G=1\), \(\rho=0.0049\) even at \(G=10^{61}\) (a ratio of Planck-rate to a horizon rate), against \(0.081\) at \(G=10^4\); \(\rho\) at saturation falls like \(1/\ln G\), not like a power of \(1/G\). At a fixed fraction \(f<1\) of capacity it does fall as a power (about \(G^{-(1-f)}\)). If a real horizon memory sat at stake \(\sim kT\,g\), the Clausius deficit would be of order \(10^{-2}\) to \(10^{-3}\) and not Planck-suppressed. Whether that is a prediction of a gravitational dissipation term, or a sign that the saturated reading is wrong, is not shown yet; the mapping of the two-state class to a horizon is an input.
- N2. The flux–stock dichotomy (sections 3, 4), with the factor \(1+\lambda S\Delta t/\delta S\).
- N3. Universality of \(\eta\) as a saturation condition (section 2).
- N4. Energy-label invariance of \(J\) (A3), close to a known remark.

Prior art that may already contain N2 or N4 in other words: Jacobson 1995 (equilibrium, local); Eling–Guedens–Jacobson 2006 and Chirco–Liberati 2010 (entropy production); modular energy flux and entanglement first law routes (`crossref.out` header). No search was made for each phrasing of N2 and N4; "not found by the searches in section 0 of `PREREG.md`" is the claim.

## 7. Honest odds, and the next testable step

- That the result is right in-model (Lemma A, the numbers, the flux–stock dichotomy, the input register): about 0.8 (the main risks: a reader finds a memory class where the sandwich fails, or an error in the stationary-flow identification).
- That anything here is new beyond Jacobson plus Verlinde and the earlier GTAO notes: about 0.2 for N1 and N2 as stated, about 0.05 for a step toward gravity.
- The full route (both assumptions as consequences with no new input): about 0.03; the scored outcome is that it is not shown.
- **Next testable step (a new folder, new prereg).** Test N1 where it can miss: search \(n\le4\) memories under the exit cap *at the saturation point* \(w/G\in\{0.3,1,3\}\) (the SC-B2 search was at fixed \(\varepsilon_0\), not at the \(J\) minimum) and ask whether the Clausius deficit at the \(J\) minimum still falls as \(1/\ln G\) or whether a richer memory lifts the capacity so that \(\rho\) falls faster; bar: the best \(n\le4\) \(\rho\) at \(G=10^4\), \(w/G=1\) is within 20% of the two-state value 0.081. A second step, for the owner's gravity aim: find an input-free reason for \(N\propto A\) (route 5, \(a_0=c/g\)) and state the prediction it makes for \(\eta_{\rm eff}\), which route 5 would at least make \(g\)-dependent and testable against \(r\)-dependence.
