# One ruin price on a nested team

*14 December 2026. A research probe. This note does not edit `CORE.md`, `README.md`, the ledger, or any status outside this directory.*

**Question.** Take a nested team: a finite tree of levels. Suppose the only coupling across blocks is one joint ruin cap, the chance of ruin at most \(\epsilon\) for the whole. Is the cap's supporting price \(\lambda^*\) the only thing an all-level designer must pass down? That is: if every block minimizes its own cost plus \(\lambda^*\) times its contribution to the ruin event, using only its own local records and the coarsest interface messages, does the composition attain \(V_\epsilon\) of the whole?

**Verdict.** No, not on every such tree. Yes, when the ruin contributions add across blocks on every pure design, there is no other coupling, and the root report \((C,L,U)\) at a supporting price passes the tie-break test below: every resolution of the minimizing face meets the cap. Then \(\lambda^*\) is the only downward signal the cap requires. A singleton local argmin is one way that test passes. It is not the only way. At price \(0\), two minimizers of equal cost with risks \(0\) and \(1/4\) both meet a cap of \(1/2\). The coarsest task messages are still sent; the price does not carry them. The same \(\lambda^*\) is the price at every level. A public lottery is not required for that attainment. Some lottery is required to close a gap with deterministic designs, and under additive ruin a local lottery is enough. Common randomness is necessary if and only if no product distribution attains the optimum. Sameness of the marginals is a different test, and it is not the right one. Each failure below is a finite menu with rational scores, and each names the smallest extra signal that restores the optimum on that menu.

Labels: **PROVED-IN-CLASS** means proved for the finite menus and hypotheses stated here. **NUMERICALLY CHECKED** means the same fractions are asserted in `checks.py`. **KNOWN** means published and credited. **KNOWN-IN-REPO** means already stated in this repository.

## Notation

The design problem is CORE's. A plan \(u\) has expected charge plus staked loss \(J_u\) and probability \(r_u\) of the ruin event. For a feasible cap,
\[
V_\epsilon=\inf_{u:\,r_u\le\epsilon} J_u.
\]
On a finite list of pure designs, a free public lottery \(q\) drawn once before play has \(J(q)=\sum q(a)J(a)\) and \(r(q)=\sum q(a)r(a)\). Write \(V_\epsilon\) for the minimum of \(J(q)\) over lotteries with \(r(q)\le\epsilon\), and \(V_\epsilon^{\mathrm{pure}}\) for the minimum over pure designs alone. Theorem Pε (`CORE.md`, the cap and its price) states, for a feasible finite menu with those lotteries,
\[
V_\epsilon=\max_{\lambda\ge 0}\min_i\bigl\{J_i+\lambda(r_i-\epsilon)\bigr\},
\]
with a finite maximizer \(\lambda^*\). An optimal lottery meets the cap, uses only rows that minimize the priced score, and satisfies \(\lambda^*(r-\epsilon)=0\). A priced row can tie and still be unsafe on its own. One row, or two rows straddling the cap, is enough (paper 4, the two-row proposition).

A nested team is a finite rooted tree. Node \(v\) has a finite menu \(A_v\). A pure design is a tuple \(a=(a_v)\), and the pure menu is the product of the \(A_v\).

**H-add (additive contributions).** There are rational \(J_v(a_v)\) and \(r_v(a_v)\ge 0\) such that, for every pure design,
\[
J(a)=\sum_v J_v(a_v),\qquad r(a)=\sum_v r_v(a_v).
\]
No other constraint couples the coordinates. This is the split theorem's product structure (CORE, "PROVED-IN-CLASS — split"; G1 in `theory/open-items-2026-12-05/NOTE.md`) with the cap's probability included in the sum. A compiled local policy may be one element of \(A_v\). G2's coarsest messages, when they are in the menus, are local maps from a block's own record to a row class. A constant \(\lambda^*\) is not a row class.

**H-one.** The only constraint that couples blocks is the single ex ante cap \(r\le\epsilon\). Safety on every branch of a lottery is a different problem (CORE, the finite-design paragraph).

## Theorem AL

