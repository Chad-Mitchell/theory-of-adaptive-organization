# Review A — SCALING.md, its checks, and NOTE.md §4

Scope: `theory/design-solver-2026-12-08/SCALING.md`, `code/scaling/`, `code/scaling_checks.py`, and section 4 of `theory/design-solver-2026-12-08/NOTE.md`, read against `README.md` and `CORE.md`. Status words are those at `CORE.md:199–203` (PROVED, KNOWN, OPEN, EXAMPLE); PROVED-IN-CLASS is the class restriction already used for Theorem D, and CONJECTURE is the scope word CORE sends to the claim map.

Re-ran `python3 -B blocks.py`, `width.py`, `interfaces.py`, and `progress.py` in `code/scaling/`, and `python3 -B theory/design-solver-2026-12-08/code/scaling_checks.py` from the repo root. Stdout matched the four `.out` files and `scaling_checks.out` (S1 200/200, 163 satisfiable; S2 60×3; S3 deterministic 9 and lottery 17/2; S5 stuck at M for M = 1, 10, 1000). An independent history-dependent enumeration of the blocks instance gives the same optima as the printed Markov tables (9/16 unperturbed, 27/32 perturbed). The 3SAT, clause-factor, SUBSET SUM, direct zero-risk POMDP, and S1/S3 reductions are polynomial and enforce the information constraints as stated. Opened sources for Papadimitriou–Tsitsiklis 1987, Bernstein–Givan–Immerman–Zilberstein 2002, Tsitsiklis–Athans 1985, Hajek 1988, and Arora–Barak 2009 (TQBF PSPACE-complete; time hierarchy). Garey–Johnson 1979, Dechter 1999, Kushilevitz–Nisan 1997, Monderer–Shapley 1996, and Blume 1993 were not re-read page by page; authors, titles, years, and the attributed theorems match the standard citations, so the page-level match is unverified and is not treated as a defect.

## BLOCK

None.

## MINOR

1. `theory/design-solver-2026-12-08/NOTE.md:66` and the matching docstring in `code/scaling_checks.py:23`. “No charges, caps or numbers” is loose. `sat_tree` uses the uniform draw `1/m` and leaves `leaf(0, 1, 1)` versus `leaf(0, 0, 0)`, and the check calls the solver with stake 1 and cap 1 (the cap does not bind). The NP-completeness claim itself is right: value 0 iff the formula is satisfiable, the tree is linear in the formula, and the information set is the variable name only. Fix: say “0–1 loss, a uniform clause draw, and no numeric charge tariff or binding cap.”

2. `theory/design-solver-2026-12-08/NOTE.md:68`. “Exact design in time linear in the number of parts” is broader than the bounds proved in SCALING. The split is linear in the total size of the local tables, `O(H ∑ A_i S_i²)`, not in the number of parts alone (`CORE.md:65` is the correctness of the split). Bucket elimination at induced width `k` is polynomial for fixed `k` and listed domains, and one public cap multiplies by a logarithmic number of oracle calls, which the same sentence already mentions. The certified gap is the omitted oscillations plus the priced cap slack when the relaxed minimizer is feasible, not only “what was cut.” Fix: state those four bounds as in SCALING §§2–4, and bound `[L, U]` by the omitted oscillations plus `λ(ε − r(y))` when `y` is feasible.

3. `theory/design-solver-2026-12-08/code/scaling/width.py:190`. The transcript line “public 6” is a hardcoded string. The pure costs for budgets `0..15` are checked against brute force, and 6 is the right public cost (mix all-protected, cost 15 and risk 0, with all-unprotected, cost 0 and risk 1, at weight `9/15`). Fix: compute that mix in the test and assert it equals 6 before printing.

4. `theory/design-solver-2026-12-08/NOTE.md:66`, same sentence as item 1. Tsitsiklis and Athans, IEEE Transactions on Automatic Control 30 (1985), is a real paper and Corollary 4.1 shows the static discrete team decision problem is NP-hard. It does not state the PSPACE or NEXP bounds. The qualifier “for the team decision problem” keeps the attribution accurate, but the citation sits in the compact-dynamics sentence. The published title hyphenates “Decision-Making.” Fix: end the compact-dynamics citation after Bernstein 2002, and cite Tsitsiklis–Athans in a separate clause for the static team problem, with the hyphenated title.

RESULT: PASS
