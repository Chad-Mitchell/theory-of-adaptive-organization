# The repository's own build-and-review pipeline as a design problem

*Wednesday 9 December 2026 (America/New_York). This is the first use of the finite design solver ([`tools/design_solver.py`](../../../tools/design_solver.py), Theorem D, `CORE.md:27`) on a real system: the pipeline every change to this repository goes through. Approved by Chad on 9 Dec 2026. It is design math applied to one system, not a test of the hypothesis (`CORE.md:7`; `README.md:19`), and nothing here scores it.*

**EXAMPLE — answer.** The solver's answers are exact for the stated model. The model is a proxy for the real pipeline, and its catch rates and false-claim rate rest on a handful of events. Within that model:

- **Content PRs.** With the cap loose (eps of 5/16 or more), below a stake of $15 per miss that reaches Chad, the cheap review alone is cheapest. From $15 to $165/8 ($20.625), the cheapest design adds astra only when the cheap review blocks. Above $165/8, astra runs on every content PR. The one exception is when the cheap review has already found as many false claims as the model lets a PR carry. That exception is an artifact of the model's ceiling, worth $5/16 per PR (section 3). So at high stakes the documented practice (both reviews on every content PR) is optimal up to that artifact. The answer also depends on the cap (section 3).
- **The cap Chad's bar suggests.** No design in the menu meets a cap below 17/144 per content PR, such as 1 in 100. Reaching 1/100 with these two reviewers needs a per-claim catch rate of about 88% for each reviewer when the two rates are equal (unequal pairs can do it, section 4), or a stage the menu does not have.
- **Miss-log and tooling PRs.** Running no review is optimal, as now.
- **Two choices the process rules forbid.** The light gate and skipping the post-merge check are ruled out by `process/PROCESS.md` §4 and `tools/merge.sh`. As rule changes, the light gate would tie or win once wall time has a price.
- **Correlated misses.** Whether both reviews keep risk under 1/8 depends on q, the chance both reviewers miss the same false claim. Risk is (3q - q^2)/4: 17/144 at independence (q = 1/6), 2/9 at q = 1/3, and 1/8 at q = (3 - sqrt 7)/2, about 0.177. No usable data fix q (section 4). q also moves the legal design at w = 20: after one cheap finding, astra saves $6.67 at q = 1/6 and $3.33 at q = 1/3 against its $5 fee, so knowing q is worth $5/24 per content PR with equal weight on the two ends (loose cap). A second astra run bought for every PR does not strictly pay at the stakes tested (it ties its fee at w = 30, q = 1/3); bought only after one cheap finding, on a menu that allows a repeat, it pays at w = 30, q = 1/3 (section 5; corrected 9 Dec 2026).

NUMERICALLY CHECKED: the solver's nondominated rows equal a brute-force evaluation of every design, for every PR type, on both menus.

## 1. The system and the menu

One run is one pull request. A model or Ace drafts it. Then come the reviews, the gate, the merge, a post-merge check, and miss logging (`process/PROCESS.md`; `tools/premerge.sh`; `tools/merge.sh`; `tools/miss.py`). The drafter knows the PR's type before choosing the pipeline:

