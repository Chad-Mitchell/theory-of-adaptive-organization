# Theory: results and where to find them

Start with [Designing an adaptive organization](final-form-2026-12-07/NOTE.md) for the two design theorems and their cases, [CORE](../CORE.md) for the argument and the [claim ledger](../measurement/CLAIM_MAP_v2.md) for status. The design question is what one can build from the available parts. Whether selection brings a population to that design is a different question.

<a id="neighbors"></a>

**Neighbors.** What this comparison adds beside each one. The wording is the claim already stated in [CORE](../CORE.md).

| Neighbor | What this comparison adds | Stated in |
|---|---|---|
| Rational inattention. Sims, C. A. 2003. Implications of rational inattention. *J. Monet. Econ.* 50:665–690. doi 10.1016/S0304-3932(03)00029-1. | Derives information prices from the charges of available mechanisms: a lower bound on what the bits cost, which need not be one price per bit. | [The technology's price](../CORE.md#3-the-floor-class-by-class) |
| Bayesian decision theory. Berger, J. O. 1985. *Statistical Decision Theory and Bayesian Analysis*. Springer. doi 10.1007/978-1-4757-4286-2. | For a specified finite coordination class with effective rules and rational data, constructs an optimal feasible implementation or certifies infeasibility. | [Finite design](../CORE.md#theorem-d) |
| Information thermodynamics. Landauer, R. 1961. Irreversibility and Heat Generation in the Computing Process. *IBM J. Res. Dev.* 5:183–191. doi 10.1147/rd.53.0183. Still, S., Sivak, D. A., Bell, A. J. and Crooks, G. E. 2012. Thermodynamics of Prediction. *Phys. Rev. Lett.* 109:120604. doi 10.1103/PhysRevLett.109.120604. | Connects physical information cost to the task's design and the stake on a mistake. The reversible one-bath reset prices an erased unbiased bit with no side information. | [Thermal cost](../CORE.md#1-the-cost), [reset bound](../CORE.md#3-the-floor-class-by-class) |
| Free energy principle. Friston, K. 2010. The free-energy principle: a unified brain theory? *Nat. Rev. Neurosci.* 11:127–138. doi 10.1038/nrn2787. | States an independently metered design benchmark and the conditions for a miss. No field result qualifies as a test yet. | [How a miss is read](../CORE.md#6-the-hypothesis-and-how-a-miss-is-read) |
| Kelly and ruin. Kelly, J. L., Jr. 1956. A New Interpretation of Information Rate. *Bell Syst. Tech. J.* 35:917–926. doi 10.1002/j.1538-7305.1956.tb03809.x. | Separates the acceptable ruin limit from ranking the designs that meet it, and from the Kelly growth map. | [Cap](../CORE.md#terms-and-cap), [ranking](../CORE.md#1-the-cost), [growth map](../CORE.md#5-the-evolutionary-route) |

## Design from legal parts

| Question | Reviewed result and limit |
|---|---|
| When should I replace a design? | [Theorem U: compare complete policies](final-form-2026-12-07/ITEM_01_unifier.md). Among plans that meet the same ruin cap, switch if the mistakes avoided are worth more than the extra charge. The note works through memory, sensors, sharing, layers, splitting, acting, probing, repair and survival. A noninvasive probe can earn its fee by changing a later choice; maximizing survival gives a different objective from minimizing cost under a cap. |
| Which design can I actually build? | [Theorem D: finite design from parts](final-form-2026-12-07/ITEM_02_design.md). With a finite specification, use only the information each part has when it acts. Exact rational inputs give a policy or certify infeasibility. A shared lottery and independent private coins give different menus. In the two-bit example a shared lottery attains 31/64 against 19/32 for the best safe-enough deterministic build. The information floor does not supply that design. |
| Can a tool design my system, and how large can it be? | [General finite solver and scaling](design-solver-2026-12-08/NOTE.md). Write a finite system as a tree of world draws, parts' information, charges, loss, ruin and cap; `tools/design_solver.py` returns the cheapest deterministic plan, the best public lottery with its supporting price, or an infeasibility certificate, and reproduces the repo's finite design answers. Exact design of every large system is NP-hard or worse; small interfaces, local records or small interaction width give exact or certified-gap answers. Search and selection are not exempt from these limits. |
| Can I design a large system from local measurements? | [Compact design from local tables](design-large-2026-12-08/NOTE.md). For binary builds with an expected cost and risk written as small local tables, mixed differences give the finest additive modules and the interaction graph; a narrow elimination order gives the exact design, and a cut gives certified lower and upper bounds with a replayed safe witness or none. An 80-site example with 2^80 distinct setup charges gets its exact design at width two. [Selection and modules](design-large-2026-12-08/SELECTION_MODULES.md) separates weak coupling from discovering modules: when comparisons reveal partners, when they cannot within a stated budget, and how selection can change the coupling it meets. |
| What changes when the world drifts? | [Hidden regimes, reserve, redesign and steering](final-form-2026-12-07/ITEM_03_dynamic.md). The regime can affect the transitions without being shown to the controller. A negative mean reserve increment does not force ruin on every path. The note separates the discounted and average-cost cases, gives three conditional forgetting results and prices a two-setting mobility control. It does not identify a trained system's update dynamics or a general price of controlling noise. |
| Which costs and risks are inputs? | [Theorems E and Pε: accounts and the ruin cap](final-form-2026-12-07/ITEM_04_terms_cap.md). Assigning every charge once to keep, obtain, share or act reproduces the total; it does not identify those prices independently. Survival gives a least achievable risk, not the risk one ought to accept. On a finite menu with free shared lotteries, a price can support a specified feasible cap without making every tied plan feasible. |
| What can I conclude without measuring a system? | [Assumptions and counterexamples](final-form-2026-12-07/ITEM_05_generality.md). Restricting a menu cannot improve its best value at fixed scores. A bound on required information needs the right blind comparison; putting the design's cap on that comparator can give a false one-bit demand. Neither the bound nor the optimum predicts what a population will choose. |

[Review reports](final-form-2026-12-07/reviews/) · [Calculations and compiler outputs](final-form-2026-12-07/code/) · [Earlier worked examples and credits](unified-2026-12-05/COMPANION.md) · [Earlier comparison proofs](unified-2026-12-05/NOTE.md).

Tools and fixtures added after the final form: [wrong inputs, no coordinator and private coins](model-error-deadline-2026-12-09/NOTE.md) (tools/model_error.py, tools/deadline.py, tools/private_coins.py) · [acceptance tests 3 and 4: a bad strict equilibrium in an aligned game, and splits that must keep private deviations](acceptance-2026-12-10/STRATEGIC_AND_SPLIT.md) · [map of the 5 December unified merge (historical, not a live queue)](unified-2026-12-05/PR_MAP.md).

## General results

<a id="priced-sum"></a>

**The cost is a priced sum.** *GENERAL.* Theorem R1 needs its representation axioms. The causal bit floor and a metered read curve bound cost, not necessarily sharply; a feasible policy must deliver the performance too. [Representation and frontier](unified-2026-12-05/COMPANION.md#representation-and-general-comparisons).

<a id="heat"></a>

**Memory costs heat.** *GENERAL.* The known single-bath inequalities bound learning rate in the stated bipartite models. Ideal reset costs kBT ln 2 per erased unbiased bit without side information, not per read. [Heat and cited sources](unified-2026-12-05/COMPANION.md#heat-and-tracking).

<a id="stakes"></a>

**Higher stakes buy more judgment.** *GENERAL.* Spend is nondecreasing on a fixed menu whose cap-feasible set does not depend on the stake (binding or not). [Comparative statics](unified-2026-12-05/COMPANION.md#representation-and-general-comparisons).

<a id="screen"></a>

**A boundary can be enough.** *GENERAL; WORKED-CLASS-ONLY.* A factorizing cut screens. An approximate causal interface also needs a risk margin. [Blanket and interface](unified-2026-12-05/COMPANION.md#layers-shared-memory-and-boundaries).

<a id="shocks"></a>

**Convex payoffs gain from shocks, and caps can reverse it.** *GENERAL.* Jensen applies before the cap. [Payoffs and ruin](unified-2026-12-05/COMPANION.md#repair-volatility-and-acting).

<a id="control"></a>

**Zero-gain control drops out.** *GENERAL.* Zero additive drift gain keeps the original well-posed process. [Identity and scope](unified-2026-12-05/COMPANION.md#representation-and-general-comparisons).

## Design results

<a id="memory"></a>

**When memory pays.** *GENERAL; WORKED-CLASS-ONLY.* Use the least added cost per positive loss saving with a common blind baseline. A first-bit slope needs an attainable convex trade-off. For a terminal read, a common best action across posteriors means no decision gain. [Onset proof](unified-2026-12-05/NOTE.md#7-when-memory-first-pays).

<a id="full-read"></a>

**The exact floor for a fully read finite world.** *WORKED-CLASS-ONLY.* Stationary flux prices exogenous tracking. With steering there is no design-independent floor on memory heat alone that is positive at nonblind loss; the finite jump-class floor is on total production. [Full-read proof](flux-floor-2026-12-04/NOTE.md).

<a id="sensor"></a>

**Through a noisy sensor.** *GENERAL; WORKED-CLASS-ONLY.* A positive fast sensor has a learning-rate multiplier. The fast symmetric binary corridor is sharp; at finite speed the XOR premium is strict. Erasures rule out universal strictness. A separate finite quantum-encoding result bounds a classical readout, not its price. [Sensor bounds](universal-floor-2026-12-05/NOTE.md).

<a id="layers"></a>

**Layers.** *WORKED-CLASS-ONLY.* Count profitable increments only if their benefits diminish. [Layer assumptions](LAYER_CONVEXITY.md).

<a id="sharing"></a>

**Holographic memory.** *WORKED-CLASS-ONLY.* In the matched sum task one shared memory is cheaper; separate queries can favor local copies. [Sharing calculation](HOLOGRAPHIC_MEMORY_2026-11-22.md).

<a id="boundary"></a>

**Boundary.** *WORKED-CLASS-ONLY.* The tracked flow scales with area under bounded boundary capacity per area; this is not the holographic bound on stored bits. [Capacity and area](AREA_LAW_PROBE_2026-11-23.md).

<a id="repair"></a>

**Rebuild and gaining from shocks.** *WORKED-CLASS-ONLY; the general joining claim is a CONJECTURE (T50).* A miss can justify repair when its feedback predicts avoidable loss. [What remains conjectural](ANTIFRAGILITY_CONJECTURE_2026-11-23.md). Across scales (12 December 2026): a whole gains from fragile parts only through a capture channel, with exact gates (a captured discovery must be worth more than two rebuilds under independent shocks) and a fixed shape for the optimal exposure plan under one ruin cap. [Cross-scale antifragility](keepers-2026-12-12/CROSS_SCALE_ANTIFRAGILITY.md).

<a id="acting"></a>

**Acting.** *WORKED-CLASS-ONLY.* Pricing actuation and the probe can reverse the preferred policy. [Actuation comparison](ACTING_LOOP_2026-11-22.md).

<a id="swarm"></a>

**Join, stay and leave (the swarm rule).** *SYNTHESIS; WORKED-CLASS-ONLY.* Staying assumes the part does not move the signal. Shares that match stakes align a part; they are needed only at a smooth interior optimum with a common loss curve. A subtree game can have a potential; the world may be modeled as one more party. [Stay, align and re-form](swarm/SWARM_RULE.md).

## Selection, tests and other routes

The selection hypothesis is untested. After deriving an attainable design benchmark, check four conditions: strength, reachability, relevant charges, and a coupling that settles; a strongly monotone game need not be reversible. Even identical interests can cycle under simultaneous updates. [Evidence, misses and qualifications](../CORE.md#6-the-hypothesis-and-how-a-miss-is-read) · [Simulations](unified-2026-12-05/COMPANION.md#selection-and-simulation-evidence) · [Open misses](../CORE.md#7-what-remains).

- [Flux](flux-floor-2026-12-04/NOTE.md), [steering](network-floor-2026-12-05/NOTE.md), [sensor prices](sensor-price-2026-12-05/NOTE.md) and [the former worked figure](../figures/master_curve.md).
- [Co-adaptation](COADAPTATION.md), [nesting](nesting-2026-11-28/NESTING.md), [time](nesting-2026-11-28/TIME.md) and [applications](./applications/README.md).
- [Selection assumptions](SELECTION_AXIOMS.md), [qualification](../measurement/FRAMEWORK.md), [formal coverage](../formal/lean/README.md), [current work register](../README.md#ranked-gaps) and [earlier work orders and reproduction](unified-2026-12-05/READING_NOTES.md).
- [Unified theorem](UNIFIED_THEOREM.md). One attainable set for the information bounds, the physical floors (including the noisy-sensor heat floor), the curve \(\varepsilon\mapsto V_\varepsilon\), and selection with multiplicity. The exact coverage band there is for a new prediction. T27 stays failed.
- [Records and physics](oph-bridge-2026-12-05/NOTE.md) is a side question. The optional [draft journal comparison](oph-journal-order-2026-12-05/PREREG.md) tests a link to Bernhard Mueller's Observer Patch Holography implementation, not the cost-of-judgment core. It is not locked or run; the other [physics work](../archive/physics-tabled/) stays parked.
- [Current prior-art comparisons](../measurement/PRIOR_ART.md), [archive index and moved paths](../archive/INDEX.md), [frozen evidence](../records/README.md).
- 12 December 2026 worked results: [classical versus quantum memory on the tracking floor](keepers-2026-12-12/CLASSICAL_VS_QUANTUM_TRACKING.md) (the information floor also binds a finite-dimensional Gibbs-preserving quantum memory; a classical rotor approaches it and a single qubit does not; the qubit envelope \(Q_R\) is not best under a spectral cap only, since commuting-class qubits outside its narrow class beat it at large contrast; whether it is best at the benchmark contrast is open) · [finite-message trade and the stopped cascade](keepers-2026-12-12/MARKET_AND_CASCADE_NOTES.md) (an exact trade bound whose priority is unverified; the cascade tail is the known Yule–Simon distribution).
- 13 December 2026: [symmetric relay-chain heat](keepers-2026-12-13/HIERARCHY_HEAT.md) (correlation product and heat identity proved for symmetric relays; inside the speed box \(G=4L\), at \(L=64,256,1024\) the explicit profile exceeds \((1-1/L)\lambda+(1-2/L)\ln\lambda\), \(\lambda=\ln(4L\sqrt L)\), by 1.091, 1.292, 1.425. Those three observations are consistent with a bounded remainder; they do not prove one. The sign-dependent and tree formulas in that note are unverified there, and the minimum over all two-state rates stays open). Shorter records beside it: the unvisited-state count \(\lceil\log_2(N+1)\rceil\); exchangeable judges whose tested coupling lowers \(J\) by 42.9% at rate cap 50 and \(N=100\), with spinodal \(k=1.653\) at field 0.3; a phase judge whose four stored settings are 15.5% higher at \(\omega=0\) and 2.7% lower at \(\omega=8\). Those comparisons do not locate a threshold. [Index](keepers-2026-12-13/README.md).
- 14 December 2026 bridge notes: [formation width and the interface](bridge-2026-12-14/NOTE.md). One excludable shared record on a priced delivery tree has a single terminal club at each entry width, and that club is the cheapest design exactly when the width meets a cut formula. A component is decision-equivalent to another when their convex upper sets of joint outcome charges agree; passing only one minimized number can select the wrong parent plan. The per-member charges in the examples were chosen, not measured.
