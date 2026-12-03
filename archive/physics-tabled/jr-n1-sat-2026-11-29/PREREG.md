# Preregistration: JR-N1-SAT. At the cost minimum at saturation, does a memory with up to four states keep the two-state Clausius deficit?

*Sunday 29 November 2026 (America/New_York). Branch `jr-n1-sat-2026-11-29`, cut from `main` `828d161` (#322 merged). Locked before any search: this file, `LOCK.txt`, `DEVIATIONS.md`, the scripts in `checks/` and the output of the closed-form reference (`checks/jrsat_reference.out`) go in one commit, pushed before any search (`process/PREREG_GATE.md` section 2, launch rule). No n = 3 or n = 4 design has been computed by anyone at the scored point or on the secondary grid before this commit. The search code `checks/jrsat_run.py` has been compiled but not executed, not even in toy mode; its toy run and the hashes of the toy outputs follow the lock and the gate read and come before the scored run (section 8). `CORE.md`, `README.md`, `THEORY.md` and every locked or pinned file are not edited. No real-world data. Deviations go in `DEVIATIONS.md` in this folder, appended lines only.*

**The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.**

(Byte for byte from `CORE.md:7`.)

**Labels.**
- **HYPOTHESIS:** a bet locked here.
- **OBSERVED:** on `main` at `828d161`, with a file and line.
- **PAPER:** a value worked out before any search by the committed script `checks/jrsat_reference.py` (closed form, no search).
- **TEST:** passed the gate. **CONSISTENCY_CHECK:** did not (`process/PREREG_GATE.md` section 3).

Nothing here derives general relativity, quantum mechanics, forces or holography.

## 0. What this tests, and where it comes from

- **OBSERVED.** At the J minimum of the two-state copy, the Clausius deficit at saturation is ρ = 0.081 at G = 10⁴, w/G = 1, and it falls like 1/ln G, not like a power (`theory/jacobson-route-2026-11-28/DERIVATION.md:110`). That is candidate N1. It is "exploratory, not scored", and the mapping of the two-state class to a horizon is an input (`DERIVATION.md:11`, `:94`, `:110`).
- **OBSERVED.** The page's input register lists "The two-state copy standing for all memories (evidence for n ≤ 4 is SC-B2, not rerun here)" as "not delivered; a class restriction" (`DERIVATION.md:98`).
- **OBSERVED.** The page names this test as its next testable step: "search n ≤ 4 memories under the exit cap *at the saturation point* … ask whether the Clausius deficit at the J minimum still falls as 1/ln G or whether a richer memory lifts the capacity so that ρ falls faster" (`DERIVATION.md:122`).
- **OBSERVED.** SC-B2 found no n = 3 or n = 4 design below the copy's heat at its 13 fixed-ε points (`theory/speed-cost-2026-11-27/RESULTS.md:14`). Those points have G ≤ 1000 and ε₀ ≥ 0.05, and the n = 4 search there was reduced to 25 random starts per decoder class (`speed-cost DEVIATIONS.md`, 12:20 AM entry). Reproducibility was already thin at G = 1000 (the `search-limited` points, `RESULTS.md:14`). The scored point here, G = 10⁴ with ε* about twice the wall, lies outside that grid.
- **Where it sits.** This is rung 4 work in the order of `theory/PHYSICS_CHAIN_2026-11-23.md:112-116`, which says each rung starts only after the one before it has a logged outcome. Rung 3 (Q-RECORD) has no logged rung outcome. The Jacobson route prereg already ran rung 4 with rung 2 attempted inside it (`theory/jacobson-route-2026-11-28/PREREG.md:13`). The rung order was agreed by Chad and Ace (`theory/PHYSICS_CHAIN_2026-11-23.md:112`). **The scored run waits for Chad's OK to run this rung 4 test before rung 3 has a logged outcome** (D1). This prereg is locked so that the call can be made on a fixed text; it proposes no re-rank of the `README.md` table (row PHYS-CHAIN-6).

## Gate

| ID | Label | G1 miss (honest odds) | G2 not an identity | G3 rival: same quantity, its value, gap, resolution | G4 reach | G5 next step |
|---|---|---|---|---|---|---|
| **JR-N1-SAT** | **TEST** | Miss classes (section 3): **MISS-LOW** if the J-minimizing design over n ≤ 4 removes more than 10% of the two-state excess over the telegraph floor (s > 0.10), or keeps it (\|s\| ≤ 0.10) while its Clausius deficit falls below 0.9 ρ₂. **MISS-HIGH** if s < −0.10. Odds, unconditional: INCONCLUSIVE 0.27, HIT 0.45, MISS-LOW 0.24, MISS-HIGH 0.04. Given that gates G-R and G-C pass and the run is not interrupted: HIT 0.62, MISS-LOW 0.33, MISS-HIGH 0.05 | Passes for n = 3, 4: the J minimum over 3- and 4-state memories under the exit cap has no closed form; it is searched. `CORE.md:70-74` and Lemma A (`DERIVATION.md:24`) bound from below only. No proof on `main` says the copy is heat-optimal at every ε under the exit cap. The n = 2 reference is a **CONSISTENCY_CHECK** (closed form, PAPER) | **Two-state reading** (the copy sets the deficit): s ≈ 0 and ρ₄ = ρ₂ = 0.081265. **Richer-memory reading** (`DERIVATION.md:122`, "a richer memory lifts the capacity"): s > 0.10, or ρ₄ < 0.9 ρ₂. Its size under the exit cap is not predicted; under the edge cap, which redundancy defeats, SC-B4 removed 0.51–0.56 of the excess (`speed-cost RESULTS.md:16`). Gap: at least 0.10 in s against a resolution of about 10⁻⁶ in s at a reproduced optimum (the 10⁻⁹ G rate floor gives about 10⁻⁷ relative error in heat, `speed-cost PREREG.md:82`) | (a) a toy class we built. Route to (b): the register row `DERIVATION.md:98` and candidate N1 (`:110`), which `CORE.md:74` scopes. No route to (c): the horizon mapping stays an input | **HIT:** the register row narrows to n ≤ 4 at G = 10⁴; it is not removed (n ≥ 5 and continuous-state memories are not searched). N1 stays the one candidate number; the next steps are a proof attempt for general n, or route 5 (`DERIVATION.md:122`, second step). **MISS:** N1's 1/ln G scaling belongs to the two-state class; N1's novelty odds (0.2, `DERIVATION.md:120`) drop to about 0.05; the design found is the next object. **INCONCLUSIVE:** a stronger search in a new folder before any claim |

**Gate summary (self-check by the author; a separate gate read by a non-author reader is required before any run, section 8).** One TEST at reach (a), with a scoped route to (b), and one labelled CONSISTENCY_CHECK (the n = 2 reference). The search is one-sided: a design that lowers the excess proves existence, while "no design found" is evidence, not a proof of none. That is why the HIT class needs the reproducibility gate and the positive control.

## 1. The model (every assumption is listed in section 6)

- **World.** Symmetric telegraph x ∈ {0, 1}, flipping at rate r each way. r = 1 sets the time unit, so G = g/r, and w is in units of kT r.
- **Memory.** n ∈ {2, 3, 4} states, bipartite (the world never jumps with the memory), with local detailed balance at one bath temperature T. Each rate W[x,i,j] ≥ 10⁻⁹ G for i ≠ j, possibly depending on x. The stationary state is solved exactly on the 2n joint states (`speed-cost checks/sc_lib.py`, imported unchanged).
- **Heat per unit time over kT.** Σ_{x,i≠j} p[x,i] W[x,i,j] ln(W[x,i,j]/W[x,j,i]) (`speed-cost PREREG.md:30`).
- **Learning rate.** İ_M = Σ_{x,i≠j} p[x,i] W[x,i,j] ln(p(x|j)/p(x|i)) (`jacobson checks/jr_study.py`, `idot_M`, imported unchanged).
- **Error.** The Hamming error ε of the decoder λ of the design's decoder class (`speed-cost PREREG.md:71`).
- **Cost.** J = Q̇/kT + w ε, with error-indicator loss and the ruin constraint inactive (`jacobson PREREG.md:69`; `DERIVATION.md:11`).
- **Cap, scored arm A (exit cap).** The exit cap, quoted verbatim from `theory/jacobson-route-2026-11-28/PREREG.md:69`: "Memory: two-state copy, toward-rate at the exit cap \(g\)". The inequality, quoted verbatim from `theory/speed-cost-2026-11-27/PREREG.md:32`: "**Cap (arm A, primary): exit cap.** \(\sum_{j\ne i}W[x,i,j]\le G\) for every \((x,i)\): the memory leaves any state at total rate at most \(g\)."
- **The per-edge cap is excluded from scoring.** W[x,i,j] ≤ G on each edge is a different reading, which "redundancy defeats" (`speed-cost PREREG.md:81`); under it n ≤ 4 removed 51–56% of the two-state excess (SC-B4, `speed-cost RESULTS.md:16`). It is used only in the positive-control arm C.
- **Excess over the telegraph floor.** E_d = Q̇/(kT r L(ε)) − 1 for a design d, with L(ε) = (1 − 2ε) ln((1 − ε)/ε) (`CORE.md:74`).
- **Clausius deficit.** ρ_d = Q̇/(kT İ_M) − 1. Lemma A gives 0 ≤ ρ_d ≤ E_d (`DERIVATION.md:24`), with equality at the two-state copy, where İ_M = rL(ε).
- **Admissible design.** Cap violation ≤ 10⁻⁷ relative (arm A), finite heat, and an SLSQP end point inside the rate bounds.

## 2. PAPER values (closed form, before the lock)

`checks/jrsat_reference.py` recomputes the two-state J minimum with `jr_study.jmin` (on `main`), checks it against an independent one-dimensional scan, and checks the exact stationary chain at ε*. Its output `checks/jrsat_reference.out` is committed with this file. **Primary point: G = 10⁴, w/G = 1.**

| Quantity | PAPER value |
|---|---|
| wall r/(G + 2r) | 9.998000×10⁻⁵ |
| ε* | 2.001344×10⁻⁴ (ε*/wall = 2.0017) |
| J₂ | 11.206055634 |
| E₂ = ρ₂ | 0.081265 (independent scan: relative difference 3.4×10⁻⁸) |
| exact chain at ε* | heat 9.204711180, İ_M = rL(ε*) = 8.512912217, E = ρ = 0.081265 |
| HIT needs ρ₄ ≥ 0.9 ρ₂ | 0.073138 |

The secondary grid's PAPER values (G ∈ {10², 10⁴, 10⁶} × w/G ∈ {0.3, 1, 3}) are in the same output. They are reported, not scored.

## 3. The bars, stated exactly

**Scored quantity.** In arm A, let J_min be the lowest admissible J found over n ∈ {2, 3, 4}, all decoder classes and all starts.
- The **tie set** is every admissible design with |J − J_min| ≤ 10⁻⁹ |J_min|.
- For each design in the tie set: **s = 1 − E_d/E₂**, the signed share of the two-state excess removed. This is SC-B2's Q_frac (`speed-cost PREREG.md:49`), taken at the J minimum instead of at a fixed ε, and kept signed. Its ρ_d is called ρ₄.
- E₂ and ρ₂ are the PAPER values of section 2, recomputed by the scorer.

**Gates. Both must pass, and the run must not be interrupted, before any class other than INCONCLUSIVE can be scored.**
- **G-R (reproducibility, arm A).**
  - For each n ∈ {3, 4}, at least 5 **random** (non-embedded) starts reach a J within 10⁻⁶ relative of that n's best J.
  - The best J over random starts alone, across n ∈ {2, 3, 4}, is within 10⁻⁶ relative of J_min, so the embedded two-state start cannot carry the result alone.
- **G-C (positive control, arm C).** The same code, counts and seed scheme at the same point under the **edge** cap must find the **expected** improvement: s ≥ 0.20 at the J minimum, taken as the smallest s over arm C's tie set (D1). This is SC-B4's bar (`speed-cost RESULTS.md:16`), which was met at G ≤ 100 and fixed ε, not at G = 10⁴ at the J minimum, so the gain is expected rather than known. If arm C does not reach it, the search is too weak to score.
- **Interruption.** If either arm stops before its fixed task count finishes, for any reason including the CPU budget of section 5, the outcome is INCONCLUSIVE. This replaces SC-B2's "scoring uses only what completed" (`speed-cost PREREG.md:75`).

**Classes (exhaustive; exactly one applies).**

| Class | Condition | Meaning | Odds, given the gates pass and no interruption | Unconditional odds |
|---|---|---|---|---|
| INCONCLUSIVE (search-limited) | G-R or G-C does not pass, **or** either arm is interrupted, **or** a code gate of section 4 does not pass, **or** the tie set's designs fall in more than one of the three classes below | The search cannot tell a real miss from a weak search. Location measurement/code, which is admissible only because this gate is declared here (`process/PROCESS.md` §1 item 6) | — (post-gate straddle ≈ 0) | 0.27 |
| HIT | Gates pass, and every design in the tie set has −0.10 ≤ s ≤ 0.10 **and** ρ₄ ≥ 0.9 ρ₂ | The two-state copy sets both the excess and the Clausius deficit at saturation, within n ≤ 4 | 0.62 | 0.45 |
| MISS-LOW | Gates pass, and every design in the tie set has s > 0.10, **or** has −0.10 ≤ s ≤ 0.10 with ρ₄ < 0.9 ρ₂ (reason "ρ < E"), in either case | A richer memory removes more than 10% of the excess, or keeps the excess while lowering the deficit. N1's 1/ln G scaling belongs to the two-state class | 0.33 | 0.24 |
| MISS-HIGH | Gates pass, and every design in the tie set has s < −0.10 | The J-minimizer moves to a design with a larger excess at a lower ε | 0.05 | 0.04 |

**Arithmetic of the odds.** 0.27 + 0.73 × (0.62, 0.33, 0.05) = 0.27 / 0.4526 / 0.2409 / 0.0365, printed as 0.27 / 0.45 / 0.24 / 0.04, sum 1.00.
- **The ρ condition.** I put about 0.03 on |s| ≤ 0.10 with ρ₄ < 0.9 ρ₂. That case needs an equal excess together with an İ_M larger than rL, which a copy-like design does not have.
- **The straddle case.** A post-gate tie set that straddles a class boundary is judged ≈ 0.
- **Interruption** adds about 0.02 to INCONCLUSIVE.
- **The search-limited share.** The remaining INCONCLUSIVE mass is search weakness at G = 10⁴ near the wall (section 0).

**Reported, not scored.**
- ρ₄ against the original line of `DERIVATION.md:122` (within 20% of 0.081).
- s and ρ₄ for the secondary grid (arm S).
- The fitted slope of ρ₄ against 1/ln G over arm S.
- Arm S's interruption does not change the class.

**Deviation from the source line, logged before the lock** (`DEVIATIONS.md`, entry D0). The bar in `DERIVATION.md:122`, "the best n ≤ 4 ρ at G = 10⁴, w/G = 1 is within 20% of the two-state value 0.081", is replaced by s with SC-B2's 10% line plus the ρ₄ ≥ 0.9 ρ₂ condition. Reasons:
- The 20% has no stated basis.
- ρ is steep in ε*/wall: at G = 10⁴, ρ₂ = 0.034, 0.081 and 0.155 for w/G = 0.3, 1 and 3 (section 2). So ±20% in ρ is a small shift in the optimum.
- SC-B2's Q_frac with its 10% line is the repository's own measure for the same question (`speed-cost PREREG.md:49`, `:56`).
- The added ρ condition keeps a HIT from hiding a fall of the deficit that N1 is about.

Scoring is `checks/jrsat_score.py`, which applies these rules; nothing is scored by hand.

## 4. Code gates (if one does not pass, the location is measurement/code and the class is INCONCLUSIVE)

1. The n = 2 numeric J optimum in arm A equals the closed-form J₂ within 10⁻⁶ relative.
2. Every design in the tie set is admissible (section 1).
3. No admissible design has E_d < −10⁻⁶ or ρ_d < −10⁻⁶ (below the proved floors, `CORE.md:70`, `:74`), ρ_d > E_d + 10⁻⁶ (against Lemma A, `DERIVATION.md:24`), or a non-finite E_d or ρ_d (ρ is set to ∞ when İ_M ≤ 0) (D1).
5. An arm with no admissible design scores INCONCLUSIVE (D1).
4. The scorer's recomputed E₂, ρ₂ and ε* equal `checks/jrsat_reference.out` to the printed digits.

## 5. Search space, seeds, budget, stopping rule

- **Decoder classes.** n ∈ {2, 3, 4}. For each n, k memory states decode to 0 and the rest to 1, for k = 1..⌊n/2⌋: one class for n = 2 and 3, two for n = 4 (`sc_lib.labelings`).
- **Search space and solver.** Rates are searched as W = G eˣ with z ∈ [ln 10⁻⁹, 0] per world state (so every W ≤ G), and the exit cap is an inequality constraint in arms A and S. Objective: J. SLSQP (scipy), `ftol` 10⁻¹⁴, `maxiter` 400, then one polish pass from the end point.
- **Starts.** Per (point, n, decoder class): n = 2, 20 random plus 1 embedded; n = 3, 150 random plus 1; n = 4, 100 random plus 1. These are the counts of `speed-cost PREREG.md:73`. The embedded start is clones of the closed-form two-state copy at the two-state ε* (`sc_lib.embedded_two_state_start`). Arm A has 374 tasks, arm C 374, arm S 2,992.
- **Seeds.** Master seed 20261129. Per-start generator `np.random.default_rng([20261129, arm_index, point_index, n, class_index, start])`, with arm_index A = 0, C = 1, S = 2, and +10 in toy mode.
- **Budget.** 18 CPU-hours per arm, as the summed process CPU time of all workers, which equals SC-B2's "CPU cap: 3 hours per arm; 6 worker processes" (`speed-cost PREREG.md:75`). Every worker is single-threaded (thread variables set to 1) at nice 19, up to 6 workers. SC-B2's n = 4 starts took about 25–40 s each under load (`speed-cost DEVIATIONS.md`, 12:20 AM entry). At that rate arm A needs roughly 3 CPU-hours, inside the budget.
- **Stopping rule.** Fixed counts. No adaptive stopping and no extra starts after seeing a result. Passing the CPU budget before the fixed counts finish, or any other stop, sets `interrupted = true` and the class is INCONCLUSIVE (section 3). An exception raised inside one task's solve is recorded in that task's output and the task finishes inadmissible (`ok` false); the arm continues and must still finish its fixed count, and the scorer prints the number of such tasks. Any stop of the arm itself is still an interruption (D1).

## 6. Assumptions added (all of them, so none is silent)

1. A dissipative bipartite jump memory with local detailed balance at one bath temperature. The heat is the memory's own transitions only.
2. The cap is on the total exit rate of every memory state, per world state (arm A). The per-edge cap is a different reading, excluded from scoring.
3. Every rate is at least 10⁻⁹ G, so every transition is reversible and the heat is finite. This introduces about 10⁻⁷ relative error, and at G = 10⁴ the floor rate is 10⁻⁵.
4. Hamming error of a fixed decoder per class, in the steady state. Heat and learning rate are steady-state averages.
5. n ≤ 4 memory states. The continuous-state and many-state limits are not searched.
6. The telegraph class only: symmetric, with equal flip rates. The horizon reading is an input (`DERIVATION.md:11`, `:94`), and no real system is used.
7. No cost of reading the decoder is charged.
8. The search is local and one-sided.
9. The ruin constraint is inactive, as in `jacobson PREREG.md:69`.

## 7. Disclosures before the lock

- **Two-state values only.** The author computed the closed-form two-state values of section 2 before this file, and a box reader computed the same two-state values independently (ρ₂ = 0.0813, ε* = 2.001×10⁻⁴). No n ≥ 3 design was computed at any point in this folder's grids.
- **Earlier results the odds were set with.** The odds were set knowing SC-B2's outcome (no n = 3, 4 design below the copy at 13 fixed-ε points, with thin reproducibility at G = 1000) and SC-B4's (51–56% removed under the edge cap).
- **Where the design came from.** The bar, gates and classes came out of an unmerged box memo and four rounds of non-author box reads of it (29 Nov 2026). Those reads changed the bar from ±20% in ρ to s with a 10% line plus the ρ condition, added G-R, G-C and INCONCLUSIVE, and set the budget and interruption rule. No search was run in any round.
- **Not executed.** `checks/jrsat_run.py` and `checks/jrsat_score.py` were compiled and not executed. They have not been toy-run.

## 8. Order of work

0. This lock commit is pushed, and `git ls-remote` shows it.
1. A gate read of the `Gate` section and the formulas it cites, by a **non-author** reader, committed in this folder as `gate_read.md` and pushed before any run (`process/PREREG_GATE.md` section 2 and its launch rule at `process/PREREG_GATE.md:27`, which carries this step on `main` since `5445d61`). A stop is one ledger line.
2. Chad's OK to run this rung 4 test before rung 3 has a logged outcome (section 0; the rung order at `theory/PHYSICS_CHAIN_2026-11-23.md:112` was agreed by Chad and Ace). No toy or scored run starts before that OK is given.
3. The launch rule, from a fresh clone at the commit that carries the gate read, with `LOCK.txt` verified first: `nice -n 19 python3 checks/jrsat_run.py --arm A --toy`, then `--arm C --toy`, then `checks/jrsat_score.py --toy`. Their outputs and the hashes of those outputs are pushed before the scored run.
4. The scored run, from a fresh clone at that commit, at nice 19 with thread variables set to 1: `checks/jrsat_run.py --arm A`, then `--arm C`, then `checks/jrsat_score.py`, then `--arm S` (reported only). Outputs are committed.
5. `RESULTS.md`, one row per bar, with the outcome reported plainly whatever it is.
6. An independent read before merge. The PR is not merged by the author.
