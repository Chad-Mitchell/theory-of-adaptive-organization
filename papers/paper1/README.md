# Noisy-sensor paper: release bundle (version 4)

**The sharp dissipation floor for Markov jump memories tracking a binary world through a noisy sensor**

## Files

| File | What it is |
|---|---|
| `NOISY_SENSOR_PAPER.tex` | LaTeX source (self-contained; bibliography is inline `thebibliography`, so there is no separate `.bib`) |
| `NOISY_SENSOR_PAPER.pdf` | Compiled paper, 34 pages |
| `verify_paper.py` | Verification script; exits 0 only if every check passes |
| `verify_output.txt` | Captured output of one full run |
| `theorem5/` | Supplement behind Appendix B: the standalone write-up of the Theorem 5 proof, its status, and the verification scripts (`verify_thm5.py`, `astra_interval_check.py`) |

## Reproduce

```
pip install numpy scipy mpmath        # Python 3
python3 verify_paper.py               # about 15 minutes; fixed random seed
echo $?                               # 0 = all checks passed

pdflatex NOISY_SENSOR_PAPER.tex       # run three times; no bibtex step needed
```

The last lines of the script output are `SUMMARY: 73 checks PASS, 0 FAIL` and `ALL PASS`.

## What the script checks, and where it appears in the paper

| Script part | Paper location | Check |
|---|---|---|
| A | Abstract, Sec. 2.2 | Floor 1.714907135254740 by quadrature and by closed form (agree to <1e-10); full-observation floor 0.185711762521867; ratio 9.234240803959926; coth^2(Lambda/4)=9; linear-response ratio -> 9 |
| A2 | Sec. 3.3, Reproducibility | Finite ladders n=16, 64, 256 built from their generators: heats 1.730952821, 1.715910277, 1.714969988 (above the floor, gap shrinking), loss exactly 0.35 |
| A3 | Theorem 1 | 400 random finite memories with cycles: heat >= (1-2L)A(1-2L) |
| B | Sec. 4 (Theorem 3 and its proof) | Product-face formulas for C and R, R is the world derivative of C, pointwise inequalities, Lipschitz estimate, random and optimised finite XOR memories obey the bounds |
| C | Sec. 4.3 (moment estimate) | Identity R(q) = -4rA^2 - 2nu B(delta_c - A delta_a); d(q)=max(|delta_a|,|delta_c|); sharpened constant 4r/e+2nu; Theorem 3 premium at the benchmark and on random and optimised memories |
| E | Sec. 5 (Theorem 4, Lemma 1, Appendix A), Sec. 6 (Theorem 5) | Every Theorem 4 constant from its closed form (clip level 1.2173627, B_l = 10.902139 by closed form and quadrature, branches 27.255348 / 22.051852, p_e = 0.6598897, m_e = 4.455627, C = 166.72, thresholds 97.2 r and 9.7e3 r, floor 20.10, crude constant ~5,672); Lemma 1, KL >= (m_e/4) d^2, refresh sign and the two generator identities on 500,000 random and extreme posteriors; Theorem 4 bound on 135 random XOR memories with nu = 1..1e4; the two explicit two-state XOR memories (0.818 at nu = r, 1.346 at nu = 5r, loss <= 0.35); peak exit rates of the Sec. 3.3 ladders (excess x sqrt(peak) = 4.69, 4.70, 4.71); slope -0.506 of the Sec. 6 table |
| D | Every number quoted in the text | 0.185711762521867, 1.714907135254740, 9.234240803959926, 0.00423140495868, 0.18994316748054; the remark's three premiums (1.88e-5, 1.21e-4, 4.23e-3); the ladder convention |

## Ladder convention (Sec. 3.3)

Well of mass P=1/2 with action 1 at the upper log-odds end; n-1 interior vertices equally spaced in log odds, sharing total mass eta=n^-2 equally, action 0; the remaining well has mass 1-P-eta at the coordinate that preserves both conditional means. Checked explicitly in Part D.

## Version 4 changes (from version 3)

