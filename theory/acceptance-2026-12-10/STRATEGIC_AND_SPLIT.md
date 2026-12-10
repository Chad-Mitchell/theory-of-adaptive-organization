# Acceptance tests 3 and 4: a bad strict equilibrium in an aligned game, and splits that must keep private deviations (10 Dec 2026)

**The plain version.** Giving every party the same share of the stakes makes the team's best plan one that nobody wants to break. It does not make it the only such plan: two parties can still lock into a worse habit that neither will leave alone. And a problem that splits cleanly for the team's cost and risk can still be wrong to split when parties act for themselves, because what one party pays privately can depend on another part. Both checks below are exact calculations on declared finite models.

These are fixtures for two of the eight acceptance tests in the aim check (tests 3 and 4). They add code and tests; they change no stated result.

## Test 3: an aligned game with a bad strict equilibrium

Two parties choose \(a\) or \(b\) without seeing each other. The team pays 0 at \((a,a)\), 2 at \((b,b)\) and 4 on a mismatch; each party pays half of every charge, so shares match stakes (`CORE.md:78`). `tools/test_strategic_design.py::test_aligned_game_with_bad_strict_equilibrium` checks, in exact fractions:

- the follower value and the self-interested mediator value are both 0: the incentive gap is zero, and the team optimum \((a,a)\) is a pure Nash point;
- \((b,b)\) is also a pure Nash point, with team cost 2, and it is **strict**: either party alone raises its own cost from 1 to 2 by switching;
- the worst obedient (correlated) value, the same program with \(J\) negated (`tools/strategic_design.py:62-63`), is \(8/3\), attained by the mixed equilibrium that puts \(1/3\) on \(a\) for each party.

So "the team optimum is an equilibrium" holds here, and "every equilibrium implements the team optimum" is false. A zero gap from `tools/strategic_design.py` certifies the **best** obedient point (the program searches the whole optimal face), never all equilibria; which one a population reaches is a selection question (`CORE.md:79-85`).

## Test 4: a split must preserve private deviations

`CORE.md:191` requires exact folding to keep the joint kernel and the feasible deviations. The compact solver checks cost and risk for binary builds (`theory/design-large-2026-12-08/NOTE.md:53-79`). `tools/split_check.py` adds the strategic half. Given the full problem (a solver tree with leaf accounts) and the proposed parts, it enumerates every complete plan profile and compares five things: legal information (every information set in exactly one part, with the same actions and owner), team cost \(J\), ruin probability under the claimed composition rule (`or_independent` or `sum`), each party's own cost, and each party's best unilateral gain. A failure returns the first witness profile and party. Exact, not fast; unilateral deviations only.

`tools/test_split_check.py` checks four cases:

| case | cost | risk | information | accounts | deviations |
|---|---|---|---|---|---|
| independent product of two one-party parts | holds | holds as \(1-\prod(1-r_k)\); fails as a sum (\(5/8\) is not \(1/4+1/2\)) | holds | holds | holds |
| same team ledger, but B's choice \(v\) adds 2 to A's own cost after \(x\) | holds | holds | holds | **fails** | **fails** at \((x,v)\) |
| B sees A's move in the full problem; the split gives B one blind choice | — | — | **fails** | — | — |
| a shared discount when both choose the cheap option | **fails** | — | — | — | — |

In the second case the split is right for followers and wrong for self-interested parties: the team value is 0 in the full problem and in the parts, and \((x,v)\) is a pure Nash point of each part. In the full problem A leaves it, and the best pure Nash point costs the team 1.

**Why the check is the right one.** If information and accounts hold, deviations hold: a party's plan is a product of its plans in the parts, and its cost adds across parts, so the least of a sum is the sum of the least values. The check still computes deviations directly, so a wrong argument cannot hide a failure.

## What this does not cover

Coalitions; credibility off the path (obedience is plan-level, as in `tools/strategic_design.py`); approximate splits (they need uniform interface errors and cap slack, `CORE.md:191`); and the general question of which coupled families can be split at all (OPEN, `CORE.md:191`). A failed split check is not proof that no other split works.

Run: `python3 -m pytest tools/test_strategic_design.py tools/test_split_check.py`.
