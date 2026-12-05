*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Step 07 (reproducibility and formal coverage), round 2

Referee pass on the revised `TARGET/STEP.md` (fix pass, 5 Dec 16:02 ET), against `TARGET/PRIOR_XREVIEW.md`, `TARGET/SOLVE_full.md`, `TARGET/PROOF_NOTE.md`, the five Lean sources in `TARGET/lean/` (byte-identical to `TARGET/lean_work_link/GTAO/Universal/`), and the cited step files. NumPy 2.5.5, SciPy 1.18.1. Independent scripts: `xreview_code/indep_fixpass.py` (mpmath, 50 decimals) and `xreview_code/replay_sample.py` (SVD stationary distribution, seed 20261205). Author scripts rerun with `OPENBLAS_NUM_THREADS=1`.

Status: finished

## Rating

Every claim in the revised step checks. The first round had no failing rating; its scope limits are restated, and the new finite blind-converse extension typechecks inside the limits the step now writes down. The three author scripts reprint the claimed transcripts and exit 0. All five Lean files typecheck with exit 0. Every `#print axioms` on the cited theorems is exactly `[propext, Classical.choice, Quot.sound]`. There is no `sorry` and no `sorryAx`.

This step is a replay and a bundle of finite lemmas. It does not state, and does not prove, the universal floor. `README.md:18` is still open: no floor on memory heat alone for steering worlds, no lower bound above the full-read floor for every noisy sensor at every speed, and no derived price that binds above the cell. `CORE.md:82` remains a goal, not a theorem of this file.

## Ratings

| ID | STEP.md lines | Claim | Rating |
|----|---------------|--------|--------|
| C1 | 3–15 | `check.py` transcript (84 designs, wells, refresh, XOR, causal KL, tariff) and PASS | CORRECT |
| C2 | 17 | Flux-one normalization is twice the unit-rate symmetric benchmark; finite-speed and fast runs are different experiments | CORRECT |
| C3 | 17 | Sample minima are not constants; 0.120198 is the conditioning gap; generators and the tariff LP are not fed the answer | CORRECT |
| C4 | 19 | `Certificates.lean` and `Transport.lean` typecheck and prove the named finite lemmas, with no oracle hypothesis | CORRECT |
| C5 | 21 | Known-boundary citations, the negative machine-check list, and unchanged manifests | CORRECT |
| C6 | 23 | `Gap.lean` typechecks; three lemmas are as stated; compactness is not formalized | CORRECT |
| C7 | 25–33 | `check_limits.py` transcript and PASS | CORRECT |
| C8 | 35 | Dictionary is not size-free; BSC(0.1) charges 1 and 3; both ruin representations; one common nested action | CORRECT |
| C9 | 40–41 | Component map, non-import, axiom list, three unused-binder warnings, `field_simp`, no step-level certificate | CORRECT |
| C10 | 43 | Six new `BlindConverse` declarations typecheck, with exactly the stated hypotheses and the stated omissions | CORRECT |
| C11 | 45 | `check_fixpass.py` transcript; quadrature is not Step 08 C5; Ace’s first-pass record is where cited | CORRECT |
| C12 | 48 | Five scoped sources, six new declarations, three passing scripts, independent confirmation still described as pending | CORRECT |
| P1 | prior | Each first-round objection is answered | ANSWERED |

`coarse_KL`’s inequality is **CORRECT BUT KNOWN**: it is `log_sum_le` at `formal/lean/GTAO/FiniteFloorPairwise.lean:41–73`, one row at a time. The step points at that lemma and does not claim the inequality is new.

## First-round objections

`PRIOR_XREVIEW.md` rated N1–N7, I1–I3, and L1–L3 all CORRECT. There was no WRONG or UNPROVED claim to repair. The limits it insisted on are met as follows.

| First-round limit | Where the revision puts it |
|---|---|
| Transcripts are not a universal floor (`PRIOR_XREVIEW.md:166–172`) | `STEP.md:40` cites that span and does not assert the distribution |
| Sample minima are not constants; 0.120198 is the conditioning gap | `STEP.md:17`, and the numbers match an independent SVD sweep |
| Generators and the tariff LP are not handed the closed form | Still true in `code/check.py`: linear `stat`, then HiGHS, then the formula check |
| Two tariff caps, not the five-point schedule; no realizing process; two-level KL only | `STEP.md:41` maps each lemma onto that narrower reading |
| `xor_face` is not the compactness argument | `STEP.md:23` and `Gap.lean` (no sequences, no fibers) |
| Dictionary optimum is not \(\Psi_{\rm cont}\) | `STEP.md:35`; independent HiGHS value sits 0.504 above \(\Psi_{\rm cont}(0.2,0.35)\) |

