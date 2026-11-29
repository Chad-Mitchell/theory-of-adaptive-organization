# Deviations (appended lines only)

- D0, 29 Nov 2026 (before the lock; no search run). **The scored bar differs from the line that named this test.**
  - `theory/jacobson-route-2026-11-28/DERIVATION.md:122` sets the bar as "the best n ≤ 4 ρ at G = 10⁴, w/G = 1 is within 20% of the two-state value 0.081".
  - This prereg scores instead s = 1 − E₄/E₂, the share of the two-state excess over the telegraph floor removed at the J minimum, with SC-B2's 10% line (`theory/speed-cost-2026-11-27/PREREG.md:49`, `:56`). A HIT also requires ρ₄ ≥ 0.9 ρ₂ for every design in the tie set.
  - **Reasons:**
    - The 20% has no stated basis.
    - ρ is steep in the optimum's distance from the wall (ρ₂ = 0.034, 0.081 and 0.155 at w/G = 0.3, 1 and 3, G = 10⁴; `checks/jrsat_reference.out`), so ±20% in ρ is a small shift.
    - SC-B2's measure is the repository's own for the same question.
    - The ρ condition keeps a HIT from hiding a fall of the Clausius deficit, since Lemma A gives only ρ ≤ E.
  - The original line is reported, unscored. Location: process (choice of bar), disclosed before the lock.
- D1, 29 Nov 2026 (after the lock `10f3077`, before any run; no search, toy run or scoring executed). **Gate-read fixes** (non-author gate read of PR #326, BLOCK on item 10, B1).
  - B1: `checks/jrsat_score.py` now applies code gates 3 and 4 of section 4, using the reader's insert unchanged. Before this, a design below the proved floors would have been scored MISS-LOW (s > 1), not INCONCLUSIVE.
  - Gate 3 also fails on ρ_d > E_d + 10⁻⁶ (Lemma A) or a non-finite E_d or ρ_d (reader note N5; ρ = ∞ when İ_M ≤ 0).
  - An arm with no admissible design scores INCONCLUSIVE instead of raising an error (section 4, gate 5).
  - G-C takes the smallest s over arm C's tie set, not the largest (reader note N4; stricter).
  - `checks/jrsat_run.py`: an exception inside one task's solve is recorded and that task finishes inadmissible (reader note N2), as an SLSQP failure already did. This does not weaken the interruption rule: the arm must still finish its fixed count, any stop of the arm is an interruption, and G-R still needs 5 reproducing random starts per n. A start-construction error outside the solve still stops the arm.
  - Rung order: the order at `theory/PHYSICS_CHAIN_2026-11-23.md:112` was agreed by Chad and Ace. The text now says the scored run waits for Chad's OK to run this rung 4 test before rung 3 has a logged outcome (sections 0 and 8; reader note N1).
  - Section 8 step 1 now points at the launch rule on `main` (`process/PREREG_GATE.md:27`, since `5445d61`) instead of open PR #325 (reader note N6).
  - `LOCK.txt` was regenerated for the changed files. Location: process/code, fixed before any run.
