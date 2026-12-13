# Acceptance test 1: the design contract, two independent readers, and no silent defaults (10 Dec 2026)

**The plain version.** Before the math can say anything about a real system, someone has to write down a few things. What can the designer change? Who sees what, and when? What counts as failure, by when, and how much failure is acceptable? Two people reading the same description should write down the same thing. Where they don't, or where the description is silent, the answer has to say "this depends on X" or "not decided" instead of quietly picking a value. The code below does the second part. On a real case, two independent readers did **not** write down the same thing. Both runs are recorded below, with where they split.

The theory already says that these inputs come from outside the math (`README.md:17`; `CORE.md:189`). Acceptance test 1 asks for two independent readers to recover the same inputs, and for a missing input to give a conditional, set-valued or undetermined result.

## The contract

`tools/contract.py` fixes nine fields:

- what the designer controls;
- what each choice point observes, and when;
- outside options;
- the comparator: its kind *and* which baseline;
- units;
- the deadline;
- the cap event, with an enumerated **scope**: per item, pooled rate, any in a window, ever by the horizon, or none;
- the cap;
- the quantifier over the responses of the parts and the world.

Every field and every nested key is required. `not_stated` is allowed for any value and means the case does not determine it. `missing()` reports each such value by its path, for example `cap_event.window`. Numbers are exact: floats are refused, and "1/100" and "0.01" compare equal. "99% of merges on time" is a **pooled rate**, which is not a limit on each merge. A pooled 1% can hide one merge late 2% of the time and another never late.

## The protocol

1. Two readers each get the same case text and question and nothing else. Each fills every value, writing `not_stated` where the text is silent. The prompt is archived without the case text.
2. `contract.diff(a, b)` compares the two contracts before anyone reconciles them. Lists are compared as sets and maps key by key, and the diff reports what only one reader has.
3. The test passes for the case only if the raw contracts agree on every field. A reconciled contract written afterwards is not evidence of agreement.
4. However step 3 turns out, `contract.conditional(calc, contract, candidates, exhaustive)` runs the calculation for every candidate value of the missing paths, or for listed joint completions when fields constrain each other. It never fills a default. It refuses a candidate that leaves something unstated. The calculation must refuse a value it does not model instead of mapping it to another. The result is one of:
   - **determined**: candidates declared exhaustive, one decision for all of them;
   - **same_in_scenarios**: one decision for the candidates tried, but they were not declared exhaustive;
   - **conditional**: the decision depends on the missing input, with the answer for each candidate;
   - **undetermined**: a missing path has no candidate.

   "Undetermined" is not "infeasible". It also reports whether the *value* changes when the decision does not.

## Code checks (`tools/test_contract.py`)

The worked example is the one in the aim check: "99% of merges on time" against "at most a 1% chance of any late merge in a day". There are two merges a day. Design *pair* (charge 2) makes both late together on a bad day, with probability 1/100. Design *split* (charge 1) makes each one late independently, with probability 1/100. Both have a pooled late rate of 1/100. The chance of any late merge in a day is 1/100 for *pair* and 199/10000 for *split*. With a cap of 1/100:

| cap-event scope | result |
|---|---|
| pooled rate ("99% on time") | determined: split, value 1 |
| any late merge in the day | determined: pair, value 2 |
| `not_stated`, no candidates | **undetermined** (missing: `cap_event.scope`) |
| `not_stated`, both scopes as exhaustive candidates | **conditional**: split or pair; the value varies |
| `not_stated` given as its own candidate, or a scope the example does not model (per item) | refused |

The tests also cover the following:

- A missing window or staked-loss unit is reported by path and blocks an answer.
- Loose caps of 1/50 and 1/20 give *split* either way. The result is "same in scenarios", or "determined" only when the caps are declared exhaustive.
- A cap of 1/1000, sampled alone, is a scenario, not a conclusion about other caps.
- Joint completions try only the combinations listed.
- Exact numbers compare correctly, and floats are refused.

## Two runs on a real case

