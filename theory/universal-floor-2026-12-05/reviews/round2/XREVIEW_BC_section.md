*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Round 2 referee report (sections B8, B9, B10-vs-repo, C12)

Hostile review of the revised currency/technology material in `./TARGET/STEP.md`. Scope is B8 (lines 29–35), B9 (lines 37–39), C12 (line 65), and B10 (line 41) only where a sentence would contradict the repo. First-round objections: `./TARGET/PRIOR_XREVIEW.md`. This tree is fresh main `c8bc60e`. Independent checks: `xreview_code/b8_b9_c12.py`, `xreview_code/two_step_kl.py`.

Status: finished

## Rating

B8 and B9 hold. For a finite schedule whose loss is the mean of a [0,1] path function, the acquisition charge is at least the technology curve \(C^*\) evaluated at the task's binary-KL bit floor. That number is a projection bound: on the irrelevant-bit menu it equals \$1 at zero error, while the task costs \$3. \(C^*\) is monotone by definition and is convex only when an operational public mixture is legal; without it, the menus \((0,0),(2,2)\) and \((0,0),(1,2),(2,3)\) break midpoint convexity.

C12's Landauer sentence and its FLUX-FLOOR formula match the files they cite. Dollars per acquired bit are not forced to \(kT\ln 2\). The finite-speed sentence does not. It cites `STEP_06_finite_speed_gap.md`, which is not in this tree, and it supplies no proof that every memory on the XOR telegraph, at every finite refresh speed, stays strictly above the full-read floor. The same inequality is already labelled SENSOR-GAP on main; the line written there shows only that zero memory production forces loss \(1/2\).

B10 does not contradict `CORE.md`, Theorem R1, CT24, or `README.md`.

Cited Lean typechecks and uses only `propext`, `Classical.choice`, and `Quot.sound`. It covers the two-bit frontier arithmetic (STEP.md line 15 and the formal-scope paragraph at line 25). It covers none of lines 29–39 or line 65.

## Per-claim table

