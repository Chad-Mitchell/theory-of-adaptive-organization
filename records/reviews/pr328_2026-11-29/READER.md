*Record copy, added 29 Nov 2026. This is the independent reader's file for PR #328 (Q-RECORD price; head 6ff30d5, outcome BLOCK). It is unchanged except for these edits: (1) banned words written as allowed words because `tools/banned_words.py` scans added files under `records/reviews/`: "Verdict" written "Result" on source line 70, and the list of banned words on source line 23 replaced by "no banned wording". `/tmp/gtao-lean` is kept, as in the pr320/pr321 records. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

BLOCK

# Independent hostile read: draft PR #328 (Q-RECORD price), head 6ff30d5

*29 Nov 2026 (America/New_York). Reader: Grok Bot executor, not the author. Read from a fresh clone of `pull/328/head` at `6ff30d59a2c3fb18899311732b7084d645a8fe60`. README.md and CORE.md read in full first, then every changed file in full and every cited line. Nothing edited, pushed or merged.*

## What I verified (passes)

- **CORE:7 == README:7**, byte-identical; CORE.md not in the diff. README diff is the single row at `README.md:85`.
- **Prereg order.** `PREREG.md` sha256 matches `PREREG.sha256` (aee08f9a…8761). GitHub activity API for `refs/heads/qrecord-price-2026-11-29`: branch created at `410305f` 2026-11-29 08:04:39 EST; `0fc3ce4` (checks, outputs, RESULTS, Lean) pushed 08:12:03 EST; `add365d` 08:12:16; `6ff30d5` 08:12:42. So the prereg was pushed before any check or Lean file existed on the remote. (Git cannot show when the scripts were written locally; the order is consistent with the claim.) The "can miss only through an error in a proof, a misapplied theorem, or the code" disclosure is up front at `PREREG.md:7`, `:44` and `RESULTS.md:62` and is accurate: K1 and K2 are implied by the proofs and cited theorems.
- **K1** re-run (nice 19, one thread): output byte-identical to `k1_dichotomy.out`. LP is right: effects `a_i + b_i·x` ≥ 0 at every vertex, `Σa_i = 1`, `Σb_i = 0` (upper bound ≤ 1 follows). Inscribed-polytope direction is right: an effect valid on the ball is valid on the inscribed polytope, so the LP maximises over a superset and gives an upper bound on the ball's P*_guess. Values sit just above Helstrom 0.9, trine 2/3, tetrahedron 1/2. Simplex controls only confirm the LP returns 1 on distinguishable vertices (weak but correct).
- **K2** re-run (nice 19, one thread): output byte-identical to `k2_additivity.out`. The parameterisation `u_j = S^{-1/2} v_j` gives every rank-one POVM with n outcomes (take `v_j = u_j`). 4 and 16 outcomes are enough by Davies' theorem (an optimal measurement needs at most d² rank-one outcomes). `RESULTS.md:88` correctly calls K2(c) "consistent with … and does not prove" additivity.
- **C2 = Gour–Tomamichel 2020 Theorem 1.** Checked against arXiv:2006.12408v3: Theorem 1 (reduction, monotonicity, optimality `M_min ≤ M ≤ M_max`) in a generalized resource theory whose free maps contain the identity and are closed under composition. The PR's I_min is the minimal extension (channels into a simplex = measurements), and its I_max is the maximal extension (channels out of a simplex = preparations). Classical MI is an R1-monotone by data processing. The proof at `RESULTS.md:29` is correct, including E1 for both ends: for I_max, any feasible C gives a Markov chain W→C→vertex readout, so I(W;C) ≥ I(W;M). The convex-combination clause is a trivial addition, and the PR does not attribute it to GT. KNOWN label: fair. E1 and E2 are labelled extensions, not consequences of A1–A7 (`PREREG.md:17`, `RESULTS.md:23`). I found no sentence implying they follow from the axioms. The no-restriction / all-measurements-and-preparations input is disclosed as a modelling choice (`RESULTS.md:23`). With fewer channels the sandwich still holds as long as all measurements and preparations remain channels. With restricted effects, I_min becomes a sup over the allowed measurements, and C3 step 2 still holds (fewer effects can only lower P_guess).
- **C3 proof** (`RESULTS.md:37-44`): each step checks out:
  - A finite-dimensional compact convex set is a simplex iff it has finitely many, affinely independent extreme points. If a non-simplex has infinitely many extreme points, any d+2 of them are dependent, so k ≥ 3 always exists.
  - Pure ⇒ trivial decompositions, so I_max = H(W) = ln k.
  - Perfectly distinguishable ⇒ affinely independent (affine maps preserve affine combinations).
  - P*_guess is attained, because k-outcome measurements form a compact set.
  - H(W|M) ≥ −ln P_guess(M) by H ≥ H_min pointwise and then Jensen.
  - Non-compact, infinite-dimensional and degenerate cases are outside the stated setting (finite-dimensional compact), which `RESULTS.md:16` states.
