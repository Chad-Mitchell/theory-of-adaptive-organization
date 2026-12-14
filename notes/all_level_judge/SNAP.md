# When a gap from the best design closes

*14 December 2026. Part 2 of the all-level probe, same branch as `NOTE.md`. This file does not edit `CORE.md`, the ledger, or any status outside this directory.*

**Question.** When must accumulated misalignment between a design and the best design be closed, and how? The hypothesis under test, not assumed, is: misalignment cannot persist indefinitely, and it resolves by discrete jumps (large reorganizations) rather than continuously.

**Anchor.** CORE's regrouping rule, swarm-rule clause 6. A gap \(x\) drifts as observed Brownian motion with variance rate \(\sigma^2\), costs \(w x^2\) per unit time, and is reset to zero at lump cost \(k\). The optimal policy leaves it until \(|x|\) hits
\[
b^*=(6k\sigma^2/w)^{1/4},
\]
then resets. The expected time between resets is \(T^*=b^{*2}/\sigma^2=\sqrt{6k/(w\sigma^2)}\), so lifetimes scale as \(\sqrt{k}\). **KNOWN** after Dixit 1991; re-derived as CL19(a) in `theory/DYNAMICS.md`. The algebra below is rechecked, not a new derivation of the band.

Labels: **PROVED-IN-CLASS** for the finite or closed-form arguments stated here. **NUMERICAL** only for the partial-integral check. **KNOWN** and **KNOWN-IN-REPO** as in `NOTE.md`. **ANALOGY** is a resemblance, not a derivation.

## Verdict

The hypothesis is false as an unconditional claim.

It is true in one class, and only as a statement about hitting times, not about the design staying aligned. If the gap is driftless Brownian motion, a reset to zero is available at finite lump cost, the flow cost is \(w x^2\), the discount rate is zero, and the designer uses the band above, then the time until the next reset has finite expectation. The reset is a jump. Between resets the gap is typically not zero: the long-run mean square is \(b^{*2}/6>0\).

It is false in the other classes below. A gap can have infinite expected time to exact alignment. A small discounted gap is optimally left forever. A mean-reverting gap can return by itself while the design never pays the lump. A smooth convex adjustment cost closes the gap continuously and does not hit zero in finite time. A best-reply equilibrium away from the team minimum is a fixed point. A ruin cap forces a close only when misalignment raises the hazard; the close can be collapse rather than reorganization.

Confidence: high on these models. Each positive identity is the CL19 renewal argument or a one-line comparison, and `snap_checks.py` checks the rational cases.

## The band, restated

**PROVED-IN-CLASS as algebra; KNOWN as the policy (Dixit 1991, CL19).** On \((-b,b)\), the mean exit time \(m\) of driftless Brownian motion with variance rate \(\sigma^2\) solves \((\sigma^2/2)m''=-1\) with \(m(\pm b)=0\), so \(m(x)=(b^2-x^2)/\sigma^2\). The expected accumulated flow cost \(f\) solves \((\sigma^2/2)f''=-w x^2\) with \(f(\pm b)=0\), so \(f(0)=w b^4/(6\sigma^2)\). A lump \(k\) is paid once per exit. The long-run cost rate is
\[
\frac{k\sigma^2}{b^2}+\frac{w b^2}{6}.
\]
The minimizing \(b\) satisfies \(b^4=6k\sigma^2/w\). At that band the two terms are equal, and the rate equals \(2\sqrt{kw\sigma^2/6}\).

**Checked numbers.** \(k=1/6\), \(w=1\), \(\sigma^2=1\). Then \(b^*=1\), \(T^*=1\), cycle loss \(1/6\), excess rate \(1/3\), and \(E[x^2]=b^{*2}/6=1/6\).

So a jump does happen, and the wait has finite mean. What persists is misalignment as a state: after each reset the gap leaves zero immediately, and the set of reset instants has measure zero.

## When the expected time to close is finite

**Proposition (with a lump reset). PROVED-IN-CLASS.** Under the hypotheses of the band, the time to the next reset from a gap \(x\) with \(|x|\le b^*\) has expectation \((b^{*2}-x^2)/\sigma^2<\infty\). From outside the band the reset is immediate. Closures recur. Alignment does not stick.