| ID | Claim (restatement) | Lines | Rating |
| --- | --- | --- | --- |
| B8.1 | \(C^*\) is nondecreasing; it need not be continuous, finite, positive, or attained; the empty infimum is \(+\infty\) | 29 | CORRECT |
| B8.2 | For an implementable policy, \(c\ge C^*(B)\ge C^*(g(d))\), with \(g=\mathrm{kl}_2(\,\cdot\Vert D_0)\) below \(D_0\) and \(0\) otherwise | 29 | CORRECT |
| B8.3 | At a loss cap \(D\), the least acquisition charge is at least \(C^*(g(D))=\inf_{b\ge g(D)}C^*(b)\), and this need not be the task optimum | 29 | CORRECT |
| B8.4 | \(J^*(D,\varepsilon)\ge\inf_{d\le D}\{C^*(g(d))+wd\}\); dropping \(D\) to \([0,1]\) or restricting to attainable \(d\) preserves a lower bound; adding \(wD\) does not; joint constraints are required for a sharp value | 31–35 | CORRECT |
| B8.5 | Irrelevant-bit witness: \(D_0=1/2\), \(g(0)=1\), \(C^*(1)=\$1\), zero error costs \$3 | 35 | CORRECT |
| B8.6 | \(C^*(b)=pb\) is the linear special case; \(pb\le C^*(b)\) is only a support; \(kT\ln 2\) prices an eligible erased bit, not every acquired bit | 35 | CORRECT BUT KNOWN |
| B9.1 | Public time-sharing, branch in the free history, costs as branch expectations, and averaged constraints close the achievable set under convex combination and give the \(\eta\)-inequality for \(C^*\) | 37 | CORRECT |
| B9.2 | A finite menu produces the free-disposal convex lower boundary; a general menu reaches endpoints only when limits are admissible; private mixes, hidden selectors, per-branch chance caps, aggregate tariffs, and switching overhead are outside this argument | 37 | CORRECT |
| B9.3 | Unmixed \((0,0),(2,2)\) has \(C^*(1)=2\); public mixing gives \(C^*(b)=b\). Unmixed \((0,0),(1,2),(2,3)\) breaks the midpoint; mixing gives \(3b/2\) | 39 | CORRECT |
| B9.4 | A free first bit and a fractional second bit give the convex curve \((b-1)_+\); a policy-independent sunk charge translates; an activation fee with a free idle jumps | 39 | CORRECT |
| C12.1 | With the task and the blind class fixed, \(g(d)\) is a fixed bit lower bound; raising \(K\) lowers the accounting price \(1/K\); dollar and attention ledgers are not forced toward a joule value | 65 | CORRECT |
| C12.2 | Unbiased symmetric isothermal reset with no side information costs at least \(kT\ln 2\), approachable quasistatically; a biased or known bit is not one erased bit; devices are not forced to the floor; a time rent needs a turnover; measurement plus erasure is not a second fee on one operation | 65 | CORRECT BUT KNOWN |
| C12.3 | Under the FLUX-FLOOR hypotheses the sharp heat rate at loss cap \(D\) is \(kT\) times \(\min_q\sum_{x\neq x'}\pi_x L_{xx'}\mathrm{KL}(q_x\Vert q_{x'})\) in nats per time | 65 | CORRECT BUT KNOWN |
| C12.4 | On the independent XOR telegraph, every finite refresh speed and every memory, however large, pays strictly more than full read | 65 | UNPROVED |
| C12.5 | Across ledgers the information constraint and the measured technology travel; a compulsory asymptotic dollar-per-bit price does not | 65 | CORRECT |
| B10 | Readings of CORE, R1, CT24, and README agree with those files | 41 | CORRECT |
| L-TB | `TwoBitPrice.lean` frontier theorems and `no_sharp_constant_prices` | 15, 25 | CORRECT |
| L-C | `Certificates.lean` `tariff_converse`, `tariff_witnesses`, `no_constant_exchange`, `aggregate_price` | 25 | CORRECT |

B10's rating means: the paragraph was checked for contradictions with the cited repo lines, and none is present. L-TB and L-C are correct statements of simplex arithmetic. Neither file is a proof of B8, B9, or C12.

## First-round objections

| Objection in `PRIOR_XREVIEW.md` | Disposition |
| --- | --- |
| C2, C3, C5: \(B(P)\) and \(\mathrm{kl}_2(D\Vert D_0)\) were undefined, and "apply Step 04" did not prove the chain (lines 22–25, 44–64, 75–81 of that review) | Answered for a finite schedule with loss in \([0,1]\). Line 23 of the revised step defines \(B(P)=\sum I_P(V;H\mid G)\) and the coin argument. The inequality is proved below. `STEP_04_causal_network.md` is still not on this main; the local chain rule does not need it. |
| Lean did not prove mutual information, fairness of an unread bit, or Step 04; the old docstring was wider than the theorem (lines 33, 141–152) | Answered by retreat. `Certificates.lean:11–12` and `TwoBitPrice.lean:7–8` now say the operational reduction is not formalized. STEP.md:25 says the same. The cited theorems are the arithmetic below. |
| The note does not establish the universal floor of `README.md:5` and `CORE.md:82` | Answered only as a boundary. B8 is a technology-relative projection bound with an explicit slack witness. C12 separates reset heat, the tracking heat rate, and an economic price, and it refuses a compulsory dollar limit. This section does not prove a floor for every adaptive system. |

## B8

**B8.1, line 29.** \(C^*_{\mathcal T}(b)=\inf\{c:(B,c)\in\mathcal T,\ B\ge b\}\), empty infimum \(+\infty\). If \(b'>b\), the feasible set shrinks, so the infimum rises. The function is nondecreasing.

Witnesses, all allowed by the definition:

- Not continuous: idle at \((0,0)\) and an activation fee, so \(C^*(0)=0\) and \(C^*(b)=5+b\) for \(b>0\).
- Not finite: no experiment with \(B\ge 3\) on the four-point menu below, so \(C^*(3)=+\infty\).
- Not positive: a free bit gives \(C^*(1)=0\).
- Not attained: costs \(1+1/n\) for one bit. The infimum is 1 and every admissible cost is larger (`b8_b9_c12.py`, minimum on \(n\le 49\) is \(1.0204082\)).

Rating: CORRECT.

**B8.2, line 29.** Hypotheses that the paragraph invokes by "apply the blind comparison," stated at line 23: finite schedule; mode chosen from the free history; every non-paid kernel, including the world's response to actions, identical under the real distribution \(P\) and the blind distribution \(Q\); each paid kernel replaced by its \(P\)-conditional given that free history; loss equal to the mean of a path function \(\ell\in[0,1]\); \(D_0\) the greatest lower bound on the loss of a comparator class that contains this \(Q\).

Chain rule: identical kernels cancel, and each replaced kernel contributes its conditional mutual information, so \(\mathrm{KL}_2(P\Vert Q)=\sum I_2(V;H\mid G)=B(P)\). One perfect read of a fair bit gives \(\mathrm{KL}_2=1\). Two steps in which the second kernel is already a function of the free history also give \(\mathrm{KL}_2=1\) (`two_step_kl.py`). Feedback does not add a term: the world kernel is the same function under both distributions, so its conditional KL is zero even when the distribution of its input changes.

Append a coin with success probability \(\ell\) under both distributions. The coin kernel cancels. Data processing onto the coin yields \(\mathrm{kl}_2(a\Vert b)\le B\), where \(a=\mathbb E_P\ell\) and \(b=\mathbb E_Q\ell\).

Binary KL in bits, \(0\le a<b<1\), satisfies \(\partial\mathrm{kl}/\partial a<0\) and \(\partial\mathrm{kl}/\partial b>0\). Therefore \(a\le D<D_0\le b\) implies \(\mathrm{kl}(a\Vert b)\ge\mathrm{kl}(D\Vert b)\ge\mathrm{kl}(D\Vert D_0)\). The endpoint \(a=0\) is the limit \(0\log 0=0\): \(\mathrm{kl}_2(0\Vert 1/2)=1\). High-precision checks (`mpmath`, 80 decimals) include \((a,D,D_0,b)=(0,1/4,1/2,1/2)\), \((10^{-12},0.01,0.1,0.9)\), and \((0.05,0.2,0.4,0.45)\). On \([0,D_0]\), \(g\) is nonincreasing, and \(g=0\) for arguments outside \([0,D_0)\). Extending \(\mathrm{kl}\) above \(D_0\) would be the wrong bound: a useless guess can have loss above \(D_0\) at \(B=0\).

Thus \(B\ge g(d)\) at the policy's own mean loss \(d\). The achieved pair lies in \(\mathcal T\) by hypothesis, counting a shared acquisition once in both coordinates, so \(c\ge C^*(B)\). Monotonicity gives \(C^*(B)\ge C^*(g(d))\).

`TARGET/lean/BlindConverse.lean` is not cited by STEP.md. It typechecks (axioms below) and proves a narrower statement: natural log, every atom strictly positive, and \(0<\mathbb E_P\ell\le D_0\le\mathbb E_Q\ell<1\), concluding \(\mathrm{binKL}(\mathbb E_P\ell,\,D_0)\le B\). That is the actual-loss form in nats. It does not contain the cap reduction, the zero-loss endpoint, or \(C^*\). The paper inequality covers those extensions by the monotonicity just checked. The base of the logarithm is the same on both sides of the paper bound.

Rating: CORRECT.

**B8.3, line 29.** Any policy with mean loss \(d\le D<D_0\) has \(g(d)\ge g(D)\), hence charge at least \(C^*(g(D))\). A nondecreasing function attains its infimum on \([g(D),\infty)\) at the left endpoint, so \(C^*(g(D))=\inf_{b\ge g(D)}C^*(b)\). The irrelevant-bit menu shows this threshold cost is not the least cost of the task.

Rating: CORRECT.

**B8.4, lines 31–35.** A policy with loss \(d\le D\) has acquisition charge at least \(C^*(g(d))\) and other charge at least 0, so \(J=c+c_{\mathrm{other}}+wd\ge C^*(g(d))+wd\). The ruin cap \(\varepsilon\) can only remove policies. Dropping it, and dropping joint constraints between bits, loss, and cost, keeps a lower bound and can lose sharpness. The text calls this a projection bound. Restricting the infimum to attainable losses raises it or leaves it, and remains a lower bound. Replacing \([0,D]\) by \([0,1]\) enlarges the set and weakens the bound, which stays valid.

Adding \(wD\) as if the cap were exhausted is false. With free information, \(C^*=0\), \(w=1\), and cap \(D=0.4\), the policy with loss 0 has \(J=0\), while \(C^*(g(D))+wD=0.4\).

Rating: CORRECT.

**B8.5, line 35.** Two independent fair bits. The guess is about the first. Reads: nothing \((B,c,\mathrm{loss})=(0,0,1/2)\); the irrelevant bit \((1,1,1/2)\); the relevant bit \((1,3,0)\); both \((2,4,0)\). Then \(C^*(0)=0\), \(C^*(1)=1\), \(C^*(2)=4\), and \(g(0)=\mathrm{kl}_2(0\Vert 1/2)=1\). Every zero-error policy costs at least 3. So \(C^*(g(0))=1<3\). The bit comparison is tight for the relevant read (\(B=1=g(0)\)) while the technology threshold is not the task cost, because \(C^*(1)\) is realized by buying the irrelevant bit.

`TARGET/code/check_fixpass.py` prints `at zero error, C*(1), true least charge: 1.0 3.0`. The independent script agrees.

Rating: CORRECT. This menu is not in the repo.

**B8.6, line 35.** If \(C^*(b)=pb\) on the interval of bit values the task can ask for, B8.2 is \(c\ge p\,g(d)\). If the line is only a support, \(pb\le C^*(b)\), the same substitution yields a lower bound and not the operational cost. `theory/SHANNON_2026-11-21.md:29–35` assumes a charge per nat (S-A) and records that Sagawa and Ueda bound measurement work and erasure work as one sum. Lines 58–62 state that the operational cost equals the linear support value only when that linear charge is attained. `theory/REPRESENTATION.md:120` refuses a second thermodynamic price stacked on the same operation.

\(k_BT\ln 2\) per erased bit of an unknown unbiased classical bit is Landauer's bound, already the known theorem at `theory/bridge_2026-11-21/FLOOR.md:32`. It is not a derived tariff on mutual information acquired about a task. That distinction is the one the Shannon note and `REPRESENTATION.md:120` already draw.

Rating: CORRECT BUT KNOWN.

## B9

**B9.1, line 37.** Let the public selector sit in the free history. Conditional mutual information given that history is the average of the branch values, because the selector is measurable with respect to the conditioning sigma-algebra. Booking the charge of the selected branch makes the expected charge the same average. A constraint on an expectation is preserved by the average. The set of achievable \((B,c)\) pairs is therefore closed under convex combination.

Given \(\eta>0\) and a finite \(C^*(b_i)\), the definition of infimum supplies a feasible pair with at least \(b_i\) bits and cost at most \(C^*(b_i)+\eta\). The mixture has at least \(\theta b_1+(1-\theta)b_2\) bits and cost at most \(\theta C^*(b_1)+(1-\theta)C^*(b_2)+\eta\). Let \(\eta\downarrow 0\).

Rating: CORRECT. `theory/SHANNON_2026-11-21.md:60–62` already identifies the free-disposal convex hull as the object a linear price support sees. It does not contain this conditional-bit accounting.

**B9.2, line 37.** On a finite menu, convex combination plus the threshold convention \(B\ge b\) (surplus bits still meet a lower threshold; extra spend does not help the infimum) produces \(C^*\) of the convex hull. If the menu is infinite, finite mixtures give the convex hull and not its closure. The points \((1-1/n,\ 1-1/n)\) never meet threshold 1, so \(C^*(1)=+\infty\) until the endpoint is admitted.

A public mixture of "both read" and "neither reads" is not a product of independent private coins: the mixed outcomes would have to have probability 0, which forces each coin to be deterministic. A hidden selector fails numerically. Reveal a fair bit with probability \(1/2\) and emit an independent fair bit otherwise. The public conditional information averages to \(1/2\). The hidden mutual information is \(1-h_2(1/4)=0.188721875541\).

A chance cap demanded on every branch, a tariff on aggregate throughput, and a switching cost each break one hypothesis of B9.1 (the averaged constraint, the averaged cost, or zero overhead). The paragraph excludes them from this proof. It does not claim that every such rule makes \(C^*\) nonconvex.

`STEP_04_causal_network.md:11–15` is not in this tree. The sentences above do not depend on it. `theory/SHANNON_2026-11-21.md:79–81` agrees that a ruin cap need not leave a convex feasible set.

Rating: CORRECT.

**B9.3, line 39.** Unmixed menu \((0,0),(2,2)\): \(C^*(0)=0\), \(C^*(1)=C^*(2)=2\), and \(2>(C^*(0)+C^*(2))/2\). Public mixing traces \(C^*(b)=b\) on \([0,2]\).

Unmixed menu \((0,0),(1,2),(2,3)\): \(C^*(1)=2>1.5\). The lower edge of the convex hull is the chord from \((0,0)\) to \((2,3)\), because \((1,2)\) lies above it. Public mixing gives \(C^*(b)=3b/2\). Checked at \(b=0,1/2,1,3/2,2\).

`check_fixpass.py` prints `at one bit, unmixed/public-mixed: 2 1.0` and `2 1.5`. No mismatch.

Rating: CORRECT. These two menus are not in the repo.

**B9.4, line 39.** \((b-1)_+\) on a grid of step \(0.1\) has nonnegative second differences (minimum \(-4.4\times 10^{-16}\), numerical zero). A sunk charge of 4 added at every point, including idle, shifts that curve and keeps the second differences. An activation fee with free idle, \(C^*(0)=0\) and \(C^*(b)=5+b\) for \(b>0\), has \(C^*(1)=6\) against the midpoint value \(3.5\).

Rating: CORRECT.

## C12

**C12.1, line 65.** Once the task, the deadline, the free information, and the blind class are fixed, \(D_0\) is fixed, so \(g(d)\) is a fixed function of the loss. B8.5 uses one bit of lower bound and three dollars of actual charge, so \(g(d)\) is not the bit count of every implementation. The technology ratio of the opening theorem is \(p=1/K\). Increasing \(K\) decreases \(p\) on a dollar ledger or an attention ledger. Nothing in that ratio identifies the unit with joules.

Rating: CORRECT.

**C12.2, line 65.** Checked against the cited lines:

- `theory/bridge_2026-11-21/FLOOR.md:14–16`: a stock rent is \(kT\) per nat per update, equivalently \(kT\ln 2\) per bit times a turnover \(\nu\). A price per erased bit becomes a rent per time only with that rate.
- `FLOOR.md:32`: erasure costs at least \(kT\ln 2\) per bit, a known theorem under its own hypotheses.
- `FLOOR.md:37`: the repo does not claim that real systems sit on the floor.
- `theory/SHANNON_2026-11-21.md:23` and `:47`, and `theory/REPRESENTATION.md:120`: Sagawa and Ueda bound measurement work and erasure work together. A second fee on the same operation is refused there.
- `theory/REPRESENTATION.md:243`: physical floors enter as constraints on the feasible set, not as extra summands.
- `CORE.md:63–67`: \(J\) has one heat rate plus the stake, under the ruin cap. Line 70 is the single inequality \(\dot Q_M\ge kT\,\dot I_M\).

The unbiased symmetric isothermal reset with no side information is the case in which the erased entropy is one bit, so the known bound is exactly \(kT\ln 2\), approachable in the quasistatic limit. A bit with bias \(0.1\) has entropy \(h_2(0.1)=0.46899559358928122125<1\). A known bit has entropy 0. The Landauer inequality is a floor: a device that always dissipates \(100\,kT\ln 2\) per reset satisfies it and never approaches the bound. No theorem in the cited files forces one erasure for each newly acquired bit.

Rating: CORRECT BUT KNOWN.

**C12.3, line 65.** `theory/flux-floor-2026-12-04/NOTE.md:5` states the least memory-bath heat at expected loss at most \(D\) as \(kT\min_q\sum_{x\neq y}\pi_x L_{xy}\,\mathrm{KL}(q_x\Vert q_y)\), for an exogenous irreducible finite-state world, one bath, local detailed balance, and attainment by unbounded-rate full reads. Lines 12–20 give that scope. `CORE.md:72` states the same program. C12's index order matches. "Admissible" is the loss-capped channel in those lines. The value is an infimum over unbounded full-read rates, which is the hypothesis C12 writes down.

Independent reduction, symmetric telegraph, flip rate \(r\), Hamming loss \(D\), channel \(q_0=(1-D,D)\), \(q_1=(D,1-D)\): the flux sum equals \(r(1-2D)\ln((1-D)/D)\). At \(r=1\), \(D=0.35\), this is \(0.18571176252186702928\), the quantity the sensor note rounds to \(0.185712\). That is the closed form in `CORE.md:74`.

Rating: CORRECT BUT KNOWN.

**C12.4, line 65.** The sentence says that for every \(r>0\), every refresh speed \(\nu\in(0,\infty)\), and every \(0<e,D<1/2\), every memory, of any size, pays strictly more than the full-read heat. The proof citation is `STEP_06_finite_speed_gap.md:3–29`. That file is not in the repository. STEP.md does not contain the argument.

On this main the same XOR model is SENSOR-GAP: `theory/sensor-price-2026-12-05/NOTE.md:8` and `:24`, `CORE.md:82`, `README.md:16`, `measurement/CLAIM_MAP_v2.md:998`. The ledger's stated reason is that zero memory production forces loss \(1/2\). That separates beating chance from zero heat. It does not prove memory heat strictly above \(\Phi_X(D)\) for \(D\in(0,1/2)\), and it does not rule out a sequence of larger memories whose heat approaches the floor. The note's own open list (`NOTE.md:11` and `:44`) says no lower bound strictly above \(\Phi_X\), at any noise speed, is claimed for every memory.

`TARGET/lean/Gap.lean` typechecks. `xor_face` is the scalar inequality \(0<b<1,\ 0<m<1,\ r>0\Rightarrow r m b\log\frac{1+bm}{1-bm}<r m\log\frac{1+m}{1-m}\). It is one face of a posterior calculation. It quantifies over no memory and no refresh speed. STEP.md does not cite it.

One design sits above the floor, which is consistent with the sentence and does not prove it. The symmetric two-state formula in the sensor note at \(r=1\), \(e=0.2\), \(\nu=1\), rates \((\alpha,\beta)=(2,0.5)\) has loss \(0.4\) and heat \(0.5293123924\), against \(\Phi_X(0.4)=0.08109302162\).

The literal universal quantifier is therefore unproved in the reviewed file. The stronger reading in `TARGET/PROOF_NOTE.md:33`, that near-minimizing sequences are excluded, is the claim `NOTE.md:44` says is not shown. Either reading fails this review.

Rating: UNPROVED.

**C12.5, line 65.** C12.1 and C12.2 already separate a fixed bit lower bound and a measured technology price from a joule identity. No further asymptotic dollar price follows.

Rating: CORRECT.

## B10 against the repo

Line 41 was checked only for contradictions.

- `CORE.md:63–67` is \(J=\dot Q_M+w\,\mathbb E[\ell]\) subject to \(P(\mathrm{ruin})\le\varepsilon\). Line 52 is the priced-sum representation under A1–A7. "Actual resource use plus stake-weighted loss under a ruin cap" matches 63–67.
- A nonlinear cost counted once, and not priced again as bits, is the refusal already at `theory/REPRESENTATION.md:120` and `theory/SHANNON_2026-11-21.md:29`.
- Theorem R1 is linear on coordinates that concatenate. A5 (`theory/REPRESENTATION.md:55`) says there is no fixed charge per interval. Lines 110–116 derive the line from that Cauchy equation and say a pricing that does not concatenate in the displayed coordinate is not forced to be linear. An activation fee or a changing marginal rate fails the extra identification. It does not falsify R1.
- CT24 at `measurement/CLAIM_MAP_v2.md:557` and `THEORY.md:474`: when the feasible set does not depend on the prices, shares equal price elasticities. A binding ruin constraint is the stated counterexample, with shares \(0.528/0.472\) and elasticities \(0.584/0.563\), because the reserve that pays \(J\) makes the feasible set price-dependent. B10's phrase "price-dependent ruin constraint" matches `THEORY.md:474`.
- Instance, checked: \(J=\theta B^2+w(1-B)^2\) at \((\theta,w)=(2,3)\) has optimum \(B=0.6\), envelope derivative \(B^2=0.36\) matching a centered difference, and share equal to the \(\theta\)-elasticity, \(0.6\). The marginal cost \(2\theta B\) is not constant in \(B\). Replacing the cost \(\theta B^2\) by \(\theta B\), same stake and same loss \((1-B)^2\), moves the interior optimum from \(3/5\) to \(2/3\). CT24 does not claim that a change of tariff shape leaves the optimum fixed.
- `README.md:18` already says that above the cell a price in the system's own currency is a modelling assumption, not physics. B10's sentence that the README should state a conditional measured conversion agrees with that line.

Rating: CORRECT. No contradicting statement.

## Lean

`TARGET/lean/` and `TARGET/lean_work_link/GTAO/Universal/` match on `TwoBitPrice.lean`, `Certificates.lean`, `BlindConverse.lean`, `Gap.lean`, and `Transport.lean` (`diff -q`, no output).

Typechecked with `lake env lean`, exit 0:

- `xreview_code/TwoBitPrice_axioms.lean` (copy of the cited file)
- `xreview_code/Certificates_axioms.lean` (copy plus `#print axioms`)
- `GTAO/Universal/BlindConverse.lean` (not cited by STEP.md; read because line 23's comparison is the lemma B8 uses)
- `GTAO/Universal/Gap.lean` (not cited; `xor_face` is the nearest formal inequality to C12.4)

Every `#print axioms` result was exactly `[propext, Classical.choice, Quot.sound]`. No `sorry`.

| Theorem | Axioms | STEP.md lines it covers |
| --- | --- | --- |
| `frontier_quarter`, `frontier_quarter_attained`, `frontier_zero` | the three above | Line 15 only: given the loss polynomial, the quarter-loss and zero-loss read-count bounds and the attaining points. The fair-bit reduction is a hypothesis (`TwoBitPrice.lean:7–8`). |
| `no_sharp_constant_prices` | the three above | Line 15: no single curve \(b(D)\) and two constant prices reproduce \((T,C)=(1,1)\) at loss \(1/4\) and \((2,3)\) at loss \(0\). Line 25 names this theorem. |
| `tariff_converse`, `tariff_witnesses`, `no_constant_exchange` | the three above | Line 25: the same simplex arithmetic and the special case \(r=1\) against \(2r=3\). |
| `aggregate_price` | the three above | The finite-sum step after each summand is already bounded. Line 23 uses that arithmetic. It does not define \(K\) and it does not define \(C^*\). |
| `bounded_loss_converse`, `blind_converse_many_cut` | the three above | Not cited. Natural-log, strictly positive, actual-loss form of the line-23 comparison. They do not state \(C^*\), a loss cap, or line 65. |
| `xor_face` | file typechecks; statement inspected | Not cited. Does not cover line 65. |

`TwoBitPrice.lean` emits unused-hypothesis linter warnings on `frontier_quarter`. The proof still closes.

## Commands rerun

- `python3 xreview_code/b8_b9_c12.py`: all checks pass. \(\Phi_X(0.35)=0.185711762521867\) rounds to the sensor note's \(0.185712\).
- `python3 xreview_code/two_step_kl.py`: two-step \(\mathrm{KL}_2=1\).
- `python3 TARGET/code/check_fixpass.py`: exit 0. One-bit unmixed/mixed pairs \(2\) vs \(1.0\) and \(2\) vs \(1.5\); zero-error \(C^*(1)=1.0\), task charge \(3.0\). The continuous-sensor print in that script is outside B8, B9, and C12.
- `python3 TARGET/code/check_limits.py`: exit 0. Its prints are outside this scope. No disagreement with the B8/B9 numbers.

## Spend

No paid calls. This review spent $0. The brief's balance was $90 at 14:46 ET. The reserve was not touched.
