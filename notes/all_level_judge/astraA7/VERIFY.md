# The Architect: what a judge across all levels must know

**Verdict — GAP (99%).** The notes separately establish a way to implement a priced choice and a time to intervene. Neither implies the other. The connecting quantity is **the difference in continuation values between ruin and survival**. It equals the root multiplier for a terminal choice with no other continuation costs. At a reset it can differ even with perfectly additive local risks. A jump need not change any instruction.

**Reproduction — HOLDS (100%).** `python3 -B checks.py` passed 9 checks; `python3 -B snap_checks.py` passed 10 blocks (midpoint error \(4.167\times10^{-6}\)). `python3 -B code_new_verify.py` passed the repairs and renewal examples below. The supplied tests check neither that every CE1 probability is legal nor that SNAP’s old lottery is optimal.

## 1. What a price implements

**Theorem A — HOLDS (99%).** Fix finite product menus of executable local policies, additive cost and ruin probability on every profile, one feasible ex ante cap, free mixing and a known supporting price \(\lambda\). At each node report the minimum priced score and the minimum and maximum risk among minimizers, adding child reports componentwise. Write the root report as \((C,L,U)\). Then \(V_\epsilon=C-\lambda\epsilon\). **Every** independent local tie resolution works iff
\[
  U\le\epsilon\quad(\lambda=0),\qquad
  L=U=\epsilon\quad(\lambda>0).
\]
Otherwise some selection matters; at most one block need randomize, between two actions.

**Proof — HOLDS (99%).** CORE Pε gives support on minimizers, feasibility and complementary slackness, jointly necessary and sufficient. The priced minimum separates; both risk extremes are attainable. This proves the test and the unchanged price recursion. For positive price, start at all minima of risk and switch blocks to their maxima until reaching or crossing the target; interpolate only the crossing block. At zero use all minima. The same allocation works recursively by subtree. A scalar value alone omits the attainable interval. Vanishing pairwise mixed differences characterize additivity by telescoping; subtract local minima and redistribute the nonnegative global minimum to obtain nonnegative contributions. CORE’s split assumptions concern local dynamics; the product of compiled policies here is an assumption, not a proof of that reduction.

**“Only when every argmin … is a singleton” — FALSE (100%).** At zero price two equal-cost actions with risks \(0,1/4\) both work at cap \(1/2\). Replace with Theorem A’s test. Redundant constraints also need no extra price. In NOTE’s chain the support interval is \([2,4]\); price 3 gives \(29/20\), safe tie-breaking at 4 costs \(69/20\). “Least risk is the wrong default” means strictly suboptimal on a supporting face exactly when \(\lambda>0,\ L<\epsilon\).

**CE1 — GAP (100%); CE1b — HOLDS (100%).** C+spike has risk \(3/2\). Replace spike by \((J,r)=(1,0)\). Pure 3 versus lottery 2 survives; M needs simultaneously \(\lambda\le2,\lambda\ge6\). At 4 mix S/C equally. In CE1b price 2 gives value 1; assigning one cheap and one safe also works deterministically. Weights are sufficient, not necessary.

**CE2a — HOLDS (100%); CE2b proof — GAP (100%).** In CE2a safe probabilities \(u,v\) require \(uv\ge1/2\), so private cost \(u+v\ge\sqrt2\), attained at equality with \(u=v\), versus public 1. In CE2b cost \(\le10/21\) bounds the *average* unsafe probability, not each one. For probabilities \(p,q\), survival is
\[
(1-p/4)(1-q/4)\le(1-(p+q)/8)^2\le(17/21)^2<2/3.
\]
Public value \(10/21\), price \(32/7\), unsafe weight \(16/21\) stand.

