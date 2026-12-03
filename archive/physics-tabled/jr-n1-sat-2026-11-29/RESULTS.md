# Results ledger: JR-N1-SAT, does a memory with up to four states keep the two-state Clausius deficit at the cost minimum, under the exit cap?

**Lock reference:** `theory/jr-n1-sat-2026-11-29/PREREG.md`, sha256 `17f16c7fe987ab82aa7af8d53e164560d638da3a66351f23e4dded125fd74e25` (first line of `LOCK.txt`).
- Lock commit: `10f3077`. Gate-read fixes before any run: `ae64585` (D1, `DEVIATIONS.md`).
- Non-author gate read: `gate_read.md`, PASS, commit `5d12baf`.
- Chad's OK to run rung 4 before rung 3: `RUN_LOG.md`, commit `6080388`.
- Toy runs and their hashes: `TOY_OUTPUTS.sha256`, commit `63ddc7f`, pushed before the scored run.
- Scored outputs of arms A and C: committed and pushed in `82147a0` **before** `checks/jrsat_score.py` was run.
- Score output: `checks/jrsat_score.out`, run once, unchanged.
- All of this is on branch `jr-n1-sat-2026-11-29`, Sunday 29 November 2026 (America/New_York).

## Answer in plain words

**HIT, in this class, at this point.** The class is:
- a bipartite jump memory with 2, 3 or 4 states, local detailed balance, and every memory state's total exit rate capped at G (the exit cap);
- a symmetric telegraph world with r = 1;
- cost J = Q̇/kT + w·ε, at G = 10⁴ and w/G = 1.

In that class, the search found no 3- or 4-state memory that costs less than the symmetric two-state copy. At the cost minimum, the excess over the telegraph floor and the Clausius deficit both equal the two-state values: s = 0 within 6.5 × 10⁻⁷, and ρ₄ = 0.081265 = ρ₂.

So N1's candidate number, the two-state Clausius deficit with its 1/ln G scaling (`theory/jacobson-route-2026-11-28/DERIVATION.md:110`, `:120`), was not found to be an effect of restricting the memory to two states, at the best design found for n ≤ 4 at this point. The eight secondary points (arm S, reported only) show the same.

**The search is one-sided.** A HIT means no better design was found among n ≤ 4 with the locked starts. It does not prove that none exists.
- **Not shown yet:** n ≥ 5 or continuous-state memories; a proof for general n; that the exit cap is the right physical speed cap (an assumption, PREREG section 6).
- **Nothing here touches the horizon mapping,** which stays an input. Nothing here derives gravity, Jacobson's equation, quantum mechanics or holography.

This is a Part 1 search result in a toy class we built, inside the stated model (G4 reach (a)); it is one application, not a test of the hypothesis.

## Ledger

| prediction_id | locked_prediction (value/band; odds) | outcome (OBSERVED) | miss (signed size & direction, or HIT + info) | location | stake_x_info | update | breach_check |
|---|---|---|---|---|---|---|---|
| JR-N1-SAT (TEST, headline) | HIT iff \|s\| ≤ 0.10 with ρ₄ ≥ 0.9 ρ₂ for every design in the arm A tie set, given that G-R, G-C and the code gates pass and there is no interruption. Otherwise MISS-LOW (s > 0.10, or \|s\| ≤ 0.10 with ρ₄ < 0.9 ρ₂), MISS-HIGH (s < −0.10), or INCONCLUSIVE. Odds unconditional: INCONCLUSIVE 0.27, HIT 0.45, MISS-LOW 0.24, MISS-HIGH 0.04. Given the gates pass: 0.62 / 0.33 / 0.05 | The tie set is 24 designs within 10⁻⁹ of J_min = 11.206055634 = J₂: 21 with n = 2 and 3 with n = 3. s spans \|s\| ≤ 6.5 × 10⁻⁷. ρ₄ ranges from 0.0812646 to 0.0812647, against 0.9 ρ₂ = 0.073138. All 24 are in HIT, so there is no straddle. **CLASS: HIT** | HIT. Information −ln 0.45 = 0.80 nats unconditional, or −ln 0.62 = 0.48 nats given the gates | — | medium | N1's register row (`DERIVATION.md:98`) narrows to n ≤ 4 at G = 10⁴, as PREREG G5 says. It is not removed | Lock hashes verified before each run step; outputs committed before scoring; no edits to locked files |
| G-R (gate, arm A) | Each of n = 3 and n = 4 has ≥ 5 random starts within 10⁻⁶ of that n's best J, and the random-only best is within 10⁻⁶ of J_min | n = 3: 132; n = 4: 153. The random-only best is 11.206055634, equal to J_min | pass | — | — | — | — |
| G-C (gate, arm C, edge cap) | s ≥ 0.20 at the J minimum, smallest s over arm C's tie set (D1); the gain was expected, not known | s = 0.4342. The tie set is one n = 4 design with E = 0.045983 and J = 10.707298 (4.7% below J₂) | pass | — | — | — | — |
| Code gates 1–5 (PREREG section 4) | (1) n = 2 numeric J within 10⁻⁶ of closed form; (2) tie set admissible; (3) no E or ρ below −10⁻⁶, no ρ > E + 10⁻⁶, no non-finite value; (4) recomputed reference equals `jrsat_reference.out`; (5) no empty arm | (1) gap 4.8 × 10⁻¹⁶. (2) holds by construction. (3), (4) and (5) printed no reason. Admissible: arm A 371 of 374 (3 n = 4 tasks over the cap tolerance, `capviol` 1.5 × 10⁻⁷ to 5.3 × 10⁻⁶); arm C 374 of 374. **Recorded task exceptions (D1): 0 in A, 0 in C** | pass | — | — | — | — |

