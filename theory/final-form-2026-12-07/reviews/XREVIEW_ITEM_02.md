# XREVIEW — ITEM 2 (Design a system from its legal parts)

Status: complete

Result: **PASS WITH FIXES**

The finite design argument, the one-cap vertex rule, the robust LP, the bit and currency bounds, and the worked optimum \(J=31/64\) check out. Most of the general theory is already in the repo and is labelled as such. One boundary sentence is false as stated: cap comparison for a fixed finite horizon with a simulable kernel is decidable, so undecidability does not “already” appear at a finite deadline. The parked-file pinpoint is not in the reviewed tree.

Independent exact check: `xreview_code/check_item2.py` (fractions plus 80-digit decimals). It does not import `TARGET/code`. It enumerates all 5190 sensor/encoder triples and all local decoders, rebuilds the one-cap LP, and recomputes the source-bit floor.

## Ratings

| ID | Lines | Rating |
|---|---|---|
| C1 | 13–25 | CORRECT BUT KNOWN |
| C2 | 27–29 | CORRECT BUT KNOWN |
| C3 | 31–36 | CORRECT BUT KNOWN |
| C4 | 38–43 | CORRECT |
| C5 | 45 | CORRECT BUT KNOWN |
| C6 | 49 | CORRECT BUT KNOWN |
| C7 | 53 | CORRECT |
| C8 | 54 | CORRECT |
| C9 | 55 | CORRECT |
| C10 | 56 | CORRECT |
| C11 | 57 | CORRECT |
| C12 | 58 | CORRECT BUT KNOWN |
| C13 | 60 | CORRECT BUT KNOWN |
| C14 | 62 | OVERCLAIMED |
| C15 | 66–68 | CORRECT BUT KNOWN |
| C16 | 70–72 | CORRECT BUT KNOWN |
| C17 | 74–79 | CORRECT BUT KNOWN |
| C18 | 81 | CORRECT BUT KNOWN |
| C19 | 85–87 | CORRECT |
| C20 | 89–91 | CORRECT |
| C21 | 93–103 | CORRECT |
| C22 | 105 | CORRECT |
| C23 | 107–109 | CORRECT |
| C24 | 111–116 | CORRECT |
| C25 | 120 | CORRECT BUT KNOWN |
| C26 | 121 | CORRECT |
| C27 | 122 | CORRECT BUT KNOWN |
| C28 | 124 | CORRECT |
| C29 | 128–137 | CORRECT |

## Claims

### C1–C2. Theorem D and the finite construction (lines 13–29) — CORRECT BUT KNOWN

Restated: for a finite hardware grammar, finite horizon and alphabets, nonempty local menus, and a nonempty risk-feasible set, a minimum of expected charge plus staked loss is attained. With rational path data the same enumeration returns a minimizer or reports emptiness.

The construction is the repo’s finite frontier: deterministic tables on local information sets, path products, public mixtures equal to the convex hull, private mixtures equal to a product measure (`theory/universal-floor-2026-12-05/STEP_04_causal_network.md:11–13`). Backpointers on a finite risk/cost hull are `theory/open-items-2026-12-05/NOTE.md:80–88`. The ledger and the single-policy mixture rule are `CORE.md:19` and `CORE.md:37–39`.

Generality labels on lines 17–25 match the proof:

- Line 17, **FULLY GENERAL as parameters**, is hedged correctly. Nonlinear path tariffs and a first-hit ruin event are legal path accounts. The cap is still on the probability of \(R\), which is what the rows use.
- Line 19, **RESTRICTS THE CLASS**, is right: a finite latent state does not by itself bound analog prices, code length, or an unbounded horizon.
- Lines 21–25 correctly exclude missing preferences, autonomous agents, an unspecified task order, private-only parties, pathwise budgets, an adversary who sees the lottery draw, distribution-nonlinear tariffs, and exact comparison of arbitrary reals. A shared environmental cue is not a designer coin (`STEP_04_causal_network.md:11`).

The pointer `context/PARKED_H3_H4.md:3–9` is not in the reviewed copy of main. The robust program is proved in C4 without that file. Item 1’s parked witness (familiar cost \(1/2\), regret \(\min(k,1/4)\)) is what `case_checks.py` replays.

### C3. Known and distributed task (lines 31–36) — CORRECT BUT KNOWN