## Claim notes

### C1 — author transcript

`code/check.py` reprint matches lines 5–14 exactly, exit 0.

Independent SVD (`replay_sample.py`, same seed, same draws, null vector from `svd` rather than `linalg.solve`):

| figure | independent | prints as |
|---|---|---|
| positive learning | 84 | 84 |
| min \(C\) | 2.25648760 | 2.256488 |
| min \(H-CI\) | 1.15391376 | 1.153914 |
| raw / corrected edge | −0.58063772 / 0.00031973 | −0.580638 / 0.000320 |
| fast EP | 2.55929418 | 2.559294 |
| added world KL | 0.45847851 | 0.458479 |
| refresh errors | 0.795014, 0.108700, 0.011296, 0.00113406 | 0.795/0.1087/0.0113/0.001134 |

The algebraic current identity \(J_2=J\) on that sweep has max residual \(2.2\times 10^{-16}\). The printed \(7.11\times 10^{-15}\) is the author’s larger residual (that identity plus balance). Both are roundoff.

Closed forms, mpmath 50 decimals, not taken from the script’s solver:

- Wells: \(3.4298142705094803791\), \(8.4538326258501908724\), \(71.694775740216083683\), against exact lowers \(0.64\), \(5.76\), \(63.36\). Six-decimal rounding matches, including the round-up of the last two values.
- XOR face at \(u=0.65\): \(F-F_Y=0.12019799462561293287\). The same number comes out of the four-state generator on the product state \(\mathrm{Bern}(u)\otimes\mathrm{Bern}(0.2)\), difference \(4\times 10^{-17}\).
- Path KL = port sum = \(0.64959787331235330688\) bits, from the sixteen atoms as exact hundredths. Fair BSC \(1-h_2(1/5)=0.27807190511263765213\).
- Tariff vertices \((0,0),(1/2,1/2),(1,1),(3/2,2),(2,3)\) are \(b=2-4d\) and \(b+\max(0,b-1)\).

### C2 — flux normalization

\(S=\sinh(\ln 4/2)=3/4\). The \(p=1/2\) well equals \(2\Psi_{\rm cont}(0.2,0.35)\) with gap \(10^{-50}\), and \(\Psi_{\rm cont}\) is the unit-rate corridor of `theory/sensor-price-2026-12-05/NOTE.md:28`. At a fair state, directed flux is half the flip rate, so flux one each way is rate two each way, and a cost linear in that rate is twice the rate-one benchmark. The \(p=0.9\) and \(p=0.99\) wells are larger than that doubled benchmark; the sentence’s symmetric benchmark is the fair one.

`refresh()` computes the fast decomposition on the four-state marginal generator and the errors on a different eight-state chain at refresh \(10,10^2,10^3,10^4\). They are different experiments.

### C3 — what the sample is not

The 84 and 64 figures are minima over one seeded family. `0.120198` is \(F-F_Y\) on the product reference, constant across those generators; the sample heat gap is the separate `0.726780` from the author run. The XOR generators are a speed list plus lognormal sensor rates, solved by a linear stationary system. The tariff LP calls HiGHS and only afterwards checks \(b=2-4d\).

### C4 and C6 — what the three original files prove

`lake env lean` on `Certificates.lean`, `Transport.lean`, and `Gap.lean`: exit 0, no warning text. `atom_traffic` (`Transport.lean:29–31`) ends at `field_simp`.