## Reported, not scored (PREREG section 3)

- **The original line of `DERIVATION.md:122`** (ρ₄ within 20% of 0.081) holds for all 24 tie-set designs.
- **Arm S** (8 secondary points; `checks/jrsat_report_S.out`):
  - Every point finished with 0 task exceptions and 370 to 374 of 374 admissible.
  - At every point the J minimum equals the closed-form J₂, |s| ≤ 5.7 × 10⁻⁷, and ρ₄ equals ρ₂ to the printed digits.
  - The best n = 3 J is 2 × 10⁻¹⁰ to 3 × 10⁻⁹ above J₂, and the best n = 4 J is 9 × 10⁻⁹ to 4.5 × 10⁻⁸ above. No design anywhere is below J₂.
- **Slope of ρ₄ against 1/ln G** over arm S:
  - w/G = 0.3: 0.3218 (intercept −0.0017; three G values, least squares);
  - w/G = 1: 0.7647 (−0.0025; the two-point line through G = 10² and 10⁶, since G = 10⁴ is the primary point in arm A);
  - w/G = 3: 1.4362 (−0.0011).
  - The intercepts near 0 are consistent with ρ ∝ 1/ln G over G = 10² to 10⁶; with every optimum the copy, this restates the closed form and is not a separate test.

## Speed (investigated; changes no class)

PREREG section 5 estimated "roughly 3 CPU-hours" for arm A. The run took 283 CPU-s for arm A, 181 for C and 2,068 for S, about 38 times less than estimated.

**Cause: the estimate's input was wrong, not the search.**
- The prereg took SC-B2's "25 to 40 s each" per n = 4 start as a CPU figure. That entry (`theory/speed-cost-2026-11-27/DEVIATIONS.md:6`) is wall time on a box at load average 30 to 60 from other jobs, and the same entry gives "the 1.6 s I profiled".
- Here the box load average was about 2.5 with 6 workers on 8 cores. The measured cost is 1.17 CPU-s mean per n = 4 task in arm A (two SLSQP calls) and 0.30 s per n = 3 task, consistent with that 1.6 s profile.
- SC-B2 also posed a different problem, heat at a fixed error with an error constraint, at 13 points.
- The locked estimate was off, on the safe side of the 18 CPU-hour budget. It is a process miss in the plan, reported here; it moved no bar.

