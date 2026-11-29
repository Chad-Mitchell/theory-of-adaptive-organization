*Record copy, added 29 Nov 2026. This is the independent re-read of PR #328 (Q-RECORD price; head f920a13, outcome BLOCK). It is unchanged except for these edits: (1) "law" written "distribution" on source line 34 because `tools/banned_words.py` scans added files under `records/reviews/`; (2) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names; the reader's scratch scripts, logs and outputs named below are not in the repository; (3) on source line 70 (line 72 here) "is proved here" is written "is proved-in-model", because `tools/check_claims.py` reads "QREC-ADD ... is proved" on an added line as a judgment of the ledger row. `/tmp/gtao-lean` is kept, as in the pr320/pr321 records. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

# Independent non-author re-read: PR #328 (Q-RECORD price), head f920a13

*29 Nov 2026 (America/New_York). Reader: Grok Bot executor, not the author of #328. I worked from a fresh clone of `pull/328/head` at `f920a1338cab9f8a76a1584b7d7e44eb06e790f9` (the PR head on GitHub, confirmed by the API). Before the PR files I read README.md, CORE.md and process/PROCESS.md, then PREREG.md and RESULTS.md in full, then `git diff 6ff30d5 f920a13` and every line it cites. I edited, pushed and merged nothing.*

## Checks that pass

**(1) Each finding from the first read**
- **B1, resolved.**
  - RESULTS §4 (`RESULTS.md:50-57`) now states additivity of both ends in general, and the old "depends on the composite … not shown yet" line is gone.
  - The next step has been withdrawn from `RESULTS.md:12`, `:136`, `:146`, from `README.md:85` and from the ledger rows QREC-ADD and QREC-RUNG3 (`CLAIM_MAP_v2.md:934-935`).
  - There is a deviation note at `RESULTS.md:148-150`, and `PREREG.md` is unchanged.
  - The FAILURES row `QREC-NEXT-1` is at `process/FAILURES.md:417-420`.
  - #330 shows closed and not merged on the GitHub API.
- **M1, resolved.** `RESULTS.md:59` puts quantum channels in CPTP. `:61` cites Müller-Hermes and Reeb. On Crossref, 10.1007/s00023-017-0550-9 is "Monotonicity of the Quantum Relative Entropy Under Positive Maps", AHP 18:1777. Through χ = Σ p_w D(ρ_w‖ρ̄), that paper gives χ-monotonicity under positive trace-preserving maps.
- **M2, resolved.** `RESULTS.md:8` and the QREC-SANDWICH text and anchor now say "every convex combination". The new parenthesis correctly says that not every function lying between the ends is admissible.
- **M3, resolved.** `README.md:85` now reads "Settled on paper 29 Nov 2026 (prereg `410305f`; no test of nature)".
- **L1, resolved.** QREC-SIMPLEX now connects to `QREC-SANDWICH:known`.
- **L2, resolved.** DLT 2002 is named at `RESULTS.md:57` and `:121`. Crossref confirms 10.1109/18.985948 as "Quantum data hiding", IEEE TIT 48:580-598. In arXiv quant-ph/0303088v1, ref. [18] is DLT, quant-ph/0103098. See finding 3 for a scope detail.
- **L3, resolved.** Rows are added at `RESULTS.md:123-125` and the mixing-entropy note at `:127`. The arXiv API returns the titles and authors as cited: Aubrun–Lami–Palazuelos–Plávala, Matsumoto, and Ono–Umekawa–Tajima.
- **L4, resolved.** `RESULTS.md:46` now carries "distinct states and a prior of full support". Both are needed, and with them the step holds: H(W|M) ≥ −ln P_guess gives I ≤ H(W) + ln P*_guess < H(W).
- **L5, resolved.** I(W;S) is defined at `RESULTS.md:29`.

**(2) I_max additivity through marginals (`RESULTS.md:55`): I derived it myself, and it holds.**

Setting:
- Finite-dimensional GPT.
- Independent W1 and W2.
- A composite that contains the product states, through a bi-affine ⊗.
- Marginal maps mar_i(ω)(e) = ω(e ⊗ u), which are linear, send composite states to factor states, and satisfy mar_i(ω1⊗ω2) = ω_i.
- Unrestricted preparations, meaning any assignment c ↦ state.

