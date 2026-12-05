*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — STEP 03 (slow sensors: exact program, filter converse, fast limit)

Hostile referee pass on `TARGET/STEP.md`. Independent checks are in `xreview_code/`. Lean was typechecked with `lake env lean` in `TARGET/lean_work_link` (both files silent, exit 0). `TARGET/lean/` matches those sources (`diff -q` empty). No step command is listed in `STEP.md`; nothing to rerun there. `phib.py` was not treated as a step command; its four-term objective was recomputed from the generator.

Status: complete

## Rating

The six theorems are right, inside the hypotheses they actually state. The finite-kinetics claim is the indicator-column case of the Step 01 transport: same master equation, same shared rates, same memory heat. The filter bound is the exogenous FLUX converse on a strictly smaller set of channels, and it is only a lower bound. The ring shows two sensors with the same snapshot and the same exit rate can have different minimal total entropy production. The fast-limit expansion, including the direction of \(\mathrm{KL}(w_x\Vert w_{x'})\), converges; sensor-edge entropy production vanishes and the sensor bath heat does not. No universal strict memory-heat premium holds for every imperfect sensor. Lean checks four algebraic lemmas and a tariff identity. It does not formalize these theorems, and its header says so.

This step does not evaluate a sharp finite-\(\nu\) XOR premium, and it does not by itself close a currency-free floor for every adaptive system. Those limits are already stated in the step.

## Ratings

| ID | Claim (STEP.md) | Rating |
| --- | --- | --- |
| C1 | Indicator columns \(1_{\{f(z)=y\}}\) give the size-free memory-heat program (L3) | CORRECT |
| C2 | Fixed-channel reservoir heat goes in channel by channel, before the minimization (L3) | CORRECT |
| C3 | Master equation, shared rates, and heat agree term by term with Step 01 (L3) | CORRECT |
| C4 | Covers XOR and a finite click counter; no refresh-after-every-jump; no closed form (L3) | CORRECT |
| C5 | Simultaneous updates need the joint labelled channel; duplicating the jump changes the heat (L3) | CORRECT |
| C6 | \(P(Z_t=z,A=a)=E[B_z g_a(B)]\) for a causal controller with no secret (L5–7) | CORRECT |
| C7 | Filter relaxation of \(s_M\) by restricting the FLUX channel (L8–11) | CORRECT |
| C8 | Fair telegraph + XOR symmetrizes to the four terms in `phib.py:30` (L11) | CORRECT |
| C9 | Densities uncertified; a filter rule need not be attainable; steering invalidates the exogenous filter (L11) | CORRECT |
| C10 | Same snapshot and same \(\nu\) can have different minimal total costs (L13) | CORRECT |
| C11 | Fixed-design fast limit with surcharge \(\sum p_{xi}L^{a_i}_{xx'}\mathrm{KL}(w_x\Vert w_{x'})\) (L15–21) | CORRECT |
| C12 | Sensor-edge EP vanishes; sensor reservoir heat need not; do not copy the surcharge onto XOR (L21) | CORRECT |
| C13 | Uniform on the stated compact family; pointwise convergence does not pass inside an infimum (L23) | CORRECT |
| C14 | Erasure cone is the orthant; fast convention recovers the full-read floor (L25) | CORRECT |
| C15 | A finite-speed imperfect sensor of an irrelevant coordinate need not raise the floor (L25) | CORRECT |
| C16 | Lean certificates of the six theorems | UNPROVED |

## Checks

### C1–C5. Finite kinetics (STEP.md:3)

Restated. \(Z\) is the finite world-and-sensor state, with action-dependent generator \(K^a\), possibly several baths between the same pair. Memory sees only \(y=f(z)\) and a memory jump does not change \(z\). The size-free infimum of stationary memory heat, for any loss of \((z,a)\), is Step 01 at hidden state \(z\) with deterministic columns \(1_{\{f(z)=y\}}\). Total entropy production adds the fixed channels one by one, and that sum is part of the objective that is minimized.

Check. A memory edge at reading \(y\), forward rate \(c\) and back rate \(b\), has hidden current
\[
p(z,i)\,c-p(z,j)\,b
\]
on the fibre \(f(z)=y\) and zero off it. That is the Step 01 atom \(v\,w\odot(uq_i-q_j)\) at \(w=1_{\{f=y\}}\), \(v=m_j b\), \(u=m_i c/(m_j b)\). The identity is `TARGET/lean/Transport.lean:29` (`atom_traffic`) and was re-expanded by hand: the \(m_i\) cancel. Stationarity is the joint master equation. States in one fibre share the rate menu because the rate is a function of \(y\). Memory heat is the bath term of those edges; the state-potential \(\sum J\log(m_j/m_i)\) cancels on a stationary current (`Certificates.lean:37`, `cancel_potential`). So the feasible CTMCs and their memory heats are the same set Step 01 optimizes. The value is an infimum over unbounded memory rates, which is what "size-free" means.

The parenthetical "or the fast matrix \(w_{zy}\)" must not be read as permission to replace a nondegenerate kernel by indicator columns. A fast kernel keeps its own columns. The operative claim, indicator columns for \(y=f(z)\), is the deterministic case.

Channel lumping is not harmless. Two parallel channels with rates \((4,1)\) and \((1,4)\) at \(\pi=\tfrac12\) have entropy production \(3\ln 4=4.158883083360\). The lumped channel of rate \(5\) each way has entropy production \(0\). `merge_rate_pairs` (`Transport.lean:9`) has the matching direction: merging does not raise the \((A a-B b)\log(a/b)\) cost. Fixed heat depends on the occupation, and the occupation depends on the design, so the sum has to sit inside the minimization.

XOR, \(z=(x,n)\), \(y=x\oplus n\), is this model: the joint is a finite generator and \(y\) is a function of it. A click counter modulo \(m\) is the same shape. Neither requires the sensor to redraw after every world jump. The step claims no closed form. The repo's timing sensor is still only an upper bound (`theory/sensor-price-2026-12-05/NOTE.md:47`).

A joint sensor-memory jump is one labelled channel. Booking it twice, or replacing it by the sum of its marginal rates, changes the heat, as in the \(3\ln 4\) versus \(0\) pair.

Novelty. Not in the repo. `theory/network-floor-2026-12-05/NOTE.md:24` drops the shared-rate constraint and says the resulting program is then only a lower bound. FLUX-FLOOR is the full-read special case (`theory/flux-floor-2026-12-04/NOTE.md:5`).

### C6–C9. Filter relaxation (STEP.md:5–11)

Restated. For exogenous irreducible \(Z\), \(B_t=P(Z_t\in\cdot\mid Y_{(-\infty,t]})\). A controller that is a causal function of that history and of randomness independent of \(Z\) satisfies \(P(Z_t=z,A=a)=E[B_z g_a(B)]\) for \(g_a(B)=E[\kappa_a\mid B]\). Hence
\[
s_M\ge\inf_{g:\,E\ell\le D}\sum_{z\neq z'}\pi_z K_{zz'}\,\mathrm{KL}(q_z\Vert q_{z'}),\qquad q_z(a)=E[B_z g_a(B)]/\pi_z.
\]
The telegraph/XOR case reduces to two Bernoulli rows per noise state and to the four terms in `phib.py:30`. The finite-volume numbers are not a certificate. Steering makes \(B\)'s distribution depend on the policy.

Check of C6. Given the history \(H\), \(A\perp Z\mid H\), so \(P(Z=z,A=a)=E[\kappa_a(H) B_z]\). \(B_z\) is \(B\)-measurable, so conditioning on \(B\) replaces \(\kappa_a(H)\) by \(g_a(B)\) without changing the expectation. A secret copy of \(Z\) breaks conditional independence: with no observations, \(B\) is constant and no \(g(B)\) can force \(A=Z\). A length-3 erasure hidden Markov model, with the action equal to the first non-erasure, matched the identity to \(1.1\times 10^{-16}\) (`xreview_code/check_claims.py`).

Check of C7. FLUX-FLOOR says a finite memory on an exogenous world pays at least \(F\) of its own conditional channel, and an action readout cannot raise \(F\) (`theory/flux-floor-2026-12-04/NOTE.md:5`, log-sum). Every secret-free causal memory induces a channel of the form \(q(g)\), so its heat is at least \(F(q(g))\), hence at least the infimum over that set. The inequality is a restriction of the feasible \(q\), not an extra sensor bath. It is not claimed to be attained: a belief-state \(g\) need not be the conditional of any finite fast memory, and even \(F(q)\) is only an infimum under partial observation. If the filter set contains a full-read optimizer, the bound collapses to \(\Phi_X\). That happens for the erasure channel below, and the repo already computes a collapse at fast XOR noise (`NOTE.md:25`, \(\nu=5\)).

Under steering the generator and \(\pi\) depend on the action. A constant action with rates \((1,1)\) has \(\pi_0=\tfrac12\); rates \((5,0.5)\) have \(\pi_0=1/11\). The exogenous \(K\) and \(\pi\) are the wrong data.

Check of C8. Direct sum of \(\pi_z K_{zz'}\mathrm{KL}\) on the product telegraph, with \(0\to 1\) noise rate \(\nu e\) and \(1\to 0\) rate \(\nu(1-e)\), equals
\[
(1-e)r\,\mathrm{KL}(c_0\Vert 1-c_0)+e r\,\mathrm{KL}(c_1\Vert 1-c_1)+(1-e)\nu e\,\mathrm{KL}(c_0\Vert c_1)+e\nu(1-e)\,\mathrm{KL}(c_1\Vert c_0)
\]
to \(2\times 10^{-16}\) at \((c_0,c_1,r,e,\nu)=(0.83,0.61,1,0.2,0.5)\). That is `theory/sensor-price-2026-12-05/phib.py:30` (the citation `:28–35` covers this function). Reflection \(x\mapsto 1-x\), \(a\mapsto 1-a\) preserves \(F\); the midpoint of a random channel and its reflection had \(F=0.190\) against \(0.261\), so convexity can symmetrize. The rows are then Bernoulli in the correctness probability \(c_n\).

The finite-volume density in `phib.py:8–26` and the decimals in `NOTE.md:25` stay numerical. The step does not certify them. `NOTE.md:23` is R2, so the citation `:23–25` is one line wide; `:24–25` and `:43–47` are the passages that actually distinguish Mission 4 and the open finite-\(\nu\) gap.

Novelty. The unrestricted FLUX lower bound is already `NOTE.md:5` of the flux note. The filter restriction is Mission 4's proposal, which `NOTE.md:25` refused to carry. The argument above is the missing lower-bound proof. It does not promote the decimals.

### C10. Snapshot channel does not fix physical heat (STEP.md:13)

Restated. A three-state ring, independent of \(X\), with clockwise rate \(\nu a\) and counterclockwise rate \(\nu b\), has uniform snapshot \(1/3\) for every \(a,b>0\). At \(a+b=2\) the exit rate is \(2\nu\) in every case. Stationary ring entropy production is \(\nu(a-b)\log(a/b)\). A constant memory and a reversible independent world attain it. No design gets under it. So \((a,b)=(1,1)\) and \((3/2,1/2)\) have different minimal totals at the same \(w\) and the same \(\nu\).

Check. The ring generator is circulant, so \(\pi=(1/3,1/3,1/3)\) for any \(a,b>0\). Edge accounting gives exactly \(\nu(a-b)\log(a/b)\). At \(\nu=2.5\): both exit rates are \(5\); entropy production \(0\) at \(a=b=1\), and \(2.5\ln 3=2.746530721670\) at \(a=3/2\), \(b=1/2\), matching a direct 3-state solve to \(4\times 10^{-16}\). Each channel's entropy production is nonnegative, and autonomy fixes the ring fluxes, so the total is at least the ring's value. Equality is the product of a reversible idle world and a memory that never jumps. The parenthetical "log-sum" is the wrong name: log-sum upper-bounds a coarse-grained production. Nonnegativity plus autonomy is the proof. The result is not a counterexample to a fully specified reset generator, and it is not a counterexample to the fast-limit theorem, which assumes reversible sensor relaxation. This ring is reversible only for \(a=b\).

Novelty. Not in the repo. It is the concrete reason the fast-channel convention (`theory/sensor-price-2026-12-05/NOTE.md:13–17`) is a different functional from physical sensor heat.

### C11–C13. Which fast limit, and the infimum (STEP.md:15–23)

Restated. World jumps keep the physical sensor state \(y\), and \(y\) relaxes reversibly at rate \(\nu R^x\) to a strictly positive \(w_x\). The memory rates \(k^y\) stay fixed as \(\nu\to\infty\), slow channels in use are bidirectional, and the action is a function of the memory state. Then
\[
\sigma_{\mathrm{physical}}\to\sigma_{\mathrm{fast,resolved}}+\sum_{x,i,\,x'\neq x}p_{xi}L^{a_i}_{xx'}\,\mathrm{KL}(w_x\Vert w_{x'}),
\]
with \(p\) stationary for the \(w\)-averaged design. The correction is not claimed for the XOR embedding, where a world flip holds the noise bit and changes \(y=x\oplus n\). Sensor-edge entropy production vanishes; sensor reservoir heat is not asserted to vanish. On a compact family of fixed-size, fixed-support slow rates, with uniform ergodicity and margins bounded away from zero, the convergence is uniform. A strict loss cap needs a recovery sequence. Neither that nor compactness is free for size-free ladders. Pointwise convergence does not pass inside an infimum.

Check of the expansion. On each fibre the fast block is \(\nu R^x\). Irreducibility makes \(R^x\) invertible on signed measures of mass zero, with kernel spanned by \(w_x\). The slow drive is \(O(1)\) for probabilities and for rates in a bounded set, so the off-equilibrium piece is \(O(1/\nu)\). Any limit point is invariant under \(R^x\), hence factors as \(p_{xi}w_{xy}\). Summing out \(y\) sends the marginal to the unique stationary distribution of the averaged chain. World-edge entropy production picks up an extra \(\log(w_{xy}/w_{x'y})\) because the jump keeps \(y\); summing the two orientations produces exactly one \(\mathrm{KL}(w_x\Vert w_{x'})\) per ordered world edge. Memory edges stay resolved by \(y\). Sensor affinity is \(O(1/\nu)\) and the net sensor current is \(O(1)\), so sensor-edge entropy production is \(O(1/\nu)\).

Blind reversible sensor, \(e=0.2\), world rate \(r=1\), solved in closed form: total entropy production equals sensor heat,
\[
r(1-2e)\log\frac{1-e}{e}\cdot\frac{\nu}{\nu+2r},
\]
and the limit is \(r\,\mathrm{KL}(w_0\Vert w_1)=0.8317766167\). A 4-state matrix at \(\nu=37\) matched the closed form to \(10^{-12}\). Sensor-edge entropy production at \(\nu=10^4\) is \(2.25\times 10^{-4}\); sensor heat is \(0.831610\), not small.

With memory and unequal conditionals \(w_0=(0.8,0.2)\), \(w_1=(0.3,0.7)\), the error against the displayed formula was \(-0.3468,-0.04510,-0.004649,-0.0004663\) at \(\nu=5,50,500,5000\). Resolved memory entropy production and the split \(\sigma_{\mathrm{world}}+\mathrm{KL}\) each matched their partial sums.

Direction. On a two-state world the two orientations carry the same stationary flux, so \(\mathrm{KL}(w\Vert w')\) and \(\mathrm{KL}(w'\Vert w)\) are not separable. On a driven three-cycle with
\[
L=\begin{pmatrix}0&2&0.3\\0.3&0&2\\2&0.3&0\end{pmatrix},
\]
the two sums differ: \(1.21819612\) against \(1.22576674\). At \(\nu=2\times 10^4\) the error to the stated orientation was \(-1.7\times 10^{-4}\); the swapped orientation was still off by \(-7.7\times 10^{-3}\), the constant gap. Sensor heat approached \(1.218\), not \(0\).

XOR control. The product of two reversible telegraphs has total entropy production \(7.6\times 10^{-16}\). Copying the binary-symmetric surcharge would add \(0.831777\). The embedding hypothesis "the world jump keeps \(y\)" is false for \(y=x\oplus n\).

Uniformity. The block inverse of each fixed \(R^x\) is fixed. On a finite set of generators with a uniform spectral gap the averaged group inverse is uniformly bounded, so the \(O(1/\nu)\) is uniform. Strict positivity of \(w\) and a floor on averaged masses keep slow fluxes off zero for large \(\nu\), and entropy production is then uniformly continuous. A \(3^4\) grid of memory rates in \(\{0.3,1.2,2.5\}\), at a non-symmetric \(w\), had max entropy-production error \(0.270\) at \(\nu=20\) and \(0.0300\) at \(\nu=200\); \(\nu\|\delta\|_1\) stayed near \(1.7\)–\(1.9\).

The counterexample is right. For each fixed \(k\), \(f_n(k)=1_{\{k\neq n\}}\) is eventually \(1\), so \(\lim_n f_n\equiv 1\) and \(\inf\lim f_n=1\), while \(\inf_k f_n=0\). Checked on \(n,k\le 7\).

A loss cap that is tight at the limit can be missed by \(O(1/\nu)\). Repairing it is a constraint qualification. Size-free ladders let the support and the rates leave every compact set, so the fixed-design limit does not move the infimum by itself.

### C14–C15. No universal strict premium (STEP.md:25)

Restated. The erasure channel has revealing columns \((1-e)e_x\) and one flat column \(e\mathbf 1\). The erasure symbol is uninformative. The cone of the columns is still the nonnegative orthant, so the fast-channel value equals the full-read floor. Concretely, drop erasures and multiply the revealing weights by \(1/(1-e)\). At finite speed, an irrelevant independent factor \(U\) with its own noisy sensor does not raise the memory-heat floor of a loss that ignores \(U\). The repo's finite-\(\nu\) XOR fixture is not thereby given a sharp premium uniform in the memory graph.

Check of the cone. The revealing columns are positive multiples of the basis, so they already span the orthant. Scaling a column by \(1-e\) scales both the current \(k\) and the heat \(h\) by \(1-e\); dividing the arc weight by \(1-e\) restores \(vk\) and \(vh\). Numerically, weight \(3\) on \(e_0\) and weight \(3/0.8\) on \(0.8\,e_0\) gave the same current \((2.97,0,0)\) and the same heat \(1.57596591\). Step 01's cone theorem then returns the full-read value. Uncertainty of the erasure symbol does not shrink that cone.

Check of \((X,U)\). Independent coordinates: \(U\)-edges contribute nonnegative KL, and the \(X\)-edges log-sum down to \(F_X\) of the \(U\)-averaged channel. A channel that actually depended on \(U\) gave \(F_{\mathrm{joint}}=0.65855508>F_X(\rho)=0.43782978\). The channel that ignored \(U\) gave equality at \(0.83177662\). Reading \(X\) and ignoring \(U\) is admissible when \(X\) is revealed, and fast full read of \(X\) approaches \(\Phi_X\). An imperfect look at an irrelevant coordinate is not a strict premium. This does not touch the repo's nondegenerate XOR task, whose sensor confuses the coordinate that enters the loss. The step says that case is not an evaluated uniform premium, in line with `NOTE.md:43–47`.

### C16. Lean

`Transport.lean` proves `merge_rate_pairs`, `atom_traffic`, `split_column`, and the two-level KL chain rule `path_chain`. `Certificates.lean` proves the two-bit tariff arithmetic, `aggregate_price`, `cancel_potential`, and `tilt_variance`. All eight typecheck. The tariff pair is the framing's minutes-versus-dollars obstruction (`ledger 0 1 0=(1/4,1,1)`, `ledger 0 0 1=(0,2,3)`, and no single \(r\) with \(r=1\) and \(2r=3\)). It is not a theorem of `STEP.md`.

`Certificates.lean:6–8` says the CTMC interpolation, realizability, and the information chain rule are not formalized. Nothing in either file states the filter bound, the ring, the fast limit, or the erasure cone. Those six theorems remain UNPROVED in Lean. The lemmas that do compile are the right algebraic ingredients for the transport bookkeeping, not a certificate of the limit or the converse.

## What was not claimed, and is still open

The step already declines a closed form, a certified \(\Phi^B\), attainment of every filter rule, and a graph-uniform finite-\(\nu\) XOR premium. Those declines match `theory/sensor-price-2026-12-05/NOTE.md:43–47`. Separately, this note does not derive a price per bit in a non-thermal currency, and it does not fold layers or swarms.

Spend: no separate paid call from this review. Model cost is unmetered here, as in the step.
