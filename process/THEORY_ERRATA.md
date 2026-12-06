# THEORY.md errata (the file is frozen and is not edited)

*Wednesday 2 December 2026 (America/New_York). `THEORY.md` is a frozen archive: `tools/verify_locks.py` fails if its blob changes (`process/LOCKED_BLOBS.txt`), and only Chad can authorize a change to the frozen row; none is planned ([LOCK-V1.5, unranked register](../README.md#open-not-ranked)). This page records, beside it and without editing it, what is stale in it. It changes no claim, status or proof.*

## 1. Which file governs

`THEORY.md:3` says "This file is the one canonical statement of the theory; where anything else in the repository disagrees, this file governs." That sentence is stale (v2.4 wording). **`CORE.md` governs the cost and the argument, and the headline ledger in `measurement/CLAIM_MAP_v2.md` governs statuses** (`CORE.md:15`; the [theory index](../theory/README.md); `process/FAILURES.md` row `T40-STALE-1`, 27 November 2026: "CORE governs the cost, the heat display is adopted, THEORY.md is a frozen archive"). Where `THEORY.md` and `CORE.md` disagree, read `CORE.md`; the main case is §3, which still prints the five-term sum (`CORE.md:15`, §1). The line 3 pointer "`measurement/CLAIM_MAP_v2.md` (v2.89)" is also a version as of freeze; the ledger is live.

## 2. A clause the ledger marks false

`THEORY.md:179` (CX2) says parts merge iff the price-of-anarchy gap exceeds \(J_{\mathrm{coupling}}\). It is labeled a conjecture there. Ledger row **SWARM-MERGE** has status `false` for the unqualified clause (false as stated in class MG: with public reads and no member holding more than half the stake no merger is stable against a member leaving; with excludable reads a gap above the coupling can leave the core empty), an open miss with excludability and sub-coalitions deciding. Read the clause as: **false as stated; see SWARM-MERGE.** The "proved half" and the class results (a)–(c) in the same bullet keep their own ledger rows.

## 3. Pointers that moved (the 27 November layout move)

Each path below is named in `THEORY.md` at the lines shown and is not at that path in the tree. `tools/movemap.py` maps old to new; every one but `reference/THEORY_v2.0.md` resolves to a tracked file.

| path in THEORY.md | lines | where it is now |
|---|---|---|
| `figures/face.png` | 65 | `records/figures/face.png` |
| `figures/face_collapse.png` | 67 | `records/figures/face_collapse.png` |
| `figures/face_map.py` | 495, 517, 569, 571 | `records/figures/face_map.py` |
| `figures/face_placements.md` | 59, 59, 67 | `records/figures/face_placements.md` |
| `figures/face_subadd.py` | 67, 511, 583 | `records/figures/face_subadd.py` |
| `figures/face_systems.py` | 59 | `records/figures/face_systems.py` |
| `prereg/ROBUST-SLACK/PREREG.md` | 590 | `records/prereg/ROBUST-SLACK/PREREG.md` |
| `reference/THEORY_v1.4.29.md` | 348, 554, 577, 600 | `records/reference/THEORY_v1.4.29.md` |
| `reference/THEORY_v2.0.md` | 3 | not in the tree; permalink `https://github.com/Chad-Mitchell/theory-of-adaptive-organization/blob/1eed183f3888e8e3eead5956bbf1e8cb4233510a/reference/THEORY_v2.0.md` |
| `reviews/audit_2026-11-19/AUDIT.md` | 580, 581, 582 | `records/reviews/audit_2026-11-19/AUDIT.md` |
| `reviews/coadaptation_2026-11-21/REVIEW.md` | 179 | `records/reviews/coadaptation_2026-11-21/REVIEW.md` |
| `reviews/master-equation_2026-11-19/REVIEW.md` | 424, 579 | `records/reviews/master-equation_2026-11-19/REVIEW.md` |
| `reviews/night1/formal/AXIOMS.md` | 39 | `theory/axioms/AXIOMS.md` |
| `reviews/night1/formal/THEOREMS.md` | 330, 358, 535, 574 | `theory/axioms/THEOREMS.md` |
| `reviews/night1/formal/checks/s5_phase.py` | 330, 535 | `theory/axioms/checks/s5_phase.py` |
| `reviews/night2/N12_REFEREE.md` | 364, 539 | `records/reviews/night2/N12_REFEREE.md` |
| `theory/BOOKENDS.md` | 552 | `records/theory-history/BOOKENDS.md` |
| `theory/GENERAL_THEOREM.md` | 240, 267, 332, 398, 400, 404 … | `records/theory-history/GENERAL_THEOREM.md` |
| `theory/SWARM_RULE_2026-11-23.md` | 119 | `theory/swarm/SWARM_RULE.md` |

Paths of `theory/` files that moved again on 2 December 2026 (physics cluster, litmap, four application notes) resolve through `archive/MOVES.tsv`; see `archive/INDEX.md`.
