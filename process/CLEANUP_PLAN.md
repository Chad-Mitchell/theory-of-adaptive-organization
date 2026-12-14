# Cleanup plan (proposal only)

*14 December 2026. Census of commit `e64b2cb7d359201607993e430c584d71c8001fa1`. This file proposes cuts. It does not move or remove any other file.*

Nothing in this proposal has been applied. A later pull request may apply one batch, and only that batch. Batches do not depend on each other except where a batch says so.

The two Zenodo papers (papers/) are the heat cost of tracking a binary world through a noisy sensor. The ideas in section 4 are not in those papers. They stay.

## How the census was made

Tracked files only (`git ls-files`): 4497 files, 135.43 MB, 0 untracked files. Sizes are byte sizes on disk. A "mention" is the folder path, or a file's path or basename, occurring in another text file (`.md`, `.py`, `.sh`, `.txt`, `.lean`, `.tex`). The merge gate's own list is `tools/premerge_checks.txt` (gate, lock check, consistency, facts, figures, post links). `tools/premerge.sh` also runs every `tools/test_*.py`. Those tests name theory scripts by path; that path list is the import graph that matters here. `tools/check_all.sh --full` adds the Lean build. Quick mode does not.

Hash locks were parsed from every `*.sha256`, `SHA256SUMS*`, and `LOCK*` file (966 paths). `process/LOCKED_BLOBS.txt` pins `THEORY.md`. `tools/gate.py` names nineteen scored folders in `OLD_ORDER`. Renaming one of those folders drops it out of that list, and the stricter prediction-before-result rule then usually fails. Those folders are not move candidates unless the same commit updates `OLD_ORDER`.

A file is a generated-dump candidate only when all of the following hold: its extension is `.out`, `.log`, `.stdout`, `.err`, `.json`, or `.jsonl`; no other text file contains its path or its basename; it is not hash-locked; it is not under `records/reviews/night2/SELF` (that folder is in `OLD_ORDER`); and it does not sit in a folder that contains a `PREREG*.md`. Captured stdout of a script that the note names only as "a `.out` file" qualifies. The script stays.

## 1. Inventory

### Top-level folders

| Folder | Files | MB | What it is |
|---|---:|---:|---|
| `records/` | 2561 | 104.85 | Frozen runs, preregistrations, reviews, one sealed notes snapshot |
| `theory/` | 1170 | 16.85 | Live arguments, proofs, and the check scripts beside them |
| `archive/` | 409 | 5.89 | Investigations already parked; they do not govern current claims |
| `measurement/` | 36 | 2.36 | Claim ledger, protocol, estimators |
| `papers/` | 38 | 1.79 | Two standalone papers, sources, and their verifiers |
| `formal/` | 107 | 1.25 | Lean proofs under `formal/lean/` |
| `tools/` | 149 | 1.07 | Gate, solvers, and `tools/test_*.py` |
| `figures/` | 9 | 0.79 | Front-page figures rebuilt by `tools/check_figures.py` |
| `process/` | 10 | 0.32 | Process rules, miss log, lock errata (9 files before this plan) |
| root files | 8 | 0.26 | `README.md`, `CORE.md`, `THEORY.md`, `REPRODUCE.md`, license, requirements |
| **total** | **4497** | **135.43** | |

Extensions, whole tree: `.py` 1145, `.md` 927, `.out` 673, `.json` 634, `.log` 302, `.csv` 238, `.txt` 196, `.lean` 103, `.sha256` 63, `.stdout` 60, plus smaller types (`.pdf` 4, `.tex` 2, both under papers).

Where the bytes actually sit:

| Group | Files | MB |
|---|---:|---:|
| `records/tests/` | 1040 | 52.15 |
| `records/notes/` | 573 | 17.68 |
| `records/prereg/` | 55 | 13.75 |
| `records/reviews/` | 822 | 10.77 |
| `records/figures/` | 25 | 5.79 |
| `archive/physics-tabled/` | 385 | 5.52 |
| `records/night2/` | 30 | 4.04 |
| `theory/keystone_checks/` | 50 | 3.07 |
| `theory/speed-cost-2026-11-27/` | 31 | 1.93 |
| `measurement/estimators/` | 27 | 1.49 |
| `theory/bicausal-delay-2026-11-29/` | 39 | 1.43 |
| `formal/lean/` | 107 | 1.25 |
| `papers/paper2/` | 24 | 1.16 |

Inside `records/tests/`, the large scored runs are `EVO1` (292 files, 10.20 MB), `MATCH1` (159, 2.86 MB), `LFK_SPF` (86), `KERNEL_MEASURE` (80), `SG_RANK` (43), `DECISIVE` (38), `F1` (36, 6.60 MB), `LEARNSIM` (35), `COLLAPSE1` (33), `C3` (28). `CORE.md` cites `records/tests/EVO1/` and `records/tests/DIR1/`. Several of these folders are in `OLD_ORDER`.

Inside `records/reviews/`, `night2/` is 545 of the 822 files (175 `.py`, 131 `.out`, 130 `.json`, 67 `.md`). The ledger names 44 paths there, which cover 96 files by prefix. `SELF/` is 10 files and is in `OLD_ORDER`. The other 439 files are outside every ledger path.

`records/notes/` is one snapshot. `records/notes/rnd-2026-11-26/MANIFEST.md` says 535 files were copied byte for byte on 26 November 2026, with a later folder `rnd-2026-11-26-late/`. 564 of the 573 files are named by a hash lock. The ledger names three paths in that tree.

`archive/physics-tabled/` is the 2 December park of gravity, quantum, cosmology, and record-cost work (169 files in `record-cost-2026-11-25/` alone). `archive/INDEX.md` is the move map. Tests under `archive/physics-tabled/tools/` are not run by `tools/premerge.sh`.

Every second-level group is in section 3.

## 2. Classification rules

| Class | Meaning used here |
|---|---|
| KEEP-CORE | A current claim, a proof a current page cites (often by line), a check the gate runs, a frozen scored run, or a lock the gate verifies. |
| MERGE | The bytes already live at another path. Name that path. Do not merge a note whose lines are cited. |
| ARCHIVE | Historical only. Destination is one existing tree, `archive/`, by `git mv`, with ledger and lock paths updated in the same commit. |
| DELETE | Unnamed generated output, or a byte-identical extra copy, and not hash-locked, not under `SELF/`, not in a preregistered folder. |