**“A shared bit is required when … not fixed by the block marginals” — FALSE (99%).** Replace with: absent other coordination, common randomness is necessary iff **no product distribution is optimal**; a binary draw with specified bias suffices by Pε’s two-row bound, given installed branch policies. Let cheap A fail with probability \(1/2\), cheap B surely, safe cost 1 each, cheap free, union cap \(1/2\). Equal SS/CC mixing is optimal (cost 1, price 2); reversing the pairing preserves marginals but raises risk to \(3/4\). Yet CS alone is optimal. Raise A’s safe cost to 2: price 3 on own failures now selects CS strictly and optimally despite nonadditivity.

**CE3 — HOLDS (100%).** Cap price zero misses the token limit; token price 1 ties all profiles after subtracting the budget. A quota or agreed roles implement cost 1 for a hard limit. An expected token limit would also admit equal mixing of both-skip and both-work.

**CE4 — HOLDS (99%).** Silence survives unilateral deviations at every price but loses jointly above \(1/2\); exact XOR costs \(1/4\). Distinct rows differ on some exterior completion, so full-support exact one-way computation must distinguish them. Matched versus crossed costs 6 versus 8 edge bits. These are upward task messages, not downward cap instructions.

## 2. One result joining choice and timing

**Theorem B — HOLDS in this added model (97%).** Start an observed driftless Brownian gap at zero, variance rate \(\sigma^2>0\), flow \(wx^2,\ w>0\). End at an independent, unannounced exponential deadline of rate \(\rho>0\) or ruin. Minimize expected total spend with one cap on ruin before expiry. At nonaccumulating stopping times a judge calls a finite tree to implement a reset profile: pay \(k=\sum k_v>0\), fail with fresh conditional probability \(p=\sum p_v\in[0,1]\), otherwise restart at zero. Menus are finite products with free local mixing; these are the only interventions and hazards. This is one gap with a nested reset team, not independent clocks. For every positive cap an optimal policy consists of a band and a single common reset price with at most one local coin.

**Interface and band (98%).** Price ruin once at \(\lambda\ge0\); let \(H\) denote minimized priced cost. At intervention the comparison is
\[
\min_a\{k(a)+p(a)\lambda+(1-p(a))H(0)\}
=H(0)+K(d),\quad d=\lambda-H(0),\quad
K(d)=\sum_v\min_{a_v}(k_v+d p_v).
\]
Thus **send \(d\) unchanged across levels**, not necessarily \(\lambda\). It prices conditional failure, not lifetime risk, and can be negative because ruin cancels future spending. If the gap is privately observed the team also needs the reset call. With \(z=\sqrt{2\rho}/\sigma\), reset at \(|x|\ge b\), where
\[
F(b)=\frac w\rho\left[b^2-\frac{2b}{z}\tanh(zb/2)\right]=K(d).
\]