**Proposition (no reset). PROVED-IN-CLASS.** If the reset action is absent or \(k=\infty\), and the gap is driftless Brownian motion with \(\sigma^2>0\), the expected time to hit \(0\) from \(x\neq 0\) is infinite. For each finite \(a>|x|\),
\[
E_x[\text{time to hit }0\text{ or }a]=\frac{x(a-x)}{\sigma^2},
\]
which grows without a finite limit as \(a\) grows. Each finite interval \((-n,n)\) is left in finite expected time \(n^2/\sigma^2\), so the gap is unbounded. Checked: from \(x=1\), the exit mean at \(a=16\) is \(15\).

**Proposition (small permanent gap). PROVED-IN-CLASS.** Discount the flow at rate \(r>0\). A constant gap \(x\) is worth closing by a lump \(k\) if and only if \(w x^2/r>k\), that is \(|x|>\sqrt{kr/w}\). Below the threshold the present value of leaving it is smaller than \(k\), so the optimum never moves. The time to closure is infinite. A regime of finite length \(T\), with no discount, moves if and only if \(w x^2 T>k\) (CL19(b), **KNOWN-IN-REPO**). That threshold scales as \(k^{1/2}\), not as \(k^{1/4}\).

**Checked.** \(w=1\), \(r=1\), \(k=1\), \(x=1/2\). Present value \(1/4<1\). The same gap over a regime of length \(1\) costs \(1/4<1\). A gap of size \(2\) over that regime costs \(4>1\) and does move.

**Proposition (mean reversion, no design jump). PROVED-IN-CLASS.** Two states, aligned (flow \(0\)) and misaligned (flow \(1\)). Shock rate \(\alpha\) into misalignment, return rate \(\beta\) back, with no payment. The mean time to a natural return is \(1/\beta\) when \(\beta>0\). An instantaneous design reset, paid at every shock, has long-run cost rate \(\alpha k\). Never resetting has cost rate \(\alpha/(\alpha+\beta)\). Never resetting is strictly cheaper when \(k>1/(\alpha+\beta)\). The gap then hits zero in finite expected time because the world returns, not because the design jumps, and it leaves again.

**Checked.** \(\alpha=\beta=1\), \(k=1\). Never-jump rate \(1/2\), instant-jump rate \(1\), natural closure time \(1\).

If \(\beta=0\), there is no return. After the shock the gap stays. With \(\alpha=1\) and \(k=2\), resetting forever would cost \(2\) per unit time and staying costs \(1\), so the optimum stays, and the expected time back to alignment is not finite.

## Jumps versus a continuous close

**Lump only, and using it is optimal. KNOWN (CL19(a)).** The optimum is an impulse to zero at \(\pm b^*\). That is a jump. Scarf's \((S,s)\) policy and impulse control are the same shape in other menus: pay a fixed cost, move by a finite amount, then wait. See the credit section. This note does not re-prove those theorems.

**Smooth convex cost, no lump. PROVED-IN-CLASS; the decay time is KNOWN-IN-REPO as CL19(c).** Cost rate \(w x^2+\kappa \dot x^2\), no lump. The stationary path of the Euler equation that decays is \(\dot x=-x/T\) with \(T=\sqrt{\kappa/w}\). The gap is \(x(0)\,e^{-t/T}\). It is continuous. It is never exactly zero at a finite time. A stack of discrete lifetimes is then false, which CL19(c) already says.

**Checked.** \(\kappa=w=1\), so \(T^2=1\). The path \(e^{-t}\) has integrand \(2e^{-2t}\). The integral from \(0\) to \(T\) equals \(1-e^{-2T}\), and the integral over the whole ray equals \(1\). A Riemann sum on \([0,8]\) matches that partial integral to an error about \(4\times 10^{-6}\) (**NUMERICAL**) and stays strictly below \(1\). Exact alignment has not occurred on that interval.

**Proportional variation cost, no lump.** Holding cost \(w x^2\) and a cost proportional to the distance moved, with no fixed charge, is singular control: the gap is reflected at a barrier. The path is continuous. It is not jumped to zero. **KNOWN** (Harrison; the cash-management band with both a fixed and a proportional piece is Constantinides and Richard 1978). Not re-derived here. The repo already notes the proportional case as singular control in `theory/DYNAMICS.md`.

