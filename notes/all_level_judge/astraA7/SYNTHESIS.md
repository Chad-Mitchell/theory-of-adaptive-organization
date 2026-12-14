# SYNTHESIS — The Architect: what a judge across all levels must know

14 Dec 2026 (EST). Inputs: NOTE.md, checks.py, SNAP.md, snap_checks.py from origin/scratch/all-level-judge-2026-12-14; CORE.md from origin/main. Both of those check scripts passed (9 checks; 10 blocks).
I made one Astra 6.3 call: 13:13:29 to 13:17:15 EST (3 min 46 s), exit 0, output VERIFY.md plus code_new_verify.py, which passes.
I re-derived everything in **my_rederive.py**, which is mine and does not import Astra's code. It passes 90/90 checks. Every check uses exact fractions except block T, which checks the transcendental band functions in floats and is labeled so.

## 1. Verdicts: Astra's, then mine

| Item | Astra | My re-derivation |
|---|---|---|
| Theorem A: price recursion plus implementation test. At the root, report (C,L,U): the minimal priced cost and the min and max risk over minimizers. Every tie resolution works iff U<=eps (lambda=0), or L=U=eps (lambda>0). At most one block randomizes. | HOLDS 99% | **Verified.** The proof is short: each tuple of local minimizers is a joint minimizer, and its risk ranges over [L,U]. Pε gives the rest. |
| NOTE: "the design folds with no extra signal only when every argmin is a singleton" | FALSE 100% | **Verified false.** At lambda=0, two equal-cost rows with risks 0 and 1/4 under cap 1/2 both work. |
| CE1 | GAP 100% | **Verified.** C+spike has additive risk 3/2, which is not a probability. With spike=(1,0) the result stands: pure 3, lottery 2. |
| CE1b | HOLDS 100%; the weights are sufficient, not necessary | **Verified.** One safe block and one cheap block give cost 1 and risk 1/2 with no coin. |
| CE2a | HOLDS 100% | **Verified.** The best private cost is sqrt 2 > 1, against 1 with a public draw. |
| CE2b proof | GAP 100% | **Verified.** A cost bound limits the *average* unsafe probability, not each block's. The repaired AM-GM bound gives (17/21)^2 = 289/441 < 2/3, so the conclusion and 10/21 stand. |
| NOTE: "a shared bit is required when (J,r) is not fixed by the marginals" | FALSE 99% | **Verified false.** Take A cheap failing w.p. 1/2, B cheap failing surely, a union cap of 1/2. Pure CS (cost 1) is optimal, while the pairing changes risk (1/2 vs 3/4). Correct statement: common randomness is necessary iff no product distribution is optimal. Raising A's safe cost to 2 makes the own-failure price 3 select the optimal CS despite the union. |
| CE3 (quota) | HOLDS 100% | **Agree.** Not re-derived beyond NOTE's own checks. |
| CE4 (parity, G2) | HOLDS 99%; these are upward task messages, not cap signals | **Agree.** Not re-derived beyond NOTE's own checks. |
| Theorem B (dynamic unification) | HOLDS in its added model, 97% | **Partly verified**; see §2. |
| CL19 band | HOLDS 99%; minimizing over bands alone left a verification gap, now closed | **Verified exactly** at b=1, k=1/6, w=sigma^2=1. Astra supplied h = w(b^2 x^2 - x^4/2)/(3 sigma^2). Then h(b)-h(0)=k, h<=k+h(0) inside the band, and the generator equals w b^2/3 inside and is >= w b^2/3 outside. That gives the optimal rate 1/3. |
| SNAP: "finite mean wait" under every average-optimal policy | FALSE 98%, via an infinite-mean initial delay | **Agree on the argument; not coded.** The delay has survival 1/((1+t)log(e+t)), so infinite mean. The initial flow is w sigma^2 ∫ t P(D>t) dt = o(T). SNAP's own sentence is conditioned on the band policy, so this narrows its scope rather than refuting it. |
| SNAP table row "No close" when reset is impossible | FALSE 100% | **Verified.** Brownian motion returns to 0 almost surely, but the mean wait is infinite (exit mean x(a-x)/sigma^2; 15 at a=16). The row should read "closes a.s., infinite mean". |
| Two-state comparison | GAP, repaired 99% | **Verified.** The balance (alpha+beta)m + u = alpha makes m + k u linear. No resets is optimal iff k > 1/(alpha+beta), including beta=0. This also covers delayed resets. |
| Nash ratio 2 | GAP 99% | **Verified.** The mixed equilibrium q=1/3 costs 7/3, so 2 is only the ratio among pure equilibria. The CRED example sits on the window's endpoint (indifference); use lambda s c = 3/2. |
| SNAP: "realign or end the horizon" | FALSE 99% | **Verified by argument.** An equal lottery between perpetual exposure and zero exposure meets cap 1/2. |
| SNAP pass-down example | GAP 100% | **Verified.** At cap 1/2, cheap alone costs 0 (lambda*=0), so the half mix is not optimal. Repair: cap 1/4, price 2, weight 1/2. At cap 0 price 2 still supports and the weight becomes 0. A residual cap composes as q+(1-q)r. |
| SNAP: "lambda* unchanged if ruin contributions unchanged and faces singleton" | FALSE 100% | **Verified.** Tripling the grandchild costs moves the support interval from [2,4] to [6,12]. |
| Level scaling g^(l/4), g^(l/2) | HOLDS 100%, under the assumed k_l and common (w, sigma^2) | **Agree.** These are SNAP's own numbers. |
| Strongest objection | 99% | See §4. |
| Converse: minimum message alphabet = smallest set hitting every acceptable-response set | HOLDS 99%, protocol-specific | **Partly verified.** The combinatorics is immediate. The weight formula 2 eps(1-s)/(s(1-eps)) is checked at eps in {1/5, 1/2, 3/5}. |
| Credits | 97% | Piunovskiy–Zhang arXiv 2504.18387 exists ("Primal-dual programs for the constrained optimal impulse control: discounted model"). I did not read it. Astra's claim that Radner 1962 gives concavity-based sufficiency is plausible, but I did not re-check it against the paper. |

