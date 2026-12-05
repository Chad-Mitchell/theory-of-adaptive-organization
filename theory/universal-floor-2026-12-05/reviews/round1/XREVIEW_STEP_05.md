*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 05 derived price

Hostile referee pass on `TARGET/STEP.md`. Independent checks are in `xreview_code/check_frontiers.py`. Lean was re-run as `lake env lean` on the copies in `TARGET/lean_work_link/GTAO/Universal/`. No computational command is stated in the step besides that; there is nothing else to re-run and no numerical mismatch against a step-owned script.

Status: finished

## Rating

The obstruction is real. On one finite task whose every marginal charge is strictly positive, minutes and dollars are not proportional, so no currency-independent bit curve times a constant price can be sharp for both ledgers at every quality. The constructive ratio \(p=1/K\) is the right one-use technology conversion (Verdú’s capacity per unit cost, correctly disclaimed as not a new coding theorem). It is not a universal positive price read off behavior.

The displayed chain \(EC_{\rm reads}\ge p\,B(P)\ge p\,\mathrm{kl}_2(D\|D_0)\) is not proved in this note. \(B(P)\) and the KL comparison are “apply Step 04”. Neither symbol is defined in `STEP.md` or anywhere else on this main. That gap is not closed here.

Lean typechecks. It certifies the two-point mixture arithmetic and a finite-sum lemma. It does not formalize mutual information, fairness of an unread bit, or Step 04.

This note does not establish the universal floor in `README.md:5` and `CORE.md:82`. It does bound `README.md:18`’s currency item: above the cell, a price in the system’s own ledger is a measured technology, not a constant implied by the input/output distribution. Assumption S-A in `theory/SHANNON_2026-11-21.md:29` still *assumes* a charge per nat; this step is the converse direction, and the converse is not a single positive constant.

## Ratings

| ID | Claim (STEP.md) | Rating | Note |
|---|---|---|---|
| C1 | K definition; drop 0/0; \(I>0\) at cost 0 ⇒ \(K=\infty\) (L3–7) | CORRECT | Matches the one-shot capacity-per-cost ratio. Not a theorem of this repo. |
| C2 | \(0<K<\infty\) ⇒ \(p=1/K\) and \(EC\ge p\,B(P)\ge p\,\mathrm{kl}_2(D\|D_0)\) (L7–9) | UNPROVED | \(EC\ge I_{\rm acq}/K\) is proved below. \(B(P)\) and the KL link are Step 04, absent from the repo. |
| C3 | Markov equality, charge domination, count a shared read once, then Step 04 (L11) | UNPROVED | Markov, domination, and single counting are closed below. The last appeal is not. |
| C4 | Slack costs; technology sharpness ≠ task sharpness; restricted menus; \(K=\infty\Rightarrow p=0\); null information; bulk charging; Verdú 1990 (L11) | CORRECT | Each clause holds for the technology ratio. Sharpness is not claimed for the task, and should not be. |
| C5 | Some \(\lambda\ge 0\) gives \(B(P)\le\lambda\cdot EC\); \(\lambda\) and any hours↔dollars rate need not be unique (L13) | UNPROVED / CORRECT | The \(B(P)\) sentence has the Step 04 gap. Non-uniqueness of \(\lambda\) is proved and does not use \(B(P)\). |
| C6 | Greatest uniform \(p\) in \(c\ge p b\) is \(\inf_{b>0} c/b\), convexity unused (L13) | CORRECT | Exact, on any nonempty set of nonnegative pairs. |
| C7 | Uniform \(p>0\) needs a uniform ratio; charges \(1/n\) have none; sunk cost or a subsidy can zero the incremental ledger (L13) | CORRECT | The \(1/n\) menu is an explicit counterexample. The ledger remark is not a physics claim. |
| C8 | Unread fair bits stay fair under an adaptive second read; Bayes loss \((2-k)/4\), attained by copying (L15) | CORRECT | Independence. Grid and a direct simulation agree. |
| C9 | \(T=p_1+2p_2\), \(C=p_1+3p_2=T+p_2\); minima \((1,1)\) at \(D=1/4\) and \((2,3)\) at \(D=0\); ratios 1 and \(3/2\) (L15) | CORRECT | Algebra on the simplex, confirmed on a \(401^2\) grid. |
| C10 | Minutes \(b=2-4D\), dollars \(b+(b-1)_+\); necessity and neighbor mixtures (L15) | CORRECT | \(C=T+p_2\) and \(p_2\ge(T-1)_+\). |
| C11 | Each paid read is exactly one new bit; a kinked dollar schedule is compatible with that; two tariffs on one channel are not identified by \(W\) (L15) | CORRECT | Not previously proved in the repo. Related identification *limits* are already in the price notes. |
| C12 | Multiplier units are loss per resource, not currency per bit; example slopes 1 then 2; citations; a unit change is not a second meter (L17) | CORRECT BUT KNOWN | Citations match. Slopes are the derivative of C10. Duality and CT24 are already in the repo. |
| C13 | Frontier occupation is not entailed; a violated \(C\ge pB\) indicts the metering hypotheses; slack alone does not indict optimality (L19) | CORRECT | Properly labeled a conjecture. No false entailment. |
| L1 | `Certificates.lean`, `Transport.lean` | CORRECT | Both typecheck. They do not prove C2, C3, or C8. Docstring at `Certificates.lean:12` is wider than the theorem. |

