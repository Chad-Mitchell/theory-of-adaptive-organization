# PR #310 — independent math reader

*Record of the independent math read of PR #310 (head `3ab88895`). Copied from the reader's report, `pr310-math-reader.md`, with the word "Verdict" changed to "Outcome" (in the report, and in the appended recheck, for `tools/banned_words.py`). Its findings F1 to F6 are fixed in the commit that adds this file (see `RESULTS.md` and process miss `OSC-READING-1`); the same reader's recheck of the fixed readings is appended at the end. The Lean file it describes is `lean/Osc310.lean`, whose header differs from the reader's copy (sha256 `cbf4180b...`) and whose theorems are unchanged. The paths in its Lean and Housekeeping sections are box paths of the reader's run.*


*Saturday 28 November 2026, about 11:40 AM ET. PR #310, head `3ab88895`, folder `theory/osc-structure-2026-11-28/`. I did not write this work. I read `README.md` and `CORE.md` in full on main `5c9ebe15`, then `PREREG.md`, `DERIVATION.md`, `RESULTS.md`, `DEVIATIONS.md`, `checks/osc_checks.py` and `checks/osc_checks.out` at the PR head. Every scored quantity was rederived by hand and rechecked in my own sympy/numpy script (nice 19, all four thread variables set to 1; the script is not committed). The Lean section is at the end. Nothing was pushed, merged or posted.*

## Outcome: FAIL on the plain-language readings (fixable with wording only; every number is right)

Every formula and number in the derivation is correct. The FAIL is about the plain-language reading. Its headline contrast between the closed-loop question (Q-loop) and the path question (Q-path) is a choice of factorization, not a mathematical difference (F1). Two further statements overreach (F2, F3). All three are fixed by rewording, with no rerun. Once F1–F3 are fixed I would pass it.

## Rederivations (all agree)