Restated: one task uses one row; a known joint distribution of \((T,\text{world})\) is one policy on the mixture, using \(t\) only after it is observed. Public mixing is LP (1). A minimizing distribution of minimal support is one feasible row, or the unique crossing of one pair that strictly straddles the cap. Rational data give rational weights.

The two-equation perturbation is correct. On a support of size at least 3 the conditions \(\sum\delta=0\) and \(\sum\delta r=0\) have a nonzero solution, both signs stay nonnegative for a small step, and optimality forces the cost change to vanish, so the step can be continued until a weight hits zero. Two positive weights with slack or identical risk reduce by a mass move until a weight vanishes or the cap binds. A binding pair with distinct risks is the strict straddle \(q=(r_{\mathrm{high}}-\epsilon)/(r_{\mathrm{high}}-r_{\mathrm{low}})\). Filtering rows before mixing is a different, pathwise cap. The “not a weighted average of clairvoyant optima” warning is `theory/open-items-2026-12-05/NOTE.md:58–66`, and the one-or-two-point conclusion for a single cap in the plane is already `NOTE.md:88`.

### C4. Robust task (lines 38–43) — CORRECT

Restated: one table per information set, shared across unannounced tasks. LP (2) minimizes an upper bound \(z\) on every conditional cost or regret, with a cap per task. The adversary does not see the lottery draw. Support can exceed two. For \(n\) safe specialists with cost \(0\) on their own task and \(1\) elsewhere, the worst conditional cost is \(1-\min_i q_i\), and only the uniform lottery attains \(1-1/n\).

Conditional on \(t\), an independent draw still has weights \(q\), so the conditional expected cost is the displayed row average, and the same draw implements every row at once. The maximum of finitely many affine functions on a nonempty compact slice attains its minimum. A linear objective on a nonempty bounded polytope has a vertex: a feasible direction in the active affine hull has objective derivative zero by optimality of both signs, and a small move reaches a new active face. Rational elimination of full-rank active subsystems finds those vertices, including degenerate ones via each basis. Bounding \(z\) between the smallest and largest entries \(j_{tu}-b_t\) does not cut off the optimum.

The specialist arithmetic is exact, and uniqueness of the uniform weights is the equality case of \(\max_i(1-q_i)\). No single \(q\) is optimal for every task when \(n>1\). A per-task cap with an average objective is a different LP from the single mixture cap in (1). This separation is not the two-point rule in `NOTE.md:88`. The repo’s design rule is an expectation, not this minimax.

Regret baselines are restricted to finite informed optima, so there is no subtraction of \(+\infty\). That restriction is accurate.

### C5. When a team may not use that LP (line 45) — CORRECT BUT KNOWN

Restated: independent private lotteries replace \(q_u\) by \(\prod_i q_{i,u_i}\). Fresh local coins give one simplex per local rule, reused where the rule is tied. The score is polynomial, the domain is a product of simplices, and a nonempty closed cap slice attains its minimum. Exact comparison is Tarski quantifier elimination over a real closed field, and a minimizer can be taken algebraic. Rational weights are not required. Two sites with no common randomness cannot realize \(P(00)=P(11)=1/2\).

Compactness and continuity give existence. Path probabilities are polynomial in the coin parameters, so expectations are polynomial. The public hull is a different set (`STEP_04_causal_network.md:11–13`). Tarski’s decision method for the first-order theory of the reals is classical (Tarski, RAND R-109, 1951); the section pinpoint “§2” was not re-opened (no local copy). Real algebraic numbers are real closed, so an optimum that exists over \(\mathbb R\) exists over them. Enumeration of algebraic tuples is only a semi-decision when a feasible point exists; emptiness is decided by the quantified sentence they already invoke, not by waiting for a witness.

The correlation counterexample is right: those joints force fair marginals, and independence then gives disagreement \(1/2\).

### C6. Exact attainment test (line 49) — CORRECT BUT KNOWN

Restated: if \(v=\inf S_\epsilon\) is finite, attainment is \(v\in S_\epsilon\), not merely membership in the closure. A nonempty \(S_\epsilon\) comes within every \(\eta>0\) of \(v\). On a metric menu, compact feasible set plus lower semicontinuity gives attainment; a compact near-optimal sublevel is enough.