**Solver check** (`checks/post_run_speed_diag.py`, `.out`). The JSONs do not record SLSQP exit statuses, so this script replays 38 arm A tasks: all 16 n = 3 and 22 n = 4 tasks that are embedded or have every 10th random start. It runs them through the unchanged `jrsat_run.work` and records each SLSQP call. The replay reproduces the committed J exactly, 38 of 38.
- **n = 3:** the first solve ended with status 0 (converged) in 13 of 16 calls, with a median of 152 iterations. The other 3 stopped at the iteration cap (status 9). The polish converged in 16 of 16.
- **n = 4:** **the first solve stopped at the 400-iteration cap in 20 of 22 calls, and the polish in 11 of 22**, with a median of about 10,000 function evaluations per call. So the n = 4 runs are fast because each evaluation is cheap (about 0.1 ms), not because SLSQP quit early. But n = 4 is often not converged to 10⁻¹⁴.
- **Effect on the HIT.** An n = 4 memory contains the two-state copy, so its true optimum is at most J₂. The best n = 4 designs end 1.1 × 10⁻⁸ and 3.6 × 10⁻⁸ above J₂, from above, never below; the median random start ends 4.8 × 10⁻⁷ above. This is iteration-capped approach to the copy, inside the 10⁻⁶ G-R tolerance and far inside the 0.10 line.
- **The search can find better designs when they exist.** Under the edge cap (arm C), 46 of 150 random n = 3 starts and 57 and 69 of 100 random n = 4 starts per decoder class reach a J more than 10⁻⁶ below J₂. Under the exit cap (arm A), 0 of 350 do.
- **The weak points:** n = 4 is not converged to solver tolerance, and arm C's best design was reached by only 2 of 101 starts. A cheaper design that SLSQP does not reach in 400 iterations from these starts is not ruled out. This is the one-sided search the prereg names.

## What is known, what is new

- **Known on `main`, not claimed here:**
  - Lemma A, 0 ≤ ρ ≤ E with equality at the two-state copy (`DERIVATION.md:24`);
  - the two-state closed form (`DERIVATION.md:94`–`:110`);
  - SC-B2's Q_frac = 0 for n ≤ 4 at fixed ε and G ≤ 1000 (`speed-cost RESULTS.md`).
- **What this run adds, in the class:**
  - At the J minimum, not at a fixed ε, and at G = 10⁴ (secondary 10² and 10⁶), no 3- or 4-state memory under the exit cap was found below the two-state copy.
  - So the excess and the Clausius deficit at the cost minimum, at the best design found for n ≤ 4, are the copy's.
  - Under the per-edge cap the same code finds a 43% excess reduction, so the result depends on the cap.
- **Not shown yet:** n ≥ 5 or continuous-state memories; a bound for general n; the physical status of the exit cap; any horizon step. Rung 3 (Q-RECORD) still has no logged outcome. This test ran ahead of it on Chad's OK, and the rung order in `theory/PHYSICS_CHAIN_2026-11-23.md:112` is otherwise unchanged.

## Deviations

- D0 (bar) and D1 (gate-read fixes) were both made before any run (`DEVIATIONS.md`).
- No deviation was made during or after the run: no locked file changed, no rerun, no other scoring.
- `checks/jrsat_report_S.py` and `checks/post_run_speed_diag.py` are post-run reports, not on the scored path.
- `checks/jrsat_run_driver.log` was committed in `82147a0` and later had the arm S lines appended.

## README and claim map

PREREG section 0 proposes no re-rank of the README table (row PHYS-CHAIN-6), so `README.md` is unchanged. Row PHYS-CHAIN-6 still reads correctly: the rungs are open.

PREREG section 3 G5 says that after a HIT the N1 register row narrows to n ≤ 4 at G = 10⁴. That register row is `DERIVATION.md:98`, in a different folder, and this PR does not edit it.
- The narrowing is stated here and in one clause added to the existing claim-map row JR1 in `measurement/CLAIM_MAP_v2.md`. The clause names this file.
- JR1's status ("open", "not a result") and its source cell are unchanged.
- The repository check `tools/check_claims.py` (ledger-1) requires that every folder with scored results be named in a claim-map row.

## Next measurement

1. A proof attempt, not more search: for a bipartite jump memory under the exit cap, show that the J minimum over all n is the two-state copy. A dynamical-activity or speed-limit bound is the natural tool. This is PREREG G5's first next step, and the step SC-B2's RESULTS also names.
2. Any further search goes in a new locked prereg. It should:
   - cover n = 5 and 6;
   - record SLSQP exit status and iteration counts;
   - raise the iteration cap for n ≥ 4, or require convergence status 0 for G-R;
   - add a reproduction requirement on the control arm's optimum;
   - take the runtime estimate from the toy run's recorded CPU time (`cpu_s`).
3. Route 5 (`DERIVATION.md:122`, second step), if item 1 holds.
