# Preregistration: does the whole-site boundary move on the longer horizon?

**Status: draft for a future lock; not executed or scored.** Freeze this text, helper hashes and toy-only checks in a new theory folder; obtain the independent G1–G5 paper check and follow the launch order of `process/PREREG_GATE.md:13–32` before any scored computation. No peeking, pilot on scored inputs, change of threshold or reuse of the historical score.

## Gate

| Field | Locked commitment proposed here |
|---|---|
| G1. Miss | Primary prediction: integer radius pair **(2,3)**, not (2,2), on the 121-site path at times 1 and 4. Any other pair misses, even if the smooth ratio hits. Moderate miss risk: rounding a crossing near a bin edge can change the second integer by one. |
| G2. Not an identity | The infinite-path walk has second moment 2t; that identity does not determine the finite-path 5% conditional variance shell. The crossing depends on a finite-path Schur complement at each horizon. No new radii or profiles have been evaluated for this draft. The 61-site follow-up at the original times already ran. |
| G3. Rival | A plateau extrapolation predicts (2,2); a ballistic smooth width predicts a ratio 4 rather than 2 (extrapolating the previous smooth time-1 crossing to the nearest enclosing site gives 6 at time 4). Primary resolution is one site; the secondary ratio has independent fixed bands below. |
| G4. Reach | Model check of the integer-scaling reading at CORE §7 and T44, not a test of the exact screening/heat theorem or of a measured physical field. |
| G5. Update | A primary hit supports a finite-bin explanation that transfers to this longer horizon, not a universal exponent. A miss retains the open integer-radius question and rules out that specific transferred bin prediction; diagnose tails versus bin edges from this run only after scoring. |

## Class, statistic and scoring order

Use the explicit next geometry of `theory/boundary_checks/PREREG_CROSSING.md:39–43`, distinct from both historical runs. Open, unweighted path with 121 sites, center 60, Q=I+combinatorial Laplacian, present X∼N(0,Q⁻¹). For t in (1,4) let w be row 60 of exp(−tQ). For observed central sites of radius r let U be their complement. Compute Δₜ(r)=w_U Q_UU⁻¹ w_Uᵀ (zero for empty U), ρ=Δ(r)/Δ(0). This is conditional variance of the conditional-mean target, **not** heat-kernel tail mass. Compute all integer r=0,…,60, in that order. Record unrounded numbers, denominator, crossing brackets, smallest integer r with ρ≤1/20 (exact equality belongs to the lower radius). Lock both individual radii, not just their ratio.

1. Score the pair against (2,3). Rationale uses only the *old* time-1 smooth radius 1.468305301389 and the diffusive transfer ×2; it is an extrapolation, not a calculation on the new path. Do not select times or tolerances in response to a measured pair.
2. Separately score the original named smooth extrapolation. For first adjacent r,r+1 bracketing 1/20, interpolate linearly in log ρ; on exact equality use that integer. Report r*(4)/r*(1); hit iff in [1.7,2.3], inclusive. Rival ballistic band [3.4,4.6]. No finite positive bracket or intervening zero before the log crossing: smooth miss. A smooth hit never changes the primary score.
3. Evaluate the matrix functions/linear systems with validated intervals (increase precision 80,160,320 decimal digits if needed). Require finite positive Δ(0), containment of the threshold decision for every decisive comparison, smooth ratio interval width <10⁻⁸ and no band endpoint ambiguity. Unresolved numerical equality after 320 digits is **unscorable**, not a hit; no post-hoc tolerance. Nonmonotonic exact Δ or negative variance is an implementation failure; archive before fixing and do not silently rerun. No seeds, fit, alternate path, or fitted exponent.

Historical record: `theory/BOUNDARY_SUFFICIENCY_2026-11-22.md:21,133–137`. Ratio 1 at times 1/2 and 1 remains an integer miss whatever happens here; 2.067863694520 was a different smooth statistic. Report all four hit/miss combinations without combining scores.
