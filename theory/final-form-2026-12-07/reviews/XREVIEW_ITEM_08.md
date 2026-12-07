Status: finished

Result: **PASS WITH FIXES**

The rewrite does the job in Ace's judgment: one comparison, a finite design theorem with its boundary, drifting worlds, the five terms and the cap, a Carnot-style scope audit, selection kept as a hypothesis, and the journal marked optional. The failures below are specific sentences, two broken anchors, two proved results with no pointer, and banned words on added lines.

## Locks

- `README.md:7`, `CORE.md:7`, `old/README.md:7`, and `old/CORE.md:7` are the same 107 bytes.
- `THEORY.md` is byte-identical to fresh main. `records/` is byte-identical.
- `archive/applications/UFR_FORGETTING_2026-11-24.md` is byte-identical. The locked prediction block is lines 26–80, with the SHA-256 still at line 82. It is not edited and not scored. CORE and the README say so.

## Tests (run in `new/`; bytecode caches removed)

| Command | Result |
|---|---|
| `python3 tools/check_consistency.py` | PASS (0 FAIL). Advisory only: README 1279 words, THEORY main text 11730 words. |
| `python3 tools/check_claims.py` | PASS. Front-page scope labels match the headline ledger. |
| `python3 tools/banned_words.py` | PARTIAL, exit 2. This tree is not a git checkout, so the added-line scan could not see `origin/main`. |
| `python3 tools/facts.py --check` | PASS. |
| `python3 tools/check_post_links.py` | PASS (1156 files). |

A manual added-line scan (`xreview_code/check_links_and_words.py`, importing `banned_words.py`) finds words that scan would fail. None of them are on `README.md`, `CORE.md`, or `NOTE.md`. They are on the new item notes and their reviews. See fix 8.

## Links

Relative links and `file:line` cites in `README.md`, `CORE.md`, and `NOTE.md` resolve, except:

- `CORE.md:13` and `NOTE.md:15` point at `#theorem-u--complete-policy-replacement`. The heading `## Theorem U — complete-policy replacement` slugs to `#theorem-u-complete-policy-replacement` (one hyphen; the em dash is dropped and the spaces collapse). The explicit id next to the proof is `#theorem-u`. The double hyphen matches neither.
- Directory links (`archive/physics-tabled/`, `final-form-2026-12-07/reviews/`, `final-form-2026-12-07/code/`) are real directories. `figures/judgment_floor.png` exists.
- Design figures in CORE and NOTE match `theory/final-form-2026-12-07/code/design.out`: 529 placements, deterministic cost `19/32`, lottery charge `27/64`, loss and risk `1/16`, total `31/64`, about `0.663` bits, program floor about `0.1243`. The ring's 30 and 64 match `theory/oph-bridge-2026-12-05/NOTE.md:17`.

## Human layer (`README.md:1–19`)

A first-time reader can say what this is, the one idea, what to do with it, what is proved, and what is open.

- Line 5 is the idea: act before the outcome is known, and pick the plan with the lowest average cost of work plus mistakes, inside a ruin limit. It is not a caveat.
- Viability is that last clause, and again at `CORE.md:13` ("Survival admits designs; it does not rank the survivors"). It is not the title and not the first sentence. The old opening "Viability is the boundary" was moved here on purpose.
- The journal comparison is not in the two-minute text. `README.md:57` and `CORE.md:163` mark it optional, unrun, and off the critical path. That supersedes old `README.md:48`, which called the journal the first test. The reason is Ace's item 6, recorded as `CRITICAL-PATH-1` in `process/FAILURES.md`.
- Line 7 is the locked hypothesis. Line 17 is the plain sharpening and the later test (a preset margin, independently measured costs, a named rival). The full sharpening, qualification, and scoring rule are `CORE.md:124–132`, status CONJECTURE, matching ledger row HYP-METERED.

Two wording fixes are required (1 and 2 below). Otherwise the opening is plain. "PROVED-IN-CLASS" is a label, not a hedge.

## CORE order, size, coherence

`CORE.md` is 36262 bytes, under 40 KB. The sections run in the order Ace asked:

1. Theorem U, the one comparison
2. Theorem D, then the bit floor and the technology curve, including nonattainment
3. Memory, sensing, sharing, layers, hierarchy, holographic storage, splitting, probing, survival-as-loss
4. Dynamic worlds, misses, forgetting, steering versus settling
5. Theorem E and Theorem Pε
6. Which assumptions travel
7. Selection, copying, origin of life
8. Records and physics, marked optional
9. What remains

Old anchors still work (`#structure`, `#6-the-hypothesis-and-how-a-miss-is-read`, `#5-the-evolutionary-route`, `#7-what-remains`), so existing links do not break when the section numbers change.