This is the definition of the infimum, plus the standard compact/l.s.c. fact. The repo already records both: a finite menu gives a witness and an infimum over ever-faster designs need not (`theory/unified-2026-12-05/NOTE.md:13–17`); a nonempty compact menu and a continuous, or at least lower semicontinuous, score attains its minimum (`theory/GENERAL_FORM.md:93–95`). The labels **FULLY GENERAL** for the infimum property and **RESTRICTS THE CLASS** for the compact/l.s.c. guarantee are not overstated. Compactness and rational data are sufficient conditions, not necessary ones.

### C7. Open menu (line 53) — CORRECT

Safe zero-loss modes \(0<x<1\) at charge \(x\) have infimum \(0\) and no minimum. Putting the score \(0\) into the closure does not install the hardware \(x=0\). An algorithm that only inspects finitely many unit-cost parts of an open-ended list cannot certify optimality: an unseen later part could cost \(0\) and would have produced the same answers so far. Both halves are right.

### C8. Closed menu, still no minimum (line 54) — CORRECT

Machines \(n=1,2,\ldots\) at charges \(1/n\), embedded as a closed discrete set, have positive charge under every finitely supported lottery, since some atom has positive mass and every atom costs at least \(1/n>0\). The compact menu \([0,1]\) with charge \(x\) for \(x>0\) and charge \(1\) at \(0\) is closed but the charge is not lower semicontinuous, and the infimum \(0\) is not attained. Closedness of the menu is not lower semicontinuity of the score.

### C9. Infinite horizon (line 55) — CORRECT

Stop-at-\(n\) costs \(2^{-n}\); never stopping costs \(1\); loss and risk are zero. Every policy’s stopping time \(\tau\in\{1,2,\ldots,\infty\}\) has expected charge \(\sum_n P(\tau=n)2^{-n}+P(\tau=\infty)>0\), while stop-at-\(n\) approaches \(0\). Along stop-at-\(n\) converging to never-stop, the limit of the charges is \(0<1\), so the terminal charge is not lower semicontinuous.

The repo’s companion example is exactly `STEP_08_measurable_and_infinite_limits.md:15–16`: every finite deadline has minimum failure \(0\) by choosing \(k\) beyond it, and every policy that picks a finite \(k\), including a lottery over such \(k\), eventually fails with probability \(1\). Values of the truncations and the value of the limit problem do not match. The citation range in C13 includes these lines.

### C10. Non-measurable policy (line 56) — CORRECT

On an uncountable ground set the countable/co-countable \(\sigma\)-algebra, with mass \(0\) on countable sets and \(1\) on co-countable sets, is countably additive: a disjoint countable family contains at most one co-countable member, because two co-countable sets meet. The set \([0,1/2)\) and its complement are both uncountable, so “act 1 iff \(x<1/2\)” is not measurable. If ruin is that act, the risk is undefined, not a bad finite number. Finite power-set histories make every table measurable. Measurability does not give attainment.

### C11. Empty cap (line 57) — CORRECT

A single design ruined by a fair coin has risk \(1/2\) in every mixture. Cap \(1/3\) is empty; cap \(1/2\) is a different problem. For one linear risk and public mixing, mixture risks are convex combinations, so the greatest lower risk is \(\min_u r_u\). Several caps are a joint condition: separate designs that each meet one cap do not certify a common \(q\).

### C12. Frequency dependence (line 58) — CORRECT BUT KNOWN

Payoffs \(2\) against the type you beat, \(1\) against yourself, and \(0\) against the type that beats you give a cycle: A scores \(2>1\) against resident B, B scores \(2>1\) against resident C, and C scores \(2>1\) against resident A. No real scalar can represent three strict invasions in a cycle. That impossibility is `theory/GENERAL_FORM.md:81`. Fixation of a ledger-dominated type is LY-2 at `GENERAL_FORM.md:79`: \(f_B-f_A=2-1.5x\ge 1/2\) on \([0,1]\), recomputed by `case_checks.py`. The item is right that this is a selection inference, not a failure of the static design LP.

### C13. Infinite-horizon repair (line 60) — CORRECT BUT KNOWN

This is `STEP_08_measurable_and_infinite_limits.md:9–14`, including the \(M=\infty\) case and the extra warning that a truncation algorithm still needs an error bound and an implementable continuation. Hypotheses used in the proof (compact extension, continuous monotone prefix accounts) are the ones the repo lists. Every infinite feasible policy is prefix-feasible, so \(V_n\le V_\infty\). If \(M=\sup_n V_n<\infty\), the sets \(\{r_n\le\epsilon,\,J_n\le M\}\) are nested, closed, and nonempty, hence have a common point whose infinite cost is at most \(M\).