**Theorem AL. PROVED-IN-CLASS.** Assume H-add and H-one, a nonempty feasible cap, and free lotteries (public, or independent and local). Then
\[
V_\epsilon=\max_{\lambda\ge 0}\Biggl(\sum_v\min_{a_v}\bigl(J_v(a_v)+\lambda r_v(a_v)\bigr)-\lambda\epsilon\Biggr),
\]
and some finite \(\lambda^*\) attains the maximum. Here \(V_\epsilon\) is the value of those free ex ante lotteries. Drop the lotteries and the same maximum need not be the pure value: on the repaired CE1 menu the maximum is 2 and the pure value is 3. The lotteries that attain \(V_\epsilon\) are exactly those supported on the product of the local argmins of \(J_v+\lambda^* r_v\), with total risk at most \(\epsilon\) and \(\lambda^*(r-\epsilon)=0\).

- If every local argmin is a single action, that pure design attains \(V_\epsilon\). The only downward signal the cap requires is \(\lambda^*\). A singleton face is sufficient for that conclusion. It is not necessary.
- If some local argmin has two or more actions, \(\lambda^*\) does not name which. A selection attains \(V_\epsilon\) exactly when it meets the cap and \(\lambda^*(r-\epsilon)=0\). Tied actions that share one pair \((J,r)\) may be chosen either way. When \(\lambda^*>0\) and the face contains a row safer than \(\epsilon\), the least-risk selection is strictly above \(V_\epsilon\), and the missing signal is a weight on the minimizing actions. Under H-add the weights may be drawn independently. A shared bit also realizes Pε's two-row lottery, and the value does not require it.
- **Tie-break test. PROVED-IN-CLASS.** Each block reports \(C_v=\min(J_v+\lambda r_v)\) and the least and greatest risks \(L_v,U_v\) on that minimizing face. The three numbers add over blocks. Write \((C,L,U)\) for the sums. Then \(C\) is the joint priced minimum, the risks of joint minimizers are exactly the interval \([L,U]\), and \(V_\epsilon=C-\lambda^*\epsilon\). Every selection of minimizers attains \(V_\epsilon\) if and only if \(U\le\epsilon\) when \(\lambda^*=0\), or \(L=U=\epsilon\) when \(\lambda^*>0\). If the test fails and \(L\le\epsilon\) (and \(L\le\epsilon\le U\) when \(\lambda^*>0\)), a cap-feasible selection still exists. The designer builds it by randomizing in at most one block, between that block's lowest-risk and highest-risk minimizing actions. That construction uses additive charge and additive ruin, so the joint risk is a sum and one coordinate can be moved until the total hits the cap. CE2a drops additivity: the public coin costs 1 at risk \(1/2\), and every randomization of a single block that meets the cap has charge squared at least 2. The proof is in `PROOFS.md`.

**Proof.** For fixed \(\lambda\ge 0\),
\[
J(a)+\lambda r(a)=\sum_v\bigl(J_v(a_v)+\lambda r_v(a_v)\bigr)
\]
on a product of finite menus. The minimum of a sum of functions of disjoint coordinates is the sum of the minima, and a joint minimizer is a tuple of local minimizers. Theorem Pε rewrites \(V_\epsilon\) as the maximum over \(\lambda\) of the joint priced minimum minus \(\lambda\epsilon\). Substitute the separated minimum.

For any joint lottery, \(J\) and \(r\) are sums of expectations under the block marginals. The product of those marginals has the same pair \((J,r)\). Public correlation therefore does not improve the value under H-add, and an optimal joint lottery may be replaced by independent draws on the local argmin faces.

Pε's set of optimal lotteries is nonempty. If the priced argmin is one pure design \(a^*\), the only lottery supported there is the point mass at \(a^*\), so that design meets the cap and the complementary-slackness identity. Nothing further is passed down. The same conclusion holds, with no extra signal, whenever every joint minimizer already satisfies the tie-break test, singleton or not. At \(\lambda^*=0\) the designer may use any minimizer whose risk is at most \(\epsilon\), and if \(U\le\epsilon\) every one of them works. At \(\lambda^*>0\) complementary slackness forces risk exactly \(\epsilon\), so every minimizer works only when \(L=U=\epsilon\).

If an optimal lottery uses two distinct pure designs, both minimize the priced score, so they differ in some block and that block's argmin is not a singleton. The product of the faces then contains unsafe rows whenever any minimizing row has risk above \(\epsilon\) (Pε's tie). Separately, suppose \(\lambda^*>0\) and some minimizing design has risk \(r_{\min}<\epsilon\). Every minimizing design has the same priced score \(c=J+\lambda^* r\), so \(J=c-\lambda^* r\). The least-risk minimizer has the largest \(J\) on the face. An optimal mix sits at risk \(\epsilon\) and cost \(c-\lambda^*\epsilon\), which is strictly smaller. Least-risk tie-breaking misses \(V_\epsilon\). The weights that put the mix on the cap are the extra signal. ∎