Line cites are the constraint that protects the proofs. `theory/unified-2026-12-05/COMPANION.md` and `CORE.md` cite notes by path and line number. Moving those files breaks the cite. They are KEEP-CORE at their current paths. A later rewrite could move them only by editing every cite in the same commit. That rewrite is not one of the batches below.

`tools/gate.py` refuses a `PREREG*.md` that changes after the folder's results, and it refuses deleting a preregistration after results exist. No batch deletes a `PREREG*.md` or a `RESULTS*.md`.

## 3. Every second-level group

KEEP-CORE unless the class column says otherwise. Evidence for the KEEP-CORE theory groups is one sentence: each is named from `README.md`, `CORE.md`, `theory/README.md`, `theory/unified-2026-12-05/COMPANION.md`, `measurement/CLAIM_MAP_v2.md`, or a file under `tools/` that the gate runs, or it is the check directory of such a note. Relative links from `theory/README.md` count (for example `theory/model-error-deadline-2026-12-09/`). The 57 loose notes in `theory/(files)` were checked one by one: 55 are named from those pages, `theory/CLOCK_TERM_2026-11-23.md` is named from `process/PROCESS.md`, and `theory/CROSS_FIELD_MAP_2026-11-21.md` is named from `tools/test_cross_field_map.py`.

Folders with a DELETE subset stay KEEP-CORE. Only the unnamed dumps inside them are cut, and only in the batch named.