## C1 — definition of \(K\)

Restated from L3–7. \(K\) is the supremum of \(I_2(\mu,W_j)/\sum_x\mu_x c_j(x)\) over technologies and allowed input priors. The indeterminate point \(I=0\), expected charge \(0\), is omitted. A prior with positive mutual information and expected charge \(0\) forces \(K=\infty\).

That is the right pair of conventions. A free symbol whose output distribution differs from another free symbol carries information at zero cost, and the ratio is infinite. A free symbol that is informationally idle (\(I=0\) whenever the charge is \(0\)) does not, by itself, make \(K\) infinite; the supremum is then taken over the positive-cost priors. The note says this, and it matches Verdú, IEEE Trans. Inf. Theory 36 (1990), the one-shot formula rather than the coding theorem. The repo does not already prove this supremum. `theory/SHANNON_2026-11-21.md:29` assumes a charge per nat (S-A). It does not derive one.

Rating: CORRECT.

## C2 and C3 — what is proved, and the Step 04 gap

Restated from L7–11. For \(0<K<\infty\), \(p=1/K\), and the note claims
\[
EC_{\rm reads}\ \ge\ p\,B(P)\ \ge\ p\,\mathrm{kl}_2(D\|D_0)\qquad(D<D_0).
\]
The proof sentence is: Markov gives \(I(V;H\mid G,j)=I(V;X\mid G,j)\); that is at most \(K\) times conditional mean charge; sum, counting a shared acquisition once; apply Step 04.

**Closed part (technology conversion).** Finite alphabets, as hypothesized. Index the physical reads by \(t\), and let \(\mathcal F_{t-1}\) be the free history through the previous output. The technology \(j_t\) is \(\mathcal F_{t-1}\)-measurable, \(X_t=f_{j_t}(H,\mathcal F_{t-1})\), and \(V_t\) is drawn from the finite matrix \(W_{j_t}(\cdot\mid X_t)\), conditionally independent of \(H\) given \((X_t,\mathcal F_{t-1})\).

Data processing both ways gives \(I(V_t;H\mid\mathcal F_{t-1})=I(V_t;X_t\mid\mathcal F_{t-1})\). The conditional input distribution lies in \(\mathcal P_{j_t}\) by hypothesis, so the definition of a finite \(K\) yields \(I(V_t;X_t\mid\mathcal F_{t-1})\le K\,E[c_t\mid\mathcal F_{t-1}]\), the zero-charge zero-information case included. Summing and using the chain rule,
\[
I_{\rm acq}:=I(\mathcal F_N;H)-I(\mathcal F_0;H)=\sum_t I(V_t;H\mid\mathcal F_{t-1})\le K\,E[C_{\rm reads}],
\]
provided nothing about \(H\) enters \(\mathcal F_t\) except \(V_t\). A random but bounded number of reads is the same identity with idle steps of charge \(0\). Therefore \(E[C_{\rm reads}]\ge I_{\rm acq}/K\).