| Theorem | File:line | Proves | Does not prove |
|---|---|---|---|
| `tariff_converse` | `Certificates.lean:13` | On the simplex, loss \((2p_0+p_1)/4\le 1/4\) forces minute and dollar costs \(\ge 1\); loss \(\le 0\) forces costs \(2\) and \(3\) | That an unread fair bit has loss \((2-k)/4\) |
| `tariff_witnesses` | `:22` | `ledger(0,1,0)=(1/4,1,1)` and `ledger(0,0,1)=(0,2,3)` | The five-point schedule |
| `no_constant_exchange` | `:26` | No \(r\) with \(r=1\) and \(2r=3\) | A price for a general menu |
| `aggregate_price` | `:31` | \(\sum I_i\le K\sum c_i\) if each term obeys that | Which \(K\) a technology has |
| `cancel_potential` | `:38` | Node balance implies \(\sum_{i,k} j_{ik}(g_k-g_i)=0\) | That \(j\) is a stationary CTMC current |
| `tilt_square` | `:50` | \(4ab(b-t)(t-a)\le(b-a)^2 t^2\), from \(((a+b)t-2ab)^2\ge 0\) | A domain; none is used |
| `tilt_variance` | `:55` | Under \(d_i\in[a,b]\), \(p\) a probability, \(ab\ge 0\), the same bound on \(4ab\) times the second moment about \(t\) | Sharpness at every mean; the chord used is weaker than \((b-t)(t-a)\) off the harmonic mean |
| `merge_rate_pairs` | `Transport.lean:9` | Weighted edge superadditivity from `log_sum_le` | Existence of a realizing process |
| `atom_traffic` | `:29` | \(m_i,m_j\) cancel in one current component | The vector balance theorem |
| `split_column` | `:35` | A common tilt factor distributes over a sum | Nonnegativity (the identity needs none) |
| `path_chain` | `:44` | Two-level KL for a strictly positive finite stochastic kernel | An arbitrary causal kernel, or bits |
| `coarse_KL` | `Gap.lean:10` | Log-sum on each row of a positive rectangular array | The FLUX program |
| `fast_edge` | `:20` | For \(J\ge 0\), \(t>0\), \(J\ln((t+J)/t)\le J^2/t\) | The note’s symmetric split, whose production is \(j\ln(1+2j/t)\le 2j^2/t\) (`theory/network-floor-2026-12-05/NOTE.md:13` says \(1/t\), and does not display \(J^2/t\)) |
| `xor_face` | `:34` | For \(0<b,m<1\) and \(r>0\), \(rmb\ln\frac{1+bm}{1-bm}<rm\ln\frac{1+m}{1-m}\) | Compactness, sequences, or an observation fiber |

With \(m=|2u-1|\) and \(b=1-2e\), the scalar identity \((1+bm)/(1-bm)=v/(1-v)\) for \(v=e+(1-2e)u\) makes `xor_face` exactly \(F_Y<F\) on the product face of Step 06, for every \(0<|2u-1|<1\) and \(0<e<1/2\). The file does not contain that identification; the algebra does, and it is strict on both sides of \(1/2\) because both \(F\) and \(F_Y\) are even about \(u=1/2\).

No lemma assumes the universal floor.

### C5 — citations and the negative list