**Both instruments.** If a lump and a smooth cost are both on offer, which one is used is a comparison of their minimized costs, not a structural necessity. The smooth path above costs \(1\) in total for a unit initial gap at these prices. A lump that costs more than the present value of the remaining flow is not used (the small-gap proposition).

## Where the hypothesis fails: the list

Each row is a case in which at least one half of the hypothesis is false.

| Case | What happens | Restoring reading, if any |
|---|---|---|
| Reset impossible or \(k=\infty\), driftless Brownian gap | Expected time to hit \(0\) is infinite. The gap is unbounded. | No close. |
| Discounted constant gap inside \(\sqrt{kr/w}\) | Optimum never pays \(k\). Time to close is infinite. | The threshold, not a duty to jump. |
| Mean-reverting two-state gap, \(k>1/(\alpha+\beta)\) | Optimum never jumps. The world returns in mean time \(1/\beta\), then leaves. | Not a reorganization. |
| Smooth cost \(\kappa \dot x^2\) | Continuous decay. Exact zero is not hit in finite time. | CL19(c). |
| Best-reply Nash above the team minimum | The profile is a fixed point. No player jumps. | A different game, or a recommendation. |
| CRED hysteresis window | All-leave and all-follow are both equilibria. All-leave persists. | A one-time move into the other equilibrium, not a consequence of best replies inside the window. |
| Ruin hazard zero while misaligned | The cap does not force a close, and ruin is not forced. | Nothing about the gap. |
| Lump larger than the reserve, positive drain | Realignment is unaffordable. The reserve hits zero. | Collapse, not reorganization. |

### Self-interest. PROVED-IN-CLASS

Team costs on \(\{0,1\}^2\): both play \(1\), cost \(1\); both play \(0\), cost \(2\); a mismatch costs \(3\). Both agreement profiles are strict best replies, because a unilateral deviation costs \(3\). Best-reply dynamics started at \((0,0)\) stay there for all time. The team minimum is \(1\). The ratio on this menu is \(2\).

The shared-driver bound in CORE, at most \((N+1)/(2\sqrt N)\) when the read price is common, is a property of the worst equilibrium, not a quantity that shrinks when selection strength grows (CA1b, **KNOWN-IN-REPO**). Checked on perfect squares: \(N=1\) gives \(1\), \(N=4\) gives \(5/4\), \(N=9\) gives \(5/3\). Strong selection on a potential game can put vanishing mass on a bad Nash (NESTING, the noise selects the joint minimum). That is a different statement. A best-reply rest point above the minimum does not move just because \(\beta\) is large.

**CRED. PROVED-IN-CLASS, the window is KNOWN-IN-REPO (CR2).** Identical parts, \(w=s=c=1\), \(\Phi_0=1\), \(\Phi_1=1\), signal rate \(\lambda=1\). Then
\[
w\Phi_0=1\le \lambda sc=1< w(\Phi_0+\Phi_1)=2.
\]
All-leave and all-follow are both equilibria. All-leave is a fixed point of best replies. Nothing inside the window forces a jump to all-follow. A recommending whole can select all-follow; that is a different information structure (governance note, check 7a), not a consequence of unmediated best replies.

### The survival cap. PROVED-IN-CLASS

Misalignment and ruin are different coordinates until a model ties them.

**Positive hazard.** While misaligned, each period ruins independently with probability \(p=1/2\), and while aligned the hazard is \(0\). Cap \(\epsilon=1/2\). Two misaligned periods have ruin probability \(1-(1/2)^2=3/4>1/2\). One period has probability \(1/2\), which meets the cap. A plan that stays misaligned for two periods is infeasible. If the lump is infinite, the only feasible horizons have length at most \(1\): the organization stops. That stop is collapse, not a reorganization.

On an unbounded sequence of periods with \(p>0\), the probability of eventual ruin under permanent misalignment is \(1\). A cap \(\epsilon<1\) then forbids permanent misalignment. The feasible plans either realign while the survival probability is still inside the cap, or end the horizon.

