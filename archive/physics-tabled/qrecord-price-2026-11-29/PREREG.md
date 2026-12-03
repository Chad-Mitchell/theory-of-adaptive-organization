# Preregistration: is the price per unit of a non-classical record forced? (Q-RECORD, rung 3)

*Sunday 29 November 2026 (America/New_York). Written on branch `qrecord-price-2026-11-29` off `main` at `5445d61`, and committed and pushed before any script in `checks/` was written or run and before any Lean file of this folder was compiled. `THEORY.md` and `CORE.md` are not edited. Status words are those at `CORE.md:165`. Nothing here derives quantum theory, general relativity, holography or any force.*

## What this file is, and what it cannot be

The question is rung 3 of the physics chain (`theory/PHYSICS_CHAIN_2026-11-23.md:115`, README row Q-RECORD at `README.md:85`): does any route force a price on information held in a non-classical record, instead of choosing one? The claims below are decided by proofs, most of them short and two of them KNOWN. The two checks in §4 are computations whose outcome those proofs and cited theorems already imply. They can miss only if a proof below is wrong, a cited theorem is misapplied, or the code is wrong. They are not tests of nature, and a pass is not evidence about any physical system. This is said up front because a test settled on paper was withdrawn on 29 November 2026 for not saying so.

## 1. Setting and the two extension conditions

- **Theory.** A general probabilistic theory (GPT; Barrett 2007, doi 10.1103/PhysRevA.75.032304): each system \(A\) has a finite-dimensional compact convex state space \(\Omega_A\); effects are affine maps \(\Omega_A\to[0,1]\); a measurement is a finite family of effects summing to the unit effect; channels are affine maps between state spaces, closed under composition, and include every measurement (as a map into a simplex) and every preparation (an affine map out of a simplex). Classical systems are the simplices.
- **Record.** A finite world variable \(W\) with distribution \(p\), and a state \(\omega_w\in\Omega_S\) for each \(w\). A record on a simplex is exactly a classical joint distribution of \((W,M)\).
- **Coordinate.** A real function \(f\) on records of every system of the theory.
- **E1 (classical agreement).** On a classical record, \(f=I(W;M)\), Shannon mutual information in nats, the coordinate A6 names (`theory/REPRESENTATION.md:58-60`, `CORE.md:52`), with its one constant absorbed into \(\kappa\).
- **E2 (no gain by processing).** For every channel \(\Lambda\) of the theory, \(f(p,\{\Lambda\omega_w\})\le f(p,\{\omega_w\})\).

E1 is the extension requirement already written at `theory/QUANTUM_RECORD_PRICE_2026-11-24.md:158`. E2 is **not** in A1–A7. Classically, data processing is a theorem about Shannon mutual information, not an axiom of `theory/REPRESENTATION.md`. Both are named here as extension conditions; neither is claimed to follow from A1–A7 and R1.

Two functionals:

- \(I_{\min}(p,\omega)=\sup_M I(W;M)\) over measurements \(M\) of \(S\). This is the total reading already locked on main (`theory/RECORD_COST_CHAIN_2026-11-25.md:64`, `theory/record-cost-2026-11-25/PREREG.md`), and in quantum theory it is the accessible information.
- \(I_{\max}(p,\omega)=\inf I(W;C)\) over classical variables \(C\) with a conditional distribution \(q(c\mid w)\) and a preparation \(c\mapsto P(c)\in\Omega_S\) with \(\sum_c q(c\mid w)P(c)=\omega_w\) for every \(w\).

## 2. Claims, locked before the checks

