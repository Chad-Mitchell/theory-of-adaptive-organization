# Derivation map: does each result follow from the core design problem?

*Wednesday 9 December 2026 (America/New_York). Making the repository one theory: for every status-carrying claim in CORE.md and README.md, every case on the applications page, every swarm-rule clause and §11 row, the scaling and compact-design results CORE cites, and the repository-pipeline note's sections 4-5, whether it follows from the design problem and how. Phase 1 was read against main at `e85e532c` and reviewed three times (two grok-4.7 runs and one gpt-6.2-astra run, "Review record" below). Phase 2 rebases onto `a4b434b6`, which merged PR #374's obedient-design program (`tools/obedient_lp.py`), and corrects at their sources the seven claims the audit found wrong as stated; their rows say "corrected". A row's class is the class of the claim as the repository now states it; "was C-inc" records the merged form.*

## The core every row is read against

- **The design problem.** \(V_\epsilon=\inf_{u:\,r_u\le\epsilon}(c_u+w\,d_u)\) over complete plans \(u\) that use only the parts' actual records, signals, clocks and opportunities (`CORE.md:9-11`). Per run or per unit time, as specified (`CORE.md:9`). Equivalent frontier form \(\inf_d[F_\epsilon(d)+wd]\) (`CORE.md:13`; proof `theory/final-form-2026-12-07/ITEM_01_unifier.md:25-31`).
- **Theorem U.** Subtract the totals of two feasible plans (`CORE.md:5,13`; proof `ITEM_01_unifier.md:25-31`).
- **Theorem D.** A finite, fully specified menu attains a minimum; the construction returns it or certifies infeasibility (`CORE.md:27-29`; proof `theory/final-form-2026-12-07/ITEM_02_design.md:14-29`; solver `tools/design_solver.py:1-39`). Its input table says a cooperative designer "cannot impose its optimum on autonomous agents by definition" (`ITEM_02_design.md:20`).

## Classes

| class | meaning |
|---|---|
| **A** | A direct instance: the plan menu, charge, loss, ruin, cap and stake can be named, and the result is the optimum of \(V_\epsilon\), Theorem U on two named plans, or a statement about computing \(V_\epsilon\). "Per-part A" means the part is a lone designer with the others' rules held fixed, the case `CORE.md:77` says U and D cover unchanged. |
| **B-eq** | Equivalent under named conditions: stated in another form (per-part \(J_i(T)\), per-unit-time renewal cost, a worst-case ordering, a per-transition cap). The mapping and its conditions are given. |
| **B-ing** | An ingredient: a bound or identity on one term of \(V_\epsilon\) (\(c_u\), \(d_u\) or \(r_u\)), such as the bit floor, the heat floor or the accounting identity. It enters \(V_\epsilon\) through \(F_\epsilon\) (`CORE.md:13`) or as a constraint; it is not itself an optimum. |
| **B-obd** | Strategic: self-interested parts, where one designer's \(V_\epsilon\) does not by itself apply (`ITEM_02_design.md:20`). Recovered as a feasible point, an optimum or an infeasibility of the obedient program, \(V_\epsilon\) with obedience and participation rows (`CORE.md:79`; `tools/obedient_lp.py`; `theory/applications/multi-agent-governance-2026-12-09/NOTE.md` §2, §8), under the conditions named in the row. Phase 1 called these B-pend (pending that program). |
| **C-ext** | Correct and correctly scoped, but it rests on something outside \(V_\epsilon\): equilibrium with no designer, equilibrium selection, selection or learning dynamics, or a different objective. No false positive as long as the label says so. |
| **C-inc** | Inconsistent with CORE, or wrong as stated: a false positive. |
| **C-stale** | Cites or uses a form that the current CORE has replaced. |
| **C-ref** | A claim the repository already marks false; recorded so the count is complete. |
| **D** | Not a derivation claim: hypothesis, conjecture, measurement, simulation, interpretation, convention, open item or scope statement. Checked that its label says so. |

A row with two classes (for example "A / C-ext") holds two claims in one sentence; it is counted once, under its first class, and the second is noted.

## Summary

<!-- counts are recomputed by checks/count_classes.py -->
| class | rows | of which |
|---|---|---|
| A | 71 | A 71 |
| B | 51 | B-eq 16, B-ing 30, B-obd 5 |
| C | 14 | C-ext 11, C-inc 0, C-ref 3, C-stale 0 |
| D | 27 | D 27 |
| total | 163 | |

Rows with a second class: A 5, B-eq 5, B-ing 6, B-obd 4, C-ext 10, C-ref 4, D 4.

No row is C-inc as the repository now reads. Nine rows were C-inc as merged and are corrected in phase 2: S05, S06, S07 and P03 (one error, two pages), K37 and S21 (merging at a tie, one error), P26d, P26e, S20 and P20. No row is pending: the phase 1 B-pend rows are B-obd or, for coalition-proof enforcement, OPEN.

**What the map finds.**