**Zero hazard.** If misalignment does not change the ruin event, every horizon has ruin probability \(0\), which meets every nonnegative cap. Persistent misalignment is feasible. The cap does not force a jump, and it does not force ruin.

**Reserve.** Reserve \(R=1\), lump \(k=2\), drain \(\delta=1/2\) per unit time while the gap is open. The reserve hits zero at time \(R/\delta=2\). The lump exceeds the reserve, so realignment cannot be paid out of it. Ruin is certain. The snap is collapse.

## Levels

**Assumption, stated.** Level \(\ell=0,1,2,\ldots\) has its own driftless Brownian gap, variance rate \(\sigma^2\), stake \(w\), and lump cost
\[
k_\ell=k_0 g^\ell,\qquad g>1.
\]
A level can reset only its own gap (the specialization premise of Model LS in `theory/LAYER_LIFETIME_2026-11-21.md`). Ruin is slack, so the band is the pure cost band. Discount is zero.

**Scaling. PROVED-IN-CLASS under that assumption; the single-level formula is KNOWN.**
\[
b_\ell^*=b_0^*\,g^{\ell/4},\qquad T_\ell^*=T_0^*\,g^{\ell/2}.
\]
The band widens as the fourth root of the lump, and the expected time between jumps grows as the square root. Higher levels jump less often and tolerate a wider gap. Lower levels jump more often across a narrower gap. This is the same ratio as Model LS,
\[
T_i^*/T_j^*=\sqrt{(k_i/k_j)\,(\sigma_j^2/\sigma_i^2)},
\]
specialized to a geometric lump schedule and a common \((w,\sigma^2)\).

**Checked.** \(g=16\), \(k_0=1/6\), \(w=1\), \(\sigma^2=1\). Then \(b_\ell^*=2^\ell\) and \(T_\ell^*=4^\ell\). One level up multiplies the band by \(2\) and the wait by \(4\).

If the variance rates are not common, the time ratio picks up \(\sigma_0/\sigma_\ell\) and the "rare at the top" reading can reverse. The geometric lump schedule is an assumption, not a consequence of the band.

**Smooth costs again.** If level \(\ell\) has convex adjustment cost and no lump, CL19(c) says there is no discrete lifetime at that level. A geometric schedule of lumps does not create jumps where the lump is absent.

### What a jump must pass down

Part 1 (`NOTE.md`, Theorem AL): with additive ruin contributions and one cap, the downward cap signal is \(\lambda^*\), plus weights when the priced face is not a singleton, plus a shared bit when the ruin event is not a sum of block contributions.

A jump changes that packet only when it changes the account the packet prices.

**Price and weights. PROVED-IN-CLASS.** One block, safe \((J,r)=(1,0)\), cheap \((0,1/2)\). Cap \(1/2\): \(\lambda^*=2\) ties the two actions, and weight \(1/2\) has expected cost \(1/2\) and expected risk \(1/4\), inside the cap. Suppose the parent's jump spends the risk budget and the remaining cap is \(0\). The old weight has risk \(1/4>0\), so it is infeasible. At \(\lambda=3\), cheap scores \(3/2>1\), and safe is the unique minimizer, cost \(1\), risk \(0\). The parent must pass a price strictly above \(2\), or the action "safe". Passing the old price and the old weight misses the new cap.

**Shared bit. PROVED-IN-CLASS; the menu is CE2a of `NOTE.md`.** If the reorganization is a public mixture of both-safe \((2,0)\) and both-cheap \((0,1)\) with weight \(1/2\), because ruin is the union, the mixture costs \(1\) at risk \(1/2\). Independent coins at the same marginals do not: the feasible private costs have square at least \(2\). The realized bit has to be passed down. If the jump does not change any block's ruin contribution and every local face stays a singleton, \(\lambda^*\) is unchanged. Children need a new interface message only when their menus depend on the parent's design (top-down structure in the nesting note). A pure cost reset, with ruin slack, passes no new cap signal.

## Credit

**KNOWN.**

