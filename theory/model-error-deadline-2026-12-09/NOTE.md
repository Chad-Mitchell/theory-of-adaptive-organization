# Wrong numbers, no coordinator, private coins: what the design calculation can still promise

**The plain takeaway.** Three things the design calculation (CORE.md:11, CORE.md:27-31) left to separate tools now
have honest, implemented answers. They refine and implement earlier results rather than start from nothing: the shifted-cap
bracket under slack is INTERFACE-SLACK (`theory/unified-2026-12-05/NOTE.md:71-75`), exact deadline
evaluation of a stated update rule is stated at `theory/strategic-2026-12-07/ITEM_01_transfer.md:102`, and the
two-world non-identification example is `theory/strategic-2026-12-07/code/l_witness.py`; what is new here is the
tools, the clipped and TV forms, the witness, the long-run and equilibrium envelopes, and the private-coin bracket.

1. *If the costs and risks you fed in are off by a known amount*, the best achievable result is pinned
   between two computed numbers, and a plan is returned that keeps the promise in every world consistent
   with the error. When several candidate worlds fit what you know and need different plans, the tool
   says so and shows how much any single choice must give up in one of them, instead of guessing.
2. *If nobody coordinates and each agent just keeps adjusting*, there is no single answer for every way of
   adjusting (known results below). For one stated adjusting rule, clock and starting point, the tool gives
   the exact outcome **by a deadline**, and the long-run time shares. The clock (who moves when) can change
   the outcome even when the game does not change.
3. *If parts can only flip their own coins*, the best value can be an irrational number. The tool gives a
   guaranteed floor and ceiling, plus a coin setting that achieves the ceiling; on every tested case they
   close to the requested width.

Each claim below is labeled PROVED (here, in code and where stated in Lean), KNOWN (cited), or OPEN.

## 1. Measurement error: noise you can bound vs questions you cannot settle

Setup: one task with a scalar cap; the true problem has charge c, loss l, ruin r per outcome; you computed
with estimates. Suppose every legal plan's estimated score J-hat and ruin r-hat are within dJ and dr of the
true ones (uniformly over plans; this is the hypothesis, and it is needed).

**PROVED (Lean `GTAO.FinalForm.model_error_lower`, `model_error_upper`, `model_error_mixture`;
tools/model_error.py `cap_shift`).** V-hat(eps + dr) - dJ <= V(eps) <= V-hat(eps - dr) + dJ. The upper
side is witnessed: an optimal plan of the tightened estimated problem, completed at every decision (also
where the model puts no mass), meets the true cap in every world within the error, and its true score is
at most the right side (it may be lower). If the loosened problem is infeasible, true infeasibility is
certified. If only the tightened one is, the tool reports "lower bound only; true feasibility unknown".
With a cap of 1 every plan is truly safe and the ceiling uses the unconstrained problem.

**PROVED (`clipped`; rectangular errors).** If instead each pure row's cost and risk may move
independently within its own interval, clipping each row's risk interval to [0,1] before mixing rows gives
a bracket that is never looser and is strictly sharper on the tested example ([1/3, 2/3] against
[1/4, 3/4]); both ends are attained by some table of rows within the intervals. When the errors come from
one shared perturbed world they need not be attained. No witness is returned.

**PROVED (`tv_radii`; Lean `tv_expectation` for the last step).** If the true and modeled trees share the outcome space and every leaf's ruin flag is unchanged (a flag that changes is a separate error, bounded separately), and at every chance node the true
next-step distribution is within total variation eta of the model, and at most k chance nodes lie on a
path, the standard product coupling puts every plan's path distributions within rho = 1 - (1 - eta)^k, so
dr = rho and dJ = b_C + w b_l + B rho for charge and loss errors b_C, b_l and score span B. Lean proves the
step from path distance to expectations; the coupling bound is standard and tested, not formalized here.

**Can't tell (PROVED; `cant_tell`).** Given a finite set of candidate worlds on the same plan menu, the tool
returns the least worst-case excess over each world's own best that one design (or public lottery) can
guarantee while staying safe in every world. Zero means a common safe optimum exists (the worlds may still
differ in cost; zero does not mean they have been told apart). A positive number is the price of not
knowing which world you are in: if no available trial separates the worlds (a premise the caller supplies,
not something the tool checks), more such trials cannot remove it. On the repo's two-world example
(theory/strategic-2026-12-07/code/l_witness.py) a baseline is safe in both worlds, but no plan is optimal
in both; the least excess is 1/2. A world with no safe plan of its own is reported separately.

Covered by the hypothesis, not a gap: outcomes the model omits, as long as the plan menu is the same and
the stated errors cover every plan. OPEN for this tool: errors that are not uniform over plans, a wrong plan
menu (missing decisions or actions), and estimating the error sizes themselves.

## 2. No coordinator: what happens by the deadline, from where agents start

