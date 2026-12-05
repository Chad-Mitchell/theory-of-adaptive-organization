# 07. Reproducibility and formal coverage

**NUMERICALLY CHECKED (author replay, not Ace's independent rerun).** In `theory/universal-floor-2026-12-05/`, run `OPENBLAS_NUM_THREADS=1 python3 -B code/check.py`. Seed 20261205, NumPy 2.5.5, SciPy 1.18.1; exit 0. Output:

```
fast: 84 cyclic steered designs, positive learning=84, min C=2.256488, min H-CI=1.153914, min raw/corrected edge=-0.580638/0.000320, max transport residual=7.11e-15
binary prior=0.5: fixed-channel well value=3.429814, uniform budget lower=0.640000
binary prior=0.9: fixed-channel well value=8.453833, uniform budget lower=5.760000
binary prior=0.99: fixed-channel well value=71.694776, uniform budget lower=63.360000
refresh: fast EP=2.559294, added world KL=0.458479, physical limit errors=0.795/0.1087/0.0113/0.001134
XOR: 64 finite generators, max E(F-Fy)=-0.000043, min H-Phi=0.726780; excluded full-read face at u=.65: F-Fy=0.120198
causal feedback: path KL=0.649597873 bits, port sum=0.649597873; fair BSC tight=0.278071905 bits
tariff LP (minutes,dollars) at D=.5,.375,.25,.125,0: [(0.0, 0.0), (0.5, 0.5), (1.0, 1.0), (1.5, 2.0), (2.0, 3.0)]
PASS
```

The prior examples have **directed flux one in each direction** (at \(p=.5\) both flip rates are two), hence double the unit-rate symmetric benchmark. The finite-speed stream and the fast channel are distinct experiments. Sample minima are not proofs of universal constants; the XOR witness's 0.120198 is the violated *conditioning constraint*, not a claimed size of the heat premium. The finite generators are constructed independently of the interpolation and solved by direct linear stationarity. The memory-cost LP is solved without assuming the piecewise-linear answer.

**THEOREM (Lean-checked components only).** From `formal/lean/`, `lake env lean GTAO/Universal/Certificates.lean` and `lake env lean GTAO/Universal/Transport.lean` both typechecked with exit 0 (bounded locally with `timeout 55s`). The final runs had no warnings; the files contain no new axioms or `sorry`. `formal/lean/GTAO/Universal/Certificates.lean` verifies the two tariff optima's lower bounds and matching ledger witnesses, nonproportionality, finite aggregation, balanced-current cancellation, and the sharp finite relative-variance inequality in denominator-cleared form. `formal/lean/GTAO/Universal/Transport.lean` verifies the reading-level heat inequality under merging (using the repository's positive-real log-sum), traffic realization, column splitting, and the two-level positive finite KL chain rule. Neither file assumes an oracle giving the conclusion of the step being checked.

**KNOWN (existing Lean boundary).** Positive-real log-sum is already `formal/lean/GTAO/FiniteFloorPairwise.lean:41–73`, stationary flux destruction and its scope appear at `formal/lean/BATCH2_PLAN.md:40–59`, and partial coverage is explicit at `measurement/CLAIM_MAP_v2.md:927`. The project has not machine-checked our full posterior transport equivalence, the interpolation and sharp binary ladder limit, finite-speed weak compactness, general measurable channel theory, or the end-to-end distribution for systems. A two-level KL identity is not a formalization of arbitrary causal kernels. No snapshot or project import manifest has been changed.

**THEOREM (additional formal coverage).** `timeout 55s lake env lean GTAO/Universal/Gap.lean`, from the same directory: exit 0, no warnings. Contains finite positive rectangular KL coarse-graining for the FLUX converse, the explicit \(J^2/t\) fast-routing edge inequality in NETWORK-FLOOR, and the strict \(F_Y<F\) scalar log inequality on the full-read XOR equality face at every \(0<|2u-1|<1\). This last lemma does not formalize the compactness argument excluding sequences.

**NUMERICALLY CHECKED (author replay).** `OPENBLAS_NUM_THREADS=1 python3 -B code/check_limits.py`; exit 0:

```
atomic LP: 130 columns, optimum over dictionary=2.21915956, realized physical heat=2.21915956
priced BSC: maximizing prior=0.34736195, derived units/bit=3.47605550
measurable sensor rates=[2.5, 1.5]; EP full/coarse/hidden=0.54772662/0.27898847/0.26873815; ruin by h=2: 0.60141635
compact nested prefix (n=32): 0.2222222222, exact limit=0.2222222222
PASS
```

