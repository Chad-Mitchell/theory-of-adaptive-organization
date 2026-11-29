# Run log (appended lines only; not a locked file)

- 29 Nov 2026, 7:57 AM ET (America/New_York). **Chad's OK (PREREG section 8, step 2).** Chad gave his OK in chat to run this rung 4 test (JR-N1-SAT) before rung 3 (Q-RECORD) has a logged outcome. The rung order at `theory/PHYSICS_CHAIN_2026-11-23.md:112` was agreed by Chad and Ace. This note adds no result. Locked files are unchanged: `LOCK.txt` verifies at the gate-read commit `5d12baf`.
- 29 Nov 2026, 7:58 AM ET. **Toy runs (PREREG section 8, step 3; launch rule `process/PREREG_GATE.md:27`).** Run from a fresh clone at `6080388`, which carries the gate read, after `LOCK.txt` verified. Commands: `nice -n 19 python3 checks/jrsat_run.py --arm A --toy`, then `--arm C --toy`, then `checks/jrsat_score.py --toy`, with thread variables set to 1. The toy point is G = 50, w/G = 0.5, with 3 random starts plus 1 embedded per class.
  - Results: arms A and C each finished 16 of 16 tasks, not interrupted, with 0 recorded task exceptions. The n = 2 code gate gap is 0.00e+00.
  - The toy prints G-R FAIL because n = 3 has only 3 random starts in toy mode, below the 5 that G-R needs, so the toy printed INCONCLUSIVE. That is by construction, and no bar applies in toy mode. G-C printed s = 0.4819.
  - Outputs: `checks/toy_run_{A,C}.json`, `.log`, and `checks/toy_score.out`. Hashes are in `TOY_OUTPUTS.sha256`, pushed before the scored run.
