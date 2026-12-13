# Theorem 5 supplement (Paper 1)

Complete proof of Theorem 5 of ../NOISY_SENSOR_PAPER.tex (finite response rate: H_Γ − H_fast = Θ(r√(r/Γ)) under a per-state
exit-rate cap), with explicit intervals and constants, as requested by Open Problem 4. Paper 1 version 4 (Appendix B) folds this proof into the paper; this folder is the standalone write-up and the verification code behind it. The Zenodo version 3 of the paper carries only the sketch.

At the benchmark e = 0.2, D = 0.35: c1(∞) = 1.417·10⁻⁴ in the lower bound (all Γ > 0) and c2 = 9.14 in the upper bound (Γ ≥ 6.88).

| File | What it is |
|---|---|
| THM5_PROOF.md | The proof: lower bound (Steps 1–5), upper bound (Step 6), restoring r, audit of the paper's sketch, open items |
| STATUS.md | What is proved, constants, gaps in the paper's sketch, open items, confidence |
| verify_thm5.py | Numerical checks of every lemma with the explicit constants |
| thm5core.py, thm5const.py | Model functions and constant computations used by the checks |
| astra_interval_check.py | Interval-arithmetic check of the benchmark constants |
| verify_output.txt | Captured output of one full run of verify_thm5.py |

## Run

    pip install numpy scipy mpmath        # Python 3
    cd papers/paper1/theorem5
    python3 verify_thm5.py                # about 2 minutes; fixed random seed; last line: TOTAL PASS 7480  FAIL 0
    python3 -B astra_interval_check.py    # a few seconds