**Lemma (when a contribution exists). PROVED-IN-CLASS.** On a product of finite menus, a function \(r\) is a sum of functions of single blocks if and only if every mixed difference across two blocks is identically zero. If \(r=\sum_v r_v\), each mixed difference cancels. Conversely, fix a base point and charge to each block, except a last one, the increment from the base in that block alone. A zero mixed difference makes the increment independent of the other coordinates. The last block takes the remainder. The same cancellation is the grid diagnostic in `theory/final-form-2026-12-07/ITEM_04_terms_cap.md`, stated there for an integer grid; the product argument above is the same telescoping on a finite product.

Theorem AL uses contributions that sum on every pure design, each a function of that block's own action (and of an interface message already in hand), not only at the optimum. A union event has mixed difference \(-1\) on the failure indicators (CE2a), so no such contributions exist. Pricing each block's own failure probability is then a different account. On that menu no local linear price attains \(V_\epsilon\). This is not a claim that every non-additive score fails on every menu.

**Public lotteries.** \(V_\epsilon^{\mathrm{pure}}\) may be strictly larger than \(V_\epsilon\). Everett's sufficiency theorem hits a cap only at a risk level some priced minimizer actually lands on. An unsupported pure row is a duality gap: the pure dual, which is the same maximin as Pε's dual, equals the lottery value and lies strictly below the pure value (CE1; the three-point menu in ITEM_04 is the one-block form, recomputed below). Closing that gap means allowing a lottery. Under H-add the lottery can be drawn inside the blocks that are tied. Common randomness is necessary if and only if no product distribution attains \(V_\epsilon\) (proved in `PROOFS.md`, for one linear cap on a finite product menu). One shared coin, with the weight of a two-row optimum, is then enough, because the designer installs the two pure profiles and lets the coin select. Failure of H-add does not by itself force that coin: the same marginals can carry two joint risks while a pure product remains optimal (CE2c). Under H-add the product of the marginals preserves \((J,r)\), so the coin is unnecessary. It is necessary on CE2a and CE2b, where every product misses the public value. Paper 4 already notes that private coins fill a subset of the shared-draw hull, and that once the score is not linear in a shared draw a linear ruin price need not equal the optimum.

**What the price does not replace.** G2's message on an edge is the row class of the task: two descendant assignments share a message if and only if every exterior completion gives the same answer. The class is a function of the input. \(\lambda^*\) is one rational, constant on inputs. Sending the class is part of "the coarsest interface messages" in the question. Dropping those messages is CE4, and it is outside H-add whenever the error probability is not a sum of local terms.

The split theorem does not already contain Theorem AL. G1 requires that no constraint couple the blocks, and it says a cap on any member failing is not a sum of local expectations. G3's approximate kernels need cap slack. Theorem AL is the exact additive case, with the one cap moved into the score by \(\lambda^*\). It does not cancel G3's slack when the kernels only approximately factor.

## Counterexamples

Every menu below is a two- or three-level tree: a root that adds, and blocks with the listed actions. **NUMERICALLY CHECKED** throughout `checks.py`.

### CE1. Deterministic gap. PROVED-IN-CLASS

Block A has S \(=(J,r)=(4,0)\), M \(=(3,1/2)\), C \(=(0,1)\). Block B has hold \(=(0,0)\) and spike \(=(1,0)\). Scores add. Cap \(\epsilon=1/2\).

Every pure profile has risk in \(\{0,1/2,1\}\). The old spike \((0,1/2)\) made C+spike risk \(3/2\), which is not a probability; that menu is withdrawn. With the repaired spike, S+hold costs 4, S+spike costs 5, M+hold costs 3, and M+spike costs 4. Anything with C has risk 1. So \(V_\epsilon^{\mathrm{pure}}=3\). Spike scores 1 against hold's 0 at every price, so the designer never uses it. The gap lives in block A.

The mixture of S+hold and C+hold with weight \(1/2\) costs 2 at risk \(1/2\). Pε's dual equals 2. The gap is 1.

M never minimizes \(J_A+\lambda r_A\). It beats S only for \(\lambda\le 2\), and it beats C only for \(\lambda\ge 6\). At \(\lambda=4\), A ties S and C at score 4, and M scores 5. B plays hold.

