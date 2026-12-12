# Archive index

*Wednesday 2 December 2026 (America/New_York). Apart from the one folder deleted on 12 December 2026 (packaging pass, below), nothing here was deleted: every file was moved with `git mv`, so `git log --follow <new path>` shows its whole history. Every file's old and new path is in [`MOVES.tsv`](MOVES.tsv); a dated record that still names an old path resolves through that table (and through `tools/movemap.py` for the 27 November layout move). `tools/movemap.py` is deliberately not extended: its ledger test treats the move map as old-layout to canonical-layout.*

## Why

README direction of 30 November 2026: physics is tabled, and the priority is cleaning and compressing the repo. None of the moved files is a prerequisite of the live core (the heat floor, the OU and telegraph minima, nesting, selection, the swarm rule), they carry the most overreach risk (gravity, quantum theory, consciousness, wormholes, a torus universe), and they have no real-data support. The claim rows stay in the headline ledger with their statuses; only their source paths now point here.

## How to restore

One file or folder: `git mv archive/physics-tabled/<name> theory/<name>` (tests: `archive/physics-tabled/tools/test_*.py` back to `tools/`; litmap and application pages as listed below), and rewrite its path back in the pages that cite it (the live pages that were rewritten are README.md, CORE.md, measurement/CLAIM_MAP_v2.md, measurement/FRAMEWORK.md, process/VOCABULARY.md, tools/check_consistency.py and the theory notes listed by `git show --stat` of the prune commit). Everything at once: revert the prune commit. Archived tests are not run by `tools/premerge.sh` (it runs `tools/test_*.py`); restore a test with its folder.

## Moved from theory/ (physics, quantum, cosmology, record-cost cluster) and its tests

