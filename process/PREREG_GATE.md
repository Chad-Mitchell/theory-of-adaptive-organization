# PREREG GATE: no run unless the prediction can miss

*Tuesday 24 November 2026 (America/New_York). Maintained process rule, in the same family as [`PROCESS.md`](PROCESS.md) and [`MISS_LOG_TEMPLATE.md`](MISS_LOG_TEMPLATE.md). It adds no result. `THEORY.md` and `CORE.md` are not edited. Locked preregistrations keep their text. The process miss that prompted it is logged in [`misses/2026-11-24_T84_T84b_T85.md`](misses/2026-11-24_T84_T84b_T85.md).*

> **The law of adaptive organization (hypothesis): Across adaptive systems that qualify ahead of time, measured costs, mistakes, and survival limits predict which reachable designs are favored. Independently measured reachability and selection dynamics predict how often those designs appear and how fast. With strong selection and enough time, observed costs settle within a calculable distance of the best reachable safe design.** (`CORE.md:7`)

## 1. Why, from the cost

Apply the cost to our own research (`process/PROCESS.md:9-13`). A hit carries information only in proportion to its risk: a sure-thing hit gives \(-\ln p\to 0\) bits and still pays read and review cost \(A+L\) (`process/PROCESS.md:28`). A run whose outcome is fixed by the formulas it starts from therefore has expected information about 0 and a positive cost. Spend goes where expected miss size times stake is largest (`CORE.md:54`). Stake rises with reach: our own toy setup, then a stated claim in `CORE.md` or `THEORY.md`, then a real system or external data.

A line that says "Can it fail: yes" is not enough. T84, T84b and T85 each had one (`theory/dephasing-crossover-2026-11-24/PREREG.md:5`, `theory/dephasing-refresh-2026-11-24/PREREG.md:5`, `theory/ctc-fixed-point-2026-11-24/PREREG.md:5`, all on Forge's fork) and the scored bars of T84 and T84b, and five of T85's ten, still could not miss inside the locked cost (independent review, fork PRs #24, #28, #29). The gate below asks for the things that line skipped.

## 2. The gate (a section titled `Gate`, at the top of every new prereg, before any code or data)

| Field | What to write | Stops the run when |
|---|---|---|
| **G1. Miss** | The outcome, as a number, band or sign, that counts as a miss; and rough odds of a miss where feasible | No outcome is named, or the honest odds of a miss are about 0 |
| **G2. Not an identity** | What the outcome depends on that the locked formulas, definitions and known theorems do not already fix: external data, a selection run on realized outcomes (the EVO1 pattern, `records/tests/EVO1/PREREG_EVO.md`), dynamics with no closed form, or a statement not yet proved. If the scored value can be computed by hand from the locked cost before the run, compute it on paper | The value follows from the starting formulas, a definition, or a known theorem. Then the item is labeled `CONSISTENCY_CHECK` in its title, gets one ledger line, and is not run or reviewed as a test |
| **G3. Named rival** | A named alternative (prior art, or the simplest null) and the value it predicts for the same quantity; the gap between the two, and the resolution of the measurement | The rival predicts the same value, or the gap is inside the resolution |
| **G4. Reach** | Which level the outcome touches: (a) a toy setup we built, (b) a cited line of `CORE.md` or `THEORY.md`, (c) a real system or external data. For (a), name the result that would carry it to (b) or (c) | Level (a) with no route to (b) or (c) |
| **G5. Next step** | What we do differently after a hit and after a miss | Both outcomes lead to the same next step |

**Gate check.** Before the run, a separate reviewer reads only the `Gate` section and the formulas it cites and answers pass or stop on G1–G5: a paper check, not the full review that follows the run. A stop is one ledger line (`gate: stopped`, with the field). A run that skipped the check says so in its `RESULTS.md`; that is a process miss, never a reason to keep a result off `main`.

**What the merge gate checks (28 November 2026).** Order only, and only for `PREREG*.md` and `RESULTS*.md` side by side in the same folder: every `PREREG*.md` was last changed before the commit that first adds a `RESULTS*.md` in that folder, and none is deleted after (`tools/gate.py`); a new prediction goes in a new folder. Results kept elsewhere (a subfolder, a prefixed name, a json or RUN_LOG, or a page such as the composite contest T72/POSTLOCK-1) are checked by the reader, not by the script.

**Launch rule (written here 27 November 2026; in use since `e496428ccfb36f223528f2654315a252b46f113e`, 26 November 2026, after record-cost rounds 14–15 and QM-selection 1).** Before the run, every helper the scored path calls runs on toy inputs, and the helper's hash and the hash of its toy output are pushed with the lock or after it. The lock and those hashes are pushed, and `git ls-remote` shows them, before the run. The separate gate read (Gate check, above) is committed in the folder as `gate_read*.md` and pushed before the run as well; this is the order-of-work step that `OSC-GATE-1` and `APC-GATE-1` in `process/FAILURES.md` skipped. The run starts from a fresh GitHub clone at that commit. (Changed 28 November 2026 from "before the lock"; see `SPEED-TOY-1` and `TWOWAY-LAUNCH-1` in `process/FAILURES.md`.) A run that breaks this rule is logged in `process/FAILURES.md`.

## 3. Labels

- `TEST`: passed G1–G5. Scored and reviewed as now.
- `CONSISTENCY_CHECK`: failed G2. Allowed as a logged entry, labeled in the title and the headline, with information about 0. It never carries a support headline.
- Gate status words follow `measurement/FRAMEWORK.md` §2.3 and `process/PROCESS.md` §2. `NOT A TEST` stays the formal gate status for the same thing.

## 4. Old work

Work already scored before this gate keeps its locks. Before it is opened upstream, its memo and its row in the README open tables state, at the top, `TEST` or `CONSISTENCY_CHECK` by G2, without editing the lock.
