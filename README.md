# A Theory of Adaptive Organization

*Chad Mitchell ([@torusflow](https://x.com/torusflow)). Public working draft, CC0.*

**Judgment** is acting on a model of a world that has not arrived yet, so as not to fail, at any scale from a cell to a firm. Its **cost** is what the system spends to judge, holding memory and buying and sharing information, plus what its misses cost, being wrong or late, all without going broke ([`THEORY.md`:11](THEORY.md), [`CORE.md`](CORE.md#1-the-cost)). A colony deciding where to forage still knows the season without scouts. **To beat its best choice without a report, it needs information. The task sets a floor in bits; the scouting technology sets a floor on their cost.**

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

The bit floor is proved for finite decisions with bounded loss and a deadline. Buy a feasible report when the loss it prevents is worth its cost. Two reports may pay together when neither pays alone.

The selection hypothesis is untested. Can a reachable design do as well for less, outside a prespecified margin? [Test](CORE.md#6-the-hypothesis-and-how-a-miss-is-read) · [Floor](theory/universal-floor-2026-12-05/NOTE.md) · [When memory pays](theory/unified-2026-12-05/NOTE.md#7-when-memory-first-pays) · [Designs](CORE.md#design-rule-ledger)

![One-bit task minimum, metered read cost, ideal reset comparison and two illustrative systems](figures/judgment_floor.png)

*PROVED-IN-CLASS; illustrative points only — this task requires one bit, and each curve shows cost in units of its own first-bit charge.*

<details><summary>Class results, work registers and reproduction</summary>

## What holds in general

[Full statements, assumptions and credits](CORE.md#2-the-method-and-what-holds-in-general). Claim status: [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md).

1. **The cost is a priced sum.** *GENERAL.* Theorem R1 needs its representation axioms. The causal bit floor and a metered read curve bound cost, not necessarily sharply; a feasible policy must deliver the performance too.
2. **Memory costs heat.** *GENERAL.* The known single-bath inequalities bound learning rate in the stated bipartite models. Ideal reset costs kBT ln 2 per erased unbiased bit without side information, not per read.
3. **Higher stakes buy more judgment.** *GENERAL.* Spend is nondecreasing on a fixed menu with slack ruin.
4. **A boundary can be enough.** *GENERAL; WORKED-CLASS-ONLY.* A factorizing cut screens. An approximate causal interface also needs a risk margin.
5. **Convex payoffs gain from shocks, and caps can reverse it.** *GENERAL.* Jensen applies before the cap.
6. **Zero-gain control drops out.** *GENERAL.* Zero additive drift gain keeps the original well-posed process.

## What the minimum buys

- **When memory pays.** *GENERAL; WORKED-CLASS-ONLY.* Use the least added cost per positive loss saving with a common blind baseline. A first-bit slope needs an attainable convex trade-off. For a terminal read, a common best action across posteriors means no decision gain.
- **The exact floor for a fully read finite world.** *WORKED-CLASS-ONLY.* Stationary flux prices exogenous tracking. With steering there is no design-independent floor on memory heat alone that is positive at nonblind loss; the finite jump-class floor is on total production.
- **Through a noisy sensor.** *GENERAL; WORKED-CLASS-ONLY.* A positive fast sensor has a learning-rate multiplier. The fast symmetric binary corridor is sharp; at finite speed the XOR premium is strict. Erasures rule out universal strictness. A separate finite quantum-encoding result bounds a classical readout, not its price.
- **Layers.** *WORKED-CLASS-ONLY.* Count profitable increments only if their benefits diminish.
- **Holographic memory.** *WORKED-CLASS-ONLY.* In the matched sum task one shared memory is cheaper; separate queries can favor local copies.
- **Boundary.** *WORKED-CLASS-ONLY.* The tracked flow scales with area under bounded boundary capacity per area; this is not the holographic bound on stored bits.
- **Rebuild and gaining from shocks.** *WORKED-CLASS-ONLY; the general joining claim is a CONJECTURE (T50).* A miss can justify repair when its feedback predicts avoidable loss.
- **Acting.** *WORKED-CLASS-ONLY.* Pricing actuation and the probe can reverse the preferred policy.
- **Join, stay and leave (the swarm rule).** *SYNTHESIS; WORKED-CLASS-ONLY.* Staying assumes the part does not move the signal. For alignment, shares must match stakes. A subtree game can have a potential; the world may be modeled as one more party.

## Where it stands, in full

Selection needs four conditions: strength, reachability, relevant charges, and a coupling that settles; a strongly monotone game need not be reversible. [Evidence, misses and qualifications](CORE.md#6-the-hypothesis-and-how-a-miss-is-read). T61: independent review reported in [the T61 row of the retired work list](https://github.com/Chad-Mitchell/theory-of-adaptive-organization/blob/1eed183f3888e8e3eead5956bbf1e8cb4233510a/OPEN_WORK.md#L112).

## What remains

**Direction (Chad, 30 November 2026):** compress the repo and generalize the cost for parts and wholes. Physics and real-data work stay parked under their restart conditions. This is the only ranked list.

## Ranked gaps

| ID | rank | tag | gap | work order |
|---|---|---|---|---|
| BICAUSAL | parked | math | No general two-way heat/response/capacity result. | [Details](theory/unified-2026-12-05/READING_NOTES.md#bicausal) Restart: Chad's word; decider: Chad. |
| DATA-ONE | parked | data | One qualified field test. | [Details](theory/unified-2026-12-05/READING_NOTES.md#data-one) Restart: Chad's sign-off; decider: Chad. |
| RS-SCREEN | parked | data | No candidate passed the screen. | [Details](theory/unified-2026-12-05/READING_NOTES.md#rs-screen) Restart: Chad's sign-off; decider: Chad. |
| CL11 | 4 | math | Drift-intensity control, not additive feedback. | [Details](theory/unified-2026-12-05/READING_NOTES.md#cl11) |
| CX2-SETTLE | 5 | math | Settling beyond proved coupling classes. | [Details](theory/unified-2026-12-05/READING_NOTES.md#cx2-settle) |
| SENSOR-BOUND | parked | math | Which finite-speed sensors pay a premium, and how much? | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-bound) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad. |
| SENSOR-NU | parked | math | Least heat at finite noise refresh. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-nu) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad. |
| SENSOR-TIMING | parked | math | Large memory limit for a count sensor. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-timing) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad. |

## Open, not ranked

| ID | Item | State | Note |
|---|---|---|---|
| T11 | Drifting-world theorem | Open math | [Details](theory/unified-2026-12-05/READING_NOTES.md#t11) |
| T13 | Robust layers and diversity | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#t13) |
| T14 | Does stress strengthen a system? | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#t14) |
| T18 | Predictive rhythm count | Open, but deprioritized; a closed-form count is not required for the hypothesis | [Details](theory/unified-2026-12-05/READING_NOTES.md#t18) |
| T52 | Oversight test | Open; not preregistered. Preregister and hash-lock before any run | [Details](theory/unified-2026-12-05/READING_NOTES.md#t52) |
| UFR-GAPS | Self-induced drift, redesign and forgetting | Open (independently reviewed, PR #265); needs data (the authors' forgetting curves for gap 3) | [Details](theory/unified-2026-12-05/READING_NOTES.md#ufr-gaps) |
| CAUSAL-OVER-RESPONSE | Scoring over-response | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#causal-over-response) |
| T21-T24 | Rhythm follow-ups | Open; each needs a new prereg on a fresh confirmation set, not a re-score | [Details](theory/unified-2026-12-05/READING_NOTES.md#t21-t24) |
| T49-LOSSES | Other task losses | Open | [Details](theory/unified-2026-12-05/READING_NOTES.md#t49-losses) |

## Waiting on Chad

| ID | Item | State |
|---|---|---|
| T72 | Composite contest; retained open miss · [Details](theory/unified-2026-12-05/READING_NOTES.md#t72) | Closed 28 Nov 2026 |
| C1 | Retired correction post · [Details](theory/unified-2026-12-05/READING_NOTES.md#c1) | Closed 27 Nov 2026 |
| C3 | Hypothesis label · [Details](theory/unified-2026-12-05/READING_NOTES.md#c3) | Closed 29 Nov 2026 |
| C4 | Explainer video · [Details](theory/unified-2026-12-05/READING_NOTES.md#c4) | On hold |
| C5 | EVOSIM · [Details](theory/unified-2026-12-05/READING_NOTES.md#c5) | Parked |
| C6 | Merged-branch cleanup · [Details](theory/unified-2026-12-05/READING_NOTES.md#c6) | Closed 29 Nov 2026 |
| MV9-DECISION | Timestamp proof · [Details](theory/unified-2026-12-05/READING_NOTES.md#mv9-decision) | Plan set 30 Nov 2026; untested |
| LOCK-V1.5 | Version and lock changes · [Details](theory/unified-2026-12-05/READING_NOTES.md#lock-v15) | Awaiting Chad |

## How to check it

[Commands and Lean scope](theory/unified-2026-12-05/READING_NOTES.md#how-to-check-it) · [Sources, credits and repository guide](theory/unified-2026-12-05/READING_NOTES.md#where-to-read).

</details>