| Group | Files | MB | Class | Evidence |
|---|---:|---:|---|---|
| `(root files)` | 8 | 0.26 | KEEP-CORE | `README.md`, `CORE.md`, frozen `THEORY.md`, `REPRODUCE.md`. `tools/gate.py` checks the hypothesis line in `README.md` and `CORE.md`. |
| `archive/(files)` | 2 | 0.07 | ARCHIVE | `archive/INDEX.md` and `archive/MOVES.tsv`. Already the archive. |
| `archive/applications` | 7 | 0.13 | ARCHIVE | Dated case pages. `theory/applications/README.md` says they are superseded by that page. |
| `archive/litmap` | 15 | 0.17 | ARCHIVE | Dated literature map. Current prior art is `measurement/PRIOR_ART.md`. |
| `archive/physics-tabled` | 385 | 5.52 | ARCHIVE | Parked 2 December 2026. README points here and says it stays archived. Canonical home of the 13 duplicate bytes in batch 5. |
| `figures/(files)` | 9 | 0.79 | KEEP-CORE | `tools/check_figures.py` rebuilds the front-page figures. |
| `formal/lean` | 107 | 1.25 | KEEP-CORE | `formal/lean/README.md`. `CORE.md` cites Lean files by path. Full gate builds them via `tools/test_lean.py`. |
| `measurement/(files)` | 6 | 0.86 | KEEP-CORE | `measurement/CLAIM_MAP_v2.md` governs claim status (`README.md` table). `FRAMEWORK.md` is the test protocol. |
| `measurement/checks` | 2 | 0.00 | KEEP-CORE | Batch 1 deletes `kappa_rank_gradient.out` only. Any script beside it stays. |
| `measurement/estimators` | 27 | 1.49 | KEEP-CORE | In `OLD_ORDER`. Do not rename. |
| `measurement/layer_count` | 1 | 0.00 | KEEP-CORE | `measurement/LAYER_COUNT_RULE.md` writes `RESULTS.json` here. A 21 November confirm reran `tools/layer_count_rule.py` against it. |
| `papers/(files)` | 1 | 0.00 | KEEP-CORE | `papers/README.md`. |
| `papers/paper1` | 13 | 0.63 | KEEP-CORE | Zenodo paper, LaTeX, PDF, `verify_paper.py`. Not part of the quick gate; still the published record. |
| `papers/paper2` | 24 | 1.16 | KEEP-CORE | Same, `verify_paper2.py`. Builds on paper 1. |
| `process/(files)` | 9 | 0.31 | KEEP-CORE | `process/PROCESS.md` is the rulebook `tools/check_consistency.py` reads. This plan is a tenth file and is not a source of claims. |
| `process/misses` | 1 | 0.01 | KEEP-CORE | Dated miss note. |
| `records/(files)` | 1 | 0.00 | KEEP-CORE | `records/README.md`. |
| `records/figures` | 25 | 5.79 | KEEP-CORE | Historical figure views. Companion cites `records/figures/face.png`. |
| `records/night2` | 30 | 4.04 | KEEP-CORE | Ledger rows N14–N15 cite `records/night2/GITHUB/RESULTS.md`. `process/LOCK_ERRATA.md` pins `records/night2/GITHUB/code/pull.py`. |
| `records/notes` | 573 | 17.68 | ARCHIVE | Batch 3 moves the sealed snapshot to `archive/rnd-2026-11-26/`. Not a DELETE: 564 files are hash-locked, and the manifest says the copy is byte for byte. |
| `records/prereg` | 55 | 13.75 | KEEP-CORE | Preregistrations and their data. `WIKIDATA-BAND` is in `OLD_ORDER`. |
| `records/reference` | 1 | 0.20 | KEEP-CORE | Frozen earlier theory text. `process/PROCESS.md` says dated records keep their wording. |
| `records/reviews` | 822 | 10.77 | KEEP-CORE | Ledger cites reviews, including 44 night2 paths. Batch 2 deletes 125 unnamed unlocked dumps under `records/reviews/night2/`. Batch 4 may move the 439 files the ledger does not name. |
| `records/tests` | 1040 | 52.15 | KEEP-CORE | Frozen scored runs. `CORE.md` cites EVO1 and DIR1. Several folders are in `OLD_ORDER`. Bulk csv and json are the run record, not scratch. |
| `records/theory-history` | 14 | 0.47 | KEEP-CORE | `CORE.md` cites `records/theory-history/BOOKENDS.md` by line for the record-versus-model test and for N28. |
| `theory/(files)` | 57 | 1.66 | KEEP-CORE | Loose proof notes. Companion and `CORE.md` cite them by line. List in section 2. Do not merge them into the companion: the companion cites the lines, it does not replace them. |
| `theory/acceptance-2026-12-10` | 12 | 0.05 | KEEP-CORE | `theory/README.md`. `tools/test_compilation.py`, `tools/test_contract.py`. |
| `theory/acting-floor-next-2026-12-05` | 1 | 0.01 | KEEP-CORE | `CORE.md` open miss, unrun preregistration. |
| `theory/acting_derivation_checks` | 6 | 0.02 | KEEP-CORE | Check directory for `theory/ACTING_DERIVATION_2026-11-22.md`, which `CORE.md` cites by line. |
| `theory/acting_loop_checks` | 5 | 0.05 | KEEP-CORE | `CORE.md` cites `theory/acting_loop_checks/results.out`. `tools/test_acting_loop_checks.py`. That `.out` is named, so it is not in batch 1. |
| `theory/acting_memory_checks` | 5 | 0.06 | KEEP-CORE | `tools/test_acting_memory_checks.py`. Note cited from `CORE.md`. |
| `theory/actuator-price-chain-2026-11-28` | 63 | 0.16 | KEEP-CORE | Ledger and note. The `checks/run/` json is named by the runner. Not a dump candidate. |
| `theory/antifragile_loop_checks` | 3 | 0.04 | KEEP-CORE | `tools/test_antifragile_loop_checks.py`. |
| `theory/antifragility_checks` | 11 | 0.23 | KEEP-CORE | In `OLD_ORDER`. T50 checks. Do not rename. |
| `theory/applications` | 31 | 0.33 | KEEP-CORE | `README.md` and `theory/README.md`. Live cases, including the repository pipeline and many-party notes. |
| `theory/area_law_probe_checks` | 3 | 0.01 | KEEP-CORE | `tools/test_area_law_probe_checks.py`. |
| `theory/axioms` | 29 | 0.16 | KEEP-CORE | `CORE.md` cites `theory/axioms/THEOREMS.md`. Batch 1 deletes three unnamed `.out` files. |
| `theory/bicausal-2026-11-29` | 32 | 0.09 | KEEP-CORE | README ranked row BICAUSAL points here. Batch 1 deletes four unnamed rival `.out` files. |
| `theory/bicausal-a-2026-11-27` | 19 | 0.08 | KEEP-CORE | Scored route folded into BICAUSAL. Preregistration stays. |
| `theory/bicausal-delay-2026-11-29` | 39 | 1.43 | KEEP-CORE | `archive/INDEX.md` points at `RESULTS.md` for the delay-window score. |
| `theory/bookends_checks` | 2 | 0.00 | KEEP-CORE | Ledger row N33 cites `finite_horizon.out`. `records/theory-history/BOOKENDS.md` names the script. The `.out` is named, so it is not a dump candidate. |
| `theory/boundary-radius-next-2026-12-05` | 1 | 0.00 | KEEP-CORE | `CORE.md` open miss, unrun preregistration. |
| `theory/boundary_checks` | 5 | 0.05 | KEEP-CORE | `tools/test_boundary_sufficiency_checks.py`. |
| `theory/bridge_2026-11-21` | 16 | 0.11 | KEEP-CORE | In `OLD_ORDER`. Companion cites `FLOOR.md`. |
| `theory/chain_diffusion_checks` | 1 | 0.01 | KEEP-CORE | `tools/chain_diffusion_checks.py`. |
| `theory/clock_term_checks` | 16 | 0.04 | KEEP-CORE | `tools/test_clock_term_checks.py`. Batch 1 deletes two unnamed `.out` files. |
| `theory/composite-contest-2026-11-24` | 5 | 0.06 | KEEP-CORE | `process/PROCESS.md` names this folder as a result kept outside `gate.py`'s folder pair. `tools/test_composite_contest_checks.py`. |
| `theory/composite_contest_checks` | 13 | 0.07 | KEEP-CORE | Those checks. Named `.out` files stay. |
| `theory/continuous_a6_checks` | 3 | 0.02 | KEEP-CORE | `tools/test_continuous_a6_checks.py`. |
| `theory/core_checks` | 2 | 0.01 | KEEP-CORE | Batch 1 deletes `core_checks.out` only. |
| `theory/cross_field_checks` | 2 | 0.01 | KEEP-CORE | `tools/test_cross_field_map.py`. |
| `theory/derivation-map-2026-12-09` | 6 | 0.11 | KEEP-CORE | `CORE.md` cites the map for each swarm-rule clause. `tools/test_derive_checks.py`. |
| `theory/design-large-2026-12-08` | 12 | 0.09 | KEEP-CORE | `README.md`, `CORE.md`. Holds `SELECTION_MODULES.md` (section 4). |
| `theory/design-solver-2026-12-08` | 15 | 0.12 | KEEP-CORE | `README.md`, `CORE.md`, `tools/design_solver.py`. |
| `theory/drift_heat_lift_checks` | 2 | 0.01 | KEEP-CORE | `tools/test_drift_heat_lift_checks.py`. |
| `theory/drift_selection_checks` | 1 | 0.00 | KEEP-CORE | `tools/drift_selection_checks.py`. |
| `theory/dynamics_checks` | 17 | 0.04 | KEEP-CORE | Checks for `theory/DYNAMICS.md`. Batch 1 deletes five unnamed `.out` files. |
| `theory/feedback_floor_checks` | 3 | 0.03 | KEEP-CORE | `tools/test_feedback_floor_checks.py`. |
| `theory/final-form-2026-12-07` | 27 | 0.37 | KEEP-CORE | `README.md` sends readers here for theorems U and D. `CORE.md` cites the five items by line. |
| `theory/flux-floor-2026-12-04` | 3 | 0.02 | KEEP-CORE | `theory/README.md`, companion, `tools/test_flux_floor_check.py`. |
| `theory/fractal_checks` | 3 | 0.06 | KEEP-CORE | `tools/test_fractal_checks.py`. The Sierpiński counterexample (section 4). |
| `theory/freeze_or_hold_floor_checks` | 3 | 0.01 | KEEP-CORE | `tools/test_freeze_or_hold_floor_checks.py`. |
| `theory/freeze_process_checks` | 2 | 0.02 | KEEP-CORE | Checks for `theory/FREEZE_PROCESS_2026-11-21.md`, cited from the companion. |
| `theory/general_floor_checks` | 1 | 0.01 | KEEP-CORE | Check output named by the general-floor note. |
| `theory/general_floor_finite_checks` | 3 | 0.03 | KEEP-CORE | `tools/test_general_floor_finite_checks.py`. |
| `theory/general_form_checks` | 1 | 0.00 | KEEP-CORE | `tools/general_form_checks.py`. |
| `theory/generality_checks` | 3 | 0.02 | KEEP-CORE | `tools/test_generality_checks.py`. |
| `theory/growth_bridge_checks` | 1 | 0.00 | KEEP-CORE | `tools/growth_bridge_checks.py`. |
| `theory/holographic_checks` | 2 | 0.05 | KEEP-CORE | Checks named by `theory/HOLOGRAPHIC_2026-11-22.md`. |
| `theory/holographic_memory_checks` | 2 | 0.05 | KEEP-CORE | `tools/test_holographic_memory_checks.py`. |
| `theory/ht_checks` | 12 | 0.34 | KEEP-CORE | `tools/test_ht_index.py` and the ht-index note. |
| `theory/hutter-2026-11-25` | 7 | 0.06 | KEEP-CORE | `archive/INDEX.md` parked row HUTTER-J points at the scored result. Preregistration stays. |
| `theory/info-causality-2026-11-24` | 2 | 0.03 | KEEP-CORE | Named from the ledger and from live notes. |
| `theory/info_physics_checks` | 6 | 0.10 | KEEP-CORE | `tools/test_info_physics_checks.py` and the attainability tests. |
| `theory/keepers-2026-12-12` | 9 | 0.06 | KEEP-CORE | `CORE.md` and `theory/README.md` cite the 12 December notes. `tools/test_keepers_2026_12_12_checks.py`. |
| `theory/keystone_checks` | 50 | 3.07 | KEEP-CORE | `holographic_2026-11-20/` and `waterfill_2026-11-20/` are in `OLD_ORDER`. Do not rename. |
| `theory/layer-fixed-point-2026-11-23` | 13 | 0.07 | KEEP-CORE | Preregistered layer fixed point. Cites the nesting credit. |
| `theory/layer_convexity_checks` | 9 | 0.07 | KEEP-CORE | `tools/layer_convexity_checks.py`. Batch 1 deletes two unnamed `.out` files. |
| `theory/layerlife_checks` | 5 | 0.03 | KEEP-CORE | `tools/test_layerlife_checks.py`. |
| `theory/layers_checks` | 14 | 0.04 | KEEP-CORE | `tools/layer_count_rule.py`. `verify_locks.py` pins `stores.py`. |
| `theory/learning_rate_threshold_checks` | 22 | 0.33 | KEEP-CORE | `tools/test_learning_rate_threshold_checks.py`. |
| `theory/measured` | 98 | 0.51 | KEEP-CORE | `ecoli/`, `grid/`, and `grid_cross_2026-11-21/` are in `OLD_ORDER`. Gate and `tools/test_grid1.py`. |
| `theory/menu3_checks` | 6 | 0.05 | KEEP-CORE | Named from live notes and from `tools/test_banned_words.py` fixtures. |
| `theory/meq_checks` | 25 | 0.23 | KEEP-CORE | `CORE.md` cites `theory/meq_checks/ants_cx2_checks.py` for the pursuit counterexample. `tools/test_ants_cx2_checks.py`. Batch 1 deletes `meq_derive.out` only. |
| `theory/model-error-deadline-2026-12-09` | 1 | 0.01 | KEEP-CORE | `theory/README.md` (relative link). |
| `theory/model_s_j3_checks` | 1 | 0.05 | KEEP-CORE | `tools/model_s_j3_checks.py`. |
| `theory/nesting-2026-11-28` | 44 | 0.31 | KEEP-CORE | `CORE.md` cites `NESTING.md` and `SETTLE_MISMATCH.md` by line. `tools/test_nesting_checks.py`. |
| `theory/network-floor-2026-12-05` | 4 | 0.01 | KEEP-CORE | Companion and `tools/test_network_floor_check.py`. |
| `theory/non_gaussian_floor_checks` | 3 | 0.04 | KEEP-CORE | `tools/test_non_gaussian_floor_checks.py`. |
| `theory/one-objective-2026-12-05` | 2 | 0.01 | KEEP-CORE | `CORE.md` section on what copying ranks. |
| `theory/onset-o-2026-11-26` | 1 | 0.00 | KEEP-CORE | Ledger row RC21 cites `C12C_LEAN_SPEC.md`. |
| `theory/open-items-2026-12-05` | 15 | 0.11 | KEEP-CORE | `CORE.md` cites G1, G2, G6, H2 by anchor. Batch 1 deletes five unnamed `.out` files under `code/`. The `.py` files stay. |
| `theory/oph-bridge-2026-12-05` | 3 | 0.01 | KEEP-CORE | `CORE.md` optional frontier. Not the design path. Still cited, so it stays. |
| `theory/oph-journal-order-2026-12-05` | 1 | 0.00 | KEEP-CORE | `README.md`: unrun draft, off the critical path, still the named draft. |
| `theory/pivot_worst_checks` | 5 | 0.04 | KEEP-CORE | `tools/test_pivot_worst_checks.py`. |
| `theory/pointer-basis-stakes-2026-11-24` | 4 | 0.04 | KEEP-CORE | `CORE.md` cites `MEMO.md` by line for the quantum-record schedule. |
| `theory/pointer_basis_stakes_checks` | 2 | 0.01 | KEEP-CORE | `tools/test_pointer_basis_stakes.py`. |
| `theory/realsys_screen_checks` | 3 | 0.01 | KEEP-CORE | `tools/test_realsys_screen_checks.py`. |
| `theory/repair_floor_checks` | 3 | 0.03 | KEEP-CORE | `tools/test_repair_floor_checks.py`. |
| `theory/representation_checks` | 2 | 0.02 | KEEP-CORE | Checks for `theory/REPRESENTATION.md`, cited from `CORE.md`. |
| `theory/robust_checks` | 7 | 0.03 | KEEP-CORE | `tools/test_robust_checks.py`. |
| `theory/selection-gap-2026-11-29` | 2 | 0.03 | KEEP-CORE | `tools/selection_gap_checks.py`. |
| `theory/sensor-price-2026-12-05` | 13 | 0.04 | KEEP-CORE | Companion and `tools/test_sensor_price_check.py`. |
| `theory/shannon_checks` | 2 | 0.02 | KEEP-CORE | `tools/test_shannon_checks.py`. |
| `theory/sim1_2026-11-21` | 18 | 0.25 | KEEP-CORE | In `OLD_ORDER`. |
| `theory/spacing_checks` | 3 | 0.01 | KEEP-CORE | Batch 1 deletes `antilock.out` only. |
| `theory/speed-cost-2026-11-27` | 31 | 1.93 | KEEP-CORE | Named from the ledger. Large json is an input of the check, not unnamed stdout. |
| `theory/stop-copying-2026-11-25` | 40 | 0.96 | KEEP-CORE | `archive/INDEX.md` row WHO-COPIES. Batch 1 deletes two probe `.out` files under `gate_reads/`. Preregistrations stay. |
| `theory/store_noise` | 4 | 0.01 | KEEP-CORE | `tools/test_store_noise.py`. `CORE.md` mentions the store-noise arms. |
| `theory/strategic-2026-12-07` | 29 | 0.49 | KEEP-CORE | `CORE.md` many-parties section and the closeout. `tools/test_closeout_dec10_checks.py`. |
| `theory/strategic-design-2026-12-09` | 1 | 0.01 | KEEP-CORE | Named from the strategic notes. |
| `theory/swarm` | 3 | 0.07 | KEEP-CORE | `theory/swarm/SWARM_RULE.md` is the canonical swarm statement. `tools/test_swarm_checks.py` runs `checks/swarm_checks.py`. |
| `theory/swarm-2026-11-27` | 30 | 0.17 | KEEP-CORE | `CORE.md` cites `MERGE.md` for M6 and M7. Proofs of stable groupings. |
| `theory/telegraph-threshold-2026-12-02` | 2 | 0.01 | KEEP-CORE | Companion cites the note for the Hamming threshold. |
| `theory/theorem-v2-checks` | 26 | 0.08 | KEEP-CORE | Scripts behind `theory/INTERNAL_MODEL.md`. Batch 1 deletes twelve unnamed `.out` files. The `.py` files stay. |
| `theory/theorem_p_drift_checks` | 1 | 0.00 | KEEP-CORE | `tools/theorem_p_drift_checks.py`. |
| `theory/theorems-checks` | 2 | 0.02 | KEEP-CORE | Checks for `theory/THEOREMS.md`. |
| `theory/two-route-2026-11-25` | 22 | 0.16 | KEEP-CORE | In `OLD_ORDER`. Scored miss. Do not rename or delete preregistrations. |
| `theory/twoway-chain-2026-11-28` | 17 | 0.24 | KEEP-CORE | Scored folder: `PREREG.md` and `RESULTS.md` sit beside the checks. Unnamed stdout stays, because a preregistered folder is excluded from the dump rule. |
| `theory/unified-2026-12-05` | 9 | 0.18 | KEEP-CORE | Companion, reading notes, worked cases. `README.md` and `theory/README.md`. |
| `theory/universal-floor-2026-12-05` | 47 | 0.61 | KEEP-CORE | `CORE.md` cites `STEP_08` and `NOTE.md`. Batch 1 deletes two unnamed `.out` files under `code/`. |
| `tools/(files)` | 149 | 1.07 | KEEP-CORE | The gate. Every `tools/test_*.py` runs at merge. |