1. **The top is one piece.** Theorem U, Theorem D, the solver, the lottery program, the cap price, the scaling results, the compact method's bounds, the worked design, memory, sensing, pooling, layers, splitting, hierarchy, probing, repair, survival, hidden regimes, steering and the repository pipeline are direct instances of \(V_\epsilon\) or statements about computing it, with their proofs in `ITEM_01_unifier.md`, `ITEM_02_design.md`, `ITEM_03_dynamic.md`, `ITEM_04_terms_cap.md`, `SCALING.md` and the design-large note.
2. **The swarm rule's single-part clauses are the core read for one part.** Stay, leave, reach, the tamper choice, the aligned-part-never-tampers result and the rewritten-stake results are per-part instances of \(V_\epsilon\) with the whole's rules held fixed (`CORE.md:77`); remove-or-reprice and re-form are the whole's \(V_\epsilon\) under named conditions. The swarm page derived them from the frozen `THEORY.md` only; its new §12 gives each route. Checked numerically: the stay condition equals the per-part stay-versus-leave comparison with 0 mismatches in 2,994 draws (check C1).
3. **The strategic results now derive through the obedient program.** PR #374 added the program phase 1 called the bridge: \(V_\epsilon\) with obedience and participation rows (`CORE.md:79`, `tools/obedient_lp.py`). Team shares (CT31), Lindahl transfers and the stake-proportional shares of the swarm rule make obedience free, so the followers' optimum stands, under named conditions: the same options and information, every cost shared, including the priced ruin term under a cap, and, for Lindahl, an interior optimum. Clarke's rule is a feasible point and Green–Laffont an infeasibility on an open domain of stakes. Merging is a participation test over coalition values. These rows are B-obd; none is left pending.
4. **What does not derive, and why.** Equilibrium selection without a mediator (CA1, CA5, COAD-F*, gatekeepers, SWARM-CRED's hysteresis, Nash-point existence), unmediated cheap talk (SWARM-TELL), cycling, coalition-proof enforcement (a disjunction, not a linear program), heat floors as physics, statistical inference about inputs, and the selection route itself (`CORE.md:144`: "not a consequence of U, D") are C-ext: correct where labelled, and outside one designer's \(V_\epsilon\) by construction. Three claims the repository already marks false are C-ref.
5. **Seven claims were wrong as stated (C-inc) and are corrected here at their sources, ledger rows and citing pages:**
   - **Channel tampering** (S05): the tamper test compared a channel tamper with open deviation wrongly. Corrected: enforcement tamper iff \(K<\min(D^{\text{enf}},e)\); channel-only iff \(K<\min(D^{\text{ch}},e-w_i(r_\infty-g_i))\) (check C3).
   - **Unshared cap and collateral examples** (S06): the gain is 0.3365, not 0.2734; a cap's price restores zero gain only at its supporting price; the collateral example used a schedule that was not the whole's optimum (check 10, C7).
   - **The alignment "iff"** (S07, P03): sufficiency holds generally; the converse only at an interior optimum (C1b, C2b).
   - **Merging under public reads at an exact half** (K37, S21): a symmetric exit equilibrium makes the merger stable; the result now requires every share below one half (C8).
   - **The third review read** (P26d): a read bought after seeing the cheap review's count strictly pays at \(w=30\), \(q=1/3\) (C9).
   - **The 47% catch threshold** (P26e): needed only for independent catches; 7/16 for an all-or-none reader (C10).
   - **The memory's heat at full tamper** (S20): its sign is that of \(J_M-J_S\) (C11).
   The memory rule as applied (P20) was a further false positive found in phase 1: the barrier rule needs the gap observed between re-checks; the clock rule is now on the page.
6. **No C-stale claim in CORE or README.** The swarm page's `THEORY.md` citations stand beside its new §12. The archived summary-gap note cites CORE lines that have since moved (`archive/applications/MEMORY_MISS_COST_BOUNDS_2026-11-24.md:48`, archived).
7. **One understated result.** "Higher stakes buy more judgment" is stated for a slack or absent cap (`README.md:31`). The two-inequality proof needs only a menu and cap that do not depend on the stake, with attained optima: add \(c_u+wd_u\le c_v+wd_v\) and \(c_v+w'd_v\le c_u+w'd_u\) to get \((w'-w)(d_v-d_u)\le0\). Not changed in `README.md` (its front-page wording is outside this pass); listed in the fix list.

## The map

Sources are file:line on main at `a4b434b6` with this page's corrections applied. Line numbers of unchanged files are as at `e85e532c`. "Proof read" names the lines opened for this map.

### CORE.md

| id | claim (short) | class | mapping or reason | sources (proof read) | fix |
|---|---|---|---|---|---|
| K01 | The design problem \(V_\epsilon\); restriction cannot lower it; a free ignorable option cannot raise it; frontier form (`CORE.md:9-13`) | A | The definition itself; restriction and union identities proved by infimum algebra. | `ITEM_01_unifier.md:25-31` | none |
| K02 | Theorem U (`CORE.md:5`) | A | Subtract \(J(u)\) and \(J(v)\) on the feasible set \(r\le\epsilon\). | `ITEM_01_unifier.md:25-31` | none (the astra review found `ITEM_01_unifier.md:14` credits prior work and `:25-31` proves U; no status edit) |
| K03 | Hypothesis sentence (`CORE.md:7`) | D | Labelled hypothesis; byte-identical to `README.md:7` (checked). | `CORE.md:7`; `README.md:7` | none |
| K04 | Thermal cost \(J=\dot Q+w\,E[\ell]\), \(P(\text{ruin})\le\varepsilon\) (`CORE.md:15-19`) | B-eq | \(V_\epsilon\) per unit time with \(c_u=\dot Q\), the memory bath's heat rate. Conditions: steady state or stated long-run average; every other charge zero or fixed across compared plans; ruin defined over a stated horizon. | `theory/GENERAL_FORM_PHYSICS_2026-11-22.md:25-29` | applied in phase 2 |
| K05 | Which text governs (`CORE.md:21`) | D | Governance statement. | — | none |
| K06 | Theorem D: existence and finite construction (`CORE.md:27`) | A | Minimum of \(V_\epsilon\) over a finite nonempty feasible menu; enumeration of legal tables on actual information sets. | `ITEM_02_design.md:14-29` | none |
| K07 | The solver carries out D for deterministic and public-lottery designs (`CORE.md:27`) | A | Rows per legal policy; deterministic scan; lottery on the lower hull with a verified supporting price; one witness per nondominated score. Private coins are not handled, as CORE says. Brute-force agreement: `theory/design-solver-2026-12-08/NOTE.md:47`. | `tools/design_solver.py:1-39,397-441` | none |
| K08 | No deterministic polynomial-time exact algorithm for all finite inputs (`CORE.md:27`) | A | A statement about computing \(V_\epsilon\): deciding zero team loss is NP-complete on explicit trees; compact partially observed and decentralized dynamics carry the known PSPACE and NEXP bounds (KNOWN, `SCALING.md:27`), transferred by a charge \(K-g\) per stage (`:29`). | `theory/design-solver-2026-12-08/SCALING.md:3,27-29` | none |
| K08b | With supplied small-width factorizations and a free common draw, one ex ante cap is exact by price search; one cap on deterministic builds is weakly NP-hard already at width zero (`CORE.md:27`) | A | Computing \(V_\epsilon\): the supporting price and one- or two-build solutions exist by `CORE.md:124-128` and `ITEM_02_design.md:31-36`; the algorithm finds them without listing the frontier. Without the lottery, SUBSET SUM reduces to the pure capped problem with unary factors. | `theory/design-solver-2026-12-08/SCALING.md:3,65,73` | none |
| K09 | Compact method: finest additive modules (`CORE.md:27`) | B-ing / A | Möbius inversion identifies the additive scopes of each supplied score over all builds, an identity on the cost and risk tables, not on optimized values (\(J=0\) and \(J=x_1x_2\) have the same minimum and different partitions): B-ing. Solving the modules separately is \(V_\epsilon\) on a separable menu: A. Check C5. [Revised after the astra review, item 19.] | `theory/design-large-2026-12-08/NOTE.md:3,39,43-45` | none |
| K09b | Signed envelopes and two cap calls: \(L\le V\le U_{\text{conservative}}\); an empty relaxed slice certifies infeasibility, an empty conservative slice does not; replay of distinct builds (`CORE.md:27`) | A | Bounds on \(V_\epsilon\) from sign bounds on the omitted terms, each a feasibility argument on the same menu; they hold under every permitted common lottery. | `theory/design-large-2026-12-08/NOTE.md:63-73` | none |
| K09c | An optimal width-one cut for a specified error budget (maximum-weight forest) | B-ing | A bound on the omitted terms of \(c_u\) and \(r_u\) (the envelope widths), minimized over cuts; an approximation step, not an optimum of \(V_\epsilon\). | `theory/design-large-2026-12-08/NOTE.md:55` | none |
| K10 | Lottery LP, two-row mixture for one cap, private coins give a polynomial program, backward risk–cost recursion (`CORE.md:29`) | A | The feasible set of \(V_\epsilon\) under a free common draw is the hull of rows; one cap gives at most two rows. | `ITEM_02_design.md:31-36,45`; `ITEM_01_unifier.md:75` | none |
| K11 | Task distribution; worst-cost or worst-regret family (`CORE.md:31`) | A / B-eq | A for a task distribution (one plan facing the joint draw). The worst-case family replaces the expectation by a declared ordering: B-eq, conditions as CORE states (finite family, per-task caps, hidden lottery). | `ITEM_02_design.md:31-43` | none |
| K12 | The two-terminal design, 31/64 at cap 1/16 (`CORE.md:33`) | A | Theorem D on a named finite instance; path replay and encoder certificate. | `ITEM_02_design.md:87-113` | none |
| K13 | BLIND-BITS: any design at mean loss \(D<D_0\) moves at least \(\mathrm{kl}_2(D\|D_0)\) bits through paid ports (`CORE.md:39`) | B-ing | A constraint every plan with \(d_u\le D\) satisfies; it bounds \(F_\epsilon\). Not an optimum. | `ITEM_02_design.md:68-74` | none |
| K14 | PRICE-DERIVED: staked cost \(\ge\inf_{d\le D}[C^*(g(d))+wd]\) (`CORE.md:41-43`) | B-ing | Lower bound on \(V_\epsilon\) through \(F_\epsilon(d)\ge C^*(g(d))\) (`CORE.md:13`). Conditions: the cost curve covers the compared designs at the same boundary; bounded loss. | `ITEM_02_design.md:76-83` | none |
| K15 | When memory pays (`CORE.md:53`) | A | U between optimized no-store and store menus with a common baseline. | `ITEM_01_unifier.md:37-41` | none |
| K16 | Sensing: buy a read iff its fee is below the staked drop in Bayes risk (`CORE.md:55`) | A | U on one terminal decision with unchanged feasibility. | `ITEM_01_unifier.md:43-45` | none |
| K17 | Heat and tracking: bath heat \(\ge kT\times\) net learning rate (`CORE.md:57`) | B-ing | KNOWN physics bound on \(c_u\) in the thermal instance (K04). | `CORE.md:57` cites `theory/unified-2026-12-05/COMPANION.md#heat-and-tracking` (not reopened) | none |
| K18 | Sensing heat: fast-channel infimum, multiplier bound, strict XOR premium (`CORE.md:59`) | B-ing | Programs for the thermal instance's charge; the strict premium is a kinetic inequality, "not a consequence of subtraction" (`ITEM_01_unifier.md:45`). | `ITEM_01_unifier.md:45` | none |
| K19 | Pool (`CORE.md:61`) | A | U restricted to the isolated and shared implementation classes: pool iff \(nL-S>b\). | `ITEM_01_unifier.md:47-49` | none |
| K20 | Time layers; holographic store (`CORE.md:63`) | A | U on ordered prefixes; U on \(\inf_x[H(x)+wx]\) versus \(\inf_x[sH(x)+wx]\). | `ITEM_01_unifier.md:53,55` | none |
| K21 | Split: local decisions attain the central optimum (`CORE.md:65`) | A | Restriction of the central menu attains its value under the stated factorization. | `ITEM_01_unifier.md:57` | none |
| K21b | Split with approximate predictions: excess at most twice the accumulated cost and continuation errors; a joint cap needs slack (`CORE.md:65`) | B-ing | A bound on how far the local plan's \(V_\epsilon\) total is from the central one (local minimizers' regret \(\le2B\)). Added after review (item 10). | `theory/open-items-2026-12-05/NOTE.md:33` | none |
| K22 | Hierarchy; reusable record vs rebuild (H2) (`CORE.md:67`) | A | U with a zero task-error cap over trees and encoders. | `ITEM_01_unifier.md:54` | none |
| K23 | CT30: local trail updates match the central filter (`CORE.md:67`) | B-ing | An identity on \(d_u\) (two plans with equal loss), so U reduces to their charges. | `THEORY.md:489`; ledger `measurement/CLAIM_MAP_v2.md:563` | none |
| K24 | Screening boundary; cut query prices area (`CORE.md:69`) | B-ing | Sufficiency statements on \(d_u\) for exterior decisions; scaling of \(c_u\). | `CORE.md:69` links (not reopened) | none |
| K25 | A nested parent uses its child's minimized cost at the interface it supplies (`CORE.md:69`) | A | Partial minimization inside U, not a sum of stand-alone optima. | `ITEM_01_unifier.md:54` (last sentence) | none |
| K26 | A part stays if staying pays on its own account (`CORE.md:69`) | A | Per-part \(V_\epsilon\), stay versus leave (row S02). | see S02 | applied in phase 2 |
| K27 | A cheaper team design need not form when a member keeps the benefit without paying (`CORE.md:69`, SYNTHESIS) | B-obd | A participation failure: the team design violates some member's participation row (cost at most its outside option). With excludable reads and transferable cost the test is the core over coalition values, each a \(V_\epsilon\) (MERGE M1, M2, M5). | `theory/swarm-2026-11-27/MERGE.md:23-43` | none |
| K28 | Many parties: each faces \(V_\epsilon\) with the others' plans in its world; lone designer (`CORE.md:75-77`) | A | STRAT-BR's reduction: rivals' rules, states and draws enter D's world. | `theory/strategic-2026-12-07/ITEM_01_transfer.md:18-23` | none |
| K28b | The obedient program: with private recommendations, the best design with self-interested parts is \(V_\epsilon\) with linear obedience rows; ex ante, interim and per-branch caps are linear; without the rows it is the lottery program (`CORE.md:79`; GOV-OBEDIENT) | B-eq | \(V_\epsilon\) over the outcome distributions the parts will carry out (`CORE.md:9-11`), which, with a mediator, are the obedient ones (revelation principle; KNOWN). Conditions: weak implementation (the designer picks among obedient equilibria), a mediator, single-party deviations. Coalitions make obedience a disjunction (not an LP). Checked in #374 (checks 1d, 1e, 5b, 7b). | `theory/applications/multi-agent-governance-2026-12-09/NOTE.md:23-37`; `tools/obedient_lp.py`; `tools/test_obedient_lp.py` | none |
| K29 | Team: aligned shares \(s_i=w_i/W\) give the team optimum in the shared-driver class (CT31, CA1c) (`CORE.md:78`) | B-eq | Each party pays \(w_i/W\) of every cost, so \(J_i=(w_i/W)J_{\text{joint}}\); \(J_{\text{joint}}\) is a weighted potential (exact after dividing ledger \(i\) by \(s_i\)) and its minimum has zero potential-to-team gap, an algebraic identity. In the obedient program aligned shares make obedience free (#374 checks 3a, 7b). Conditions: the same plans and information, Nash play, CT31's aggregative convex class; under a ruin cap the shares must include the priced ruin term at the cap's supporting price (#374 check 3c). Off the class, aligned shares can leave worse strict Nash points (STRAT-ALIGN-GAP). Selection enters only the stationary distribution (C-ext). [Revised after both reviews; `CORE.md:78` now states the conditions.] | `THEORY.md:491`; `theory/strategic-2026-12-07/ITEM_01_transfer.md:72-74`; `CLAIM_MAP_v2.md:693,1197`; #374 NOTE §8 | none |
| K30 | Lindahl share \(-w_ig_i'(F^*)/c\) (`CORE.md:78`) | B-eq / B-obd | Each party's own \(V_\epsilon\) over the total has the team's minimizer iff its share is the Lindahl share, at an interior optimum \(F^*>0\) (strict convexity gives the "only if"). At a corner \(F^*=0\) the aligning shares form an interval (Astra example \(g_1=e^{-F}\), \(g_2=e^{-2F}\), \(c=6\); #374 check 7c). In the obedient program it is the first-order form of the externality transfer \(p_i=J+\lambda r-K_i+h_i\), which needs no interiority (#374 §8, checks 5a-5b). [Interior condition added after the astra review, item 9; now stated at `CORE.md:78` and `COUPLINGS.md:29`.] | `theory/swarm-2026-11-27/COUPLINGS.md:29-35` | none |
| K31 | Clarke pivot truthful, individually rational, subsidy below half the joint cost; no truthful, efficient, balanced rule on an open domain of stakes (`CORE.md:78`) | A / B-ing / B-obd | ST1: the same truthful report minimizes each party's cost for every report of the others, so truth is optimal without observing them (per-part A). ST0 is ex-post manipulability of stake shares. ST2 is an aggregate transfer bound at truthful reports, on deficit divided by \(J^*\) (B-ing). ST4 is the infeasibility of the reported-type program with efficiency, dominant-strategy truthfulness and exact balance, for \(N\ge2\) on an open domain; on finite type sets it can be feasible (#374 check 6b) (B-obd). [Revised after both reviews; the domain qualifier is now at `CORE.md:78`.] | `theory/swarm-2026-11-27/STAKES.md:11,21-45`; #374 NOTE §8 | none |
| K32 | Competition: Nash points, price of anarchy \(\le(N+1)/(2\sqrt N)\) (`CORE.md:79`) | C-ext | Nash equilibrium is outside one designer's \(V_\epsilon\); only the denominator (team optimum) is \(V_\epsilon\). Correctly labelled. | `THEORY.md:491`; ledger CT31 `CLAIM_MAP_v2.md:567` | none |
| K33 | CA1 reversibility iff potential; CA5; COAD-F1–F4 (`CORE.md:81`) | C-ext | Selection dynamics on the parties' costs \(J_i\); uses \(V_\epsilon\)'s objective as input, derives nothing from its optimum. | `theory/COADAPTATION.md:53,249-252`; `CLAIM_MAP_v2.md:912-917` | none (`CORE.md:79` now names CA1 and the gatekeeper result as selection results) |
| K34 | Gatekeepers (COAD-F6), SETTLE-M2, Theorem N (`CORE.md:83`) | C-ext | Stochastic stability and potential structure across levels. | `theory/nesting-2026-11-28/NESTING.md:13,37`; `CLAIM_MAP_v2.md:917,1100` | none (`CORE.md:79` now names CA1 and the gatekeeper result as selection results) |
| K35 | Swarm stay iff \(\lambda s_ic<w_i\Phi\) (`CORE.md:85`) | A | Per-part (S02); the obedient program's participation row (#374 §8). Exact for periodic, or state-independent renewal, reads against free exit; state-dependent schedules can do better (`THEORY.md:303`). | see S02 | none (`CORE.md:85` now states the route) |
| K36 | SWARM-CRED: all-follow and all-leave both stable, hysteresis (`CORE.md:85`) | A / C-ext | Each part's reply to \(n_{-i}\) is its own stay comparison (per-part A; off-profile updates need \(n_{-i}\) or a sufficient statistic, `CORE.md:9`). Existence of extremal equilibria, convergence within \(N\) rounds, and which one a population reaches are selection results (C-ext). With a mediator the obedient program selects all-follow (#374 check 7a). | `COUPLINGS.md:41-49`; #374 NOTE §8 | none |
| K37 | Merging depends on excludability and sub-coalitions; unqualified clause false (`CORE.md:85`) | B-obd / C-ref | M1, M2, M5: core and leave tests over coalition values, each a \(V_\epsilon\), with transferable cost and excludable reads (participation rows per coalition; B-obd). M3 (public reads) needs every stake share below one half: at exactly one half a symmetric exit equilibrium makes the merger stable (check C8) [was C-inc at the tie; corrected at `MERGE.md:31-35`]. M4 is a counterexample (A). The unqualified clause is false (C-ref). Enforcement under public reads stays open: coalition-proofness is not an LP (#374 §2). | `MERGE.md:23-43`; `checks/swarm27_checks.py:693-717` | none |
| K38 | STRAT-BR (`CORE.md:87`) | A | As K28. | `ITEM_01_transfer.md:18-25` | none |
| K39 | STRAT-SECURITY: robust D plus minimax; zero value on symmetric terms (`CORE.md:87`) | B-eq | Worst-case ordering over legal opposing columns: the robust form of `CORE.md:31`. The focal lottery's cap must hold against every legal column; the value-zero claim needs a hidden draw, skew-symmetric payoffs and the same effective mixed sets on both sides. Minimax KNOWN. | `ITEM_01_transfer.md:33-46` | none |
| K40 | STRAT-CAP-NASH false (`CORE.md:87`) | C-ref | Nash existence, outside \(V_\epsilon\); marked false with a witness. | `ITEM_01_transfer.md:55-60` | none |
| K41 | STRAT-CURRENT, STRAT-HARMONIC-TV, STRAT-ARMS (`CORE.md:87`) | C-ext / C-ref | Dynamics and decomposition of games under CA1 (C-ext). "Arms race = cycling" is marked false (C-ref). | `theory/strategic-2026-12-07/ITEM_02_cycling.md:34,44,57-71,82-93,96-111`; `CLAIM_MAP_v2.md:1198-1200` | none |
| K42 | Not covered (`CORE.md:89`) | D | OPEN statements. | — | none |
| K43 | T47 scoring convention; A7′ identity; cubic ordering (`CORE.md:93`) | D / B-ing | The convention restates `CORE.md:9` (\"score the paths its own actions produce\"): D. The A7′ identity is a proved identity on the scored process: B-ing. The cubic ordering is labelled CONJECTURE. | `ITEM_01_unifier.md:63` | none |
| K44 | Probing break-even fee (`CORE.md:95`) | A | U between deploy-now and probe-then-deploy. | `ITEM_01_unifier.md:65-71` | none |
| K45 | Survival as the task (H4) (`CORE.md:97`) | A | \(V_\epsilon\) with constant charge, \(w=1\), \(\ell=\mathbf 1_{\text{ruin}}\), vacuous cap; the least risk decides cap feasibility. | `ITEM_01_unifier.md:77-83` | none |
| K46 | Changing regimes, finite deadline (`CORE.md:103`) | A | D with regime on the path. | `theory/final-form-2026-12-07/ITEM_03_dynamic.md:16` | none |
| K47 | Discounted spend with undiscounted ruin; long-run average (`CORE.md:105-106`) | B-eq | Objective reweighted in time; ruin kept as a hitting probability. Conditions as CORE lists. | `ITEM_03_dynamic.md:18-23` | none |
| K48 | T11: negative mean drift does not force ruin; invariant-component bound (`CORE.md:108`) | B-ing | Property of \(r_u\). | `ITEM_03_dynamic.md:25` | none |
| K49 | What a miss changes (`CORE.md:110`) | A | U at the reached history over leave, diagnose, repair; risk–cost recursion with the cap at the root. | `ITEM_01_unifier.md:73-75` | none |
| K50 | Editing and forgetting: variance addition, switching band, age-only refresh (`CORE.md:112`) | B-eq | Variance addition is B-ing on \(d_u\); the band is U with directed edit fees; age-only refresh is per-unit-time \(V_\epsilon\) by renewal cycles. | `ITEM_03_dynamic.md:35,43,47` | none |
| K51 | CL11 mobility; two agents copying alternate forever (`CORE.md:114`) | A / C-ext | Mobility is a choice of kernel priced in U (A). Non-convergence of simultaneous copying is dynamics (C-ext). | `ITEM_03_dynamic.md:53-55` | none |
| K52 | Theorem E typed accounting (`CORE.md:120`) | B-ing | Identity on \(c_u\): regrouping leaves \(V_\epsilon\) unchanged. | `theory/final-form-2026-12-07/ITEM_04_terms_cap.md:16` | none |
| K53 | R1 priced sum; IP5 false (`CORE.md:122`) | B-ing / C-ref | R1 gives \(c_u\) a priced form under its axioms; IP5 is marked false. | `theory/REPRESENTATION.md` (cited) | none |
| K54 | Theorem Pε: supporting price for the cap (`CORE.md:124-128`) | A | Lagrange duality of \(V_\epsilon\) on a finite menu with free lotteries. | `ITEM_04_terms_cap.md:52`; solver check `design_solver.py:427-430` | none |
| K55 | Which assumptions travel (`CORE.md:134-138`) | D | Scope statements; :136's bit inequality is K13. | — | none |
| K56 | Sharpening and its test (`CORE.md:144-152`) | D | CONJECTURE/OPEN; CORE says it is "not a consequence of U, D". | `CORE.md:144` | none |
| K57 | Copying ranks by mean log offspring; Moran weights \(\propto e^{-\beta J}\) (`CORE.md:158-160`) | C-ext | Selection layer; takes \(J\) as an input. KNOWN. | `CORE.md:158-160` | none |
| K58 | Four conditions for approach (`CORE.md:164-167`) | D / C-ext | SIMULATION and INCONCLUSIVE labels; :167's PROVED-IN-CLASS is K33. | — | none |
| K59 | Field status; origin-of-life conditions N28 (`CORE.md:169-175`) | D | Labelled OPEN and HYPOTHESIS. | — | none |
| K60 | Quantum records (`CORE.md:181`) | B-ing | The bit floor (K13) with a Holevo bound; prices a schedule. | `theory/unified-2026-12-05/NOTE.md:83-95` (cited) | none |
| K61 | Six-observer ring: values known, suppliers tie (`CORE.md:183`) | A | U with ties: \(V_\epsilon\) need not identify the plan. | `theory/oph-bridge-2026-12-05/NOTE.md` (cited, not reopened) | none |
| K61b | Previous- versus current-version journal comparison: optional, unrun draft; identifies neither the core nor spacetime (`CORE.md:183`) | D | Labelled draft, off the design path. Added after review (item 12). | `CORE.md:183` | none |
| K62 | What remains; open misses (`CORE.md:189-197`) | D | OPEN and OPEN MISS labels. | — | none |

### README.md

| id | claim (short) | class | mapping or reason | sources | fix |
|---|---|---|---|---|---|
| R01 | Plain statement of the design problem (`README.md:5`) | A | Matches `CORE.md:9-11`. | — | none |
| R02 | Hypothesis (`README.md:7`) | D | Byte-identical to `CORE.md:7`. | — | none |
| R03 | "A way to design any adaptive organization"; compare whole plans (`README.md:9`) | D | Framing; whole-plan comparison is U (K02). | — | none |
| R04 | Method, complexity, solver, compact solver (`README.md:11`) | A | K06–K09. | as K06–K09 | none |
| R05 | Worked design (`README.md:13`) | A | K12. | — | none |
| R06 | Many parties paragraph (`README.md:15`) | A / B-obd / C-ext | First sentence A (K28); aligned shares and "worse such points can remain" B-obd (K29, STRAT-ALIGN-GAP); settling, reversibility, cycling and arms races C-ext (K32–K34, K41); no guaranteed win on even terms B-eq (K39). | as listed | none |
| R07 | Floors on bits and on their cost (`README.md:17`) | B-ing | K13–K14. | — | none |
| R08 | Comparisons can reveal which parts interact (`README.md:19`) | C-ext | Search and selection on a fixed score (`SELECTION_MODULES.md:3-29`); whether populations find them is OPEN (D). | `theory/design-large-2026-12-08/SELECTION_MODULES.md:3,7,9` | none |
| R09 | The cost is a priced sum (`README.md:29`) | B-ing | K53. | — | none |
| R10 | Memory costs heat (`README.md:30`) | B-ing | K17. | — | none |
| R11 | Higher stakes buy more judgment (`README.md:31`) | A | Monotone comparative statics of \(V_\epsilon\) in \(w\) on a stake-independent menu. Extended in phase 2 to any cap-feasible set that does not depend on the stake (`README.md:31`, `COMPANION.md:34`, ledger CT33); where the feasible set moves with the stake spend can fall (`theory/meq_checks/scope_checks.py` §1b). | `COMPANION.md:34` | applied in phase 2 |
| R12 | A boundary can be enough (`README.md:32`) | B-ing | K24. | — | none |
| R13 | Convex payoffs gain from shocks; caps can reverse it (`README.md:33`) | B-ing | Jensen on \(d_u\) before the cap; the reversal is a change in which plans meet \(r_u\le\epsilon\). | `COMPANION.md` (repair-volatility-and-acting; not reopened) | none |
| R14 | Zero-gain control drops out (`README.md:34`) | B-ing | K43's identity. | — | none |
| R15 | When memory pays (`README.md:38`) | A | K15. | — | none |
| R16 | Exact floor for a fully read finite world (`README.md:39`) | B-ing | Thermal charge floor (K17). | `theory/flux-floor-2026-12-04/NOTE.md` (cited) | none |
| R17 | Through a noisy sensor (`README.md:40`) | B-ing | K18. | — | none |
| R18 | Layers (`README.md:41`) | A | K20. | — | none |
| R19 | Holographic memory (`README.md:42`) | A | K20. | — | none |
| R20 | Boundary capacity (`README.md:43`) | B-ing | Scaling of \(c_u\) with area (K24). | — | none |
| R21 | Rebuild and gaining from shocks; T50 CONJECTURE (`README.md:44`) | A / D | Repair is K49; T50 labelled CONJECTURE. | — | none |
| R22 | Acting (`README.md:45`) | A | U with actuation priced: the advantage identity. | `ITEM_01_unifier.md:59-63` | none |
| R23 | Competing and cooperating parties (`README.md:46`) | B-obd / C-ext | K29–K34. | — | none |
| R24 | Swarm rule (`README.md:47`, SYNTHESIS) | D | Label for a collection; clause classes are S01–S21. | — | applied in phase 2 |
| R25 | Five terms; ruin cap (`README.md:57-58`) | B-ing / A | K52 and K54. | — | none |
| R26 | CL11 row (`README.md:69`) | A | K51. | — | none |
| R27 | CX2-SETTLE row (`README.md:70`) | C-ext | K33–K34. | — | none |
| R28 | SENSOR-BOUND row (`README.md:71`) | B-ing | K18. | — | none |
| R29 | T11 row (`README.md:79`) | A / B-ing | K46, K48. | — | none |
| R30 | UFR-GAPS row (`README.md:84`) | B-eq | K50. | — | none |
| R31 | Open and parked rows (`README.md:66-68,72-73,80-83,85-89`) | D | Labelled open, parked, planned or untested. | — | none |

### Applications (`theory/applications/README.md`)

| id | claim (short) | class | mapping or reason | sources | fix |
|---|---|---|---|---|---|
| P01 | Cancer: the body's design problem (`:32`) | A | \(u\), \(c_u\), \(d_u\), \(r_u\), \(\epsilon\), \(w\) named explicitly; reading onto a body is INTERPRETATION, as labelled. | `:30-32` | none |
| P02 | Cancer item 1: stay condition (`:38`) | A | Per-part (S02). | `SWARM_RULE.md:43-45` | applied in phase 2 |
| P03 | Cancer item 2: alignment and tampering (`:40`) | B-eq | Now states S07's corrected form ("if ...; the converse holds only at an interior optimum") [was C-inc]. The collateral and channel-worth sentences are the §4 identities (S06). | `theory/applications/README.md:40`; `SWARM_RULE.md:47,73-84` | none |
| P04 | Cancer item 3: Theorem D once inputs are measured (`:40`) | A | K06. | — | none |
| P05 | Cancer item 4: remove or reprice (`:41`) | B-eq | S14. | `REMOVE_OR_REPRICE.md:24-41` | none |
| P06 | Cancer item 5: the cap is chosen (`:42`) | A | K54. | — | none |
| P07 | Cancer item 6: surveillance information floor (`:43`) | B-ing | K13. | — | none |
| P08 | Cancer item 7: maintain or terminate; hysteresis (`:44`) | D / A / C-ext | The memoryless property is a class property (D, as S12); the two-equilibrium band is K36 (A); history dependence is C-ext. Revised after review (item 7). | `COUPLINGS.md:47`; `SWARM_RULE.md:48` | none |
| P09 | Cancer: tumor and tissue as co-adapting parties (`:48`) | C-ext | K33. | `COADAPTATION.md:53,249-252` | none |
| P10 | Cancer: tumor as a rival; security (`:49`) | A / B-eq | K38, K39. | — | none |
| P10b | Cancer: games need not have a Nash point under opponent-dependent caps (`:49`) | C-ref | STRAT-CAP-NASH, marked false. Added after review (item 13). | `ITEM_01_transfer.md:55-60` | none |
| P11 | Share at a deadline is not persistence (`:50`) | C-ref | Ledger STRAT-NICHE-OCC, false. | `theory/strategic-2026-12-07/ITEM_03_population.md:130` | none |
| P12 | Cancer predictions (`:56`) | D | CONJECTURE, not preregistered. | — | none |
| P13 | AI oversight: the deployer's design problem (`:60`) | A | Named as \(V_\epsilon\) over oversight plans; INTERPRETATION as labelled. | `:60` | none |
| P14 | AI oversight: stay (`:64`) | A | Per-part (S02). | — | applied in phase 2 |
| P15 | AI oversight: tampering; \(N\) independent checks (`:65`) | A | The agent's enforcement-tamper choice and the deterrence inequality (relative to complying) are per-part comparisons (S06); the sentence cites the enforcement case, which the corrected test keeps. | `SWARM_RULE.md:73-85` | none |
| P16 | Stake lever never means survival stake (`:66`) | D | Design stipulation, labelled. | — | none |
| P17 | Rewritten stake (OB) and private information (TP) (`:67`) | A / C-ext | OB per-part A (S19); TP cheap talk C-ext (S18). | `OBJECTIVE.md:19-27`; `TELLING_PRICE.md` | none |
| P18 | Best reply and security against an agent (`:68`) | A / B-eq | K38, K39. | — | none |
| P19 | Hall monitor (`:74`) | C-ext | Theorem N and COAD-F1, F3, F4 (K33–K34); the Theorem E clause is B-ing. | `NESTING.md:13`; `COADAPTATION.md:249-252` | none |
| P20 | Grok Bot memory: hold rule and \(T^*\) (`:78-84`) | B-eq / A | The barrier rule (MEM-RULE) is per-unit-time \(V_\epsilon\) over {drop} ∪ {barrier rules} when the item's gap is observed between re-checks (B-eq). Where the gap is seen only at a re-check of cost \(k\), the legal plans are re-check clocks: hold iff \(wp>c+\sqrt{2kwps}\), interval \(\sqrt{2k/(wps)}\) (A; check C4). [Was C-inc as applied; the observation condition and the clock rule are now on the page and in the MEM-RULE row.] | `theory/applications/README.md:85`; the archived note `archive/applications/GROK_BOT_MEMORY_2026-11-23.md:54-55,69-70` (archived); ledger `CLAIM_MAP_v2.md:1015`; check C4 | none |
| P21 | Summary-gap bounds (`:88`) | B-ing | Bounds on the excess of a summary-only plan over a minimizer, and on whether its tail cost is capped: properties of \(d_u\) and \(r_u\). | `archive/applications/MEMORY_MISS_COST_BOUNDS_2026-11-24.md` (archived; headings read) | applied in phase 2 |
| P22 | Unified factored representations (`:92`) | B-eq / D | Gaps 1–3 are K50; UFR-P1 is a locked hypothesis. | `ITEM_03_dynamic.md:35,43,47` | none |
| P23 | AI memory, separate repository (`:96`) | D | Toy simulation elsewhere; no derivation claim here. | — | none |
| P24 | Ants (`:100`) | B-ing / D | CT30 (K23); BIO1, ANTS1 simulations labelled. | — | none |
| P25 | Looper (`:108`) | D | Nothing in this repository. | — | none |
| P26 | Repository pipeline (`:104`, note §1-3) | A | Theorem D on the solver with named plans, charge, misses, stake and cap. | `theory/applications/repo-pipeline-2026-12-09/NOTE.md:1-40` | none |
| P26b | Correlated misses: risk \((3q-q^2)/4\); the 1/8 cap holds iff \(q\le(3-\sqrt7)/2\approx0.1771\); correlation at most about 0.044; dependent claims move risk within \([q/2,3q/4]\) (note §4) | A / B-ing | \(r_u\) of the both-reviews plan as a function of the input \(q\) (A, check C6; the repo's `correlation_check.py` reproduces its output); the dependence range is a bound on one term (B-ing). | `NOTE.md:121-123` | none |
| P26c | Zero both-misses in 16 adjudicated false claims would put the 95% upper limit on \(q\) at 0.171 (note §4) | C-ext | A hypothetical one-sided binomial limit, statistics outside \(V_\epsilon\); the note says it is not a bound from the record. | `NOTE.md:123` | none |
| P26d | A third check is not bought; measuring \(q\) has no value at the stakes tested (note §5) | A | Sensing rule (`CORE.md:55`) for a read bought on every PR, and for one bought after seeing the cheap review's count: on the one-finding branch a repeat astra saves \$6.67 > \$5 at \(w=30,q=1/3\) (check C9), so at \(w=30\) the decision depends on \(q\). [Was C-inc over contingent plans; corrected at `NOTE.md:131`.] | `NOTE.md:26,131`; `CORE.md:55` | none |
| P26e | At \(q=1/3\) a further read restores the 1/8 cap if it catches about 47% of survivors (note §5) | A | Holds for independent per-claim catches (\(q(1-c)\le q^*\)); an all-or-none reader needs 7/16 (check C10). [Was C-inc as an unconditional "only if"; corrected at `NOTE.md:131`.] | `NOTE.md:131` | none |
| P26f | Pipeline sensitivity: one-at-a-time and 27 corners; equal catch rates meet 1/100 at about 88.43%; 1/2 and 49/50 give 299/40000 (note §3-4) | A | Theorem D evaluations of the same tree under changed inputs; spot-recomputed. | `NOTE.md:97-118` | none |
| P26g | Note §5 limits: a weekly allowance across PRs (OPEN), omission catch rate unmeasured (OPEN), 17 of 33 misses outside the pipeline, legal versus extended menu, review-behavior assumptions and the claim ceiling, small counts | D | Scope statements and open items, labelled as such. The weekly allowance is a coupled cap across tasks that the solver's one-cap-per-task format does not carry (`tools/design_solver.py:17-28`). | `NOTE.md:127-136` | none |

### The swarm rule (`theory/swarm/SWARM_RULE.md`) and its §11

Per-part rows hold the whole's signal, schedule and enforcement fixed. That is `CORE.md:77`'s lone designer, so they are A without any bridge. The part's menu is the read interval \(T>0\) plus leave (and, in §4, the tamper options); its charge per unit time is \(\lambda s_ic/T\), its loss rate \(A(T)\) (or \(r_\infty\) on leaving), its stake \(w_i\), and its cap slack (`SWARM_RULE.md:19-23`).

| id | claim (short) | class | mapping or reason | sources | fix |
|---|---|---|---|---|---|
| S01 | Join: a shared layer forms above \(N^*\) (CT14, CT16; clause 1 onset) | A | U between the flat and shared architecture menus; the shared-driver threshold is ITEM_01's own case. | `ITEM_01_unifier.md:49`; `THEORY.md:354` | applied in phase 2 (`SWARM_RULE.md` §12) |
| S02 | Stay iff \(\lambda s_ic<w_i\Phi\) (clause 2) | A (per-part) | Per-part \(V_\epsilon\) per unit time: best stay plan \(\inf_T[\lambda s_ic/T+w_iA(T)]\) against leave \(w_ir_\infty\). With \(A(T)=T^{-1}\int_0^Tr\), stay pays iff \(\lambda s_ic/w_i<\int_0^T(r_\infty-r)\) for some \(T\); the supremum is \(\Phi\). Conditions (the class): stationary Markov signal, renewal reads, the part does not move the signal, \(r<r_\infty\). Check C1: 0 mismatches in 2,994 draws. | `SWARM_RULE.md:19-23,43-45`; `THEORY.md:311` | applied in phase 2 |
| S03 | Leave is a pricing failure (clause 3) | D | INTERPRETATION of S02's minimum, labelled. | `:46` | none |
| S04 | Churn cliff (Lemma B1); reach \(L<(v/2\lambda)\ln(1/\pi_i)\) (SWARM-REACH) | A (per-part) | Comparative statics of S02's optimum in \(\lambda\); latency replaces \(\Phi\) by \(\Phi_\ell\) in the same comparison. | `THEORY.md:332`; `theory/swarm-2026-11-27/FOLD_INS.md:33` | none |
| S04b | Past \(L_{\max}\) a system federates (CT19; clause 3) | B-ing / D | CT19 bounds the achievable loss under latency: error \(\ge q\ell^{\alpha-1}\), so a tolerable error \(D^*\) needs \(L\le v(D^*/q)^{1/(\alpha-1)}\) (a constraint on \(d_u\)). \"Federates\" is the reading (D). Added after review (item 11). | `THEORY.md:412`; `SWARM_RULE.md:46` | none |
| S05 | Tamper test (§4 "The minimum", clause 3) | A | Per-part \(V_\epsilon\) over {comply, open deviation, enforcement tamper, channel tamper}. Enforcement tamper pays iff \(K<\min(D^{\text{enf}},e)\) and weakly dominates channel tamper; channel-only, iff \(K<\min(D^{\text{ch}},e-w_i(r_\infty-g_i))\). Check C3 (four options; 20,000 random draws, 0 mismatches for both corrected tests, 880 for the old channel test). [Was C-inc for the channel case; corrected at `SWARM_RULE.md:69-71`. The astra review showed phase 1's counterexample had left out the enforcement option.] | `SWARM_RULE.md:59-71` | none |
| S06 | Aligned part never tampers when it shares the full stay-versus-leave cost; unshared collateral or cap gives a positive gain; channel tamper costs the signal's worth; \(N\) independent checks deter relative to complying (§4 items 1–4) | A | Per-part \(V_\epsilon\): at full proportional ledgers the part's totals are \(w_i/W\) times the whole's, so \(D^{\text{enf}}=0\) when the enforced schedule is the whole's optimum over the part's options. Check 10 (corrected): unshared cap 0.3365 against the part's own schedule; the cap's supporting price (Theorem Pε, per unit of risk on every plan) gives a tie, the indifference price leaves 0.0631; the old collateral example designated \(T=1\), not the whole's optimum, and leaves 0.0919 whether or not \(C\) is shared. [Was C-inc: 0.2734, -0.025 and "sharing the shadow price restores zero"; corrected at `SWARM_RULE.md:80,124` and in `swarm_checks.py` check 10.] | `SWARM_RULE.md:69,73-85,124`; `theory/swarm/checks/swarm_checks.py` check 10; checks C7 | none |
| S07 | Align (clause 4) | B-eq | Now: "if \(s_i=w_i/W\), every cost shared in proportion, the same options and information; the converse at an interior optimum". Two \(V_\epsilon\) problems with proportional totals have the same minimizers on any menu (C2: aligned parts reproduce the whole's optimal set, \(V_i=(w_i/W)V_W\)). At an interior optimum \(p=T^2A'(T)\) fixes the price. [Was C-inc: "iff"; necessity fails when both leave (C1b) and on finite menus (C2b). Corrected at `SWARM_RULE.md:47`, ledger SWARM-ALIGN, `theory/applications/README.md:40`, `COMPANION.md:102`.] | `SWARM_RULE.md:47`; `THEORY.md:486` | none |
| S08 | Equal shares do not align unequal stakes (clause 4) | A | Follows from S07's scaling. | `swarm_checks` (SWARM_RULE.md §6) | none |
| S09 | Private stakes: Clarke, subsidy, no balanced rule (clause 4; SWARM-STAKES, SWARM-NOBALANCE) | A / B-ing / B-obd | K31. | `STAKES.md:21-45` | none |
| S10 | Lindahl share in class HC (SWARM-LINDAHL); best-reply potential and convergence (SWARM-HETERO) | B-eq / C-ext | Lindahl as K30, at an interior optimum. HC1–HC3 are game structure and best-response dynamics: C-ext. | `COUPLINGS.md:13-35` | none |
| S11 | Reintegrate: five levers multiply; the cheapest plan fills the cheapest lever first (clause 5) | B-ing / B-eq | The log identity is algebra on S02 (B-ing). Cheapest-first is the whole's \(V_\epsilon\) over lever settings: costs linear in log change suffice, not necessary (a lever whose marginal cost stays below every rival's is still filled first); convex costs equalize marginal costs on interior levers; a strict target can give an infimum without a cheapest plan. | `SWARM_RULE.md:48` | applied in phase 2 |
| S12 | Memoryless class: a reintegrated part keeps following only while \(\pi_i<1\) (clause 5) | D | A property of the class, labelled as such. | `:48` | none |
| S13 | Re-form band \(b^*=(6k\sigma^2/w)^{1/4}\) (clause 6, CL19) | B-eq | The whole's per-unit-time \(V_\epsilon\) over band policies, slack cap. Condition: the gap from the best grouping is observed between re-forms (the same observation condition as P20). KNOWN after Dixit 1991. | `SWARM_RULE.md:49`; ledger CL19 `CLAIM_MAP_v2.md:588` | applied in phase 2 |
| S14 | Remove or reprice (clause 7; RR1, RR2) | A / B-eq | On the option menu with per-transition ruin \(r_o=1-e^{-\int h_o}\), RR2 is the whole's \(V_\epsilon\) (A); the hazard form is B-eq. The cap is per transition; with a common post-transition ruin probability \(p\) a lifetime cap \(\varepsilon\) becomes \((\varepsilon-p)/(1-p)\) (check C12), and folding later exposure into cost does not cap it. [Condition corrected after the astra review, item 8; now at `REMOVE_OR_REPRICE.md:11,53`.] | `REMOVE_OR_REPRICE.md:11,24-43,53` | none |
| S15 | SWARM-EXTERN: a part reads at \(\kappa^{-1/\alpha}\) times the whole's rate | B-eq | Two \(V_\epsilon\) problems in CT12's class (as S07). | `FOLD_INS.md:13` | none |
| S16 | SWARM-CRED (clause 2) | A / C-ext | K36. | `COUPLINGS.md:41-49` | none |
| S17 | SWARM-ONECLOCK: one enforced clock gives each mismatched part a gain; gains sum to CT17 (i)'s penalty | A (per-part) | Each part's comparison at the enforced clock; the sum is an identity. | `FOLD_INS.md:21` | none |
| S18 | SWARM-TELL: telling price, partition revelation (class TP) | C-ext / A | Unmediated cheap talk (Crawford–Sobel): equilibrium existence and selection without commitment (C-ext). Buying the channel for a specified implementable partition is the whole's \(V_\epsilon\) comparison (A). | `TELLING_PRICE.md:24-30,54-58,72-74` | none |
| S19 | SWARM-OBJECTIVE: rewriting the whole's stake (OB1–OB3) | A (per-part) | The part's \(V_\epsilon\) with the whole's share rule fixed (fixed true, fixed wrong, or indexed). OB3's "every inflation pays" holds wherever the whole reads; where it does not, \(g\) is flat at \(r_\infty\) (the proof says so). | `OBJECTIVE.md:11-15,19-33` | applied in phase 2 |
| S20 | SWARM-HEAT-PART (class FP): floors and the full-tamper heat | B-ing / C-ext | Heat floors bound a part's charge (B-ing; K17); the full-tamper results are thermodynamics of a named chain (C-ext). With unequal couplings the memory's heat has the sign of \(J_M-J_S\) (check C11). [Was C-inc: "gives off heat" for both orderings; corrected at `FEEDBACK_PART.md:31`, ERRATA E5, ledger SWARM-HEAT-PART, `SWARM_RULE.md:182`.] | `FEEDBACK_PART.md:15-38`; `swarm27_checks.py:850-884` | none |
| S21 | Merging in class MG: excludable reads, public reads, empty core, unqualified clause (clause 1) | B-obd / C-ref | K37. | `MERGE.md:23-43` | none |
| S22 | "A purpose-aligned swarm ... is the design the rule selects" (`SWARM_RULE.md:15`) | B-obd | In the obedient program, shares of the full stay-versus-leave cost in proportion to stakes, including the priced ruin term, make obedience and participation free, so the followers' optimum is implementable (#374 checks 3a, 3c, 7b). Conditions: the same options and information, the cap's supporting price, a mediator or a unique Nash point. | `:15`; #374 NOTE §8 | none |
| S23 | Parts of a strongly selected whole each minimize their own cost (`SWARM_RULE.md:40`) | D | The hypothesis used as a premise; every clause is conditional on it. | `:40` | none |
| S24 | Derivation sources are `THEORY.md` lines (`SWARM_RULE.md:96-111`) | D | The `THEORY.md` citations stand; §12 of the page (added here) gives each clause's route from \(V_\epsilon\) or says it has none. [Was C-stale (citation).] | `:96-111`; §12 | none |
| S25 | Near alignment the tamper gain is small and second order in the share error (§4 item 2) | A / B-ing | Per-part \(V_\epsilon\) evaluated on the grid of check 8 (A); "second order" is the envelope bound at a smooth interior minimum (B-ing). | `SWARM_RULE.md:83` | none |
| S26 | The whole's design, read off: price to \(D_i\approx0\), make the signal checkable, add independent checks while their upkeep is below the expected tamper loss, guard enforcement harder (§4 item 5) | A | The whole's \(V_\epsilon\) with the parts' tamper choices as response rules; the check purchase is the sensing rule (`CORE.md:55`). | `SWARM_RULE.md:86` | none |
| S27 | CT17 under-watching as mispricing (SWARM-EXTERN), one enforced clock (SWARM-ONECLOCK), latency reach (SWARM-REACH), churn cliff (Lemma B1) | A (per-part) | As S15, S17, S04: the part's own \(V_\epsilon\) with the whole's clock fixed. | `SWARM_RULE.md:46,167-169` | none |
| S28 | What is not derived (§4) and still open (§11): the whole's changing objective, the telling price outside TP, balanced Bayesian stakes, public-read enforcement, heat under partial tamper, general coupling | D | OPEN items, labelled as such. | `SWARM_RULE.md:88-91,186` | none |
| S29 | "What is proved and what is not" and the synthesis label (`SWARM_RULE.md:52`) | D | Scope statement. | `:52` | none |
| S30 | §12: how each clause derives from the design problem (added 9 Dec 2026) | D | A map of routes, each cited to its row here. | `SWARM_RULE.md` §12 | none |

## Fix list

### Applied in phase 2 (this pull request)

| claim (row) | where it was | what changed |
|---|---|---|
| Tamper test, channel case (S05) | `theory/swarm/SWARM_RULE.md:69-71`, ledger SWARM-TAMPER | enforcement and channel tests stated separately, each against complying and open deviation |
| Unshared cap and collateral examples (S06) | `SWARM_RULE.md:80,124`, `swarm_checks.py` check 10, ledger SWARM-TAMPER | check 10 measures the gain against the part's own best schedule; supporting price, indifference price and the designated-schedule case each checked |
| Alignment "iff" (S07, P03) | `SWARM_RULE.md:47`, ledger SWARM-ALIGN, `theory/applications/README.md:40`, `theory/unified-2026-12-05/COMPANION.md:102` | "if", with conditions; converse at an interior optimum |
| Merging at an exact half (K37, S21) | `theory/swarm-2026-11-27/MERGE.md:31-35`, `SWARM_RULE.md:42`, §11 row, ledger SWARM-MERGE-PUBLIC | every share below one half; the tie explained |
| Third read and the value of measuring \(q\) (P26d) | `theory/applications/repo-pipeline-2026-12-09/NOTE.md:131` | the branch purchase stated and priced |
| The 47% threshold (P26e) | same line | independence condition; 7/16 for an all-or-none reader |
| Memory heat at full tamper (S20) | `theory/swarm-2026-11-27/FEEDBACK_PART.md:31`, ERRATA E5, ledger SWARM-HEAT-PART, `SWARM_RULE.md:182` | sign of \(J_M-J_S\) |
| Memory rule as applied (P20) | `theory/applications/README.md:85`, ledger MEM-RULE | observation condition; the re-check-clock rule |
| Team shares, Lindahl, no balance (K29-K31) | `CORE.md:78`, `SWARM_RULE.md:47`, §11 rows, ledger SWARM-LINDAHL, SWARM-NOBALANCE, `COUPLINGS.md:29` | conditions from PR #374 §8: every cost shared, priced ruin term under a cap, Lindahl interior with the corner interval, open domain for no balance; how each derives |
| Obedient program (K28b) | `CORE.md:79`, new ledger row GOV-OBEDIENT | stated, with what stays outside it |
| Swarm stay and CRED (K35, K36) | `CORE.md:85`, ledger SWARM-CRED, `COUPLINGS.md:49` | stay as the participation row; CRED as a selection result; "equilibria" for "stable" |
| STRAT-CAP-NASH (K40) | `CORE.md:87`, its ledger row | a mediator does not restore existence |
| Remove or reprice (S14) | `REMOVE_OR_REPRICE.md:11,53`, ledger SWARM-REPRICE | per-transition cap; lifetime cap rescaled |
| Levers, re-form (S11, S13) | `SWARM_RULE.md:48,49` | linear costs suffice; observation condition |
| OB3 (S19) | `theory/swarm-2026-11-27/OBJECTIVE.md:27` | "within the range where the whole reads" |
| Higher stakes (R11) | `README.md:31`, `COMPANION.md:34`, ledger CT33 | any cap-feasible set that does not depend on the stake |
| Thermal cost, stay on its own account (K04, K26) | `CORE.md:15,69` | named as instances of \(V_\epsilon\) |
| Swarm label (R24, S24) | `README.md:47`, new `SWARM_RULE.md` §12 | per-clause routes |
| Summary-gap pointer (P21) | `theory/applications/README.md:89` | the archived note's moved CORE lines |

`THEORY.md`, `records/` and every hash-locked file are unchanged; the locked check `swarm27_checks.py` is corrected by ERRATA E5, not edited.

### Not applied, and why

1. **PR #374 §8, the domain qualifier and the priced-ruin sentence at `CORE.md:78`, the obedient-program sentence at `:79` and `:87`, the participation reading at `:85`, clause 4's qualifier and clause 2's participation reading:** applied as above. Its §8 proposal to cite `SWARM_RULE.md:15` in place of stating the ruin term was not needed once the term is stated.
2. **Coalition-proof enforcement (K37 enforcement, S21):** not a linear program (#374 §2); left OPEN (SWARM-MERGE-ENFORCE).

### Hard items left for a premium model

1. **Unmediated selection.** Which C-ext results the obedient program bounds (for example the price of anarchy as the ratio of worst Nash to its value), and a proof that unmediated selection is not recovered by any single-designer program.
2. **Swarm rule as one program.** With the obedient program, restate clauses 1, 4 and 7 as one design problem for the whole subject to its parts' rows, so that SYNTHESIS can become a per-clause status.
3. **Private coins.** The solver does not handle independent private randomization (K07, K10); the program is polynomial, not linear.

## Review record

**Phase 1 (read against `e85e532c`).**

- *grok-4.7, full map* (143 rows reviewed; `meter.py` label `derive-map-review`): 13 points, each settled against the source. Nine class changes accepted with modification (K29, K30, S10, K36, S16, P03, P08, P15, K43) and four missing rows added (K21b, S04b, K61b, P10b).
- *grok-4.7, the 25 claims an outside answer rests on* (label `derive-map-review-narrow`): eight points. Four class changes (Clarke split into A and pending; the unshared-cap example and shadow price found wrong; two confirmations), two citation fixes, two missing rows.
- *gpt-6.2-astra at reasoning xhigh, all 27 narrowed claims* (label `derive-map-astra`, after both grok-4.7 runs): 23 points. Twelve rows changed class or were split (K29, K31, K37, K41, S05, S06, S11, S14, P26 into P26b-P26e, K09, and the memory heat row S20, which was added), nine rows needed wording or conditions, three groups of unrowed claims were added in phase 2 (K08b, K09b, K09c, S25-S30, P26f, P26g). None was rejected outright; one point partly overturned phase 1's own finding on the channel test.
- *Observed error rates.* grok-4.7 on the full map: 9 of 143 rows misclassified (6%), 9% with missing rows. grok-4.7 on the narrowed set: 4 of 25 (16%). Astra after both: 12 of 27 rows (44%), mostly finer splits of compound rows; six were errors in the repository that both earlier passes missed. The two reviewers' findings overlapped on two rows, which by a capture-recapture estimate puts the total at about 24 sub-claim errors in the narrowed set, of which about 14 were found.

**Phase 2 reviews** of the pull requests that apply these corrections are recorded in their pull-request bodies.

## Appendix: checks

`checks/derive_checks.py` (output `checks/derive_checks.out`; `tools/test_derive_checks.py` reruns it and compares) holds checks C1-C12: C1 stay as per-part \(V_\epsilon\); C1b, C2, C2b alignment on the telegraph class and on the solver; C3 the tamper tests; C4 barrier against fixed clock; C5 Möbius modules; C6 correlated misses; C7 the unshared cap and its prices; C8 merging at a tie; C9 the branch purchase of a third read; C10 the catch threshold; C11 memory heat sign; C12 the per-transition cap. `checks/count_classes.py` recomputes the summary table from the rows of this page.