The dictionary optimum is for a restricted two-posterior graph, not the size-free optimum. The BSC has error .1 and per-input charges 1 and 3. The ruin check solves both the full absorbing chain and the safe subgenerator. The nested limit prices nonnegative discounted errors at one common action across levels.

Spend: no separate paid call; model cost unmetered.

## Fix-pass verification ledger
`reviews/round1/XREVIEW_STEP_07.md:145–172` confirms the original transcripts, not a formal universal floor. `formal/lean/GTAO.lean` on main before this note did not import `GTAO.Universal`; with this note it imports the five `GTAO.Universal` modules, so `tools/test_lean.py` builds them and the axiom audit covers them. Exact component map (`formal/lean/GTAO/Universal/`): `formal/lean/GTAO/Universal/Transport.lean:17,37,43` → Step 01 lines 15–19 (merge, traffic, split); `formal/lean/GTAO/Universal/Certificates.lean:45,58,63` → Step 02 line 21 (telescope, square, finite variance); `formal/lean/GTAO/Universal/Gap.lean:18,28,42` → positive finite KL coarsening, the NETWORK single-edge rate estimate, and Step 06 equality-face scalar only. `formal/lean/GTAO/Universal/Transport.lean:52` → Step 04 line 9, two-level KL only; `formal/lean/GTAO/Universal/Certificates.lean:21,31,34,39` → Step 05 lines 11–15, simplex tariff lower bounds, ledger evaluations, ratio contradiction and finite summation only. Ace’s `formal/lean/GTAO/Universal/BlindConverse.lean:36,52,102,117` → Step 04 lines 5–9, one cut, indicator loss, second-argument monotonicity and assumed blind feasibility; `formal/lean/GTAO/Universal/TwoBitPrice.lean:27,32,35,46` → Step 05 line 15, two read-count frontier points and nonproportionality, not the unread-bit independence reduction or the whole continuous curve. Local adopted copies both checked with `lake env lean GTAO/Universal/<name>.lean`; all eight targeted `#print axioms` gave only `[propext, Classical.choice, Quot.sound]`, no `sorryAx`. The two-bit source emits three unused-binder warnings, not errors. Rechecked the three original files (exit 0); `atom_traffic` ends at `field_simp`. No step-level Lean certification is asserted.

**Checked fix-pass extension to Step 04, lines 3–9.** In the local adoption `formal/lean/GTAO/Universal/BlindConverse.lean` (original Ace source unchanged in `universal/lean/`), `weighted_logsum:161` and `bounded_loss_dpi:188` project onto any [0,1] loss, allowing individual zero/one losses. `path_layer:207` and `path_chain_n:233` prove by induction the path-KL chain for any finite number of positive finite history layers. `bounded_loss_converse:253`, `blindRead:265` and `blind_converse_many_cut:273` assemble the bound with the actual P-conditional read distribution on each paid free-information fiber, identical nonpaid kernels, and the sum over paid cuts only. Uses natural logs, actual mean loss and 0 < E_Pℓ ≤ D₀ ≤ E_Qℓ < 1; input includes feasible blind comparator, path factorizations, and normalized terminal distributions. It does not formalize zero-probability path distributions, the slack loss-cap monotonicity in the first KL argument, the best-blind optimization, coalition/frontier enumeration, or the standard Borel extension. Final `timeout 55s lake env lean GTAO/Universal/BlindConverse.lean`: exit 0; `#print axioms` on the six new theorems lists only `[propext, Classical.choice, Quot.sound]`.

**NUMERICALLY CHECKED** (new revision, not an independent rerun). In `universal/`, `OPENBLAS_NUM_THREADS=1 python3 -B code/check_fixpass.py` returned `PASS`: continuous-output positive-channel example (48 vs 96 quadrature points) C=9, heat 5.55913988, learning 0.11575478, heat minus C·learning 4.51734687; unmixed vs publicly mixed one-bit costs 2 vs 1 (indivisible), 2 vs 1.5 (bulk discount); one-bit envelope $1 vs zero-error optimum $3. The quadrature is not the proof of Step 08 C5. Re-ran `code/check.py` and `code/check_limits.py`: both PASS. Ace’s independent first-pass checks, including the 600-design asymmetric-world run, are recorded in `REVIEW_SUMMARY.md:3–6,23–30`.

## Fix pass (5 Dec)
Five standalone Lean sources now have explicit scope. The additional six multi-cut/bounded-loss declarations typecheck with only the three standard axioms reported above. Three numerical replay scripts pass; independent confirmation of the revisions is pending.
