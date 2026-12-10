# Followers, self-interested parts and parts that can leave: one calculation (9 Dec 2026)

**The plain version.** Write the situation down once: who sees what, who acts when, what each outcome costs the organization, and what it costs each party on its own account. Then one program answers three questions that are usually asked separately. What is the best a team of instruction followers could do? What is the best that no self-interested party wants to break? What changes if a party can walk away? Only two things differ between the answers: which parties are checked for incentives, and what kind of shared randomness the designer can use (none, a draw everyone sees, a draw each party sees only its own part of, or each party's own private coin). The gap between the follower answer and the self-interested answer is the exact cost of incentives in that model. It is zero exactly when *some* best team plan is one nobody wants to break.

This is a calculation for a declared finite model. It does not say what real agents value, which equilibrium they reach, or how fast; those are inputs or separate questions (below).

## The calculation

Take the solver's tree (`tools/design_solver.py:5-18`) with a party named for every information set and each party's own charge and loss on every leaf. `tools/strategic_design.py` compiles it into the full table of plan profiles. A party's plan is a complete rule: an action at every one of its information sets, reached or not. Each profile carries the designer's \(J=c+wd\) and ruin probability \(r\) (the same path weighting as Theorem D, `CORE.md:27-29`) and every party's own cost \(K_i=c_i+w_id_i\). Then

$$V(\text{device},S)=\min_x E_x[J]\quad\text{s.t. the ruin cap on }x,\; x\text{ allowed by the device},\; \text{obedience for every party in }S,\; E_x[K_i]\le O_i\text{ for parties with an outside option}.$$

| device | what the designer can do | obedience for a self-interested party |
|---|---|---|
| deterministic | pick one profile | no gain from switching its whole plan (a pure Nash point for \(S\)) |
| public | draw a profile that everyone then sees | every profile drawn must itself be a pure Nash point for \(S\) |
| mediator | draw a profile and tell each party only its own plan | for each recommended plan and each alternative, the expected own-cost change given the recommendation is not negative: linear in \(x\) (Aumann 1974, 1987; `tools/obedient_lp.py:4-24`) |
| private coins | each party draws its own plan independently | each supported plan is a best reply to the others' draws (mixed Nash); not linear |

**Cases.** With \(S\) empty and the mediator or public device, this is the solver's public-lottery program over the same rows (`CORE.md:29`); with \(S\) empty and no draw, it is the deterministic scan. With every party self-interested and no cap, the mediator row is the best correlated equilibrium. Parties that may leave add the participation rows (the stay condition of the swarm rule, `theory/swarm/SWARM_RULE.md`, is one such row under its own assumptions).

**Ordering (PROVED; each is a set inclusion).** For any \(S\): \(V(\text{mediator},S)\le V(\text{public},S)\le V(\text{deterministic},S)\) and \(V(\text{mediator},S)\le V(\text{private},S)\le V(\text{deterministic},S)\) (an independent Nash point is a correlated equilibrium; a pure plan is a product draw). Checking more parties never lowers the value: \(V(d,S)\le V(d,S')\) for \(S\subseteq S'\).

**Why the team solver's winner must not be fed into the incentive check.** The team solver keeps only nondominated rows (`tools/design_solver.py:110-126`), which is right for the team and wrong for incentives: a self-interested party may switch to a row that is bad for the team. Smallest case: one party, two safe actions, team costs 0 and 1, its own costs 1 and 0. Followers reach 0; a self-interested party only 1 (`tools/test_strategic_design.py::test_one_seat_reversal`). The compiler therefore keeps every profile. The mediator program searches the whole optimal face, so "zero cost of incentives" is decided exactly, not by testing one witness.

**The deviation check needed complete rival rules (bug fixed).** A solver witness can omit a rival's rule at a set the plan never reaches, because it does not change the team's row. But a deviation reaches it. Stay/enter example: A stays or enters; after entry B blocks or allows; team costs 0, 1, 2; A's own costs 1, 2, 0. The solver returns only `A: stay`. The old `deviation_check` left B's missing entry free for A to choose and reported A's gain as 1; completing B's rule with "block" gives 0 and with "allow" gives 1. `deviation_check` now refuses a partial policy or an incomplete party map, and `deviation_range` returns the least and greatest gain over the omitted entries (here \([0,1]\) for A). The ranges are per party; they do not claim that the extremes for different parties occur together (`tools/design_solver.py`, `tools/test_strategic_design.py::test_partial_witness_refused_and_range`).

## A worked case: who volunteers, with private suggestions

\(n\) seats, a final simultaneous chance to do one job, no later rescue. A volunteer pays its own cost \(c_i\); everyone loses \(L_i\) if nobody volunteers; the ratio \(\theta_i=c_i/L_i\) is at least \(\rho>0\). The mediator suggests "nobody" with probability \(q\) and otherwise one seat chosen uniformly. A suggested volunteer obeys because it is pivotal (\(c_i<L_i\)). A seat told to wait obeys iff the chance that nobody was suggested, given that it was told to wait, is at most \(\theta_i\): \(nq/(n-1+q)\le\theta_i\), i.e.

$$q\le q^*=\frac{(n-1)\rho}{n-\rho}.$$

Conversely, summing the wait inequalities over seats in the world where every ratio equals \(\rho\) gives \(nq\le\rho(n-E[\#\text{volunteers}])\le\rho(n-1+q)\), so no private scheme does better (PROVED; derivation re-done by hand from the obedience inequalities). For a designer paying 1 per volunteer and nothing for a lapse, the best obedient value is \(1-q^*\): checked by the exact LP for \(n=2,3,4\) and \(\rho\in\{1/10,1/4,1/2,3/4\}\), and by vertex enumeration for \(n=2\) (`test_volunteer_mediator_closed_form`). Eight seats at \(\rho=1/48\): \(q^*=7/383\). A suggestion of "nobody" announced publicly fails: every seat would then volunteer. This is a mediated benchmark, not a prediction of what agents do.

## What it does not cover

- **Credibility off the path.** Obedience is checked on whole plans before play. A threat that is never tested is not required to be one the threatener would carry out: in stay/enter, "B blocks" deters A although B, once A has entered, prefers to allow (`test_noncredible_threat_is_allowed`). Subgame-perfect or sequential versions are not computed.
- **Richer mediation.** Suggestions revealed move by move (extensive-form correlated equilibrium), or reports of private types (communication equilibrium, Myerson 1982, Forges 1986), can do better; every normal-form correlated equilibrium outcome is an extensive-form one (von Stengel & Forges 2008), so the value here is an upper bound for them, not their value.
- **Exit timing.** Outside options here are ex ante (before any suggestion). Exit after a suggestion, or exit that changes others' responses, needs its own rows.
- **Coalitions, which equilibrium is reached, learning, and the cost of building the institution.** "Every equilibrium does this" is a different (max) question; the program gives the best obedient point.
- **Private coins** are bracketed only (lower: the mediator value; upper: the deterministic value). Closing the bracket is a polynomial program; it is handled separately.
- **Size.** The table has \(\prod_i|\text{plans}_i|\) rows: exact, not fast.

## Checks and provenance

`python3 -m pytest tools/test_strategic_design.py`: on 25 seeded random trees with two parties, the follower value equals the solver's lottery value and a pairwise brute force; the deterministic and public self-interested values equal brute force over complete policies with the repaired `deviation_check` (an independent route); the mediator value passes `obedient_lp.check` and equals vertex enumeration on small tables; the ordering holds. The design and the bug were reached independently by Ace (code written before reading the Astra run) and by an unframed Astra run (premium, xhigh, 9 Dec 2026, brief and answer kept outside the repository); both found the same calculation, the same partial-witness bug and fix, the same limits, and the same volunteer bound. Agreement of two reviewers is not a proof; the proofs and checks above are the evidence.
