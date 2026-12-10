# Wrong numbers, no coordinator, private coins: what the design calculation can still promise

**The plain takeaway.** Three things the design calculation (CORE.md:11, CORE.md:27-31) did not cover now
have honest answers.

1. *If the costs and risks you fed in are off by a known amount*, the best achievable result is pinned
   between two computed numbers, and a plan is returned that keeps the promise in every world consistent
   with the error. When the numbers cannot rule a question either way, the tool says "can't tell" and shows
   how much any single choice can regret it, instead of guessing.
2. *If nobody coordinates and each agent just keeps adjusting*, there is no single answer for every way of
   adjusting (known results below). For any one concrete adjusting rule and starting point the tool gives
   the exact outcome **by a deadline** and in the long run. The clock (who moves when) can change the
   outcome even when the game does not change.
3. *If parts can only flip their own coins*, the best value can be an irrational number. The tool gives a
   guaranteed floor and ceiling that close as far as you ask, plus a coin setting that achieves the ceiling.

Each claim below is labeled PROVED (here, in code and where stated in Lean), KNOWN (cited), or OPEN.

## 1. Measurement error: noise you can bound vs questions you cannot settle

Setup: the true problem has charge c, loss l, ruin r per outcome; you computed with estimates. Suppose every
legal plan's estimated score J-hat and ruin r-hat are within dJ and dr of the true ones
(uniformly over plans; this is the hypothesis, and it is needed).

**PROVED (Lean `GTAO.FinalForm.model_error_lower`, `model_error_upper`; tools/model_error.py `cap_shift`).**
V-hat(eps + dr) - dJ <= V(eps) <= V-hat(eps - dr) + dJ. The upper side is witnessed: an optimal plan of
the tightened estimated problem keeps the true cap in every world within the error, and its true score is
at most the right side. If the tightened problem is infeasible the tool reports "lower bound only; true
feasibility unknown" rather than a number. Clipping the shifted cap to [0,1] and using the two errors
separately (`clipped`) is never looser and is strictly sharper on the tested example ([1/3, 2/3] vs
[1/4, 3/4], both ends attained).

**PROVED (Lean `tv_expectation`, `model_error_mixture`; `tv_radii`).** Where the error comes from
step probabilities that may each be off by at most eta in total variation over at most k steps, outcome
distributions differ by at most rho = 1 - (1 - eta)^k, so dr = rho and dJ = b_C + w b_l + B rho for
charge and loss errors b_C, b_l and score range B.

**Can't tell (PROVED; `cant_tell`).** Given a finite set of worlds that all fit the data, the tool returns
the least worst-case regret any one design (or lottery) can guarantee across them. Zero means the question
is settled by the data; a positive number is the size of the disagreement. On the repo's own two-world
example (theory/strategic-2026-12-07/code/l_witness.py) the least excess is 1/2, so no design is right in both worlds.

Not covered: errors that are not uniform over plans, unknown structure (missing outcomes), and estimating
the error size itself. These are OPEN for this tool.

## 2. No coordinator: what happens by the deadline, from where agents start

**KNOWN.** No adjusting rule that uses only an agent's own payoffs converges to Nash play in every game
(Hart & Mas-Colell 2003). So "do
uncoordinated agents settle well?" has no universal answer.

**PROVED (tools/deadline.py, exact rational arithmetic).** For a finite game and a stated rule
(one agent at a time best reply, everyone at once best reply, or one at a time any improvement), the tool
computes: the exact distribution of play at every round up to a deadline T from a stated start, the
expected total team score and the chance of no ruin by T; the closed classes, their exact long-run
distributions and the chance of ending in each (Norris 1997, Thm 1.10.2); whether improvement cycles
exist (no cycle iff every improvement path ends: Monderer & Shapley 1996); and, for agents with no
regret, the exact best and worst expected team score over correlated equilibria (no swap regret) and over
coarse correlated equilibria (no external regret), each one LP (Hart & Mas-Colell 2000; Hannan 1957).

Checked cases (tools/test_deadline.py): the same agreement game ends at once when agents move one at a
time and alternates forever when they move together; a start at a worse strict Nash point (cost 2 when 1
is available) never leaves; matching pennies cycles with a uniform long run; a 3x2 game where the no-regret
range is [0, 1/2] under correlated equilibria and [0, 2/3] under coarse ones.

**Correction (SETTLE_MISMATCH.md section 6).** That note said the finite-strength masses on its two-basin
landscape "do not depend" on the clocks. They do: at Metropolis strength 10 log(101/100), clocks (1,1) vs
(1,100) differ by total variation 0.066888 (Astra run, recomputed exactly here). At the strengths it
checked (5 to 40) the difference is below 1e-15. The text now says so. Which basin wins in the
strong-selection limit is unchanged.

**OPEN, labeled.** CORE.md:79-81 ("where they settle, they settle near a Nash point") needs a named
adjusting rule and the object it settles to. This PR does not edit CORE.md (held).

## 3. Private coins (CORE.md:29)

**PROVED (tools/private_coins.py, tests).** With fresh independent coins per decision and no rule
repeating on a path: public lottery <= private coins <= no randomness, and with no binding cap private
equals no randomness. With one cap the private value can be irrational and strictly between: two parts
that must both act, safety pq >= s, cost p + q, give 2 sqrt(s) (Lean `two_part_floor`); the two-switch
example gives deterministic 1, private sqrt(2) - 1/2, public 1/2 (Astra run; re-derived and bracketed
here). When one rule is used twice on a path, fresh coins can beat every public lottery (1/2 vs 1), so the
ordering fails. With perfect recall private equals public (Kuhn 1953) and the sequence-form LP is exact.

**KNOWN (complexity).** Exact answers exist by real quantifier elimination (Tarski). With a rule used
twice, even one designer is existential-theory-of-reals complete (Gimbert, Paul & Srivathsan 2020); two
independent parties with a variable number of tasks are as well (Hansen 2019). A fixed number of coin
coordinates is polynomial (Basu, Pollack & Roy).

**Method.** Exact branch and bound: on each box of coin settings the lottery over corner rows is a valid
floor; any feasible coin setting is a ceiling. Brackets close on every tested case; when the only
feasible setting is a single irrational point the ceiling may not close, and the tool reports that.

## Provenance

Ace's code (robust bracket checks, Lean proofs, branch and bound) was written before reading Astra's
answer; Astra's run supplied clipping, the TV product coupling, the regret-envelope example, the
two-switch value and the clock correction. Everything adopted above is re-checked in this PR's tests.