The label **RESTRICTS THE CLASS** is accurate: without monotone prefix costs the waiting example of C9 is not covered, and without a common compact extension the repo’s lifetime example is not covered.

### C14. Existence is not effective optimization (line 62) — OVERCLAIMED

The first reduction is correct. Pay \(1\) and be safe, or pay \(0\) and be ruined if and only if \(e\) halts, cap \(0\), loss \(0\). The value is \(1\) if \(e\) halts and \(0\) otherwise. An algorithm accurate to less than \(1/2\) decides the halting problem. The diagonal program (loop if and only if the decider says it halts on its own code) contradicts either answer. Theorem D’s exact finite rational description is a different problem, and this example is not a finite-state discounted MDP.

The next sentence does not hold. “The distinction already matters at a finite deadline” is false for a fixed deadline \(T\) whose kernel can be simulated for \(T\) steps: halting-by-\(T\) is decidable, and so is the cap comparison. The construction actually given (risk \(2^{-n}\) if \(e\) halts at unbounded step \(n\)) has no such \(T\). After \(m\) non-halting steps the risk still lies in \(\{0\}\cup\{2^{-n}:n>m\}\), so the approximation interval has length at most \(2^{-m}\) and still contains both a feasible and an infeasible value. That shows undecidability for a finite menu whose risk is an arbitrary computable real, which is what “exact rationals bypass this equality problem” correctly records. It does not show undecidability at a finite deadline.

### C15–C16. Blind bit floor (lines 66–72) — CORRECT BUT KNOWN

Restated: \(B(P)=\sum_j I_P(V_j;H_j\mid G_j)\) and \(B(P)\ge g(d)\), with \(g(d)=\mathrm{kl}_2(d\|D_0)\) for \(d<D_0\) and \(0\) otherwise.

This is `STEP_04_causal_network.md:3–9`, restated at `CORE.md:49–51`, `README.md:9`, and `theory/universal-floor-2026-12-05/NOTE.md:11–15`. The class restrictions on line 68 match that theorem: finitely many cuts, loss in \([0,1]\), a legal blind replacement, silence and timing included in the transcript. Within that class the bound does not assume a bath, a positive bit price, stationarity, or optimality. **FULLY GENERAL within this class** is fair. **RESTRICTS THE CLASS** on the previous sentence is also fair.

The chain-rule proof is right for a finite alphabet. Replacing each cut by \(P(V_j\mid G_j)\) and keeping the other kernels makes \(\mathrm{KL}_2(P\|Q)=B(P)\). A \(P\)-positive finite path has positive cut factors under that conditional. Appending a Bernoulli(\(\ell\)) coin and applying data processing yields \(B(P)\ge\mathrm{kl}_2(d\|E_Q\ell)\). The partial derivative in the second argument is \((s-d)/[s(1-s)\ln 2]\), which is nonnegative for \(s\ge d\) in \((0,1)\); the endpoints are limits. Blind legality gives \(E_Q\ell\ge D_0\). Enlarging the blind menu can only lower \(D_0\) and weaken \(g\); the item says so. Using the joint distribution of \((T,H)\) for a task distribution, and not averaging untagged entropies of pure profiles, repeats `STEP_04_causal_network.md:13` and the clairvoyant-blind counterexample at `theory/open-items-2026-12-05/NOTE.md:66`.

### C17. Currency curve (lines 74–79) — CORRECT BUT KNOWN

Restated: \(c_u\ge C^*(B_u)\ge C^*(g(d_u))\), and a valid staked bound at loss limit \(D\) is \(\inf_{0\le d\le D}[C^*(g(d))+wd]\), not \(C^*(g(D))+wD\).

This is `STEP_05_derived_price.md:29–35` and `NOTE.md:23–27`. Nested threshold sets make \(C^*\) nondecreasing. Nonnegative omitted charges may be dropped from a lower bound; negative ones need a separate certified floor. The item’s pruning rules are right: a sub-menu whose valid lower bound exceeds a feasible incumbent can be dropped, an over-cap pure row can still be a mix partner, and a bit floor is not a second charge (`STEP_05_derived_price.md:41`). One observed implementation upper-bounds an infimum (`STEP_05_derived_price.md:43`).

