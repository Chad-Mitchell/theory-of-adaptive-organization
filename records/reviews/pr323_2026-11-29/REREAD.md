*Record copy, added 29 Nov 2026. This is the second independent reader's file for PR #323 (head 972c983, outcome BLOCK, one item). It is unchanged except for these edits: (1) banned words written as allowed words because `tools/banned_words.py` scans added files under `records/reviews/`: "Verdict" written "Result" on source line 5, and the list of banned words on source line 50 replaced by "no banned wording"; (2) box-only paths (clone, scratch, log and premerge-stamp locations on the reviewer's machine) written as plain file or folder names, the reader's scratch scripts, logs and outputs named below are not in the repository. Lines 1 and 2 (this header and a blank line) are added, so source line N is line N+2 here. Times are as written in the source.*

# Independent re-read: PR #323 "Nesting in time" (TIME.md, T0–T4)

Reader: independent second reader (did not write the PR; not the earlier reader). Head read: `972c98314d8a7a71caec053ec02485eabf665425` (live head confirmed with `gh pr view 323`, state OPEN, MERGEABLE). PR base: `5192a02`. `main` is now `c7791b1` (#320 Jacobson route merged after the PR branched). Fresh clone `pr323-reread-clone` (deleted after). README.md and CORE.md read in full on `main` first. Not merged, branch not edited.

## Result: BLOCK (one item; a two-word fix)

B1, B2 and B3 are fixed at the source, and the mathematics of T0–T4 holds. B4 is fixed in every prose, ledger, Lean and process file, but two "law"s remain in changed lines of the hashed check script.

## Blocker

**R1. B4 is not fully closed. "law" remains in two changed lines outside the hypothesis sentence.** The rule is `process/PROCESS.md` §2 (row "Theory / 'law'": `'law'` only inside the labelled hypothesis sentence or a prior-art/physics name, for new or maintained text), `process/VOCABULARY.md:118`, and Chad's standing rule. Every "law"/"laws" in the PR's added lines (`git diff -U0 5192a02 972c983`):
- `theory/nesting-2026-11-28/TIME.md:5`: the hypothesis sentence. Allowed, byte-identical.
- `theory/nesting-2026-11-28/checks/time_checks.py:381`: `"""Exact law rho_t from rho_0 = pi_0; ...`. **Not allowed.**
- `theory/nesting-2026-11-28/checks/time_checks.py:522`: `# (i) the tracked law moves at most qbar per unit time in total variation`. **Not allowed.** This line already sat next to the B1 edit in 89600fc.

No other changed line has "law": not TIME.md, VOCABULARY §9b, FAILURES, the seven ledger rows, the NESTING.md edits, NestingTime.lean, the .out files or the test. The other "law"s under `checks/` (concentration_checks.py:2, :67, :94; nest_checks.py:140; nest_lib.py:104) are on `main` from #321 and are not in this PR's hunks. Leave them for the later sweep the first reader noted.
**Fix:** change "law" to "distribution" on both lines. Refresh `time_checks.py`'s hash in `checks/SHA256SUMS_time`. These are comments, so `time_toy.out` and `time_checks.out` should not change; confirm by rerunning. Under PREREG_GATE.md:27, push the helper hash and the toy output before the full run, then rerun premerge at the new head. A delta re-read of that commit is enough.

## Previous blockers, checked at the source

- **B1: fixed.** `TIME.md:136` T4 (c) now reads q̄ ≤ Σ_v u_v δ_v under per-edge clocks (CA-E), and Σ_v u_v when each firing proposes one neighbour. The proof is at `:138`. The same bound is carried to `:39` (§0 item 4), `:140` (Reading), `:151` (§5 item 6) and the NEST-SPEED-LIMIT ledger row. The proof is right: from x, party v has at most δ_v neighbouring moves, each at rate u_v times an acceptance ≤ 1 (Metropolis min(1,·), edge logit 1/(1+e^{γΔ})). The new checks do fail the old bound:
  - `T4_nested_qbar_per_edge_clock_bound` (`time_checks.py:500-503`) asserts q̄ ≤ 12 **and** q̄ > Σu = 6. Observed 8.83932.
  - `T4_qbar_per_edge_clock_bound` (`:519-521`) observes q̄ = 2 against the old bound Σu = 1. It asserts only ≤ 2, not > 1 (non-blocking; the output shows the failure).
  - My own independent script (200 random potentials on the 8×5 parent–child grid, clocks 1 and 5, Metropolis and edge logit) gives a maximum exit rate of 12.0. The new bound is tight there, and the old bound of 6 fails by 2×.
- **B2: fixed.** `TIME.md:56` states (E1) for Φ̃(y) = Φ(M^{1/2}y), with |∇Φ̃| = |M^{1/2}∇Φ| and ΔΦ̃ = tr(M∇²Φ); both identities are correct. The sufficient condition holds: |∇Φ̃| ≥ m_min^{1/2}|∇Φ| → ∞, and |ΔΦ̃| ≤ Σ_i m_i|∂_iiΦ| ≤ d·m_max‖∇²Φ‖ = o(|∇Φ|). So |∇Φ̃| − 2ΔΦ̃ ≥ |∇Φ|(m_min^{1/2} − o(1)) → ∞, which is BEGK 2004 (H.1). The extra C³ requirement transfers through the linear map.
- **B3: fixed.** `TIME.md:94` now says that strengthening faster (c < d*) leaves the hierarchy, with positive probability, in a worse well of depth greater than c, from a start inside it, and that shallower wells are still left. This matches Hajek 1988 Thm 1: a cup of depth d is left (P(X_k ∈ B) → 0) iff Σ e^{−dγ_k} = ∞, which under γ_k = log(k+1)/c means d ≤ c. Theorem T2 (`:86-88`) is stated as "from every start iff", which is the correct reading (the converse fails from some start). §0 item 2 (`:33`) is unchanged and correct.
- **B4: open as R1 above.** VOCABULARY §9b (`process/VOCABULARY.md:114`) now prescribes "stationary distribution / long-run distribution" and "stationary world / fixed world". It no longer contradicts `:118`.

## T1–T4 against the cited theorems

- **T1** (`:46-76`). Y = M^{-1/2}X gives dY = −γ∇Φ̃ dt + √2 dW. The time change s = γt gives noise ε = 1/γ and the 1/γ prefactor. The determinant ratio is invariant (det M cancels). μ_s is the negative eigenvalue of M^{1/2}HM^{1/2}, which is similar to MH. The error term O(γ^{-1/2}|log γ|^{3/2}) is the BEGK term. The gap statement now names the BGK 2005 whole-landscape assumptions (`:64`). The finite-menu log-asymptotics name the CA-E edge rules (`:68`). The mixing sandwich (`:70-73`) and the Bakry–Émery constant (`:76`) are correct. Assumptions are stated honestly.
- **T2** (`:80-96`). Lemma T2a: β_vω_v[Δ_vΦ]^+ = γ_k[Δ_vΦ]^+. The proposal is fixed and symmetric, so it is weakly reversible and irreducible. The Hajek hypotheses (γ_k nondecreasing to ∞) are stated. HKS 1989 / CHS 1987 are stated with the c = d* boundary left out, and the flat-torus caveat is added (`:92`). The finite-time masses are labelled as illustrations (`:96`).
- **T3** (`:100-120`), re-derived:
  - The KL derivative and the reversibility step.
  - (a−b)(log a − log b) ≥ 4(√a − √b)², the DSC-normalized LSI, |(E_ρ − E_π)f| ≤ osc·TV, and Pinsker.
  - u' ≤ −2αu + ν/(2√2), which gives limsup TV ≤ ν/(8α).
  - (b): ∫E_π∂Ψ = −log(Z_t/Z_0), and γ(W − ΔF) has the right sign.
  - (c): DSC 1996 Thm A.1 by comparison with K(x,y) = π(y), and α ≤ λ/2.
  - The V&J 2009 wording (`:108`) now credits only the inequality form. The periodic-regime qualifier (`:122`) and "no worse well (d* = 0)" are in.
  - The INTERPRETATION (`:124`) is labelled, and says the heat is not shown.
- **T4** (`:132-142`). (a): ‖ρL‖₁ ≤ 2q̄. (b): triangle inequality (Lean `tv_lag_lower_bound`). (c): as in B1. No reversibility is needed, and none is assumed.

## Repo rules

- **CORE.md:7 = README.md:7.** Byte-identical (`cmp`), sha256 aa27bbaf…1b80, the same as on 5192a02. `git diff` of CORE.md, README.md and THEORY.md is empty, both against the base and against a local trial merge into `c7791b1`. The trial merge was clean and not pushed.
- **No cited CORE line shifts.** CORE is untouched. Cited lines: CORE.md:66 (the J display), :70 (heat floor), :86 (worked class).
- **The NESTING.md edits are in place** (2 lines in, 2 out, at :104 and :177). The cited lines :41, :48, :55, :98 and :108 are unshifted. COADAPTATION.md:216 (CA7) and DRIFT_SELECTION.md:68 (DS1) and :120 (DS2) are correct.
- **FAILURES is append-only.** The PR adds one row after the last ledger row (`:249`, `:257` after the merge into `c7791b1`) and one block at the end of the file. Every line-number anchor into FAILURES (CLAIM_MAP_v2.md:956 → :24; FAILURES.md:162 → :47; gate_read_287_v2.md:16 → :43; osc-structure review :124 → :228; this PR's → :222 = PIN-SCOPE-1) sits above the insertion, both on the PR and after the merge.
- **Ledger anchors.** The anchors of the seven rows (TIME.md:42, :60, :86, :102, :124, :132, :144) land on the named headings.
- **PROCESS.md §2.** Nothing in the changed lines uses banned wording or says "solved", "can't", "theory of everything", or claims GR, QM or holography. "only" appears only inside quotations of the miss (FAILURES row and block). The hypothesis sentence is byte-identical at TIME.md:5. "law": see R1.
- **PREREG_GATE.md:27.** 89600fc (23:29:41 EST) changes only `time_checks.py`, `time_toy.out` and `SHA256SUMS_time`. 972c983 (23:32:33 EST) adds the full `time_checks.out` and does not touch the helper: the helper's hash at 89600fc equals the hash at the head (c7e897b9…4bc3). The order of commits is correct. The repository events API returned no push events for the branch, so the push time was not independently confirmed beyond commit order.

## Reruns (nice 19, OMP/OPENBLAS/MKL/NUMEXPR = 1)

- `time_checks.py toy` and the full `time_checks.py` are byte-identical to `checks/time_toy.out` and `checks/time_checks.out`. FAILS 0. sha256 of `time_checks.py` and `time_toy.out` match `SHA256SUMS_time`. Copies: `pr323-reread-time_*.out`.
- The numbers quoted in TIME.md §1–§4 and §7 match the output (9.53 vs 9.58; 3.3e-16; 0.844 vs 0.216; q̄ = 2, 8.84 ≤ 12 > 6; lower bound 0.371, max lag 0.593).
- `crossref_time.py`: 15 of 15 resolve, and the output is identical to `crossref_time.out`.
- **Premerge, run by me, unpiped:** `tools/premerge.sh 323` at 972c983 gave **PASS, 98 of 98 jobs**. It wrote `972c983….ok`. Log: `pr323-reread-premerge-972c983.log`.
- **Lean:** I compiled NestingTime.lean with `lake env lean` from `formal/lean`. I used a temporary copy, which I removed; the checkout's branch was not changed. The axioms are [propext, Classical.choice, Quot.sound] for all three theorems, which equals `lean_axioms_time.out`. Premerge's test_lean does not build this file, because GTAO.lean does not import it.

## Non-blocking notes

1. `TIME.md:94`: "wells shallower than c are still left". Under Hajek, depth equal to c is also left; "of depth at most c" would be exact.
2. The NEST-ESCAPE ledger row says "growth and Morse conditions" without naming Φ(M^{1/2}y). Point it at TIME.md (E1).
3. `T4_qbar_per_edge_clock_bound` (`time_checks.py:521`) could also assert q̄ > Σu, as the nested check does.
4. `main` moved to c7791b1 (#320) after the branch point. The trial merge is clean (CLAIM_MAP and FAILURES auto-merge, no anchor shifts). merge.sh keys on the PR head; the merged tree itself has not been premerged.
5. The first reader's notes 10 and 11 (NEST-TIMEVARY, NEST-CONCENTRATE pointers) wait on #322, as the author's request says.