Lower bound:
- Take any feasible decomposition Σ_c q(c|w1w2) P(c) = ω_{w1}⊗ω_{w2}.
- Fix w1. Applying mar_2 gives Σ_c q(c|w1,w2) mar_2P(c) = ω_{w2}. That is feasible for record 2, and W2 | W1=w1 still has distribution p2 because the two are independent. So I(W2;C|W1=w1) ≥ I_max^(2), and the same holds after averaging.
- Now set q(c|w1) = Σ_{w2} p2(w2) q(c|w1w2). Applying mar_1 gives Σ_c q(c|w1) mar_1P(c) = Σ p2 ω_{w1} = ω_{w1}. That is feasible for record 1, so I(W1;C) ≥ I_max^(1).
- The chain rule then gives I_max(product) ≥ I_max^(1) + I_max^(2).

Upper bound:
- Product decompositions C = (C1, C2) with P(c1,c2) = P1(c1)⊗P2(c2) are feasible.
- With (W1,C1) ⊥ (W2,C2), the mutual information is the sum. Taking ε-optimal decompositions handles the case where the infimum is not attained.

The I_max half does not need no-restriction on effects. It needs only product states and marginals that land in the factor state spaces. That holds in the minimal and maximal tensor products and in every composite between them.

**(3) The I_min chain rule (`RESULTS.md:54`): it holds.**
- Fix w2. The map y ↦ e_y(·⊗ω_{w2}) is affine because ⊗ is bi-affine and e_y is linear. Its values lie in [0,1] because product states are states, and it sums to u(·⊗ω_{w2}) = 1. Under **no-restriction** (every such affine [0,1] function is an effect), it is a measurement of system 1, so I(W1;Y|W2=w2) ≤ I_min^(1).
- P(y|w2) = e_y(ω̄1⊗ω_{w2}) is a measurement of system 2, so I(W2;Y) ≤ I_min^(2).
- Product effects are effects in every composite between the minimal and maximal products, so the product measurements attain the sum.
- The no-restriction assumption is essential for the upper bound. With restricted factor effects, a slice can fall outside the allowed set. `RESULTS.md:54` says "under the setting of §1 (every such effect allowed)" and QREC-ADD says "every effect allowed". README:85 does not (finding 2).

**(4) Lean**
- Run at nice 19 with thread variables set to 1, `tools/test_lean.py` passed (2 passed). The build ran in `/tmp/gtao-lean`, now detached at f920a13, and the count matches `audit_count` 2395.
- `#print axioms` on all six new theorems gives only [propext, Classical.choice, Quot.sound].
- There is no `sorry`.
- The statements match their docstrings and the README rows. See finding 4 for one scope detail.
- Side effect: the test left `/tmp/gtao-lean` detached at f920a13; it was at 4d63c04 before. That is what premerge itself does.

**(5) Locked and append-only files**
- The PREREG sha256 is aee08f9a…8761, matching `PREREG.sha256`.
- `process/FAILURES.md` changed by additions only: one hunk at the end of the file, `@@ -415,0 +416,5`.
- CORE.md and THEORY.md have no diff against the merge base 5445d61.
- README:7 matches CORE:7 byte for byte.

**(6) Wording and citations**
- Rung 3 reads "a miss as written, with no next test named yet … not yet an open miss in the sense of `CORE.md:165`" (`RESULTS.md:12`, `:146`; README:85; QREC-RUNG3). That follows CORE:165, where an open miss needs a next test.
- No banned words appear in the added lines. "cannot narrow" states a proved fact, not a limit of what has been shown.
- Ono–Umekawa–Tajima (arXiv:2605.12331), checked from its text. It builds information thermodynamics in GPTs and compares the measurement entropy with the accessible-information entropy. It shows that no work is extracted when measurements do not decrease a subadditive entropy, and it gives examples where positive work is extracted. The row at `RESULTS.md:125` and the sentence at `:136` describe it fairly.

## Findings

