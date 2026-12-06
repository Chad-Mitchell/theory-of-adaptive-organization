# A Theory of Adaptive Organization

*Chad Mitchell ([@torusflow](https://x.com/torusflow)). Public working draft, CC0.*

**Judgment** is acting on a model of a world that has not arrived yet, so as not to fail, at any scale from a cell to a firm. Its **cost** is what the system spends to judge, holding memory and buying and sharing information, plus what its misses cost, being wrong or late, all without going broke ([`THEORY.md`:11](THEORY.md), [`CORE.md`](CORE.md#1-the-cost)). A colony deciding where to forage still knows the season without scouts. **To beat its best choice without a report, it needs information. The task sets a floor in bits; the scouting technology sets a floor on their cost.**

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

The bit floor is proved for finite decisions with bounded loss and a deadline. Buy a feasible report when the loss it prevents is worth its cost. Two reports may pay together when neither pays alone.

The selection hypothesis is untested. Can a reachable design do as well for less, outside a prespecified margin? [Test](CORE.md#6-the-hypothesis-and-how-a-miss-is-read) · [Floor](theory/universal-floor-2026-12-05/NOTE.md) · [When memory pays](theory/unified-2026-12-05/NOTE.md#7-when-memory-first-pays) · [Designs](CORE.md#design-rule-ledger)

![One-bit task minimum, metered read cost, ideal reset comparison and two illustrative systems](figures/judgment_floor.png)

*PROVED-IN-CLASS; illustrative points only — zero error on this task requires one bit, and each curve shows cost in units of its own first-bit charge.*

<details><summary>Class results, work registers and reproduction</summary>

## What holds in general

[Theory index](theory/README.md) · [Worked examples and credits](theory/unified-2026-12-05/COMPANION.md) · Claim status: [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md)

1. **The cost is a priced sum.** *GENERAL.* [Representation](theory/README.md#priced-sum).
2. **Memory costs heat.** *GENERAL.* [Heat bound](theory/README.md#heat).
3. **Higher stakes buy more judgment.** *GENERAL.* [Stake comparison](theory/README.md#stakes).
4. **A boundary can be enough.** *GENERAL; WORKED-CLASS-ONLY.* [Screening](theory/README.md#screen).
5. **Convex payoffs gain from shocks, and caps can reverse it.** *GENERAL.* [Cap reversal](theory/README.md#shocks).
6. **Zero-gain control drops out.** *GENERAL.* [Control identity](theory/README.md#control).

## What the minimum buys

- **When memory pays.** *GENERAL; WORKED-CLASS-ONLY.* [Thresholds](theory/README.md#memory).
- **The exact floor for a fully read finite world.** *WORKED-CLASS-ONLY.* [Flux and steering](theory/README.md#full-read).
- **Through a noisy sensor.** *GENERAL; WORKED-CLASS-ONLY.* [Sensor bounds](theory/README.md#sensor).
- **Layers.** *WORKED-CLASS-ONLY.* [Count](theory/README.md#layers).
- **Holographic memory.** *WORKED-CLASS-ONLY.* [Shared or local](theory/README.md#sharing).
- **Boundary.** *WORKED-CLASS-ONLY.* [Capacity](theory/README.md#boundary).
- **Rebuild and gaining from shocks.** *WORKED-CLASS-ONLY; the general joining claim is a CONJECTURE (T50).* [Repair](theory/README.md#repair).
- **Acting.** *WORKED-CLASS-ONLY.* [Actuation](theory/README.md#acting).
- **Join, stay and leave (the swarm rule).** *SYNTHESIS; WORKED-CLASS-ONLY.* [Membership](theory/README.md#swarm).

## Where it stands, in full

[Selection and field evidence](CORE.md#5-the-evolutionary-route) · [Test and qualification](CORE.md#6-the-hypothesis-and-how-a-miss-is-read) · [Open misses](CORE.md#7-what-remains) · [Cases](theory/applications/README.md).

## What remains

**Direction (Chad, 30 November 2026):** compress the repo and generalize the cost for parts and wholes. Physics and real-data work stay parked under their restart conditions. This is the only ranked list.

## Ranked gaps

| ID | rank | tag | gap | work order |
|---|---|---|---|---|
| BICAUSAL | parked | math | No general two-way heat/response/capacity result. | [Details](theory/unified-2026-12-05/READING_NOTES.md#bicausal) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad (standing hold, no action pending). |
| DATA-ONE | parked | data | One qualified field test. | [Details](theory/unified-2026-12-05/READING_NOTES.md#data-one) Restart: Chad's sign-off; decider: Chad (standing hold, no action pending). |
| RS-SCREEN | parked | data | No candidate passed the screen. | [Details](theory/unified-2026-12-05/READING_NOTES.md#rs-screen) Restart: Chad's sign-off; decider: Chad (standing hold, no action pending). |
| CL11 | 4 | math | Drift-intensity control, not additive feedback. | [Details](theory/unified-2026-12-05/READING_NOTES.md#cl11) |
| CX2-SETTLE | 5 | math | Settling beyond proved coupling classes. | [Details](theory/unified-2026-12-05/READING_NOTES.md#cx2-settle) |
| SENSOR-BOUND | parked | math | Which finite-speed sensors pay a premium, and how much? | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-bound) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad (standing hold, no action pending). |
| SENSOR-NU | parked | math | Least heat at finite noise refresh. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-nu) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad (standing hold, no action pending). |
| SENSOR-TIMING | parked | math | Large memory limit for a count sensor. | [Details](theory/unified-2026-12-05/READING_NOTES.md#sensor-timing) Restart: Chad's word (physics tabled 30 Nov 2026, Direction line above); decider: Chad (standing hold, no action pending). |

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
| MV9-DECISION | External timestamp for a preregistration | Plan set 30 Nov 2026; untested | [Details](theory/unified-2026-12-05/READING_NOTES.md#mv9-decision); decider: Ace. |
| LOCK-V1.5 | Version tag and proposed split | Not planned while THEORY.md stays locked; staleness is handled by process/THEORY_ERRATA.md | [Details](theory/unified-2026-12-05/READING_NOTES.md#lock-v15); decider: Chad, no action pending. |

## How to check it

[Commands and Lean scope](theory/unified-2026-12-05/READING_NOTES.md#how-to-check-it) · [Sources and repository guide](theory/unified-2026-12-05/READING_NOTES.md#where-to-read) · <a id="waiting-on-chad"></a>[Decision history](process/DECISIONS_HISTORY.md) · [Archive and move map](archive/INDEX.md).

</details>