| type | what it is | share of PRs #351-#366 (measured) |
|---|---|---|
| L | only appended `process/FAILURES.md` rows | 3/16 (#361, #364, #366) |
| T | tooling or test code only | 1/16 (#365) |
| C | theory, front-page or ledger content | 12/16 (#351-#360, #362, #363; #358 is here because it also repairs one README line) |

[`data/prs_351_366.tsv`](data/prs_351_366.tsv) lists each PR with the reviews recorded for it. The reviews recorded vary: some PRs have several rounds and some have none on record. "Current" for content PRs is therefore a stylized baseline, the documented 8 Dec practice of a grok-4.7 review and an astra review on #359 and #363. #360 had grok-4.7 reviews only: the astra run recorded for it (astra2b) developed the selection note and did not review the finished content. Real PRs also have repeat reviews, overlapping runs and rechecks that the baseline does not carry; the comparison is with this baseline, not with observed practice in every case.

**The legal menu**, the choices the process rules leave open: review none, cheap (grok-4.7), astra (gpt-6.2-astra), or cheap first and then astra or stop, *after seeing how many findings the cheap review blocked on*. The full premerge on the exact head and the re-check of the new main are fixed: `tools/merge.sh` refuses a head without a complete premerge pass and re-checks main after merging (`tools/merge.sh:15-30`; `process/PROCESS.md` §4).

**The extended menu** adds two rule changes for comparison: a light gate (`tools/gate.py`, `tools/banned_words.py` and `tools/check_consistency.py`, the quick checks PR #364 records) instead of the full premerge, and skipping the post-merge check.

Each type is a tree with information sets ([`code/pipeline_model.py`](code/pipeline_model.py), `type_tree`). The review choice cannot see the hidden defects. The escalation choice sees only the cheap review's count of findings. The designer has perfect recall, so the solver's backward pass is exact with no enumeration (`tools/design_solver.py:31-39`). A content PR has 10 designs on the legal menu and 40 on the extended menu.

## 2. The inputs and where each comes from

**Hidden defects in the PR head**, drawn independently per PR. The rates are observed frequencies or smoothed zero counts. They are not audited incidence:

| defect | which stage can catch it | rate | source |
|---|---|---|---|
| W, a rule the gate checks (wording, locks) | light or full gate | 1/16, all types | one gate-rule failure at a head in 16 PRs (`MERGE-STALL-1`, #358) |
| X, a failure only the full job set finds | full gate, or the post-merge check | 0 for L; 1/15 for T and C | none recorded in the 13 T and C PRs; 1/(n+2) used for a zero count |
| E, a failure the post-merge check surfaces for a reason outside the PR | post-merge check only | 1/16 | one, the post-merge check of 3f34c8b on 8 Dec failing `test_lean` because the lean checkout's alternates pointed at a deleted run folder (PR #365 body), in 16 merges. It was a dangling checkout reference, not a broken tree; the model prices an unchecked E as a miss, a proxy for an outside failure that goes unnoticed. The copied premerge table holds passes only |
| F, false or overstated claims: 0, 1 or 2 | a review, each claim independently | C: 1/2, 1/4, 1/4; L, T: none (assumed) | estimated: of the three content PRs with recorded first-round reviews on 8 Dec, #359 and #363 had blocking claim findings, each with several, and #360 had none (a grok-4.7 pass) |
| O, an omission or framing miss | no catch rate in the model (reviews sometimes catch one) | C: 1/6; L, T: 0 | `CRITICAL-PATH-1` (#355) and `FRONT-PAGE-2` (#356), 2 in 12 content PRs |

**Per-claim catch rates.** The counts are tiny, so these use the rule of succession, (k+1)/(n+2). grok-4.7 gets 1/2: it caught one claim (the infeasibility claim in #359, revB1) and missed one (the cost claim of `NOTE-ROWCOUNT-1`, which the grok-4.7 reviews passed). astra gets 2/3: it caught one (`NOTE-ROWCOUNT-1`) and has no recorded miss. That one catch was a single incident holding one false claim and three overstatements, all F by definition, so the counts mix claims with incidents, and there is no matched, adjudicated denominator of claims each review read. A log of passes and blocks cannot show which claims both reviewers missed. Independence matters: if the cheap review caught only claims astra also catches, the same marginal rates give a base least risk of 2/9 (checked by hand: 1/4 x 1/3 + 1/4 x (1 - (2/3)^2)), so a cap of 1/8 would be infeasible. These records are selected findings, not a census of every claim a review read. The model also assumes that reviews raise no false blocks, miss independently, and that a fix repairs what was caught; all three are assumptions.

**Charges, in dollars of prepaid credit.** Astra is charged $5 per review, an assumed tariff inside the bracketed range. Three balance readings around single astra runs give upper bounds of $5.04, $5.44 and $2.06 (mean of the four bounds including the run that moved nothing: $3.135, so $5 sits at the top of what was measured; section 4 sweeps $0 to $5.50), and each bound also includes concurrent executor use. A fourth astra run moved no credit ([`data/spend_solver_round_2026-12-08.md`](data/spend_solver_round_2026-12-08.md); [`data/spend_astra_critique_2026-12-09.md`](data/spend_astra_critique_2026-12-09.md)). A grok-4.7 review is charged $0: three completed balance intervals around grok-4.7 reviews show no credit change. That does not mean they use nothing. They draw on the shared weekly allowance (section 5). Gates and post-merge checks draw no credit. The grok CLI documents a cost field that appears only when the server reports one; the saved 8 Dec outputs had none (`tools/meter.py:14-20`). Fixes cost time only in the model, so there is no credit charge for redrafting, and one full re-gate per catch is assumed, with no sharing across findings.

**Wall time**, priced at tau dollars per minute. Tau is assumed, with base 0, because Chad has priced credits and has not priced minutes. Medians of completed runs: grok-4.7 review 22 min (19 runs) and astra 13 min (4 runs: 7, 8, 19 and 20 minutes, two of them build runs with follow-up work, so the review-only figure is 7 to 8 minutes; a completed 414 s critique and a 342 s passing premerge sit outside these samples) ([`data/review_runs.tsv`](data/review_runs.tsv)); the full pre-merge gate 7 min (8 runs) and the post-merge check 6 min (5 runs) ([`data/premerge_runs_2026-12-08.tsv`](data/premerge_runs_2026-12-08.tsv); passing runs only). `tools/gate.py` alone has a 45 s median over 38 records ([`data/gate_py_seconds_2026-12-05_to_09.tsv`](data/gate_py_seconds_2026-12-05_to_09.tsv)), so the light gate is estimated at one minute. A fix costs one full re-gate plus 15 minutes of redrafting (the 15 is assumed). It is charged once for each review that blocks and once for each mechanical defect caught.

**Loss, ruin, stake and cap.** The loss d is a defined proxy: the expected number of misses from this PR that reach Chad. Each false claim left on main counts as one, and so does an O defect. A W, X or E failure on main counts as one unless the post-merge check catches it in the same turn; then it is a fix, not a miss. Severity is not modeled, although the ledger distinguishes main, public and Chad, and its stakes differ. The ruin event is a false or overstated claim reaching main. The stake w, in dollars per miss that reaches Chad, has no number from Chad, so it is analyzed for every w from 0 up by exact break-evens, with spot checks at w of 5, 10, 20 and 30 (L and T: 0, 1, 5, 20, 100). The cap eps is per content PR. Chad's bar for a load-bearing claim is "approaching ninety-nine percent" (9 Dec 2026). Reading that as eps = 1/100 per PR is an interpretation, not a stated tolerance, so eps is analyzed from 1 down to 1/100 by exact bands. Loss is also a proxy in that a surviving F or O is counted as reaching Chad without an observed delivery event, and the logged broken-anchor class (`ANCHOR-1`) is outside the F-only ruin event.

**The logged misses**, 29 Nov to 8 Dec 2026 (33 rows of `process/FAILURES.md`), are sorted by stage in [`data/misses_2026-11-29_to_12-08.tsv`](data/misses_2026-11-29_to_12-08.tsv). The stages are a reading of each row; the rows themselves do not record them:

- **14 belong to the PR pipeline.**
- **2 belong to its infrastructure** (`REVIEW-DETACH-1`, `MERGE-DETACH-1`).
- **17 happened outside it**: chat replies, briefs, research runs and post drafts. No choice in this menu touches them.

Of the 14, 9 reached main, the public or Chad. Four of those 9 are coded F, all found on 29 Nov: `CREDIT-1`, `CREDIT-COP2013-1` and `SETTLE-WORD-1`, plus `PROOF-STEP-1`, a PROVED label resting on an unwritten step whose proposition is true.

## 3. What the solver returns

**NUMERICALLY CHECKED — the review designs for a content PR that matter, legal menu** (seven of the ten; the three dominated variants, "astra after 2", "after 0 or 2" and "after 1 or 2", are in the output file) (charge c in dollars, loss d in misses per PR, ruin r per PR; [`code/pipeline_model.out`](code/pipeline_model.out)). "After n" means astra runs when the cheap review blocked on n findings:

| review | c | d | r | |
|---|---|---|---|---|
| none | 0 | 11/12 | 1/2 | dominated |
| cheap only | 0 | 13/24 | 5/16 | nondominated |
| cheap, astra after 1 | 5/4 | 11/24 | 11/48 | nondominated |
| astra only | 5 | 5/12 | 2/9 | dominated |
| cheap, astra after 0 | 55/16 | 3/8 | 29/144 | nondominated |
| cheap, astra after 0 or 1 | 75/16 | 7/24 | 17/144 | nondominated |
| both (current) | 5 | 7/24 | 17/144 | dominated by the row above |

"Cheap, astra after 0 or 1" differs from "both" only in skipping astra after two findings, the most a PR can carry under the base ceiling. When the ceiling is raised to three claims, the high-stake optimum becomes "astra after 0, 1 or 2" (skip only after three). So that saving of $5/16 per PR is an artifact of the ceiling, not a rule to adopt. The O term, 1/6, which the model leaves uncaught, is more than half of the current design's loss of 7/24. The model gives no review a catch rate for it.

**NUMERICALLY CHECKED — the optimum for a content PR by cap and stake** (exact break-evens; legal menu):

| cap eps per content PR | optimum as w increases |
|---|---|
| [5/16, 1] | cheap only; astra after 1 from w = 15; astra after 0 or 1 from w = 165/8 |
| [11/48, 5/16) | astra after 1; astra after 0 or 1 from w = 165/8 |
| [29/144, 11/48) | astra after 0 (a pass); astra after 0 or 1 from w = 15 |
| [17/144, 29/144) | astra after 0 or 1 at every stake |
| below 17/144 | infeasible, also with a lottery: 17/144 is the least achievable risk |

How escalation depends on the cap is the main structural answer. With the cap slack or loose, astra pays first after a *block*, because one finding marks a PR more likely to carry another. In the band [29/144, 11/48), the cap forces lower risk than "astra after a block" can reach, so the cheapest feasible design escalates after a *pass* instead. With eps between 1/4 and 21/100 at w = 10, the solver returns exactly these. With a free public lottery (one coin per PR), at w = 20 and eps = 1/8, the optimum is "astra after 0 or 1" with probability 15/16 and "astra after 1" with probability 1/16. Its value is 8075/768, against 505/48 for the best deterministic design, with a supporting price of 15/16 per unit of ruin probability. At eps = 1/10 the solver's certificate is the least achievable risk, 17/144 > 1/10 ([`code/solver_cli.out`](code/solver_cli.out); inputs [`code/spec_C_w20_eps1-8.json`](code/spec_C_w20_eps1-8.json) and [`code/spec_C_w20_eps1-10.json`](code/spec_C_w20_eps1-10.json)).

**NUMERICALLY CHECKED — L and T PRs.** On the legal menu, no review attains (c, d, r) = (0, 0, 0) at tau = 0, which is the least possible value, so the current practice is optimal. On the extended menu at tau = 0, the light and full gates tie whenever the post-merge check runs. At a positive tau, the light gate saves six modeled minutes, and the optimum is the light gate with the post-merge check when w is high enough, or the light gate without it when w is low. For L PRs the full gate prevents no defect the light gate misses, because the model gives them X = 0. So, in this model, pricing a failure on main brings back the post-merge check for L, T and C, and does not bring back the full pre-merge gate: the full gate costs the light gate plus the post-merge check (7 = 1 + 6 minutes) and catches X no earlier than that check does. We checked this for tau from 1/100 to 5, stakes up to 5000 and three caps: no optimum is attained only by a full-gate design; at tau = 0 the two tie.

**The whole mix** (types at their measured shares, one cap on a random PR, w = 20, legal menu): the least achievable risk is 17/192, so caps of 1/20 and below are infeasible. This is the risk for a random PR, not a cap conditional on content.

**A record check, not a calibration.** No F-coded miss dated 5 to 8 Dec reached main in the ledger reading. The recorded reviews per PR vary, and logging lags (`CREDIT-1` was found by an audit), so this is not a test of the 17/144.

## 4. Sensitivity

**NUMERICALLY CHECKED — one input at a time** (content PR, legal menu, cap slack): least achievable risk, and the first stake at which a design that calls astra attains the optimum (ties count):

| input changed | least achievable risk | astra from w = | as |
|---|---|---|---|
| base | 17/144 | 15 | after 1 |
| grok-4.7 catch 1/4 | 11/64 | 25/2 | after 1 |
| grok-4.7 catch 3/4 | 35/576 | 45/2 | after 1 |
| astra catch 1/2 | 11/64 | 20 | after 1 |
| astra catch 9/10 | 59/1600 | 100/9 | after 1 |
| false claims (3/4, 1/8, 1/8) | 17/288 | 15 | after 1 |
| false claims (1/4, 3/8, 3/8) | 17/96 | 85/8 | after 0 |
| ceiling 3: (1/2, 1/4, 1/8, 1/8) | 229/1728 | 45/4 | after 1 |
| astra $0 | 17/144 | 0 | ties |
| astra $2 | 17/144 | 6 | after 1 |
| astra $5.50 | 17/144 | 33/2 | after 1 |
| grok-4.7 $1 | 17/144 | 15 | after 1 |
| tau $0.05/min | 17/144 | 361/20 | after 1 |
| tau $0.25/min | 17/144 | 913/36 | astra only |

So astra enters between $0 (when it is free) and $25.36 per miss. The least achievable risk stays above 1/100 in every one-at-a-time case.

**NUMERICALLY CHECKED — joint corners.** Three false-claim distributions × three grok-4.7 rates (1/4, 1/2, 3/4) × three astra rates (1/2, 2/3, 9/10) give least achievable risks from 119/12800 to 189/512. Exactly one of the 27 corners meets 1/100: the low-false-claim distribution with catch rates 3/4 and 9/10. With the base false-claim rate and both reviews, equal catch rates meet 1/100 at about 88.43%. Unequal rates can do it too: 1/2 and 49/50 give 299/40000.


**NUMERICALLY CHECKED — correlated misses.** Let q be the probability that both reviewers miss the same false claim. Their miss rates stay 1/2 (cheap) and 1/3 (astra), so q lies in [0, 1/3] and astra catches a claim the cheap review missed with probability 1 - 2q. With both reviews a content PR is ruined only if a false claim survives both. With 0, 1 or 2 false claims at 1/2, 1/4, 1/4, each surviving with probability q independently of the other given q, risk = q/4 + (1 - (1 - q)^2)/4 = (3q - q^2)/4. Independent misses (q = 1/6) give 17/144 (section 3). Cheap catches nested inside astra's (q = 1/3) give 2/9, the astra-only risk. Risk is at most 1/8 iff 2q^2 - 6q + 1 >= 0, that is q <= (3 - sqrt 7)/2, about 0.1771. In correlation terms q = 1/6 + 0.2357 rho, so the cap holds only while the correlation between the two reviewers' miss indicators is at most about 0.044. If the two claims of one PR are not independent given q, the risk moves within [q/2, 3q/4], and 3q/4 is at most 1/8 only for q <= 1/6. [`code/correlation_check.py`](code/correlation_check.py) ([output](code/correlation_check.out)) agrees with the formula, the solver's tree (astra's catch rate set to 1 - 2q) and a hand enumeration at eight values of q, and finds the threshold to twelve digits.

**Data on q: none usable.** An estimate needs claims that both reviewers read, both missed, and a third source found later. `process/FAILURES.md` has none for the grok-4.7 and astra pair. The one two-reviewer row is `NOTE-ROWCOUNT-1` (`process/FAILURES.md:287`; the grok-4.7 pass is recorded in `data/misses_2026-11-29_to_12-08.tsv:31`): astra caught it and grok-4.7 passed it, which is a one-sided miss. Rows from before the pair existed (`PROOF-STEP-1`, `CREDIT-1`, `CREDIT-COP2013-1`, `SETTLE-WORD-1`) do not record which reviewers read them. The other two-reviewer read with findings on record is #367 at 478dd1fb, whose body names only the five grok-4.7 blocks; the review texts and prompts are box records, not in the repository, and the prompts and scopes differed. Findings that both reviewers caught show overlap among caught claims, not among missed ones, so counts of caught claims cannot give q. No both-miss event is logged, but with no denominator that is not a bound. Zero both-misses in 16 independently adjudicated false claims would put the 95% upper limit on q at 0.171, just under 0.177. The 1/8 cap holds at independence with a margin of about 0.010 in q (0.1771 less 1/6), and nothing in the record shows that q is that low or that it is higher.

## 5. What the format could not carry, and what was simplified

- **A weekly budget across PRs. OPEN.** The grok-4.7 reviews draw no credit only while the included weekly allowance lasts. That allowance is shared with other apps and resets weekly, so it is a resource constraint coupling many runs, not a per-run charge. The solver takes one cap per task, or one per task in a family (`tools/design_solver.py:17-28`), so a weekly knapsack over many PRs needs a horizon model this note does not build.
- **Omission and framing misses. OPEN.** The menu gives no stage a catch rate for them, so they enter as a fixed loss. Real reviews do sometimes read for omissions: a grok-4.7 review of #356 found two dropped results (`theory/final-form-2026-12-07/reviews/XREVIEW_ITEM_08.md`), and the 1/6 is two logged escapes in 12 content PRs, not a measured incidence or an irreducible floor. A catch rate for omissions is unmeasured.
- **Misses outside the PR pipeline** (17 of 33): chat replies, briefs, research runs and post drafts. No review or gate choice affects them.
- **The process rules.** Choices the rules forbid are kept apart as the extended menu. The legal menu is the one that describes the pipeline as it is.
- **A third check, and what q changes.** Sensing rule (`CORE.md:55`): buy a read if its fee is less than the staked reduction in Bayes risk. After both reviews the expected number of surviving false claims is (3/4)q, so a third read that catches a fraction c of them saves w c (3/4) q per PR. A second astra run (c = 2/3, $5) saves $1.67 at q = 1/6 and $3.33 at q = 1/3 for w = 20, and $2.50 and $5.00 at w = 30 (break-even stakes 60 and 30). Bought for every PR, it does not strictly pay at any stake tested (w up to 30) at either end of the q range (the one tie is w = 30, q = 1/3). A plan may also buy it only after seeing the cheap review's count, which the escalation choice can see (section 1). On the branch with exactly one cheap finding the chance of a second false claim is 1/2, and it survives astra with probability 2q, so a repeat astra saves w (2/3)(1/2)(2q): $6.67 at w = 30, q = 1/3, more than its $5, and $4.44 or less in the other three cases (corrected 9 Dec 2026; derivation map rows P26d and P26e, check C9). So at w = 30 the repeat decision depends on q. q also moves the first escalation on the legal menu: at w = 20, after one cheap finding, astra saves w (1/2)(1 - 2q), $6.67 at q = 1/6 and $3.33 at q = 1/3, against $5, so the legal design differs between the two ends, and knowing q is worth $5/24 per content PR with equal weight on them and a loose cap (check C9). A second cheap pass draws no credit and takes about 22 minutes (section 2), which is unpriced here (tau = 0); at that price the rule buys it whenever its yield is positive, and its real yield is unknown. It saves $1.25 to $2.50 per PR at w = 20 if c = 1/2, which pays only if a minute is worth less than about $0.057 to $0.114; a repeat by the same model likely catches less. That is a per-PR judgment, not a standing check. Beyond these, the answer changes above w = 30, at a stake Chad has not set, or if 1/8 were a hard cap and q exceeded 0.177. Then no design on the two-reviewer menu is feasible, a further read lies outside that menu, and the shortcut (unchanged feasibility) does not decide it; at q = 1/3 such a read restores the cap if it catches each surviving claim independently with probability at least about 47%. A read that clears all of a ruined PR or none must clear at least 7/16 of the ruined PRs; that is its per-claim rate only when its chance of clearing a PR does not depend on how many claims survive. A reader that clears every PR with two survivors and 2/7 of those with one catches 4/9 of the surviving claims, more than 7/16, yet leaves risk 5/36 > 1/8 (corrected 9 Dec 2026; check C10). The standing rule is unchanged: keep logging misses with `tools/miss.py`, add no check, and revisit when logged misses show a false claim that passed both reviews.
- **Review behavior and the claim ceiling.** The model assumes independent misses, no false blocks, one fix per blocking review, and catch rates that do not depend on PR size or the prompt's scope. It also caps a PR at two false claims, three in the ceiling variant. One recorded head had a false claim and three overstatements (`NOTE-ROWCOUNT-1`), which is outside the base support. Correlated misses are priced in section 4; larger counts fit the same tree format, and the data to set them do not exist yet.
- **Small counts.** The catch rates rest on one or two events each, and the false-claim rate on three PRs. Section 4 is the guard. A meter that logs, per PR, every claim each review blocked or passed would turn these into measurements.

## 6. Reproduce

From the repository root, run `python3 -B theory/applications/repo-pipeline-2026-12-09/code/pipeline_model.py` (a few seconds; output [`code/pipeline_model.out`](code/pipeline_model.out)). Then run `python3 -B theory/applications/repo-pipeline-2026-12-09/code/correlation_check.py` (output [`code/correlation_check.out`](code/correlation_check.out)), and `python3 -B tools/design_solver.py theory/applications/repo-pipeline-2026-12-09/code/spec_C_w20_eps1-8.json`, and the same for `spec_C_w20_eps1-10.json` ([`code/solver_cli.out`](code/solver_cli.out)). As a sanity check, the solver's worked answers reproduce byte for byte: `python3 -B theory/design-solver-2026-12-08/code/examples.py` matches [`examples.out`](../../design-solver-2026-12-08/code/examples.out) on main f0312431. The data files are copies of box records (spend logs, premerge logs and model-run outputs from 8 and 9 Dec 2026) plus a reading of `process/FAILURES.md`. No personal data is used. An independent astra critique of the first draft (9 Dec 2026) found errors in the cap table, the menu, the information structure, the provenance and the sensitivity summary. This version carries its corrections. A second astra critique and a grok-4.7 review of that version followed; their findings and the fixes are in the spend record [`data/spend_astra_critique_2026-12-09.md`](data/spend_astra_critique_2026-12-09.md) and the PR thread.
