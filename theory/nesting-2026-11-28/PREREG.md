# PREREG: nested co-adaptation (Part A predictions), locked before the derivation

*Saturday 28 November 2026, 19:40 America/New_York. Written and hash-locked before the nesting theorem is derived on paper and before any helper script exists. Branched from `main` `d709b196`. Process: `process/PREREG_GATE.md`. Lock: `LOCK.sha256` in this folder (the sha256 of this file); the lock commit is pushed and seen with `git ls-remote` before anything else is written.*

The law of adaptive organization (hypothesis): strongly selected systems minimize the cost of judgment.

## Gate

| Field | Answer |
|---|---|
| **G1. Miss** | Each prediction below names its own outcome as a number or a yes/no with a threshold. A prediction misses when the outcome falls outside the stated threshold. Honest odds of at least one miss across P1–P9: about 0.5 (P2, P6 and P8 carry most of it). |
| **G2. Not an identity** | Mixed, stated per prediction. P1, P4 and P5 are identities of a proof (labelled `CONSISTENCY_CHECK`, information about 0). P2, P3, P6, P7, P8 and P9 ask for a size or a frequency that the planned proofs do not fix before the run (a rate at which a fold is a potential game, a log-log slope, a frequency of a counterexample, a threshold speed). |
| **G3. Named rival** | The simplest null: nesting adds a new failure that the one-level results (CA1, CA1a, CA5, F1–F4) do not already contain. Under that null a hierarchy is just a bigger one-level game, and P2, P6 and P8 would show no new structure. The prior art rival is the literature on potential games (Monderer–Shapley 1996), common-interest and team-shared-cost games, Stackelberg and bilevel games, partial minimization of a convex function, and the partial inverse of a monotone operator (Spingarn 1983). Under it "new" means "not found". |
| **G4. Reach** | Level (a), a toy class we built (finite discrete hierarchies, LQ diffusions). The route to level (b) is that Part A is written as a proved statement about the model of `theory/COADAPTATION.md`, adds CLAIM_MAP rows, and leaves `README.md`, `CORE.md` and `THEORY.md` unedited. No route to level (c): nothing here is a field result. |
| **G5. Next step** | A hit: the numerics are cited by check name in `NESTING.md`. A miss: the claim that missed is weakened or withdrawn in `NESTING.md` in the same change, the line goes in `DEVIATIONS.md`, and a code fix gets a new lock, with the first lock and output kept. After the independent read, a paper error found by the reader outranks any number here. |

**Label.** The folder is a derivation plus numerical checks. Every check is `CONSISTENCY_CHECK` unless its line below says `TEST`. Nothing here is a test of the hypothesis sentence.

## The object, as planned (no derivation written yet)