**FULLY GENERAL for an actual scored technology** is conditional on the technology set containing every candidate pair \((B,c)\) in the same boundary. That is the hypothesis, not a claim that every physical tariff has been derived. The label is not overstated. Per-task application before the maximum in (2), subtracting a finite regret baseline, preserves the inequality direction.

### C18. Portwise price (line 81) — CORRECT BUT KNOWN

Restated: \(K=\sup I_2(\mu,W_j)/E_\mu c_j\), and for \(0<K<\infty\) the constant \(p=1/K\) is a uniform lower price per bit. The best uniform lower price on the observed positive-bit pairs is \(\inf c/B\).

This is `STEP_05_derived_price.md:3–17`. Conditional information is at most \(K\) times conditional charge when the mode is known from free history and the prior is in the admitted set; summing once per acquisition gives \(B\le K\,EC\). If the maximizing uses are legal, any larger price fails on a ratio near the supremum. Zero is a possible price (a free informative read, or \(K=\infty\)).

The two-currency example is the repo’s example, not a new one. Cumulative charges \(1,3\) dollars and \(1,2\) minutes, fraction wrong \((2-k)/4\) after \(k=0,1,2\) distinct reads. At caps \(1/4\) and \(0\) the minima are \((1\text{ minute},1\text{ dollar})\) and \((2,3)\). One constant per currency is not sharp at both accuracies: the dollar ratios are \(1\) and \(3/2\), the minute ratios are \(1\) and \(1\). `case_checks.py` recomputes both optima. Changing units scales a currency and its stake together; changing the tariff can change the optimizer (`STEP_05_derived_price.md:17`).

### C19. The instance (lines 85–87) — CORRECT

Restated: fair independent bits \(X,Y\); sensors at \(1/8\) and \(1/4\); one of two terminals is asked, uniformly, for \(X\) with probability \(3/4\) or \(Y\) with probability \(1/4\); Hamming loss; \(w=1\); \(\epsilon=1/16\); ruin equals a wrong answer. Private one-bit stores cost \(1/16\) each, the parent store costs \(1/32\), and a fetch costs \(1/4\). Stores are fixed before the bits are read and hold a Boolean function of the purchased reads. A free public draw may pick the whole build.

The charges used in the witness fix the cheap sensor as \(X\): reading only \(X\) plus two local stores costs \(1/8+2/16=1/4\). The hardware restrictions (no timing channel, no task-dependent installation, fetch or answer but not a bypass) are real restrictions of this menu. The label **RESTRICTS THE CLASS** is accurate. A factory that paid for every idle branch would be a different objective; the item says so.

### C20. Enumeration count (lines 89–91) — CORRECT

Boolean functions of \(k\) bits form \(2^{2^k}\) tables. Complementary pairs are \(\{f,1-f\}\), and a free decoder flip makes them equivalent. The constant pair is dominated by absence, because the slot has a positive price and a constant symbol adds no partition. Replacing that one class by absence leaves \(2^{2^k-1}\) representatives: \(1\), \(2\), and \(8\) for \(k=0,1,2\). Three stores and the sensor subsets give
\[
1^3+2\cdot 2^3+8^3=1+16+512=529.
\]
The independent count of complement classes is the same \(529\). Majority guesses minimize cellwise Hamming error; a worse guess cannot cut both charge and error. Keeping, at each total error, only the cheapest charge does not change the one-cap LP, because a dearer equal-error row is useless in a nonnegative mixture. The same is true of a row dominated in both charge and error. Solving (1) by singletons and strict straddles is C3.

### C21–C24. Numbers, witness, floor, second script (lines 93–116) — CORRECT

The displayed policy’s path sum, recomputed with fractions over the lottery bit, \((X,Y)\), site, and query:

- mass \(1\);
- charge \(1/4+(1/2)(1/4+1/32)+(1/2)(1/4)(1/4)=27/64\);
- risk \((1/2)(1/4)(1/2)=1/16\);
- sensor bits \(3/2\);
- \(J=31/64\).