A local coin of weight \(1/2\) on \(\{S,C\}\), with B holding, attains the lottery value 2. Least-risk tie-breaking plays S and costs 4.

**Restoring signal, lottery value.** The weight \(1/2\) on A's two tied actions. A shared bit is not required: B's action does not vary.

**Restoring signal, pure value 3.** No price selects M. The extra signal is the name of that action.

**Calibration, KNOWN-IN-REPO, recomputed.** ITEM_04's rows \((J,r)=(2,0),\ (3/2,1/2),\ (0,1)\) at cap \(1/2\): pure value \(3/2\), lottery value 1, supporting price 2. The middle row is the unsupported pure optimum. The two endpoints score 2 at that price; the middle scores \(5/2\).

### CE1b. Additive tie. PROVED-IN-CLASS

Two blocks, each with safe \(=(1,0)\) and cheap \(=(0,1/2)\). Cap \(1/2\). At \(\lambda^*=2\) every profile has priced score 2, and \(V_\epsilon=1\).

Least-risk plays both safe and costs 2. Both cheap has risk 1 and misses the cap. Each block playing cheap with probability \(1/2\), independently, has expected risk \(1/4+1/4=1/2\) and expected cost \(1/2+1/2=1\).

**Restoring signal.** A local weight \(1/2\) is sufficient: independent coins attain cost 1 at risk \(1/2\). It is not necessary. The pure profile with one block safe and the other cheap has cost 1 and risk \(1/2\), with no coin. A shared fair bit that selects both-safe or both-cheap also costs 1, and it correlates the blocks more than the marginals require.

### CE2a. Union of sure failures. PROVED-IN-CLASS

Safe costs 1 and does not fail. Cheap costs 0 and fails for sure. Ruin is the union. Profiles: both safe \((2,0)\), one cheap \((1,1)\), both cheap \((0,1)\). Cap \(1/2\).

\(V_\epsilon^{\mathrm{pure}}=2\). The public mixture of both-safe and both-cheap at weight \(1/2\) costs 1 at risk \(1/2\). Supporting price \(\lambda^*=2\): both of those profiles score 2, and a one-cheap profile scores 3.

The mixed difference of the union indicator on the failure bits is \(1-1-1+0=-1\). If single-block functions matched the three profiles in which at least one of those bits is off, they would sum to 2 on the profile where both are on, not to 1. No additive contributions exist.

Pricing each block's own failure at 2 makes safe (score 1) strictly better than cheap (score 2). The composition is both safe, cost 2.

Private coins do not close the gap. Let \(u\) and \(v\) be the probabilities of playing safe. The union risk is \(1-uv\), so the cap holds if and only if \(uv\ge 1/2\). The cost is \(u+v\), and
\[
(u+v)^2=(u-v)^2+4uv\ge 4uv\ge 2>1.
\]
Every feasible private lottery costs strictly more than 1. The point \(u=v=3/4\) is feasible (risk \(7/16\)) and costs \(3/2\).

A separable linear price has an argmin that depends only on the sign of \(\pi-1\). Each strict sign pattern installs one of the four pure profiles, and none of those has cost 1 and risk at most \(1/2\). A tie on either block is a private coin, which cannot reach cost 1.

**Restoring signal.** One shared bit with probability \(1/2\): both safe on 0, both cheap on 1. Not a price, and not two private coins.

### CE2b. Independent failures, union cap. PROVED-IN-CLASS

Each unsafe block fails with probability \(1/4\), independently, and a safe block costs 1. Both unsafe: risk \(1-(3/4)^2=7/16\). One unsafe: risk \(1/4\). Cap \(1/3\). Then \(7/16>1/3\ge 1/4\).

The pure optimum is one safe block, cost 1. Giving each block the cap \(1/3\) admits unsafe, since \(1/4\le 1/3\), and both unsafe misses the joint cap. That is G5 item 5, recomputed.

The public mixture puts weight \(16/21\) on both-unsafe and \(5/21\) on both-safe. Risk \((16/21)\cdot(7/16)=1/3\), cost \(2\cdot(5/21)=10/21\). Supporting price \(\lambda^*=32/7\). One safe block scores \(1+(32/7)\cdot(1/4)=15/7>2\), so it is off the priced face.