No contradiction between the infimum (U), attainment on a finite nonempty menu (D), and the open menu of machines costing `1/n`. H4 is a change of task. The currency cap is a constraint. The journal does not test U, D, or the hypothesis. The second bold "Sensing" at `CORE.md:59` is the heat bound, not the purchase test at line 55. Retitle it. That is editorial, not a false claim.

## Status words

`process/VOCABULARY.md` names DECIDED, PROVED (in-model), KNOWN, CONJECTURE, OPEN, INTERPRETATION, FAILS, SIM-FAIL, and the gate words, and it points scope words at the claim-map header: GENERAL, WORKED-CLASS-ONLY, SYNTHESIS, CONJECTURE. `CORE.md`'s own status section defines PROVED as proved inside the stated model.

PROVED-IN-CLASS, used throughout old and new CORE, is that prose form. It is not stronger than proved-in-model. Where a new sentence uses it, the ledger row is proved-in-model (FINAL-D, FINAL-E, CAP-DUAL, T11-DRIFT, CL11-MOBILITY, UFR-INTERFERENCE, UFR-SWITCH, UFR-REFRESH, DYNAMIC-REGIME). FAILS on the unconditional ruin claim matches T11-RUIN, whose ledger status is false. OPEN and CONJECTURE are not upgraded.

`NOTE.md:56` defines FULLY GENERAL and RESTRICTS THE CLASS for the assumption audit Ace asked for. They are not ledger statuses and they are not in the vocabulary. Each row is tied to the sentence it governs. They do not turn a worked-class theorem into a theorem for every build.

`check_claims.py` accepts the README result labels, including the split on the priced sum: grouping charges once is general; fixed prices still need the representation axioms.

## Faithfulness

Checked against the five items, their reviews, fresh main, and `measurement/CLAIM_MAP_v2.md`. These sentences are off. Everything else sampled (Theorem U's strict replacement, Theorem D's finite rational certificate, the two-row public lottery, the blind interior-mean Lean scope, the two-dollar versus one-minute bits, the half-and-half ruin mixture, the three forgetting reductions, Pε including the safest cap, and the ring tie) matches its source at the same or a weaker status.

1. **OVERCLAIMED. `README.md:15`.** "The task puts a lower bound on the bits; the technology sets their cost." PRICE-DERIVED and COST-CURVE (`CORE.md:41`) are lower bounds. A constant price per bit is false (PRICE-CONST): the same two bits can cost one minute each and one then two dollars. Fix: "The task puts a lower bound on the bits. The technology puts a lower bound on what those bits cost, and that bound need not be one price per bit."