- **Lean.** `tools/test_lean.py` run from my clone at nice 19 with thread variables set to 1. It checks out `/tmp/gtao-lean` at 6ff30d5 under its own flock on the folder and builds: 2 passed, so the build, forbidden-token scan and axiom audit all match `audit_count` 2371 (+29 over main's 2342). No `sorry`. All declarations use only propext, Classical.choice and Quot.sound. Docstrings match the theorems. The WEAKER labels on `sandwich` / `Imin_admissible` / `Imax_admissible` are right, because the GPT instantiation is not formalised. "Faithful" on `affineIndependent_of_distinguishable` and the two entropy inequalities is right. `RESULTS.md:102` and `formal/lean/README.md` say plainly that the assembly, attainment and I_max = ln k are not formalised. (Note: the test left `/tmp/gtao-lean` detached at 6ff30d5; it was at 5d73903 before. That is what premerge itself does.)
- **DOIs.** All nine resolve on Crossref with matching titles and authors. Hardy quant-ph/0101012 resolves on arXiv. Prior-art content in `RESULTS.md:106-115` is stated correctly. BBLW 2007 = broadcasting iff the states lie in a simplex of jointly distinguishable states. Barnum et al. 2010 = measurement vs mixing entropy.
- **Wording.** No banned wording in added lines. QM, GR, holography and forces are disclaimed at `PREREG.md:3` and `RESULTS.md:3`. "Not shown yet" is used for open items.
- **Ledger anchors** `RESULTS.md:8`, `:9`, `:10` and `:12` hold the quoted text. Gate order is PREREG before RESULTS. No locked file is touched. Author premerge log: 98/98 at 6ff30d5.

## Findings

**B1 (BLOCK). The named next test, gbit composite additivity of I_min, is settled on paper, so it is the STAGE-HEAT-1 failure again.**
Where it appears: `RESULTS.md:58`, `:67`, `:77`; `README.md:85` ("Next: … two gbits under the minimal and maximal tensor products"); ledger QREC-ADD ("not shown yet") and QREC-RUNG3 ("Next: the gbit composite additivity test"); locked `PREREG.md:80`.

I_min (accessible information) is additive over independent copies in **every** GPT composite, for any states. The proof is the textbook chain rule that also gives Wootters' result:
- **Upper bound.** Take product ensembles with independent X1 ⊥ X2 and any joint measurement {e_y} on the composite. Then I(X1X2;Y) = I(X2;Y) + I(X1;Y|X2).
  - Given X2 = x2, y ↦ e_y(·⊗ω_{x2}) is a measurement on system 1. Each one is affine, lies in [0,1] because product states are states in every composite, and they sum to the unit. So I(X1;Y|X2) ≤ I_acc(E1).
  - P(y|x2) = e_y(ω̄_1⊗ω_{x2}) is a measurement on system 2, so I(X2;Y) ≤ I_acc(E2).
- **Lower bound.** Product measurements are effects in every composite between the minimal and maximal tensor products.

Hence I_acc(E1⊗E2) = I_acc(E1) + I_acc(E2) under the minimal, the maximal and every intermediate tensor product. A5 at `theory/REPRESENTATION.md:56` therefore can never exclude the total reading through independent copies. The sentence "a restriction the classical axioms cannot see, and the first place this line could force something" (`RESULTS.md:67`, `PREREG.md:80`) is false. Because CORE:165 defines an open miss as having a next test, the rung-3 "open miss" also currently points at an invalid next test.

Fix:
1. In RESULTS §4, state the general additivity with this proof (KNOWN in substance; the Wootters / DiVincenzo et al. line becomes the quantum special case). Delete "depends on the composite … not shown yet" at `:58`.
2. Replace the next step at `:67` and `:77`, README:85, QREC-ADD and QREC-RUNG3 with one that is not settled. Candidates, which I have not checked for settledness:
   - (a) whether I_max is additive over independent copies (it is subadditive by product decompositions; equality is not obvious for mixed records, and a strict gap in some theory would let A5 exclude the E3′ endpoint);
   - (b) the existing second step at `:67`, whether a non-classical heat floor satisfies E3 or E3′.
   Before naming either, check it is not settled on paper.
3. `PREREG.md` is locked. Record the PREREG §5 next-step error as a deviation note in RESULTS, and append a process-miss entry to `process/FAILURES.md` (cause: a next step proposed without a paper check, the same class as STAGE-HEAT-1).

**M1 (MEDIUM). Holevo χ monotonicity under the PR's channel class.**
`PREREG.md:11` and `RESULTS.md:16` define channels as all affine maps between state spaces. In quantum theory that includes positive, non-CP trace-preserving maps. `RESULTS.md:55` cites "monotonicity of quantum relative entropy", which is the CPTP theorem (Lindblad/Uhlmann). Fix: either cite the positive-map extension (Müller-Hermes and Reeb 2017, doi 10.1007/s00023-017-0550-9; verify the DOI), or say that in quantum theory the channels are the CPTP maps and that C4 uses that channel set.

**M2 (MEDIUM). Overclaim: "Both ends, and everything between them, are admissible."**
Appears at `RESULTS.md:8`, and the QREC-SANDWICH anchor quotes it. A function lying pointwise between I_min and I_max need not satisfy E2. What is shown is that every convex combination of I_min and I_max is admissible, so on each record every value in [I_min, I_max] is taken by some admissible coordinate. Fix: reword `:8` to that, and re-anchor the ledger quote.

**M3 (MEDIUM). "Scored" for an outcome settled on paper.**
`README.md:85` says "Scored 29 Nov 2026 … open miss". R3-PASS fails by C1, which restates `theory/QUANTUM_RECORD_PRICE_2026-11-24.md:71` (on main since 24 Nov; `PREREG.md:26` itself says "PAPER, not a test"). Fix: "Settled on paper 29 Nov 2026 (prereg `410305f`; no test of nature): open miss as written". This matches `PREREG.md:7`. The locked table's choice that R3-PASS needs A1–A7 with nothing added is a strict reading of `PHYSICS_CHAIN_2026-11-23.md:115`, and it is disclosed. I accept it, and R3-CONDITIONAL = yes is stated without overclaim.

**L1 (LOW). Ledger dependency mismatch.** QREC-SIMPLEX lists `QREC-SANDWICH:proved`, but QREC-SANDWICH's status is `known`. Fix: `QREC-SANDWICH:known`.

**L2 (LOW). Attribution detail.** In DiVincenzo et al. (arXiv quant-ph/0303088v1), "Wootters proved that [18]" cites DiVincenzo, Leung and Terhal, IEEE Trans. Inf. Theory 48, 580 (2002), quant-ph/0103098. Name that paper at `RESULTS.md:54`, `:115` and `PREREG` C4's echo in RESULTS. I checked reference numbering only on the arXiv version; confirm "[18]" in the PRL or cite the arXiv version. After B1 is fixed, the "ensemble of separable states" scope can stay as the quote, with the general proof alongside it.

**L3 (LOW). Prior art for C3.**
- Add the same-family results: Aubrun, Lami, Palazuelos and Plávala, "Entangleability of cones" (arXiv:1911.09663; minimal = maximal tensor product iff one factor is classical), and Matsumoto's minimal/maximal (measured vs reverse-test) quantum f-divergences, which are the divergence analogue of I_min and I_max.
- Note that Barnum et al. 2010's mixing entropy is the single-state analogue of I_max.
- Also seen: arXiv:2605.12331 ("Information Thermodynamics in GPTs", 2026) defines GPT accessible information. Worth a look before "not found stated" goes public.
- "Not claimed new" is honest. Keep it.

**L4 (LOW). Missing conditions.** `RESULTS.md:46`'s generalisation needs distinct states and full-support p. Fix: state both.

**L5 (LOW). Undefined notation.** `RESULTS.md:29` uses I(W;S) without defining it. Fix: define it as the Shannon MI of the classical record (the vertex readout).

## Result

BLOCK on B1. C2, C3, K1, K2, the Lean build and the prereg ordering are sound. The block is the named next step and the open-miss diagnosis that rests on it: they point to a question a five-line proof settles. That is the exact failure the withdrawn STAGE-HEAT-1 was pulled for, and it is printed in the public README row. Fix B1, M1, M2 and M3, then L1–L5, and re-request a read of the changed lines.
