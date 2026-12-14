# A Theory of Adaptive Organization

*Chad Mitchell · Public working draft · CC0*

An organization has to act before it knows how things will turn out. Good judgment can mean checking a signal, remembering an earlier answer, or deciding that a guess is good enough. The best design is the one that costs least on average, counting both the work and the mistakes, while keeping the chance of ruin within an acceptable limit. Once acting late is costly, it can pay to carry a model of the world and act ahead. That is judgment: not a new law of physics, but a way to stay in the game under the known ones.

**The law of adaptive organization (hypothesis): Across adaptive systems that qualify ahead of time, measured costs, mistakes, and survival limits predict which reachable designs are favored. Independently measured reachability and selection dynamics predict how often those designs appear and how fast. With strong selection and enough time, observed costs settle within a calculable distance of the best reachable safe design.**

Rational inattention asks how much information is worth buying. Here we also ask what you must build to get it, where to keep it, who should share it, and whether everyone involved has reason to cooperate. The same comparison prices the equipment, the mistakes and the consequences of acting late, subject to a limit on ruin. For an effectively specified finite problem with rational inputs, we can find a cheapest feasible plan or certify infeasibility. Which designs selection favors is a separate hypothesis. How this sits beside nearby work is in [the theory index](theory/README.md#neighbors).

The comparison can be posed for a cell, colony, brain, team, firm or AI system. Whether the infimum is attained, computable or usefully bounded depends on the available plans and data. Measure a real organization against that comparison. A cheaper design that is actually feasible shows how much a change would save; a gap to a bound that may be loose only limits how much could be saved. In the model, [carrying a record pays](CORE.md#structure) once the stake on a mistake exceeds the record's extra cost per unit of loss it saves. Exact or certified-gap answers are available for small or narrowly coupled systems (see below). Compare whole plans. A second sensor might tell you nothing useful on its own, yet give you the answer when you combine its reading with the first. A message that arrives after the decision is too late, however accurate it is.

Structure is an output, not a drawing. The same comparison says [when work can split, when a shared record pays, and which hierarchy answers a joint task most cheaply](CORE.md#structure): think of local updates on an ant trail, a swarm pooling reports, and teams nested in a tree. In a nested team each level uses the minimized cost of the level below, so the same comparison applies at every scale; that does not make any one fractal architecture universal, and a self-similar signal does not by itself need a stack of trackers: a random walk sensed through Gaussian noise and scored by squared error needs at most one tracking layer, because its best prediction is one running estimate of where it now stands (PROVED-IN-CLASS). These are results in worked classes. In the worked shared-tracking model (a club pays for tracking that grows with the square root of its members' combined stakes, plus a due per member; outsiders can be excluded, payments can be transferred between members and agreements can be enforced), the groupings no coalition can undercut are exactly the cheapest ones (PROVED-IN-CLASS). Excluding outsiders alone does not give that: other cost tables can leave no grouping that no coalition can undercut. Which grouping free parts reach, and by when, depends on how they update, and is OPEN where that process is not given.

In [one worked design](theory/final-form-2026-12-07/ITEM_02_design.md#a-design-from-parts), the source disappears before anyone knows which question will be asked. One optimal plan stores the answer to the common question near both readers. On half the runs it also stores enough information centrally to answer the rarer question. Only a reader who needs that record pays to fetch it.

**PROVED-IN-CLASS:** For a fully specified finite design problem whose numbers are exact fractions, the method finds a cheapest plan the parts can carry out, or shows that none meets the risk limit. It need not be fast: no fast exact method covers every finite input (NP-complete on explicit decision trees, PROVED-IN-CLASS; PSPACE- or NEXP-complete for some compact dynamics, KNOWN, credited in the source). Exact or certified-gap design is available when the interface, the local records or the interaction width is small (PROVED-IN-CLASS). A [general solver](tools/design_solver.py) carries out the finite case; it is NUMERICALLY CHECKED against brute force on small cases and reproduces the worked answers. For binary builds written as local cost and risk tables, a [compact solver](theory/design-large-2026-12-08/NOTE.md) finds which choices interact and solves narrow cases exactly; an 80-site example with 2^80 distinct setup charges is computed exactly at width two. Where no closed form exists, write the cost and let a scored search or selection look for the minimum; near a quadratic minimum, fixed-fitness copying settles with mean excess d/(2β) in the strong-selection limit (KNOWN), under four conditions that can each fail ([CORE §7](CORE.md#5-the-evolutionary-route)). Search and selection are not forced, and they are not exempt from these limits (PROVED-IN-CLASS). [Scaling results and proofs](theory/design-solver-2026-12-08/SCALING.md)

When several parties each design for themselves, the same comparison applies to each one, with the others' rules (not just their past moves) counted as part of its world. Three cases follow, differing in whose cost counts and who may deploy or refuse a plan: a lone designer, a team, and competition. If each party pays the share of the cost that matches its share of what is at stake (under a risk cap, with the priced risk among the shared costs), the best plan for the whole is one of the points where no one gains by changing alone, but worse such points can remain; otherwise it need not be one, and play can settle somewhere worse, cycle or escalate. On even terms no side can guarantee winning a fully opposed contest; an edge needs an asymmetry. Cycling, escalation and costly stalemate are different mechanisms, and arms races and predator–prey contests in general are still not covered by a theorem. [What is proved about many parties](CORE.md#many-parties)

The math does not supply the parts list. You must say how the world responds, who can learn or do what by the deadline, what it costs, what counts as a mistake and how much it matters. You also have to say whose survival is at stake and how much risk is acceptable. When losses are bounded, beating the best blind plan that keeps the same free clues takes information. The task puts a lower bound on the bits. The technology puts a lower bound on what those bits cost, and that bound need not be one price per bit.

The [untested prediction](CORE.md#6-the-hypothesis-and-how-a-miss-is-read) is that strongly selected systems stay within a preset margin of the cheapest safe-enough design they could reach. No field result qualifies as a test yet, and simulations so far are mixed. For a new finite-menu prediction the margin is the exact coverage band in [the unified theorem](theory/UNIFIED_THEOREM.md). A general test still uses the minimum qualification width in [the protocol](measurement/FRAMEWORK.md), and a locked test is not rescored. The design side is already in live use: this repository runs its own review pipeline as a design problem ([note](theory/applications/repo-pipeline-2026-12-09/NOTE.md)) and logs every miss in [`process/FAILURES.md`](process/FAILURES.md), and the method has been applied to AI agent swarms and assistant memory ([cases](theory/applications/README.md)). In a worked model, [comparisons can reveal which parts interact](theory/design-large-2026-12-08/SELECTION_MODULES.md) (PROVED-IN-CLASS); whether real populations find them is OPEN. To test the prediction, use independently measured costs and a named rival.

Start with [the two theorems and their cases](theory/final-form-2026-12-07/NOTE.md). [Core argument](CORE.md) · [Theory index](theory/README.md) · Claim statuses: [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md).

**Three ways to read this repository**

1. **Understand the theory:** this page, then [CORE.md](CORE.md). The shortest route in is [the two theorems and their cases](theory/final-form-2026-12-07/NOTE.md).
2. **Check the mathematics:** [the unified theorem](theory/UNIFIED_THEOREM.md), then the proof it cites, then [REPRODUCE.md](REPRODUCE.md) for the command that re-runs it. [What Lean covers](formal/lean/README.md).
3. **Assess the evidence:** the headline ledger in [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md) (compact view: [claim index](measurement/CLAIM_INDEX.md)), then the preregistration and the result or the logged miss in [`process/FAILURES.md`](process/FAILURES.md).

Which file governs what:

| File | Role |
|---|---|
| [`CORE.md`](CORE.md) | Governs the cost and the argument. |
| [`theory/UNIFIED_THEOREM.md`](theory/UNIFIED_THEOREM.md) | Governs selection with multiplicity and the coverage band for a new prediction. |
| [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md) | Governs every claim status. |
| [`measurement/CLAIM_INDEX.md`](measurement/CLAIM_INDEX.md) | Generated copy of the ledger, one line per claim. Never edited by hand. |
| [`THEORY.md`](THEORY.md) | Frozen earlier formulation, kept with its proofs and errata. |
| [`records/`](records/README.md) | Frozen evidence: tests, reviews, results. |
| [`archive/`](archive/INDEX.md) | Historical investigations; they do not govern anything current. |

<details><summary>Class results, work registers and reproduction</summary>

## What holds in general

[Worked examples and credits](theory/unified-2026-12-05/COMPANION.md)

1. **The cost is a priced sum.** *GENERAL.* Group actual charges once; fixed prices require the representation axioms on specified coordinates. [Representation](theory/README.md#priced-sum).
2. **Memory costs heat.** *GENERAL.* The steady-state heat bound is on net learning, not on holding a record. [Heat bound](theory/README.md#heat).
3. **Higher stakes buy more judgment.** *GENERAL.* Spend does not fall on a fixed menu whose cap-feasible set, binding or not, does not depend on the stake. [Stake comparison](theory/README.md#stakes).
4. **A boundary can be enough.** *GENERAL; WORKED-CLASS-ONLY.* For exterior tasks screened by the boundary. [Screening](theory/README.md#screen).
5. **Convex payoffs gain from shocks, and caps can reverse it.** *GENERAL.* Before the cap, a mean-preserving spread cannot lower expected payoff but can leave it unchanged. [Cap reversal](theory/README.md#shocks).
6. **Zero-gain control drops out.** *GENERAL.* For well-posed dynamics with control entering only through additive drift. [Control identity](theory/README.md#control).

## What the minimum buys

- **When memory pays.** *GENERAL; WORKED-CLASS-ONLY.* [Thresholds](theory/README.md#memory).
- **The exact floor for a fully read finite world.** *WORKED-CLASS-ONLY.* [Flux and steering](theory/README.md#full-read).
- **Through a noisy sensor.** *GENERAL; WORKED-CLASS-ONLY.* [Sensor bounds](theory/README.md#sensor).
- **Layers.** *WORKED-CLASS-ONLY.* [Count](theory/README.md#layers).
- **Shared-statistic memory.** *WORKED-CLASS-ONLY.* [Shared or local](theory/README.md#sharing).
- **Boundary.** *WORKED-CLASS-ONLY.* [Capacity](theory/README.md#boundary).
- **Rebuild and gaining from shocks.** *WORKED-CLASS-ONLY; the general joining claim is a CONJECTURE (T50).* [Repair](theory/README.md#repair).
- **Acting.** *WORKED-CLASS-ONLY.* [Actuation](theory/README.md#acting).
- **Competing and cooperating parties.** *GENERAL; WORKED-CLASS-ONLY.* Reversible settling iff a shared potential exists, the Nash gap, gatekeepers, aligned shares. [Many parties](CORE.md#many-parties).
- **Join, stay and leave (the swarm rule).** *SYNTHESIS; WORKED-CLASS-ONLY.* Each clause's route from the design problem, or the reason it has none, is in the rule's §12. In the square-root tracking model with excludable reads, per-member dues and transferable payments, the stable groupings are exactly the cheapest (PROVED-IN-CLASS; for other cost tables there may be none, M7); what free parts reach by a deadline depends on their update process, and formation without one is OPEN (the merger clause is false as stated; PG4, PG6 and PH4 lack converses). [Membership](theory/README.md#swarm).

![One-bit task minimum, metered read cost, ideal reset comparison and two illustrative systems](figures/judgment_floor.png)

*PROVED-IN-CLASS; illustrative points only. Zero error on this task requires one bit. Each curve uses its own first-bit charge.* [Field evidence](CORE.md#5-the-evolutionary-route) · [Open misses](CORE.md#7-what-remains) · [Cases](theory/applications/README.md)

## What remains

| Question | What the comparison establishes | What it does not choose |
|---|---|---|
| [Five terms](theory/final-form-2026-12-07/ITEM_04_terms_cap.md#what-decomposes) | PROVED (in-model): assign each debit once across keep, obtain, share and act; add staked decision loss. | A joint fee need not split into independent prices. The meter and allocation are inputs. |
| [Ruin cap](theory/final-form-2026-12-07/ITEM_04_terms_cap.md#what-survival-supplies-and-cappenalty-duality) | PROVED-IN-CLASS: on a finite menu with free common lotteries, a risk penalty supports the optimum at any feasible cap. | Survival gives the least achievable risk, not the acceptable risk. Tied penalty minimizers need not all meet the cap. |

**Direction (9 December 2026):** unchanged since 7 December 2026: design math first; field tests of the selection prediction stay parked. The OPTIONAL [journal comparison](theory/oph-journal-order-2026-12-05/PREREG.md) tests a link to Mueller's model, not the core. It is a draft, not run and off the critical path. Other [tabled physics](archive/physics-tabled/) stays archived. This is the only ranked list of live work; the [closeout audit](theory/strategic-2026-12-07/CLOSEOUT.md) separately ranks proposed proofs.

## Ranked gaps

| ID | rank | tag | gap | work order |
|---|---|---|---|---|
| BICAUSAL | parked | math | No general two-way heat/response/capacity result. | [Details](theory/unified-2026-12-05/READING_NOTES.md#bicausal) Restart: Chad's word; decider: Chad. |
| DATA-ONE | parked | data | One qualified field test. | [Details](theory/unified-2026-12-05/READING_NOTES.md#data-one) Restart: Chad's sign-off; decider: Chad (standing hold, no action pending). |
| RS-SCREEN | parked | data | No candidate passed the screen. | [Details](theory/unified-2026-12-05/READING_NOTES.md#rs-screen) Restart: Chad's sign-off; decider: Chad (standing hold, no action pending). |
| CL11 | 4 | math | PROVED-IN-CLASS: changing mobility can pay in the two-bath model. OPEN: which intensity settings are available and what they cost beyond it. | [Steering and its meter](theory/final-form-2026-12-07/ITEM_03_dynamic.md#steering-and-settling) |
| CX2-SETTLE | 5 | math | PROVED-IN-CLASS: one-at-a-time co-adaptation settles reversibly iff the game has a potential (CA1); strongly monotone games settle (CA5); gatekeepers pick among basins (COAD-F6). Settling from aligned costs alone FAILS under simultaneous replies. OPEN: arms races in general (some arms-race models have an exact potential, others cycle), predator–prey and pursuit (not shown to be potential games) and frequency dependence within a population. | [Many parties](CORE.md#many-parties) · [Two-agent cycle](theory/final-form-2026-12-07/ITEM_03_dynamic.md#steering-and-settling) |
| SENSOR-BOUND | parked | math | Finite-speed XOR pays a strict premium (PROVED in the model, worked class only). How large it is, and which other sensors pay one, is OPEN. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-bound) Restart: Chad's word; decider: Chad. |
| SENSOR-NU | parked | math | Least heat at finite noise refresh. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-nu) Restart: Chad's word; decider: Chad. |
| SENSOR-TIMING | parked | math | Large memory limit for a count sensor. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-timing) Restart: Chad's word; decider: Chad. |

## Open, not ranked

| ID | Item | State | Note |
|---|---|---|---|
| T11 | Drifting worlds | PROVED-IN-CLASS: design under hidden regimes; negative reserve drift on an invariant component forces a hit there. Certain ruin from a negative overall mean FAILS. General sharp distortion and physical stock costs remain OPEN. | [Conditions and counterexample](theory/final-form-2026-12-07/ITEM_03_dynamic.md#t11-open-what-carries-over-and-what-fails) |
| T13 | Robust layers and diversity | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#t13) |
| T14 | Does stress strengthen a system? | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#t14) |
| T18 | Predictive rhythm count | Open, but deprioritized; a closed-form count is not required for the hypothesis | [Details](theory/unified-2026-12-05/READING_NOTES.md#t18) |
| T52 | Oversight test | Open; not preregistered. Preregister and hash-lock before any run | [Details](theory/unified-2026-12-05/READING_NOTES.md#t52) |
| UFR-GAPS | Self-induced drift, redesign and forgetting | PROVED-IN-CLASS: conditional variance addition, a directed switching band, and an age-only refresh rule. Which increments, edit costs and cues apply remains OPEN; the locked prediction is unscored. | [Three reductions](theory/final-form-2026-12-07/ITEM_03_dynamic.md#learning-redesign-and-forgetting) |
| CAUSAL-OVER-RESPONSE | Scoring over-response | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#causal-over-response) |
| T21-T24 | Rhythm follow-ups | Open; each needs a new prereg on a fresh confirmation set, not a re-score | [Details](theory/unified-2026-12-05/READING_NOTES.md#t21-t24) |
| T49-LOSSES | Other task losses | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#t49-losses) |
| MV9-DECISION | External timestamp for a preregistration | Plan set 30 Nov 2026; untested | [Details](theory/unified-2026-12-05/READING_NOTES.md#mv9-decision). |
| LOCK-V1.5 | Version tag and proposed split | Not planned while THEORY.md stays locked; staleness is handled by process/THEORY_ERRATA.md | [Details](theory/unified-2026-12-05/READING_NOTES.md#lock-v15). |

## How to check it

[Run the finite solver and its checks](theory/design-solver-2026-12-08/NOTE.md) · [Reproduce the compact solver and its certificates](theory/design-large-2026-12-08/NOTE.md#evidence-and-reproduction) · [Reproduce the finite design and its certificate](theory/final-form-2026-12-07/ITEM_02_design.md#a-design-from-parts) · [What Lean checks](theory/final-form-2026-12-07/ITEM_02_design.md#what-lean-checked-items-1-and-2) · [Earlier checks and repository guide](theory/unified-2026-12-05/READING_NOTES.md#how-to-check-it) · <a id="waiting-on-chad"></a>[Decision history](process/DECISIONS_HISTORY.md) · [Archive and move map](archive/INDEX.md).

</details>

**Papers:** [papers/](papers/README.md). [Paper 1](https://doi.org/10.5281/zenodo.25168574) (the sharp floor for Markov jump memories) and [Paper 2](https://doi.org/10.5281/zenodo.25132855) (inertial memories) are on the heat cost of tracking a binary world through a noisy sensor, both on Zenodo. [Paper 3](https://doi.org/10.5281/zenodo.25187395) (The Six-Slot Price of Avoiding the Last Loss) is version 1 on Zenodo (14 Dec 2026; record 25187395). [Paper 4](https://doi.org/10.5281/zenodo.25190148) (When Separate Agents Share a Judgment) is version 1 on Zenodo (14 Dec 2026; record 25190148). [Paper 5](https://doi.org/10.5281/zenodo.25208541) (Antifragility by Design: When Fragile Parts Make the Whole Stronger) is version 2 on Zenodo (14 Dec 2026; record 25208541); version 1 (record 25207099) is superseded ([erratum](papers/antifragility/ERRATA.md)). [Paper 6](papers/architect/paper.pdf) (The Architect: What a Judge Across All Levels Must Know), by Chad Mitchell, December 2026, is in the repository; its Zenodo DOI is pending.
