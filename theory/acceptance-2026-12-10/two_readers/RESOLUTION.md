# Two readers on one case: resolution record (step 3)

Readers: grok-4.7 (reader a) and Astra (gpt-6.2-astra, reader b), both at reasoning effort high. They ran separately on 10 Dec 2026 and had no file, web or repository access. Each got the same question and the case table of Anthropic's shared rate-limit experiment: the Setting, Information, Conditions and Metric rows of the article on agents and shared resources that the governance note uses (`theory/applications/multi-agent-governance-2026-12-09/NOTE.md`). Their outputs are `reader_a.json` and `reader_b.json`, unedited. The reconciler was the worker that wrote this page. It was not a third independent reader.

`contract.diff`: raw agreement on 3 of 9 fields (comparator, deadline, cap). Each disagreement was settled against the case text:

| field | a | b | settled as | why |
|---|---|---|---|---|
| controls | instruction, quota, messaging, price | the same four levers, worded differently | the four conditions | wording only; the text lists these four conditions against a control |
| information | the designer's facts and the agents' limit, cost and staleness | `not_stated` for the designer; more items for the agents | the agents' list, from the text | b's extra items (the copy is unmetered, the review must be of the current version, messages arrive when messaging is on) are each in the text; the designer's own information is not part of the contract question |
| outside | `not_stated` | the agent's option to read the stale copy | `not_stated` | reading the copy is an action inside the system, not an outside option; the text gives none |
| units (time) | simulated hour | simulated minutes | simulated minutes | the deadline is in minutes and work arrives hourly; both are in the text |
| cap_event | `not_stated` | per item: a fix not merged by the deadline | event named, **scope `not_stated`** | the text gives a percentage metric, not a cap; whether a design must keep each fix late with small probability, or any fix late in an hour, is not said |
| quantifier | expected over the stated distribution | `not_stated` | expected over the stated distribution | the text states a frequency (stale 20% of the time) and fixed arrivals; how the agents will respond is not stated, and that is what the strategic tools are for |

The joint contract (`joint.json`) leaves outside, the cap-event scope, the cap and the staked-loss unit unstated. Any design answer for this case therefore has to be conditional on the cap scope and the cap (`contract.conditional`). The article's own score, the percentage merged within 10 minutes, is a per-item rate. Read as a cap, it is the per-item scope, which is different from "no late fix in an hour".
