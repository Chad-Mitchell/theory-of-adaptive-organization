# The cost of judgment: designing an adaptive organization

## 1. Compare complete plans <a id="theorem-u"></a><a id="1-the-cost"></a>

**Theorem U — complete-policy replacement. PROVED (in-model).** Among plans that the parts can carry out and that meet the same ruin cap, a replacement is better exactly when the stake times the loss it saves exceeds its extra charge. An optimal plan is one that no feasible replacement improves on.

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

A plan says what to install and what each part will do at every history it can distinguish, including after a miss or an action it seldom takes. It need not store a table. Give it only its actual records, signals, clocks, shared resources and opportunities to act. Score the paths *its own actions* produce. Let \(c_u\) be its actual expected charge, \(d_u\) its expected decision loss, and \(r_u\) its probability of ever crossing the stated ruin boundary by the horizon. With a nonnegative stake \(w\), put all charges and staked losses in the same units, per run or per unit time as specified. The design problem is

$$V_\epsilon=\inf_{u:\,r_u\le\epsilon} (c_u+w d_u).$$

Subtract the totals of two feasible designs to get U. Restricting the menu cannot lower the infimum. Allowing a free option the parts can ignore cannot raise it. Equivalently minimize \(F_\epsilon(d)+wd\) in the sense of an infimum, where \(F_\epsilon(d)\) is the infimum of actual charge at loss at most \(d\) and ruin at most \(\epsilon\). Write *minimum* only when an implementable plan attains it. Survival admits designs; it does not rank the survivors. [Proof of U](theory/final-form-2026-12-07/ITEM_01_unifier.md#theorem-u--complete-policy-replacement)

In the thermal class the resource charge is the heat rate from the memory bath:

$$J = \dot Q + w\,\mathbb{E}[\ell] \qquad\text{subject to}\qquad P(\text{ruin})\le\varepsilon.$$

\(w\) converts the loss into the currency of the heat. Temperature does not set \(w\). *DEFINITION: `theory/GENERAL_FORM_PHYSICS_2026-11-22.md:25–33`.*

[`THEORY.md`](THEORY.md) (v2.9 draft, frozen 27 November 2026) keeps its proofs and five-term display; the physical cost display in §1 is the adopted one (T40, resolved). Where the texts differ, CORE governs the cost and argument; the [headline ledger](measurement/CLAIM_MAP_v2.md) governs statuses. [Errata](process/THEORY_ERRATA.md)

<a id="theorem-d"></a><a id="2-the-method-and-what-holds-in-general"></a>

## 2. Find the best build, then bound what it must pay

**Theorem D — finite design (PROVED-IN-CLASS).** Supply the world’s initial distribution and its response to each legal action; the task and when it is revealed; the finite horizon, hardware and local choices; and the path charges, loss, stake, ruin event and cap. For finite implementations, alphabets and histories, a nonempty feasible menu in the specified coordination class attains a minimum. With an effective finite grammar and rational input data, the construction returns a plan or certifies infeasibility. It need not be fast or have a unique answer. [Theorem and construction](theory/final-form-2026-12-07/ITEM_02_design.md#the-finite-design-theorem)

For each installed build, enumerate response rules on the parts’ actual information. Multiply the controlled chance probabilities along each path and sum the charges, losses and ruin flags with those weights. Deterministic design scans the resulting rows. If a free common draw can select the complete build before play, expected cost and ex ante risk average: optimize the weights by linear programming. For expected cost with one cap, one row or a mixture of two straddling rows suffices; requiring safety on *every* branch is a different problem. Independent private coins instead give products of probabilities and a polynomial program, not the public lottery. A finite controller with perfect recall and legal branch choices can work backwards, retaining attainable risk–cost pairs and the actions that realize them.

One known task takes one score per plan. A distribution of possible tasks takes one legal plan facing the joint draw, not an average of plans that knew the task early. Without a prior one can instead specify a finite family, per-task caps, and an ordering by worst cost or worst regret. The opponent must not see the realized hidden lottery for that program; several task constraints can require more than two plans. Without *any* ordering the optimum is unspecified. A finite world alone does not ensure finite hardware; safe machines costing \(1/n\) can approach zero without attaining it. Compact feasible sets and lower-semicontinuous scores can restore attainment, not necessarily computability. [Boundaries and counterexamples](theory/final-form-2026-12-07/ITEM_02_design.md#boundary-and-repairs)

**A design you can build.** Two terminals answer a later query about a vanished two-bit source. Among 529 sensor and store configurations, with routing chosen at use, an optimal public lottery caches the commonly requested bit locally in both branches. In one branch it also stores parity centrally and fetches only for the rarer query. With cap \(1/16\), the lottery achieves charge \(27/64\), loss and risk \(1/16\), and total \(31/64\) at unit stake. A separate path replay and an inequality over all raw encoders certify the cost; the information floor alone would not have picked those parts. [Instance, optimizer and certificate](theory/final-form-2026-12-07/ITEM_02_design.md#a-design-from-parts)

<a id="3-the-floor-class-by-class"></a>

### The bit floor and the technology’s price

**The task sets a lower bound in bits (BLIND-BITS; PROVED).** Bound the loss per run in [0,1]. Let D be the achieved mean, below the best blind mean D₀. Keep free signals, clocks, silence, allowed coordination and steering; replace only paid inputs with blind symbols that receivers can legally generate. The sum of conditional informations crossing those ports is ≥ kl₂(D‖D₀). A binary symmetric read can attain this bound; other tasks may require more. The blind infimum is not restricted by a cap the simulated policy might violate. [Lean](formal/lean/GTAO/Universal/BlindConverse.lean) checks the finite positive-path form in nats for finitely many reads, assuming a legal blind simulation Q, the stated path factorizations and interior means \(0<E_P\ell\le D_0\le E_Q\ell<1\); it does not optimize the blind policy. [Finite schedules allow standard Borel reads; infinite depth needs a limit theorem.](theory/universal-floor-2026-12-05/STEP_08_measurable_and_infinite_limits.md)

**The technology sets the lower cost (PRICE-DERIVED, COST-CURVE; PROVED under their hypotheses).** Let $C^*(b)$ be the infimum of expected charges for at least $b$ counted bits. Put $g(d)=\mathrm{kl}_2(d\|D_0)$ below blind loss and zero otherwise. At a loss limit $D$, the staked cost is at least $\inf_{0\le d\le D}[C^*(g(d))+wd]$. For additive metered reads, the reciprocal of the best bits per unit of currency gives a uniform lower price if that ratio is finite and positive; free reads can force zero. Legal, freely tagged mixtures with averaging convexify the frontier. The same two independent bits can cost one then two dollars to read, but one minute each. A constant price need not be sharp at every accuracy. The reversible one-bath reset costs $k_BT\ln 2$ per erased unbiased bit without side information, **not** per sensed bit; flux-weighted tracking heat is a different floor. [Bit prices and physical benchmarks](theory/universal-floor-2026-12-05/NOTE.md)

The cost curve must cover the designs being compared, at the same information boundary. Use a total-charge curve, or account for omitted charges with a valid lower bound. If a cheap read reports the wrong bit, it helps the cost curve but not the decision. For design, use jointly attainable charge, loss and risk; never add a lower bound to the charge already paid. [Derivation and counterexamples](theory/final-form-2026-12-07/ITEM_02_design.md#bits-and-the-technologys-cost-curve) · [Finite proof scope in Lean](formal/lean/GTAO/FinalForm/Design.lean)

<a id="structure"></a><a id="4-the-worked-class-and-what-its-minimum-buys"></a><a id="4-the-structure-theorem-split-pool-or-build-a-hierarchy"></a><a id="the-chain-co-adaptation-swarms-oversight-and-nesting"></a>

## 3. What to remember, share or do

<a id="design-rule-ledger"></a>

U compares complete alternatives, not successive bits. Each shortcut below needs the stated structure of the task or the parts. In the [OU and telegraph examples](theory/unified-2026-12-05/COMPANION.md#worked-minima) the memory does not move the signal. No such restriction applies to U.

**When memory pays — PROVED (in-model).** Compare against all feasible no-store policies, including stateless lookups. If the same no-store policy is best across the stakes considered and alternatives have nonnegative extra charge, memory strictly pays iff the stake exceeds the infimum of added charge per positive unit of expected loss saved. On a jointly attainable convex frontier one-sided slopes give a marginal test. In general two reads can pay together when neither alone helps. [Proof and onset conditions](theory/final-form-2026-12-07/ITEM_01_unifier.md#memory)

**Sensing (PROVED-IN-CLASS).** Use the joint response of any finite number of sensors, including missed, noisy or delayed reports. For one terminal decision with unchanged feasibility, buy a read if its fee is less than the staked reduction in Bayes risk. Parity can need a pair; repeated noisy reads can meet a cap one read cannot. A report that arrives after the only decision saves nothing in this comparison. [Proof and examples](theory/final-form-2026-12-07/ITEM_01_unifier.md#sensing)

**Heat and tracking (KNOWN / PROVED-IN-CLASS).** Under local detailed balance on bipartite jumps, or the Einstein relation for additive-noise diffusions, the memory bath pays at least kT times its net learning rate in steady state or the stated long-run average. Stationary flux gives an exact infimum for full reads in the exogenous finite class. Disconnected or frozen worlds can hold useful information without ongoing heat. Steering changes the flux: a lower bound on total production is not a positive error-only bound on memory heat. [Hypotheses, attainability, prior work and counterexamples](theory/unified-2026-12-05/COMPANION.md#heat-and-tracking).

**Sensing (PROVED-IN-CLASS / OPEN).** The posterior program gives a fast-channel infimum, including steering. A positive fast sensor obeys a multiplier bound; the symmetric binary corridor is sharp. At finite speed the XOR benchmark has a strict premium, not an evaluated gap. A revealing erasure port prevents a universal strict inequality. [Programs, numerical examples and finite-speed limits](theory/unified-2026-12-05/COMPANION.md#heat-and-tracking).

**PROVED-IN-CLASS — pool.** A shared record pays when it supplies the decisions in time for less total cost, including links, than separate copies. In the shared-driver model this gives the pooling threshold. A discount can favor pooling even for independent tasks; a costly broadcast can rule it out for a shared one. A common reserve or parity task can defeat separation. [Pooling and its limits](theory/unified-2026-12-05/COMPANION.md#layers-shared-memory-and-boundaries)

**Time layers and shared stores (PROVED-IN-CLASS).** Add a tracking store to an ordered menu when the saved loss is worth its charge. Stopping at the first rejection is exact under diminishing loss decrements, not for complementary layers in general. A layer in time is not a level across members. In the holographic storage model, for independent identical Gaussian modes and a sum query, one shared statistic uses a fraction \(1/s\) of the local heat at the *same* nonblind error for \(s\) modes. Above the shared onset its optimized **total** is smaller; heat at the two different optima need not have that order. Individual queries can reverse the comparison. [Layers, hierarchy and holographic stores](theory/final-form-2026-12-07/ITEM_01_unifier.md#layers)

**PROVED-IN-CLASS — split.** On a finite schedule, assume finite record alphabets, nonempty finite local action menus and timely local updates. Even given the full legal history and all actions, the distribution of each next record depends only on its local record and action. If costs add across these local records and actions, menus are separate and constraints do not couple the blocks, local decisions attain the central optimum. Next records may be correlated. With approximate predictions the excess is at most twice the accumulated cost and continuation errors under the uniform bounds; a joint ruin cap needs slack. [Local proof and error bound](theory/open-items-2026-12-05/NOTE.md#g1-local-records-versus-a-controller-with-all-legal-histories)

**PROVED-IN-CLASS — hierarchy.** For an exact task on a finite one-way tree with full input support, two subtree inputs can share a message iff every exterior completion gives the same answer. These coarsest messages compose. For a choice of binary trees, a recursion over splits selects a least-cost tree when join and edge charges are separable, edge prices do not decrease with width, and no other topology-dependent cost, delay or feasibility constraint intervenes. For two specified parities of four bits, pairing the inputs of each parity takes six edge bits; crossing the pairs takes eight. [Construction and tariffs](theory/open-items-2026-12-05/NOTE.md#g2-nested-records-an-exact-cut-by-cut-construction)

**Boundaries, nesting and swarms.** A screening boundary preserves the target posterior for exterior decisions, not arbitrary interior losses; it need not be the cheapest place to store the record. A cut query can price area where a per-site requirement prices volume. Neither implies a universal fractal architecture (PROVED-IN-CLASS). In a nested team the parent uses its child’s minimized cost at the interface the parent supplies. In the [swarm rule](theory/swarm/SWARM_RULE.md), a part stays if staying pays on *its own* account. A cheaper team design need not form when a member can keep the benefit without paying its share (SYNTHESIS). [Storage and cuts](theory/unified-2026-12-05/COMPANION.md#layers-shared-memory-and-boundaries) · [Nesting](theory/nesting-2026-11-28/NESTING.md)

<a id="acting-on-the-drift"></a>

**T47 — scoring an intervention (DECIDED).** Adopt only the convention: score losses, future reserves and charges under the dynamics the intervention induces; price each physical channel once. A separately metered effort coordinate requires the representation assumptions. Under A7′, setting the additive drift coupling to zero recovers the uncontrolled generator and exogenous ledger *before* optimization (PROVED-IN-CLASS). Drift does not derive the sum or its prices. The cubic ordering is a grid observation and remains a CONJECTURE beyond the linear class. The frozen equation is unchanged. `theory/ACTING_DERIVATION_2026-11-22.md:21–49, 159–177`; `theory/FEEDBACK_FLOOR_2026-11-23.md:13–35`; `theory/open-items-2026-12-05/NOTE.md:147`

**Probing before commitment (PROVED-IN-CLASS).** Compare deploying now with probing and then choosing a design for the report actually seen. For a timely, noninvasive probe that leaves the same options and risk feasibility, its break-even fee is the best expected downstream cost before the report minus the expected best cost after it. A novel signal that changes no decision can be worthless; a probe that changes the world, deadline or reserve needs a whole-plan comparison. [H3, including the worst-regret alternative](theory/final-form-2026-12-07/ITEM_01_unifier.md#probing)

**When the task itself is survival (PROVED-IN-CLASS).** In a finite live-history tree with recall, score one for ever reaching ruin by the deadline, zero otherwise; use constant charge and unit stake for this survival-only ranking. For each action add immediate failure probability to the sum of optimal later risks weighted by the probabilities of *surviving and reaching* each report. Minimize backwards. This supplies a loss for the choice now under optimal continuation; summing those risks again along the path counts failure twice. A currency design with a ruin cap uses that same event as a constraint, not as its only objective. [H4 and the least achievable risk](theory/final-form-2026-12-07/ITEM_01_unifier.md#survival-loss)

<a id="dynamic-worlds"></a>

## 4. Dynamic worlds, learning and repair

**Changing regimes (PROVED-IN-CLASS).** Put regime, world, representation, reserve and ever-ruin flag on the path. Sum over hidden regimes; a part cannot condition its response on one it has not observed. D still applies to a finite deadline with specified controlled transitions. Over an unlimited life the scoring choices matter:

- **Discounted spend, undiscounted ruin.** With bounded stage costs, discount strictly between zero and one, compact implementable policies, continuous finite-prefix probabilities and ruin detectable in finite time, the discounted tail is uniformly small and the risk-feasible slice is closed. A nonempty slice attains its minimum. Passing a truncated cap does not certify a safe continuation.
- **Long-run average.** For a finite menu of finite irreducible homogeneous operating chains with bounded costs, average each controller’s rate using its invariant distribution. Compute the probability of *ever hitting* ruin separately from the specified start. Occupancy is not hitting risk. A general changing world need not even have a limiting average.

**Drift and ruin (T11).** A negative mean reserve increment does **not** imply almost-sure ruin. Draw a permanent regime by a fair coin. In one regime every increment is positive, in the other every increment is sufficiently negative to exhaust any finite reserve. The mean is negative in the worked mixture, yet only half the paths ever fail. For stationary integrable increments before absorption, eventual ruin has probability at least the mass of invariant components with negative conditional mean drift (PROVED-IN-CLASS); a component with positive drift can still fail early. The earlier entropy and distortion bounds retain their own exogeneity and loss assumptions. [PD8 counterexample and replacement](theory/final-form-2026-12-07/ITEM_03_dynamic.md#t11-what-carries-over-and-what-fails) · [Formal reserve arithmetic](formal/lean/GTAO/FinalForm/Drift.lean)

**What a miss changes (PROVED-IN-CLASS).** Compare leaving the design alone, diagnosing the fault, and repairing it. With a calibrated posterior and log loss, the improvement in the best forecast from a diagnostic is its conditional information about the next truth. Two worlds can instead give exactly the same miss and opposite next truths: the miss by itself specifies no update. In a finite fault model, keep attainable risk–cost pairs and paste continuations only at reports the controller can distinguish. Enforce the cap at the root, not anew after every report. [Learning and repair](theory/final-form-2026-12-07/ITEM_01_unifier.md#learning-repair)

**Editing and forgetting (PROVED-IN-CLASS).** Three different assumptions give three design answers. Between resets, squared collateral errors add in expectation for additive increments that are centered and pairwise uncorrelated conditional on current state and action. Reversible or aligned edits can violate that sum. For a binary representation with directed edit fees, two switch thresholds enclose a region where it pays to keep the old code; more general fees need not give a single band. If only age is observed, resets are identical and age loss increases to a finite ceiling, compare mean cost per refresh cycle with the cost of never refreshing. A sufficiently expensive read may never pay. None of these calculations scores the locked forgetting prediction. [Assumptions, proofs and remaining inputs](theory/final-form-2026-12-07/ITEM_03_dynamic.md#learning-redesign-and-forgetting)

**Steering is not settling.** An intensity lever changes the transition probabilities themselves. In the stable two-bath example, slowing the world changes both noise and relaxation; it pays when the savings in heat and staked loss exceed the separately metered knob charge (CL11-MOBILITY, PROVED-IN-CLASS). A different device can have the same transitions and a different charge. Nor does an optimum guarantee convergence: from disagreement, two agents that both want agreement alternate forever if each copies the other’s previous bit simultaneously. Changing only the clock to single-site updates yields agreement in one step. [Steering and the settling counterexample](theory/final-form-2026-12-07/ITEM_03_dynamic.md#steering-and-settling)

<a id="terms-and-cap"></a>

## 5. The five terms and the cap

**Theorem E — typed accounting. PROVED (in-model).** Take an actual debit or credit on a path. Assign it once to keep, obtain, share or act, or divide it among those headings with weights summing to one. Regrouping recovers precisely the actual charge on that path. Take expectations under the same plan and add the staked decision loss: four resource headings and one scored outcome. A shared acquisition is one charge; delivery is another only if it actually costs something. The chance of ruin stays outside the sum. Countably many postings require nonnegative sums or integrable absolute variation. [What decomposes](theory/final-form-2026-12-07/ITEM_04_terms_cap.md#what-decomposes)

This does not identify a natural partition or fixed prices. One activation fee can buy either reading or sending, or both for the same fee. Separate read and send prices cannot reproduce that tariff. Conversely, if hardware *always* reads and sends together, many price pairs fit the same observations. On a full grid of independently varied named counts, separate charges exist exactly when every mixed unit difference vanishes; constant unit prices also require constant increments along each axis. [Theorem R1](theory/REPRESENTATION.md) derives a priced sum on *given* independent, concatenating coordinates under its representation axioms. The frozen exogenous display has two holding terms and no separate actuation term. It is not a term-by-term derivation of E or of the physical frontier.

**Theorem Pε — the cap and its price (PROVED-IN-CLASS).** A requirement of survival probability at least \(s\) is the cap \(r\le1-s\). H4 can give the smallest attainable risk; it does not supply \(s\). On a finite menu with free common lotteries averaging cost and risk before the draw, any feasible single cap, including the minimum reachable risk, has a finite supporting price:

$$V_\epsilon=\max_{\lambda\ge0}\min_i\{J_i+\lambda(r_i-\epsilon)\}.$$

At that price an optimal lottery must still meet the cap, mix only minimizing rows, and satisfy \(\lambda(r-\epsilon)=0\). A penalized row can tie and be unsafe. A violation-only penalty with coefficient strictly above the supporting price enforces the constrained minimum. A pure menu can have a duality gap and even a compact curved frontier can lack a finite endpoint price. This is a price per unit *probability of ruin*, not a price per bit, or a way of choosing the cap. [Proof and counterexamples](theory/final-form-2026-12-07/ITEM_04_terms_cap.md#what-survival-supplies-and-cappenalty-duality) · [Formal regrouping and support inequalities](formal/lean/GTAO/FinalForm/TermsCap.lean)

<a id="generality"></a>

## 6. Which assumptions travel to another build?

**Fully general as descriptions:** specify who can see what and when, which mechanisms can be connected, and which actions or shared coins are actually available. These parameters need not be the same in two organizations. Comparing complete alternatives with the same score and cap, restricting a menu, regrouping a supplied ledger, and taking the complement of a defined failure event exclude no build by their algebra.

**General bound within an experiment:** like Carnot’s bound for an engine under specified conditions, the bit inequality applies to **every** eligible design, efficient or wasteful, without inspecting its architecture or assuming selection. It needs a classical causal experiment, bounded loss, a deadline or justified limit, and a blind replacement the receiver can implement. It does not impose a common operating price, positive heat per sensed bit, or equality at the best design.

**Restrictions that change the answer:** U needs a specified response to each intervention, comparable scalar costs and losses, a stake and an acceptable risk. D’s exact finite algorithm also needs effective parts, inputs and comparisons; convex mixing needs actual coordination. Closed formulas for splitting, layering, heat or repair add particular access, dynamics or prices. A bit tariff cannot tell whether the affordable bit reports the variable the decision needs. An unattainable or inaccessible design is not a prediction about a population. [Condensed scope table](theory/final-form-2026-12-07/NOTE.md) · [Assumption-by-assumption audit](theory/final-form-2026-12-07/ITEM_05_generality.md#hypothesis-audit)

<a id="6-the-hypothesis-and-how-a-miss-is-read"></a>

## 7. Selection: what would count as a miss?

**Proposed sharpening (CONJECTURE).** In a qualified class, strongly selected systems operate within a preregistered excess-cost band of the best risk-feasible design they could implement, for their measured task, timescale and independently metered currency. This is a hypothesis about which design is reached, not a consequence of U, D or the information floor. [Selection axioms](theory/SELECTION_AXIOMS.md)

A class qualifies only with a preregistered cost-to-fitness map, population proxy, a band selection can resolve that excludes a named rival, and at least ten redesign times in the same world. Cities, nation-states, global economies and the biosphere wait for a proxy. `THEORY.md:43–57`

**Testing the sharpening (CONJECTURE).** Lock the legal designs, task, intervention kernels, deadline, ruin cap, rival, redesign time, coverage and currency before observing the design. Meter reads (including failures), setup, sharing and repair on independent loads. Do not fit prices to the target. `THEORY.md:43–57`; `theory/SELECTION_AXIOMS.md:21–33`; `theory/REVEALED_PRICES_2026-11-21.md:21–29, 49–51`

Use the band on the attainable optimum. A reachable comparator cheaper by more than the band after meter error certifies a miss; being above a loose floor does not. Being inside the band is not enough for support: the prediction must also beat a named rival. For n qualifying independent systems use preregistered coverage c, minimum sample size and level α: reject when the upper Bin(n,1−c) tail for the miss count falls below α. Refutations in two substrate classes at different scales refute the cross-scale bet. **OPEN** empirically. `THEORY.md:48–57`

A qualifying design outside the band is a miss. An omitted cost or an unexplained nonresponse under the locked adjustment rule is a miss too (CT41). Without recorded qualification there is no test. The published-record test DIR1 was INCONCLUSIVE (29/42; `records/tests/DIR1/`).

<a id="5-the-evolutionary-route"></a>

### Why a population might approach a design

Faithful copying without mutation or frequency dependence ranks present types by mean log offspring in a common stationary ergodic environment with positive, integrable-log multiplication factors. It takes an independently justified decreasing cost-to-fitness map to rank them by smaller judgment cost. Even a correct ranking cannot introduce an absent, unreachable type. On a full count grid, fixed nonnegative growth prices require constant nonpositive unit effects on mean log offspring across loads, responses and regimes. [Abundance, accessibility and identification](theory/one-objective-2026-12-05/NOTE.md)

**What fixed-fitness copying ranks (KNOWN).** In the static haploid Moran weak-mutation limit on a finite connected graph with symmetric edge mutation rates, log fitness = constant − αJ (α>0) gives stationary weights proportional to exp(−βJ), β=α(N−1) for population size N. The continuous nondegenerate quadratic-well limit gives leading mean excess d/(2β), not a finite-strength guarantee. Shared noise can change the ranking. [Selection bridge](theory/SELECTION_AXIOMS.md)

The four conditions can fail separately. The [selection evidence and derivation](theory/unified-2026-12-05/COMPANION.md#selection-and-simulation-evidence) distinguish properties of a fixed-fitness copying process from observations of an actual system.

1. **Strong selection.** T27 passed its high-strength prediction, missed its low-strength one, and failed overall (SIMULATION).
2. **A reachable minimum.** Clean worlds converged; creation valleys and a no-sharing rival trapped selection in EVO1 (SIMULATION).
3. **Relevant charges.** The store-noise arms were INCONCLUSIVE.
4. **A coupling that settles.** A strongly monotone game can settle without reversibility. A shared cost is not by itself a joint potential; opposition and delay can destabilize. **PROVED-IN-CLASS / counterexamples.** Neither a finite observation horizon nor survival alone guarantees that selection approaches the minimum.

No field result qualifies: <!-- gen:field -->NOT A TEST (30 rows: 10 passed on proxy, 20 failed on proxy) or INCONCLUSIVE (7 rows)<!-- /gen:field -->. **OPEN empirically.** The test requires a qualified system, not another simulation.

### Origin of life: when can selection favor a model?

**HYPOTHESIS (N28; OPEN).** Inheritance, a world-dependent payoff, change slow enough to track but too fast to freeze into the inherited design, and an affordable improvement over acting blind are proposed necessary conditions for a *selected predictive model*. This is not a mechanism of abiogenesis; self-maintenance and integral feedback need not wait for heredity. `measurement/CLAIM_MAP_v2.md:470`; `records/theory-history/BOOKENDS.md:157–171, 363–366`

A non-hereditary, non-learning system consistently closer to a prespecified optimum than matched unselected controls would challenge the heredity clause. Separately, a primitive tracker that would pay under the specified Kelly growth map but cannot exist because of its erasure-energy cost would miss N28’s “never binds” conjecture. A modern energy budget does not establish that transition. `archive/physics-tabled/SCALE_ENDS.md:124–143`

<a id="where-this-is-going"></a><a id="records-and-physics"></a>

## 8. Records and physics: optional frontier

**Quantum records (PROVED-IN-CLASS / OPEN).** Encode a finite classical label once in a finite-dimensional quantum state, with no other informative input. For loss in [0,1] per run and achieved mean D below the best blind mean D₀, kl₂(D‖D₀) ≤ classical transcript information ≤ initial Holevo information. On one qubit encoding two signs on orthogonal axes, a partial early read of normalized contrast v and a later read of the same record attain the greatest late contrast: √(1−v²) times the untouched contrast. On the specified fixed-rate meter with fixed duration per run, the shortest adequate pulse minimizes the charge. This prices a schedule, not a basis or physical reset. RC3 is unchanged; calibrated competing instruments on a real device remain open. `theory/unified-2026-12-05/NOTE.md:83–95`; `measurement/CLAIM_MAP_v2.md:939`; `theory/pointer-basis-stakes-2026-11-24/MEMO.md:54–68`; `theory/open-items-2026-12-05/NOTE.md:118`.

In the [six-observer ring](theory/oph-bridge-2026-12-05/NOTE.md#what-least-cost-does-and-does-not-identify), every remote value is worth acquiring, yet different suppliers tie. Knowing the value of every record need not identify **who supplied it**. The OPTIONAL [previous-version vs current-version journal comparison](theory/oph-journal-order-2026-12-05/PREREG.md) tests a link to Mueller’s model, not the core. Within each priority it would score cost and direct supplier credits at the first offered comparison slot, not final agreement. A cheaper rival challenges minimality; a tie with inequivalent credits challenges uniqueness. Neither identifies spacetime. The draft is unrun and off the design path; other [tabled physics](archive/physics-tabled/) stays archived.

<a id="7-what-remains"></a>

## 9. What remains

- **OPEN — inputs for a particular organization.** Identify its intervention responses, legal information and timing, reachable hardware, actual meter, task ordering, stake, horizon and acceptable risk. More observations of survival alone cannot select an interior tolerance or split a joint fee. [What can be concluded without measurement](theory/final-form-2026-12-07/ITEM_05_generality.md#what-can-a-person-conclude-without-a-measurement)
- **OPEN — sharper bounds and dynamic design.** Finite-speed sensor optima beyond the named cases, sharp causal distortion for general drifting or controlled sources, and the cost of leaking or actively steered hardware need additional structure. The variance and age results do not identify a learning system’s interference, edit and cue processes. [Dynamic cases and remaining questions](theory/final-form-2026-12-07/ITEM_03_dynamic.md)
- **OPEN — settling and repeated nesting.** Exact folding needs the same joint kernel for actions, reports, time, charges and ruin and must preserve feasible deviations. Approximate folds need a uniform interface error and cap slack. Which families admit repeated folds, settle in time and align private incentives with the team optimum is not decided by a cheap team design. A universal dimension rule already fails in the Sierpiński examples. [Nesting and its limits](theory/nesting-2026-11-28/NESTING.md) · [Fractal counterexample](theory/FRACTAL_WORLD_2026-11-22.md)
- **OPEN — closed-loop gains from disorder and selection.** A convex payoff can benefit from a spread before imposing the cap; the optimized closed loop need not. The prospective test for T50 and the qualified selection comparison answer different questions. [Loop conjecture](theory/ANTIFRAGILITY_CONJECTURE_2026-11-23.md) · [Math priorities and parked field work](README.md#ranked-gaps)

**Two open misses have separate next tests.**

- **OPEN MISS — the integer 5% radius.** The old ratio was 1 (2 and 2, also on the longer 61-site path); the separate smooth ratio 2.067863694520 was inside its band. The prospective 121-site protocol at times 1 and 4 scores the integer pair (2,3) separately from the smooth crossing ratio. Neither test has been run under this draft. `theory/BOUNDARY_SUFFICIENCY_2026-11-22.md:21, 133–137`; [Boundary draft](theory/boundary-radius-next-2026-12-05/PREREG.md); `theory/open-items-2026-12-05/NOTE.md:155`.
- **OPEN MISS — J*(8) against 5.** At θ=8 the grid value 4.998066177768 missed 5, the cost at a fixed fraction, not the diagnostic floor 4.966383544211. The crossing near θ=7.5267 and the old miss stand. The θ=16 candidate costs [were inspected before lock](theory/open-items-2026-12-05/reviews/XREVIEW.md) and are exploratory. The [seeded selector](theory/acting-floor-next-2026-12-05/PREREG.md) has not run; its median is unscored. The separate historical [P7 grid score](theory/acting_loop_checks/results.out) did not repair the miss. `theory/ACTING_LOOP_2026-11-22.md:95`; `theory/ACTING_MEMORY_2026-11-22.md:104–110, 136`; `theory/open-items-2026-12-05/NOTE.md:157`.

## Status words

**EXAMPLE** means a worked form in a named class. **PROVED** means proved inside the stated model. **KNOWN** means published and credited. **OPEN** means not derived or not measured. An **open miss** is a miss with a diagnosis and a next test, and no update yet. The scope words (GENERAL, WORKED-CLASS-ONLY, SYNTHESIS, CONJECTURE) are not defined here: they are defined once, in the scope header of the headline ledger (`measurement/CLAIM_MAP_v2.md`), and each result's scope is its row there.

Claim statuses: [`measurement/CLAIM_MAP_v2.md`](measurement/CLAIM_MAP_v2.md) (headline ledger).
