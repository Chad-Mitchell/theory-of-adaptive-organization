# Acceptance test 1: the design contract, two independent readers, and no silent defaults (10 Dec 2026)

**The plain version.** Before the math can say anything about a real system, someone has to write down what the designer can change, who sees what when, what counts as failure, by when, and how much failure is acceptable. Two people reading the same description should write down the same thing. Where they don't, or where the description is silent, the answer has to say "this depends on X" or "not decided", not quietly pick a value. This page sets that procedure, checks it with code, and runs it once on a real case.

The theory already says that these inputs come from outside the math (`README.md:17`; `CORE.md:189`). Acceptance test 1 asks for a protocol that recovers them reproducibly, and for a missing input to produce a conditional, set-valued or undetermined result.

## The contract

`tools/contract.py` fixes nine fields: what the designer controls, what each choice point observes, outside options, the comparator, units, the deadline, the cap event (with an enumerated **scope**: per item, any in a window, ever by the horizon, none), the cap, and the quantifier over the world's responses. Every field is required. `not_stated` is an allowed value and means the case does not determine that field. The fields whose meaning changes answers are enumerated, so two readers cannot agree on words and disagree on meaning there.

## The protocol

1. Two readers each get the same case text and the same question, and nothing else: no shared notes and no repository. Each fills the nine fields, writing `not_stated` where the text is silent.
2. `contract.diff(a, b)` compares the two field by field. Lists and maps are compared as sets after normalization, and the tool reports what only one reader has.
3. Each disagreement is settled by quoting the case text. A field the text does not settle becomes `not_stated` in the joint contract, with the readers' candidate values kept.
4. `contract.conditional(calc, contract, candidates)` runs the calculation once for every candidate value of the missing fields. It returns **determined** if every candidate gives the same decision, **conditional**, with the answer for each candidate, if they differ, and **undetermined** if a missing field has no candidate set. It never fills a default. "Undetermined" is not "infeasible": a candidate under which no design meets the cap is reported as that candidate's answer.

The test passes for a case when the readers' contracts agree after step 3, and every field still missing is carried through step 4.

## Code checks (`tools/test_contract.py`)

The worked example is the one in the aim check: "99% of merges on time" against "at most a 1% chance of any late merge in a day". There are two merges a day. Design *pair* (charge 2) makes both late together on a bad day, with probability 1/100. Design *split* (charge 1) makes each one late independently, with probability 1/100. Both have a per-item lateness of 1/100. The chance of any late merge in a day is 1/100 for *pair* and 199/10000 for *split*. With a cap of 1/100:

| cap-event scope | decision | value |
|---|---|---|
| per item ("99% on time") | split | 1 |
| any late merge in the day | pair | 2 |
| `not_stated`, no candidates | **undetermined** (missing: cap_event) | — |
| `not_stated`, both candidates | **conditional**: split / pair | — |

A missing cap is **determined** when every candidate gives the same decision: caps of 1/50 and 1/20 both give split. It is **conditional** when the candidates straddle the design's risk: 1/100 and 1/20. A candidate cap below every design's risk is reported as infeasible for that candidate. The tests also refuse a contract with a missing key, an unknown enumerated value or a cap outside \([0,1]\), and check that `diff` finds exactly the fields that differ.

## One real run

The protocol was run once, on 10 Dec 2026, on the case table of Anthropic's shared rate-limit experiment (the case behind `theory/applications/multi-agent-governance-2026-12-09/NOTE.md`). The readers were grok-4.7 and Astra, run separately with no file or web access. Their raw contracts agreed on 3 of the 9 fields: comparator, deadline (10 simulated minutes) and cap (`not_stated`). Of the six disagreements, three were wording or completeness, settled by quoting the text: controls, information and the time unit. Three were substantive. The text does not settle them, so they stay open in the joint contract.

- **Outside options.** One reader called reading the stale copy an outside option. It is an action inside the system.
- **The cap event's scope.** The article reports a percentage of fixes merged within 10 minutes, a per-item rate. It does not say whether a design must keep each fix's chance of being late small, or the chance of any late fix in an hour.
- **The quantifier.** This was settled as expected value over the stated 20% staleness.

The joint contract leaves the outside option, the cap scope, the cap and the staked-loss unit unstated, so any design answer for this case is conditional on the cap scope and the cap. Record: `two_readers/RESOLUTION.md`, with both raw contracts unedited. The reconciler was the worker that wrote this page, not a third independent reader. One case and two readers are a demonstration, not a rate of agreement.

## What this does not cover

The protocol makes disagreement visible and stops defaults. It does not make a vague description precise, and it does not check that the agreed contract matches the real system. That needs measurement (acceptance test 5, `tools/model_error.py`) and a deployment test (acceptance test 7, open). The free-text parts of a field are compared literally after normalization. Two wordings of the same thing show up as a disagreement for the readers to settle in step 3, not as agreement.