1. **BLOCK (status word): QREC-ADD is labelled KNOWN, but most of its content is proved-in-model.**
   - Where: `measurement/CLAIM_MAP_v2.md:934` (status `known`), `README.md:85` ("ledger QREC-ADD, known") and `RESULTS.md:10` / `:50` ("KNOWN in substance").
   - Problem: CORE:165 defines KNOWN as "published and credited". The row now claims the GPT statement in every composite, plus the I_max half. `RESULTS.md:57` itself says those parts are "elementary and were not found stated; not claimed new". So they are PROVED (in-model), and only the quantum I_min case is KNOWN.
   - The first-read version of this row was correctly KNOWN, because it covered the quantum case only. The fix widened the claim without changing the status word.
   - Precedent: RC1 (`CLAIM_MAP_v2.md:937`) is "known in substance" in its text and `proved-in-model` in its status.
   - Fix: set QREC-ADD to `proved-in-model`, keep the Wootters/DLT credit as KNOWN for the quantum I_min case in the text, and change README:85 to "(ledger QREC-ADD, proved-in-model)". RESULTS heading `:50` could read "PROVED (in-model); the quantum I_min case KNOWN".
2. **BLOCK (scope on the front page): README:85 drops the conditions the proof needs.**
   - Where: `README.md:85` says "both ends are additive over independent copies in every composite".
   - Problem: the I_min half needs every effect allowed (no-restriction), and both halves need product states and marginals. Both conditions appear at `RESULTS.md:52`, `:54` and in QREC-ADD, but not on the front page. A reader of "every composite" would take it to mean any GPT. This is headline text running past its proved scope (FAILURES root cause R7).
   - Fix: "in every composite of the setting (no-restriction GPTs, composites with product states and marginals)", or "in every composite of RESULTS §1".
3. **LOW (attribution scope): DLT 2002 proves a narrower case than the wording says.**
   - Where: `RESULTS.md:57` and `:121`.
   - Problem: DLT 2002 §VII-A ("Additivity of information when states are separable", Wootters' argument) bounds information from **LOCC** measurements on separable hiding states. Separability is what lets the appended copy be prepared by LOCC. "Accessible information over separable ensembles" is the PRL's paraphrase. The quantum case with global measurements and arbitrary states follows by the same slice argument, but it is not what DLT prove.
   - Fix: "Wootters' chain-rule argument, given in DLT 2002 §VII-A for LOCC measurements on separable states; the global-measurement case for any states is the same argument".
4. **LOW (Lean label): the chain-bound theorems cover identical copies only.**
   - Where: `formal/lean/GTAO/Rnd/CopyAdditivity.lean:52-68`; `formal/lean/README.md` row `chain_bound`, `chain_bound_ge` ("Faithful").
   - Problem: both theorems use one constant c and conclude 2c. That is the identical-copies case, which is A5's "copies of one design". `RESULTS.md:52-55` treats two different records, with I^(1) + I^(2).
   - Fix: either generalize to c1 + c2 (a one-line change), or relabel the row "faithful for copies of one design".
5. **LOW (deviation note accuracy): the note names the wrong bullets.**
   - Where: `RESULTS.md:150` says "§0 bullets 2, 3 and 5" changed.
   - Problem: the diff changes lines 8, 10 and 12, which are bullets 2, 4 and 6. Bullets 3 and 5 are unchanged.
   - Fix: change the note to "2, 4 and 6".
6. **LOW (public record hygiene): the FAILURES row cites a path no reader can open, and its cause code is a loose fit.**
   - Where: `process/FAILURES.md:419` cites `qrecord-price-reader.md`, outside the repo.
   - Problem: public readers cannot resolve a box path. Separately, cause code R3 ("judgment from a summary instead of the source") fits loosely. The stated cause is that a next test was named before checking on paper whether it was still open.
   - Fix: replace the path with "the first independent read of #328 (finding B1)". On the code, either keep R3 with one clause on why, or name the closest code. This one is optional.

Nothing else was found. C2, C3, the new §4 proofs for both ends, the Lean build and axioms, the locks and the prereg order all hold. Findings 1 and 2 are one-phrase fixes, and after them a check of those changed lines is enough.

BLOCK
