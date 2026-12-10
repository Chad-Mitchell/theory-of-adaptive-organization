# Acceptance tests 3 and 4: a bad strict equilibrium in an aligned game, and splits that must keep private deviations (10 Dec 2026)

**The plain version.** When each party pays a share of every cost that matches its share of the stakes, with the same plans and information (and, under a risk cap, with the priced risk among the shared costs; `CORE.md:78`), the team's best plan is one that nobody wants to break. It does not make it the only such plan: two parties can still lock into a worse habit that neither will leave alone. And a problem that splits cleanly for the team's cost and risk can still be wrong to split when parties act for themselves, because what one party pays privately can depend on another part. Both checks below are exact calculations on declared finite models.

These are fixtures for two of the eight acceptance tests in the aim check (tests 3 and 4). They add code and tests; they change no stated result.

## Test 3: an aligned game with a bad strict equilibrium

Two parties choose \(a\) or \(b\) without seeing each other. The team pays 0 at \((a,a)\), 2 at \((b,b)\) and 4 on a mismatch. Each party pays half of every charge, so shares match stakes (`CORE.md:78`). In this uncapped fixture every private cost is exactly half the team cost. Equal shares alone would not be enough under a binding cap, since a party could prefer an unsafe alternative that the cap rules out only for the recommendation. `tools/test_strategic_design.py::test_aligned_game_with_bad_strict_equilibrium` checks, in exact fractions:

- the follower value and the self-interested mediator value are both 0: the incentive gap is zero, and the team optimum \((a,a)\) is a pure Nash point;
- \((b,b)\) is also a pure Nash point, with team cost 2, and it is **strict**: either party alone raises its own cost from 1 to 2 by switching;
- the worst obedient (correlated) value, the same program with \(J\) negated (`tools/strategic_design.py:62-63`), is \(8/3\). It is attained by the distribution \((1,2,2,4)/9\) on \((aa,ab,ba,bb)\), which is the mixed equilibrium that puts \(1/3\) on \(a\) for each party. The test re-checks its obedience exactly.

So "the team optimum is an equilibrium" holds here, and "every equilibrium implements the team optimum" is false, as `README.md:15` says ("worse such points can remain"). A zero gap from `tools/strategic_design.py` certifies the **best** obedient point (the program searches the whole optimal face), never all equilibria; which one a population reaches is a selection question (`CORE.md:79-85`).

## Test 4: a split must preserve private deviations

`CORE.md:191` requires exact folding to keep the joint kernel and the feasible deviations. The compact solver checks cost and risk for binary builds (`theory/design-large-2026-12-08/NOTE.md:53-79`). `tools/split_check.py` adds the strategic half. It takes the full problem (a solver tree with leaf accounts) and the proposed parts, and checks the following:

- **Information names.** Each information set is in exactly one part, with the same actions and owner. This is a diagnostic only.
- **The kernel.** With accounts removed, the full tree must be *identical* to the parts played one after another, with no part seeing another part's history, in some order. That means the same chance probabilities, menus, timing, charges, losses and ruin on every path. It is what fixes who observes what. Matching names and equal expected scores do not: a fair charge of 0 or 2 has the same mean as a constant 1. A problem whose parts interleave in time must be rewritten in this sequential form before it can be checked.
- **Accounts on every path.** Each party's account on every path matches the sum of its accounts in the parts.

Then, over every complete plan profile, it checks team cost \(J\), ruin probability under the claimed composition rule (`or_independent` or `sum`), each party's own cost and each party's best unilateral gain. Cost, risk, account and deviation failures return a witness profile, and account and deviation failures also name the party. Kernel and information failures return neither. Exact, not fast; unilateral deviations only. Cap allocation across parts is not checked.

`tools/test_split_check.py` checks four cases:

| case | cost | risk | information | accounts | deviations |
|---|---|---|---|---|---|
| independent product of two one-party parts | holds | holds as \(1-\prod(1-r_k)\); fails as a sum (\(5/8\) is not \(1/4+1/2\)) | holds | holds | holds |
| same team ledger, but B's choice \(v\) adds a private cost of 2 to A after \(x\) | holds | holds | holds | **fails** | **fails** at \((x,v)\) |
| B sees A's move in the full problem; the split gives B one blind choice | — | — | **fails** | — | — |
| B copies A's bit in the full problem; in the split, B's sets have the same names but follow an independent coin (all scores zero) | holds | holds | names hold; **kernel fails** | holds | holds |
| a fair charge of 0 or 2 against a constant 1 | holds in expectation | holds | **kernel fails** | — | — |
| a shared discount when both choose the cheap option | **fails** | — | kernel fails | — | — |
| a part charges a passive party that the full problem does not | holds | holds | holds | **fails** | — |

In the second case the split is right for followers and wrong for self-interested parties: the team value is 0 in the full problem and in the parts, and \((x,v)\) is a pure Nash point of each part. In the full problem A leaves it, and the best pure Nash point costs the team 1.

**Why the check is the right one, and its scope.** Suppose the kernel and the path accounts hold. Then for pure plan profiles, a party's alternatives are the product of its plans in the parts, and its cost adds across parts at every profile, its alternatives included. So every unilateral gain adds across parts, and so does the best one. The check still computes deviations directly, so a wrong argument cannot hide a failure. This does **not** extend to mediated (correlated) recommendations. A party that obeys in each part separately can gain when its recommendation in one part reveals something about another part. Obedience there has to be checked on the party's whole recommendation, with `tools/strategic_design.py` run on the full problem.

## What this does not cover

Coalitions; credibility off the path (obedience is plan-level, as in `tools/strategic_design.py`); approximate splits (they need uniform interface errors and cap slack, `CORE.md:191`); and the general question of which coupled families can be split at all (OPEN, `CORE.md:191`). A failed split check is not proof that no other split works. Rival plans are held fixed; the result covers pure plan profiles only.

Run: `python3 -m pytest tools/test_strategic_design.py tools/test_split_check.py`.
