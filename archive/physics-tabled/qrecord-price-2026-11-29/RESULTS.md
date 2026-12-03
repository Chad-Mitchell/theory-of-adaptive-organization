# Q-RECORD: the price per unit of a non-classical record is not forced; what is forced is an interval

*Sunday 29 November 2026 (America/New_York). Branch `qrecord-price-2026-11-29` off `main` at `5445d61`. Preregistration `PREREG.md` in this folder, locked at commit `410305f` (sha256 in `PREREG.sha256`) before any script in `checks/` existed and before any Lean file was compiled. `THEORY.md` and `CORE.md` are not edited. Status words are those at `CORE.md:165`. Independently read (PASS at 21b3c2c, 29 Nov 2026; `records/reviews/pr328_2026-11-29/READER.md`, `REREAD.md`, `FIX_READER.md`). Nothing here derives quantum theory, general relativity, holography or any force.*

## 0. Result in plain words

- **Not forced by the axioms.** A1–A7 and Theorem R1 give no price at all to information held in a record whose states do not form a simplex, because A6 names Shannon mutual information of classical variables and nothing else (`theory/REPRESENTATION.md:58-60`). This was already known in the repo (`theory/QUANTUM_RECORD_PRICE_2026-11-24.md:71`); it is restated, not new.
- **What two natural extension conditions force.** Add E1 (on classical records the price is Shannon mutual information) and E2 (processing a record never raises its price). Then every admissible price lies between two numbers: the most information any single readout extracts (\(I_{\min}\), the reading main already locked at `theory/RECORD_COST_CHAIN_2026-11-25.md:64`) and the information of the cheapest classical record that can be turned into this one (\(I_{\max}\)). Both ends are admissible, and so is every convex combination of them, so on each record every value in the interval is taken by some admissible coordinate. **KNOWN** in general form (Gour and Tomamichel 2020).
- **The interval collapses exactly on classical systems.** The price is forced on every record of a system if and only if its state space is a simplex. On any non-simplex state space (a qubit, a polygon, a disk) some record has \(I_{\min}<I_{\max}\). PROVED (in-model), elementary; checked on nine state spaces (K1, all as predicted).
- **Additivity over copies does not close it, in any composite.** Both ends of the interval are additive over independent copies in every composite of the setting (minimal, maximal or between), by a short chain-rule argument (§4); so is every convex combination. So A5 does not pick the price. In quantum theory the Holevo quantity is a further additive admissible coordinate, strictly between the two ends on non-orthogonal pure states. PROVED (in-model); the quantum \(I_{\min}\) case KNOWN (Wootters' argument, §4); the two-copy check found no collective measurement beating twice the one-copy value (K2, as predicted).
- **The minimal extra axiom.** One inequality closes the interval. E3, "no charge above what a readout can reveal", gives \(I_{\min}\), main's total reading, which until now rested on an analogy (`theory/RECORD_COST_CHAIN_2026-11-25.md:64`: "an analogy, not a consequence"). E3′, "the price of writing", gives \(I_{\max}\). Which one, if either, is physical is not shown yet.
- **Rung 3 as written: a miss, with no next test named yet.** The axioms force no restriction by themselves (R3-PASS fails). With E1 and E2 a restriction is forced (R3-CONDITIONAL), but no unique value. This was the predicted outcome. The next test first named here was settled on paper (§4, §10), so this is not yet an open miss in the sense of `CORE.md:165`.

## 1. Setting

As in `PREREG.md` §1. A GPT (Barrett 2007, doi 10.1103/PhysRevA.75.032304) with finite-dimensional compact convex state spaces, affine effects into \([0,1]\), measurements summing to the unit effect, and channels (affine maps between state spaces, closed under composition, including every measurement and every preparation). A record is a finite world variable \(W\) with distribution \(p\) and a state \(\omega_w\in\Omega_S\) for each \(w\). A coordinate \(f\) is a real function on records of every system.

- **E1.** On a classical record (\(\Omega_S\) a simplex), \(f=I(W;M)\) in nats.
- **E2.** \(f(p,\{\Lambda\omega_w\})\le f(p,\{\omega_w\})\) for every channel \(\Lambda\).
- \(I_{\min}=\sup_M I(W;M)\) over measurements \(M\) of \(S\).
- \(I_{\max}=\inf I(W;C)\) over classical \(C\) with \(q(c\mid w)\) and a preparation \(P\) with \(\sum_c q(c\mid w)P(c)=\omega_w\).

**What is assumed, and where.** E1 is the extension requirement at `theory/QUANTUM_RECORD_PRICE_2026-11-24.md:158`. E2 is not in A1–A7: classically, data processing is a theorem about Shannon mutual information, not one of the axioms of `theory/REPRESENTATION.md:39-64`. Neither is derived here. The GPT frame itself (finite dimension, affine effects, the "no-restriction" reading that measurements and preparations are channels) is a modelling choice.

## 2. The sandwich (C2) — KNOWN

**Statement.** Every \(f\) meeting E1 and E2 satisfies \(I_{\min}\le f\le I_{\max}\). \(I_{\min}\) and \(I_{\max}\) meet E1 and E2. Every convex combination of two coordinates that meet them meets them.

**Proof.** For any measurement \(M\), the measurement map is a channel into a simplex, so by E2 and E1, \(f(p,\omega)\ge f(p,M(\omega))=I(W;M)\); take the supremum. Here \(I(W;S)\) is the Shannon mutual information between \(W\) and the vertex readout of a classical system \(S\). For any classical \(C\) and preparation \(P\) reproducing the record, E2 and E1 give \(f(p,\omega)=f(p,P(C))\le I(W;C)\); take the infimum. \(I_{\min}\) meets E2 because a channel followed by a measurement is a measurement; it meets E1 because on a simplex the vertex readout attains \(I(W;S)\) and classical data processing bounds every other readout. \(I_{\max}\) meets E2 because a preparation followed by a channel is a preparation; it meets E1 because \(C=S\) is feasible and classical data processing gives \(I(W;C)\ge I(W;S)\) for every feasible \(C\). E1 and E2 are preserved by convex combination. \(\square\)

This is Theorem 1 of Gour and Tomamichel 2020 (doi 10.1103/PhysRevA.102.062401: "all extensions of resource measures are bounded between two quantities that we call the minimal and maximal extensions"), whose framework (objects, and free maps closed under composition and containing the identity) covers a GPT with every channel free and classical records as the smaller domain. **KNOWN.** The Lean form is in §6.

## 3. Unique exactly on simplices (C3) — PROVED (in-model)

**Statement.** All admissible coordinates agree on every record of \(S\) if and only if \(\Omega_S\) is a simplex.

**Proof.** *If.* A record on a simplex is classical, and E1 fixes \(f\) there.

*Only if.* A finite-dimensional compact convex set is a simplex exactly when its extreme points are finitely many and affinely independent. So a non-simplex has pure states \(\omega_1,\dots,\omega_k\) that are affinely dependent; two distinct points are always affinely independent, so \(k\ge 3\). Take \(W\) uniform on \(\{1,\dots,k\}\) and the record \(w\mapsto\omega_w\).

1. \(I_{\max}=\ln k\). A preparation reproducing a pure \(\omega_w\) as \(\sum_c q(c\mid w)P(c)\) must have \(P(c)=\omega_w\) whenever \(q(c\mid w)>0\) (a pure state has no other convex decomposition). The \(\omega_w\) are distinct, so the supports of \(q(\cdot\mid w)\) are disjoint, \(W\) is a function of \(C\), and \(I(W;C)=H(W)=\ln k\). \(C=W\) is feasible.
2. \(I_{\min}<\ln k\). Perfectly distinguishable states are affinely independent: if effects satisfy \(e_i(\omega_j)=\delta_{ij}\), apply \(e_i\) to two affine combinations of the \(\omega_j\) that are equal; the weights come out equal (Lean: `affineIndependent_of_distinguishable`). So the \(\omega_w\) are not perfectly distinguishable, and the optimal guessing probability \(P^\ast_{\mathrm{guess}}\) (attained, by compactness of the set of \(k\)-outcome measurements) is below 1. For any measurement, \(H(W\mid M=m)\ge-\ln\max_w p(w\mid m)\) and, by Jensen for the logarithm, \(H(W\mid M)\ge-\ln P_{\mathrm{guess}}(M)\ge-\ln P^\ast_{\mathrm{guess}}\) (Lean: `neg_log_le_entropy`, `neg_log_avg_le`). Hence \(I(W;M)\le\ln k+\ln P^\ast_{\mathrm{guess}}\) for every \(M\), and \(I_{\min}\le\ln k+\ln P^\ast_{\mathrm{guess}}<\ln k\).

So \(I_{\min}\) and \(I_{\max}\), both admissible by §2, differ on this record. \(\square\)

The gap is not only an affine-dependence effect: with distinct states and a prior of full support, any record of pure states that are not jointly perfectly distinguishable has \(I_{\max}=H(W)>I_{\min}\) by the same two steps (K1's qubit pair and tetrahedron rows).

**Prior art.** This exact dichotomy was not found stated. It sits in the family of "classical exactly when the state space is a simplex" results, of which the closest is the generalized no-broadcasting theorem (Barnum, Barrett, Leifer and Wilce 2007, doi 10.1103/PhysRevLett.99.240501). Not claimed new.

## 4. Additivity over copies holds in every composite, so it does not pin the price (C4) — PROVED (in-model); the quantum \(I_{\min}\) case KNOWN

A5 makes every priced extensive coordinate additive over independent parallel copies of one design (`theory/REPRESENTATION.md:56`). Take two systems with records \(w_1\mapsto\omega_{w_1}\) and \(w_2\mapsto\omega_{w_2}\), \(W_1\) and \(W_2\) independent, and the product record \((w_1,w_2)\mapsto\omega_{w_1}\otimes\omega_{w_2}\) in any composite that contains the product states and the marginal maps (the minimal and the maximal tensor products and everything between). Both ends are additive.

- **\(I_{\min}\).** For any joint measurement \(\{e_y\}\), \(I(W_1W_2;Y)=I(W_2;Y)+I(W_1;Y\mid W_2)\). Given \(W_2=w_2\), \(y\mapsto e_y(\cdot\otimes\omega_{w_2})\) is affine, lies in \([0,1]\) on product states and sums to the unit, so under the setting of §1 (every such effect allowed) it is a measurement of system 1, and \(I(W_1;Y\mid W_2)\le I_{\min}^{(1)}\). Its outcome distribution given \(w_2\) is \(e_y(\bar\omega_1\otimes\omega_{w_2})\), a measurement of system 2, so \(I(W_2;Y)\le I_{\min}^{(2)}\). Product measurements attain the sum.
- **\(I_{\max}\).** For any classical \(C\) and preparation \(P\) with \(\sum_c q(c\mid w_1w_2)P(c)=\omega_{w_1}\otimes\omega_{w_2}\), \(I(W_1W_2;C)=I(W_1;C)+I(W_2;C\mid W_1)\). Given \(W_1=w_1\), \(q(\cdot\mid w_1,\cdot)\) with the marginal preparations \(c\mapsto\mathrm{mar}_2P(c)\) reproduces the record of system 2, so \(I(W_2;C\mid W_1)\ge I_{\max}^{(2)}\). \(q(c\mid w_1)=\sum_{w_2}p(w_2)q(c\mid w_1w_2)\) with \(c\mapsto\mathrm{mar}_1P(c)\) reproduces the record of system 1, so \(I(W_1;C)\ge I_{\max}^{(1)}\). Product decompositions attain the sum.

So A5 is met by \(I_{\min}\), by \(I_{\max}\) and by every convex combination, in every such composite, and it cannot exclude main's total reading through independent copies. This is Wootters' chain-rule argument, given in DLT 2002 §VII-A for LOCC measurements on separable states (DiVincenzo, Leung and Terhal 2002, doi 10.1109/18.985948, the IEEE paper cited for it as ref. [18] in DiVincenzo, Horodecki, Leung, Smolin and Terhal 2004, doi 10.1103/PhysRevLett.92.067902, checked in arXiv quant-ph/0303088v1); the global-measurement case for any states is the same argument. The quantum case of the \(I_{\min}\) half is therefore **KNOWN**; the GPT transcription and the \(I_{\max}\) half are elementary and were not found stated; not claimed new. The Lean form of the GPT-specific steps is in §6.

In finite-dimensional quantum theory, where the channels are the completely positive trace-preserving maps and C4 uses that channel set:

- The Holevo quantity \(\chi=S(\bar\rho)-\sum_w p_w S(\rho_w)\) equals \(I(W;M)\) on commuting (classical) records, does not increase under channels (monotonicity of quantum relative entropy; it also holds for positive trace-preserving maps, Müller-Hermes and Reeb 2017, doi 10.1007/s00023-017-0550-9), and is additive on product ensembles because von Neumann entropy is additive on product states. **KNOWN.**
- For two equiprobable pure states with overlap \(c\in(0,1)\), \(\chi=h((1+c)/2)\) and \(I_{\mathrm{acc}}=\ln2-h\big((1+\sqrt{1-c^2})/2\big)\) (Levitin's closed form), and \(I_{\mathrm{acc}}<\chi<\ln 2=I_{\max}\).

## 5. The checks, as locked (`PREREG.md` §4)

Both checks are implied by §2–§4 and the cited theorems. They could miss only through an error in a proof, a misapplied theorem, or the code. They are not tests of nature.

**K1** (`checks/k1_dichotomy.py`, output `checks/k1_dichotomy.out`). Linear program for \(P^\ast_{\mathrm{guess}}\); for the ball and the disk, over effects valid on an inscribed polytope (4,000 Fibonacci points plus the record's states; 360-gon for the disk), which is an upper bound on the round body's value.

| entry | k | \(P^\ast_{\mathrm{guess}}\) | \(\ln k\) | bound on \(I_{\min}\) | locked outcome |
|---|---|---|---|---|---|
| bit (simplex control) | 2 | 1.0000000000 | 0.69314718 | 0.69314718 | pass |
| triangle (simplex control) | 3 | 1.0000000000 | 1.09861229 | 1.09861229 | pass |
| square | 4 | 0.5000000000 | 1.38629436 | 0.69314718 | pass |
| pentagon | 5 | 0.4472135955 | 1.60943791 | 0.80471896 | pass |
| hexagon | 6 | 0.3333333333 | 1.79175947 | 0.69314718 | pass |
| disk (rebit), 3 at 120° | 3 | 0.6666666667 | 1.09861229 | 0.69314718 | pass |
| qubit pair, overlap 0.6 | 2 | 0.9001539527 | 0.69314718 | 0.58795771 | pass |
| qubit trine | 3 | 0.6668297843 | 1.09861229 | 0.69339183 | pass |
| qubit tetrahedron | 4 | 0.5001084435 | 1.38629436 | 0.69336404 | pass |

The polytope values sit just above the round-body values (Helstrom 0.9, trine 2/3, tetrahedron 1/2), as an upper bound should. **K1: PASS.**

**K2** (`checks/k2_additivity.py`, output `checks/k2_additivity.out`; seed 20261129, 200 starts per optimization).

| overlap \(c\) | \(\chi\) | Levitin \(I_{\mathrm{acc}}\) | numerical \(I_{\mathrm{acc}}\), 1 copy | \(\chi-I_{\mathrm{acc}}\) | best found, 2 copies | \(2I_{\mathrm{acc}}\) | locked outcome |
|---|---|---|---|---|---|---|---|
| 0.3 | 0.6474466390 | 0.5835377814 | 0.5835377814 | 0.063909 | 1.1670755623 | 1.1670755629 | pass |
| 0.6 | 0.5004024235 | 0.3680642072 | 0.3680642072 | 0.132338 | 0.7361284128 | 0.7361284143 | pass |
| 0.9 | 0.1985152433 | 0.0982634033 | 0.0982634033 | 0.100252 | 0.1965265972 | 0.1965268067 | pass |

One-copy agreement with the closed form is within \(2\times10^{-11}\). The two-copy search is a lower bound on the two-copy accessible information: no measurement found beats \(2I_{\mathrm{acc}}\), which is consistent with Wootters' additivity and does not prove it. **K2: PASS.**

## 6. Lean

`formal/lean/GTAO/Rnd/RecordPrice.lean`, in the GTAO build. Every declaration depends only on `propext`, `Classical.choice` and `Quot.sound` (checked with `#print axioms` in `/tmp/gtao-lean`; the build's axiom audit runs in premerge).

| Declaration | What it checks | Label |
|---|---|---|
| `Admissible`, `le_of_reach_classical`, `le_of_classical_reach`, `sandwich` | §2 in abstract form: records, a reachability relation, a classical subset and coordinate; every admissible coordinate lies between the best classical record reachable from a record and the cheapest classical record that reaches it | **WEAKER**: the GPT is abstracted to a preorder; that measurements and preparations are its channels is the modelling input |
| `Imin_admissible`, `Imax_admissible` | the two optimal extensions are admissible, under a preorder, classical monotonicity and bounded nonempty defining sets | **WEAKER**, same abstraction |
| `admissible_convex`, `forced_of_tight` | convex combinations stay admissible; a record whose two bounds meet has one admissible value | faithful to §2 in the abstraction |
| `affineIndependent_of_distinguishable`, `not_distinguishable_of_dependent` | perfectly distinguishable states are affinely independent, for affine effects on a real vector space | faithful to step 2's first sentence |
| `neg_log_le_entropy`, `neg_log_avg_le` | \(H\ge-\ln\max\) for one probability vector; Jensen for the logarithm | the two inequalities behind \(H(W\mid M)\ge-\ln P_{\mathrm{guess}}\) |

`formal/lean/GTAO/Rnd/CopyAdditivity.lean` (added after the first independent read) holds the GPT-specific steps of §4: a joint measurement on product states, sliced by a fixed state of one copy, is a measurement of the other (`slice_right`, `slice_left`; **WEAKER**: composite effects are given as bilinear maps on product states, and the tensor-product construction is not formalized); the slice commutes with averaging (`average_slice`); a marginal of a decomposition is a decomposition (`marginal_decomposition`); and the chain bookkeeping in both directions (`chain_bound`, `chain_bound_ge`). The chain rule of mutual information is not formalized.

Not in Lean: the assembly of step 2 on a GPT record (measurements, outcome distributions, attainment of \(P^\ast_{\mathrm{guess}}\)); \(I_{\max}=\ln k\) on distinct pure states; the assembly of §4.

## 7. Prior art, with labels

| Source | What it already has | Label here |
|---|---|---|
| Gour and Tomamichel 2020, doi 10.1103/PhysRevA.102.062401 | minimal and maximal extensions of a classical monotone; every monotone extension lies between them | **KNOWN**: §2 is this theorem |
| Barnum, Barrett, Clark, Leifer, Spekkens, Stepanik, Wilce and Wilke 2010, doi 10.1088/1367-2630/12/3/033024 | measurement entropy and mixing entropy; equal in classical theory (Shannon) and quantum theory (von Neumann), different in general | **KNOWN**; already Route 4 at `theory/QUANTUM_RECORD_PRICE_2026-11-24.md:130` |
| Short and Wehner 2010, doi 10.1088/1367-2630/12/3/033023 | one measure reducing to Shannon and von Neumann entropy; no reasonable subadditive conditional entropy with non-local boxes | **KNOWN**; the non-uniqueness of a GPT memory coordinate (`theory/RECORD_COST_CHAIN_2026-11-25.md:54`) |
| Kimura, Nuida and Imai 2010, doi 10.1016/S0034-4877(10)00025-X | three entropy-like quantities on any GPT, equal to Shannon and von Neumann entropy classically and quantumly, different in some GPTs; a bound on accessible information in any GPT | **KNOWN**: GPT accessible information and its bounds predate this note |
| Müller and Masanes 2013, doi 10.1088/1367-2630/15/5/053040 | information-theoretic postulates that select the three-dimensional Bloch ball | **KNOWN**; context for the record-cost chain's dimension step, not used here |
| Hardy 2001, arXiv quant-ph/0101012; Chiribella, D'Ariano and Perinotti 2011, doi 10.1103/PhysRevA.84.012311 | reconstructions of quantum theory from operational axioms | **KNOWN**; this note reconstructs nothing |
| Barnum, Barrett, Leifer and Wilce 2007, doi 10.1103/PhysRevLett.99.240501 | broadcasting possible exactly for states in a simplex of jointly distinguishable states | **KNOWN**; same family as §3 |
| Wootters, in DiVincenzo, Leung and Terhal 2002, doi 10.1109/18.985948 (cited in DiVincenzo et al. 2004, doi 10.1103/PhysRevLett.92.067902) | Wootters' chain-rule argument, given in DLT 2002 §VII-A for LOCC measurements on separable states; the global-measurement case for any states is the same argument | **KNOWN**; the quantum case of §4 |
| Müller-Hermes and Reeb 2017, doi 10.1007/s00023-017-0550-9 | monotonicity of quantum relative entropy under positive trace-preserving maps | **KNOWN**; §4 |
| Aubrun, Lami, Palazuelos and Plávala, arXiv:1911.09663 | the minimal and maximal tensor products of two cones agree exactly when one factor is classical | **KNOWN**; same family as §3 |
| Matsumoto, arXiv:1311.4722 | minimal (measured) and maximal (reverse-test) quantum f-divergences | **KNOWN**; the divergence analogue of \(I_{\min}\) and \(I_{\max}\) |
| Ono, Umekawa and Tajima 2026, arXiv:2605.12331 | information thermodynamics in GPTs, with the accessible-information entropy among the GPT entropies compared; work bounds depend on which entropy a measurement respects | **KNOWN**; nearest work on a heat floor for non-classical records; it does not settle E3 against E3′ |

DOIs above resolved on the Crossref API on 29 November 2026 with matching titles and authors; Hardy, Aubrun et al., Matsumoto and Ono et al. are arXiv identifiers, checked on arxiv.org the same day. Barnum et al. 2010's mixing entropy is the single-state analogue of \(I_{\max}\).

## 8. Forced, assumed, and what is not shown yet

- **Forced by A1–A7 and Theorem R1 alone:** nothing on a non-classical record (C1).
- **Forced given E1 and E2:** the interval \([I_{\min},I_{\max}]\) on every record; a single value exactly on simplices (C2, C3).
- **Not forced given E1, E2 and A5, in any composite of the setting:** a single value (C4).
- **Assumed to get a single value:** E3 (\(f\le I_{\min}\), giving main's total reading) or E3′ (\(f\ge I_{\max}\)). Neither is derived. The heat floor (`CORE.md:70`) is proved for classical bipartite chains and diffusions, so it does not choose between them yet.
- **The ratio \(\kappa_D/\kappa\) (T74).** E1 rules out the pinch \(P_D\) as *the* memory coordinate (it is 0 on a classical copy with \(I>0\); `theory/QUANTUM_RECORD_PRICE_2026-11-24.md:73`). It says nothing about a second coordinate beside it. The ratio stays open.
- **Not shown yet, and no next test named yet.** The step first named here (whether \(I_{\min}\) is additive over gbit composites) is settled on paper by §4, and so is the obvious second one (additivity of \(I_{\max}\)). What stays open is whether a heat floor for a non-classical record, if one is proved, satisfies E3 or E3′; the nearest work (Ono, Umekawa and Tajima 2026) finds that work bounds in GPTs depend on the entropy chosen, so that question is a research problem with no locked test yet.

## 9. Rung-3 outcome, against the locked table

| Outcome | Condition | Predicted | Found |
|---|---|---|---|
| R3-PASS | A1–A7 and Theorem R1 alone force a restriction | no | no (C1) |
| R3-CONDITIONAL | E1 and E2 force a restriction, and no unique value on a non-simplex | yes | yes (C2, C3; K1 pass) |
| R3-FORCED | E1 and E2 force one value on every record of some non-simplex system | no | no (C3) |

**Rung 3 (`theory/PHYSICS_CHAIN_2026-11-23.md:115`) is a miss as written**, with this diagnosis: the axioms do not reach non-classical records; the two natural extension conditions force an interval and not a price; additivity over copies cannot narrow it in any composite (§4); one named inequality would force the price. No next test is named yet (§8), so it is not yet an open miss in the sense of `CORE.md:165`.

## 10. Deviation note (appended 29 November 2026, after the first independent read)

`PREREG.md` stays locked and unchanged (sha256 in `PREREG.sha256`). Its §5 "next testable step" (`PREREG.md:80`), and the echoes of it first written in §4, §8 and §9 here, named gbit composite additivity of \(I_{\min}\) as "the first place this line can force something". That was wrong: the chain-rule argument now in §4 settles it on paper for every composite of the setting, before any computation. The independent reader of #328 found it (finding B1). A preregistered computation of it was started on a separate branch (draft PR #330, `gbit-additivity-2026-11-29`). Its own prereg §2 states the same proof, and that PR is closed without merge. The lines changed by this note: §0 bullets 2, 4 and 6, §2 (the definition of \(I(W;S)\)), §3 (the conditions on the generalisation), §4 (rewritten), §6, §7, §8 and §9. The process miss is `QREC-NEXT-1` in `process/FAILURES.md`. No check, number or locked outcome changed.