**Verification (97%).** Parameterize by \(d\) with \(K(d)>0\). Inside the band set
\[
H(x)=\frac w\rho\left[x^2+\frac{\sigma^2}{\rho}
-\frac{2b\cosh(zx)}{z\sinh(zb)}\right],
\]
constant at \(H(b)\) outside. Then \(H'(b)=0,\ H(b)-H(0)=F(b)\). \(F\) increases from zero to infinity (differentiate, using \(\tanh u<u\)). Retain parameters with \(\lambda=d+H(0)\ge0\). \(H\) increases on \([0,b]\) since \(\sinh(u)/u\) increases. Hence \(H\) never exceeds intervention cost; \(wx^2+\sigma^2 H''/2-\rho H=0\) inside and is nonnegative outside since \(H''(b-)\le0\). Apply Itô’s formula up to expiry or ruin, charging terminal values 0 or \(\lambda\): waiting and intervention inequalities give priced cost at least \(H\); the band and minimizing actions attain equality. Boundedness and smooth fit remove the tail and boundary terms.

**Cap recovery (97%).** The chance of reaching the boundary before expiry is \(s=\operatorname{sech}(zb)\) (solve \(u''=z^2u,\ u(\pm b)=1\)). With fresh stationary choices of mean risk \(p\),
\[
R=s[p+(1-p)R]=\frac{sp}{1-s(1-p)}.
\]
Use a feasible \(\lambda=0\) solution or choose \(R=\epsilon\) on the priced face. Then \(J=H(0)-\lambda\epsilon\), a lower bound attained. Theorem A’s interpolation applies to **conditional** \(p\), since \(R\) increases in \(p\). As \(d\) rises, \(K,b,H(0)\) are continuous nondecreasing, \(\lambda\) strictly increasing. If any profile is risky, \(K\) vanishes at a negative \(d\) where \(H(0)\to0\), so the range includes zero price. Minimizing slopes \(p\) weakly decrease, ties fill skipped risks, and \(R\to0\): eventually \(p=0\) or \(b\to\infty\). Thus every positive cap is covered. If all profiles risk failure, cap zero prohibits resets and has no finite supporting price: every finite price still gives a finite band.

**Exact separation (99%).** Take \(\rho=1,\sigma^2=2,b=\log 2,w=1/[b(b-2/3)]\). Then \(F=1,s=4/5\). Safe \((k,p)=(1,0)\) and cheap \((1/2,1/2)\) tie at \(d=1\); raw \(\lambda=1+H(0)>1\) selects safe strictly. At cap \(1/2\), choose cheap with probability **\(1/2\) per reset** or **\(3/4\) once for the entire policy** (always-cheap risk \(2/3\)). Reusing \(3/4\) afresh yields risk \(3/5\). Draw timing matters even when the price and band never change.

## 3. What actually jumps

**CL19 — HOLDS (99%).** With only safe resets, \(F(b)\to wb^4/(6\sigma^2)\) as \(\rho\downarrow0\). Independently, the undiscounted average rate is \(k\sigma^2/b^2+wb^2/6\). Minimizing over bands alone leaves a verification gap: at \(b^4=6k\sigma^2/w\), take \(h=w(b^2x^2-x^4/2)/(3\sigma^2)\) inside, \(k\) outside. Then \(h\le k+h(0)\) and \(wx^2+\sigma^2h''/2\ge wb^2/3\), with equality while waiting inside. The same verification divided by elapsed time proves average optimality. Under this policy independent cycles recur, mean wait \(b^2/\sigma^2\), mean square \(b^2/6\); zero has zero occupation time, not zero visits. Finite transients need not spoil average optimality.

**“Closures recur” — HOLDS for the band (99%); finite mean under every average optimum — FALSE (98%).** Allow a private initial delay \(D\) with survival \(1/[(1+t)\log(e+t)]\), independent of the gap. Reset at \(D\), then use the band. The delay has infinite mean, yet expected initial flow through \(T\) is \(w\sigma^2\int_0^T t\,P(D>t)\,dt=o(T)\). The subsequent band costs its optimal rate times remaining duration plus a bounded correction by the \(h\) identity. The expected average stays optimal.

**Level scaling — HOLDS (100%).** For separate uncoupled gaps, slack cap, common \(w,\sigma^2\) and assumed \(k_\ell=k_0g^\ell\), width and mean wait multiply by \(g^{\ell/4},g^{\ell/2}\) relative to level zero. Neither geometric costs nor ordered waits follow from nesting.

**“No close” — FALSE (100%).** Uncontrolled Brownian motion hits zero almost surely but with infinite mean delay: on \([0,a]\) from \(|x|\), upper-exit probability is \(|x|/a\), mean exit time \(|x|(a-|x|)/\sigma^2\).

**Unconditional jumps — FALSE (99%).** A constant gap stays open if \(wx^2/r<k\) under discount, or \(wx^2T<k\) over a fixed duration; equality permits either choice. Smooth total cost is \(\sqrt{w\kappa}x_0^2+\int(\sqrt\kappa\,\dot x+\sqrt w\,x)^2dt\) for finite-cost paths. Optimal exponential decay never reaches zero from nonzero \(x_0\). Proportional reflection requires a specified diffusion and admissible variation controls.

**Two-state comparison — GAP repaired (99%).** Comparing two policies alone misses delayed resets. With expected misaligned time fraction \(m\) and reset rate \(u\) over duration \(T\), state balance gives \((\alpha+\beta)m+u=\alpha+O(1/T)\). Thus \(m+ku\) favors no resets above \(k=1/(\alpha+\beta)\), including \(\beta=0\). Natural return has mean \(1/\beta\) only for \(\beta>0\).

**Fixed points — HOLDS (99%); ratio qualification — GAP (99%).** Bad agreement is strict, ratio 2 among pure equilibria. With mixed equilibria, each playing 1 with probability \(1/3\) costs \(7/3\). CRED’s lower endpoint permits indifference; specify retention on ties or use \(3/2\) inside the stated window. Neither equilibrium selection nor participation follows from team pricing.

**“The feasible plans either realign … or end the horizon” — FALSE (99%).** Constant independent hazard \(1/2\) gives \(3/4\) in two exposed periods, but mixing perpetual exposure and zero exposure equally meets cap \(1/2\). Unchanged hazard need not be zero. Stopping requires a legal action; infeasibility is not collapse. With no replenishment, escape or other repair, persistent drain \(1/2\), reserve 1 and lump 2, exhaustion at time 2 is certain, not a feasible reset.

**SNAP pass-down — GAP (100%).** At old cap \(1/2\), cheap alone costs zero; the proposed half mix violates complementary slackness at price 2. Start at cap \(1/4\), then reduce to zero: keep price 2 and change cheap weight from half to zero. A residual cap requires accounting: prior ruin probability \(q\) followed by conditional risk \(r\) gives \(q+(1-q)r\), not \(q+r\). Enforce the cap at the root.

**“\(\lambda^*\) is unchanged” — FALSE (100%).** Triple the grandchild costs: identical risks, singleton choices at interior prices, disjoint supporting intervals \([2,4]\) and \([6,12]\). Replace with “reuse a protocol whenever it still implements an optimum.” A fresh shared realization may be needed even under an unchanged protocol.

## 4. Publication decision

**Strongest objection (99%).** A multiplier is not a communication lower bound. A known instance can be preprogrammed; an unrestricted scalar can encode a plan. Nor does cost minimization imply that self-interested parts will implement it. Restrict the claim to a cooperative team and distinguish finding the price, installing a policy and executing it.

**Minimum revision: publish A and B with this converse — HOLDS (99%).** For finitely many hidden parent contexts, a fixed receiver record, one deterministic message and installed decoders, let \(D_c\) be acceptable response distributions in context \(c\). Minimum alphabet size equals the smallest set intersecting every \(D_c\): decoder outputs must hit each set, and sending a hitting index suffices. In B’s example, distinct hidden binding caps in \((0,2/3)\) require distinct stationary cheap weights \(2\epsilon(1-s)/[s(1-\epsilon)]\) at identical \(d,b\); \(n\) such caps require \(n\) messages. Preinstalling the selected weight removes repeated traffic. This is a protocol-specific result, not a universal information minimum.

**Credit (97%).** Everett (1963): multiplier sufficiency at attained resource levels; Dantzig–Wolfe (1960): master prices and block optimization; Marschak–Radner (1972): teams and information. Radner (1962) gives concavity-based sufficiency beyond quadratic Gaussian cases. Kushilevitz–Nisan (1997): one-way distinctions. Scarf (1960): \((S,s)\); [Dixit (1991)](https://doi.org/10.2307/2298051): band approximations; [Chalkley (1997)](https://doi.org/10.1016/S0165-1765(97)00222-X): zero-discount solution. Bensoussan–Lions: impulse verification; [Piunovskiy–Zhang](https://arxiv.org/abs/2504.18387): related constrained mixtures for deterministic flows. The proposed contribution is the explicit continuation-price interface, timing comparison and scoped converse together, not priority for the underlying methods.
