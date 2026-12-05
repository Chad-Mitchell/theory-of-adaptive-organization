# What the universal result does to each headline claim

Nothing on the front pages is removed by this note. For each headline claim of `README.md` (lines 5–28; this PR keeps their line numbers) and of `CORE.md`, the table says whether the universal result (`NOTE.md`, `STEP_01`–`STEP_09`, `two-state/SOLVE.md`) **keeps** it unchanged, **sharpens** it (adds a proved statement inside or beside it), or **supersedes** it (replaces a weaker or open statement). Line numbers are for this commit.

| Headline claim | Where it is stated | Effect | Why, with source |
|---|---|---|---|
| The hypothesis (`README.md:7`, `CORE.md:7`) | `README.md:7`, `CORE.md:7` | **Keeps**, unchanged | The result is a floor, not a test of selection; `NOTE.md` §4 (CONJECTURE paragraph) keeps proximity of real systems to the floor a CONJECTURE. A sharpened wording is proposed in the PR description for Chad's decision only. |
| The cost \(J=\dot Q+w\,\mathbb{E}[\ell]\) under \(P(\text{ruin})\le\varepsilon\) | `README.md:13`, `CORE.md:66` | **Keeps**, and **sharpens** | COST-CURVE bounds the same \(J\): \(J^*(D,\varepsilon)\ge\inf_{d\le D}\{C^*(g(d))+wd\}\) (`STEP_05_derived_price.md:29–35`); the ruin cap is kept as a constraint, not priced (`STEP_05_derived_price.md:31`). |
| R1: A1–A7 force a priced sum with mutual information as the memory term | `README.md:14`, `README.md:44`, `theory/REPRESENTATION.md` | **Keeps** | R1 is linear on a concatenating coordinate; a nonlinear tariff is an actual cost coordinate, not a violation of R1 (`STEP_05_derived_price.md:41`, B10). The linear-price audit lists every use (`STEP_05_derived_price.md:45–63`). |
| CT24: currency-free cost shares and the shadow price \(1/w\) | `measurement/CLAIM_MAP_v2.md:557` | **Keeps**, scope stated | Survives for price-independent menus; does not imply a constant slope in bits or invariant optima under a tariff-shape change (`STEP_05_derived_price.md:41,56`). |
| Memory heat \(\ge kT\) times the net learning rate (JP-HEAT, EQ-HEAT) | `README.md:45`, `CORE.md:70` | **Keeps**, and **sharpens** through a sensor | Through a fast positive sensor the factor rises to \(\coth^2(R/4)\) (SENSOR-CERT, `STEP_02_multistate_certificate.md:3`); measurable sensors `STEP_08_measurable_and_infinite_limits.md:3`. |
| World-only floor, connected world (T60) and the telegraph floor | `CORE.md:72–74` | **Keeps** | Used as inputs (`STEP_09_physical_hierarchy.md`, C10 known at `formal/lean/GTAO/FiniteFloorPairwise.lean:75–92`). |
| FLUX-FLOOR (exact floor, finite world read in full) | `README.md:15`, `README.md:56`, `CORE.md:72` | **Keeps**, and **sharpens** | It is the singleton-column case of the posterior transport program (POSTERIOR-FLOOR, `STEP_01_posterior_transport.md:3,23`); it is the tracking floor in the technology limit (`STEP_05_derived_price.md:65`). |
| SENSOR-GAP (no memory reaches the full-read floor through a noisy sensor) | `README.md:16`, `README.md:57` | **Keeps** | Strictness extended to every fixed finite speed in the XOR benchmark (SENSOR-XOR-STRICT, `STEP_06_finite_speed_gap.md:3`). |
| SENSOR-CORRIDOR (closed-form corridor heat) | `README.md:57`, `CORE.md:82` | **Keeps** | It is now the exact floor (next row). |
| SENSOR-PRICE (corridor optimal; was a conjecture) | `README.md:16`, `README.md:57`, `CORE.md:82` | **Supersedes** the conjecture | Proved for every finite memory graph at fast binary noise (`two-state/SOLVE.md:3`); status conjecture → proved-in-model. |
| NETWORK-FLOOR (total entropy production when the world responds) | `README.md:16`, `CORE.md:80` | **Keeps** | Recovered as the full-read case of Step 01 and the shared-knob network of Step 09 (`STEP_01_posterior_transport.md:23`, `STEP_09_physical_hierarchy.md:3`). |
| "Not shown": floor on memory heat alone under steering | `README.md:18` | **Supersedes** "not shown" with "false" | Steering can reach non-blind loss at zero ongoing heat; the positive statement is on total production (`NOTE.md` §4 table). |
| "Not shown": sensor bound above the full-read floor | `README.md:18` | **Supersedes** in part | Proved at fast noise (SENSOR-PRICE, SENSOR-CERT) and for the XOR benchmark at finite speed; false for every sensor (erasure); classification open (`NOTE.md` §4). |
| "Not shown": price per bit above the cell | `README.md:18` | **Supersedes** in part | A derived price from a metered technology (PRICE-DERIVED) and the cost curve (COST-CURVE); a universal price from behavior is false (PRICE-CONST); real organizations' curves open (`NOTE.md` §4). |
| Higher stakes buy more judgment (CT33) | `README.md:46` | **Keeps** | Untouched; COST-CURVE is monotone in \(w\) in the same way. |
| A boundary can be enough (BL-SCREEN, T44); area cap (T62) | `README.md:47`, `README.md:60`, `CORE.md:104` | **Keeps** | No step changes it. |
| When memory pays (MEM-PAYS, CT4, BLIND-RULE, TEL-SQ) | `README.md:55`, `CORE.md:96` | **Keeps**, and **sharpens** the reason | Below the blind loss the bit floor is zero; any gain needs \(\mathrm{kl}_2(D\Vert D_0)>0\) bits (BLIND-BITS, `STEP_04_causal_network.md:3`). Thresholds remain the class results. |
| How many layers (LAYERS) | `README.md:58`, `CORE.md:100` | **Keeps** | Step 09 gives a finite-network benchmark for layers, not a layer count (`STEP_09_physical_hierarchy.md:3`). |
| What to share (holographic memory, T42, T41) | `README.md:59`, `CORE.md:102` | **Keeps** | Not addressed by the steps. |
| When acting pays (ACTING) | `README.md:62`, `CORE.md:118` | **Keeps** | Steering is allowed in Steps 01, 02, 04, 09 but no acting threshold is derived. |
| Rebuild and gaining from shocks (CT40, LEARN-ROUTE; T50 conjecture) | `README.md:61`, `CORE.md:106` | **Keeps** | Not addressed. |
| The swarm rule (SWARM-RULE, synthesis) | `README.md:63`, `CORE.md:120` | **Keeps**, and **sharpens** | Changing swarms are inside BLIND-BITS (`STEP_04_causal_network.md:3`); team optimality and coalitions stay KNOWN results of NESTING/SWARM (`STEP_04_causal_network.md:20`). |
| NESTING, Theorem N (potential and noise matching in a hierarchy) | `CORE.md:179`, `theory/nesting-2026-11-28/NESTING.md:37` | **Keeps** | A theorem on behavior in its game; Step 09 is a separate physical-network benchmark and does not add child optima (`STEP_09_physical_hierarchy.md:3`, `NOTE.md` §3, physical layers). |
| The goal: a floor for every adaptive system | `README.md:5`, `CORE.md:5`, `CORE.md:82` | **Sharpens** | In bits it holds for every finite causal organization (BLIND-BITS); in a currency it needs that system's metered technology (COST-CURVE); in heat, the class floors above. |

## Chad's themes with no theorem yet (open, not covered)

| Theme | Status | Nearest repo material |
|---|---|---|
| Learning and repair after misses (self-healing) | **Open** | Rebuild and the learning route (CT40, LEARN-ROUTE, `measurement/CLAIM_MAP_v2.md:1020–1021`) and the repair floor for a vanished bit (T63, `measurement/CLAIM_MAP_v2.md:907`) are class results; no universal-floor step covers repair after a miss. |
| Holographic or fractal structure beyond NESTING and Step 09 | **Open** | Holographic memory (T42, T41, `measurement/CLAIM_MAP_v2.md:903–904`) is a worked class; Step 09 and Theorem N are the only hierarchy statements here. |
| Quantum records (ACE-63) | **Open** | The quantum-floor program is parked (T31, `measurement/CLAIM_MAP_v2.md:928`); no route forces a quantum-record price (T74, `measurement/CLAIM_MAP_v2.md:931`); QREC-ADD and RC1–RC3 are toy-model results. ACE-63 has no row in this repository yet. |