Pricing the marginal failure probability \(1/4\) at \(32/7\) scores unsafe at \(8/7>1\). Both blocks pick safe, cost 2, strictly above \(10/21\).

A cost of at most \(10/21\) does not force each block's unsafe probability to be at least \(16/21\). It forces the sum of the two unsafe probabilities to be at least \(32/21\). Write \(p\) and \(q\) for those probabilities. Survival factors as
\[
\bigl(1-p/4\bigr)\bigl(1-q/4\bigr)
=\Bigl(1-\frac{p+q}{8}\Bigr)^2-\Bigl(\frac{p-q}{8}\Bigr)^2
\le\Bigl(1-\frac{p+q}{8}\Bigr)^2
\le\Bigl(\frac{17}{21}\Bigr)^2
=\frac{289}{441}
<\frac{294}{441}
=\frac23.
\]
The chance both survive is then strictly below \(2/3\), so the union risk is strictly above \(1/3\). The bound uses the average. A single block at unsafe probability 1 and the other at \(11/21\) has sum \(32/21\) and still misses the cap; the old one-coordinate estimate did not cover that point.

**Restoring signal.** One shared bit with probability \(16/21\) of both-unsafe, and both-safe otherwise. NESTING §13 is the same obstruction with different fractions: marginal hit probabilities can agree at \(1/2\) while the joint risk is \(1/2\) or \(3/4\), and a cap of \(5/8\) accepts only one of those joints.

### CE2c. Same marginals, a product still optimal. PROVED-IN-CLASS

Safe costs 1 and does not fail. Cheap costs 0. Cheap A fails with probability \(1/2\). Cheap B fails surely. Ruin is the union. Cap \(1/2\).

The pure profile CS, A cheap and B safe, costs 1 at risk \(1/2\). It is a product distribution, and it attains \(V_\epsilon\). The public mixture of both-safe and both-cheap at weight \(1/2\) also costs 1 at risk \(1/2\). The crossed mixture, SC and CS at weight \(1/2\), has the same marginals (each block safe with probability \(1/2\)) and risk \((1+1/2)/2=3/4\). So \((J,r)\) is not fixed by the marginals, and a shared bit is still not required.

Raise A's safe cost from 1 to 2. CS remains optimal at cost 1 and risk \(1/2\). Price each block's own failure at 3. A scores \(3/2\) on cheap and 2 on safe, so A picks cheap. B scores 1 on safe and 3 on cheap, so B picks safe. The composition is CS. A local linear price attains \(V_\epsilon\) on this union menu. CE2a is the menu on which no such price works. It is not every non-additive menu.

### CE3. A constraint that is not the cap. PROVED-IN-CLASS

Skip costs 0, has risk \(1/5\), and uses one token. Work costs 1, has risk 0, and uses no token. The token sum is at most 1. Cap \(1/2\).

Both skip: cost 0, risk \(2/5\le 1/2\), two tokens. Feasible for the cap, infeasible for the token. The cap-only optimum is this row, so the cap does not bind (slack \(1/10\)) and its supporting price is \(\lambda^*=0\). At that price both blocks skip.

The optimum under both constraints is exactly one skip: cost 1, risk \(1/5\), one token.

A linear token price \(\mu=1\) scores all three profile types at 1, including both skip. The linear price ties the infeasible row in, as Pε's linear price can.

A violation penalty with coefficient \(M=2>1\) on the joint token excess scores both-skip at 2, one-skip at 1, and both-work at 2. The minimizers are the one-skip profiles. The joint excess \((t_A+t_B-1)_+\) is not a sum of local excesses unless the budget is split.

Quotas \((1,0)\), with the zero-quota block charged \(M=2\) per token it uses: the block with quota 1 skips (score 0 against 1), and the other works (score 1 against 2). Cost 1, one token, risk \(1/5\).

**Restoring signal.** The quota pair: one bit naming which block spends the token. \(\lambda^*=0\) does not carry it. The linear \(\mu^*=1\) does not either, because of the tie. A joint violation penalty restores the face, and the quota is what makes that penalty local.

### CE4. Parity, and the coarsest message. PROVED-IN-CLASS

Two independent fair bits. The parent must output their parity. A leaf may send its bit at fee \(1/8\), or send a constant at fee 0. Ruin is a wrong output. Cap \(0\).

Both sending, and the parent outputting the parity, costs \(1/4\) at risk 0. That is \(V_0\). Silence, and a message from only one leaf, each leave error probability \(1/2\).