A shared physical read is one index \(t\): one charge, one increment. A second port that only copies an output already in \(\mathcal F\) adds a later increment of zero. Counting that copy as a second acquisition of the same mutual information, while charging once, falsifies the sum. The proviso is necessary and, read this way, sufficient.

**Gap.** \(B(P)\) and \(\mathrm{kl}_2(D\|D_0)\) are not defined in this step. A search of the main tree finds them only in `TARGET/STEP.md`. “Apply Step 04” does not discharge \(I_{\rm acq}\ge B(P)\ge\mathrm{kl}_2(D\|D_0)\). For orientation only: when \(D_0=1/2\), \(\mathrm{kl}_2(D\|1/2)=1-h_2(D)\), and in the two-bit example \(\mathrm{kl}_2(1/4\|1/2)\approx 0.1887\) while the achieving policy uses 1 bit (`xreview_code/check_frontiers.py`). That is consistent with a loose lower bound and is not a proof of the general comparison.

Rating: UNPROVED for the chain as displayed. The technology inequality \(EC\ge I_{\rm acq}/K\) is CORRECT.

## C4 — scope clauses on L11

- Nonnegative costs outside the reads raise the left-hand side only.
- If one-use experiments from the stated menu are allowed, any \(p'>1/K\) fails on a single use whose ratio exceeds \(1/p'\). The note limits this sharpness to the technology conversion. It does not claim sharpness of \(p\,\mathrm{kl}_2\). A system whose reachable priors have a smaller supremum \(K_r\in(0,K)\) has a higher valid price \(1/K_r\). The original \(p\) remains valid and ceases to be sharp.
- If \(K=\infty\), no \(p>0\) satisfies \(C\ge p\,I\) on every allowed use, and \(p=0\) does. If every use has \(I=0\), there is no informative read whose ratio could pin down \(p\).
- A bulk tariff, a startup fee, or a cost that is not the sum of per-read charges is outside the sum. Ordinary additive block uses are inside it; the note does not deny that.

Rating: CORRECT.

## C5 — several resources

Restated from L13. Any \(\lambda\ge 0\) with \(I_2(\mu,W_j)\le\lambda\cdot E_\mu c_j\) on every allowed use satisfies \(I_{\rm acq}\le\lambda\cdot E[C]\) by the same summation as C3. Replacing \(I_{\rm acq}\) by \(B(P)\) is the same unproved appeal.

Non-uniqueness does not need \(B(P)\). One use with \(I=1\) and charge \((2\ \mathrm{min},\ 4\ \$)\) is dominated by \((1/2,0)\), \((0,1/4)\), \((1/4,1/8)\) and \((1,1)\). Two uses with charges \((1,1)\) and \((2,1/2)\), each carrying one bit, are dominated by both \((1,0)\) and \((0,2)\), which are not scalar multiples of each other. No exchange rate of hours into dollars is picked out by those inequalities.

Rating: CORRECT for non-uniqueness. UNPROVED for \(B(P)\le\lambda\cdot EC\).

## C6 — greatest scalar

Restated from L13. On a nonempty family of pairs \(b>0\), \(c\ge 0\), \(c\ge p b\) for every pair if and only if \(p\le c/b\) for every such pair, if and only if \(p\le\inf c/b\). Pairs with \(b=0\) constrain nothing once \(c\ge 0\). No convex combination is used. A check set \(\{(b,c)\}=\{(2,3),(4,10)\}\) gives \(p^\star=1.5\); \(1.5+10^{-6}\) fails the first pair.

Rating: CORRECT.

## C7 — no positive price from pointwise positive charges

Restated from L13. Noiseless one-bit reads at charges \(1/n\), \(n=1,2,\dots\), have \(c>0\) for every \(n\) and \(\inf c/b=0\). Every \(p>0\) fails at \(n>\lceil 1/p\rceil\). Checked at \(p=10^{-6}\), \(n=1000001\).

A payroll already paid, or a subsidy, can put the reader’s incremental charge at zero while the physical heat sits on another ledger. That does not contradict a heat inequality on the physical ledger. It does remove a strictly positive lower bound on the reader’s own incremental account. Same phenomenon as a zero-cost informative symbol in C1.

Rating: CORRECT.

## C8–C11 — two tariffs, one channel