Group count: 122. File count: 4497. The only MERGE items are 13 files inside `records/notes`, not a whole group. The only DELETE items are the dumps named in batches 1 and 2.

### MERGE list (13 files)

Each notes path is byte-identical (`sha256`) to the archive path. The archive path is the canonical copy (`git mv` into `archive/physics-tabled/` on 2 December 2026). Batch 5 drops the notes copy only after the lock line that names it is updated. Different filenames, same bytes, still count.

| Notes copy | Canonical copy |
|---|---|
| `records/notes/rnd-2026-11-26/review_lemma_r/HOSTILE_REVIEW_LEMMA_R.md` | `archive/physics-tabled/lemma-r-2026-11-26/HOSTILE_REVIEW_LEMMA_R.md` |
| `records/notes/rnd-2026-11-26/review_lemma_r/crossref_review.txt` | `archive/physics-tabled/lemma-r-2026-11-26/crossref_review.txt` |
| `records/notes/rnd-2026-11-26/review_lemma_r/exact_check.out` | `archive/physics-tabled/lemma-r-2026-11-26/exact_check.out` |
| `records/notes/rnd-2026-11-26/review_lemma_r/exact_check.py` | `archive/physics-tabled/lemma-r-2026-11-26/exact_check.py` |
| `records/notes/rnd-2026-11-26/review_lemma_r/rerun_float.out` | `archive/physics-tabled/lemma-r-2026-11-26/lemma_r_check.out` |
| `records/notes/rnd-2026-11-26/stepback/LEMMA_R_LEAN_SPEC.md` | `archive/physics-tabled/lemma-r-2026-11-26/LEMMA_R_LEAN_SPEC.md` |
| `records/notes/rnd-2026-11-26/stepback/lemma_r/crossref_lemma_r.txt` | `archive/physics-tabled/lemma-r-2026-11-26/crossref_lemma_r.txt` |
| `records/notes/rnd-2026-11-26/stepback/lemma_r/crossref_lemma_r_fix.txt` | `archive/physics-tabled/lemma-r-2026-11-26/crossref_lemma_r_fix.txt` |
| `records/notes/rnd-2026-11-26/stepback/lemma_r/lemma_r_check.out` | `archive/physics-tabled/lemma-r-2026-11-26/lemma_r_check.out` |
| `records/notes/rnd-2026-11-26/overnight/selfref/PREREG_ROUND13_M.md` | `archive/physics-tabled/record-cost-2026-11-25/conjecture-c-round14/PREREG_ROUND13_SESSION.md` |
| `records/notes/rnd-2026-11-26/review_fix36/gate_qmsel2_harness/search_rank2.py` | `archive/physics-tabled/qm-selection-2-2026-11-26/search_rank2.py` |
| `records/notes/rnd-2026-11-26/review_fix36/search.rerun.out` | `archive/physics-tabled/qm-selection-2026-11-26/search_u2_sp1sp1.out` |
| `records/notes/rnd-2026-11-26/review_qmsel3/toy_tests_rerun.out` | `archive/physics-tabled/qm-selection-3-2026-11-26/toy_tests.out` |

