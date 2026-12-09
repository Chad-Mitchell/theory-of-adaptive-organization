# Derivation map: does each result follow from the core design problem?

*Wednesday 9 December 2026 (America/New_York). Phase 1 of making the repository one theory. Read against main at `e85e532c85fb9a74c780c8a85304440253e83ac3`. This page changes no claim, label, CORE, README or swarm text: it records, for every status-carrying claim in CORE.md and README.md, every case on the applications page and every swarm-rule clause and §11 row, whether it follows from the design problem and what would make it do so. Fixes are listed, not made.*

## The core every row is read against

- **The design problem.** \(V_\epsilon=\inf_{u:\,r_u\le\epsilon}(c_u+w\,d_u)\) over complete plans \(u\) that use only the parts' actual records, signals, clocks and opportunities (`CORE.md:9-11`). Per run or per unit time, as specified (`CORE.md:9`). Equivalent frontier form \(\inf_d[F_\epsilon(d)+wd]\) (`CORE.md:13`; proof `theory/final-form-2026-12-07/ITEM_01_unifier.md:25-31`).
- **Theorem U.** Subtract the totals of two feasible plans (`CORE.md:5,13`; proof `ITEM_01_unifier.md:25-31`).
- **Theorem D.** A finite, fully specified menu attains a minimum; the construction returns it or certifies infeasibility (`CORE.md:27-29`; proof `theory/final-form-2026-12-07/ITEM_02_design.md:14-29`; solver `tools/design_solver.py:1-39`). Its input table says a cooperative designer "cannot impose its optimum on autonomous agents by definition" (`ITEM_02_design.md:19`).

## Classes

| class | meaning |
|---|---|
| **A** | A direct instance: the plan menu, charge, loss, ruin, cap and stake can be named, and the result is the optimum of \(V_\epsilon\), Theorem U on two named plans, or a statement about computing \(V_\epsilon\). "Per-part A" means the part is a lone designer with the others' rules held fixed, the case `CORE.md:77` says U and D cover unchanged. |
| **B-eq** | Equivalent under named conditions: stated in another form (per-part \(J_i(T)\), per-unit-time renewal cost, a worst-case ordering, a per-transition cap). The mapping and its conditions are given. |
| **B-ing** | An ingredient: a bound or identity on one term of \(V_\epsilon\) (\(c_u\), \(d_u\) or \(r_u\)), such as the bit floor, the heat floor or the accounting identity. It enters \(V_\epsilon\) through \(F_\epsilon\) (`CORE.md:13`) or as a constraint; it is not itself an optimum. |
| **B-pend** | Strategic, pending the bridge: self-interested parts, where one designer's \(V_\epsilon\) does not by itself apply (`ITEM_02_design.md:19`). The row states what the bridge (design under obedience and participation constraints, extending the public-lottery program at `CORE.md:29`) would need to recover it. |
| **C-ext** | Correct and correctly scoped, but it rests on something outside \(V_\epsilon\): equilibrium with no designer, equilibrium selection, selection or learning dynamics, or a different objective. No false positive as long as the label says so. |
| **C-inc** | Inconsistent with CORE, or wrong as stated: a false positive. |
| **C-stale** | Cites or uses a form that the current CORE has replaced. |
| **C-ref** | A claim the repository already marks false; recorded so the count is complete. |
| **D** | Not a derivation claim: hypothesis, conjecture, measurement, simulation, interpretation, convention, open item or scope statement. Checked that its label says so. |

A row with two classes (for example "A / C-ext") holds two claims in one sentence; it is counted once, under its first class, and the second is noted.

## Summary

<!-- counts are recomputed by the script in the appendix -->
| class | rows | of which |
|---|---|---|
| A | 61 | A 61 |
| B | 45 | B-eq 14, B-ing 26, B-pend 5 |
| C | 18 | C-ext 10, C-inc 4, C-ref 3, C-stale 1 |
| D | 22 | D 22 |
| total | 147 | |

Rows with a second class (counted once, under the first): A 2, B-eq 5, B-ing 2, B-pend 3, C-ext 9, C-inc 1, C-ref 2, D 4.

**What the map finds.**

