# DEVIATIONS: `theory/bicausal-delay-2026-11-29/PREREG.md`

*Appended lines only, each dated (America/New_York), each naming what changed from the locked text, when, and whether any result had been seen. The lock is `LOCK.txt` in this folder.*


- D1, 29 Nov 2026 (after the lock `3f6eb89` and the gate read `e04dbf5`, before any scored run; only the toy point of §7 step 2 was computed). **How the helpers read points the locked text leaves open.** No result at a scored or reported point had been seen.
  - Toy counts. "Stage counts divided by 8" is read as the start counts of §3 item 2 (a), (b), (c) and stage 3, rounded up (heat 8, 16, 1, 8; R1 2, 4, 1, 2), with class (c) taking the first structured start. The stage-1 grid is kept at its full 11,664 designs, because it is the grid of §3 item 1, not a start count, and its CPU time is the largest part of an R1 item, which the budget check needs.
  - Toy generator indices: setting 5 and delay 5, outside every scored index.
  - Random starts (§3 item 2 (b)): the draw order per start is ln γ_A, c_A, ln γ_B, c_B; the first half use uniform c, the second half log-uniform c. §3 fixes the generator but not this order.
  - R1 quadrature at epsrel 1e-11 (§3 item 4) is applied by binding `delay_model._int` to that tolerance for the call; `delay_model.py` is not edited (its hash in `LOCK.txt` still matches). The KKT check of §3 item 6 (ii) for R1 uses the same 1e-11 quadrature, because a central difference with step 1e-6 of a 1e-9 quadrature carries noise of about 1e-3 of J into the derivative. §3 does not say which tolerance the KKT check uses.
  - KKT: a coordinate counts as on a bound when it is within 1e-12 of it.
  - Moments agreement (§3 item 6 (iii)): relative per moment; where a spectral moment is exactly 0 (c = 0 gives zero cross moments), agreement within 1e-14 absolute counts.
  - Calibration (§5.6 (ii)): λ_cal is also reported as not found when R1's symmetric copy level at λ = 1 is above the heat-priced one (the other end of the same bracket). Monotone means the visited points, sorted by λ, have non-increasing copy level within 1e-9. The driver runs the calibration alone once every earlier item has finished; its CPU time counts in the 24-hour budget.
  - The 3-hour item cap is checked between L-BFGS-B iterations and every 100 grid points, so an item can overrun by one iteration.