`theory/INFO_PHYSICS_CORRECTION_2026-11-22.md` is a four-passage correction of `theory/INFO_PHYSICS.md`, and the ledger names it. It is not in the merge list. Folding it would require repointing the ledger in the same commit, and the correction is short enough that the cost of a merge exceeds the cost of leaving it.

## 4. Babies

These ideas are not in `papers/paper1` or `papers/paper2` (a search of the `.tex` sources for swarm, pool, trail, forage, holographic, fractal, antifragility, and module finds none). Each one has a canonical statement and a set of proof files that must keep their paths because `CORE.md` or the companion cites lines.

### 4.1 Parts that join and leave, with hierarchy only when it is cheaper

A part stays when staying pays on its own account. Membership need not be exclusive. A hierarchy is chosen when a tree is the cheapest way to answer a joint task, not as a default shape. As regrouping gets cheaper, groups get short-lived.

| Role | Path |
|---|---|
| Canonical statement | `theory/swarm/SWARM_RULE.md`, and `CORE.md` section 3 (boundaries, nesting, and swarms; many parties) |
| Non-exclusive membership and the short-lifetime limit | `theory/FLUID_LAYERS_2026-11-21.md` (`CORE.md` cites the separable case) |
| Which groupings no coalition can undercut (M6), and a cost table with none (M7) | `theory/swarm-2026-11-27/MERGE.md` |
| Hierarchy when a one-way tree is cheapest | `theory/nesting-2026-11-28/NESTING.md` |
| Which clauses follow from the design problem | `theory/derivation-map-2026-12-09/MAP.md` |
| Readings onto colonies, oversight, and governance | `theory/applications/README.md` |

