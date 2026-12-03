# Gate read: `theory/jr-n1-sat-2026-11-29/PREREG.md`

*Sunday 29 November 2026 (America/New_York). Reads the `Gate` section of `PREREG.md` and the formulas it cites, per `process/PREREG_GATE.md` section 2 and its launch rule (`process/PREREG_GATE.md:27`). Lock commit `10f3077a4f9ed35650b127984eb22da6575ca1ca`, then gate-read fixes in `ae64585cdd3bf1da06973dcd80812c2fad82d544` (D1), after a clean merge of `main` `5445d61` (`2b2a41f`). `PREREG.md` sha256 `17f16c7fe987ab82aa7af8d53e164560d638da3a66351f23e4dded125fd74e25`, the first line of `LOCK.txt`. **Reader:** a non-author reader, a separate agent session that did not write the prereg, its memo or its checks. Two passes: a full read of the lock (BLOCK on one code-vs-text item, B1) and a delta read of `ae64585` (PASS). No search, toy run or scoring was executed by the reader.*

| ID | G1 | G2 | G3 | G4 | G5 | Pass or stop |
|---|---|---|---|---|---|---|
| JR-N1-SAT | Named: MISS-LOW (s > 0.10, or \|s\| ≤ 0.10 with ρ₄ < 0.9 ρ₂) and MISS-HIGH (s < −0.10); unconditional miss odds 0.24 + 0.04, not about 0 | Passes for n = 3, 4: the J minimum under the exit cap has no closed form and no proof on `main` (`CORE.md:70-74`, Lemma A `DERIVATION.md:24` bound from below only); n = 2 labeled CONSISTENCY_CHECK | Passes: the two-state reading predicts s ≈ 0, ρ₄ = ρ₂ = 0.081265; the richer-memory reading (`DERIVATION.md:122`) predicts s > 0.10 or ρ₄ < 0.9 ρ₂; the gap of 0.10 in s is far above the ~10⁻⁶ resolution at a reproduced optimum | (a), with a route to (b) through `DERIVATION.md:98`, `:110`, scoped by `CORE.md:74` | Different after a hit (register row narrows to n ≤ 4 at G = 10⁴), a miss (N1's 1/ln G belongs to the two-state class) and INCONCLUSIVE (stronger search, new folder) | **Pass** |
| n = 2 reference | — | Fails, as labeled: closed form (`checks/jrsat_reference.out`, rerun byte-identical by the reader) | — | — | — | Reported only |

**Outcome: PASS, 0 blocking.**

**What was checked beyond G1–G5.** Exit cap quotes verbatim (`jacobson PREREG.md:69`, `speed-cost PREREG.md:32`) and enforced as Σ_{j≠i} W[x,i,j] ≤ G in `jrsat_lib.solve_J`; the edge cap only in control arm C. G-R counts random starts only, so the embedded copy cannot carry a HIT. Classes are disjoint and exhaustive, in text and in `cls_of`. Odds sum to 1. The 18 CPU-hour budget, interruption and unfinished tasks score INCONCLUSIVE. All `LOCK.txt` lines verify and `tools/verify_locks.py` passes. Code matches text: objective, bounds, solver settings, start at ε*, symmetric n = 2 code gate, seed tuple, scorer constants, and (after D1) code gates 3, 4 and 5 and G-C on the smallest s.

**Non-blocking notes.**

1. **Rung order.** This is rung 4 work before rung 3 (Q-RECORD) has a logged outcome (`theory/PHYSICS_CHAIN_2026-11-23.md:112-116`, `README.md:82`). The departure is disclosed in PREREG section 0 and section 8 step 2: no toy or scored run starts before Chad's OK. This read does not give that OK.
2. **Empty result list.** `checks/jrsat_score.py` reads `A['results'][0]` for G and w/G before the empty-arm check, so an arm A file with zero results (only possible when the arm was interrupted) raises instead of printing INCONCLUSIVE. No class can be printed wrongly; the run file already records `interrupted = true`, which is INCONCLUSIVE by section 3. Fix it if the scorer is ever re-locked (take G, w/G from `PRIMARY`/`TOY` constants).
3. **Recorded task exceptions** (D1) are inadmissible tasks, treated like an SLSQP failure; their number is printed and should be reported in `RESULTS.md`. A large count with G-R passing should be read as a weaker search than the counts suggest.
4. **Gate numbering.** Section 4 lists gates 1, 2, 3, 5, 4 (5 added before 4). Cosmetic.
5. The search is one-sided (PREREG section 0, Gate summary). A HIT means no better design was found among n ≤ 4 with the stated starts; a MISS is conclusive for existence. `RESULTS.md` must say so.