At \(\lambda=1/2\), silence and both-send tie at priced cost \(1/4\). For every \(\lambda>1/2\), both-send is the unique minimizer of the joint priced score. At \(\lambda=1\), silence scores \(1/2\) and a single send scores \(5/8\).

From silence, one leaf switching to a send does not change the error and adds the fee. The priced score rises by \(1/8\) at every \(\lambda\ge 0\). Silence is a person-by-person minimum for every price, and it misses the cap. No \(\lambda^*\) breaks it. Both-send is also a person-by-person minimum once \(\lambda>1/4\), and it meets the cap. The price does not choose between them.

G2 on the task \((x_1\oplus x_2,\ x_3\oplus x_4)\), at one unit per edge bit. A matched pairing has two row classes on every edge that the recurrence charges: four leaf edges and two internal edges, total 6. A crossed pairing has four row classes on each internal edge, width 2, total 8. The subset recurrence returns 6 as the minimum over splits. One bit cannot index four crossed rows.

A constant signal, in particular \(\lambda^*\), is a single class. One leaf already has two classes. On a full-support input the root that sees only the constant errs on at least one completion (G2's converse).

**Restoring signal.** The G2 row class on each edge: the leaf's bit, or the subtree parity on a matched cut, and two bits on a crossed cut, plus the policy that those classes are sent. The fee \(1/8\) is the figure used in G5 item 3. The widths 6 and 8 are G2's example, recomputed from the row partition rather than copied as a bare total.

## Level by level

**Proposition (the price recurses). PROVED-IN-CLASS, under H-add and H-one.** Define \(\Phi_v(\lambda)\) to be the minimum of \(J_v+\lambda r_v\), plus \(\Phi_c(\lambda)\) over the children of \(v\). The sum is empty at a leaf. Then \(\Phi_{\mathrm{root}}(\lambda)\) equals the joint minimum of \(J+\lambda r\), by induction: each block's term is charged once, and the minimum separates at every node. Therefore
\[
V_\epsilon=\Phi_{\mathrm{root}}(\lambda^*)-\lambda^*\epsilon.
\]
The parent uses the child's minimized priced cost at the interface, which is CORE's nesting sentence and CT34's fold, applied to the priced score. The continuation passed down is the same \(\lambda^*\) at every level, not a new price per level.

The scalar \(\Phi_c(\lambda^*)\) is the right upward report for the value at this fixed continuation. That is paper 4's one-shot interface theorem, evaluated at one continuation rather than at every continuation. The upper set is what the child would have to pass up if the continuation were not yet fixed.

The design folds with no extra downward signal exactly when the root report \((C,L,U)\) passes the tie-break test: \(U\le\epsilon\) at \(\lambda^*=0\), or \(L=U=\epsilon\) at \(\lambda^*>0\). A singleton argmin is the special case \(L=U\) with one action. The zero-price pair of risks \(0\) and \(1/4\) under cap \(1/2\) passes with two actions. Otherwise the child returns the minimizing face, and the parent sends a selection that meets the cap. When the tied rows differ in risk, that selection is a weight, and least risk is strictly above \(V_\epsilon\) exactly when \(\lambda^*>0\) and \(L<\epsilon\). The weight can sit in one block. If the child's score depends on a message \(m\) the parent chooses, the fold is the function \(\Phi_c(m,\lambda)\), not one number. G4 already says a scalar child value suffices only when the input is supplied before the child chooses and no unrepresented output or constraint remains. A G2 class is an output.

**Positive numbers. PROVED-IN-CLASS, NUMERICALLY CHECKED.** Grandchild actions \((J,r)=(0,1),\ (1,1/2),\ (3,0)\). The middle node adds charge \(1/4\) and no risk. A sibling of the middle node adds charge \(1/5\) and no risk. Cap \(1/2\). At \(\lambda^*=3\) the grandchild has a unique minimizer, the action of cost 1 and risk \(1/2\).
\[
\Phi_G=\frac52,\qquad \Phi_M=\frac{11}{4},\qquad \Phi_B=\frac15,\qquad \Phi_R=\frac{59}{20},
\]
and \(\Phi_R-3\cdot(1/2)=29/20\), the composed cost, at risk \(1/2\).

The dual maximizers on this menu fill the interval \([2,4]\). At the endpoint \(\lambda=4\) the grandchild ties cost-1 with cost-3. Least risk picks cost 3. The composed cost is \(69/20\), and the excess over \(29/20\) is 2, equal to \(4\cdot(1/2-0)\). Passing an endpoint supporting price and breaking ties toward safety misses \(V_\epsilon\). Passing \(\lambda^*=3\) does not.

**Additive tie, one level down. PROVED-IN-CLASS.** One block, safe \(=(1,0)\) and cheap \(=(0,1)\), cap \(1/2\), \(\lambda^*=1\). The folded value is \(1-1/2=1/2\). Least risk plays safe and costs 1. The weight \(1/2\) sent down to that block restores cost \(1/2\) at risk \(1/2\). The scalar that came up is not that weight.

**Union, two children. PROVED-IN-CLASS.** At \(\lambda^*=2\) each child, pricing its own failure, returns \(\Phi=1\) and plays safe. The parent who adds the scalars and installs those actions pays 2. The joint lottery value is 1 (CE2a). The shared bit is drawn at the parent and passed down. Summing marginal priced costs does not install it.

**Parity.** A child can return the fee \(1/8\) and the parent still lacks the bit. The row class has to come up the edge. Paper 4 says the upper set is not a message in a tree, and points to the hierarchy paragraph for the distinctions the message must keep.

## Credit

**KNOWN.**

- Everett, H., 1963, "Generalized Lagrange multiplier method for solving problems of optimum allocation of resources", *Operations Research* 11(3):399–417, doi 10.1287/opre.11.3.399. A minimizer of \(J+\lambda r\) that attains a risk level solves the constrained problem at that level. It does not claim that every cap is attained by some multiplier. The repo's 26 November stepback note already attributes that sufficiency direction to Everett's Theorem 1, and records that the full text was not re-read in that session. This note uses the sufficiency direction and the gap. It does not add a reading of the paper.
- Dantzig, G. B., and Wolfe, P., 1960, "Decomposition principle for linear programs", *Operations Research* 8(1):101–111, doi 10.1287/opre.8.1.101. A master problem sets prices on coupling rows; blocks optimize at those prices. One coupling row is one price. Another row is another price. That is the credit for the separated dual. It is not the two-row geometry. One row, or two rows straddling the cap, on a finite menu with a free shared draw and one feasible ex ante ruin cap, is CORE and paper 4, restated in `papers/main/ERRATA_2026-12-14.md`. Already cited in the repo for partial minimization.
- Arrow, K. J., Hurwicz, L., and Uzawa, H., 1958, *Studies in Linear and Non-linear Programming*, Stanford University Press. The gradient process that moves a price toward feasibility. Theorem AL is a one-shot pass of a price already computed. Finding \(\lambda^*\) on a factorized finite menu is the bisection in `theory/design-solver-2026-12-08/SCALING.md`.
- Geoffrion, A. M., 1970, "Elements of large-scale mathematical programming, part I", *Management Science* 16(11):652–675, doi 10.1287/mnsc.16.11.652, the DOI NESTING cites for partial minimization. The repo's fold (CT34, NESTING proposition N3a) is that operation. The recursion here applies it to \(J+\lambda r\). The discrete duality gap is also Lagrangian relaxation (Geoffrion 1974, doi 10.1007/BFb0120690, already cited in the repo's C12CG note).
- Lindahl, E., 1919. Personalized prices for a shared good. Samuelson, P. A., 1954, doi 10.2307/1925895. The repo's Lindahl share \(-w_i g_i'(F^*)/c\) (SWARM-LINDAHL) is the aligning charge when parties lose differently from one common error. It is a vector of shares. \(\lambda^*\) is one multiplier on a sum of contributions.
- Marschak, J., and Radner, R., 1972, *Economic Theory of Teams*, Yale University Press. Radner, R., 1962, "Team decision problems", *Annals of Mathematical Statistics* 33(3):857–881, doi 10.1214/aoms/1177704455. Person-by-person optimality is necessary for a team optimum. Radner's sufficiency theorem is the concave differentiable case: if the team payoff is concave and differentiable in the joint action, and the expected payoff is bounded above and locally finite at the rule, a stationary person-by-person rule is team-optimal. The quadratic-Gaussian case later in that paper is the one in which the optimal rules are linear. Neither set of hypotheses is this finite cap. CE4 is a finite task whose priced score is not concave, and a person-by-person minimum of that score misses the team minimum at every price.
- Kushilevitz, E., and Nisan, N., 1997, *Communication Complexity*. The deterministic one-way bound behind G2. Already credited there.