Branch charges: \(1/8+1/4+2/16+1/32+(1/4)(1/4)=19/32\) with risk \(0\), and \(1/4\) with risk \(1/8\). The equal mixture is the cap crossing. Both branches sit on the line \(c+(11/4)d=19/32\). The independent enumeration finds no legal row below that line, so every mixture satisfies it. At \(d\le 1/16\),
\[
c+d\ge 19/32-(7/4)d\ge 19/32-(7/4)(1/16)=31/64.
\]
The implemented policy meets the bound, so it is optimal for this menu. The best cap-feasible pure value is \(19/32\), which is what `design.py` prints (`pure` is the minimum of \(c+e\) over rows with \(e\le 1/16\)). That is not the unconstrained minimum; the infeasible \(X\)-only plan has a smaller raw \(J\). The transcript does not claim otherwise.

Unreduced triples: \(3^3+2\cdot 5^3+17^3=5190\) (absence plus every function of the observed bits, including constants and both complements). The second script’s minimum of \(c+(11/4)d\) is again \(19/32\), so the reduced DP did not drop a better row.

Blind error is \(1/2\): the query names which fair bit is wanted and does not reveal it. Sensor purchases of expected counts \(x,y\in[0,1]\) cost \(x/8+y/4\) and deliver \(x+y\) bits about the pre-read state when the tag is free information, so \(C^*(b)=b/8\) on \([0,1]\), \(1/8+(b-1)/4\) on \((1,2]\), and \(\infty\) beyond \(2\). The optimum’s sensor account is on that curve (expected sensor charge \(1/4=C^*(3/2)\)). Cutting only the sensor ports is valid here: with those ports replaced by their free-information marginals, the answer is independent of the queried fair bit, so the blinded loss is exactly \(1/2\), and the sensor directed information is at least \(g(d)\).

With \(D_0=1/2\), \(g(d)=1-h_2(d)\). At \(d=1/16\),
\[
g=(15/16)\log_2 15-3=0.662709933382\ldots,
\]
which prints as \(0.662709933\). The bit gap \(3/2-g\) prints as \(0.837290067\). The fixed-loss stake \(g/8+1/16\) prints as \(0.145338742\). The program floor \(d+g(d)/8\) on \([0,1/16]\) has derivative \(1-\log_2((1-d)/d)/8\), zero at \((1-d)/d=2^8\), hence at \(d=1/257\), which lies below \(1/16\). The derivative is increasing, so the critical point is the minimum. Its value equals \([1-\log_2(1+2^{-8})]/8=[9-\log_2 257]/8=0.124296931350\ldots\), printing as \(0.124296931\). Then \(31/64\) minus that floor prints as \(0.360078069\). All nine displayed digits are the correctly rounded values. The gap is a gap to a sensor-acquisition lower bound. Storage and fetch are extra nonnegative charges, so a large gap does not mean the enumerated design missed a better legal plan.

### C25. Same curve, different designs (line 120) — CORRECT BUT KNOWN

Hardware A reads the target bit \(X\); hardware B reads the irrelevant bit \(Y\). Against the full pre-read state both deliver one bit at cost \(1\), so both have \(C^*(b)=b\) on \([0,1]\). Stake \(4\), cap \(1\), Hamming loss: A’s optimum is \(1\) (blind costs \(2\)); B’s optimum is \(2\) (reading costs \(3\)). Mixtures stay between those pure totals. The missing input is the joint menu. The same obstruction is `theory/unified-2026-12-05/NOTE.md:19–25` and `STEP_05_derived_price.md:35`. `case_checks.py` returns the pair of minima \((1,2)\).

### C26. What “design any system” can mean (line 121) — CORRECT

A specified finite menu is enumerable; coordinated mixing is (1) or (2); private independence need not be the public hull. C7 and C11 refute unconditional existence. The halting reduction in the first half of C14 separates existence from a value algorithm. Compactness can restore attainment and does not invent missing actions or a decision procedure. This is a fair correction of the input list in Ace’s item 2. It does not use the false finite-deadline sentence.

### C27. Currency-independent converse (line 122) — CORRECT BUT KNOWN

The bit inequality does not depend on the currency. A positive sharp price in every currency is false (`README.md:9`, `theory/universal-floor-2026-12-05/NOTE.md:17–27`, and C18). The worked design lies strictly above \(\inf_d[C^*(g(d))+wd]\). That gap is not, by itself, evidence that the design missed the attainable optimum. C23 supplies the attainable value.

### C28. Replay script (line 124) — CORRECT

Rerun from `TARGET/` matches `code/case_checks.out` with no diff.