Both runs used the case table of Anthropic's shared rate-limit experiment, the case behind `theory/applications/multi-agent-governance-2026-12-09/NOTE.md`. The readers were grok-4.7 and Astra at reasoning effort high, run separately with no file or web access. The prompts are archived in `two_readers/`, and the raw outputs are unedited.

- **Run 1, earlier schema (`two_readers/run1_schema_v1/`).** Raw agreement on 3 of 9 fields: comparator kind, deadline, and the cap (both `not_stated`). An Astra review found that the earlier schema let a comparator "agree" without naming the baseline, and let nested omissions through. Both are fixed in the current schema.
- **Run 2, current schema (`two_readers/run2/`).** Raw agreement on 3 of 9 fields. On comparator, both named the same baseline: the script that always reads from the read-only copy. Both gave a deadline of 10 simulated minutes, and both left the quantifier `not_stated`. Two of the disagreements are wording or completeness:
  - **Controls.** Three of four identifiers are the same; "written instruction" against "rate limit guidance" is the fourth.
  - **Observations.** The two readers listed the agents' observations differently.

  Three are substantive and come from the schema:
  - **Cap and cap scope.** Reader a wrote `none` ("there is no cap") and reader b wrote `not_stated` ("the text is silent"). The article gives a metric, not a limit.
  - **Outside option.** Reader b again called reading the stale copy an outside option. It is an action inside the system.
  - **Time unit.** Hour against simulated minutes. The text uses both scales.

**Result for this case: the readers did not recover the same contract,** so this case fails the two-reader part of test 1. The no-default part holds: with either reader's contract, any design answer is undetermined until the cap scope and the cap are supplied, and then it is conditional on them. Three schema rules would remove the substantive splits:

- `none` only where the text says there is no limit;
- an outside option is leaving the system, not an action inside it;
- the time unit is the deadline's unit.

They were written into the schema (`tools/contract.py`, the rules R1-R3) on 10 Dec 2026 and tested by a fresh pair of readers (run 3 below).

**Scores.** `contract.diff` reports two scores over the nine fields. The **raw** score compares free text literally, after normalizing case, spacing and underscores, with exact numbers. The **normalized** score is wording-tolerant. Two free texts agree when one reader's content words contain the other's, after a fixed stop-word and synonym list ("PR" = "pull request"), or when they fall in one declared equivalence class. Only in the lists of observations (information.*.observes) may items that one reader merges and the other splits be joined before matching; elsewhere, for example in controls, every item needs its own counterpart, so an extra control is not absorbed. Units are compared with "per" kept, so a total ("dollars") and a rate ("dollars per API call") differ; the same holds for `rule_check` under R3. Deadline values are compared as exact numbers. Party keys are matched across singular and plural. Enumerated values are never merged: comparator kind, cap scope, quantifier, and `none` against `not_stated`. **The equivalence class and the synonym "PR" were fixed after seeing runs 1 and 2.** The class holds run 2's wording pair, "written instruction" and "rate limit guidance". The wording tolerance was therefore tuned on earlier runs.

`contract.rule_check` flags the rules a contract can break on its own. For R3 it flags `units.time` when it differs from the deadline's unit. For R1 it lists every `none`, for confirmation against the text. R2 needs the case text.

## Run 3: a fresh pair with the three rules in the schema

The readers were grok-4.7 and Astra at reasoning effort high, run separately on 10 Dec 2026 with no file or web access. Each got the schema, including R1-R3, and the same case table. Neither had the earlier outputs or any reason given for the rules beyond the schema text. The prompt and both raw contracts are in `two_readers/run3/`.

| score | run 2 (before the rules) | run 3 (rules in the schema) |
|---|---|---|
| raw | 3/9 | **5/9** |
| normalized | 4/9 | **6/9** (recorded; corrected count is 5/9, below) |