**KNOWN-IN-REPO, and what this note uses from each.**

- Theorem Pε and its three-point gap (CORE; ITEM_04). The dual identity and the fact that a tied row can be unsafe.
- The split theorem and G1. Local records attain the central optimum when nothing couples the blocks. A joint "any failure" cap is excluded there. Theorem AL prices an additive cap; it does not extend the split theorem to a non-additive one.
- G2 and the hierarchy paragraph of CORE. Coarsest messages compose. The 6-bit and 8-bit trees.
- G3. Approximate factorization needs cap slack. Not used as a hypothesis of Theorem AL.
- G5 item 5. The non-rectangular union cap, recomputed as CE2b.
- NESTING, including the fold, Theorem N, and §13 on joint risk against marginal reports. The depth section is about how many levels a price floor can support. It is not this question.
- Many parties (CORE). For self-interested blocks, stake shares align only when the shared costs include the ruin term priced at \(\lambda^*\). That share \(s_i=w_i/W\) is a further signal, already stated there. Theorem AL is the team problem: one designer minimizes the sum. Shares are not required for that designer. They are required when each block minimizes a private score. The swarm rule's clause on sharing the priced ruin term is the same distinction.
- Paper 4, "When Separate Agents Share a Judgment", the one-shot interface theorem and the three failures of one number. A child scored by one number is being scored at one continuation. The upper set is what answers every continuation, every cap on a reported coordinate, and a change in sibling correlation. Marginal outage probabilities can agree while a joint cap does not. A product of private coins need not be the shared-draw hull. The case in which the parent acts during play, and the child must export a controlled kernel, is left open in that paper. The three numerical failures in the paper (slopes 2 and 10; joint blackout \(1/2\) against 0 at cap \(1/4\); a non-product menu whose legal minimum is 10) are recomputed in `checks.py`.
- SCALING.md. One ex ante cap and a free common draw, on a small-width factorization of an additive \(J\) and an additive \(r\), is exact by price search. One cap on deterministic builds can leave a gap at width zero. Theorem AL is that factorization read on a tree, with the tie-break test and the message caveat written out.