Should live: leave the statement in `theory/swarm/SWARM_RULE.md` and the M6/M7 proofs in `theory/swarm-2026-11-27/`. Do not fold `FLUID_LAYERS` or `NESTING.md` into the rule. They are the two results the rule is synthesizing (when membership is not exclusive, and when a tree is worth building).

### 4.2 Pooling

A shared record pays when it answers the decisions in time for less total cost than separate copies. In the upkeep-free power class, one tracker of pooled stake `nW` costs `n` to the power `1/α` times one tracker.

| Role | Path |
|---|---|
| Canonical statement | `CORE.md` section 3, the pool paragraph, pointing at the companion |
| Worked case | `theory/unified-2026-12-05/COMPANION.md` (layers, shared memory, and boundaries) |
| Frozen derivation | `THEORY.md` CT28, restated in `theory/MASTER_EQUATION.md` section 6 |
| Where a simulation limited it | `theory/applications/README.md` (ants): G15 limits the square-root pooling claim to linear readouts. Scores stay in `records/tests/BIO1/` and `records/tests/ANTS1/` |

Should live: the statement stays in `CORE.md`. The derivation stays in frozen `THEORY.md` (that file is pinned and is not edited). The companion stays the worked case. Do not delete `theory/MASTER_EQUATION.md` section 6; the ant-trail section beside it is baby 4.3.

### 4.3 Ant trails and foraging

For independent noisy trails, a local update matches the central filter. Trail-following that changes the observations can break that match (CT30).

| Role | Path |
|---|---|
| Canonical statement | `CORE.md` section 3, citing CT30, and `theory/MASTER_EQUATION.md` section 7 |
| Check the gate runs | `theory/meq_checks/ants_cx2_checks.py`, run by `tools/test_ants_cx2_checks.py` |
| Worked discussion | `theory/unified-2026-12-05/COMPANION.md` (swarm incentives) |
| Reading onto colonies, including the literature miss | `theory/applications/README.md` |
| Scored runs | `records/tests/BIO1/`, `records/tests/ANTS1/` |

Should live: CT30 stays in `theory/MASTER_EQUATION.md` with its check script. The applications page stays the reading onto real colonies. The scored runs stay under `records/tests/` even where the prediction missed. A miss log is not scratch.

### 4.4 Holographic and fractal structure

Two different claims, both of which have to survive, including the negative one. A shared statistic can be cheaper than local copies on a sum query. A fractal dimension does not set the cost, and a self-similar signal does not by itself need a stack of trackers.

| Role | Path |
|---|---|
| Shared statistic (when pooling memory wins) | `theory/HOLOGRAPHIC_MEMORY_2026-11-22.md`, `theory/README.md` section on holographic memory, check `theory/holographic_memory_checks/` |
| Cut versus volume; bulk encoding does not follow | `theory/HOLOGRAPHIC_2026-11-22.md`, check `theory/holographic_checks/` |
| Dimension does not set the cost (Sierpiński gasket and carpet) | `theory/FRACTAL_WORLD_2026-11-22.md`, check `theory/fractal_checks/`. `CORE.md` section 9 cites this counterexample |
| One tracker for one time scale | `CORE.md` section 3 and `theory/THEOREMS.md` (T7). A random walk in Gaussian noise scored by squared error needs at most one tracking layer |
| Boundary capacity, which is not a holographic bound on stored bits | `theory/AREA_LAW_PROBE_2026-11-23.md` |
| Older layer-count numerics | `theory/keystone_checks/holographic_2026-11-20/` (in `OLD_ORDER`; do not rename) |

Should live: keep the three notes as the three claims. Do not merge the memory note into the bulk note: one says when a shared statistic wins, the other says a bulk-on-a-boundary encoding does not follow. The negative fractal result is the part a cleanup is most likely to mistake for a discarded draft. It is the result.

### 4.5 A stored fact versus an agent

Cheap lookup can replace a level that only holds facts. A stored item needs its own trigger only when that trigger beats a timely poll.

| Role | Path |
|---|---|
| Canonical comparison | `theory/open-items-2026-12-05/NOTE.md` section G6. The item's own trigger is necessary at the optimum iff `h + pm < q`. Check: `theory/open-items-2026-12-05/code/active_item.py` |
| Statement in the argument | `CORE.md` section 9 ("when must a stored item be its own agent?") |
| Lookup replacing a facts-only level | `CORE.md` section 3, the freeze/hold/lookup paragraph (N52). Per-plan costs are the frozen CT11 model in `THEORY.md` |
| What "record" and "model" mean | `process/VOCABULARY.md` sections 2 and 3 |

Should live: G6 stays in the open-items note, because that is the proof `CORE.md` points at. The vocabulary stays in `process/VOCABULARY.md`. Do not treat `records/reviews/master-equation_2026-11-19/GAPS.md` as this result: that file's G6 is a different gap (stationary worlds versus drifting worlds).

### 4.6 When a model is needed, and when a stored record is enough

A record is a stored state a later reader can use. A model, in the vocabulary's sense, is a held structure with something at stake that regulates by error feedback. Log-loss can force the memory to carry the world's causal state. A loss that is not strictly proper need not. A static record in a frozen world can beat a blind guess at vanishing ongoing heat.

