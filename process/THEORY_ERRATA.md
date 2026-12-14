# THEORY.md errata (the file is frozen and is not edited)

*Wednesday 2 December 2026 (America/New_York). `THEORY.md` is a frozen archive: `tools/verify_locks.py` fails if its blob changes (`process/LOCKED_BLOBS.txt`), and only Chad can authorize a change to the frozen row; none is planned ([LOCK-V1.5, unranked register](../README.md#open-not-ranked)). This page records, beside it and without editing it, what is stale in it. It changes no claim, status or proof.*

## 1. Which file governs

`THEORY.md:3` says "This file is the one canonical statement of the theory; where anything else in the repository disagrees, this file governs." That sentence is stale (v2.4 wording). **`CORE.md` governs the cost and the argument, and the headline ledger in `measurement/CLAIM_MAP_v2.md` governs statuses** (`CORE.md:15`; the [theory index](../theory/README.md); `process/FAILURES.md` row `T40-STALE-1`, 27 November 2026: "CORE governs the cost, the heat display is adopted, THEORY.md is a frozen archive"). Where `THEORY.md` and `CORE.md` disagree, read `CORE.md`; the main case is §3, which still prints the five-term sum (`CORE.md:15`, §1). The line 3 pointer "`measurement/CLAIM_MAP_v2.md` (v2.89)" is also a version as of freeze; the ledger is live.

## 2. A clause the ledger marks false

`THEORY.md:179` (CX2) says parts merge iff the price-of-anarchy gap exceeds \(J_{\mathrm{coupling}}\). It is labeled a conjecture there. Ledger row **SWARM-MERGE** has status `false` for the unqualified clause (false as stated in class MG: with public reads and every member holding strictly less than half the stake, no merger is stable against a member leaving [at exactly half, the post-exit equilibrium decides]; with excludable reads a gap above the coupling can leave the core empty), an open miss with excludability and sub-coalitions deciding. Read the clause as: **false as stated; see SWARM-MERGE.** The "proved half" and the class results (a)–(c) in the same bullet keep their own ledger rows.

## 3. Pointers that moved (the 27 November layout move)

Each path below is named in `THEORY.md` at the lines shown and is not at that path in the tree. `tools/movemap.py` maps old to new; every one but `reference/THEORY_v2.0.md` resolves to a tracked file.

| path in THEORY.md | lines | where it is now |
|---|---|---|
| `figures/face.png` | 65 | `records/figures/face.png` |
| `figures/face_collapse.png` | 67 | `records/figures/face_collapse.png` |
| `figures/face_map.py` | 495, 517, 569, 571 | `records/figures/face_map.py` |
| `figures/face_placements.md` | 59, 59, 67 | `records/figures/face_placements.md` |
| `figures/face_subadd.py` | 67, 511, 583 | `records/figures/face_subadd.py` |
| `figures/face_systems.py` | 59 | `records/figures/face_systems.py` |
| `prereg/ROBUST-SLACK/PREREG.md` | 590 | `records/prereg/ROBUST-SLACK/PREREG.md` |
| `reference/THEORY_v1.4.29.md` | 348, 554, 577, 600 | `records/reference/THEORY_v1.4.29.md` |
| `reference/THEORY_v2.0.md` | 3 | not in the tree; permalink `https://github.com/Chad-Mitchell/theory-of-adaptive-organization/blob/1eed183f3888e8e3eead5956bbf1e8cb4233510a/reference/THEORY_v2.0.md` |
| `reviews/audit_2026-11-19/AUDIT.md` | 580, 581, 582 | `records/reviews/audit_2026-11-19/AUDIT.md` |
| `reviews/coadaptation_2026-11-21/REVIEW.md` | 179 | `records/reviews/coadaptation_2026-11-21/REVIEW.md` |
| `reviews/master-equation_2026-11-19/REVIEW.md` | 424, 579 | `records/reviews/master-equation_2026-11-19/REVIEW.md` |
| `reviews/night1/formal/AXIOMS.md` | 39 | `theory/axioms/AXIOMS.md` |
| `reviews/night1/formal/THEOREMS.md` | 330, 358, 535, 574 | `theory/axioms/THEOREMS.md` |
| `reviews/night1/formal/checks/s5_phase.py` | 330, 535 | `theory/axioms/checks/s5_phase.py` |
| `reviews/night2/N12_REFEREE.md` | 364, 539 | `records/reviews/night2/N12_REFEREE.md` |
| `theory/BOOKENDS.md` | 552 | `records/theory-history/BOOKENDS.md` |
| `theory/GENERAL_THEOREM.md` | 240, 267, 332, 398, 400, 404 … | `records/theory-history/GENERAL_THEOREM.md` |
| `theory/SWARM_RULE_2026-11-23.md` | 119 | `theory/swarm/SWARM_RULE.md` |

Paths of `theory/` files that moved again on 2 December 2026 (physics cluster, litmap, four application notes) resolve through `archive/MOVES.tsv`; see `archive/INDEX.md`.

## 4. A shorthand that drops its condition (CT11, `THEORY.md:91`, `:321-330`)

CT11 item 2 reads "Look up rather than hold iff q > q_c = (μu − h)²/(2cW)", with holding priced as min over T ≤ τ_life. The proof prices holding at the interior optimum, so the item holds only where the interior refresh interval is feasible. The full statement is Theorem 8 (`theory/axioms/THEOREMS.md`): lookup beats *interior* holding iff q > q_c, and a refresh band exists iff μu·τ_life > 2c + h·τ_life. The best retained plan refreshes every T = min{τ_life, √(2c/(Wq))} and is kept iff h + c/T + WqT/2 ≤ μu. Check: c = W = τ_life = 1, h = 0, μu = 1/2, q = 1/16 gives q < q_c = 1/8, yet freezing costs 33/32 and lookup 1/2, so lookup wins. A seeded scan over T on 3,000 random parameter sets (`theory/derivation-map-2026-12-09/checks/ct11_mode_checks.py`) agrees with the retained-plan rule on all 3,000 and with the one-line shorthand on 2,440. Item 1 has the same gap: q ≤ q_f makes freezing the best *retained* plan, and freezing is best overall only if its cost is also at most μu; in the same example q = 1/16 is below q_f = 2, yet lookup wins. The ledger row CT11 and `theory/unified-2026-12-05/COMPANION.md` now carry the corrected wording; `THEORY.md` is not edited.

## 5. The CT31 price-of-anarchy bound needs one common read price (`THEORY.md:179`, `:491`, `:567`)

CT31 states \(\mathrm{PoA}\le(N+1)/(2\sqrt N)\) for the shared-driver class, but the derivation (`THEORY.md:491`) is the equal-read-price case: with prices \(c_i\), the party with the largest \(w_i/c_i\) is the one that reads at Nash, and the bound does not follow. Check (Dec 2026): \(q=2\), stakes \((1,200)\), read prices \((1,100)\) give the second party reading alone at total \(F=\sqrt2\), Nash total cost \(100\sqrt2+201/\sqrt2=283.5498\), joint optimum \(2\sqrt{201}=28.3549\), ratio \(10.00003\) against the stated bound \(3/(2\sqrt2)=1.0607\). Read the bound as holding at one common read price. Also, when the largest stakes tie, only the total read \(F_a\) is determined; "the largest-stake party reads alone" is then not unique. `CORE.md:79`, `theory/COADAPTATION.md:71` and `theory/MASTER_EQUATION.md:237` carry the scope; `THEORY.md` is not edited.


## 6. The per-window ruin budget, and "stops at B_min" (CT25, `THEORY.md:402`; `:82`, `:186`)

The union bound \(\varepsilon_r\tau/T_h\) is a sufficient per-window budget, not the exact one: for \(n\) independent windows the exact per-window budget is \(1-(1-\varepsilon_r)^{1/n}\). Separately, the clauses "and stops at B_min" (`THEORY.md:82`) and "and stops at B_min (CT22)" (`THEORY.md:402`) are not established: the survival lemma (CT22) says no design is *certified* below B_min by a sufficient bound, which does not show that the strengthening-under-stress effect stops there. Keep "needs an adaptation rule (K7, open)" and drop the rest. Found in the Track 5/6 errata pass (12 Dec 2026). `THEORY.md` is not edited.

## 7. CT22 at the slack edge, and what its certificate bounds (`THEORY.md:440`)

At \(B = B_{\mathrm{slack}}\) the constraint is active at equality with \(\mu_s = 0\), so "for \(B \ge B_{\mathrm{slack}}\) the constraint is slack" should read slack only for \(B > B_{\mathrm{slack}}\). The certificate bounds the scalar diffusion approximation (Lemma B9). It does not bound the original squared-error check cycles: a one-cycle lower bound exceeds the claimed lifetime bound (Track 6, `reserve.py`). `THEORY.md` is not edited.

## 8. CT40 states its stressor loosely (`THEORY.md:587`)

The CT40 row's stressor is the variance (power) scale, not \(\sigma\). The result is Taleb–Douady convexity in that variable, not their full fragility definition, which also needs a severity or tail-sensitivity constraint. The matching live edits are in `theory/ROBUSTNESS.md` §6 and R2-a (R2-a's \(B \ge z_\varepsilon\sigma\sqrt\tau\) is a terminal-value tail; the first-passage tail is \(2\bar\Phi(z)\), Lemma B8). `THEORY.md` is not edited.

## 9. Classical versus quantum tracking (13 December 2026)

`theory/keepers-2026-12-12/CLASSICAL_VS_QUANTUM_TRACKING.md` labeled its envelopes **PROVED** and attached confidence 98–99%. The note contains no derivations. `theory/keepers-2026-12-12/code/tracking_floor_checks.py` recomputes stored closed forms. It does not prove that a minimum is global. The same note said quantum memory adds no edge over classical memory, and that the decay-budget envelope \(Q_R\) is the best qubit over all qubit memories. `theory/README.md` repeated the quantum-edge sentence. `THEORY.md` is not edited.

Corrected reading, now in the note:

- Those envelopes are a proof sketch, numerically checked. The confidence percentages are removed.
- The information floor, heat at least \(2rz\operatorname{atanh}z\), binds finite-dimensional Gibbs-preserving quantum memories too. A reversible classical rotor with Gibbs resets approaches it at a bounded bath rate (heat 0.0719 at contrast 0.1886, \(M=512\), \(V=10^5\), matching the certificates). A single qubit does not reach it. The comparison at matched resources, such as a quantum rotor or oscillator, is open.
- \(Q_R\) and \(Q_E\) are proof sketches for the narrow classes stated: longitudinal damping \(g\le\Gamma\) (automatic for a phase-covariant or Davies generator) and a population-escape cap. Over all qubit memories, under the spectral cap alone, \(Q_R\) is not optimal (13 December 2026): cap-feasible commuting-class qubits (\([H,\tau]=0\); longitudinal damping \(g\approx 1.14\text{--}1.16\,\Gamma\), outside \(Q_R\)'s class \(g\le\Gamma\)) beat it at \(z=0.50\) (heat \(0.885550\) vs \(Q_R=0.935160\)) and at \(z=0.59\) (heat \(1.481084\) vs \(Q_R=1.649947\)); a reported search, not reproduced by the two-point check `theory/keepers-2026-12-12/code/qubit_beats_QR_check.py`, places the crossover near \(z\approx 0.335\). At the benchmark \(z_*=0.1879424\), a reported search, also not reproduced by that check, finds a commuting-class design equal to \(Q_R(z_*)=0.0839947\) to about \(10^{-11}\); whether \(Q_R\) is optimal there is still open. The two checked devices pass the spectral cap and have longitudinal damping above \(\Gamma\), so they do not refute the narrower bound \(g\le\Gamma\). Driven qubits, whose Hamiltonian does not commute with \(\tau\), reach lower values of \(\operatorname{Tr}[(L\rho)\log\tau]\), but that quantity is not the heat delivered to the bath when a drive does work, so they are not counted. No design found lies below the classical information floor. Whether the escape-budget envelope \(Q_E\) is best over all qubit memories is not decided here. The x-axis partner in the recorded check misses: heat \(1.648346>1.640105\) at contrast \(0.589106\). The audit used a different partner, about \(n-sk\); the failure log reports \(1.648346<1.649947\) at \(0.590000\). That second construction is not in the check script, so this note does not call it reproduced. The x-axis check does not refute that construction.
- The x-axis partner is recorded in `theory/keepers-2026-12-12/code/anisotropic_qubit_check.py`, which asserts the heat is above \(Q_R\) at the achieved contrast. It is not the audit's \(n-sk\) partner. Axis \(n=e_3\), \(A/\Gamma\) with entries \(0.84, 1.14, 1.001\) and off-diagonal \(0.1\) in the \(xz\) block, \(\omega=-\Gamma\), plus its \(\pi\) rotation about \(x\). It is Gibbs-stationary and completely positive. Its fastest relaxation mode decays at \(0.999563\Gamma\). At Gibbs bias \(t=0.885208186\) the contrast is \(0.589106\), the heat \(\operatorname{Tr}[(L\rho)\log\tau]\) is \(1.648346\), and the Kossakowski minimum eigenvalue is \(0.015816\) per unit \(\Gamma\). A sketched bound for the spectral-cap class is heat at least \(0.0810927\) at \(z_*\); the derivation was not fully re-verified.
- A three-state driven jump memory beats \(J\) by about 0.0203%, not about 0.01%. The exact infimum stays open.
- The event-driven heats 0.0800 and 0.0747 are not reproduced by any script in the repo and are unverified.
