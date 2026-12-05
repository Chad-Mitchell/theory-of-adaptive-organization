*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 03 (round 2, revised STEP.md)

Hostile referee review of `./TARGET/STEP.md` after the solver's fix pass (5 Dec 16:02 ET).
First-round objections: `./TARGET/PRIOR_XREVIEW.md`.
Two-state background: `./TARGET/SOLVE_full.md` (not cited by this step; no claim here rests on it).
Solver note: `./TARGET/PROOF_NOTE.md` (context only).
Repo copy is fresh main. Lean sources in `./TARGET/lean/` match `./TARGET/lean_work_link/GTAO/Universal/` (`diff -q` empty). Independent checks: `./xreview_code/check_step03.py`. The step replay `python3 -B TARGET/code/check.py` exits 0 (PASS).

Status: complete

## Rating

The six theorems are correct under the hypotheses they state. The finite-kinetics claim is the indicator-column, shared-rate case of the size-free memory-heat program: same master equation, same shared rates, same memory heat, with fixed baths charged per channel inside the minimization. The filter bound is the exogenous FLUX converse on a smaller set of channels, and it is only a lower bound. The ring shows that the same snapshot and the same exit rate can have different minimal total entropy production (0 versus \(2.5\ln 3\)). The fast-limit expansion, with surcharge \(\mathrm{KL}(w_x\Vert w_{x'})\) in the source-to-destination direction, converges; sensor-edge entropy production vanishes and the sensor bath heat does not. No universal strict memory-heat premium holds for every imperfect sensor. None of this is a Lean theorem. The fix pass says so, and that retraction is accurate.

This step does not evaluate a sharp finite-\(\nu\) XOR premium, and it does not close a currency-free floor for every adaptive system (`README.md:18`, `CORE.md:82`).

## First-round objections

| Prior item | Prior rating | Answered in the revision? |
|---|---|---|
| C16, Lean certificates of the six theorems (`PRIOR_XREVIEW.md:128–136`) | UNPROVED | Yes. Lines 28–29 withdraw the certificate and name the fragments each lemma actually checks. Those line ranges match the sources. `#print axioms` shows no `sorryAx`. |
| Ring proof word "log-sum" (`PRIOR_XREVIEW.md:84`) | noted inside a CORRECT rating, not a failed row | Not repaired. Line 13 still says "log-sum". The lower bound is real, and it is the nonnegativity clause in the same sentence. See C12. |
| `NOTE.md:23–25` counted as one row too wide (`PRIOR_XREVIEW.md:76`) | noted inside a CORRECT rating | Not repaired. In the current note, line 23 is R1, line 24 is R2, and line 25 is the Mission 4 row. Lines 43–47 are the open section and are the right citation. |

The prior review's CORRECT rows were re-derived here, not inherited.

## Ratings

| ID | Claim (line) | Rating |
|---|---|---|
| C1 | Indicator columns \(1_{\{f(z)=y\}}\) give the size-free memory-heat program (L3) | CORRECT |
| C2 | Fixed-channel reservoir heat goes in channel by channel, before the minimization (L3) | CORRECT |
| C3 | Master equation, shared rates, and heat agree term by term with Step 01 (L3) | CORRECT |
| C4 | Covers XOR and a finite click counter; no refresh-after-every-jump; no closed form (L3) | CORRECT |
| C5 | Simultaneous updates need the joint labelled channel; duplicating the jump changes the heat (L3) | CORRECT |
| C6 | \(P(Z_t=z,A=a)=E[B_z g_a(B)]\) for a causal controller with no secret (L5–7) | CORRECT |
| C7 | Every such controller obeys the restricted FLUX bound (L8–10) | CORRECT |
| C8 | Heat inequality is FLUX plus log-sum; the restriction on \(q\), not an extra bath, strengthens it (L11) | CORRECT |
| C9 | Fair telegraph + XOR symmetrizes to the four terms in `phib.py:30` (L11) | CORRECT |
| C10 | Densities uncertified; a filter rule need not be attainable; steering invalidates the exogenous filter; repo status at `NOTE.md:25,43–47` (L11) | CORRECT |
| C11 | Ring snapshot is uniform; at \(a+b=2\) the exit rate agrees; reservoir heat is \(\nu(a-b)\log(a/b)\) (L13) | CORRECT |
| C12 | Blind loss attains that total; the two pairs \((a,b)\) have different minimal totals at the same \(w,\nu\). Not a fixed-reset counterexample (L13) | CORRECT |
| C13 | Fixed-design fast limit with surcharge \(\sum p_{xi} L^{a_i}_{xx'}\mathrm{KL}(w_x\Vert w_{x'})\) (L15–19) | CORRECT |
| C14 | Limit points factor; off-equilibrium is \(O(1/\nu)\); sensor affinity \(O(1/\nu)\), current \(O(1)\), sensor EP \(\to 0\); memory EP converges; world logs give the KL (L21) | CORRECT |
| C15 | Sensor reservoir heat need not vanish; do not copy the surcharge onto XOR (L21) | CORRECT |
| C16 | Uniform on the stated compact family; pointwise convergence does not pass inside an infimum (L23) | CORRECT |
| C17 | Erasure cone is the orthant; ignore erasures and accelerate by \(1/(1-e)\) to recover the full-read floor (L25) | CORRECT |
| C18 | Noise on an irrelevant coordinate need not raise the floor; no universal strict premium; the XOR fixture is not an evaluated graph-uniform premium (L25) | CORRECT |
| C19 | None of the six theorems is formalized; the named lemmas cover only the stated fragments; this note does not numerically identify the XOR premium (L28–29) | CORRECT |

`STEP_01_posterior_transport.md` and `STEP_06_finite_speed_gap.md` are not in this tree. The line citations `:3–19` and `:3–29` are UNPROVED-BY-REVIEW as line citations. The mathematics those sentences point at was checked from this step's own statement, not from the missing files.

## Claim checks

### C1–C5. Finite kinetics (`STEP.md:3`)

Restated. \(Z\) is the finite world-and-sensor state, generator \(K^a\), possibly several baths between one pair. Memory sees \(y=f(z)\) and a memory jump does not change \(z\). The size-free infimum of stationary memory heat, for a loss of \((z,a)\), is the Step 01 program at hidden index \(z\) with columns \(1_{\{f(z)=y\}}\). Total entropy production adds the fixed channels one by one, inside the minimization. A joint sensor-memory jump is one labelled channel.

Check. A memory edge at reading \(y\), forward rate \(c\), back rate \(b\), between memory states of masses \(m_i,m_j\), has hidden current \(p(z,i)c-p(z,j)b\) on the fibre \(f(z)=y\). That is the Step 01 atom at \(w=1_{\{f=y\}}\), \(v=m_j b\), \(u=m_i c/(m_j b)\):

\[
w\bigl((m_i q_i)(vu/m_i)-(m_j q_j)(v/m_j)\bigr)=v\,w(uq_i-q_j).
\]

The masses cancel. Residual on a sample point: \(1.1\times 10^{-16}\). This is `atom_traffic` (`Transport.lean:29–31`) and nothing more: one scalar identity, not the infimum. States in one fibre share \((c,b)\) because the rate is a function of \(y\). That is the shared-rate constraint `theory/network-floor-2026-12-05/NOTE.md:24` says is dropped, after which the network program is only a lower bound. Putting the constraint back is the content of this claim.

Bath heat of those edges is \(S\log(c/b)\), with \(S\) the fibre current. Step 01's adjusted charge uses \(\log u=\log(c/b)+\log(m_i/m_j)\). The extra potential cancels on a stationary current (`Certificates.lean:37–40`, `cancel_potential`, not cited in this step; the identity is the usual divergence-free cancellation). "Size-free minimum" is the infimum over unbounded memory rates, in the same sense as `theory/flux-floor-2026-12-04/NOTE.md:5`. It is not claimed to be attained at finite rates.

Fixed heat is not safe to lump. Two parallel channels with rates \((4,1)\) and \((1,4)\) at \(\pi=\tfrac12\) have entropy production \(3\ln 4=4.158883083360\). The lumped channel of rate 5 each way has entropy production 0. `merge_rate_pairs` (`Transport.lean:9–26`) has the matching direction. Because the occupation depends on the design, the sum sits inside the minimization. In a steady state the total entropy production equals total reservoir heat, so memory heat plus fixed-channel reservoir heat is the total. Edge entropy production of the fixed channels alone is the wrong addend: on a fair telegraph the world bath heat is 0 while the world-edge entropy production still carries the flux KL.

\(z=(x,n)\), \(y=x\oplus n\), is this model. A click counter modulo \(m\) is the same shape. Neither requires a redraw after every world jump. The step claims no closed form. The repo's timing sensor is still only an upper bound (`theory/sensor-price-2026-12-05/NOTE.md:47`).

The parenthetical "or the fast matrix \(w_{zy}\)" is the fast-column case of Step 01, not permission to replace a nondegenerate kernel by indicator columns. The "Then" clause specifies the indicators.

A joint jump booked twice, or replaced by the sum of its marginal rates, is a different channel. The \((4,1)+(1,4)\) pair versus the lumped rate-5 channel is the witness.

Novelty. Not in the repo. FLUX-FLOOR is the full-read special case (`theory/flux-floor-2026-12-04/NOTE.md:5`). NETWORK-FLOOR without the shared-rate constraint is only a lower bound (`theory/network-floor-2026-12-05/NOTE.md:24`).

### C6–C10. Filter relaxation (`STEP.md:5–11`)

Restated. For exogenous irreducible \(Z\), \(B_t=P(Z_t\in\cdot\mid Y_{(-\infty,t]})\). A controller that is a causal function of that history and of randomness independent of \(Z\) satisfies \(P(Z_t=z,A=a)=E[B_z g_a(B)]\) with \(g_a(B)=E[1_{A=a}\mid B]\). Hence
\[
s_M\ge\inf_{g:\,E\ell\le D}\sum_{z\neq z'}\pi_z K_{zz'}\,\mathrm{KL}(q_z\Vert q_{z'}),\qquad q_z(a)=E[B_z g_a(B)]/\pi_z.
\]
The telegraph/XOR case reduces to two Bernoulli rows per noise state and to the four terms in `phib.py:30`. The finite-volume numbers are not a certificate. Steering makes the distribution of \(B\) depend on the policy.

Check of C6. Given the history \(H\) and independent coins \(\xi\), \(Z\perp\xi\mid H\), so \(E[1_{Z=z}1_{A=a}]=E[B_z 1_{A=a}]\). \(B_z\) is \(B\)-measurable, so conditioning on \(B\) replaces the action indicator by \(g_a(B)\). A length-2 binary hidden chain (stay probability 0.7, emission 0.8), action equal to the current bit, matched the identity to \(1.4\times 10^{-17}\). A secret \(A=Z\) with a constant prior cannot: every \(g(B)\) forces \(P(Z=0,A=1)=P(Z=1,A=1)\), and the true joint has \(P(Z=0,A=1)=0\). The no-secret hypothesis is necessary and is stated.

Check of C7–C8. FLUX-FLOOR says any finite bipartite memory on an exogenous world pays at least \(F\) of its own conditional channel, and an action readout cannot raise \(F\) (`theory/flux-floor-2026-12-04/NOTE.md:5`; `CORE.md:72`). Partial observation restricts which channels occur; it does not void the inequality for those that do. Every secret-free causal controller induces a channel of the form \(q(g)\), so its heat is at least \(F(q(g))\), hence at least the infimum over that set. The infimum over all measurable \(g\) is a further relaxation, still a lower bound. The inequality is a restriction of the feasible \(q\), not an extra sensor bath. Relative to unrestricted FLUX the feasible set is smaller, so the lower bound is higher. That is the sense of "strengthens". `Gap.lean:10–16` (`coarse_KL`) is the positive rectangular log-sum and does not mention a history, a belief, or a generator. It does not prove this theorem.

The bound is not claimed to be attained. A belief-state \(g\) need not be the conditional of any finite-rate memory. If the filter set contains a full-read optimizer, the bound collapses to \(\Phi_X\).

Under steering the generator and \(\pi\) depend on the action. Rates \((1,1)\) give \(\pi_0=\tfrac12\). Rates \((5,0.5)\) give \(\pi_0=1/11=0.0909090909\). The exogenous \(K\) and \(\pi\) are the wrong data. The step says this.

Check of C9. Direct ordered-flux sum on the product telegraph, noise rates \(0\to 1\) equal to \(\nu e\) and \(1\to 0\) equal to \(\nu(1-e)\), with symmetric rows \(P(A=X\mid n)=c_n\), equals
\[
(1-e)r\,\mathrm{KL}(c_0\Vert 1-c_0)+e r\,\mathrm{KL}(c_1\Vert 1-c_1)+(1-e)\nu e\,\mathrm{KL}(c_0\Vert c_1)+e\nu(1-e)\,\mathrm{KL}(c_1\Vert c_0)
\]
to \(1.1\times 10^{-16}\) at \((c_0,c_1,r,e,\nu)=(0.83,0.61,1,0.2,0.5)\). That is `theory/sensor-price-2026-12-05/phib.py:30`. The citation `:28–35` covers the function; the four terms are line 30. Reflection \((x,a)\mapsto(1-x,1-a)\) preserves \(F\). On a random channel, \(F\) fell from 0.476537 to 0.471422 at the midpoint with its reflection, and the midpoint has \(P(A=0\mid x=0,n)=P(A=1\mid x=1,n)\). Those are the two Bernoulli rows. The expression itself is already in `phib.py`; the reflection reduction is this step's.

Check of C10. The finite-volume density in `phib.py:8–26` and the decimals in `NOTE.md:25` stay numerical. The step does not certify them. `NOTE.md:25` is R3, the Mission 4 argument, "not re-proved here and not carried", values NUMERICAL. `NOTE.md:45–46` is the open all-design bound and the open finite-\(\nu\) formula. The citation `:23–25` also covers R1 and R2; the distinguishing sentence is line 25. `:43–47` is right.

Novelty. The unrestricted FLUX lower bound is `theory/flux-floor-2026-12-04/NOTE.md:5`. The filter restriction is Mission 4's proposal, which `NOTE.md:25` refused to carry. The argument above is that missing lower bound. It does not promote the decimals.

### C11–C12. Snapshot channel does not fix physical heat (`STEP.md:13`)

Restated. A three-state ring, independent of \(X\), clockwise rate \(\nu a\), counterclockwise rate \(\nu b\), has uniform snapshot \(1/3\). At \(a+b=2\) the exit rate is \(2\nu\). Stationary ring entropy production, which equals reservoir heat because \(\pi\) is uniform, is \(\nu(a-b)\log(a/b)\). A constant memory and a reversible independent world attain it. Nothing gets under it. So \((a,b)=(1,1)\) and \((3/2,1/2)\) have different minimal totals at the same \(w\) and the same \(\nu\). This is not a counterexample to a fully specified reset generator.

Check. The generator is circulant, so \(\pi=(1/3,1/3,1/3)\) for any \(a,b>0\). Three edges give
\[
3\cdot\frac{\nu(a-b)}{3}\log\frac{a}{b}=\nu(a-b)\log\frac{a}{b}.
\]
Solved directly: at \(\nu=1\), \(a=3/2\), \(b=1/2\), entropy production and heat both equal \(\ln 3=1.098612288668\). At \(\nu=2.5\), both exit rates are 5; entropy production is 0 at \(a=b=1\), and \(2.5\ln 3=2.746530721670\) at \(a=3/2\), \(b=1/2\), residual 0 against the 3-state solve. The step's own `check.py` asserts the unscaled identity and passes.

Autonomy: memory jumps leave the ring state fixed, and the ring rates do not depend on the action, so the ring marginal stays uniform in every stationary design. Each channel's entropy production is nonnegative, so the total is at least the ring's value. Equality is a reversible idle world and a memory that never jumps. The sensor is independent of \(X\), so it cannot beat blind loss; the blind-loss total is exactly the ring value. The two pairs therefore have different minimal totals.

The word "log-sum" in line 13 is the wrong name. Log-sum upper-bounds a coarse-graining (`merge_rate_pairs`, `coarse_KL`). It does not lower-bound total entropy production by the ring. The lower bound is the other clause in the same parenthesis: the remaining entropy-production terms are nonnegative, and autonomy fixes the ring fluxes. That gap closes. The result is not a counterexample to a fully specified reset generator, and it is not a counterexample to the fast-limit theorem, which assumes reversible sensor relaxation. This ring is reversible only for \(a=b\).

Novelty. Not in the repo. It is why the fast-channel convention (`theory/sensor-price-2026-12-05/NOTE.md:13–17`) is a different functional from physical sensor heat.

### C13–C16. Which fast limit, and the infimum (`STEP.md:15–23`)

Restated. World jumps keep the physical sensor state \(y\), and \(y\) relaxes reversibly at rate \(\nu R^x\) to a strictly positive \(w_x\). Memory rates \(k^y\) stay fixed as \(\nu\to\infty\), slow channels in use are bidirectional, and the action is a function of the memory state. Then
\[
\sigma_{\mathrm{physical}}\to\sigma_{\mathrm{fast,resolved}}+\sum_{x,i,\,x'\neq x}p_{xi}L^{a_i}_{xx'}\,\mathrm{KL}(w_x\Vert w_{x'}),
\]
with \(p\) stationary for the \(w\)-averaged design. The correction is not claimed for the XOR embedding. Sensor-edge entropy production vanishes; sensor reservoir heat is not asserted to vanish. On a compact family of fixed-size, fixed-support slow rates, with uniform ergodicity and margins bounded away from zero, the convergence is uniform. A strict loss cap needs a recovery sequence. Pointwise convergence does not pass inside an infimum.

Check of the expansion. On each fibre the fast block is \(\nu R^x\). Irreducibility makes \(R^x\) invertible on signed measures of mass zero, with kernel spanned by \(w_x\). For a fixed design the slow drive is \(O(1)\), so the off-equilibrium piece is \(O(1/\nu)\). Any limit point is invariant under \(R^x\), hence factors as \(p_{xi}w_{xy}\). Summing out \(y\) sends the marginal to the unique stationary distribution of the averaged chain.

World-edge entropy production, as an ordered-flux sum, splits as
\[
\sum p_{xi}L_{xx'}\log\frac{p_{xi}L_{xx'}}{p_{x'i}L_{x'x}}+\sum p_{xi}L_{xx'}\,\mathrm{KL}(w_x\Vert w_{x'}),
\]
because the jump keeps \(y\) and \(\sum_y w_{xy}\log(w_{xy}/w_{x'y})=\mathrm{KL}(w_x\Vert w_{x'})\). The first sum is the world part of the reading-resolved limit. Memory jumps keep \((x,y)\), so \(w_{xy}\) cancels in the log and the memory entropy production converges to the \(y\)-resolved memory entropy production whenever the used reverse rates are positive. Sensor affinity is \(O(1/\nu)\) and the net sensor current is \(O(1)\), so sensor-edge entropy production is \(O(1/\nu)\).

The quantity checked numerically is that split: resolved world entropy production, plus reading-resolved memory entropy production, plus the displayed KL sum.

Blind reversible sensor, \(e=0.2\), world rate \(r=1\), no memory. Closed form, derived from the four-state master equation:
\[
\sigma=r(1-2e)\log\frac{1-e}{e}\cdot\frac{\nu}{\nu+2r},\qquad \lim_{\nu\to\infty}r\,\mathrm{KL}(w_0\Vert w_1)=0.831776616672.
\]
At \(\nu=37\) the 4-state solve matched the closed form to \(4\times 10^{-16}\). At \(\nu=10^4\), total entropy production is \(0.831610294613\), sensor-edge entropy production is \(2.25\times 10^{-4}\), and sensor heat is \(0.831610\), not small. World bath heat is 0, so the surviving heat is the sensor's.

Direction. A two-state world cannot separate \(\mathrm{KL}(w\Vert w')\) from \(\mathrm{KL}(w'\Vert w)\): stationarity forces the two directed probability fluxes to be equal, so the two sums coincide. On a driven three-cycle
\[
L=\begin{pmatrix}0&2&0.3\\0.3&0&2\\2&0.3&0\end{pmatrix},
\]
with \(w=((0.72,0.28),(0.25,0.75),(0.55,0.45))\), the sums differ: \(0.56534163\) against \(0.56662183\). At \(\nu=2\times 10^4\), total entropy production is \(3.79036598\), the stated orientation is \(3.79044561\) (error \(-8.0\times 10^{-5}\)), and the swapped orientation is still off by \(-1.36\times 10^{-3}\), the constant gap. Sensor heat is \(0.565262\), matching the KL sum, not 0. Sensor-edge entropy production is \(1.3\times 10^{-4}\).

With memory and unequal conditionals \(w_0=(0.8,0.2)\), \(w_1=(0.3,0.7)\), asymmetric actions, the error against the displayed formula was \(-0.229,-0.0305,-0.00316,-0.000317\) at \(\nu=5,50,500,5000\). \(\nu\) times the conditional \(L^1\) error stayed between 1.8 and 2.7. On this two-state world the swapped sum equals the stated sum, as predicted.

XOR control. The product of two reversible telegraphs (\(e=0.2\), \(r=1\), \(\nu=3\)) has total entropy production \(1.1\times 10^{-16}\). Copying the binary-symmetric surcharge would add \(0.831777\). A world flip changes \(y=x\oplus n\). The hypothesis "the world jump keeps \(y\)" is false there.

The step's own `check.py` refresh block, different numbers, reports physical-limit errors \(0.795/0.1087/0.0113/0.001134\) at \(\nu=10,100,1000,10000\) and passes its ring assertion. No mismatch.

Uniformity. \(R^x\) is held fixed, so its block inverse is fixed. On a compact set of slow rates the slow operator is bounded, and the hypothesis of uniform ergodicity bounds the averaged group inverse. Strict positivity of \(w\) and a floor on averaged masses keep slow fluxes off zero for large \(\nu\), so entropy production is uniformly continuous there. A \(3^2\) grid of memory rates in \(\{0.3,1.2,2.5\}\), non-symmetric \(w\), had max absolute error \(0.0764\) at \(\nu=20\) and \(0.00826\) at \(\nu=200\).

The counterexample is right. For each fixed \(k\), \(f_n(k)=1_{\{k\neq n\}}\) is eventually 1, so \(\lim_n f_n\equiv 1\) and \(\inf\lim f_n=1\), while \(\inf_k f_n=0\). A loss cap that is tight at the limit can be missed by \(O(1/\nu)\). Size-free ladders leave every compact set of supports and rates, so the fixed-design limit does not move the infimum by itself. The step says this, and does not claim the infima converge.

Novelty. Not in the repo. The fast-channel program in `theory/sensor-price-2026-12-05/NOTE.md` does not carry this embedding correction.

### C17–C18. No universal strict premium (`STEP.md:25`)

Restated. The erasure channel has revealing columns \((1-e)e_x\) and one flat column \(e\mathbf{1}\). The erasure symbol is uninformative. The cone of the columns is still the nonnegative orthant, so the fast-channel value equals the full-read floor: drop erasures and multiply the revealing weights by \(1/(1-e)\). At finite speed, an irrelevant independent factor \(U\) with its own noisy sensor does not raise the memory-heat floor of a loss that ignores \(U\). The repo's finite-\(\nu\) XOR fixture is not thereby given a sharp premium uniform in the memory graph.

Check of the cone. The revealing columns are positive multiples of the basis, so they span the orthant without the erasure column. Scaling a column by \(1-e\) scales the current and the heat by \(1-e\); dividing the arc weight by \(1-e\) restores both. Weight 3 on \(e_0\) and weight \(3/0.8\) on \(0.8\,e_0\), at \(u=3\), \(q=(0.65,0.35)\), \(q'=(0.40,0.60)\), gave the same current component 4.65 and the same heat 5.10854714. `split_column` (`Transport.lean:35–40`) is only the linearity identity \(\bigl(\sum d_i w_i\bigr)(uq_i-q_j)=\sum d_i(w_i(uq_i-q_j))\). It does not prove the cone statement. The cone statement is this arithmetic, plus Step 01's theorem that the fast value depends only on the column cone. That theorem is not re-proved in this file.

Check of \((X,U)\). Independent fair coordinates. For any channel \(q_{x u}\),
\[
\sum_u \pi_u\mathrm{KL}(q_{xu}\Vert q_{x'u})\ge\mathrm{KL}(\rho_x\Vert\rho_{x'}),
\]
with \(\rho\) the \(U\)-average, by joint convexity of KL, and the \(U\)-edges contribute nonnegative KL. A channel that depended on \(U\) gave \(F_{\mathrm{joint}}=0.92332938>F_X(\rho)=0.68334933\). The channel that ignored \(U\) gave equality at 1.01429101. Reading \(X\) and ignoring \(U\) is admissible when \(X\) is revealed, so the memory-heat infimum equals the full-read infimum of the \(X\)-task. The converse cited is FLUX, so the claim is about memory heat. An autonomous irreversible sensor on \(U\) can still add bath heat to the total; that is the ring, not this sentence.

This does not touch the repo's nondegenerate XOR task, whose sensor confuses the coordinate that enters the loss (`NOTE.md:45–47`; SENSOR-GAP at `NOTE.md:24` is per design in that model, not a theorem about every imperfect column). The step says the XOR case is not an evaluated uniform premium.

Novelty. The refusal of a universal strict premium is not in the repo. The repo's proved strict statement is the per-design XOR fact `NOTE.md:24`, which this step does not reopen.

### C19. Fix pass and Lean (`STEP.md:28–29`)

Restated. None of the six theorems is formalized. `Transport.lean:28–31` is the scalar traffic identity, `:9–26` is the rate-merge inequality, `:35–40` is column linearity. `Gap.lean:10–16` is positive rectangular KL coarse-graining, not the filter converse. No lemma proves the ring floor, the KL surcharge, the exchange of limits, or realization. The finite-XOR strict infimum is deferred, and this note does not numerically identify that premium.

Check. `lake build GTAO.Universal.Transport GTAO.Universal.Gap` completed. `#print axioms` on the seven theorems in those files returns only `propext`, `Classical.choice`, and `Quot.sound`. No `sorryAx`.

| Lean theorem | Lines | What it proves | STEP.md lines it covers |
|---|---|---|---|
| `merge_rate_pairs` | `Transport.lean:9–26` | Lumping parallel positive rate pairs does not raise \((Aa-Bb)\log(a/b)\) | Supports the channel-by-channel warning in line 3. Does not prove line 3. |
| `atom_traffic` | `Transport.lean:29–31` (doc comment on 28) | Scalar identity \(w((m_i q_i)(vu/m_i)-(m_j q_j)(v/m_j))=vw(uq_i-q_j)\) | The traffic substitution inside line 3. Not stationarity, heat, or the infimum. |
| `split_column` | `Transport.lean:35–40` | A column splits linearly across a finite sum | The scaling algebra inside line 25. Not the orthant cone and not the full-read value. |
| `path_chain` | `Transport.lean:44–60` | Two-level KL chain rule on a positive finite tree | Not cited. Does not prove any of the six theorems. |
| `coarse_KL` | `Gap.lean:10–16` | Log-sum for a positive rectangular array | An algebraic form of the log-sum named in line 11. Not the history, the belief, or the FLUX hypothesis. |
| `fast_edge` | `Gap.lean:20–29` | One fast edge obeys \(((t+J)-t)\log((t+J)/t)\le J^2/t\) | Not cited. Not the sensor limit and not the KL surcharge. |
| `xor_face` | `Gap.lean:34–51` | A scalar strict inequality on a noise-equilibrium face | Not cited. Not a numerical premium, and not lines 3–25. |

`BlindConverse.lean`, `TwoBitPrice.lean`, and `Certificates.lean` are not cited by `STEP.md`. Their headers assign them to other steps (causal cuts, two-bit tariff, ledger arithmetic). None states the ring, the fast limit, or the filter bound.

The sentence "no claim here that its premium is numerically identified" is true of this file: line 25 declines a graph-uniform evaluated premium. The pointers to `STEP_01_posterior_transport.md:3–19` and `STEP_06_finite_speed_gap.md:3–29` were not checked; those files are absent here.

## What was not claimed, and is still open

The step declines a closed form, a certified \(\Phi^B\), attainment of every filter rule, copying the KL surcharge onto XOR, and a graph-uniform finite-\(\nu\) XOR premium. Those declines match `theory/sensor-price-2026-12-05/NOTE.md:43–47`. Separately, this note does not derive a price per bit in a non-thermal currency, and it does not fold layers or swarms. `README.md:18` remains open on a steering memory-heat floor, on a strict sensor bound for every memory, and on a derived price above the cell.

## Spend

No separate paid call from this review. Model cost is unmetered here, as in the step. Referee spend: $0.
