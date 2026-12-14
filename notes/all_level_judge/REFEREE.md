# Referee report

*14 December 2026. Independent of `checks.py`, `proofs_checks.py`, `snap_checks.py`, `DISPUTES.md`, and `astraA7/`. Head reviewed: `563add61`. Re-derivation: `referee_checks.py` (fractions for every rational claim; one marked float block). That script passes. The example sweep opens at risk 0.945249 and the surely-failing reset ends at \(2.628805\times 10^{-4}\). The closed-form ODE residual is \(1.24\times 10^{-14}\) and the smooth-fit residual is 0.*

## Overall verdict

**NOT SAFE** to draft a paper from, as labeled.

The rational identities, the repaired menus, the band algebra, and the renewal arithmetic hold under the hypotheses the proofs actually use. Nothing here contradicts `CORE.md`. The draft is blocked by three things a paper would otherwise copy: the separated-dual and one-block claims as printed omit the hypotheses their own counterexamples need; the Radner credit sentence names the wrong theorem; the two-row claim attributes that geometry to Dantzig and Wolfe 1960.

## Strongest objection

The separated-dual line, as printed, is one hypothesis short of the theorem that was proved. On a finite product menu with additive charge, additive ruin, and one ex ante cap, the maximum over \(\lambda\ge 0\) of the sum of the local priced minima, minus \(\lambda\epsilon\), equals the value of free ex ante lotteries. On the repaired CE1 menu that maximum is 2 and the pure value is 3. The proof assumes those lotteries. The claim line does not. Lifting the line as a proved theorem republishes a gap the notes have already computed.

## Per-claim verdicts

`Label` is whether `proved` / `numerical` / `known` matches the evidence. `Credit` is whether the named source is the right one.