Restated from L15. Two independent fair bits, no side information, one hard guess per bit, loss = fraction wrong. A read reveals the chosen bit (otherwise “report the observed bit” does not drive that bit’s error to zero, and the one-bit claim is false). The first distinct read costs one dollar and one minute; the second costs two dollars and one minute. Parallel reads and rereads are outside this tariff; rereads only add cost, so they do not lower the frontier.

**C8.** The unread bit remains Bern(\(1/2\)) given the other bit and given a second-read decision that is a function of the first bit and of randomness independent of the unread bit. Any guess of an unread bit has conditional error \(1/2\). A read bit is reported and has error \(0\). Conditional expected fraction wrong is therefore \((2-k)/4\). Copying the observed bits and guessing the rest attains it. A \(2\cdot 10^5\)-draw check of an adaptive stop (stop if the first bit is 1) gave unread-bit frequencies \(0.4972\) and \(0.4994\). Constant, copy, and flip guesses on the unread bit all sit at \(1/2\).

**C9.** With \(p_k=P(K=k)\) on the simplex, \(D=(2p_0+p_1)/4\), \(T=p_1+2p_2\), \(C=p_1+3p_2\), and \(C=T+p_2\). Algebra: \(T=2-2p_0-p_1\), so \(D\le 1/4\) if and only if \(T\ge 1\), and
\[
C-1=2\bigl(1-(2p_0+p_1)\bigr)+p_0\ge 0
\]
on that set, with equality only at \((p_0,p_1,p_2)=(0,1,0)\). Always reading once attains \(D=1/4\), \(T=1\), \(C=1\). \(D=0\) forces \(p_2=1\), hence \(T=2\), \(C=3\). The ratios of the two currency minima are \(1\) and \(3/2\). A constant price pair sharp for both currencies at both qualities would force those ratios to agree. `Certificates.lean:26` is this arithmetic fact and nothing larger: `¬∃ r, r=1 ∧ 2r=3`.

Grid (\(401\) nodes on each of \(p_0,p_1\), \(p_2=1-p_0-p_1\)): \(\min(T-b)\), \(\min(p_2-(T-1)_+)\) and \(\min(C-T-(T-1)_+)\) are at most a few \(10^{-16}\) in magnitude. At the grid points with \(D=1/4\), minimum minutes and dollars are \(1\). At \(D=0\) they are \(2\) and \(3\).

**C10.** On this tariff every non-wasteful policy has \(T=E[K]=2-4D\). Waste raises minutes, so the minimum is \(b=2-4D\) for \(D\in[0,1/2]\). From \(p_1+p_2\le 1\), \(p_2\ge T-1\), and \(p_2\ge 0\), so \(p_2\ge(T-1)_+\). Thus \(C=T+p_2\ge T+(T-1)_+\). The right-hand side increases in \(T\), and \(T\ge b\), so \(C\ge b+(b-1)_+\). Equality by mixing \(k=0\) with \(k=1\) when \(b\le 1\), and \(k=1\) with \(k=2\) when \(b\in[1,2]\) (max error \(4\cdot 10^{-16}\) on a 21-point check). Dollars equal \(b\) on \([0,1]\) and \(2b-1\) on \([1,2]\).

**C11.** Conditional on the history and on the decision to read an unread fair bit perfectly, the conditional mutual information is \(1\) bit. Expected bits acquired equal \(E[K]=b\). The dollar frontier has slope \(1\) for \(b\in(0,1)\) and slope \(2\) for \(b\in(1,2)\) (numerical slopes \(1.000000\) and \(2.000000\)). A single linear price cannot track both segments, and the bit accounting above does not require it to. The minute ledger prices the same kernel \(W\) at one minute per bit. The two ledgers are not functions of \(W\). Absolute dollars are not identified by the input/output distribution.

`theory/PRICE_FREE_2026-11-21.md:29` and `theory/REVEALED_PRICES_2026-11-21.md:23–25,30–37,49–51` already separate price-free predictions from off-score price fitting. They do not contain this pair of frontiers. The non-proportionality is new relative to the repo.

Rating: CORRECT for C8–C11.

## C12 — shadow-price units

Restated from L17. In the least-loss problem, a multiplier on a resource budget is minus a subgradient of least loss with respect to that budget: loss per resource, equal to minus the derivative where the value is differentiable. The slope of least currency against required bits is currency per bit. Those are different quotients. Either can vary with the operating point, hit zero (a slack multiplier, or a flat segment of \(C^\star\)), or fill an interval at a kink.