1. **Theorem 5: complete proof (new Appendix B).** The detailed proof sketch of version 3 is replaced by a full proof with explicit constants, written along the sketch's six steps. No step of the sketch was false; several lines were missing and are supplied (tangent point in Step 1, the cubic slack when the minimizer is not a zero, the explicit cut-current bound, the weighted Cauchy-Schwarz step behind the Gamma^(1/4) term, the end-well condition of the ladder).
2. **Statement strengthened.** The lower bound now holds for every Gamma > 0 (version 3: Gamma/r sufficiently large), uniformly over memory size and topology. The upper bound holds for Gamma/r >= Gamma_0, with explicit Gamma_0.
3. **Benchmark constants (e = 0.2, D = 0.35, r = 1).** Lower: c1(infinity) = 1.417e-4 (interval-arithmetic value 1.41753e-4), c1(1) = 1.03e-5. Upper: c2 <= 9.14 (interval-arithmetic value 9.13717) for Gamma >= 6.88. The leading coefficient is still open: numerics about 0.99, explicit ladders about 1.197.
4. **Scope stated plainly.** Interval arithmetic covers the benchmark only. For other (e, D) the constants are explicit formulas whose extrema were evaluated on a grid with a safety margin. The constants are pointwise in (e, D) and degenerate as D -> 1/2.
5. **Text changes elsewhere:** version string, abstract and status paragraph, the claims paragraph of the related-work section, Open Problem 4, the reproducibility section, and the conclusion. Sections 1 to 5 and the other appendix are unchanged. Paper 1's Zenodo version 3 is unchanged by this change.

## Version 2 corrections (from version 1)

1. **Comparison remark.** Version 1 said "Theorem 3 dominates both" earlier derivative-comparison estimates. That is false in general: at (r, e, D, nu) = (1, 0.25, 0.1, 1000) the sharpened estimate gives 5.102e-4 against 3.589e-4 for Theorem 3. Both are valid lower bounds. The text now says Theorem 3 improves on both at the numerical benchmark (1, 0.2, 0.35, 5), and states the counterexample. Theorem 3 itself is unchanged. The check is in Part D of `verify_paper.py`.
2. **Scope.** The claim that reversible signed control (underdamped or quantum memories) escapes the premium is removed from the abstract. The scope subsection now claims the premium only for Markov jump memories and describes the signed-control observation as separate companion work whose proofs are outside this paper. The sentence that overdamped diffusions "keep the premium as limits of jump memories" is removed.
3. **Title.** "The minimum dissipation of ..." became "The sharp dissipation floor for Markov jump memories ...", because no finite memory attains the floor; finite ladders approach it.

## Version 3 changes (from version 2)

1. **Theorem 4 (new Section 5, addresses Open Problem 2; full proof).** Unrestricted finite XOR refresh converges to the fast-channel floor: H_nu(D) >= Psi_e(D) - C(e,D) r^2/nu with C = G^2/m_e (166.72 at r=1, e=0.2, D=0.35), and lim H_nu = Psi_e. Lemma 1 (sharp telegraph-error constant) with full proof in Appendix A. Remark that 1.7149 is a fast-refresh limit, not a finite-speed floor.
2. **Theorem 5 (new Section 6, addresses Open Problem 4 for a per-state exit-rate cap; detailed proof sketch, completed in version 4).** H_Gamma - H_fast = Theta(r sqrt(r/Gamma)); proof sketch; cloning remark (per-transition cap gives no correction); activity cap stated only as a conjecture; numerics table.
3. **Scope tightenings.** l_X in the constant-multiplier bound is the design's own information flow (can be negative under steering); the multiplier 9 and ratio 9.23 are fast-channel statements and do not extend to finite refresh.
4. **Citations added.** Frydel, Phys. Rev. E 107, 014604 (2023); Wang, Kawaguchi, Sasa and Tang, Phys. Rev. Lett. 117, 070601 (2016); Dechant, J. Phys. A 55, 094001 (2022). All fields checked against Crossref and the arXiv API.
5. **Open problems 2 and 4** marked addressed, with the remaining sharper questions stated (for Theorem 5, a complete proof with explicit constants).

## Known status

Checked by automated review and independent numerics; not reviewed by a human expert. See the "Status of this draft" paragraph in the paper.