- **C1 (A1–A7 and R1 alone force nothing on a non-classical record).** A6's input is a finite classical distribution or a pair of classical variables on standard Borel spaces (`theory/REPRESENTATION.md:58-60`); a state on a non-simplex is neither, so R1 puts nothing in the memory slot for it. This restates `theory/QUANTUM_RECORD_PRICE_2026-11-24.md:71`. PAPER, not a test.
- **C2 (the sandwich).** Every \(f\) meeting E1 and E2 satisfies \(I_{\min}\le f\le I_{\max}\) on every record; \(I_{\min}\) and \(I_{\max}\) both meet E1 and E2; so does every convex combination of two coordinates that meet them. **KNOWN**: this is Theorem 1 of Gour and Tomamichel 2020 (doi 10.1103/PhysRevA.102.062401), whose framework (a set of objects and a set of free maps closed under composition and containing the identity) covers a GPT with all its channels free. The transcription to the memory coordinate is the only step here.
- **C3 (unique exactly on simplices).** The coordinate is forced on every record of a system \(S\) if and only if \(\Omega_S\) is a simplex. If \(\Omega_S\) is not a simplex, it has \(k\ge 3\) affinely dependent pure states; on the uniform record over them, \(I_{\max}=\ln k\), while \(I_{\min}\le \ln k+\ln P^\ast_{\mathrm{guess}}<\ln k\), because affinely dependent states are not perfectly distinguishable (so \(P^\ast_{\mathrm{guess}}<1\)) and \(H(W\mid M)\ge -\ln P_{\mathrm{guess}}(M)\). Status claimed: PROVED (in-model), elementary. Prior statement of this exact dichotomy: not found yet; not claimed new.
- **C4 (additivity over copies does not pin it in quantum theory).** In finite-dimensional quantum theory both \(I_{\min}\) (accessible information; additive over \(m\) independent draws of one ensemble of separable states, \(I_{\mathrm{acc}}(E^{\otimes m})=mI_{\mathrm{acc}}(E)\), proved by Wootters and stated with that attribution by DiVincenzo, Horodecki, Leung, Smolin and Terhal 2004, doi 10.1103/PhysRevLett.92.067902, ref. [18] there) and the Holevo quantity \(\chi\) (additive on product ensembles; monotone under channels) meet E1, E2 and A5's additivity over independent copies of one design (`theory/REPRESENTATION.md:56`), and they differ on two non-orthogonal pure states. KNOWN pieces, composed here.
- **C5 (the minimal extra axiom).** One inequality closes the gap from either side. **E3** (no charge above what a readout can reveal): \(f\le I_{\min}\); then \(f=I_{\min}\), main's locked total reading, now as the least coordinate E1 and E2 allow instead of an analogy. **E3′** (the price of writing): \(f\ge I_{\max}\); then \(f=I_{\max}\). Which, if either, is physical is **not shown yet**; the heat floor at `CORE.md:70` is proved for classical bipartite chains and diffusions only.

## 3. Rung-3 scoring, locked

Rung 3 passes on "a route that forces a restriction on the record price, or on the ratio of the two memory prices, that the classical axioms permit to be violated" (`theory/PHYSICS_CHAIN_2026-11-23.md:115`).

| Outcome | Condition | Predicted |
|---|---|---|
| R3-PASS | A1–A7 and R1, with nothing added, force a restriction on the price of a non-classical record | no (C1) |
| R3-CONDITIONAL | a restriction is forced once E1 and E2 are added, and no unique value is forced on a non-simplex | yes (C2, C3) |
| R3-FORCED | E1 and E2 force one value on every record of some non-simplex system | no (C3) |

Predicted rung-3 outcome: **open miss** as rung 3 is written (R3-PASS fails), with the conditional sandwich and the named minimal axiom E3 as the result, and the next step in §5.

## 4. Checks (can miss only through an error in §2 or in the code)

All runs at nice 19 with one thread. Scripts go in `checks/`, written after this file is pushed.

**K1, the dichotomy on a menu.** For each entry, the uniform record over the listed pure states. \(P^\ast_{\mathrm{guess}}\) is computed as a linear program over effects valid on the state space. For the qubit ball and the disk, the program is solved over effects valid on an inscribed polytope whose vertices include the record's states; those effects include every effect valid on the ball, so the result is an upper bound on the ball's \(P^\ast_{\mathrm{guess}}\), which is the direction the claim needs.

