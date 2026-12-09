# The repository's own build-and-review pipeline as a design problem

*Wednesday 9 December 2026 (America/New_York). First use of the finite design solver ([`tools/design_solver.py`](../../../tools/design_solver.py), Theorem D, `CORE.md:27`) on a real system: the pipeline every change to this repository goes through. Approved by Chad on 9 Dec 2026. This is design math applied to one system. It is not a test of the hypothesis (`CORE.md:7`; `README.md:19`), and nothing here scores it.*

**EXAMPLE — answer.** With the inputs below, the solver says the pipeline now used for content PRs (cheap review, then astra, full gate, post-merge check in the same turn) is the cheapest safe-enough design in the menu exactly when the stake is above about $21 per miss that reaches Chad, or when the cap on a false claim reaching main is between 17/144 and 11/48 per content PR. Below about $19 per miss, the cheap review alone is cheapest; in between, "cheap review, then astra only if the cheap review blocks" is cheapest. For any cap below 17/144 per content PR (for example Chad's 1 in 100), no design in the menu is feasible: 17/144 is the least achievable risk, and it is the current design's. Meeting 1/100 with these two reviewers needs a per-claim catch rate near 9/10 for each, or a stage the menu does not have. For one-row miss-log PRs and tooling PRs, no review is optimal, as now; when wall time has any price, a light gate plus the full post-merge check beats the full pre-merge gate. Each of these answers is exact for the stated inputs (NUMERICALLY CHECKED: the solver's rows equal a brute-force evaluation of all 24 designs per PR type). The detection rates and the false-claim rate behind them rest on a few events, so section 4 sweeps every estimated input.

## 1. The system and the menu

One run is one pull request. A model or Ace drafts it; then come the reviews, the gate, the merge, a post-merge check, and miss logging (`process/PROCESS.md`; `tools/premerge.sh`; `tools/gate.py`; `tools/miss.py`). The drafter knows the PR's type before choosing the pipeline:

| type | what it is | share of PRs #351-#366 (measured) |
|---|---|---|
| L | one appended `process/FAILURES.md` row | 4/16 (#358, #361, #364, #366) |
| T | tooling or test code only | 1/16 (#365) |
| C | theory, front-page or ledger content | 11/16 (#351-#357, #359, #360, #362, #363) |

[`data/prs_351_366.tsv`](data/prs_351_366.tsv) lists each PR with the reviews recorded for it and its passing premerge rounds.

The choices, per type, are the ones the pipeline actually has:

- **gate:** light (`tools/gate.py`, `tools/banned_words.py`, `tools/check_consistency.py`, about a minute; the quick checks PR #364 records) or full (`tools/premerge.sh`, 94 to 97 jobs);
- **post-merge check in the same turn:** run the full premerge on the new main in the foreground, or skip it;
- **review:** none, cheap (grok-4.7), astra (gpt-6.2-astra), or cheap first and then, *after seeing whether it blocked*, astra or stop. "Both" is cheap followed by astra either way; "escalate" is astra only after a block, or only after a pass.

That is 2 × 2 × 6 = 24 deterministic designs per type, written as a tree with information sets: the review choice cannot see the hidden defects, and the escalation choice sees only the cheap review's result ([`code/pipeline_model.py`](code/pipeline_model.py), `type_tree`). The designer has perfect recall, so the solver's backward pass is exact with no enumeration (`tools/design_solver.py:31-39`).

## 2. The inputs and where each comes from

**Hidden defects in the PR head** (independent draws per PR):

| defect | which stage can catch it | rate | source |
|---|---|---|---|
| W, a rule the gate checks (wording, links, locks) | light or full gate, always | 1/16, all types | measured: one gate-rule failure at a head in 16 PRs (`MERGE-STALL-1`, #358) |
| X, a failure only the full job set finds | full gate, or the post-merge check | 0 for L; 1/18 for T and C | no such failure recorded in 16 PRs; 1/(n+2) used for zero counts |
| E, main breaks for a reason outside the PR | post-merge check only | 1/16 | measured: one, `test_lean` on main 3f34c8b, 8 Dec (PR #365 body), in 16 merges |
| F, false or overstated claims: 0, 1 or 2 | a review, each claim independently | C: 1/2, 1/4, 1/4; L, T: none | estimated: of the three content PRs with recorded first-round reviews on 8 Dec, #359 and #363 had blocking claim findings, each with several, and #360 had none |
| O, an omission or framing miss | no stage in the menu | C: 2/11; L, T: 0 | measured: `CRITICAL-PATH-1` (#355) and `FRONT-PAGE-2` (#356) in 11 content PRs |

**Per-claim catch rates**, by the rule of succession (k+1)/(n+2) because the counts are tiny: grok-4.7 1/2 (one catch, the infeasibility claim in #359, revB1; one miss, the row-count claim of `NOTE-ROWCOUNT-1`, which the grok-4.7 reviews passed); astra 2/3 (one catch, `NOTE-ROWCOUNT-1`; no recorded miss). Reviews are assumed to raise no false blocks and to miss independently.

**Charges, in dollars of prepaid credit.** An astra review is $5: bracketed by two balance readings around each run, $5.04 and $5.44, both upper bounds that include concurrent executor use, and one run that moved no credit because it drew on the included weekly usage ([`data/spend_solver_round_2026-12-08.md`](data/spend_solver_round_2026-12-08.md)). A grok-4.7 review is $0: four brackets around grok-4.7 reviews show no credit change (same file); they draw on the included weekly usage, which is shared and capped (section 5). Gates and post-merge checks draw no credit. The grok CLI reports no per-run dollar figure (`tools/meter.py:14-20`), so no other per-stage dollar figure is measured.

**Wall time, measured medians**, priced at tau dollars per minute (assumed; base tau = 0, because Chad has priced credits and has not priced minutes): grok-4.7 review 22 min (19 runs), astra 13 min (4 runs) ([`data/review_runs.tsv`](data/review_runs.tsv)); full pre-merge gate 7 min (8 runs) and post-merge check 6 min (5 runs) ([`data/premerge_runs_2026-12-08.tsv`](data/premerge_runs_2026-12-08.tsv)); `tools/gate.py` 45 s median (38 records, [`data/gate_py_seconds_2026-12-05_to_09.tsv`](data/gate_py_seconds_2026-12-05_to_09.tsv)), so one minute for the light gate. A fix after any catch costs one full gate re-run plus 15 minutes of redrafting (the 15 is assumed).

**Loss, ruin, stake and cap, grounded in what Chad has said.** The loss d is the expected number of misses from this PR that reach Chad: each false claim left on main is one, an O defect is one, and a W, X or E failure on main is one unless the post-merge check catches it in the same turn (then it is a fix, not a miss that reaches Chad). The ruin event is a false or overstated claim reaching main, as the repository treats it (`CORE.md:5-13`; `process/VOCABULARY.md`). The stake w, in dollars per miss that reaches Chad, has no number from Chad, so it is swept from 0 to 500. The cap eps is per content PR. Chad's own bar for load-bearing claims is "approaching ninety-nine percent" (9 Dec 2026), which reads as eps = 1/100; it is swept from 1 down to 1/100.

**The logged misses**, 29 Nov to 8 Dec 2026 (33 rows of `process/FAILURES.md`), sorted by the stage they belong to in [`data/misses_2026-11-29_to_12-08.tsv`](data/misses_2026-11-29_to_12-08.tsv): 14 belong to the PR pipeline, 2 to its infrastructure (`REVIEW-DETACH-1`, `MERGE-DETACH-1`), and 17 happened outside it (chat replies, briefs, research runs, post drafts). No choice in this menu touches those 17. Of the 14, 8 reached main or Chad, and 4 of those 8 were false or overstated claims, all found on 29 Nov (`CREDIT-1`, `CREDIT-COP2013-1`, `SETTLE-WORD-1`, `PROOF-STEP-1`).

## 3. What the solver returns

**NUMERICALLY CHECKED — every design for a content PR** (full gate, post-merge in the same turn; charge c in dollars, loss d in misses per PR, ruin r per PR):

| review | c | d | r |
|---|---|---|---|
| none | 0 | 41/44 | 1/2 |
| cheap only | 0 | 49/88 | 5/16 |
| astra only | 5 | 19/44 | 2/9 |
| cheap, astra only if it blocks | 25/16 | 125/264 | 11/48 |
| cheap, astra only if it passes | 55/16 | 103/264 | 29/144 |
| both (current) | 5 | 27/88 | 17/144 |

Astra alone is dominated by both: the same charge with more loss and more risk. Four rows are nondominated. Of the current design's loss of 27/88, the O term is 2/11 = 16/88. So the largest part of the remaining loss comes from omission and framing misses, which no review in this menu reads for.

**NUMERICALLY CHECKED — the optimum for a content PR** ([`code/pipeline_model.out`](code/pipeline_model.out)):

| cap eps per content PR | w below about $19 | about $19 to $21 | above about $21 |
|---|---|---|---|
| 1 (no cap) | cheap only | cheap, astra only if it blocks | both (current) |
| 1/4 | cheap, astra only if it blocks | cheap, astra only if it blocks | both (current) |
| 1/8 | both (current) | both (current) | both (current) |
| 1/10, 1/20, 1/50, 1/100 | infeasible: least achievable risk 17/144 | infeasible | infeasible |

The break-evens are exact: astra after a block pays at w > 75/4 ($18.75), and astra after both results pays at w > 165/8 ($20.625). Escalating after a *block* beats escalating after a *pass*: a block marks a PR likely to carry more than one false claim. That is the shape of the two blocked PRs in the record, so the second reader is worth more there. With a free public lottery (one coin per PR), at w = 20 and eps = 1/8 the optimum is both reviews with probability 15/16 and "astra only if it blocks" with probability 1/16, at value 94025/8448 against 245/22 for the best deterministic design. The supporting price is 15/16 per unit of ruin probability, and every row satisfies the certificate inequality (Theorem Pε, `CORE.md` §5). At eps = 1/10 the solver's certificate is the least achievable risk, 17/144 > 1/10 ([`code/solver_cli.out`](code/solver_cli.out); the inputs are [`code/spec_C_w20_eps1-8.json`](code/spec_C_w20_eps1-8.json) and [`code/spec_C_w20_eps1-10.json`](code/spec_C_w20_eps1-10.json)).

**NUMERICALLY CHECKED — the optimum for L and T PRs.** No review, as now, at every w: their heads carry no claims in the model. At tau = 0 the full and light gates tie when the post-merge check runs, because a failure that check catches costs only a fix. At any positive tau, the light gate with the post-merge check is strictly cheaper than the current full gate with the post-merge check (it saves the 7-minute pre-merge run), until w is so low that skipping the post-merge check wins too. For content PRs the same gate tie appears (the solver's witnesses print `gate=light`).

**Over the whole mix** (L, T and C at their measured shares, one cap on a random PR, w = 20), the least achievable risk is 187/2304, about 1 in 12, so caps of 1/20 and below are infeasible.

**Calibration.** The model gives the current content design a 17/144 chance per PR of leaving a false claim on main. Over the 11 content PRs that is a 0.251 chance of none, and none is logged so far. Logging lags (`CREDIT-1` was found by an audit), so this neither confirms nor refutes the estimate. It does suggest the detection rates may be pessimistic.

## 4. Sensitivity

**NUMERICALLY CHECKED.** For a content PR with the cap slack, here is the least achievable risk and the smallest whole-dollar stake at which astra enters the optimum, changing one estimated input at a time:

| input changed | least achievable risk | astra enters at w = | as |
|---|---|---|---|
| base | 17/144 | 19 | cheap, astra if it blocks |
| grok-4.7 catch 1/4 | 11/64 | 14 | both |
| grok-4.7 catch 3/4 | 35/576 | 34 | cheap, astra if it blocks |
| astra catch 1/2 | 11/64 | 26 | cheap, astra if it blocks |
| astra catch 9/10 | 59/1600 | 14 | cheap, astra if it blocks |
| false claims (3/4, 1/8, 1/8) | 17/288 | 19 | cheap, astra if it blocks |
| false claims (1/4, 3/8, 3/8) | 17/96 | 11 | cheap, astra if it passes |
| astra $5.50 | 17/144 | 21 | cheap, astra if it blocks |
| astra $0 | 17/144 | 0 | both |
| grok-4.7 $1 | 17/144 | 19 | cheap, astra if it blocks |
| tau $0.05/min | 17/144 | 23 | cheap, astra if it blocks |
| tau $0.25/min | 17/144 | 26 | astra only |

Across this range astra enters between $11 and $34 per miss, and the least achievable risk stays between 59/1600 (about 1 in 27) and 17/96, all above 1/100. With both reviewers at a per-claim catch rate q, the current design meets 1/100 at q = 9/10 (r = 299/40000) and misses it at q = 3/4 (r = 47/1024).

## 5. What the format could not carry, and what was simplified

- **A weekly budget across PRs.** The grok-4.7 reviews cost no credit only while the included weekly usage lasts; that usage is shared with other apps and resets weekly. This is a resource constraint coupling many runs, not a per-run charge. The solver takes one cap per task (or one per task in a family; `tools/design_solver.py:17-28`), so a weekly knapsack over many PRs needs a horizon model this note does not build. **OPEN.**
- **Omission and framing misses.** No stage in the menu reads for them, so they enter as a fixed loss. A stage that does (for example, a reader asked what a page leaves out or how it frames the next step) is a menu extension with no measured catch rate. **OPEN.**
- **Misses outside the PR pipeline** (17 of 33): chat replies, briefs, research runs and post drafts. They are not a review or gate choice.
- **A broken main between the merge and the post-merge check.** The loss counts only misses that reach Chad, as specified. Other agents building on a broken main, and the process rule that premerge runs before every merge (`process/PROCESS.md` §4), are not priced. That is why the full pre-merge gate only ties at tau = 0. A positive price on a broken main would bring it back.
- **Review behavior.** Independent misses, no false blocks, one fix round, and a catch rate that does not depend on PR size or the prompt's scope are all simplifications. Correlated misses can be written in the same tree as a joint draw, but there is no data for them.
- **Small counts.** The catch rates rest on one or two events each, and the false-claim rate rests on three PRs. Section 4 is the guard on these numbers; a meter that logs, per PR, every claim a review blocked would replace them with measurements.

## 6. Reproduce

From the repository root: `python3 -B theory/applications/repo-pipeline-2026-12-09/code/pipeline_model.py` (about 10 s; output [`code/pipeline_model.out`](code/pipeline_model.out)), then `python3 -B tools/design_solver.py theory/applications/repo-pipeline-2026-12-09/code/spec_C_w20_eps1-8.json` and the same for `spec_C_w20_eps1-10.json` ([`code/solver_cli.out`](code/solver_cli.out)). As a sanity check, the solver's worked answers reproduce byte for byte: `python3 -B theory/design-solver-2026-12-08/code/examples.py` matches [`examples.out`](../../design-solver-2026-12-08/code/examples.out) on main f0312431. The data files are copies of box records (spend logs, premerge logs and model-run outputs from 8 Dec 2026) and a reading of `process/FAILURES.md`; no personal data is used.