| # | Claim | Verdict | Label | Credit |
|---|---|---|---|---|
| 1 | Separated dual equals \(V_\epsilon\) | **GAP** | proved, once lotteries are restored | Everett / Pε for the dual; Dantzig–Wolfe for the prices, and that credit belongs on this line |
| 2 | Tie-break: \(U\le\epsilon\) at price 0, or \(L=U=\epsilon\) at a positive price | **HOLDS** | proved | none claimed; the test is local to these notes |
| 3 | A cap-feasible face selection randomizes in at most one block | **GAP** | proved, once additive ruin is restored | same one-constraint geometry as the two-row fact |
| 4 | Price 0, risks \(0\) and \(1/4\), cap \(1/2\) | **HOLDS** | numerical | — |
| 5 | Repaired CE1: pure 3, lottery 2, risks in \(\{0,1/2,1\}\), M never priced-minimal | **HOLDS** | numerical | the gap is the Everett gap, recomputed |
| 6 | Everett sufficiency; ITEM_04 three-point gap | **HOLDS** | known | right. ITEM_04 rows \((r,J)=(0,2),(1/2,3/2),(1,0)\): pure \(3/2\), lottery 1, price 2. The notes' caveat that Everett's text was not re-read still stands |
| 7 | CE1b: pure split and independent weight \(1/2\) both cost 1 at risk \(1/2\) | **HOLDS** | numerical | — |
| 8 | CE2a: private charge squared at least 2; public coin costs 1 at risk \(1/2\) | **HOLDS** | numerical | — |
| 9 | CE2b: public value \(10/21\) at price \(32/7\); private survival at most \(289/441<2/3\) | **HOLDS** | numerical | the bound is sharp at unsafe probabilities \(16/21,16/21\) |
| 10 | Common randomness is necessary iff no product is optimal; one biased coin then suffices | **HOLDS** | proved | the coin half is the two-row fact (CORE; paper 4), under linear \(J\), linear \(r\), one cap, finite support |
| 11 | CE2c: product CS is optimal; same marginals, risks \(1/2\) and \(3/4\); price 3 selects CS after A's safe cost rises to 2 | **HOLDS** | numerical | — |
| 12 | CE3: cap price 0 misses the token limit; quotas \((1,0)\) cost 1 at risk \(1/5\) | **HOLDS** | numerical | — |
| 13 | CE4: both leaves cost \(1/4\) at risk 0; matched width 6, crossed width 8 | **HOLDS** | numerical | G2, recomputed from the row partition. These are two instances, not one menu |
| 14 | G2 row classes; person-by-person necessity; Radner sufficiency | **GAP** | known for G2 and for necessity | **wrong as written.** See the required fix |
| 15 | Positive chain: price 3 costs \(29/20\); least-risk at price 4 costs \(69/20\) | **HOLDS** | numerical | — |
| 16 | Continuation price \(d=\lambda-H(0)\) separates as \(K(d)\) | **HOLDS** | proved | in this reset model only. Piunovskiy–Zhang is the missing related citation; it is not this diffusion |
| 17 | \(F\) is a bijection of \((0,\infty)\) onto \((0,\infty)\) | **HOLDS** | proved | for \(w,\rho,z>0\). The derivative reduction \(N'(u)=2u\sinh(2u)\) checks out |
| 18 | Lifetime ruin \(R=sp/(1-s(1-p))\) | **HOLDS** | proved | memoryless restarts, ruin only on failure. For \(\rho>0\) and finite \(b>0\), \(s=\operatorname{sech}(zb)<1\), so the denominator is positive |
| 19 | Every \(\epsilon>0\) is met at some \(\lambda\ge 0\); slack above the zero-price risk; cap 0 has no finite price if every reset fails with probability at least some positive number | **GAP** | the feasibility and cap-0 halves are proved; the optimality sentence is one inequality short | same Piunovskiy–Zhang gap as 16 |
| 20 | At \(e^b=2\): \(\cosh=5/4\), \(\sinh=3/4\), \(\operatorname{sech}=4/5\), \(\tanh(b/2)=1/3\); safe and cheap tie at \(d=1\) | **HOLDS** | numerical | \(\exp(2/3)<2\) is an exact series bound, so the normalizing \(w\) is positive |
| 21 | Risks \(2/3\), \(1/2\), \(1/2\), \(3/5\) | **HOLDS** | numerical | — |
| 22 | Fresh weights at caps \(1/5\), \(1/2\), \(3/5\) are \(1/8\), \(1/2\), \(3/4\) | **HOLDS** | numerical | \(q(\epsilon)=\epsilon/(2(1-\epsilon))\) at \(s=4/5\) |
| 23 | ODE residual \(<10^{-9}\), smooth fit \(<10^{-12}\), \(H''(b)<0\); sweep from about 0.945 down to 0, and down to about \(2.6\times 10^{-4}\) | **HOLDS** | numerical, and the bounds are residuals of the closed form | the ODE cancellation is an identity once \(z^2=2\rho/\sigma^2\). The float check is weaker than that identity |
| 24 | Fourth-root band and zero-discount renewal rate: Dixit 1991, Chalkley 1997, re-derived as CL19 | **HOLDS** | known | matches CL19, including the standing admission that the factor 6 was re-derived and not checked against the papers' displays. Keep that admission |
| 25 | Generator of \(h\) equals \(wb^2/3\) inside and is at least that outside | **HOLDS** | proved | algebra at \(b^4=6k\sigma^2/w\). This prices policies that pay \(k\) to jump back to 0 |
| 26 | \(k=1/6\), \(w=\sigma^2=1\): \(b=1\), rate \(1/3\), \(h(1)-h(0)=1/6\) | **HOLDS** | numerical | — |
| 27 | With the reset removed, the scalar gap hits 0 with probability 1 and the mean time is infinite | **HOLDS** | proved | the gap in this note is one-dimensional. The exit formula used is the scalar one |
| 28 | From \(x=1\), mean time to exit \((0,16)\) is 15; probability of hitting 0 first is \(15/16\) | **HOLDS** | numerical | \(\sigma^2=1\) |
| 29 | Two-state balance: never reset when \(k>1/(\alpha+\beta)\), including \(\beta=0\); immediate reset when \(k\) is smaller | **HOLDS** | proved | objective is \(m+ku\) with misaligned flow equal to 1. At equality every policy on the line ties; the claim does not say otherwise |
| 30 | \(\alpha=\beta=1\), \(k=1\): rates \(1/2\), \(1\), and \(3/4\) at \(m=1/4\) | **HOLDS** | numerical | — |
| 31 | Pure-equilibrium ratio 2; mixed equilibrium at probability \(1/3\) costs \(7/3\) | **HOLDS** | numerical | common-payoff reading of the stated team costs |
| 32 | All-leave and all-follow on \(w\Phi_0\le\lambda sc<w(\Phi_0+\Phi_1)\) | **HOLDS** | known | matches CR2 in `theory/swarm-2026-11-27/COUPLINGS.md`, including the strict upper bound. Granovetter 1978 is the threshold form the repo already names |
| 33 | \(\lambda sc=3/2\) lies strictly inside \([1,2)\) | **HOLDS** | numerical | the endpoint \(\lambda sc=1\) is indifference and is not this example |
| 34 | Equal lottery of perpetual exposure and zero exposure has ruin probability \(1/2\) and meets cap \(1/2\) with no realignment and no finite horizon | **HOLDS** | proved | under the section's hazard: perpetual exposure ruins with probability 1, zero exposure with probability 0 |
| 35 | Cap \(1/2\) is cheap alone at price 0; cap \(1/4\) uses price 2 and weight \(1/2\); cap 0 keeps price 2 and weight 0 | **HOLDS** | numerical | one block, cheap \((0,1/2)\) |
| 36 | Prior ruin \(q\) and conditional continuation risk \(r\) combine as \(q+(1-q)r\) | **HOLDS** | proved | law of total probability, as defined |
| 37 | Tripling grandchild charges moves the support from \([2,4]\) to \([6,12]\) | **HOLDS** | numerical | price 3 on the tripled menu selects risk 1 |
| 38 | Bands scale as \(g^{\ell/4}\) and mean waits as \(g^{\ell/2}\) | **HOLDS** | proved | under the assumed schedule, the zero-discount band, common \((w,\sigma^2)\), and slack ruin. The schedule is an assumption |
| 39 | \(g=16\), \(k_0=1/6\): \(b_\ell=2^\ell\), \(T_\ell=4^\ell\) | **HOLDS** | numerical | — |
| 40 | Smallest deterministic alphabet equals a minimum hitting set of the acceptable responses | **HOLDS** | proved | cooperative team, fixed receiver record, installed decoder, parent sees the context. Wording should say equal cardinality; the construction takes the hitting set as the alphabet |
| 41 | One linear cap is one pure profile or a mixture of two; "the decomposition form is Dantzig and Wolfe 1960" | **GAP** | known for the two-row fact | **the Dantzig–Wolfe clause is the wrong paper** |
| 42 | \((S,s)\) is Scarf 1960; reflection without a jump to zero is Harrison; the two-band cash policy is Constantinides and Richard 1978; cited, not re-derived | **HOLDS** | known | the descriptions match those theorems, and the notes do not re-derive them. The unresolved-DOI caveat in `SNAP.md` should stay |

## Required fixes

1. **Claim 1.** Add free ex ante lotteries, and say \(V_\epsilon\) is that lottery value. Without them the repaired CE1 menu has pure value 3 and dual value 2. Theorem AL in `NOTE.md` already has the hypothesis; the claim line dropped it.

2. **Claim 3.** Add additive charge and additive ruin. Without them CE2a is a counterexample: at the supporting price the face is both-safe and both-cheap, the public coin costs 1 at risk \(1/2\), and every single-block randomization that meets the cap has charge squared at least 2.

3. **Claim 14 and the credit paragraph in `NOTE.md`.** Radner, *Ann. Math. Statist.* 33 (1962), Theorem 1: if the team payoff is concave and differentiable in the joint action, a stationary person-by-person rule is team-optimal. The quadratic-Gaussian theorem is the later case in which the optimal rules are linear. State both, and keep the sentence that neither is this finite cap. CE4 still shows a person-by-person minimum of the priced score missing the team minimum, because that parity score is not concave. Person-by-person necessity (Marschak and Radner 1972) is right. G2 as KNOWN-IN-REPO is right.

4. **Claim 41.** Delete "the decomposition form is Dantzig and Wolfe 1960" from the two-row line. Dantzig and Wolfe, *Operations Research* 8 (1960), is the decomposition principle: a master problem prices coupling rows and blocks optimize at those prices. That is the right credit for the separated dual (claim 1), and `NOTE.md` already says so. The two-row fact is CORE and paper 4's proposition, restated in `papers/main/ERRATA_2026-12-14.md`: finite menu, free shared draw, one feasible ex ante ruin cap, one row or two rows straddling the cap.

5. **Claims 16 and 19.** Cite Piunovskiy and Zhang, "Primal-dual programs for the constrained optimal impulse control: discounted model", arXiv:2504.18387 (25 April 2025; accepted, *Journal of Convex Analysis*). They give occupation-measure primal programs, a Lagrange dual, absence of a duality gap under their conditions, and optimal \((J+1)\)-mixed strategies, for a deterministic semiflow. That is the constrained-impulse prior for one extra mixture weight and for a Slater-type positive cap. It does not contain the Brownian band, the identity \(d=\lambda-H(0)\), or the cap-0 failure when every reset fails with positive probability. Those stay proved here. Leaving the paper out makes the dynamic half look uncited.

6. **Claim 19, the written proof.** Add the obstacle line. The comparison lemma already gives \(\sinh u/u\) strictly increasing, so \(\sinh(zx)/\sinh(zb)\le x/b\) and \(H'(x)\ge 0\) on \([0,b]\). Thus \(H(x)\le H(b)\) inside the band, and resetting inside does not improve on the band. Smooth fit, \(H''(b)<0\), and the outside generator inequality are already written. Feasibility of every \(\epsilon>0\), and the statement that cap 0 has no finite supporting price when \(p_{\min}>0\), stand from the risk formula and from \(H(0)<w\sigma^2/\rho^2\). The sentence that the band attains the constrained minimum needs the obstacle line on the page.

7. **Keep the hypotheses that change the answer**, in the theorem statements a draft would actually print:
   - cooperative team (a self-interested block also needs the stake share of the priced ruin term; CORE, many parties);
   - one ex ante cap (CORE: several task constraints can require more than two plans);
   - finite menus when invoking Pε (the diffusion cap-0 statement is CORE's curved-frontier caveat, a compact frontier with no finite endpoint price; it does not contradict Pε);
   - free lotteries for the dual equality;
   - additive charge and additive ruin for separation, the tie-break sums, and one-block mixing;
   - for \(K(d)\): ruin only when a reset fails, and conditional failure probabilities that add and stay in \([0,1]\);
   - for the fourth-root scaling: the zero-discount band policy, slack ruin, and a common \((w,\sigma^2)\). The geometric lump schedule is assumed.
   - scalar Brownian motion wherever a hitting probability is quoted.

8. **Do not merge the two downward scalars.** In the static additive problem the cap signal is \(\lambda^*\). In the reset problem the block price is \(d=\lambda-H(0)\). At the example band, safe and cheap tie at \(d=1\), while the raw price \(\lambda=1+H(0)>1\) selects safe and drops the cheap reset.

9. **Wording a draft should not blur.** Claim 13's fee \(1/4\) is the two-leaf menu; widths 6 and 8 are the four-bit tree. Claim 40 should say the smallest alphabet has the same cardinality as a minimum hitting set. Claim 24 should keep CL19's admission that the factor 6 was re-derived and not read off Dixit's or Chalkley's displays. Claim 27 should say one-dimensional.

## Relation to CORE

Checked, and consistent.

- Theorem Pε gives a finite supporting price on a finite menu with free common lotteries, including at the minimum reachable risk. Claim 19's cap-0 exception is an infinite policy set (stopping times). CORE already records that a compact curved frontier can lack a finite endpoint price. The diffusion example is that caveat.
- The split theorem excludes a cap on any member failing, because that event is not a sum of local expectations. CE2a's mixed difference \(-1\) is that exclusion. Theorem AL prices an additive cap; it does not extend the split theorem to a union.
- The fold \(\Phi_v(\lambda)\) is CORE's nesting sentence applied to the priced score: the parent uses the child's minimized cost at the interface.
- One linear cap, one row or two straddling rows, is CORE's finite-design paragraph. Several constraints can need more than two rows. Claim 10 stays inside one cap.
- The CRED window matches CR2, and the pure-equilibrium ratio on the coordination menu is not the shared-driver price-of-anarchy bound. SNAP already separates them. The bound does not shrink with selection strength, which is CORE's CA1b.
- Cooperative comparisons do not say which coalitions form. The proved claims are team problems, one designer. Claim 40 says cooperative. That matches CORE.

## Comparison after the verdict

`DISPUTES.md` and `astraA7/` were read only after the table above was fixed. The twelve repaired numerical statements in `DISPUTES.md` match this re-derivation. Two decisions there should not stand. The Radner sentence was left as quadratic-Gaussian because the concavity theorem was not checked; the 1962 argument's first sufficiency theorem is the concave differentiable case, with the quadratic-Gaussian linear rules after it. Piunovskiy–Zhang was left unread; the abstract is the constrained discounted impulse dual for a deterministic semiflow, and it belongs in the credit for claims 16 and 19 without replacing the Brownian proofs.

## What the arithmetic does support

Under the hypotheses named in the proofs, the menus, the tie-break test, the product-versus-public-coin distinction, the continuation price, the lifetime-risk formula, the fourth-root verification function, the two-state balance, the exposure lottery, and the level scaling are correct as labeled. The block is the claim sheet and the credit paragraph, not the fractions.

## Round 2

*Head reviewed: `6b1bc99e`. The seven required fixes and the four wording tightenings were checked against the section above. `referee_checks.py`, `checks.py`, `proofs_checks.py`, and `snap_checks.py` were re-run on this head. All four pass. The float sweep is unchanged: opening risk 0.945249, surely-failing tail \(2.628805\times 10^{-4}\), ODE residual \(1.24\times 10^{-14}\), smooth fit 0.*

### Overall verdict

**SAFE** to draft a paper from, as labeled.

The claim lines now carry the hypotheses that change the answer. The Radner credit matches the concave-differentiable sufficiency theorem, with the quadratic-Gaussian linear rules named as the later case. Dantzig–Wolfe is on the separated dual and off the two-row line. The obstacle inequality is on the page and the derivative it uses is the right one. No new false statement turned up in the changed text.

### Fix-by-fix

| Fix | Status |
|---|---|
| 1. Lottery value, and CE1's pure gap of 3 against dual 2 | **Fixed.** Claim 1 and Theorem AL both say \(V_\epsilon\) is the free-ex-ante-lottery value, and both record pure 3 against dual 2 on the repaired menu. |
| 2. One-block mixing only under additive ruin; CE2a otherwise | **Fixed.** Claim 3, the tie-break paragraph in `NOTE.md`, and the proof in `PROOFS.md` all state the hypothesis and the counterexample. `checks.py` records the one-block boundary: partner safe forces charge at least \(3/2\) (square \(9/4>2\)); partner cheap has union risk 1. |
| 3. Radner 1962 is concave differentiable sufficiency; quadratic-Gaussian linear rules are the later case; neither is this cap | **Fixed.** Claim 14 and the `NOTE.md` credit say so, and they add the published side conditions (expected payoff bounded above, and locally finite at the rule). Person-by-person necessity and the G2 credit are unchanged. CE4 is still described as a non-concave score. |
| 4. Dantzig–Wolfe off the two-row line; two-row fact is CORE and paper 4 | **Fixed.** Claim 41 is the erratum's statement: finite menu, free shared draw, one feasible ex ante ruin cap, one row or two rows straddling the cap. Claim 1 and the `NOTE.md` credit put Dantzig and Wolfe 1960 on the block prices of the separated dual, and say that credit is not the two-row geometry. |
| 5. Cite Piunovskiy and Zhang, arXiv:2504.18387, as the deterministic-semiflow dual, not as a proof of the Brownian identities | **Fixed.** Claims 16 and 19 and the related-prior paragraph in `PROOFS.md` give occupation-measure primals, a Lagrange dual, no gap under their conditions, and \((J+1)\)-mixed strategies. They exclude the Brownian band, \(d=\lambda-H(0)\), and the cap-0 failure. The paper does name a Slater condition for the duality gap, so "Slater-type" is fair. |
| 6. Obstacle inequality from \(\sinh u/u\) increasing | **Fixed.** `PROOFS.md` derives \(\sinh(zx)/\sinh(zb)\le x/b\), hence \(H'(x)\ge 0\) on \([0,b]\) and \(H(x)\le H(b)\), and it uses that line in the verification. The closed form of \(H'\) matches the ODE solution. \(H''(b)<0\) for \(b>0\) is the strict form of the comparison \(u\coth u>1\). |
| 7. Standing hypotheses, and \(\lambda^*\) is not \(d\) | **Fixed.** `CLAIMS.md` lists them, and says a line uses one only for the result that names it. The scaling bullet names the zero-discount scalar band, slack ruin, and the assumed schedule. Claim 16, the standing list, `SNAP.md`, and the close of `NOTE.md` all separate \(\lambda^*\) from \(d=\lambda-H(0)\), including the example in which \(d=1\) ties the resets and \(\lambda=1+H(0)>1\) selects safe. |

Wording tightenings, all four present: the two-leaf fee \(1/4\) is separated from the four-bit widths 6 and 8; the hitting-set claim says equal cardinality and that the construction uses that set as the alphabet; the factor 6 is re-derived and not read off Dixit's or Chalkley's displays; the no-reset claim says one-dimensional.

### Scan of the changed text

No new false identity and no new overclaim that a draft would have to retract. The ratio \(\sinh(zx)/(zx)\) in the obstacle paragraph is the limit at \(x=0\); the closed form gives \(H'(0)=0\), and the inequality as written is for \(x>0\). That endpoint does not affect \(H'\ge 0\).

### Remaining required fixes

None.