## 2. The unifying statement, and how far I verified it

Astra's honest verdict is **GAP (99%)**: the two notes do not imply each other. Its best joint result is Theorem B, which is one Brownian gap reset by a nested team, with an independent exponential deadline (rate rho), one ex ante ruin cap, and finite product reset menus (cost k_v, conditional failure p_v).

**Statement.** The scalar that must cross every level is the *continuation price*
  d = lambda - H(0),
which is not lambda itself. Here H(0) is the minimized priced cost just after a successful reset. The reset comparison is k(a) + p(a) lambda + (1 - p(a)) H(0) = H(0) + K(d), where K(d) = Σ_v min_{a_v}(k_v + d p_v). That separates across blocks and folds up the tree exactly as in the static case, with d in place of lambda.
The judge waits while |x| < b, where F(b) = (w/rho)[b^2 - (2b/z) tanh(zb/2)] = K(d) and z = sqrt(2 rho)/sigma.
With s = sech(zb), the ruin probability is R = s p / (1 - s(1 - p)), where p is the mean conditional failure risk at a reset.
Theorem A's test then applies to the *conditional* risk p. The timing of any coin matters: a per-reset weight and a one-time policy weight that both meet the cap are different signals.

**What I verified.**
- The reset-interface algebra (exact).
- The particular and homogeneous solutions of the HJB equation, the smooth fit H'(b)=0, H''(b-) <= 0 (from u coth u >= 1), and H increasing on [0,b]. This means H never exceeds the intervention cost and the generator inequality holds outside the band. Checked symbolically by hand and numerically in block T.
- The exact example: rho=1, sigma^2=2, e^b=2, so tanh(b/2)=1/3 and s=4/5.
  - Safe (1,0) and cheap (1/2,1/2) tie at d=1, whereas raw lambda = 1 + H(0) > 1 picks safe strictly.
  - Always-cheap has R = 2/3.
  - Cap 1/2 is met by a fresh weight of 1/2 per reset, or by a one-time weight of 3/4. Reusing 3/4 fresh at every reset gives 3/5.

**What I did not verify.**
- The full Itô verification with tail and boundary terms. I accept it as a standard sketch.
- The claim that every positive cap is covered as d varies (continuity and monotonicity of K, b, H(0) and lambda in d). This is plausible but needs a written proof.

So the unification is real but narrow. "What must cross levels" becomes **one continuation-adjusted price, plus Theorem A's selection data, plus the timing of any randomization**. A jump (reset) changes what is passed down only when the protocol in place stops implementing an optimum: new weights, a fresh shared realization, or a price whose support interval has moved.

## 3. Changes the notes need before any paper (all exact, all checked in my_rederive.py)

1. NOTE: replace "only when every argmin is a singleton" with Theorem A's (C,L,U) test.
2. NOTE: repair CE1's spike (risks must be probabilities).
3. NOTE: say CE1b's weights are sufficient, not necessary.
4. NOTE: repair CE2b's proof (average, AM-GM).
5. NOTE: replace the shared-bit criterion with "iff no product distribution is optimal".
6. SNAP: the "No close" row should read "closes a.s., infinite mean".
7. SNAP: replace the two-state policy comparison with the balance argument.
8. SNAP: state the Nash ratio as among pure equilibria (mixed is 7/3), and move CRED inside its window.
9. SNAP: drop "realign or end the horizon" (lotteries break it).
10. SNAP: fix the pass-down example (cap 1/4 to 0).
11. SNAP: drop "lambda* unchanged" and say "reuse a protocol while it still implements an optimum".
12. SNAP: add the CL19 verification function.