- Either singleton leaves parity fair on the two equally likely completions. Majority-of-three error expands to \(3e^2-2e^3\). Joint failure \(1-(3/4)^2=7/16\), and \(1/4<1/3<7/16\).
- Probe fees \(0,1/8,1/4,1/3\): worst cost \(1/2\), worst regret \(\min(\mathrm{fee},1/4)\in\{0,1/8,1/4,1/4\}\), matching Item 1’s parked witness.
- Arithmetic means \(5/8>3/5\) and geometric means \(1/2<3/5\) for \((1,1/4)\) and \((3/5,3/5)\).
- Separated two-stage ruin \(1/5+(3/10)(1/8)+(1/2)(1/3)=97/240\), equal to the minimum over the four branch pairs.
- LY-2 gap \((3-5x/2)-(1-x)=2-3x/2\) equals \(1/2\) at \(x=1\), which is the minimum of \(f_B-f_A\) on \([0,1]\) in `GENERAL_FORM.md:79`.
- Shared OU heat \(H=k(v-x)/x\) with the script’s \(k=k_BT a\) and \(v=sv_{\mathrm{item}}\) has slope \(-k/v\) at the blind error and second derivative \(2kv/x^3\), the shared-frontier form of `theory/INFO_PHYSICS_GENERAL.md:7` and Item 1’s onset \(k_BT a/(sv)\).
- Both currency counterexamples return the claimed optima.

### C29. Lean (lines 128–137) — CORRECT

`TARGET/lean/Design.lean` and `TARGET/lean_work_link/GTAO/FinalForm/Design.lean` are identical. The source has no `sorry`, no `admit`, and no axiom declaration.

Command actually run:

`cd TARGET/lean_work_link && lake env lean GTAO/FinalForm/Design.lean`

Exit 0. Axiom lines match `code/Design.lean.out` exactly: `propext`, `Classical.choice`, `Quot.sound` on all four names.

The four statements are what the item says they are, and nothing more.

- `finite_cap_optimum`: a nonempty risk slice of a finite menu attains a minimum of \(c+w\ell\).
- `restriction_value`: an attained minimum on a larger set is at most the attained minimum on a subset.
- `probe_two_reports`: for \(0\le p\le 1\), separate minimizers of two functions on one finite set minimize \(fee+p j_0+(1-p)j_1\).
- `survival_loss_order`: if alive \(<\) ruined, the two-point expectation is ordered exactly by the ruin probability.

They do not formalize path products, LP vertices, the KL bound, infinite-horizon repairs, or selection. The item says that.

## Commands cited in ITEM.md

| Cited command | Result here |
|---|---|
| `python3 -B code/design.py` from the review workspace root | Fails: no `./code/design.py`. |
| same, from `TARGET/` | Matches `TARGET/code/design.out` exactly. |
| `python3 -B code/check_design_certificate.py` from `TARGET/` | Matches `check_design_certificate.out` exactly. |
| `python3 -B code/case_checks.py` from `TARGET/` | Matches `case_checks.out` exactly. |
| `cd lean_work && lake env lean GTAO/FinalForm/Design.lean` | No `lean_work` directory in this tree. |
| `cd TARGET/lean_work_link && lake env lean GTAO/FinalForm/Design.lean` | Exit 0; stdout matches `Design.lean.out`. |

## Generality labels

No **FULLY GENERAL** label is broader than its sentence. Lines 17, 68, and 74 each stay inside an explicit hypothesis (parameters of a finite build; the finite blind-cut class; a technology set that actually contains the scored pairs). The **RESTRICTS THE CLASS** labels on lines 19–25, 43, 45, 49, 60, 62, 68, 81, and 87 name restrictions the proofs use. Line 62’s restriction to exact finite descriptions is right; the additional claim that the same obstruction already appears at a finite deadline is the overclaim in C14, not a case of an understated hypothesis.

## Required fixes

1. Rewrite the finite-deadline sentence in C14 (line 62). A fixed deadline whose kernel is simulable to that deadline makes the cap comparison decidable. The correct companion statement is the one the following clauses almost give: a finite menu whose risk coefficient is an arbitrary computable real can encode halting, because approximations of length \(2^{-m}\) need not decide equality with zero. Keep the unbounded-horizon \(0/1\) reduction as the existence-versus-computability separation.
2. Drop or relocate `context/PARKED_H3_H4.md:3–9` (line 14). That file is not in the reviewed tree of main at e5eb122. The robust LP does not depend on it.