| entry | states | kind |
|---|---|---|
| bit | the 2 vertices of a segment | simplex control |
| triangle | the 3 vertices | simplex control |
| square | the 4 vertices | non-simplex |
| pentagon | the 5 vertices | non-simplex |
| hexagon | the 6 vertices | non-simplex |
| disk (rebit) | 3 points at 120° | non-simplex |
| qubit pair | 2 pure states with \(\lvert\langle a\vert b\rangle\rvert=0.6\) | non-simplex, not affinely dependent (control for the bound only) |
| qubit trine | 3 pure states at 120° on a great circle | non-simplex |
| qubit tetrahedron | 4 pure states at the vertices of a regular tetrahedron | non-simplex, affinely independent (see note) |

Note: the tetrahedron's four states are affinely independent in the 3-dimensional ball, so C3's construction does not use them; it is included because \(P^\ast_{\mathrm{guess}}<1\) still holds there (the states are not orthogonal), which shows the gap is not only an affine-dependence effect. The qubit pair is included for the same reason.

- **Predicted:** \(P^\ast_{\mathrm{guess}}=1\) within \(10^{-9}\) on both simplex controls; \(P^\ast_{\mathrm{guess}}\le 1-10^{-6}\) on every other entry, so \(I_{\min}<I_{\max}=\ln k\) there.
- **Miss:** any non-simplex entry with \(P^\ast_{\mathrm{guess}}>1-10^{-6}\), or a simplex control below \(1-10^{-9}\). A miss means C3 is wrong as stated and the price may be forced on some non-simplex system.

**K2, additivity in quantum theory.** Two equiprobable pure qubit states with overlap \(c=\lvert\langle a\vert b\rangle\rvert\in\{0.3,0.6,0.9\}\).

- (a) \(\chi=h((1+c)/2)\), closed form.
- (b) Single copy: numerical maximum of \(I(W;M)\) over rank-one measurements with up to 4 outcomes, 200 random starts. **Predicted:** it equals Levitin's closed form \(\ln 2-h\big((1+\sqrt{1-c^2})/2\big)\) within \(10^{-6}\), and is below \(\chi\) by at least \(10^{-3}\).
- (c) Two copies: the product ensemble of 4 states in \(\mathbb{C}^4\), uniform; numerical maximum of \(I(W;M)\) over rank-one measurements with up to 16 outcomes, 200 random starts. **Predicted:** no value above \(2I_{\min}+10^{-5}\).
- **Miss:** (b) disagrees with the closed form by more than \(10^{-6}\), or \(\chi-I_{\min}<10^{-3}\); or (c) finds a value above \(2I_{\min}+10^{-5}\). A miss in (c) would mean the total reading is not additive over independent copies in quantum theory, so A5 would exclude main's locked total reading: the opposite conclusion from C4.

**Odds (author's, before the checks).** K1 passes with probability about 0.97; K2 about 0.93. Rung 3 as written scores open miss with probability about 0.97 (a pass would need a forcing step that I have not found and do not expect).

## 5. What follows either way, and the next step

- **If the checks pass:** no price per unit of a non-classical record is forced by A1–A7 and R1; with E1 and E2 it is pinned to an interval that collapses exactly on classical systems; A5's additivity does not close the interval in quantum theory; one extra inequality (E3 or E3′) closes it. Main's total reading becomes the least admissible coordinate, conditional on E1 and E2.
- **If a check misses:** the miss is logged in `process/FAILURES.md` with its cause, and the claim it touches is withdrawn or narrowed before anything else changes.
- **Next testable step (not run here):** the GPT analogue of K2(c). Whether \(I_{\min}\) is additive over independent copies under the minimal and maximal tensor products of two squares (gbits) is not shown yet. If it fails under one composite, A5 plus E1 and E2 would exclude the total reading for that composite: a restriction the classical axioms cannot see. That is the first place this line can force something.