- Dixit, A., 1991, "Analytical approximations in models of hysteresis", *Review of Economic Studies* 58:141, doi 10.2307/2298051. Dixit, A., 1991, "A simplified treatment of the theory of optimal regulation of Brownian motion", *Journal of Economic Dynamics and Control* 15:657, doi 10.1016/0165-1889(91)90037-2. The fourth-root band. Chalkley, M., 1997, doi 10.1016/s0165-1765(97)00222-x, on exactness at zero discount. CL19 re-derives the coefficient \(6\) by the renewal argument above and records that the coefficient was not checked against the papers' displayed equations. This file uses that argument and checks its arithmetic. It does not open the papers again.
- Scarf, H., 1960, "The optimality of \((S,s)\) policies in the dynamic inventory problem", in Arrow, Karlin, and Suppes (eds.), *Mathematical Methods in the Social Sciences*, Stanford University Press. Fixed order cost, then a jump up to \(S\) when the state hits \(s\). The band here is the Brownian, two-sided, quadratic-flow cousin, not an inventory theorem.
- Impulse control and singular control. Bensoussan and Lions, impulse control and quasi-variational inequalities. Harrison, instantaneous control of Brownian motion (reflection, no jump to zero). Constantinides, G. M., and Richard, S. F., 1978, "Existence of optimal simple policies for discounted-cost inventory and cash management in continuous time", *Operations Research* 26:620, the two-band cash policy with a fixed cost and a proportional cost. These are the standard homes of "jump when a lump is worth paying" and "reflect when the cost is proportional". DOIs for Scarf, Bensoussan-Lions, and Harrison were not re-resolved in this session. The Constantinides-Richard DOI in common use is 10.1287/opre.26.4.620; it was not re-queried here.
- Caballero and Engel 1999, doi 10.1111/1468-0262.00053, already cited at CL19(d): lumpy units can look smooth in the aggregate. Dixit 1989, doi 10.1086/261619, entry and exit hysteresis. Already in the repo.

**ANALOGY, not a derivation.** Eldredge and Gould, 1972, "Punctuated equilibria: an alternative to phyletic gradualism", in Schopf (ed.), *Models in Paleobiology*. A lump-cost gap spends long intervals inside the band and then jumps. That time series resembles the picture of long stasis and rare change. The resemblance is not a theorem about fossils, organisms, or any recorded history, and this file states none.

**Not used.** Self-organized criticality. One controlled gap with a lump cost has a single band fixed by \((k,w,\sigma^2)\). The jump length is that band. There is no scale-free distribution of jump sizes and no critical point selected without those prices. Aggregation across units is the Caballero-Engel average, which smooths the jumps. Criticality is not the mechanism of CL19.

**KNOWN-IN-REPO.** CL19(a)–(c) and clause 6 of the swarm rule. Model LS spacing. The price-of-anarchy bound and the remark that it does not shrink with selection strength. CRED's window \(w\Phi_0\le\lambda sc<w(\Phi_0+\Phi_1)\). Theorem Pε and Theorem AL in `NOTE.md`, used only for what a jump passes down.

## What is not already stated

The band, the square-root lifetime, the failure of a lifetime stack under smooth costs, the step threshold, the Nash gap, and the CRED window are known in the sense above. The pass-down rules for a fixed cap are part 1.

What those sources do not put in one conditional sentence is the status of this hypothesis. Finite expected time to a jump holds for the undiscounted Brownian gap with a finite lump in use. It fails when the reset is missing, when a discounted gap sits inside the step threshold, and when best replies rest above the team minimum. Continuous resolution is the smooth-cost optimum, and it does not hit zero in finite time. A ruin cap forces realignment or an end to the horizon only when misalignment raises the hazard; if the lump exceeds the reserve, that end is collapse; if the hazard is zero, the cap forces neither. Under \(k_\ell=k_0 g^\ell\) with common \((w,\sigma^2)\), bands scale as \(g^{\ell/4}\) and waits as \(g^{\ell/2}\). A jump passes a new price, new weights, or a shared bit only when it changes the cap account those signals price.

That is a reading of CL19, of best-reply fixed points, and of part 1 onto one question. It is not a new impulse-control theorem.

## Checks

From the repository root:

```sh
python3 -B notes/all_level_judge/snap_checks.py
```

Rational blocks use `fractions.Fraction`. The Riemann sum on the smooth path is the only **NUMERICAL** block. The pass line is `snap_checks: 10 blocks passed`.