| Claim | Where | My check | Status |
|---|---|---|---|
| Schur complement: \(W_{\rm eff}(\nu)=w_1+c(\gamma_2\nu^2+w_2)/(\gamma_2\nu^2+w_2+c)\) | DERIVATION.md:28-31 | sympy: \(h_{11}-h_{12}^2/h_{22}-\gamma_1\nu^2\) equals the claim exactly | Correct. Minor: it is \(\ge0\), not \(>0\). At \(w_1=w_2=0\), \(\nu=0\) it equals 0 (F5) |
| Negative only at \(\nu=i\omega\), band \([1.0466,1.7320]\) | DERIVATION.md:32 | By hand, \(2.1\omega^2>2.3\) gives \(\omega>1.046536\); upper edge \(\sqrt3\) | Correct. Caveat F4 |
| B2: \(c_0=\sqrt{w/r}\), \(c_1=\sqrt{p/r+2\sqrt{w/r}}\) | DERIVATION.md:36 | All three Riccati components are exactly zero (sympy, and Lean below) | Correct |
| \(\zeta=\sqrt{1/2+p/(4\sqrt{wr})}\ge1/\sqrt2\); no peak in \(S_x\) | DERIVATION.md:36,42 | sympy, and Lean. \((c_0-\nu^2)^2+c_1^2\nu^2-c_0^2=\nu^4+\nu^2(c_1^2-2c_0)\ge0\) | Correct |
| n stores: \(p(s)p(-s)=(-1)^ns^{2n}+w/r\), \(\lvert p(i\nu)\rvert^2=\nu^{2n}+w/r\) | DERIVATION.md:46-49 | Return-difference identity with \(G=1/s^n\); numeric \(n=1,2,3,5,8\) | Correct |
| \(\zeta_n=\sin(\pi/2n)\); slowest-mode angle \(90°-90°/n\) | DERIVATION.md:50 | Roots \(s_k=R\,i\,e^{i(2k-1)\pi/2n}\); \(\zeta_k=\sin((2k-1)\pi/2n)\), smallest at \(k=1,n\) | Correct (Lean below) |
| \(S_{x_1}=\sigma^2/(\nu^{2n}+w/r)\), flat and monotone | DERIVATION.md:52 | The noise enters at \(x_n\), so \(x_1=\xi/p(s)\) | Correct for \(x_1\). See F2 |
| Q-path: \(r x''''+wx=0\), exponents \(\Omega e^{i(\pi/4+m\pi/2)}\) | DERIVATION.md:44 | Correct, but see F1 | Math correct, reading wrong |
| A2: \(H(\nu)\), \(k^*=\sqrt{w/r}\), the bound \(S_x\le\sigma^2(1+k\tau)^2/(k^2+\nu^2)\) | DERIVATION.md:20-24 | Transfer function rederived by hand; the bound uses \(\lvert1-e^{-i\theta}\rvert=2\lvert\sin(\theta/2)\rvert\le\theta\); \(J(k)\) and the independence of \(\hat x\) and the error hold | Correct |
| C1: \(J(z)\), \(z_\infty=\cos z_\infty=0.739085\) | DERIVATION.md:56-60 | \(\cos z/(1+\sin z)+\tan z=1/\cos z\), so the stationarity condition is \(z=\cos z\); root 0.7390851 | Correct |
| Peak iff \(z>1/2\); \(\rho_c=0.912107\) | DERIVATION.md:60 | \(D=\nu^2-2k\nu\sin\nu\tau+k^2\); \(\rho(z)=2z/(1/z-1/\cos z)-z^2\), \(\rho(1/2)=0.9121068\); \(\rho(z)\) increasing on \((0,z_\infty)\), so "above \(\rho_c\)" is well posed | Correct |
| Peak \(\nu\tau=1.02495\), period \(6.1302\tau\), height 1.8095 | DERIVATION.md:60 | Root of \(q/z=\sin q+q\cos q\): 1.0249503; period 6.130234; ratio 1.809523 | Correct |
| \(W_0(-z_\infty)=-0.5275+1.1361i\), period \(5.53\tau\), \(\zeta=0.42\) | DERIVATION.md:60 | scipy lambertw gives the same. The other branches are more damped (\(-2.37+7.55i\)) | Correct |
| C2: \(T^*=(6k_a/(wd^2))^{1/3}\) | DERIVATION.md:62-66 | sympy: \((2A^*/d)^3-6k_a/(wd^2)=0\); units are seconds | Correct |
| C3: Hopf at \(\mu=\pi/2\), period \(4\tau\); cycle at \(1.1\times\) | DERIVATION.md:68 | Rerun at \(dt=2.5\times10^{-4}\tau\): amplitude 0.6461, period \(4.0005\tau\), excess 0.1027. Robust to the step size | Correct |
| OS-D: no imaginary-axis eigenvalue | DERIVATION.md:72 | \(\lvert p(i\nu)\rvert^2\ge w/r>0\). The general LQ fact (\(R>0\), \(Q\ge0\), stabilizable and detectable gives a hyperbolic Hamiltonian) is standard. Detectability holds because \(w\) prices \(x_1\) | Correct. Under noise, finiteness of \(J\) already excludes an undamped closed loop, so this is close to trivially true (labeled CONSISTENCY_CHECK, fine) |

## Findings

**F1 (material, reading). The Q-loop vs Q-path contrast is a factorization artifact.** Sources: RESULTS.md:9, :12, :16, :58, and DERIVATION.md:42-44.

The window-cost Euler–Lagrange equation of an LQ problem is the Hamiltonian system. Its exponents are exactly the closed-loop poles together with their mirror images. For two stores at \(p=0\):
\[
s^4+\Omega^4=(s^2+\sqrt2\,\Omega s+\Omega^2)(s^2-\sqrt2\,\Omega s+\Omega^2),
\]
and the first factor is exactly B2's closed-loop polynomial \(s^2+c_1s+c_0\) (sympy and Lean, `qpath_real_factor`). DERIVATION.md:44 picks the complex factorization \((s^2+i\Omega^2)(s^2-i\Omega^2)\) and calls the result "a complex spring, halfway, no real-time sign". The real factorization of the same quartic gives a positive spring \(+\Omega^2\) with \(\pm\) damping, which is the same "restoring sign" credited to Q-loop. The Q-path optimal paths themselves oscillate, \(e^{\pm\Omega t/\sqrt2}\cos(\Omega t/\sqrt2)\) and so on. With \(p>0\) the same identity holds: \(r x''''-p x''+wx=0\) has the Hamiltonian spectrum.

So the claims "the minus sign appears in the motion, not in the cost" and "on Q-path two stores … do not supply the real-time sign" (contrasted with Q-loop, which does) mark no mathematical difference. The invariant statement is that, on both Q-path and Q-loop, n stores in series put the exponents at the Butterworth angles, the slowest at \(90°-90°/n\) from the decay axis. Neither question gives the undamped real-time sign at finite n. B2c (DERIVATION.md:42) already concedes that "W_dyn" depends on the representation even for one store. Ironically, the corrected reading is better news for #309: store count rotates #309's own Q-path exponents, not only the closed loop.

Required fix: RESULTS.md:9, :12 (Arm B title and sentence), :16 and :58 should say this. It does not change any number or ledger outcome, and #309's open miss stays open.

**F2 (overreach). "Optimal loops ring but never resonate" is true only for the priced store \(x_1\).** Sources: RESULTS.md:26 (OS-B3 update column) and DERIVATION.md:52. Store \(k\) has spectrum \(\nu^{2(k-1)}/(\nu^{2n}+w/r)\), a band-pass with an interior peak for every \(k\ge2\). Numerically, the peaks fall at \(\nu/R=1.0\) for \(n=2\) (the flow \(y\)), and at 0.886 to 1.129 for \(n=8\). Likewise in B2, the flow \(y=\dot x\) peaks at \(\nu=\sqrt{c_0}\). Required fix: scope these lines to "the priced level \(x_1\) never resonates; the inner stores do".

**F3 (overreach). The n→∞ limit is stated wrongly.** Source: RESULTS.md:12, "It reaches the swing only at infinitely many stores", with the same framing at :59 and DERIVATION.md:50.
- Damping → 0 is not a conservative limit. Only the edge pair's \(\zeta\to0\). The n modes fill the left semicircle, and most of them stay strongly damped.
- \(S_{x_1}\) stays bounded by \(\sigma^2 r/w\). It tends to a brick-wall low-pass with cutoff \(R\), not to a line spectrum. A conservative oscillator under noise would have an unbounded peak.
- The DC group delay is exactly \(1/(R\sin(\pi/2n))=1/(R\zeta_n)\) (numeric for \(n\le8\); \(\sum_k -1/s_k\)). It grows like \(2n/(\pi R)\), so the limit object is an ideal low-pass with diverging latency, not a swing. The Hamiltonian stays hyperbolic at every finite n; only its spectral gap closes.
- At fixed \(w/r\), \(R=(w/r)^{1/2n}\to1\) "in whatever time unit is used", because the units of \(w/r\) change with n (s\(^{-2n}\)). A well-posed limit must hold \(R\) fixed, that is, scale \(w/r=R^{2n}\).

Required fix: "the slowest mode's angle approaches 90°, but the limit is not a conservative swing: the output tends to an ideal low-pass whose delay grows like n".

**F4 (minor). The B1 split is not unique.** Source: PREREG.md:37 and DERIVATION.md:32. Writing the reduced symbol as \(\gamma_{\rm eff}(\nu)\nu^2+W_{\rm eff}(\nu)\) is not unique when both pieces depend on \(\nu\). The paper keeps \(\gamma_1\nu^2\) and calls the rest the stake. The invariant fact is that the whole reduced symbol is \(\ge0\) at real \(\nu\). At \(\nu=i\omega\) the kinetic term \(-\gamma_1\omega^2\) also turns negative, so "negative only after a Wick rotation" is close to a tautology. It is labeled CONSISTENCY_CHECK, so this only needs a clause.

**F5 (minor).** \(W_{\rm eff}>0\) at DERIVATION.md:30 and RESULTS.md:12 should be \(\ge0\), strict when \(w_1>0\) or (\(\nu\neq0\), \(\gamma_2>0\), \(c>0\)).

**F6 (minor wording).** RESULTS.md:16, "a spring rotated 45 degrees": the exponent is rotated 45°, and the spring constant is rotated 90° (from \(-\Omega^2\) to \(i\Omega^2\)). DERIVATION.md:44 has this right ("halfway between the signs"). Moot once F1 is fixed.

## Plain claims and KNOWN vs new

- RESULTS.md:9-20. Arm A, Arm C, and the conservative-vs-dissipative paragraph are accurate and well scoped. Arm B overreaches through F1, F2 and F3.
- KNOWN vs new (RESULTS.md:40-60) is honest: it labels the content textbook (odds of 0.05 that it is new). Two gaps:
  - It should credit the symmetric root locus to Chang 1961 (Synthesis of Optimum Control Systems), alongside Kwakernaak 1976.
  - It should state that the Euler–Lagrange window equation and the closed loop share the Hamiltonian spectrum (standard LQ). That fact is what dissolves "new" item 1 as currently worded. Item 2 survives as a reading once it is applied to both Q-path and Q-loop.
- Item 3 (\(\rho_c\), \(z=\cos z\), \(6.13\tau\)) is correctly labeled "not found", not "new". The variance-minimal delayed gain is plausibly in the delayed-feedback and posture-control literature.
- The honest-odds bullet "restoring sign from structure ≈ 0.95" (RESULTS.md:64) should be restated as "oscillatory exponents from store count ≈ 0.95". As written, it rests on the factorization in F1.

## Judgment: the infinite chain as a next test

Worth doing, but as a paper calculation with a correct limit, not as a route to conservative mechanics.

**The continuum limit.** Take \(X(\xi,t)=\sum_k x_{k+1}\xi^k/k!\). The chain \(\dot x_k=x_{k+1}\) becomes \(\partial_tX=\partial_\xi X\), a one-way transport (delay) line driven from the far end. Leaky stores in series give the same limit, \((1+s\tau/n)^{-n}\to e^{-s\tau}\). So the infinite chain is A2's lag, and A2 already shows that the \(J\)-optimal control of a delay line predicts across it and never resonates. That is consistent with F3.

**What would be new.** A conservative, two-way wave needs bidirectional coupling (stores exchanging both ways, like springs between masses), not stores in series. A sharp next preregistration: the \(J\)-optimal closed loop of a bidirectionally coupled chain of n stores at positive prices, as n→∞ at fixed cutoff. Do dispersion and damping per mode vanish? Expect no (OS-D's hyperbolicity holds at every finite n), but the continuum rate is a real computation that can miss. State the scaling (hold \(R\) fixed) before computing.

## Lean (Chad, t2808u)

The file is `/tmp/gtao-lean/.lake/pr310-math-reader/Osc310.lean`, sha256 `cbf4180b29387497fbb683f590359cbbe44df90f80189c14ebc30c00ef98f309`, with a copy at `/workspace/reviews/pr310-math-reader-Osc310.lean`. It lives under a git-ignored `.lake/` directory so it does not touch the other worker's checkout, which stays clean. It was checked with `lake env lean` from `/tmp/gtao-lean/formal/lean` (Lean v4.37.0-rc1, Mathlib v4.37.0-rc1) at nice 19 with all four thread variables set to 1. Exit code 0. There are **no `sorry`s and no added axioms**: `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound` for every theorem.

**Proved:**
- `riccati_two_store`: with \(c_0=\sqrt{w/r}\), \(c_1=\sqrt{p/r+2c_0}\), \(P_{12}=rc_0\), \(P_{22}=rc_1\), \(P_{11}=rc_0c_1\), all three Riccati components vanish (\(r>0\), \(w,p\ge0\)).
- `zeta_sq_two_store`: \(c_1^2/(4c_0)=1/2+p/(4\sqrt{wr})\) (\(w,r>0\)). `zeta_ge_two_store`: \(\zeta^2\ge1/2\), so \(\zeta\ge1/\sqrt2\). `c0_pos`: \(c_0>0\).
- `no_peak_two_store`: \(2c_0\le c_1^2\) implies \(c_0^2\le(c_0-\nu^2)^2+c_1^2\nu^2\), so \(S_x(\nu)\le S_x(0)\).
- `qpath_real_factor` and `qpath_complex_factor`: both factorizations of \(s^4+\Omega^4\) (finding F1).
- `root_is_root`: \(s_k=R\,i\,e^{i(2k-1)\pi/2n}\) solves \((-1)^ns^{2n}+R^{2n}=0\) for every k (\(n\ge1\)).
- `root_re`, `root_im`, `root_abs`: \(\mathrm{Re}\,s_k=-R\sin\varphi_k\), \(\mathrm{Im}\,s_k=R\cos\varphi_k\), \(\lvert s_k\rvert=R\).
- `root_lhp`: \(\mathrm{Re}\,s_k<0\) for \(1\le k\le n\).
- `damping_min`: \(\zeta_k=-\mathrm{Re}\,s_k/\lvert s_k\rvert=\sin\varphi_k\ge\sin(\pi/2n)\), with equality at \(k=1\) (`damping_k1`).
- `slowest_angle`: \(-\mathrm{Re}\,s_1=R\cos(\pi/2-\pi/2n)\) and \(\mathrm{Im}\,s_1=R\sin(\pi/2-\pi/2n)\). The slowest mode sits at angle \(90°-90°/n\) from the decay axis.
- `flat_spectrum`: \(\sigma^2/(\nu^{2n}+c)\) is nonincreasing on \(\nu\ge0\) (\(c>0\)), so it has no peak at \(\nu>0\).

**Not proved in Lean (no sorry used; these are simply not stated as theorems):**
- That the n roots \(s_1,\dots,s_n\) are *all* the left-half roots (distinctness plus a degree count), and hence that \(p(s)=\prod_k(s-s_k)\) satisfies \(p(s)p(-s)=(-1)^ns^{2n}+w/r\) and \(\lvert p(i\nu)\rvert^2=\nu^{2n}+w/r\). This was checked symbolically and numerically only (\(n\le8\)).
- That \(p\) is the LQR closed-loop polynomial: the return-difference / spectral-factorization theorem (Kalman 1964) and uniqueness of the stabilizing Riccati solution. These are cited, not formalized.
- That \(\zeta=c_1/(2\sqrt{c_0})\) is the damping ratio of the closed loop (a definition, given \(\ddot x+c_1\dot x+c_0x\)), and that \(S_x=\sigma^2/\lvert c_0-\nu^2+ic_1\nu\rvert^2\) (the transfer function). These are taken as the modeling step.

## Housekeeping

My clone `/workspace/pr310-math` and scratch `/workspace/pr310-math-scratch` were deleted after this review. `/tmp/gtao-premerge.lock` and the other workers' `/tmp` directories were not touched. The Lean scratch is left in `/tmp/gtao-lean/.lake/pr310-math-reader/` (git-ignored) and can be deleted with no effect on the other checkout.

## Recheck of head `932654e9` (28 November 2026, about 11:55 AM ET)

Fresh clone, not the author's summary. Delta `3ab88895..932654e9` is two commits, `9033421` (the readings rewrite) and `932654e9` (OSC1 anchor and a FAILURES pointer wording). Files touched: `RESULTS.md`, `DERIVATION.md`, `process/FAILURES.md`, `process/PROCESS.md` (miss count 142→143, R7 18→19), `measurement/CLAIM_MAP_v2.md` (OSC1 row), `lean/Osc310.lean` (new), `review_math_reader_2026-11-28.md` (new). No locked text, no change to numbers, ledger outcomes or checks. I ignored the check_pending / OSC-GATE-1 failure, as asked.

**Outcome: PASS**, with one residual wording note that does not reopen F1–F3.

### Required points (F1–F3)

- **F1, fixed.** `RESULTS.md:9`, `:12`, `:16`, `:58-59` and `DERIVATION.md:42-50` now say the path equation and the closed loop share the Hamiltonian spectrum, exhibit both factorizations of \(s^4+\Omega^4\), identify the real factor with B2's closed-loop polynomial (Lean `qpath_real_factor`), and state that neither question gives an undamped swing at finite \(n\). #309's open miss stays open (`RESULTS.md:16`). The earlier contrast is withdrawn as a factorization artifact (`DERIVATION.md:44-50`).
- **F2, fixed.** `RESULTS.md:12`, `:26` and `DERIVATION.md:42, 52` scope “never resonates” to the priced level \(x_1\). Inner stores \(k\ge2\) are band-pass with spectrum \(\nu^{2(k-1)}/(\nu^{2n}+w/r)\). The B2 flow formula \(S_y=\sigma^2/((c_0/\nu-\nu)^2+c_1^2)\) peaking at \(\nu=\sqrt{c_0}\) with height \(\sigma^2/c_1^2\) is correct (checked by hand).
- **F3, fixed.** `RESULTS.md:12`, `:59-60` and `DERIVATION.md:50` state that only the edge pair’s damping goes to 0, the other poles stay strongly damped, \(S_{x_1}\) stays bounded and tends to a brick-wall low-pass, the DC delay is \(1/(R\sin(\pi/2n))\) and grows like \(2n/(\pi R)\), the Hamiltonian stays hyperbolic, and a well-posed limit holds \(R\) fixed (\(w/r=R^{2n}\)). The old reading is logged as an open miss. I rechecked the delay formula for \(n=1\dots20\): \(\sum_k(-1/s_k)\) agrees with \(1/(R\sin(\pi/2n))\) to \(1.2\times10^{-14}\) at \(R=1\). It is in fact an identity, \(\sum_{k=1}^n\sin\varphi_k=1/\sin(\pi/2n)\), so the “numeric, \(n\le20\)” hedge at `DERIVATION.md:50` and `RESULTS.md:78` is conservative, not wrong.

### Minor points (F4–F6 and credits)

- **F4, fixed.** `DERIVATION.md:32` and `RESULTS.md:12` say the kinetic/stake split is not unique and that the imaginary-frequency band restates positivity of the reduced symbol.
- **F5, fixed.** \(W_{\mathrm{eff}}\ge0\), strict under the conditions I gave, and equal to 0 at \(w_1=w_2=0\), \(\nu=0\) (`DERIVATION.md:30-32`, `RESULTS.md:12`).
- **F6, fixed.** `DERIVATION.md:44` distinguishes a 45° exponent rotation from a 90° rotation of the spring constant. `RESULTS.md:12`, `:16` now say “exponent rotation.”
- **Credits, fixed.** Chang 1961 at `RESULTS.md:42`; shared Hamiltonian spectrum (Anderson and Moore 1990) at `RESULTS.md:43`. Honest-odds bullet restated as “oscillatory exponents arise from store count” (`RESULTS.md:65`). OSC1 in `measurement/CLAIM_MAP_v2.md` matches the corrected reading, including the new open miss on the \(n\to\infty\) swing.

### `OSC-READING-1` (`process/FAILURES.md:228` and the write-up at `:290`)

The row is accurate: it names F1–F3 and the minors, records that no number or ledger outcome changed, that #309 stays open, that the F1 and F3 readings were relayed to Chad before the independent read, and that the root cause is R7 (headline outran proved scope). The update is a rewrite, not a new rule or script. The second commit only replaces “head 3ab88895” with “of the PR head before this row was logged,” which is the safer pointer. `PROCESS.md` counts move 142→143 and R7 18→19, consistent with one new R7 row.

### Edits beyond the brief

- **“Not shown yet” scoping** at `RESULTS.md:14`, `:70` and `DERIVATION.md:76`. Directionally right: OS-D is scoped to the finite-\(n\), full-information, no-lag class, and a general “never” is withdrawn. `DERIVATION.md:76` is the precise form: it carves out “not the \(n\to\infty\) limit at fixed cutoff, above,” which `:50` already settled. **Residual (not a fail):** `RESULTS.md:14` (“and in limits, not shown yet”) and `:70` (“Whether any limit … is not shown yet”) omit that parenthetical, so they can be read as reopening the series-chain limit that `:12` just closed. One clause matching `DERIVATION.md:76` would remove the tension. The Arm C heading at `RESULTS.md:13` (“a conservative swing, never”) is scoped to Arm C’s constructions and is immediately qualified by `:14`; I do not treat it as a relapse.
- **Next test at `RESULTS.md:90`, labeled not preregistered.** Faithful to the suggested test: a bidirectionally coupled chain, \(n\to\infty\) at fixed cutoff \(R\), scaling and the sign of the expected answer to be stated before computing, and it can miss. Correctly distinguished from the two preregistrations, and correctly notes that a series chain’s continuum limit is Arm A2’s lag.

### Lean

Committed file `theory/osc-structure-2026-11-28/lean/Osc310.lean`, sha256 `798356d30e893c2612955c8f7a3fce8bd942c92bde5c4d9802fb90254751e869`, differs from my earlier copy (`cbf4180b…`) only by a new header (theorems unchanged), as `RESULTS.md:74` says. I compiled that committed file with `lake env lean` from `/tmp/gtao-lean/formal/lean` (Lean v4.37.0-rc1, Mathlib v4.37.0-rc1, nice 19, all four thread variables set to 1). The working copy was `/tmp/gtao-lean/.lake/pr310-math-recheck/Osc310.lean` (git-ignored). Exit code 0. No `sorry`, no added axioms: `#print axioms` on `riccati_two_store`, `damping_min` and `flat_spectrum` lists only `propext`, `Classical.choice` and `Quot.sound`. All 17 theorems are the ones I proved. `RESULTS.md:72-78` correctly lists what is proved and what is not, including that the file is standalone and not in the GTAO build.

The committed record `review_math_reader_2026-11-28.md` is my earlier report, with “Verdict” changed to “Outcome” (banned-word policy), the Outcome title expanded by the words “on the plain-language readings,” and a preface. The findings themselves are unchanged.

`RESULTS.md:3` and `:82` still say the corrected readings have not been re-read. After this PASS that sentence is stale; it can be updated on a later commit, and it is not a reason to fail.

Housekeeping: clone `/workspace/pr310-math-recheck` deleted after this recheck. `/tmp/gtao-premerge.lock` and other workers’ `/tmp` directories were not touched. The Lean working copy under `/tmp/gtao-lean/.lake/pr310-math-recheck/` is git-ignored. Nothing was pushed, merged or posted.