| Role | Path |
|---|---|
| Definitions | `process/VOCABULARY.md` sections 2 and 3 |
| When the loss forces the causal state | `theory/INTERNAL_MODEL.md` (CL10). Checks: `theory/theorem-v2-checks/i1_internal_model.py` and the three scripts beside it. Batch 1 may drop their `.out` captures; it must not drop the scripts |
| Frozen or disconnected worlds | `theory/FREEZE_OR_HOLD_FLOOR_2026-11-23.md`, and the companion's paragraph on zero ongoing heat |
| What would have to be true for selection to favor a predictive model | `CORE.md` section 8, N28, citing `records/theory-history/BOOKENDS.md` |
| Four notions of knowing | `records/theory-history/BOOKENDS.md` |

Should live: definitions in `process/VOCABULARY.md`, the theorem in `theory/INTERNAL_MODEL.md`, the heat corner in the freeze-or-hold note, the selection hypothesis in `CORE.md`. These are four claims. Merging them into one note would hide which one is a definition, which is a theorem, and which is still a hypothesis.

### 4.7 Fast change inside a part, slow change between parts

Near-decomposability is prior art (Simon 1962, credited, not re-derived). The repository's own statement is the layer lifetime and the selection assumption that the inside of a part mixes before the part is redesigned.

| Role | Path |
|---|---|
| Cost reading | `theory/LAYER_LIFETIME_2026-11-21.md` (near-decomposability as a scope restriction on lumpy lifetimes, not a consequence of the refresh time alone). Check: `theory/layerlife_checks/`, `tools/test_layerlife_checks.py` |
| Credit | `theory/LAYERS.md`, `theory/THEOREMS.md`, `THEORY.md` |
| Selection assumption | `theory/SELECTION_AXIOMS.md`, assumption SA2-B (timescale separation) |
| Time as its own question | `theory/nesting-2026-11-28/TIME.md` |

Should live: `theory/LAYER_LIFETIME_2026-11-21.md` for the cost, `theory/SELECTION_AXIOMS.md` for the selection assumption. The Simon credit stays where it is. Do not rewrite it into a claim that the refresh-time formula derives near-decomposability. The note says it does not.

### 4.8 Modularity and selection

Comparisons can reveal which parts interact. Finding that partition is not the same as finding a good design. Selection can change the coupling it later meets.

| Role | Path |
|---|---|
| Canonical statement | `theory/design-large-2026-12-08/SELECTION_MODULES.md` |
| The module criterion it uses | `theory/design-large-2026-12-08/NOTE.md` |
| Where the front page states it | `README.md` (worked model, proved in class; whether real populations find the modules is open) and `CORE.md` |

Should live: `SELECTION_MODULES.md` is already the home. It is recent (8 December 2026), cited from the front page, and not folded into the two papers. Leave it there.

### 4.9 Cross-scale antifragility

A whole gains from fragile parts only through a capture channel. Scale alone does not do it. The optimized closed loop is a different question, and it is still a conjecture.

| Role | Path |
|---|---|
| Worked cross-scale answer | `theory/keepers-2026-12-12/CROSS_SCALE_ANTIFRAGILITY.md`. `CORE.md` section 9 and `theory/README.md` |
| Check | `tools/test_keepers_2026_12_12_checks.py` |
| The closed-loop conjecture (T50), still open | `theory/ANTIFRAGILITY_CONJECTURE_2026-11-23.md`. `theory/README.md` repair section |
| The closed-loop note and its check | `theory/ANTIFRAGILE_LOOP_2026-11-23.md`, `theory/antifragile_loop_checks/`, `tools/test_antifragile_loop_checks.py` |
| Scored turnover checks | `theory/antifragility_checks/` (in `OLD_ORDER`) |

Should live: the 12 December note stays the worked answer. The conjecture stays a separate file because `CORE.md` says the prospective test for T50 and the cross-scale comparison answer different questions. Do not merge them, and do not archive the conjecture as if the 12 December note had closed it.

### Where the nine should be indexed

Add a short "ideas the papers do not contain" list to `theory/README.md` in some later commit, with one link per row above. Do not move the files to do it. That index is not part of these batches. This section is the index until then.

## 5. Batches

Ordered from safest to least safe. Each batch is one pull request. Skipping a later batch does not block an earlier one. Batch 4 should follow batch 2 so it does not move files batch 2 removes. Batch 5 should follow batch 3 so the lock edit happens after the snapshot has a stable archive path.

### Batch 1. Unnamed stdout under theory and measurement

DELETE. 41 files, 0.05 MB. No hash lock, no preregistration in the same folder, no other text file contains the path or the basename. Scripts stay. Re-run the script to recreate a capture.

The twelve `theory/theorem-v2-checks/*.out` files are captures of the internal-model scripts. `theory/INTERNAL_MODEL.md` says each script has a `.out` file and prints `ALL OK`. It does not name these paths, and no test diffs them. Deleting the captures does not delete the proof.

Full list:

- `measurement/checks/kappa_rank_gradient.out`
- `theory/axioms/checks/s10_extremes.out`
- `theory/axioms/checks/s11_vclosed.out`
- `theory/axioms/checks/s12_mc_base.out`
- `theory/bicausal-2026-11-29/checks/rival_w10_wx1_lam1.out`
- `theory/bicausal-2026-11-29/checks/rival_w10_wx2_lam1.out`
- `theory/bicausal-2026-11-29/checks/rival_w30_wx1_lam1.out`
- `theory/bicausal-2026-11-29/checks/rival_w3_wx1_lam1.out`
- `theory/clock_term_checks/clock_tur.out`
- `theory/clock_term_checks/gen.out`
- `theory/core_checks/core_checks.out`
- `theory/dynamics_checks/d1_results.out`
- `theory/dynamics_checks/d2_results.out`
- `theory/dynamics_checks/d3_results.out`
- `theory/dynamics_checks/d4_results.out`
- `theory/dynamics_checks/d5_results.out`
- `theory/layer_convexity_checks/band_vs_models.out`
- `theory/layer_convexity_checks/models_j5.out`
- `theory/meq_checks/meq_derive.out`
- `theory/open-items-2026-12-05/code/folds.out`
- `theory/open-items-2026-12-05/code/repair.out`
- `theory/open-items-2026-12-05/code/reuse.out`
- `theory/open-items-2026-12-05/code/sensors.out`
- `theory/open-items-2026-12-05/code/structure.out`
- `theory/spacing_checks/antilock.out`
- `theory/stop-copying-2026-11-25/gate_reads/gate_read_292_v2_probe.out`
- `theory/stop-copying-2026-11-25/gate_reads/gate_read_292_v3_probe.out`
- `theory/theorem-v2-checks/c1_staleness_holdfade.out`
- `theory/theorem-v2-checks/c2_ruin_temperature.out`
- `theory/theorem-v2-checks/c3_lundberg_persistence.out`
- `theory/theorem-v2-checks/c4_why_tau_vanishes.out`
- `theory/theorem-v2-checks/c5_scaling_universality.out`
- `theory/theorem-v2-checks/c6_persistence_bound.out`
- `theory/theorem-v2-checks/c7_rules_counterexamples.out`
- `theory/theorem-v2-checks/c8_merton_and_index_ratio.out`
- `theory/theorem-v2-checks/i1_internal_model.out`
- `theory/theorem-v2-checks/i2_maintenance_sdpi.out`
- `theory/theorem-v2-checks/i3_throughput_scaling.out`
- `theory/theorem-v2-checks/i4_nonstationary_datarate.out`
- `theory/universal-floor-2026-12-05/code/check_fixpass.out`
- `theory/universal-floor-2026-12-05/code/check_limits.out`

