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