**KNOWN, with its scope.** In Hart & Mas-Colell's (2003) deterministic continuous-time model, no uncoupled
adjusting dynamic (each player's motion depends on its own payoffs only) meets their Nash-convergence
requirements in every game of their domain (stated with its scope at
theory/strategic-2026-12-07/ITEM_01_transfer.md:99). It is not a theorem about every stochastic or
history-dependent rule. So "do uncoordinated agents settle well?" has no answer until the rule is stated.

**PROVED (tools/deadline.py, exact rational arithmetic).** For a finite game and a stated rule (one agent
at a time best reply, everyone at once best reply, or one at a time any improvement), from a stated start:
- the exact distribution of play in every round up to a deadline H, the expected total team score (all
  rounds, and rounds before ruin), and the chance of no ruin by H, where ruin strikes each round with the
  played profile's probability, independently of earlier rounds and of the next move given the profile
  played (a hazard model with ruin and the update rule conditionally independent given the profile; a ruin
  event shared across rounds, or one that also selects the next state, is a different model);
- the closed classes, the chance of ending in each, and inside each the long-run share of rounds spent in
  each profile (Norris 1997: Thm 1.10.2 for the time share, ch. 1 for the classes and absorption). These are time shares; in a periodic class the round-by-round
  distribution need not converge (from a start that is already the class's stationary distribution it
  does; aperiodicity gives convergence from every start in the class);
- whether strict improvement cycles exist (none iff every improvement path ends: Monderer & Shapley 1996);
- for agents with no regret, the least and greatest expected team score over correlated equilibria (no
  internal regret) and over coarse correlated equilibria (no external regret), each one LP. Every limit
  point of the empirical play lies in that set (Hart & Mas-Colell 2000; Hannan 1957), so every limit point
  of the average team score lies in the range; the average need not converge.

Checked cases (tools/test_deadline.py): the same agreement game ends at once when agents move one at a
time and alternates forever between 01 and 10 when they move together (time shares 1/2, 1/2, no limit); a
start at a worse strict Nash point (cost 2 when 1 is available) never leaves; matching pennies cycles with
uniform time shares; a 3x2 game where the no-regret range is [0, 1/2] under correlated equilibria and
[0, 2/3] under coarse ones.

**Correction (SETTLE_MISMATCH.md section 6 and its summary lines).** That note said the finite-strength
masses on its two-basin landscape "do not depend" on the clocks. They do: at Metropolis strength
10 log(101/100) every rate is a power of 100/101, and the exact stationary distributions for clocks (1,1)
and (1,100) differ by total variation 0.066888 (rounded; each rate is the clock times a power of 100/101) (Astra run; recomputed in exact rationals in
tools/test_deadline.py). At the strengths it checked (5 to 40) the difference is below 1e-15 at the reported precision (not exactly zero: at strength 5 the tree enumeration gives about 3e-22). Which basin
wins in the strong-selection limit does not depend on the clocks; that is unchanged.

**OPEN, labeled.** CORE.md:79-81 ("where they settle, they settle near a Nash point") needs a named
adjusting rule and the object it settles to. This PR does not edit CORE.md; pointers follow once the strategic-design, derivation-map and governance PRs have merged.

**Open at an equal-stakes merge (M3).** With two unit stakes, public reads and no coupling fee, the exit has
several equilibria (equal sharing costs each 3/4, 1.5 in total, against sqrt 2 merged), so whether a member
leaves depends on which is played; this equilibrium-selection question is OPEN
(`theory/swarm-2026-11-27/MERGE.md:31-35`; `MERGE-TIE-1` in `process/FAILURES.md`).

## 3. Private coins (CORE.md:29)

**PROVED (tools/private_coins.py, tests).** With fresh independent coins at each decision and no
information set met twice on a path: public lottery <= private coins <= no randomness, and when the cap
does not bind (or is zero) private equals no randomness. With one binding cap the private value can be
irrational and strictly between: two parts that must both act, safety pq >= s, cost p + q, give
2 sqrt(s), attained at p = q = sqrt(s) for s in [0,1] (Lean `two_part_floor`, `two_part_attained`); the
two-switch example gives deterministic 1, private sqrt(2) - 1/2, public 1/2 (Astra run; re-derived and
bracketed here, checked by exact squaring). When one rule is used twice on a path, fresh coins can beat
every public lottery (1/2 against 1), so the first inequality fails; private <= no randomness still holds.
When the team, treated as one designer, has perfect recall (each decision remembers all earlier decisions
on its path, whoever made them; the condition `sequence_form_value` checks), private equals public (Kuhn
1953) and the sequence-form LP is exact. Each part remembering only its own moves is not enough: in the
two-part example each part acts once, yet private sqrt(2) exceeds public 1 at s = 1/2.

**KNOWN (complexity).** Exact answers exist by real quantifier elimination (Tarski). With repeated visits
to one information set allowed, even one designer with no cap is existential-theory-of-reals complete
(Gimbert, Paul & Srivathsan 2020, Thm 2.3). Two independent parties against an adversarially chosen task
(the worst-case task objective, not tasks averaged under a known prior) are as well (Hansen 2019, Thm 1).
For a fixed number of coin coordinates the decision problem is polynomial (Basu, Pollack & Roy, ch. 13, Thm 13.15); that is a
decision-method result, not a running-time promise for this tool.

**Method.** Exact branch and bound. On each box of coin settings, the cheapest single-cap lottery over the
rows obtained by choosing a corner separately at each visit is a valid floor (it relaxes the shared rule,
so with a repeated label it can lie below the public value). Any feasible coin setting is a ceiling.
Boxes are taken alternately by least floor and oldest first, so the sampled settings become dense; this
fixes a case found in review where pure least-floor search never found a feasible setting near a thin
feasible wedge. The ceiling then converges whenever the optimum is a limit of strictly feasible settings;
when the only feasible setting is a single irrational point it may not, and the tool reports the open
gap. Infeasibility is reported as such.

## Provenance

Ace's code (robust bracket checks, Lean proofs, branch and bound) was written before reading Astra's
answer; Astra's run supplied clipping, the TV product coupling, the regret-envelope example, the
two-switch value and the clock correction, and Astra's review of this PR found the ceiling,
contract-boundary and wording errors corrected above. Everything adopted is re-checked in this PR's tests.