## What is not already stated

The duality, the separation of a sum, the fold, the row classes, and each failure mode are known in the sense above. Several of the menus are rearrangements of examples already in the repo: the unsupported pure row, the union cap, the marginal-versus-joint risk, and the 6-against-8 tree.

Those sources do not state this yes/no as one claim. On a finite tree, \(\lambda^*\) is the only downward signal the cap requires when the contributions add on every pure design, nothing else couples the blocks, and the tie-break test passes at the supporting price in use. A singleton local argmin is sufficient for that test and not necessary. The coarsest messages are additional, and they are functions of the input. The same \(\lambda^*\) is passed down unchanged. That static price is not the continuation price \(d=\lambda-H(0)\) of the reset problem in `PROOFS.md`. At that example the actions tie at \(d=1\), while \(\lambda=1+H(0)>1\) selects the safe reset. The minimized priced cost folds upward and equals the joint priced minimum. The upward report that supports a later selection is the triple \((C,L,U)\), not the scalar alone. If the test fails, a cap-feasible selection on the face is a second downward signal. The designer can place it in one block, as a weight between that block's extreme minimizing risks. Common randomness is necessary if and only if no product distribution attains the optimum, and one biased shared coin then suffices. It is not required merely because two joints with the same marginals differ in risk (CE2c). The menus name a minimal restoring signal for an unsupported pure action (name the action), an additive tie (a pure split, or local weights; the weights are sufficient and not necessary), a union event on which every product misses (one shared bit, with a stated bias), a second constraint (a quota), and a parity task (the row class).

That is an application of Pε, of separable pricing, and of the fold. It is not a new duality theorem. This note does not survey the literature past the sources named here. "Not stated in CORE, in the nesting note, in the split note, or in paper 4" is a statement about those files.

## Checks

From the repository root:

```sh
python3 -B notes/all_level_judge/checks.py
```

The script uses `fractions.Fraction` only. It checks Pε's dual against the one-row and two-row lottery value on every menu above, the local argmins, the tie-break test, the mixed difference, the private-coin inequalities including the averaged survival bound, the product-optimum counterexample, the token scores, the person-by-person gap, and the row-class widths including the subset recurrence. The pass line is `all_level_judge: 11 checks passed`.