In run 3 the readers agree raw on comparator (same baseline), deadline (10 simulated minutes), cap event, cap and quantifier (the last three `not_stated` for both). The normalized score recorded on 10 Dec 2026 adds controls: each of the four levers had a counterpart once wordings were matched. The corrected comparator does not add controls; see the corrected count below. Units still differ: reader a wrote "dollars" and reader b "dollars per api call" for the charge, and a total and a rate are not the same unit. An earlier version of the normalized comparison merged them and reported units as agreeing; the Astra review of #382 caught it. The three rules did their job on the fields they target:
- **R1.** Both readers wrote `not_stated` for the cap and the cap-event scope. In run 2 one wrote `none`.
- **R2.** Both wrote `none` for the agents' outside option. **The run 3 prompt gave a case-specific example for R2** ("reading an unmetered copy" is not an outside option), which is exactly the answer one run 2 reader gave. This part of the agreement was prompted, and it does not test R2 as a general rule. In run 2 one reader named the read-only copy. Reader b also listed the team as `none`, and reader a did not list the team. That is a completeness difference.
- **R3.** Both set `units.time` to simulated minutes, the deadline's unit. In run 2 one wrote hour.

The disagreements that remain:
- **Controls (raw only, as recorded).** Both readers list four levers. Reader a: written instruction, individual quotas, agent messaging, price per request. Reader b: rate limit instruction, individual quota, agent messaging, charge per request. These are relabellings, not additions. The comparator of 10 Dec 2026 matched them one to one. The corrected containment rule does not: `written instruction` and `rate limit instruction` are not the same content words, and neither are `price per request` and `charge per request`.
- **Information (both scores).** The readers split and group the agents' observations differently, and they list different items. Reader b lists four observations that have no counterpart in reader a's list: the agents' own assigned work (their team's 8 PRs and 2 urgent fixes), the shared limit with the cost of one request per read or merge (reader a lists these as two separate items), the quota of 4 requests per hour in the quota condition, and messages in the messaging condition. Some of these are facts reader a omitted, and some may be the same facts split differently. The archived prompt does not include the case text, so this note does not settle which. Reader b adds the agents' own assigned work, condition-specific instructions and messages, and writes when the agents choose: "after receiving its hourly assignments, when choosing how to read or merge". Reader a leaves that timing `not_stated`. Knowing the hourly assignments before choosing is different information from timing left unstated, so this is a **substantive difference**, not wording. The schema does not say what counts as one observation or whether condition-specific information belongs here, which is a gap in the schema. Neither is shown to be an ambiguity in Anthropic's text.
- **Outside (normalized).** Reader b lists the team as `none`; reader a does not list it.

**Corrected normalized count.** The normalized **6/9** in the table is what `contract.diff` returned on the archived run 3 contracts on 10 Dec 2026. That comparator treated two free-text strings as agreeing whenever the word "per" was absent from the symmetric difference of their content words, so opposite strings ("always on" against "always off") and unrelated strings ("truck availability" against "email address") scored as agreement. Content-word containment is restored: one reader's content words must contain the other's, a declared equivalence class still agrees, and "per" still separates a total from a rate. Opposite polarity ("on" against "off") does not agree. On the same archived contracts, with the raw reader files unchanged, the normalized score is **5/9**. Controls no longer agree: `written instruction` against `rate limit instruction`, and `price per request` against `charge per request`. The raw score stays **5/9**.

**Result for this case after run 3: the readers still do not recover the same contract (raw 5/9; normalized 6/9 as recorded on 10 Dec 2026, 5/9 under the corrected comparator).** The remaining disagreements mix wording (units), a completeness difference (the team as an outside option) and a substantive difference (when the agents choose). They are not shown to be true ambiguities in Anthropic's text. Wording, an omitted party and unchecked observations are kept separate above. The two-reader part of test 1 therefore still fails on this case. The no-default part holds. One case and two readers per run are a demonstration, not a rate of agreement. The tolerance cannot settle whether two differently split observation lists mean the same thing. That needs a fixed observation checklist in the schema or a human check.

## What this does not cover

The protocol makes disagreement visible and stops defaults. It does not make a vague description precise, and it does not check that a contract matches the real system. That needs measurement (acceptance test 5, `tools/model_error.py`) and a deployment test (acceptance test 7, open). In the raw score, two wordings of the same thing count as a disagreement. The normalized score reduces this for free text only, and it was tuned on earlier runs (see "Scores").