## 4. Strongest objection, and the answer

The objection: a multiplier is not a communication lower bound. A known instance can be preprogrammed, and one unrestricted real number can encode a whole plan. Nor does cost minimization make self-interested parts carry a plan out.

The answer is a concession plus a narrowing.
- Restrict to a cooperative team with installed decoders.
- Separate three things: finding the price, installing a policy, and executing it.
- State the information claim only as the protocol-specific converse: the minimum alphabet for hidden parent contexts is the smallest hitting set of the acceptable-response sets.
- Self-interest needs the stake shares already in CORE (many-parties clause) and is out of scope.

## 5. Proposed paper outline

Working title: *The Architect: what a judge across all levels must know*. House voice: lead with the human why, no hype, a limits section.

1. **Why this question.** A judge over nested teams can send only a little down each edge. What is the least it must send, and when must it act at once rather than wait?
2. **Setup.** CORE's V_eps (cheapest complete plan with ruin probability <= eps); Theorem Pε (Known-in-repo); finite product menus on a tree; one ex ante cap; public and private lotteries.
3. **The static interface.**
   - Thm 1 (price recursion + implementation test (C,L,U); one randomizing block suffices). Proved; Numerical examples.
   - Lemma 2 (additivity iff zero mixed differences). Proved / Known-in-repo.
   - Prop 3 (common randomness is needed iff no product distribution is optimal; a biased bit then suffices). Proved, sketch to write out; CE2a, CE2b repaired, plus the CS counterexample. Numerical.
   - Prop 4 (a second constraint needs a quota or role; CE3). Proved; Numerical.
   - Prop 5 (person-by-person minima at every price miss parity; G2 row classes are upward messages; CE4). Proved / Known-in-repo (G2).
   - Remark (repaired CE1: unsupported pure rows and the Everett gap). Known (Everett 1963) + Numerical.
4. **The dynamic interface: a nested team that resets.**
   - Thm 6 (continuation price d = lambda - H(0) crosses levels unchanged; band equation F(b)=K(d); risk recursion R). Proved in model (verification sketch; the coverage-of-every-cap step still to write).
   - Example 7 (e^b=2: d vs raw lambda; per-reset 1/2 vs one-time 3/4 vs reused 3/5). Numerical, exact.
5. **When does a gap close, and by what?**
   - Thm 8 (CL19 band, with the verification function h; recurrence; mean wait b^2/sigma^2; occupation of 0 is zero). Known (Dixit 1991; Chalkley 1997) + Proved verification.
   - Prop 9 (the list where "resolves by jumps" fails: no reset means closing a.s. with infinite mean; discounted threshold sqrt(kr/w); two-state balance threshold 1/(alpha+beta); smooth cost gives exponential decay; Nash fixed points, with ratio 2 among pure and 7/3 mixed; lottery over exposure meets a cap; reserve exhaustion). Proved / Numerical.
   - Prop 10 (level scaling g^(l/4), g^(l/2) under assumed k_l = k0 g^l and common w, sigma^2). Proved under the assumption.
6. **What a jump passes down.**
   - Prop 11 (reuse a protocol while it implements an optimum. Otherwise new weights (cap 1/4 to 0 at the same price 2), a moved support interval ([2,4] to [6,12]), or a fresh shared realization. Residual caps compose q+(1-q)r.) Proved; Numerical.
7. **A scoped converse.** Thm 12 (minimum message alphabet = smallest hitting set; in Example 7, n binding caps need n messages). Proved, protocol-specific.
8. **Limits and the strongest objection.** Cooperative team only. Price ≠ communication bound. No self-interest. Model-specific dynamics (Brownian gap, exponential deadline). No field system.
9. **Credit.**
   - Everett 1963; Dantzig–Wolfe 1960; Arrow–Hurwicz–Uzawa 1958; Geoffrion 1970/1974.
   - Marschak–Radner 1972; Radner 1962; Kushilevitz–Nisan 1997.
   - Dixit 1991; Chalkley 1997; Scarf 1960; Bensoussan–Lions; Harrison; Constantinides–Richard 1978; Caballero–Engel 1999; Piunovskiy–Zhang 2025 (arXiv).
   - CORE / G2 / NESTING / paper 4 (Known-in-repo).

Status words as in the antifragility paper: Proved, Numerical (exact rational check), Known (cited). Before drafting, write out the Thm 6 coverage proof and the Prop 3 sketch. Then give the claim list to a blind referee.