In the example, \(C^\star(b)=b\) below one bit and \(C^\star(b)=2b-1\) above it, so the slopes are 1 and 2. At \(b=1\) the subdifferential is \([1,2]\).

Citations, checked on this tree:

- `measurement/CLAIM_MAP_v2.md:557` is the CT24 row: currency-free shares, the binding-ruin break, shadow price of a read budget \(1/w\), and the \(\beta^{(α-1)/α}\) scaling.
- `THEORY.md:474` is the CT24 statement, including \(\lambda=-de^\star/dB\) and \(\lambda\cdot w=1\) at the matching stake.
- `theory/REPRESENTATION.md:297` is the sentence that CT22’s multiplier does not survive once the scalar path is dropped.
- `theory/PRICE_FREE_2026-11-21.md:29` defines the price-free / ratio / absolute bins. Line 74 is PR11 (marginal-value equalities), not the off-score protocol. The off-score rules are `theory/REVEALED_PRICES_2026-11-21.md:30–37` (R4) and `:49–51` (the count). The joint citation is accurate if read as a pair of documents; line 74 should not be quoted as the identification protocol.
- A rescaling of one money unit is CT24’s \(\beta\) factor. Minutes versus dollars in C10 are a second meter. The note keeps those apart.

Rating: CORRECT BUT KNOWN for the cited duality and CT24 facts. The slopes 1 and 2 are CORRECT as the derivative of the frontier in C10.

## C13 — conjecture

Restated from L19. Nothing in C1–C12 says a named organization sits on its frontier. A measured violation of \(C\ge p\,I_{\rm acq}\) (once \(p\) and the channel are the ones in the hypotheses) means the metering, the channel, or the cut failed. Slack does not: in C10 the dollar-optimal policy at \(b>1\) has \(C=2b-1>b\), so a unit price is a valid and non-tight lower bound on an optimal policy. Self-review, a price fitted on the scored sample, or \(k_BT\ln 2\) on a physical flow does not measure an organization’s incremental ledger. That last sentence is a scope rule, consistent with `README.md:18`, not a theorem.

Rating: CORRECT as a labeled conjecture.

## Lean

Re-ran, both exit 0:

- `TARGET/lean_work_link` → `lake env lean GTAO/Universal/Certificates.lean`
- `lake env lean GTAO/Universal/Transport.lean`

The files match `TARGET/lean/`.

`tariff_converse` and `tariff_witnesses` are the simplex arithmetic of C9, taking the loss polynomial \((2p_0+p_1)/4\) as a hypothesis. They do not prove C8. The comment at `Certificates.lean:12` (“Every fit at either accuracy must pay these amounts”) states the operational claim the formal theorem does not contain. `no_constant_exchange` is only \(1\cdot r=1\) against \(2\cdot r=3\). `aggregate_price` is \(\sum I_i\le K\sum c_i\) after each term is already bounded. It is the sum step of C3 and not the definition of \(K\).

`cancel_potential`, `tilt_square`, `tilt_variance`, `atom_traffic`, `split_column`, `path_chain`, and `merge_rate_pairs` are not claims of `STEP.md`. Spot checks in `check_frontiers.py`: telescope residual \(5\cdot 10^{-17}\) on a 5-node balanced flow; `tilt_square` nonnegative on \(2\cdot 10^4\) random triples and equality at the harmonic mean \(t=2ab/(a+b)\); chain-rule gap \(1\cdot 10^{-16}\); atom-traffic gap \(4\cdot 10^{-16}\). `merge_rate_pairs` is the weighted form of `GTAO/FiniteFloorPairwise.lean:75` (`edge_superadd`), which is the case \(A=B=1\). The \(A=B=1\) case is CORRECT BUT KNOWN. None of this Lean discharges the mutual-information theorem.

## What this does not do

It does not prove a floor for every adaptive system, a sharp task price, or a unique exchange rate among several resources. Those are the boundaries the note actually states. They should stay boundaries.

## Spend

No paid calls. This review spent $0. Brief’s balance: $90 at 14:46 ET. Reserve untouched.