Before merging that pull request, re-run the census. If any path has gained a mention or a lock, drop it from the list.

### Batch 2. Unnamed dumps under the night-2 reviews

DELETE. 125 files, 0.32 MB, all under `records/reviews/night2/`. Same rule as batch 1, plus not under `SELF/`. Review markdown stays. Count by folder:

| Folder under `records/reviews/night2/` | Files |
|---|---:|
| `REGIME_C_PREMISE_checks` | 11 |
| `NOISE_PROXY_REFEREE_checks` | 10 |
| `AQN_REFEREE_checks` | 9 |
| `STORE_COEF_REVIEW_checks` | 9 |
| `C3B_GATE_checks` | 8 |
| `PREREG_LOSS_LOCK_REVIEW_checks` | 7 |
| `REGIME_C_PREMISE_REVIEW_checks` | 7 |
| `SPECTRUM_MAP` | 6 |
| `SPECTRUM_MAP_REFEREE_checks` | 6 |
| `CAUSAL_NULL_INVARIANCE_REVIEW_checks` | 5 |
| `N12_REFEREE_checks` | 5 |
| `SPECTRUM_MAP_FIXES_checks` | 5 |
| 20 further folders | 37 |

The pull request should list every path, regenerated by the census, not only these counts. 36 night2 files are hash-locked; none of those 36 are in this 125. Ledger-named paths are not in this 125, because a ledger mention would have failed the "no other file contains the path" test.

### Batch 3. Move the 26 November notes snapshot into the archive

ARCHIVE. `git mv records/notes archive/rnd-2026-11-26`. 573 files, 17.68 MB. File count does not change.

Why it is historical: `MANIFEST.md` says the folder is a byte-for-byte copy of one day's working notes, including routes (quantum selection, record cost, a gravity thread) that `archive/INDEX.md` already parks. It is not a live proof. The ledger names three files; those three links get rewritten to the new paths in the same commit. Relative hash-lock lines inside the snapshot move with the folder. Absolute lock lines, if any, get rewritten in the same commit. `tools/verify_locks.py` must pass before the pull request is marked ready.

Do not delete the snapshot. 564 files are locked, and the manifest's claim is that the copy is complete.

### Batch 4. Move night-2 review machinery the ledger does not name

ARCHIVE, after batch 2. Destination: `archive/reviews-night2/`. Move a file only when its path is not under a ledger citation, not under `records/reviews/night2/SELF`, and not already removed by batch 2.

On this census, before batch 2: 96 files sit under a ledger path, 10 sit in `SELF/`, and 439 sit in neither. The 125 batch-2 dumps are among files nothing names; the pull request recomputes the intersection and moves the rest. Expect on the order of 300 files to move. File count does not change. `OLD_ORDER` still says `records/reviews/night2/SELF`, so `SELF/` does not move unless `tools/gate.py` changes in the same commit. This plan does not change `gate.py`. Leave `SELF/` where it is.

Review markdown that the ledger cites stays in `records/reviews/`. Those reviews are frozen evidence, not history-only.

### Batch 5. Drop the 13 byte-identical copies

MERGE, after batch 3. Delete the notes-side paths in the table in section 3, which will then live under `archive/rnd-2026-11-26/`. The canonical bytes stay at the `archive/physics-tabled/` paths. Update every hash-lock line that named the deleted path, and add one row per file to `archive/INDEX.md` saying the notes copy was byte-identical to the archived original. `tools/verify_locks.py` must pass.

If the sealed-snapshot reading wins (the manifest promised a complete copy, so even a duplicate stays), skip this batch. The estimate below has both numbers.

### Not a batch

Do not cut `records/tests/`, the loose theory notes, `formal/lean/`, `papers/`, `tools/`, or any folder in `OLD_ORDER`. That cut would remove scored runs, line-cited proofs, and the gate's prediction-before-result exceptions. It is the bathwater that is not water.

Do not add a new `theory/keepers/` and move section 4 into it. The keepers folder that exists (`theory/keepers-2026-12-12/`) is three dated notes, one of which is baby 4.9. A new folder would orphan the line cites.

## 6. File count after the cuts

| Step | Tracked files |
|---|---:|
| Now | 4497 |
| After batch 1 | 4456 |
| After batches 1 and 2 | 4331 |
| After batches 1, 2, and 5 | 4318 |
| After batches 3 and 4 as well | 4318 |

Batches 3 and 4 are moves. They change where files live, not how many exist. Skipping batch 5 leaves 4331 files.

The tree stays large because the large parts are the record, not leftover scratch. `records/tests/` is 1040 files of frozen runs. `records/reviews/` outside the batch-2 dumps is the review record the ledger cites. `theory/` is 1170 files of proofs and the checks the gate runs. `archive/` is already 409 files and is the place batches 3 and 4 add to. A cleanup that took the count to a few hundred would have deleted the proofs and the scored runs.

This plan file is one more file on the branch that adds it. It is not part of the 4497, and it is not a cut.

## 7. Checks this proposal expects

Applying a batch later: `python3 tools/gate.py` and `tools/check_all.sh` (quick) on that pull request, and `python3 tools/verify_locks.py` whenever a batch touches a locked path (batches 3 and 5). Batch 2 should also confirm no `RESULTS*.md` in a scored folder is removed. None of the 125 paths are markdown.

Recompute the dump lists at pull-request time with the rule in the census section. The 41 and 125 counts are for commit `e64b2cb`. A file that has since been cited or locked leaves the list.