Finite discrete selection chains as in `theory/COADAPTATION.md` §2 (CA-A to CA-E), arranged in a tree of levels. A team's internal game has potential \(P_T(y;\theta)\) (possibly weighted, \(\omega_j\)); the parent passes the team a parameter \(\theta(u)\); the parent sees the team through a fold. Three folds are on the table: partial minimization (CT34, the team at the argmin of its potential), the team's own equilibrium, and partial marginalization (the team's Boltzmann free energy, CA4(2)). \(\gamma:=\beta_a\omega_a\) is the common matched strength of CA1a. "Whole" is every player of every level in one game.

## Predictions (locked)

**P1 (CONSISTENCY_CHECK, whole hierarchy is a weighted potential).** In a hierarchy where each node's cost is its weight times the total cost of its own subtree, and a node's design reaches its descendants and no other cost (parents pass \(\theta\) down; no upward or sideways dependence), the whole is a weighted exact potential game whose potential is the root's total cost. Outcome: the maximum weighted four-cycle residual is below \(10^{-12}\) in all of 300 random hierarchies (2–4 levels, 3–6 players).

**P2 (TEST, fold of a weighted potential).** Let the whole be a weighted potential game with potential \(\Phi(u,y)\), parent players \(p\) with \(J_p=\omega_p\Phi+h_p\), and fold the team by partial minimization, \(\Phi^*(u)=\min_y\Phi(u,y)\). Predicted: the folded parent game \(J_p(u,y^*(u))\) is a weighted potential game with potential \(\Phi^*\) if and only if the non-potential part \(h_p\) does not depend on the team's state \(y\). Outcomes: (a) with \(h_p\) free of \(y\), residual below \(10^{-12}\) in 100% of 300 draws; (b) with \(h_p\) depending on \(y\) through \(y^*(u)\), residual above \(10^{-6}\) in at least 90% of 300 draws (generic failure). Miss if (b) is below 90%.

**P3 (TEST, marginal versus minimum).** For the whole chain at matched \(\gamma\), the stationary marginal on the parent's design equals \(e^{-\gamma\Phi_F(u)}\), with \(\Phi_F\) the team's free energy, to \(10^{-10}\) (an identity). The minimum fold \(e^{-\gamma\Phi^*}\) is not that marginal: in a non-quadratic discrete example, the total variation between them falls as \(\gamma^{-1}\): the least-squares slope of \(\log\mathrm{TV}\) on \(\log\gamma\), over \(\gamma\in[8,64]\), lies in \([-1.3,-0.7]\). Miss if the slope is outside that band. In the LQ diffusion class the two coincide exactly (the team's Hessian does not depend on \(\theta\)): relative difference of the parent's marginal covariance and \(\bigl(\text{Schur complement of the potential Hessian}\bigr)^{-1}\) below \(10^{-12}\).

**P4 (CONSISTENCY_CHECK, separated clocks).** If the team's clock is made fast and the parent sees the team-averaged rates, the effective parent chain satisfies detailed balance with respect to the marginal \(e^{-\gamma\Phi_F}\) exactly, for every clock ratio. Outcome: detailed-balance residual below \(10^{-12}\) at clock ratios 1, 20, 1000.

**P5 (CONSISTENCY_CHECK, mismatch at one level).** If \(\beta_j\omega_j\ne\gamma\) for one level, the chain is not reversible when the potential has a nonzero mixed difference in the mismatched pair, and the stationary law moves with the clock ratio. Outcome: at a 3× mismatch, the total variation between clock ratios 1 and 20 is above \(10^{-3}\) in a worked example; the log cycle sum equals \((\beta_i\omega_i-\beta_j\omega_j)\) times the mixed difference to \(10^{-12}\).

**P6 (TEST, strong monotonicity under the fold).** For the linear game \(F(z)=Kz\), \(z=(u,y)\), with \(K+K^\top\succeq 2mI\), the Schur complement \(\tilde K=K_{uu}-K_{uy}K_{yy}^{-1}K_{yu}\) (the parent's operator when the team sits at its own equilibrium) satisfies \(\tilde K+\tilde K^\top\succeq 2mI\) with the same \(m\). Outcome: no violation, tolerance \(10^{-9}\), in 10,000 random draws. The converse fails: among random \(K\) with \(K_{yy}+K_{yy}^\top\succ 0\) and \(\tilde K+\tilde K^\top\succ 0\), at least 0.5% have \(K+K^\top\) not positive definite. Miss if the first part has any violation or the second part has fewer.

**P7 (TEST, a team that is strongly monotone but not a potential game).** Let \(K=S+A\), \(S\succ0\), with \(A\) antisymmetric inside the team block only, any speeds, no drift. Predicted: the potential excess is exactly \(d/2\) (CA7 with \(Q=0\)), while the parent's marginal covariance is not \(\tilde S^{-1}\) and moves with the speed ratio: relative deviation above \(10^{-3}\) in at least 90% of 300 draws in which \(A\) is not a multiple of a matrix commuting with \(S\). Miss if the second part is below 90%.

**P8 (TEST, stability does not compose without separation).** There is a three-player hierarchy (parent \(x_1\), team \(\{x_2,x_3\}\), costs of the F2 form) in which the team's game is stable at every speed, the parent's folded game is strongly monotone, and the whole is unstable at equal speeds (it is, for \(c>2\) in COAD-F2's family), yet stable once the team is fast enough. Outcome: a finite threshold ratio of team speed to parent speed exists, and the whole is stable above it and unstable below it, checked by eigenvalues at six ratios. Miss if no finite threshold exists.

**P9 (TEST, mismatched share at one level).** In a two-level shared-driver hierarchy of CT31's form with one level's shares set to \(2\times\) and \(0.5\times\) the stake shares \(w/W\), the Nash point of the whole differs from the joint optimum by an absolute gap that is positive at both settings and is zero at \(s=w/W\) at every level; the gap at the mismatched level is a second-order quantity in the share error near \(s=w/W\) (the ratio of the gap at \(1.1\times\) to the gap at \(1.05\times\) lies in \([3.2,4.8]\)). Miss if the ratio is outside that band.

## What is not predicted here

The Lean lemmas, the prior-art findings and the odds that the statement is new are not scored predictions. The prior-art search (potential games, hierarchical and nested games, Monderer–Shapley, Stackelberg, aggregative games, partial inverses of monotone operators) is run after the derivation and written in `NESTING.md` §7. My prior, written now: the composition statement in its common-interest form is very probably known in substance (at least 85%), the monotone Schur-complement lemma is known as a partial inverse (at least 90%), and the package as a statement about co-selected hierarchies with the Boltzmann marginal and the excess split has odds of about 10–20% of not being found.

## Known history (disclosed)

Before this lock I had read the files the brief names and sketched, in working notes and in my head, candidate forms of P1, P2 and P6 (including that the fold works when the non-potential part does not see the team, and that the Schur complement of a strongly monotone operator is monotone). No proof was written and no code run. P6 and the "if" half of P2 are therefore predictions I expected to hold, not blind ones. P3's slope band, P7, P8 and P9 were set without a derivation.

## Order of work (the launch rule, `process/PREREG_GATE.md:27`)

1. Lock: `LOCK.sha256` holds the sha256 of this file; the commit is pushed and seen with `git ls-remote`.
2. Derive on paper (`NESTING.md`); write the helpers under `checks/`.
3. Toy run: every helper the scored path calls runs on toy inputs; the helper hashes and the hashes of the toy outputs go in `checks/SHA256SUMS_toy`, pushed and seen with `git ls-remote` before step 4.
4. Full run from a fresh GitHub clone at the step 3 commit, at `nice -n 19` with one thread per BLAS library. The output is committed under `checks/`. A prediction that misses is reported as it stands, with its cause.