2. **UNDERCLAIMED. `CORE.md:63` and `NOTE.md:44`.** Both say that above the shared onset the optimized total is smaller, and that heat at the two optima can rank the other way. The second half is the right correction (item 1's counterexample: heats `1 > 2(√2−1)`, totals `3 < 4√2−2`). The first half drops the other half of T42: optimized totals tie at or below onset. Fix: "Optimized totals tie at or below the shared onset; above it the shared total is smaller. Heat at the two different optima need not have that order."

3. **UNDERCLAIMED. `CORE.md:138`.** "fixed nonnegative growth prices require constant nonpositive unit effects." `theory/one-objective-2026-12-05/NOTE.md:13` is an iff, and the differences identify the prices. Fix: "fixed nonnegative growth prices exist and are identified if and only if each named operation has a constant nonpositive unit effect on mean log offspring across loads, responses and regimes."

4. **UNDERCLAIMED, and a locked negative dropped. `CORE.md:102`.** "It is not a term-by-term derivation of E or of the physical frontier." That does not say what old `CORE.md:27` said and what is still true: IP5, the claim that the five-term master equation is the physical frontier, is false (`theory/unified-2026-12-05/COMPANION.md:9`). The old pointer to `#cost-accounts` is gone. Item 4 links that section; CORE does not. Fix: name IP5 as false and link `theory/unified-2026-12-05/COMPANION.md#cost-accounts`.

Not listed as wrong: `README.md:11` matches FINAL-D (a cheapest plan or an infeasibility certificate on a finite rational problem). `README.md:13` describes the public lottery's two branches, not a second theorem. `README.md:66`, `:67`, `:76`, and `:81` split a proved special case from an open remainder in the way the new ledger rows do (CL11-MOBILITY, the simultaneous-reply cycle, T11-DRIFT / T11-RUIN, UFR-INTERFERENCE / UFR-SWITCH / UFR-REFRESH). UFR-GAPS itself stays open, and the locked prediction stays unscored.

## Nothing lost

Kept or moved, with a place to read them:

- Hypothesis sentence, byte-locked.
- Viability does not rank survivors: `README.md:5`, `CORE.md:13`, and the copying theorem summarized at `CORE.md:138` with a pointer to `theory/one-objective-2026-12-05/NOTE.md` (almost-sure log-abundance rate at line 7; stepping-stone at line 9).
- Bit floor, technology curve, Landauer versus tracking heat: `CORE.md:39–43`.
- Heat, sensors, split, pool, hierarchy (six versus eight edge bits), swarm stay, nesting, T47, Moran bridge, four selection conditions, field gen-block, N28, both open misses, quantum readout, Sierpiński failure: still in CORE, usually shorter, with the old source linked or the new item linked.
- Diagnostic threshold 1/4: not restated. Path is `CORE.md:90` → `ITEM_01_unifier.md#learning-repair` → `theory/open-items-2026-12-05/NOTE.md:90`.
- Nesting slope −0.480: not restated. It is still `theory/nesting-2026-11-28/NESTING.md:92` and `:190`. `CORE.md:171` links that file.
- Class-result list on the README: same rows and scope labels; the priced-sum sentence is tightened, not widened.
- Ranked-gap ids, parked rows, and the unranked ids are all still in the README tables. CL11, CX2-SETTLE, T11, and UFR-GAPS were rewritten to the new split of proved case versus open remainder. That matches the ledger. It is not a deletion.

Dropped without a pointer from README, CORE, or NOTE:

- **CT30, the ant-trail comparison.** Old `README.md:11` and old `CORE.md:71`. Proved in class at `theory/unified-2026-12-05/COMPANION.md:106` (`#swarm-incentives-and-applications`): for independent noisy trails, local updates match the central filter; trail-following that changes the observations can break that. The new pages never name it. `theory/README.md:15` links the companion as a whole, not this section.
- **Remember-now cache, costs 7, 8, and 9.** Old `CORE.md:73`, status PROVED-IN-CLASS. Still at `theory/open-items-2026-12-05/NOTE.md:74` under H2. CORE's hierarchy link goes to `#g2-nested-records-an-exact-cut-by-cut-construction`, which is the six-versus-eight edge-bit tree, not this menu.

## Required fixes

1. `README.md:15` — Stop saying the technology sets the cost. Say it sets a lower bound, and that one price per bit need not be sharp.
2. `README.md:11` — Replace "rational inputs" with plain words: a finite problem whose numbers are exact fractions. The proved claim stays the same.
3. `CORE.md:13` and `NOTE.md:15` — Point the Theorem U link at `#theorem-u` (or the one-hyphen heading slug `#theorem-u-complete-policy-replacement`).
4. `CORE.md:102` — State that IP5 is false, and link `theory/unified-2026-12-05/COMPANION.md#cost-accounts`.
5. `CORE.md:138` — Restore the iff: the constant nonpositive unit effects exist, and they identify the prices.
6. `CORE.md:63` and `NOTE.md:44` — Add that optimized totals tie at or below the shared onset.
7. `CORE.md` section 3 — Add a pointer for CT30 to `theory/unified-2026-12-05/COMPANION.md#swarm-incentives-and-applications`, and a pointer for the 7/8/9 cache to `theory/open-items-2026-12-05/NOTE.md#h2-a-reusable-record-or-a-rebuild-on-demand`.
8. Added lines that `banned_words.py` will reject once this tree is diffed against `origin/main`. `README.md`, `CORE.md`, and `NOTE.md` are clean. The new notes are not. "Law" is used for a probability law, which vocabulary section 10 allows only in the hypothesis sentence or a prior-art or physics name. Also banned: "killing", "bill", "bills", "result".
   - `theory/final-form-2026-12-07/ITEM_01_unifier.md:22`
   - `theory/final-form-2026-12-07/ITEM_02_design.md:18`, `:21`, `:22`, `:58`, `:70`, `:72`, `:74`
   - `theory/final-form-2026-12-07/ITEM_03_dynamic.md:21` (law and killing), `:41`, `:49`, `:69`, `:78`
   - `theory/final-form-2026-12-07/ITEM_04_terms_cap.md:21`, `:31`, `:42`
   - `theory/final-form-2026-12-07/ITEM_05_generality.md:8`, `:23` (bills), `:36`, `:37`, `:38`, `:68` (bill), `:72`, `:91`
   - `reviews/XREVIEW_ITEM_01.md:7`, `XREVIEW_ITEM_02.md:5`, `XREVIEW_ITEM_03.md:7` and `:88` and `:107`, `XREVIEW_ITEM_04.md:26`, `XREVIEW_ITEM_05.md:5`, `:41`, `:69`, `:70` (result, kill, killing, bill, bills)

Say "distribution" or "kernel" instead of "law", "cost" instead of "bill", and "absorption" or "stopping" instead of "killing". In the reviews, say "outcome" instead of "result".