- `FiniteFloorPairwise.lean:41–73` is `log_sum_le`, including the empty-sum case.
- `formal/lean/BATCH2_PLAN.md:40–59` is the T60 table. Stationary flux destruction is the identity row; `Q̇_M \ge kT I_alt` is still a hypothesis at lines 57–59.
- `measurement/CLAIM_MAP_v2.md:927` is the LEAN-SCOPE row: selected links, not the physical argument.
- `formal/lean/GTAO.lean` does not import `GTAO.Universal`. `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, and `AUDIT.json` are byte-identical to `formal/lean/`. `formal/lean/GTAO/Universal/` does not exist. The five sources are standalone elaborations.
- A two-level identity is not a formalization of arbitrary causal kernels. The new \(N\)-level theorem does not change that sentence: it is still strictly positive, finite, and factored through a supplied equivalence.

### C7 and C8 — second script

`code/check_limits.py` reprint matches lines 27–32, exit 0. Independent values:

- Dictionary: \(65\times 2=130\) columns. HiGHS optimum \(2.219159556477\), flux residual \(3\times 10^{-16}\). Prints as \(2.21915956\). This is \(0.504\) above \(\Psi_{\rm cont}(0.2,0.35)=1.71490713525\). The program is two fixed posteriors and a tilt grid on \([e^{-4},e^{4}]\).
- Priced BSC. Critical point of \((h_2(0.1+0.8p)-h_2(0.1))/(1+2p)\) is \(p=0.347361959774\), units per bit \(3.47605550257\). The script’s bounded solver returns \(x=0.347361954689\), whose eight-decimal print is `0.34736195`; the objective print `3.47605550` agrees with the true maximum at every printed digit. The two abscissae give the same ratio through \(10^{-16}\) because the maximum is flat. Error \(0.1\) and charges \(1\) and \(3\) are the formula \(q=0.1+0.8p\) and the denominator \(1+2p\).
- Sensor rates \(\int 2y\) and \(\int 2(1-y)\) with the forward rate jumping from \(1\) to \(3\) at \(1/2\) are \(5/2\) and \(3/2\).
- Jeffreys split of \((0.4,0.15,0.25,0.3)\) against \((0.22,0.33,0.13,0.1)\): \(0.547726618824/0.278988470177/0.268738148647\). The vectors are not probabilities; the chain rule does not need them to be.
- Ruin at time \(2\): mpmath `expm` of the stopped \(2\times 2\) block is \(0.60141635465075207893\), printing as `0.60141635`. The author’s script checks this against `expm` of the full absorbing generator.
- Nested prefix: common action \(x=1/3\), value \((2/9)(1-2^{-32})=0.222222222170482\). Both that and \(2/9\) print as `0.2222222222` at ten decimals. Weights \(2^{-k}\) are nonnegative and the action is shared. The transcript does not say the prefix equals the limit.

### C9 — component map

Lean line numbers match the theorem keywords, except `tariff_witnesses` starts at line 22 and the equality is line 23, and `cancel_potential` starts at line 38 under the comment on line 37. The statements are the ones named.

The external pointers, read in `mission9/universal/`, match the parentheticals and not the whole surrounding proof:

| Lean | STEP.md | External text it actually touches |
|---|---|---|
| `Transport.lean:9,29,35` | `:41`, and the merge/traffic/split sentence of `:19` | `STEP_01_posterior_transport.md:15–19` only for merging rates, the scalar current, and column linearity. That paragraph is the realizability proof; these three lemmas are not that proof |
| `Certificates.lean:37,50,55` | `:41` | `STEP_02_multistate_certificate.md:21`, the potential cancellation and the cleared variance bound, not Cauchy–Schwarz or the \(\coth\) constant |
| `Gap.lean:10,20,34` | `:23`, `:41` | KL coarsening; the \(J^2/t\) edge bound; `STEP_06_finite_speed_gap.md` equality-face scalar only (`STEP_06` fix pass says the same) |
| `Transport.lean:44` | `:19`, `:41` | `STEP_04_causal_network.md:9`, two-level KL only. Line 9 is the full bits proof |
| `Certificates.lean:13,23,26,31` | `:41` | `STEP_05_derived_price.md:11–15`, simplex arithmetic, two witnesses, the ratio contradiction, and summation. Not the unread-bit reduction and not \(b=2-4D\) |
| `BlindConverse.lean:27,43,93,108` | `:41` | `STEP_04` lines 5–9: one cut, an indicator, monotonicity in the second argument, blind feasibility as a hypothesis. Nats, not bits |
| `TwoBitPrice.lean:18,23,26,37` | `:41` | `STEP_05` line 15: the two read-count points and no single curve \(b\) with constant \(\pi_T,\pi_C\). The file says the \((2-k)/4\) reduction is not formalized |

`TwoBitPrice.lean` emits exactly three unused-binder warnings (`lossR`’s `p2`, and `frontier_quarter`’s `h0`, `h1`) and exit 0. `p2` is unused because two reads contribute error 0. The warnings are the linter, not failed proofs: `nlinarith` still sees the hypotheses.

### C10 — fix-pass Lean

`BlindConverse.lean` exit 0, no warning text, in the same `lake env lean` run as the other four (the five files together finished in about 11s, inside the claimed 55s). Axioms on all ten printed theorems are the three standard ones.

| Declaration | Line | What the proof is |
|---|---|---|
| `weighted_logsum` | 161 | `log_sum_le` on \(\{w>0\}\); zero weights are dropped, not given positive mass |
| `bounded_loss_dpi` | 188 | Binary KL of a \([0,1]\)-valued readout is \(\le\mathrm{KL}(P\Vert Q)\), for strictly positive finite probabilities. Individual coordinates may be 0 or 1. On a fully supported finite space the two means are then both in \((0,1)\), or both 0, or both 1 |
| `path_layer` | 207 | One product layer: \(\mathrm{KL}(p\Vert q)=\mathrm{KL}(P\Vert Q)+\sum_i P_i\mathrm{KL}(k_i\Vert b_i)\), with \(k\) stochastic and \(b\) only required positive |
| `path_chain_n` | 233 | Induction on \(N\). At \(N=0\), \(P_0=Q_0\) gives KL 0 |
| `bounded_loss_converse` | 253 | \(\mathrm{binKL}(E_P\ell, D_0)\le B\) when \(\mathrm{KL}(P\Vert Q)=B\) and \(0<E_P\ell\le D_0\le E_Q\ell<1\) |
| `blindRead` | 265 | The \(P\)-mixture of \(k\) on the fiber of `free`. That is \(P(V\mid G)\) when \(V\mid H\sim k\) |
| `blind_converse_many_cut` | 273 | The path identity plus the loss comparison, with \(b\) set to `blindRead` on paid cuts and to \(k\) on unpaid cuts, so unpaid summands are 0 |

A 200-draw numerical check of the \([0,1]\) data-processing inequality, with coordinates forced to 0 and 1, found no negative slack. A two-layer product chain rule closed to \(3\times 10^{-17}\).

The omissions in `STEP.md:43` are real: no zero-probability paths, no monotonicity of binary KL in its first argument, no proof that `blindRead` is the optimal blind kernel, no enumeration of plans or coalitions, no Borel extension. Blind feasibility, the factorizations, the product equivalences, and terminal normalization are hypotheses. Logs are `Real.log`.

### C11 and C12 — fix-pass numbers

`code/check_fixpass.py` reprint:

```
continuous sensor C,heat,flow,slack: 9.00000000 5.55913988 0.11575478 4.51734687
at one bit, unmixed/public-mixed: 2 1.0
at one bit, unmixed/public-mixed: 2 1.5
at zero error, C*(1), true least charge: 1.0 3.0
PASS
```

\(C=1/\tanh(\ln 2/2)^2=9\) exactly, since \(\tanh(\ln 2/2)=1/3\).

Independent Gauss–Legendre (`numpy.polynomial.legendre`, not SciPy’s roots) at orders 48 and 96 differs by at most \(5\times 10^{-14}\). A 200000-point midpoint rule with an SVD stationary state agrees: heat \(5.5591398785\), learning \(0.1157547790\), heat minus \(9\) times learning \(4.517346867\). The printed slack is that difference, not the difference of the already-rounded prints. The quadrature is one positive channel; it is not a proof of the essential-supremum multiplier left open as Step 08 C5 (`mission9/universal/REVIEW_SUMMARY.md:28`).

The two menus are elementary. Unmixed vs mixed one-bit costs are \(2\) vs \(1\) on \(\{(0,0),(2,2)\}\), and \(2\) vs \(3/2\) on \(\{(0,0),(1,2),(2,3)\}\). Among bits \((0,1,1,2)\) with costs \((0,1,3,4)\) and losses \((1/2,1/2,0,0)\), one bit costs \(1\) and zero loss costs \(3\).

`REVIEW_SUMMARY.md:3–6` is the source block (Ace reran the reviewer scripts and both original checks). Lines 23–30 are the per-step table; line 23 records the 600 asymmetric-telegraph designs. The file is not in this tree; it is `mission9/universal/REVIEW_SUMMARY.md`. The citation matches, including the paraphrase “asymmetric-world” for that telegraph run.

Line 48’s “independent confirmation of the revisions is pending” was true of Ace’s ledger when the step was written. This review is that confirmation for the claims above. It is not a confirmation of Steps 01–06 or 08–09 as theorems.

## Which STEP.md lines each Lean theorem covers

Coverage means: the theorem is a correct formal reading of that sentence, not a proof of the external step it points at.

- `merge_rate_pairs`, `atom_traffic`, `split_column`: `STEP.md:19` (merge, traffic, split) and `:41`.
- `path_chain`: `STEP.md:19` (two-level KL) and `:41`.
- `tariff_converse`, `tariff_witnesses`, `no_constant_exchange`, `aggregate_price`, `cancel_potential`, `tilt_square`, `tilt_variance`: `STEP.md:19` and the Certificates half of `:41`.
- `coarse_KL`, `fast_edge`, `xor_face`: `STEP.md:23` and the Gap half of `:41`.
- `kl_kernel_cancel`, `kl_coin`, `binKL_mono`, `blind_converse_one_cut`: `STEP.md:41` (one cut, indicator, second-argument monotonicity, assumed blind feasibility).
- `frontier_quarter`, `frontier_quarter_attained`, `frontier_zero`, `no_sharp_constant_prices`: `STEP.md:41` (two frontier points and nonproportionality).
- `weighted_logsum`, `bounded_loss_dpi`, `path_layer`, `path_chain_n`, `bounded_loss_converse`, `blind_converse_many_cut`: `STEP.md:43` only. `blindRead` is the definition used there, not a theorem.

## Not proved here

The universal floor for an arbitrary finite world, sensor, steering, nesting, and derived currency. Sample minima, one causal tree, one priced BSC, one continuous-output example, and these finite Lean lemmas do not close `README.md:18`.
