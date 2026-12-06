# Viability admits designs; copying changes their abundance

**PROVED (in-model).** A viability test admits stepping stones without ranking them; for faithfully copied designs in a common exogenous ergodic world, the difference in mean log offspring after upkeep predicts the exponential rate at which their abundance ratio changes.

**Viability — PROVED (in-model).** A persistence test removes a design when a named account hits ruin. Two designs that avoid ruin both pass; nothing in that test prefers one to the other. [General form, §3, trichotomy](../GENERAL_FORM.md#3-q1-what-copying-produces-and-what-an-observer-can-identify) (`theory/GENERAL_FORM.md:83–87`).

**Copying — PROVED (in-model).** Start with positive abundances and faithful inheritance, without mutation or frequency dependence. In regime Eₜ, type i multiplies by Wᵢ(Eₜ) after upkeep. With positive multipliers, integrable logs and common stationary ergodic regimes, the log ratio log(Nᵢ(T)/Nⱼ(T)) is its initial value plus the sum of log Wᵢ − log Wⱼ. Dividing by T gives the limiting rate E log Wᵢ − E log Wⱼ. This is an outcome, not a goal. It does not discover absent types or identify judgment costs from abundance alone. [Premises and limits](../GENERAL_FORM.md#2-premises-and-the-premise-that-is-not-used) (`theory/GENERAL_FORM.md:48–89`).

**Reusable stepping stones — PROVED (in-model).** On a finite directed mutation graph with a fixed viability test, keep every accepted design available as a parent and eventually try each outgoing edge. The pool reaches exactly the designs connected to viable seeds by viable directed paths. Every addition extends such a path; conversely, once its parent is retained, the next edge of any such path is eventually tried. Survival alone fails: if a has edges to b and c, both absorbing and all three viable, replacing the sole parent a with b makes c unreachable.

**“More options is better” — FAILS.** A second safe exit need not improve survival. An unused capability with upkeep 0.2 can leave its owner with 1.8 offspring per generation against the specialist’s 2. Even at equal upkeep, menus {a,b} and {c} swap rank when the probability of needing c changes from 0.1 to 0.9. The count alone decides none of these comparisons.

**Identifying prices — PROVED (in-model; finite intervention grid).** Fix independently settable operation counts z and measure mean log offspring g(e,a,z) at every combination of regime e, forced response a and counts. A ledger g(e,a,z) = g(e,a,0) − Σⱼ pⱼzⱼ with fixed nonnegative prices exists on this grid **iff** every unit increment of operation j changes g by the same nonpositive amount at every load, response and regime. Differencing gives necessity and identifies each price; summing the increments from zero reconstructs every cell. This identifies prices on the named axes, not the axes themselves.

**Toy check — PROVED (in-model).** One filter retains half the daughter tags; a second retains two thirds. On independent tags the retained fractions multiply, giving prices log 2 and log(3/2). An overlapping filter has the same solo effects but admits 54 daughters where the additive prediction is 36. Joint interventions distinguish the two mechanisms. [Exact count](code/astra_r2_ledger.py)

**Five terms and the cap — OPEN.** Neither a survival test nor this grid derives the five coordinates of the judgment ledger or the acceptable probability of ruin for a natural system.

## Open comparisons

1. **OPEN — Identify one causal ledger.** Lock the unit at risk, operations, rival and error budget. Calibrate on forced single operations; challenge additivity on joint loads and held-out architectures. [Qualification](../../CORE.md#6-the-hypothesis-and-how-a-miss-is-read)
2. **OPEN — Test option value against option count.** Keep the menu and upkeep fixed; move the cue from before to after the last reversible choice. Predict the change in net retention before observing it.
3. **OPEN — Connect advantage to occupation.** Fix mutation access, noise sharing, population context and time available. Test whether a better design is reached, not just whether it wins when supplied. [EVO1: creation and sharing barriers](../../records/tests/EVO1/RESULTS_EVO.md)