| was | files | now |
|---|---|---|
| `archive/litmap/LEFT_ON_THE_TABLE.md` | 1 | `archive/litmap/LEFT_ON_THE_TABLE.md` |
| `archive/litmap/LITMAP.md` | 1 | `archive/litmap/LITMAP.md` |
| `archive/litmap/THREATS.md` | 1 | `archive/litmap/THREATS.md` |
| `archive/physics-tabled/BARRIER_MASS_FIELD_THEORY_2026-11-23.md` | 1 | `archive/physics-tabled/BARRIER_MASS_FIELD_THEORY_2026-11-23.md` |
| `archive/physics-tabled/COSMIC_WEB.md` | 1 | `archive/physics-tabled/COSMIC_WEB.md` |
| `archive/physics-tabled/GRAVITY_BARRIER_PROBE_2026-11-23.md` | 1 | `archive/physics-tabled/GRAVITY_BARRIER_PROBE_2026-11-23.md` |
| `archive/physics-tabled/IIT_PATH_2026-11-23.md` | 1 | `archive/physics-tabled/IIT_PATH_2026-11-23.md` |
| `archive/physics-tabled/PHYSICS_CHAIN_2026-11-23.md` | 1 | `archive/physics-tabled/PHYSICS_CHAIN_2026-11-23.md` |
| `archive/physics-tabled/QUANTUM_RECORD_PRICE_2026-11-24.md` | 1 | `archive/physics-tabled/QUANTUM_RECORD_PRICE_2026-11-24.md` |
| `archive/physics-tabled/REACH.md` | 1 | `archive/physics-tabled/REACH.md` |
| `archive/physics-tabled/RECORD_COST_CHAIN_2026-11-25.md` | 1 | `archive/physics-tabled/RECORD_COST_CHAIN_2026-11-25.md` |
| `archive/physics-tabled/RECORD_COST_ERRATA_2026-11-26.md` | 1 | `archive/physics-tabled/RECORD_COST_ERRATA_2026-11-26.md` |
| `archive/physics-tabled/RECORD_COST_ERRATA_R1316_2026-11-26.md` | 1 | `archive/physics-tabled/RECORD_COST_ERRATA_R1316_2026-11-26.md` |
| `archive/physics-tabled/RECORD_COST_ROUND10_2026-11-25.md` | 1 | `archive/physics-tabled/RECORD_COST_ROUND10_2026-11-25.md` |
| `archive/physics-tabled/RECORD_RATIO_CONSISTENCY_2026-11-24.md` | 1 | `archive/physics-tabled/RECORD_RATIO_CONSISTENCY_2026-11-24.md` |
| `archive/physics-tabled/RECORD_RATIO_REFRAMES_2026-11-24.md` | 1 | `archive/physics-tabled/RECORD_RATIO_REFRAMES_2026-11-24.md` |
| `archive/physics-tabled/RECORD_REPAIR_FLOOR_2026-11-23.md` | 1 | `archive/physics-tabled/RECORD_REPAIR_FLOOR_2026-11-23.md` |
| `archive/physics-tabled/SCALE_ENDS.md` | 1 | `archive/physics-tabled/SCALE_ENDS.md` |
| `archive/physics-tabled/TORUS.md` | 1 | `archive/physics-tabled/TORUS.md` |
| `archive/physics-tabled/TRANSPORT_BARRIER_2026-11-23.md` | 1 | `archive/physics-tabled/TRANSPORT_BARRIER_2026-11-23.md` |
| `archive/physics-tabled/WORMHOLES.md` | 1 | `archive/physics-tabled/WORMHOLES.md` |
| `theory/applications` | 4 | `archive/physics-tabled/applications` |
| `theory/barrier_mass_checks` | 3 | `archive/physics-tabled/barrier_mass_checks` |
| `theory/commit-continuity-2026-11-29` | 7 | `archive/physics-tabled/commit-continuity-2026-11-29` |
| `theory/constants-exchange-2026-11-24` | 6 | `archive/physics-tabled/constants-exchange-2026-11-24` |
| `theory/ctc-fixed-point-2026-11-24` | 5 | `archive/physics-tabled/ctc-fixed-point-2026-11-24` |
| `theory/ctc_fixed_point_checks` | 2 | `archive/physics-tabled/ctc_fixed_point_checks` |
| `theory/gravity_barrier_checks` | 3 | `archive/physics-tabled/gravity_barrier_checks` |
| `theory/jacobson-route-2026-11-28` | 15 | `archive/physics-tabled/jacobson-route-2026-11-28` |
| `theory/jr-n1-sat-2026-11-29` | 29 | `archive/physics-tabled/jr-n1-sat-2026-11-29` |
| `theory/least-action-2026-11-27` | 12 | `archive/physics-tabled/least-action-2026-11-27` |
| `theory/lemma-r-2026-11-26` | 11 | `archive/physics-tabled/lemma-r-2026-11-26` |
| `theory/orbit-exclusion-2026-11-30` | 3 | `archive/physics-tabled/orbit-exclusion-2026-11-30` |
| `theory/osc-structure-2026-11-28` | 12 | `archive/physics-tabled/osc-structure-2026-11-28` |
| `theory/qm-selection-2-2026-11-26` | 6 | `archive/physics-tabled/qm-selection-2-2026-11-26` |
| `theory/qm-selection-2026-11-26` | 8 | `archive/physics-tabled/qm-selection-2026-11-26` |
| `theory/qm-selection-3-2026-11-26` | 13 | `archive/physics-tabled/qm-selection-3-2026-11-26` |
| `theory/qrecord-price-2026-11-29` | 7 | `archive/physics-tabled/qrecord-price-2026-11-29` |
| `theory/reach_checks` | 14 | `archive/physics-tabled/reach_checks` |
| `theory/record-cost-2026-11-25` | 169 | `archive/physics-tabled/record-cost-2026-11-25` |
| `theory/record_ratio_reframes_checks` | 23 | `archive/physics-tabled/record_ratio_reframes_checks` |
| `theory/scale_ends_checks` | 4 | `archive/physics-tabled/scale_ends_checks` |
| `theory/transport_barrier_checks` | 3 | `archive/physics-tabled/transport_barrier_checks` |
| `archive/physics-tabled/tools/test_barrier_mass_checks.py` | 1 | `archive/physics-tabled/tools/test_barrier_mass_checks.py` |
| `archive/physics-tabled/tools/test_conjecture_c_checks.py` | 1 | `archive/physics-tabled/tools/test_conjecture_c_checks.py` |
| `archive/physics-tabled/tools/test_conjecture_c_round12.py` | 1 | `archive/physics-tabled/tools/test_conjecture_c_round12.py` |
| `archive/physics-tabled/tools/test_constants_exchange.py` | 1 | `archive/physics-tabled/tools/test_constants_exchange.py` |
| `archive/physics-tabled/tools/test_ctc_fixed_point.py` | 1 | `archive/physics-tabled/tools/test_ctc_fixed_point.py` |
| `archive/physics-tabled/tools/test_fixed_point_checks.py` | 1 | `archive/physics-tabled/tools/test_fixed_point_checks.py` |
| `archive/physics-tabled/tools/test_gravity_barrier_checks.py` | 1 | `archive/physics-tabled/tools/test_gravity_barrier_checks.py` |
| `archive/physics-tabled/tools/test_mhd_analogy_checks.py` | 1 | `archive/physics-tabled/tools/test_mhd_analogy_checks.py` |
| `archive/physics-tabled/tools/test_quantum_record_checks.py` | 1 | `archive/physics-tabled/tools/test_quantum_record_checks.py` |
| `archive/physics-tabled/tools/test_record_ratio_reframes_checks.py` | 1 | `archive/physics-tabled/tools/test_record_ratio_reframes_checks.py` |
| `archive/physics-tabled/tools/test_repeat_asymptote_checks.py` | 1 | `archive/physics-tabled/tools/test_repeat_asymptote_checks.py` |
| `archive/physics-tabled/tools/test_transport_barrier_checks.py` | 1 | `archive/physics-tabled/tools/test_transport_barrier_checks.py` |