1. **The top is one piece.** Theorem U, Theorem D, the solver, the lottery program, the cap price, the worked design, memory, sensing, pooling, layers, splitting, hierarchy, probing, repair, survival, hidden regimes, steering and the repository pipeline are direct instances of \(V_\epsilon\), with their proofs in `ITEM_01_unifier.md`, `ITEM_02_design.md`, `ITEM_03_dynamic.md` and `ITEM_04_terms_cap.md`.
2. **False negatives: the swarm rule's single-part clauses are already the core.** Stay, leave, reach, the tamper choice, the aligned-part-never-tampers result and the rewritten-stake results are per-part instances of \(V_\epsilon\) with the whole's rules held fixed (`CORE.md:77`), and remove-or-reprice and re-form are the whole's \(V_\epsilon\) under named conditions. The swarm page derives them from the frozen `THEORY.md` (CT9, CT29, CL19; `theory/swarm/SWARM_RULE.md:96-111`) and never names \(V_\epsilon\). That is the "older per-part form". The math needs no change; the page needs the mapping. Checked numerically: the stay condition equals the per-part stay-versus-leave comparison with 0 mismatches in 2,994 draws (check C1).
3. **False positives found (C-inc): three distinct errors, in four rows (P03 repeats S07 on the applications page).**
   - **Channel tampering.** `SWARM_RULE.md:69-71` says a part tampers iff \(D_i>t_N+q_NP\) and \(t_N+q_NP<e\), "with \(D^{\text{enf}}\) or \(D^{\text{ch}}\)". For channel tampering the second condition is wrong when open deviation is on the menu: the comparison with open deviation is \(t_N+q_NP<e-w_i(r_\infty-g_i)\). Counterexample (check C3): comply 0.60, open deviation 0.45, channel tamper 0.55; the stated rule says tamper, the cheapest move is open deviation.
   - **Grok Bot memory, as applied.** The hold rule and \(T^*=\sqrt{6k/(wps)}\) (`theory/applications/README.md:81`) come from a barrier policy that re-checks when the item's gap crosses a band (`archive/applications/GROK_BOT_MEMORY_2026-11-23.md:69`). That policy must observe the gap between checks. In the application, the gap is what a re-check against the full record reveals at cost \(k\) (`theory/applications/README.md:78`), so the barrier plan is not one the parts can carry out (`CORE.md:9`: "Give it only its actual records"). Under the application's own information the legal plans are re-check clocks, which give \(T_{\text{fix}}=\sqrt{2k/(wps)}\) and hold iff \(wp>c+\sqrt{2kwps}\) (the archived note's own fixed-clock line, `GROK_BOT_MEMORY_2026-11-23.md:70`; check C4). The class result (MEM-RULE) stays correct where the gap is observed for free.
   - **The alignment "iff".** `SWARM_RULE.md:47` and ledger SWARM-ALIGN state that the part's choice equals the whole's optimum iff \(s_i=w_i/W\). As two \(V_\epsilon\) problems, \(s_i=w_i/W\) makes the part's total exactly \(w_i/W\) times the whole's, so the optimal sets coincide on any menu: sufficiency is general. Necessity needs a strictly monotone interior optimum. It fails when both choose to leave (check C1b) and on finite menus, where nearby shares give the same optimal set (check C2b on the solver: 0.9, 1.05 and 1.1 times the aligned share all give the whole's optimum).
4. **Strategic results are the islands.** Clarke shares and the impossibility of a balanced rule, merging (the core), free riding and the whole's pricing of its parts are B-pend: each needs the bridge, and each row says what the bridge must carry. Team shares (CT31), Lindahl shares and the credibility-coupling equilibria do not wait on the bridge: they are per-part \(V_\epsilon\) comparisons with common minimizers (B-eq or A), which the review pointed out. Co-adaptation (CA1, CA5, COAD-F*, Theorem N, gatekeepers), Nash-point results, cheap talk (SWARM-TELL), cycling and the selection route are C-ext: correct, labelled, and outside one designer's \(V_\epsilon\) by construction. CORE already says the selection route is "not a consequence of U, D" (`CORE.md:144`).
5. **No C-stale claim in CORE or README.** The stale items are citations: the swarm page derives from `THEORY.md` line numbers, and the archived summary-gap note cites CORE lines that have since moved (`archive/applications/MEMORY_MISS_COST_BOUNDS_2026-11-24.md:48`, citing `CORE.md:19-21, 70`).
6. **One understated result (a false negative in scope).** "Higher stakes buy more judgment" is stated for a slack or absent cap (`README.md:31`; `theory/unified-2026-12-05/COMPANION.md:34`). The two-inequality proof needs only a menu and cap that do not depend on the stake, with attained optima: add \(c_u+wd_u\le c_v+wd_v\) and \(c_v+w'd_v\le c_u+w'd_u\) to get \((w'-w)(d_v-d_u)\le0\).

## The map

Sources are file:line on main at `e85e532c`. "Proof read" names the lines opened for this map.

### CORE.md

| id | claim (short) | class | mapping or reason | sources (proof read) | fix |
|---|---|---|---|---|---|
| K01 | The design problem \(V_\epsilon\); restriction cannot lower it; a free ignorable option cannot raise it; frontier form (`CORE.md:9-13`) | A | The definition itself; restriction and union identities proved by infimum algebra. | `ITEM_01_unifier.md:25-31` | none |
| K02 | Theorem U (`CORE.md:5`) | A | Subtract \(J(u)\) and \(J(v)\) on the feasible set \(r\le\epsilon\). | `ITEM_01_unifier.md:25-31` | (a) ITEM_01:14 labels U KNOWN-IN-REPO while CORE says PROVED (in-model); both are true (the proof is at :28-31); align the word. |
| K03 | Hypothesis sentence (`CORE.md:7`) | D | Labelled hypothesis; byte-identical to `README.md:7` (checked). | `CORE.md:7`; `README.md:7` | none |
| K04 | Thermal cost \(J=\dot Q+w\,E[\ell]\), \(P(\text{ruin})\le\varepsilon\) (`CORE.md:15-19`) | B-eq | \(V_\epsilon\) per unit time with \(c_u=\dot Q\), the memory bath's heat rate. Conditions: steady state or stated long-run average; every other charge zero or fixed across compared plans; ruin defined over a stated horizon. | `theory/GENERAL_FORM_PHYSICS_2026-11-22.md:25-29` | (a) say "the thermal instance of \(V_\epsilon\) per unit time, when heat is the only charge that differs". |
| K05 | Which text governs (`CORE.md:21`) | D | Governance statement. | — | none |
| K06 | Theorem D: existence and finite construction (`CORE.md:27`) | A | Minimum of \(V_\epsilon\) over a finite nonempty feasible menu; enumeration of legal tables on actual information sets. | `ITEM_02_design.md:14-29` | none |
| K07 | The solver carries out D for deterministic and public-lottery designs (`CORE.md:27`) | A | Rows per legal policy; deterministic scan; lottery on the lower hull with a verified supporting price. Private coins not solved, as CORE says. | `tools/design_solver.py:1-39,397-441` | none |
| K08 | No polynomial exact algorithm for all finite inputs; width restores exactness; one cap on deterministic builds is weakly NP-hard at width zero (`CORE.md:27`) | A | Statements about computing \(V_\epsilon\) on its finite instances. | `theory/design-solver-2026-12-08/SCALING.md:3` (spot-read; :65,:73 not reopened) | none |
| K09 | Compact method: finest additive modules, certified bounds (`CORE.md:27`) | A | \(V_\epsilon\) on binary builds with cost and risk given as local tables. | `theory/design-large-2026-12-08/NOTE.md:3,43-45` (cited; not reopened in full) | none |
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
| K26 | A part stays if staying pays on its own account (`CORE.md:69`) | A | Per-part \(V_\epsilon\), stay versus leave (row S02). | see S02 | (a) cite S02's mapping. |
| K27 | A cheaper team design need not form when a member keeps the benefit without paying (`CORE.md:69`, SYNTHESIS) | B-pend | Free riding is a participation failure. Bridge needs: individual participation constraints for each member, and excludability of the benefit as a menu input. | `theory/swarm-2026-11-27/MERGE.md:25-37` (cited via INDEX) | none now |
| K28 | Many parties: each faces \(V_\epsilon\) with the others' plans in its world; lone designer (`CORE.md:75-77`) | A | STRAT-BR's reduction: rivals' rules, states and draws enter D's world. | `theory/strategic-2026-12-07/ITEM_01_transfer.md:18-23` | none |
| K29 | Team: aligned shares \(s_i=w_i/W\) give the team optimum in the shared-driver class (CT31, CA1c) (`CORE.md:78`) | B-eq | In CT31 each party pays \(w_i/W\) of *all* reads, so \(J_i=(w_i/W)J_{\text{joint}}\) exactly and the potential is \(J_{\text{joint}}\) itself. Each party's best reply is its own \(V_\epsilon\) with the others fixed (`CORE.md:77`); since \(J_{\text{joint}}\) depends only on the total and is convex, every Nash point minimizes the team's \(V_\epsilon\). Conditions: Nash points as the solution concept, CT31's aggregative convex class, stakes known. On other finite menus aligned shares leave worse strict Nash points (STRAT-ALIGN-GAP). CA1c's potential-to-team gap is the selection model (C-ext). Revised after review (item 1). | `THEORY.md:491`; `theory/strategic-2026-12-07/ITEM_01_transfer.md:72-74`; `CLAIM_MAP_v2.md:693,1197` | (a) name the rule \"each pays \(w_i/W\) of all reads\" at `CORE.md:78`. |
| K30 | Lindahl share \(-w_ig_i'(F^*)/c\) (`CORE.md:78`) | B-eq | Each party's own \(V_\epsilon\) over the total, \(\min_F s_icF+w_ig_i(F)\), has the team's minimizer \(F^*\) iff its share is the Lindahl share: two \(V_\epsilon\) problems with a common argmin (strict convexity of \(g_i\) gives the \"only if\"). Revealing \(g_i'\) is K31. Revised after review (item 2). | `theory/swarm-2026-11-27/COUPLINGS.md:29-33` | none |
| K31 | Clarke pivot truthful, individually rational, subsidy below half the joint cost; no truthful, efficient, balanced rule (`CORE.md:78`) | A / B-pend | ST0–ST3: with the payment rule and the others' reports fixed, each party's report is its own \(V_\epsilon\); truth is optimal for every fixed report profile, and the deficit and IR bounds are algebra on the rule (per-part A). ST4 ranges over all mechanisms: the designer's problem with incentive and budget constraints, which Green–Laffont makes infeasible (B-pend). [Revised in review.] | `theory/swarm-2026-11-27/STAKES.md:21-41,43-45` | none |
| K32 | Competition: Nash points, price of anarchy \(\le(N+1)/(2\sqrt N)\) (`CORE.md:79`) | C-ext | Nash equilibrium is outside one designer's \(V_\epsilon\); only the denominator (team optimum) is \(V_\epsilon\). Correctly labelled. | `THEORY.md:491`; ledger CT31 `CLAIM_MAP_v2.md:567` | none |
| K33 | CA1 reversibility iff potential; CA5; COAD-F1–F4 (`CORE.md:81`) | C-ext | Selection dynamics on the parties' costs \(J_i\); uses \(V_\epsilon\)'s objective as input, derives nothing from its optimum. | `theory/COADAPTATION.md:53,249-252`; `CLAIM_MAP_v2.md:912-917` | (a) say "selection dynamics on each party's \(J_i\)" so it is not read as a design result. |
| K34 | Gatekeepers (COAD-F6), SETTLE-M2, Theorem N (`CORE.md:83`) | C-ext | Stochastic stability and potential structure across levels. | `theory/nesting-2026-11-28/NESTING.md:13,37`; `CLAIM_MAP_v2.md:917,1100` | as K33 |
| K35 | Swarm stay iff \(\lambda s_ic<w_i\Phi\) (`CORE.md:85`) | A | Per-part (S02). | see S02 | (a) as K26 |
| K36 | SWARM-CRED: all-follow and all-leave both stable, hysteresis (`CORE.md:85`) | A / C-ext | All-follow is an equilibrium iff \(\lambda sc<w\Phi(N-1)\), all-leave iff \(\lambda sc\ge w\Phi(0)\): each is every part's per-part stay-versus-leave comparison with the others' rules fixed (`CORE.md:77`). Which equilibrium holds and the hysteresis path are dynamics: C-ext. CR proves equilibria and convergence from the extremes; \"stable\" in CORE is looser. Revised after review (item 4). | `COUPLINGS.md:43,47` | (a) \"equilibria\" for \"stable\". |
| K37 | Merging depends on excludability and sub-coalitions; unqualified clause false (`CORE.md:85`) | B-pend | Cooperative core. Bridge needs coalitional participation constraints (one per sub-coalition); individual constraints alone do not recover the core. The unqualified clause is an open miss (D). | `MERGE.md:25-54` (via INDEX) | none now |
| K38 | STRAT-BR (`CORE.md:87`) | A | As K28. | `ITEM_01_transfer.md:18-25` | none |
| K39 | STRAT-SECURITY: robust D plus minimax; zero value on symmetric terms (`CORE.md:87`) | B-eq | Worst-case ordering over opposing columns, each column under its own cap: the robust form of `CORE.md:31`. Minimax KNOWN. | `ITEM_01_transfer.md:33-46` | none |
| K40 | STRAT-CAP-NASH false (`CORE.md:87`) | C-ref | Nash existence, outside \(V_\epsilon\); marked false with a witness. | `ITEM_01_transfer.md:55-60` | none |
| K41 | STRAT-CURRENT, STRAT-HARMONIC-TV, STRAT-ARMS (`CORE.md:87`) | C-ext | Dynamics and decomposition of games under CA1. ARMS is a refutation. | `theory/strategic-2026-12-07/ITEM_02_cycling.md:34,57-66,96-109` | none |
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
| R06 | Many parties paragraph (`README.md:15`) | A / B-pend / C-ext | First sentence A (K28); aligned shares and "worse such points can remain" B-pend (K29); settling, reversibility, cycling and arms races C-ext (K32–K34, K41); no guaranteed win on even terms B-eq (K39). | as listed | none |
| R07 | Floors on bits and on their cost (`README.md:17`) | B-ing | K13–K14. | — | none |
| R08 | Comparisons can reveal which parts interact (`README.md:19`) | C-ext | Search and selection on a fixed score (`SELECTION_MODULES.md:3-29`); whether populations find them is OPEN (D). | `theory/design-large-2026-12-08/SELECTION_MODULES.md:3,7,9` | none |
| R09 | The cost is a priced sum (`README.md:29`) | B-ing | K53. | — | none |
| R10 | Memory costs heat (`README.md:30`) | B-ing | K17. | — | none |
| R11 | Higher stakes buy more judgment (`README.md:31`) | A | Monotone comparative statics of \(V_\epsilon\) in \(w\) on a stake-independent menu. | `COMPANION.md:34` | (a) the proof holds for any stake-independent cap with attained optima, not only a slack one (finding 6). |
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
| R23 | Competing and cooperating parties (`README.md:46`) | B-pend / C-ext | K29–K34. | — | none |
| R24 | Swarm rule (`README.md:47`, SYNTHESIS) | D | Label for a collection; clause classes are S01–S21. | — | (a) after the bridge, replace SYNTHESIS per clause using this map. |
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
| P02 | Cancer item 1: stay condition (`:38`) | A | Per-part (S02). | `SWARM_RULE.md:43-45` | (a) cite S02 |
| P03 | Cancer item 2: alignment and tampering (`:39`) | C-inc / B-eq | The sentence states S07's biconditional (\"matches the body's iff\"): sufficiency holds, necessity fails at the leave corner and on finite menus. The collateral and channel-worth sentences are the §4 identities (S06, A). Revised after review (item 6). | `SWARM_RULE.md:47,73-84` | (b) as S07 |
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
| P14 | AI oversight: stay (`:64`) | A | Per-part (S02). | — | (a) cite S02 |
| P15 | AI oversight: tampering; \(N\) independent checks (`:65`) | A | The agent's enforcement-tamper choice and the deterrence inequality are per-part comparisons (S06). The sentence cites `SWARM_RULE.md:73-80,85`, not the channel condition at `:69-71`, so S05's error does not reach it. Revised after review (item 8). | `SWARM_RULE.md:73-85` | (a) \"deterred relative to complying\" |
| P16 | Stake lever never means survival stake (`:66`) | D | Design stipulation, labelled. | — | none |
| P17 | Rewritten stake (OB) and private information (TP) (`:67`) | A / C-ext | OB per-part A (S19); TP cheap talk C-ext (S18). | `OBJECTIVE.md:19-27`; `TELLING_PRICE.md` | none |
| P18 | Best reply and security against an agent (`:68`) | A / B-eq | K38, K39. | — | none |
| P19 | Hall monitor (`:74`) | C-ext | Theorem N and COAD-F1, F3, F4 (K33–K34); the Theorem E clause is B-ing. | `NESTING.md:13`; `COADAPTATION.md:249-252` | none |
| P20 | Grok Bot memory: hold rule and \(T^*\) (`:78-84`) | C-inc | Finding 3: the barrier plan needs the gap observed between re-checks; in this application the gap is learned only by a re-check costing \(k\). MEM-RULE in its class (gap observed free) is B-eq: per-unit-time \(V_\epsilon\) with menu {drop} ∪ {barrier rules}, slack cap. | `archive/applications/GROK_BOT_MEMORY_2026-11-23.md:54-55,69-70`; ledger `CLAIM_MAP_v2.md:1015`; check C4 | (b) state the observation condition, and give the fixed-clock rule \(T=\sqrt{2k/(wps)}\), hold iff \(wp>c+\sqrt{2kwps}\) (with \(T\) short against the correlation time) for the application. |
| P21 | Summary-gap bounds (`:88`) | B-ing | Bounds on the excess of a summary-only plan over a minimizer, and on whether its tail cost is capped: properties of \(d_u\) and \(r_u\). | `archive/applications/MEMORY_MISS_COST_BOUNDS_2026-11-24.md` (headings read) | (a) the archived note cites CORE lines that have moved (`:48` cites `CORE.md:19-21, 70`); add a pointer in the live section, archive unchanged. |
| P22 | Unified factored representations (`:92`) | B-eq / D | Gaps 1–3 are K50; UFR-P1 is a locked hypothesis. | `ITEM_03_dynamic.md:35,43,47` | none |
| P23 | AI memory, separate repository (`:96`) | D | Toy simulation elsewhere; no derivation claim here. | — | none |
| P24 | Ants (`:100`) | B-ing / D | CT30 (K23); BIO1, ANTS1 simulations labelled. | — | none |
| P25 | Looper (`:108`) | D | Nothing in this repository. | — | none |
| P26 | Repository pipeline (`:104`, note) | A | Theorem D on the solver with named plans, charge, misses, stake and cap; the correlated-miss risk \((3q-q^2)/4\) evaluates \(r_u\) for one plan under a stated input. | `theory/applications/repo-pipeline-2026-12-09/NOTE.md:1-40` | none |

### The swarm rule (`theory/swarm/SWARM_RULE.md`) and its §11

Per-part rows hold the whole's signal, schedule and enforcement fixed. That is `CORE.md:77`'s lone designer, so they are A without any bridge. The part's menu is the read interval \(T>0\) plus leave (and, in §4, the tamper options); its charge per unit time is \(\lambda s_ic/T\), its loss rate \(A(T)\) (or \(r_\infty\) on leaving), its stake \(w_i\), and its cap slack (`SWARM_RULE.md:19-23`).

| id | claim (short) | class | mapping or reason | sources | fix |
|---|---|---|---|---|---|
| S01 | Join: a shared layer forms above \(N^*\) (CT14, CT16; clause 1 onset) | A | U between the flat and shared architecture menus; the shared-driver threshold is ITEM_01's own case. | `ITEM_01_unifier.md:49`; `THEORY.md:354` | (a) cite ITEM_01:49 |
| S02 | Stay iff \(\lambda s_ic<w_i\Phi\) (clause 2) | A (per-part) | Per-part \(V_\epsilon\) per unit time: best stay plan \(\inf_T[\lambda s_ic/T+w_iA(T)]\) against leave \(w_ir_\infty\). With \(A(T)=T^{-1}\int_0^Tr\), stay pays iff \(\lambda s_ic/w_i<\int_0^T(r_\infty-r)\) for some \(T\); the supremum is \(\Phi\). Conditions (the class): stationary Markov signal, renewal reads, the part does not move the signal, \(r<r_\infty\). Check C1: 0 mismatches in 2,994 draws. | `SWARM_RULE.md:19-23,43-45`; `THEORY.md:311` | (a) state this mapping in place of "CT9 with the read price replaced". |
| S03 | Leave is a pricing failure (clause 3) | D | INTERPRETATION of S02's minimum, labelled. | `:46` | none |
| S04 | Churn cliff (Lemma B1); reach \(L<(v/2\lambda)\ln(1/\pi_i)\) (SWARM-REACH) | A (per-part) | Comparative statics of S02's optimum in \(\lambda\); latency replaces \(\Phi\) by \(\Phi_\ell\) in the same comparison. | `THEORY.md:332`; `theory/swarm-2026-11-27/FOLD_INS.md:33` | none |
| S04b | Past \(L_{\max}\) a system federates (CT19; clause 3) | B-ing / D | CT19 bounds the achievable loss under latency: error \(\ge q\ell^{\alpha-1}\), so a tolerable error \(D^*\) needs \(L\le v(D^*/q)^{1/(\alpha-1)}\) (a constraint on \(d_u\)). \"Federates\" is the reading (D). Added after review (item 11). | `THEORY.md:412`; `SWARM_RULE.md:46` | none |
| S05 | The part tampers iff \(D_i>t_N+q_NP\) and \(t_N+q_NP<e\), for either tamper (§4, clause 3) | C-inc (channel case) | Per-part \(V_\epsilon\) over {comply, open deviation, tamper enforcement, tamper channel}: correct for enforcement tampering. For the channel, beating open deviation needs \(t_N+q_NP<e-w_i(r_\infty-g_i)\). Check C3. | `SWARM_RULE.md:59-71` | (b) restate the channel condition (straightforward, given here). |
| S06 | Aligned part never tampers when it shares the full stay-versus-leave cost; unshared collateral or cap gives a positive gain; channel tamper costs the signal's worth; \(N\) independent checks deter iff \(D_i<Nt+(1-(1-q)^N)P\) (§4 items 1–4) | A / C-inc | Collateral case and the channel-worth identity: per-part A at the whole's enforced \(T_W\). The unshared-cap example (`:80`; `swarm_checks.py` check 10c) uses \(J_i-w_ir_\infty\), but \(D^{\text{enf}}\) is defined with the part's own best \(g_i\) (`:69`), an interior schedule at \(\pi_W=0.4\): 0.3365, not 0.2734 (check C7). \"Sharing the shadow price restores \(D^{\text{enf}}=0\)\" fails once the part can choose its own cap-violating schedule (0.063 at the check's price); it holds with the supporting price of Theorem Pε (`CORE.md:124-128`) charged on every cap-violating plan. Deterrence is relative to complying. [C-inc part found in review.] | `SWARM_RULE.md:69,73-85`; `theory/swarm/checks/swarm_checks.py:238-255` | (b) share the Pε supporting price on every plan's risk and recompute check 10c; (a) \"deterred relative to complying\". |
| S07 | Align: the part's choice equals the whole's iff \(s_i=w_i/W\) (clause 4) | C-inc (the "only if") / B-eq | Two \(V_\epsilon\) problems: at \(s_i=w_i/W\), \(J_i=(w_i/W)J_W\) for every plan, so the optimal sets coincide on any menu (sufficiency, general). Necessity needs a strictly monotone interior optimum; it fails at the leave corner (C1b) and on finite menus (C2b). Checked on the solver (C2): aligned parts reproduce the whole's optimal set exactly and \(V_i=(w_i/W)V_W\). | `SWARM_RULE.md:47,73`; `THEORY.md:486` | (a) "iff" → "if; and only if when the whole's optimum is interior and unique in the price". |
| S08 | Equal shares do not align unequal stakes (clause 4) | A | Follows from S07's scaling. | `swarm_checks` (SWARM_RULE.md §6) | none |
| S09 | Private stakes: Clarke, subsidy, no balanced rule (clause 4; SWARM-STAKES, SWARM-NOBALANCE) | A / B-pend | K31. | `STAKES.md:21-45` | none |
| S10 | Lindahl share in class HC (SWARM-LINDAHL); best-reply potential and convergence (SWARM-HETERO) | B-eq / C-ext | Lindahl as K30. HC1–HC3 are game structure and best-response dynamics: C-ext. | `COUPLINGS.md:13-33` | none |
| S11 | Reintegrate: five levers multiply; the cheapest plan fills the cheapest lever first (clause 5) | B-eq | The log identity is algebra on S02. "Fills the cheapest lever first" is the whole's \(V_\epsilon\) over lever settings and holds when each lever's cost is linear in its log change, up to its bound; with convex lever costs the optimum equalizes marginal costs instead. | `SWARM_RULE.md:48` | (a) state the linear-cost condition. |
| S12 | Memoryless class: a reintegrated part keeps following only while \(\pi_i<1\) (clause 5) | D | A property of the class, labelled as such. | `:48` | none |
| S13 | Re-form band \(b^*=(6k\sigma^2/w)^{1/4}\) (clause 6, CL19) | B-eq | The whole's per-unit-time \(V_\epsilon\) over band policies, slack cap. Condition: the gap from the best grouping is observed between re-forms (the same observation condition as P20). KNOWN after Dixit 1991. | `SWARM_RULE.md:49`; ledger CL19 `CLAIM_MAP_v2.md:588` | (a) state the observation condition. |
| S14 | Remove or reprice (clause 7; RR1, RR2) | B-eq | The whole's \(V_\epsilon\) over a finite option menu with \(r_o=1-e^{-\int h_o}\). Condition: the cap is on ruin during the transition; equal to `CORE.md:9`'s ever-ruin by the horizon only if post-transition ruin is zero or equal across options (RR folds post-transition exposure into cost, `theory/applications/README.md:41`). | `REMOVE_OR_REPRICE.md:24-41` | (a) name the per-transition condition. |
| S15 | SWARM-EXTERN: a part reads at \(\kappa^{-1/\alpha}\) times the whole's rate | B-eq | Two \(V_\epsilon\) problems in CT12's class (as S07). | `FOLD_INS.md:13` | none |
| S16 | SWARM-CRED (clause 2) | A / C-ext | K36. | `COUPLINGS.md:43-47` | as K36 |
| S17 | SWARM-ONECLOCK: one enforced clock gives each mismatched part a gain; gains sum to CT17 (i)'s penalty | A (per-part) | Each part's comparison at the enforced clock; the sum is an identity. | `FOLD_INS.md:21` | none |
| S18 | SWARM-TELL: telling price, partition revelation (class TP) | C-ext | Unmediated cheap talk (Crawford–Sobel) is equilibrium without commitment. A mediated version is a linear program (communication equilibrium) and the bridge could bound it, but it would not reproduce the unmediated partition result. | `TELLING_PRICE.md:24-54` (via INDEX) | none |
| S19 | SWARM-OBJECTIVE: rewriting the whole's stake (OB1–OB3) | A (per-part) | The part's \(V_\epsilon\) with the whole's share rule fixed (fixed true, fixed wrong, or indexed). | `OBJECTIVE.md:19-27` | none |
| S20 | SWARM-HEAT-PART (class FP) | B-ing | Heat floors on a part's charge (K17). | `FEEDBACK_PART.md:15-33` (via INDEX) | none |
| S21 | Merging in class MG: excludable reads, public reads, empty core, unqualified clause (clause 1) | B-pend / C-ref | K37; the unqualified clause is false (open miss). | `MERGE.md:25-54` | none now |
| S22 | "A purpose-aligned swarm ... is the design the rule selects" (`SWARM_RULE.md:15`) | B-pend | A claim about the whole's design of shares for self-interested parts: the bridge's object. | `:15` | none now |
| S23 | Parts of a strongly selected whole each minimize their own cost (`SWARM_RULE.md:40`) | D | The hypothesis used as a premise; every clause is conditional on it. | `:40` | none |
| S24 | Derivation sources are `THEORY.md` lines (`SWARM_RULE.md:96-111`) | C-stale (citation) | Correct against the frozen text, but no clause is tied to \(V_\epsilon\) or to `ITEM_01`/`ITEM_02`. This is the "older per-part form". | `:96-111` | (a) add the per-clause mapping (S01–S22). |

## Fix list

### (a) Wording or label fixes

1. **Swarm page (S02, S04, S06, S07, S11, S13, S14, S24; CORE K26, K35; applications P02, P14).** Tie each single-part clause to \(V_\epsilon\) with the mapping in this map, and cite `CORE.md:9-11,77` beside the `THEORY.md` source.
2. **Alignment "iff" (S07; ledger SWARM-ALIGN; P03).** "If; and only if when the whole's optimum is interior and strictly monotone in the price."
3. **Deterrence (S06).** "Deterred relative to complying."
4. **Lever filling (S11).** "When each lever's cost is linear in its log change."
5. **Observation condition (S13; also MEM-RULE's ledger row).** "Valid when the gap is observed between resets."
6. **Remove or reprice (S14).** Name the per-transition cap.
7. **Credibility coupling (K36).** "Equilibria" in place of "stable".
8. **Co-adaptation rows (K33, K34).** "Selection dynamics on each party's \(J_i\)" so they read as the selection layer, not the design layer.
9. **Higher stakes (R11).** Extend to any stake-independent cap with attained optima (proof above).
10. **Theorem U's label (K02).** One status word in ITEM_01:14 and CORE:5.
11. **Thermal cost (K04).** "The thermal instance of \(V_\epsilon\) per unit time."
12. **Summary-gap application (P21).** Point the live section past the archived note's stale CORE line numbers.
13. **README:47 (R24).** After the bridge, replace the blanket SYNTHESIS with per-clause statuses.

### (b) Re-derivations that are straightforward (done here; to be applied in a later PR)

1. **Channel tampering (S05).** Options per unit time: comply \(J_i(T_W)\); open deviation \(w_ig_i+e\); enforcement tamper \(w_ig_i+t_N+q_NP\); channel tamper \(w_ir_\infty+t_N+q_NP\). Channel tamper is the part's minimum iff \(D_i^{\text{ch}}>t_N+q_NP\) **and** \(t_N+q_NP<e-w_i(r_\infty-g_i)\) (and, when both tampers are offered, \(D^{\text{ch}}\) never beats \(D^{\text{enf}}\) since \(D^{\text{enf}}-D^{\text{ch}}=w_i(r_\infty-g_i)\ge0\)). Enforcement tamper keeps the stated rule. Check C3.
2. **Grok Bot memory (P20).** Without free observation of the gap, the legal plans are re-check schedules. With Brownian drift at rate \(s\) in gap units and quadratic loss, the mean staked loss over a cycle of length \(T\) is \(wps\,T/2\), so the cost rate is \(c+k/T+wpsT/2\), minimized at \(T_{\text{fix}}=\sqrt{2k/(wps)}\) with excess \(\sqrt{2kwps}\); hold iff \(wp>c+\sqrt{2kwps}\). Valid while \(T_{\text{fix}}\) is short against the item's correlation time and \(wps\,T_{\text{fix}}\le\) the saturating gap. The barrier rule (\(\sqrt{6k/(wps)}\), excess \(2\sqrt{kwps/6}\)) applies only where the gap is visible for free. Check C4 (barrier occupation \(b^2/6\) by simulation; fixed-clock optimum).
3. **Alignment (S07).** Sufficiency on any menu: \(J_i(u)=(w_i/W)J_W(u)\) for every plan \(u\) at \(s_i=w_i/W\), so \(\arg\min J_i=\arg\min J_W\). Necessity: if the whole's optimum \(T_W\) is interior and \(\partial^2J/\partial T\,\partial\kappa\ne0\), the part's optimum moves with \(\kappa=s_ic/w_i\), so equality forces \(\kappa=c/W\). Checks C1b, C2, C2b.
4. **Higher stakes (R11).** The two inequalities in finding 6.

### (c) Hard re-derivations needing a premium model

1. **The bridge itself (B-pend rows K27, K31's ST4, K37, S09's ST4, S21, S22).** State and prove: for a finite game tree with parties \(i\) holding costs \(J_i=c_i+w_id_i\) and caps, the designer's problem \(\inf\{c+wd: r\le\epsilon\}\) over public-lottery recommendations subject to (i) obedience: no party gains by deviating from its recommended action at any information set, given the recommendation it sees; (ii) participation: each party (or each coalition, for the core) does at least as well as its outside option; (iii) optional transfers with a budget constraint. Show it is a linear program over the lottery weights that extends `CORE.md:29`, that it equals \(V_\epsilon\) when the constraints are slack, and recover each B-pend row as a special case, and show the B-eq team rows (K29, K30, K36) as cases where obedience is slack: Clarke and Green–Laffont (incentive constraints on reports plus budget, infeasible when balanced) , MG's core (coalitional participation) and free riding (individual participation with non-excludable benefit). The sequential version needs care: obedience at every information set of an extensive-form game is the extensive-form correlated equilibrium, which is polynomial in the game tree only for some classes; state which.
2. **What stays outside (C-ext rows).** Prove, or cite, that unmediated equilibrium selection (Nash existence under opponent-dependent caps, cheap talk without commitment, which equilibrium a population reaches) is not recovered by any single-designer program, and say precisely which C-ext results the bridge bounds (for example, the price of anarchy as the ratio of worst Nash to the bridge's value).
3. **Re-deriving the swarm rule from \(V_\epsilon\) as a whole.** With the bridge, restate clauses 1, 4 and 7 as one design problem for the whole subject to its parts' constraints, so that SYNTHESIS can become a per-clause status.

## Review record

REVIEW_PLACEHOLDER

## Appendix: checks

The checks were run with `python3 derive_checks.py <repo>` from a scratch folder outside the repository; the script imports `tools/design_solver.py` from the repository. Script and output follow.

<details><summary>derive_checks.py</summary>

```python
"""Numerical checks for the derivation map (phase 1). Run from anywhere:
python3 derive_checks.py /path/to/repo
"""
import sys, math, random, itertools
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1] + "/tools")
import design_solver as ds

random.seed(20261209)
out = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# ---- Check 1: swarm stay clause = per-part V_eps (stay vs leave), telegraph class
r_inf, Phi = 0.5, 0.25
def A(T):  # time-average risk of a reading refreshed every T, telegraph r(u)=(1-e^{-2u})/2
    return 0.5 - (1 - math.exp(-2*T)) / (4*T)
Ts = [10**(x/200) for x in range(-800, 801)]
mism = 0; n = 0
for _ in range(3000):
    lam = 10**random.uniform(-2, 1); kappa = 10**random.uniform(-2, 1)  # kappa = s*c/w
    if abs(lam*kappa - Phi) < 1e-3: continue
    v_stay = min(lam*kappa/T + A(T) for T in Ts)
    stay_vep = v_stay < r_inf - 1e-12       # U: best stay plan beats leave plan
    stay_rule = lam*kappa < Phi
    n += 1; mism += (stay_vep != stay_rule)
say(f"C1 stay-as-per-part-V_eps: {mism} mismatches in {n} draws (grid T in [1e-4,1e4])")

# ---- Check 1b: alignment 'iff' fails at the leave corner
def argmin_T(price):
    best = min((price/T + A(T), T) for T in Ts)
    return best[1] if best[0] < r_inf else math.inf
lam, c, W, w = 1.0, 1.0, 1.0, 0.5
# whole: price lam*c/W = 1 > Phi -> leave. part with s != w/W but s*c/w > Phi also leaves.
s = 0.9
say(f"C1b whole pi_W={lam*c/W/Phi:.2f} -> T_W={argmin_T(lam*c/W)}; part s={s} (aligned s={w/W}) pi_i={lam*s*c/w/Phi:.2f} -> T_i={argmin_T(lam*s*c/w)}: same choice off s=w/W")

# ---- Check 2: per-part problem and whole's problem on design_solver (finite telegraph, H=3)
def build(H, p, read_charge):
    # hidden bit X0 uniform, flips w.p. p each step; each step: decide read (charge), then guess; loss = mismatch
    def node(t, x, hist):
        if t == H:
            return ds.leaf(charge=0, loss=0, ruin=0)
        def after_read(rd):
            obs = (str(x) if rd else "-")
            h2 = hist + obs
            acts = {}
            for gss in (0, 1):
                nxt = [[F(1)-p, None], [p, None]]
                children = []
                for prob, flip in ((F(1)-p, 0), (p, 1)):
                    sub = node(t+1, x ^ flip, h2 + str(gss))
                    children.append([prob, sub])
                acts[str(gss)] = add_leaf_cost(ds.chance(children), charge=(read_charge if rd else 0), loss=(1 if gss != x else 0))
            return ds.decide("g" + h2, acts)
        return ds.decide("r" + hist, {"read": after_read(True), "skip": after_read(False)})
    def root():
        return ds.chance([[F(1,2), node(0, 0, "")], [F(1,2), node(0, 1, "")]])
    return root()

def add_leaf_cost(n, charge, loss):
    # push an additive charge/loss down to every leaf of subtree n
    if "leaf" in n:
        L = n["leaf"]; return ds.leaf(charge=F(L["charge"])+charge, loss=F(L["loss"])+loss, ruin=L["ruin"])
    if "chance" in n:
        return ds.chance([[p, add_leaf_cost(ch, charge, loss)] for p, ch in n["chance"]])
    if "decide" in n:
        return ds.decide(n["decide"], {a: add_leaf_cost(ch, charge, loss) for a, ch in n["actions"].items()})
    raise ValueError

def solve(read_charge, stake, H=3, p=F(1,5)):
    spec = {"stake": stake, "cap": 1, "lottery": False, "objective": "expected", "tree": build(H, p, read_charge)}
    o = ds.solve(spec)
    j, v, wit = o["deterministic"]
    opt = sorted({(v2[0]/read_charge if read_charge else 0, v2[1]) for v2, _ in o["rows"] if v2[0] + stake*v2[1] == j})
    return {"value": j, "charge": v[0], "loss": v[1], "risk": v[2], "argmin": opt}

def reads(d, price):
    return d["charge"]/price if price else None
interior = None
for c_try in (F(1,20), F(1,10), F(1,8), F(1,6), F(1,5), F(1,4), F(1,3)):
    wh = solve(c_try, F(1))
    r = reads(wh, c_try)
    say(f"C2 scan whole c={c_try}, W=1: reads={r} loss={wh['loss']} value={wh['value']}")
    if 0 < r < 3 and len(wh['argmin'])==1 and interior is None: interior = c_try
    say(f'   argmin set={wh["argmin"]}')
c, W = interior, F(1)
whole = solve(c, W)
say(f"C2 whole case c={c}, W=1: argmin (reads,loss)={whole['argmin']}")
for w_i in (F(1,2), F(1,4)):
    for s in (w_i/W, w_i/W*F(1,2), w_i/W*F(3,2), w_i/W*3):
        part = solve(s*c, w_i)
        same = part["argmin"] == whole["argmin"]
        scaled = part["value"] == (w_i/W)*whole["value"]
        say(f"C2 part w_i={w_i} s={s} aligned={s==w_i/W}: reads={reads(part,s*c)} loss={part['loss']}; same argmin set as whole: {same}; V_part=(w_i/W)V_whole: {scaled}")
leave = solve(c, F(1,100))
say(f"C2 leave corner (part stake 1/100): reads={reads(leave,c)} loss={leave['loss']}")
# ---- Check 3: channel-tamper condition in SWARM_RULE.md:69-70
w, g, rinf, JTW, e, tq = 1.0, 0.3, 0.5, 0.6, 0.15, 0.05
opts = {"comply": JTW, "open": w*g + e, "tamper_ch": w*rinf + tq}
Dch = JTW - w*rinf
rule = (Dch > tq) and (tq < e)
best = min(opts, key=opts.get)
say(f"C3 options {opts}; rule says tamper_ch={rule}; actual best={best}; corrected rule (tq < e - w(r_inf-g)) = {(Dch>tq) and (tq < e - w*(rinf-g))}")

# ---- Check 4: MEM-RULE barrier vs fixed clock (Brownian gap, quadratic loss, s=sigma^2/g^2)
dt = 1e-3; b = 1.0; tot_e2 = 0.0; tot_t = 0.0; resets = 0; x = 0.0
rng = random.Random(7)
for _ in range(2_000_000):
    x += rng.gauss(0, math.sqrt(dt)); tot_e2 += x*x*dt; tot_t += dt
    if abs(x) >= b: x = 0.0; resets += 1
say(f"C4 barrier b=1, sigma=1: time-avg e^2={tot_e2/tot_t:.4f} (theory b^2/6={1/6:.4f}); mean interval={tot_t/resets:.4f} (theory b^2=1)")
wp, k, s_ = 1.0, 0.01, 1.0
bar_excess = 2*math.sqrt(k*wp*s_/6); fix_excess = math.sqrt(2*k*wp*s_)
say(f"C4 wp={wp},k={k},s={s_}: barrier excess={bar_excess:.4f} T*={math.sqrt(6*k/(wp*s_)):.4f}; fixed-clock excess={fix_excess:.4f} T_fix={math.sqrt(2*k/(wp*s_)):.4f}")
# fixed clock check by direct average: mean e^2 over [0,T] = s*T/2
Tf = math.sqrt(2*k/(wp*s_)); say(f"C4 fixed-clock cost at T_fix: k/T + wp*s*T/2 = {k/Tf + wp*s_*Tf/2:.4f}")

# ---- Check 2b: on a finite menu, alignment is sufficient, not necessary
c, W, w_i = F(1,4), F(1), F(1,2)
whole = solve(c, W)
for mult in (F(9,10), F(21,20), F(11,10)):
    s = w_i/W*mult
    part = solve(s*c, w_i)
    say(f"C2b s={s} (= {mult} x aligned): part argmin == whole argmin: {part['argmin']==whole['argmin']}")
```

</details>

<details><summary>Output</summary>

```text
C1 stay-as-per-part-V_eps: 0 mismatches in 2994 draws (grid T in [1e-4,1e4])
C1b whole pi_W=4.00 -> T_W=inf; part s=0.9 (aligned s=0.5) pi_i=7.20 -> T_i=inf: same choice off s=w/W
C2 scan whole c=1/20, W=1: reads=3 loss=0 value=3/20
   argmin set=[(Fraction(3, 1), Fraction(0, 1))]
C2 scan whole c=1/10, W=1: reads=3 loss=0 value=3/10
   argmin set=[(Fraction(3, 1), Fraction(0, 1))]
C2 scan whole c=1/8, W=1: reads=3 loss=0 value=3/8
   argmin set=[(Fraction(3, 1), Fraction(0, 1))]
C2 scan whole c=1/6, W=1: reads=3 loss=0 value=1/2
   argmin set=[(Fraction(3, 1), Fraction(0, 1))]
C2 scan whole c=1/5, W=1: reads=2 loss=1/5 value=3/5
   argmin set=[(Fraction(2, 1), Fraction(1, 5)), (Fraction(21, 10), Fraction(9, 50)), (Fraction(11, 5), Fraction(4, 25)), (Fraction(12, 5), Fraction(3, 25)), (Fraction(5, 2), Fraction(1, 10)), (Fraction(13, 5), Fraction(2, 25)), (Fraction(14, 5), Fraction(1, 25)), (Fraction(29, 10), Fraction(1, 50)), (Fraction(3, 1), Fraction(0, 1))]
C2 scan whole c=1/4, W=1: reads=2 loss=1/5 value=7/10
   argmin set=[(Fraction(2, 1), Fraction(1, 5))]
C2 scan whole c=1/3, W=1: reads=1 loss=13/25 value=64/75
   argmin set=[(Fraction(1, 1), Fraction(13, 25))]
C2 whole case c=1/4, W=1: argmin (reads,loss)=[(Fraction(2, 1), Fraction(1, 5))]
C2 part w_i=1/2 s=1/2 aligned=True: reads=2 loss=1/5; same argmin set as whole: True; V_part=(w_i/W)V_whole: True
C2 part w_i=1/2 s=1/4 aligned=False: reads=3 loss=0; same argmin set as whole: False; V_part=(w_i/W)V_whole: False
C2 part w_i=1/2 s=3/4 aligned=False: reads=1 loss=13/25; same argmin set as whole: False; V_part=(w_i/W)V_whole: False
C2 part w_i=1/2 s=3/2 aligned=False: reads=1 loss=13/25; same argmin set as whole: False; V_part=(w_i/W)V_whole: False
C2 part w_i=1/4 s=1/4 aligned=True: reads=2 loss=1/5; same argmin set as whole: True; V_part=(w_i/W)V_whole: True
C2 part w_i=1/4 s=1/8 aligned=False: reads=3 loss=0; same argmin set as whole: False; V_part=(w_i/W)V_whole: False
C2 part w_i=1/4 s=3/8 aligned=False: reads=1 loss=13/25; same argmin set as whole: False; V_part=(w_i/W)V_whole: False
C2 part w_i=1/4 s=3/4 aligned=False: reads=1 loss=13/25; same argmin set as whole: False; V_part=(w_i/W)V_whole: False
C2 leave corner (part stake 1/100): reads=0 loss=3/2
C3 options {'comply': 0.6, 'open': 0.44999999999999996, 'tamper_ch': 0.55}; rule says tamper_ch=True; actual best=open; corrected rule (tq < e - w(r_inf-g)) = False
C4 barrier b=1, sigma=1: time-avg e^2=0.1745 (theory b^2/6=0.1667); mean interval=1.0230 (theory b^2=1)
C4 wp=1.0,k=0.01,s=1.0: barrier excess=0.0816 T*=0.2449; fixed-clock excess=0.1414 T_fix=0.1414
C4 fixed-clock cost at T_fix: k/T + wp*s*T/2 = 0.1414
C2b s=9/20 (= 9/10 x aligned): part argmin == whole argmin: True
C2b s=21/40 (= 21/20 x aligned): part argmin == whole argmin: True
C2b s=11/20 (= 11/10 x aligned): part argmin == whole argmin: True
```

</details>