## Other moves

- `archive/litmap/LITMAP.md`, `archive/litmap/THREATS.md`, `archive/litmap/LEFT_ON_THE_TABLE.md` (all dated 14 November 2026, before the heat and OU work, not independently reviewed) to `archive/litmap/`. On 5 December the remaining prior-art page moved to measurement and its dated verification files joined the archive (below).
- Four interpretation-only application notes to `archive/applications/` (2 December 2026). On 9 December 2026 the remaining application pages (`GROK_BOT_MEMORY_2026-11-23.md`, `MEMORY_MISS_COST_BOUNDS_2026-11-24.md`, `READINGS.md`) followed, and every case now has one section, in final-form terms, on the single applications page `theory/applications/README.md`.

## Moved 4 December 2026 (packaging)

Packaging pass of 4 December 2026 (local branch `package-2026-12-04`): only a folder that no live page, tool, test, ledger row, lock or preregistration names was moved. On 12 December 2026 the one folder here was deleted outright: nothing live cited it and its runner needed a virtual environment the repository never had. Its files stay in git history; the frozen records that name `theory/math-checks/...` resolve to the permalink in the table.

| was | files | now | why |
|---|---|---|---|
| `theory/math-checks` | 14 | deleted 12 Dec 2026 ([last tree](https://github.com/Chad-Mitchell/theory-of-adaptive-organization/tree/184c7ba4/archive/unreferenced/math-checks)) | First-passage, jump and coarse-graining check scripts from the initial import (`54ae2ce`); no live page, tool, test, ledger row or lock cites them (only frozen records do, and those resolve through `MOVES.tsv`); `run_all.sh` needs a `../.venv` that the repository does not have. |

## Parked README rows

Moved out of the front page's (BICAUSAL, DATA-ONE and RS-SCREEN stay there: the repo's checks require them) "Ranked gaps" and "Open, not ranked" tables with their full text (rank `parked`, or tabled physics). These are historical rows: Chad parked the program on 30 November; they are not requests for decisions. They resume on Chad's word.

| ID | rank | tag | gap | work order |
|---|---|---|---|---|
| STOP-COPY | parked | math | Folded into BICAUSAL (29 Nov 2026); no standalone prereg | Folded into BICAUSAL (29 Nov 2026). The prereg this row ordered was not written; the three ingredients were worked out by calculation instead ([`theory/bicausal-2026-11-29/BICAUSAL.md`](../theory/bicausal-2026-11-29/BICAUSAL.md) §6; the 25 Nov clean miss stands, ledger WC1, WC2). The delay-window prereg was then written and scored under BICAUSAL: BD-T2 hit; BD-T1 and BD-T3 are open misses ([`theory/bicausal-delay-2026-11-29/RESULTS.md`](../theory/bicausal-delay-2026-11-29/RESULTS.md)). Restart: a new BICAUSAL prereg of the unsettled items; decider: Chad (no action pending). |
| PHYS-CHAIN-6 | parked | math | The queued rungs of the physics chain are open | Work the rungs in `archive/physics-tabled/PHYSICS_CHAIN_2026-11-23.md` §6 in order, each against a named rival. Claims nothing about deriving gravity, quantum mechanics or holography. Physics tabled 30 Nov 2026; the row stays, parked. Restart: Chad's word; decider: Chad (no action pending). |
| Q-RECORD | parked | math | No route forces a quantum-record price the classical axioms do not already allow | Work the record price and the ratio of the two memory prices. A route counts only if it forces a restriction. No derivation of quantum theory follows from the current axioms. Leave the parked quantum-floor program parked until a classical-to-quantum statement and a disconfirming model are written. **Settled on paper 29 Nov 2026 (prereg `410305f`; no test of nature): a miss as written, with no next test named yet** (ledger QREC-RUNG3, status open; [`archive/physics-tabled/qrecord-price-2026-11-29/RESULTS.md`](../archive/physics-tabled/qrecord-price-2026-11-29/RESULTS.md)). A1–A7 and Theorem R1 alone force nothing on a non-classical record. With two extension conditions (Shannon information on classical records; no increase under any channel) the price lies between the measured information and the cheapest classical preparation (ledger QREC-SANDWICH, known), and is forced exactly on simplices (ledger QREC-SIMPLEX, proved-in-model); both ends are additive over independent copies in every composite of the setting (every effect allowed for \(I_{\min}\); product states and marginal maps for \(I_{\max}\)), so additivity does not close the gap (ledger QREC-ADD, proved-in-model). One named inequality would force it; neither choice is derived. The gbit additivity step first named here was settled on paper (process miss `QREC-NEXT-1`). Open, with no locked test yet: whether a heat floor for a non-classical record picks one of the two inequalities. Physics tabled 30 Nov 2026; the row stays, parked. Restart: Chad's word; decider: Chad (no action pending). |

Open, not ranked:

| ID | Item | State | Note |
|---|---|---|---|
| T56 | IIT path: cost-based irreducibility \(I_J\), comparison to IIT, and an optional consciousness identification | Open (exploration path, not a result); not preregistered | [`archive/physics-tabled/IIT_PATH_2026-11-23.md`](../archive/physics-tabled/IIT_PATH_2026-11-23.md) |
| T66 | Transport channel of A1 (T65): can the barrier against a record's carrier leaving its region exceed the record's gravitating mass while the record stays locally readable, with carriers held by traps of known mass? | Open (independently reviewed, PR #246) | [`archive/physics-tabled/TRANSPORT_BARRIER_2026-11-23.md`](../archive/physics-tabled/TRANSPORT_BARRIER_2026-11-23.md), `archive/physics-tabled/transport_barrier_checks/` |
| T70 | When the memory and tracking terms are given a physical energy and a physical time, do \(k_B\) and \(\hbar\) enter exactly as the exchange rates, and nowhere else? | Open (self-check; review errata applied) | [`archive/physics-tabled/constants-exchange-2026-11-24/MEMO.md`](../archive/physics-tabled/constants-exchange-2026-11-24/MEMO.md) |
| T85 | Deutsch closed-timelike-curve fixed point against the acyclic record route of the record-ratio note (toy model of Deutsch's prescription, no claim about physical time travel) | Open. Five bars that could have missed hit and five were identities (CONSISTENCY_CHECK); the route A identification is a model miss and is withdrawn (`archive/physics-tabled/ctc-fixed-point-2026-11-24/DEVIATIONS.md`); self-check; candidate sentences 2 and 3 unsupported | [`archive/physics-tabled/ctc-fixed-point-2026-11-24/MEMO.md`](../archive/physics-tabled/ctc-fixed-point-2026-11-24/MEMO.md), [`archive/physics-tabled/ctc_fixed_point_checks/`](../archive/physics-tabled/ctc_fixed_point_checks/) |
| HUTTER-J | Hypothesis: the cost of judgment, mapped onto the Hutter Prize budget, predicts the record's memory split, online versus frozen learning, mixing, and program share | Open miss (TEST; prereg lock `4a0d5e9`; independent gate read, full review pending): P1 contested (post-hoc reading); P3 hit; P2, P4 miss; overall open miss (corrected 27 Nov 2026; was "P1 and P3 hit, P2 and P4 miss"; see the 27 Nov note in `RESULTS.md`); the map equals two-part MDL on the total and gives no compressor; not a DATA-ONE candidate | [`theory/hutter-2026-11-25/`](../theory/hutter-2026-11-25/) (`RESULTS.md`, `MEMO.md` §3) |
| WHO-COPIES | Hypothesis: closure with the heat-priced cost breaks the symmetry between two judges (T1) or on an eight-judge ring (T2), so copying goes one way | Open miss: clean miss on T1 and T2 (prereg locks through `PREREG_5.md`, hashes in its `.sha256` files). The gate read of `PREREG_5.md` before the run was the author's reviewer pass; an independent read exists only retrospectively (`theory/stop-copying-2026-11-25/gate_reads/gate_read_292_retro_2026-11-26.md`: pass as a TEST, with a §2 relabel caveat). The three asymmetric ingredients were worked out by calculation on 29 Nov 2026 and folded into BICAUSAL ([`theory/bicausal-2026-11-29/BICAUSAL.md`](../theory/bicausal-2026-11-29/BICAUSAL.md) §6): two give no test: unequal temperatures (the no-heat rival agrees on direction; the box sets the size) and a disturbing read (names no judge); the delay window is open, with no test locked | [`theory/stop-copying-2026-11-25/RESULTS.md`](../theory/stop-copying-2026-11-25/RESULTS.md); ledger WC1, WC2 |
| RECORD-COST-U | Can "tracking never finishes" (an infinite reversible group) be derived from the record-cost premises without drift? | Open miss: composition, Lawvere-style self-reference, priced inflow, a no-small-subgroups condition and the cost J do not give it; continuous time, purification, or irreducibility with the covering property do, and none is derived; a conditional route through Conjecture C is a hypothesis, and C itself is proved in-model only for centrally symmetric 2-level parts (hypercubes, cross-polytopes and some products and free sums of them) and, by an orbit bound, for every pair of regular polygons and for two cuboctahedra (with an n-part form of the bound), in locally symmetric intermediate composites (maximal composites of centrally symmetric parts were already covered by Al-Safi–Richens; open for other parts; its entangling-map premise is not derived). The continuity step: safe commitment to every target under an unknown horizon (U) does not force Hardy's continuity axiom (ledger U-COMMIT, false); excluding the ℓ₄-modulus body L of that miss needs a new premise, either tracking in every direction or composition beside a rebit, and neither is derived from the cost; the minimal-tensor version is not shown yet, and Al-Safi–Richens 2015 covers one half of the maximal-tensor version ([`archive/physics-tabled/orbit-exclusion-2026-11-30/PAPER.md`](../archive/physics-tabled/orbit-exclusion-2026-11-30/PAPER.md) K5, K7 and §5, independently read) | [`archive/physics-tabled/RECORD_COST_ROUND10_2026-11-25.md`](../archive/physics-tabled/RECORD_COST_ROUND10_2026-11-25.md) §14–§19; ledger RC4, RC9–RC19 |

## Literature consolidation — 5 December 2026

The [current prior-art comparison](../measurement/PRIOR_ART.md) is maintained under measurement, not tabled. Only the [dated DOI evidence](litmap/verify/NOTES.md) joins the [literature map](litmap/LITMAP.md). The note and every verification input, script and output are listed individually in [MOVES.tsv](MOVES.tsv). The [theory index](../theory/README.md) links the active arguments; their source files have not moved.
