*Imported review record; wording adapted to the repo vocabulary (process/VOCABULARY.md), otherwise verbatim. Line numbers it cites refer to the files it reviewed.*

# XREVIEW — Step 08 (measurable and infinite limits), Round 2

Hostile referee review of `TARGET/STEP.md` (revised 5 Dec 16:02 ET) against `TARGET/PRIOR_XREVIEW.md`. Fresh main in this tree is `c8bc60e`. Logarithms in the heat bounds are natural, matching `theory/CONTINUOUS_A6_2026-11-23.md:43`.

Status: finished

## Rating

The fix pass answers every first-round objection. The essential-supremum multiplier is proved, not merely cited: on each reading the interpolated heat, learning current and state potential satisfy an identity whose integrand is a square at \(C=\coth^2(R/4)\), the \(\theta\)-integral is taken before the \(y\)-integral, and marginal stationarity removes the potential. A short binary edge realizes that constant from above; multiplying it by \(1.02\) makes the gap negative. The Borel representation, the countable-prefix interchange and the compactness counterexample stand. The finite-divergence chain rule is the one already in `theory/CONTINUOUS_A6_2026-11-23.md:26`. Lean typechecks and proves only the finite lemmas the note names. This step does not close `README.md:18`.

## First-round objections

| Prior objection | Where it stands |
|---|---|
| C5 UNPROVED: the edge inequality was not in the note (`PRIOR_XREVIEW.md:62–64,170`) | Answered. Lines 21–28 state and prove it. Accepted below. |
| C6 KNOWN: finite-divergence chain rule (`PRIOR_XREVIEW.md:66–72`) | Answered. Line 30 credits `CONTINUOUS_A6:26–28`. Line 26 is the carry of the chain rule and data processing, and the refusal of \(I=\infty\) as a real coordinate; line 28 is stock versus flow. |
| C12 UNPROVED: Lean does not prove the four theorems (`PRIOR_XREVIEW.md:120–130`) | Answered by narrowing the claim. Line 30 now says the opposite of an overclaim. The narrowed claim is true. |

## Ratings

| ID | Claim (STEP.md) | Rating |
|---|---|---|
| C1 | Borel fast observation: \(0\le w_x\le\|X\|\), \(V\)-representation, converse rates (L3–5) | CORRECT |
| C2 | Conditional Jensen; \(u\ln u\ge -1/e\); \(-\ln u\ge 1-u\); null singletons (L5) | CORRECT |
| C3 | Causal reads, chain rule, Bernoulli loss, timing, charge (L7) | CORRECT BUT KNOWN |
| C4 | Countable-prefix interchange under compactness, continuity, monotonicity (L9–13) | CORRECT |
| C5 | Without that compactness the interchange is false; non-monotone objectives excluded (L15) | CORRECT |
| C6 | \(s_M\ge\coth^2(R/4)\,l_X\); a minimizing center exists (L21) | CORRECT |
| C7 | Interpolation identity, Cauchy–Schwarz, discriminant (L24–28) | CORRECT |
| C8 | Integrate \(\theta\) then \(y\); potential cancels; \(R=0\) is blind; infinite range gives only \(C=1\) (L21, L28) | CORRECT |
| C9 | Dependency citations, including the known chain rule (L30) | CORRECT |
| C10 | Lean covers only the named finite lemmas (L30) | CORRECT |
| C11 | Fix-pass summary (L35) | CORRECT |

\(s_M\) is not redefined in this note. In the identity it is the sum, over memory edges, of \(\int j_0\log(a/b)\,d\xi\): resolved memory heat in the same convention as the binary edge heat. \(l_X\) is the sum of \(\int\sum_x J_x\log(q_{jx}/q_{ix})\,d\xi\) as written on line 21.

## C1–C2 — representation (L3–5)

For every Borel \(A\), \(\sum_x W_x(A)=\|X\|\xi(A)\) and \(W_x(A)\ge 0\), so \(0\le dW_x/d\xi\le\|X\|\) \(\xi\)-a.e. The world is finite, and that is used.

On an active reading, \(u=m_i a/(m_j b)\) and \(V=m_j b\,\xi\otimes\delta_u\) give
\[
\int w\odot(uq_i-q_j)\,dV=\int w\odot(m_i a q_i-m_j b q_j)\,d\xi,
\]
and \(\log(a/b)=\log u+\log(m_j/m_i)\), so the heat and the adjusted heat differ by the marginal potential \(\log(m_j/m_i)\) times the net current. The converse uses a standard-Borel disintegration: \(\int(1+u)\,dV<\infty\) and a \(y\)-marginal absolutely continuous with respect to \(\xi\) produce finite paired rates \(a=(d\alpha/d\xi)/m_i\), \(b=(d\beta/d\xi)/m_j\). Support in \(u\in(0,\infty)\) forces \(\{a>0\}=\{b>0\}\) up to null sets. A \(\xi\)-null change of a rate does not change either marginal. One-sided rates are outside the stated domain.

Both \(u\mapsto u\ln u\) and \(u\mapsto -\ln u\) are convex on \((0,\infty)\), and the weights \(w\cdot q_i\), \(w\cdot q_j\) do not depend on \(u\). Conditioning on \(y\) and replacing \(u\) by its mean keeps the current and does not raise adjusted heat. The negative parts are dominated by the traffic hypothesis: \(\min u\ln u=-1/e\) and \(-\ln u\ge 1-u\). On a log-spaced grid, \(\min u\ln u=-0.36787924\) against \(-1/e=-0.36787944\), and \(-\ln u-(1-u)\) stays nonnegative. These constants are for \(\ln\), not \(\log_2\).

## C3 — causal reads (L7) — CORRECT BUT KNOWN

`theory/CONTINUOUS_A6_2026-11-23.md:26` already records that, at finite mutual information on standard Borel spaces, the chain rule and the data-processing inequality carry. Line 28 says this stock is not a net flow. Lines 13, 38, 69 and 87 are the stock identification the note cites; each is about finite \(I\) on a standard Borel space, and line 69 records regular conditionals. The finite-divergence sentence is that carry-over.

In the extended reals the same chain rule is \(D(P\|Q)=\sum_t\mathbb E[D(P_t\|Q_t)]\in[0,\infty]\) when regular conditionals exist. One infinite summand makes both sides infinite, so a finite lower bound is not in play. The note does not put \(I=\infty\) into an A6 coordinate. A path segment delivered at a deadline is one standard Borel port. A finite schedule of such ports is what the chain rule covers. Progressive continuous-time feedback is excluded in the same sentence. A timing transcript that drops no-event intervals is a different channel; no formula for it is claimed.

The Bernoulli sentence is data processing through the kernel that emits 1 with probability \(\ell\in[0,1]\). The charge sentence is \(\sum I_t\le K\sum c_t\) when every conditional information-per-cost ratio is at most a finite \(K\). Both are correct, and neither is a new entropy theorem.

## C4 — countable prefix (L9–13)

Let \(m_n=\inf_{R_n\le\epsilon}J_n\) and \(M=\sup_n m_n\), with \(\inf\emptyset=+\infty\).

If \(R_\infty(u)\le\epsilon\), then \(R_n(u)\le\epsilon\) and \(J_n(u)\le J_\infty(u)\) for every \(n\), so \(M\le\inf_{R_\infty\le\epsilon}J_\infty\). No topology is used. If \(M=\infty\) the two sides agree. If \(M<\infty\), each \(\{R_n\le\epsilon\}\) is nonempty and closed, a continuous \(J_n\) attains \(m_n\le M\), and
\[
K_n=\{u:R_n(u)\le\epsilon,\ J_n(u)\le M\}
\]
is nonempty and closed. Monotonicity gives \(K_{n+1}\subset K_n\). A nested sequence of nonempty closed sets in a compact space has a point of every \(K_n\). That point is infinite-horizon feasible and costs at most \(M\). The hypotheses that every optimized prefix extends into \(\mathcal U\), and that \(J_n,R_n\) are continuous and nondecreasing, are necessary for this argument and are stated.

A countable product of finite menus is compact and metrizable; a countable product of simplices is compact by Tychonoff. Finite-prefix path sums on finite menus are locally constant. Discounted or cumulative nonnegative spend is nondecreasing in the horizon. The weak topology on Borel probabilities on a compact metrizable plan space is compact, and cylinder probabilities of finite discrete factors are continuous. Unpriced infinite speed is not a point of these spaces. The sentence about nested organizations is this horizon interchange. It is not Theorem N (`theory/nesting-2026-11-28/NESTING.md:39`), which is a finite-hierarchy potential identity, and it is not the Laplace remark at `NESTING.md:55`.

Witness, recomputed directly. Weights \(2^{-k}\) and targets \((k-1)\bmod 2\): odd-index mass \(2/3\), even-index mass \(1/3\), best shared action \(1/3\), infinite value \((2/3)(1/9)+(1/3)(4/9)=2/9\). Their script’s prefix value at \(n=32\) is \(0.2222222222\).

## C5 — counterexample (L15)

Policies are finite positive integers \(k\), failure at time \(k\), unit loss. For horizon \(n\), the choice \(k=n+1\) has prefix loss 0, so every prefix infimum is 0. Every probability on the finite integers fails almost surely, so the infinite infimum is 1. The sets \(\{k\ge n\}\) are closed and nonempty in the discrete topology and have empty intersection. Adding a “never fail” point is a different technology. A non-monotone terminal loss, a signed net heat, or a time average is excluded by the monotonicity hypothesis; the note does not claim an interchange for those.

## C6–C8 — multiplier (L21–28)

### Constant

For \(C=\coth^2(R/4)\) and \(x=R/4\),
\[
(C-1)\sinh(R/2)=\mathrm{csch}^2 x\cdot\sinh(2x)=2\coth x=2\sqrt C.
\]
The residual of this identity at \(R\in\{0.05,0.3,1,2,6,12\}\) is at most \(6\times 10^{-14}\). As \(R\to\infty\), \(C\downarrow 1\). For finite \(R>0\), \(C>1\).

### Identity

At a fixed reading, \(M_x=(1-\theta)ap_{xi}+\theta bp_{xj}\), \(k_x=M'_x/M_x\), \(j_0=-\sum w_x M'_x\), \(u\propto wM\), \(q\propto M\), \(v\propto e^g M\). Then \(J_x=j_0 u_x-Tu_x(k_x-\mathbb E_u k)\) and
\[
I_y=\sum_x J_x\Delta\log q_x=\int_0^1\big(j_0(\mathbb E_u k-\mathbb E_q k)-T\mathrm{Var}_u k\big)\,d\theta.
\]
With \(G(q)=-(C-1)\log(e^g\cdot q)\) and \(m\) the endpoint memory mass,
\[
j_0\log\frac{a}{b}-CI_y-j_0\Delta(\log m+G(q))
=\int_0^1\Big(\frac{j_0^2}{T}+(C-1)j_0(\mathbb E_v k-\mathbb E_u k)+CT\mathrm{Var}_u k\Big)\,d\theta.
\]
The gauge term differentiates to \((C-1)(\mathbb E_q k-\mathbb E_v k)\) because \(v\propto e^g q\). Endpoint evaluation on 110 random readings with \(\|X\|\in\{2,3,4\}\) matched the 80-node Gauss–Legendre integral to \(1.5\times 10^{-11}\). One deliberately ill-conditioned reading (a joint mass \(4\times 10^{-6}\), integrand peaks of size \(10^4\)) disagreed by \(0.31\) at 80 nodes and by \(2\times 10^{-4}\) at 400 nodes, closing onto the endpoint value. That is quadrature, not a sign error.

### Discriminant

\(r_x=e^{g_x}/w_x\), so \(v_x=(r_x/\bar r)u_x\) and \(\mathbb E_v k-\mathbb E_u k=\mathrm{Cov}_u(r,k)/\bar r\). Cauchy–Schwarz and \(\mathrm{Var}\,r\le(H-\bar r)(\bar r-L)\) give
\[
|\mathbb E_v k-\mathbb E_u k|\le\sqrt{\mathrm{Var}_u k}\,\frac{H-L}{2\sqrt{HL}}.
\]
The elementary identity \((H-L)^2 t^2-4HL(H-t)(t-L)=((H+L)t-2HL)^2\) is what “squaring \((H+L)\bar r-2HL\)” refers to; equality holds at the harmonic mean. If \(H/L\le e^R\), then \((H-L)/(2\sqrt{HL})\le\sinh(R/2)\). On the random sweep the ratio of \(|\mathbb E_v k-\mathbb E_u k|\) to that bound reached \(0.9999998\) and never exceeded 1. The cross term is then at most \(2\sqrt C\,|j_0|\sqrt{\mathrm{Var}_u k}\), and the integrand dominates \((|j_0|/\sqrt T-\sqrt{CT\mathrm{Var}_u k})^2\). For \(C=1\) the cross term is absent and no range is used. Every tested sharp-\(C\) integrand was nonnegative.

### Sharpness of this \(C\), not a looser stand-in

Two extreme readings, \(h_*=0.35\), \(\Lambda=R=0.8\), \(C=\coth^2(0.2)=25.6693165\), equal memory masses, edge of log-odds width \(\delta\) through \(z=-h_*\), traffic saturating the discriminant. Net marginal current is \(0\) to \(10^{-14}\).

| \(\delta\) | \(H/I\) | slack at \(C\) | slack at \(1.02C\) |
|---|---|---|---|
| \(10^{-2}\) | 25.67445 | \(1.0\times 10^{-5}\) | \(-1.0\times 10^{-3}\) |
| \(10^{-3}\) | 25.66937 | \(1.0\times 10^{-8}\) | \(-1.0\times 10^{-4}\) |

The ratio approaches the stated constant from above. A two-percent larger constant is false on this edge. The same \(R\) is the binary half-range: after the optimal gauge, \(\mathrm{ess\,sup}|h_y-h_*|=\Lambda\), and \(\mathrm{osc}\) of the two centered log-weights is that number, not \(2\Lambda\).

### Minimizer, blind sensor, infinite range

Adding a constant to \(g\) does not change \(\mathrm{osc}_x(\log w_x-g_x)\). With \(g_1=0\), a finite center \(g^0\), and \(F(g)\le M\),
\[
\mathrm{osc}(g-g^0)\le M+F(g^0),
\]
because oscillation is subadditive and \(f\le\mathrm{ess\,sup}\,f\) almost everywhere. Thus the sublevel is closed and bounded in \(\mathbb R^{\|X\|-1}\). \(F\) is Lipschitz for the sup norm with constant 2: on random shifts the observed ratio reached \(1.96\) and not \(2\). A minimizer exists whenever \(R\in(0,\infty)\).

If \(R=0\), then \(w_x(y)=e^{g_x}c(y)\) almost everywhere. Each \(W_x\) is a probability, so \(\int w_x\,d\xi=1\) forces \(g\) constant and \(W_x=\xi\). The sensor is blind. The note does not turn that into an infinite multiplier. If no finite center exists, the \(C=1\) square still gives \(s_M\ge l_X\), and the note claims nothing sharper.

### Integration and steering

On the positive-posterior, paired-rate set, \(M_x(\theta)\) stays positive, so \(k_x\) is an ordinary derivative at that reading. The \(\theta\)-integral is one-dimensional calculus. The resulting endpoint inequality is integrated in \(y\). There is no interchange of a signed interior derivative. \(J_x\) is absolutely integrable because \(a\) and \(b\) are integrable under the traffic hypothesis and \(w_x\le\|X\|\); \(\log(q_{jx}/q_{ix})\) is finite because occupied posteriors are positive and \(\|X\|\) is finite. Resolved heat is absolutely integrable by the weighted \(|\log u|\) hypothesis plus that current. Inactive readings are omitted. \(\Delta(\log m+G)\) depends on the two memory states only, so
\[
\int(H_y-CI_y)\,d\xi\ge J_{ij}(\Phi_j-\Phi_i).
\]
Summing a divergence-free memory current against a state function gives zero. World jumps do not move the memory, so steering does not enter the estimate. A three-cycle with net current \(0.15\) on each edge had potential sum \(0\) (to \(10^{-16}\)) and positive edge gaps.

The fix-pass sensor was recomputed independently of `TARGET/code/check_fixpass.py`. Rows integrate to 1, \(R=\ln 4\), and \(\coth(\ln 2/2)=3\), so \(C=9\). Heat \(5.5591398785\), flow \(0.1157547790\), gap at \(C=9\) equal to \(4.51734687\). Their script prints the same figures. Flow is positive.

No `coth` multiplier appears in the repository outside this step’s target files and an unrelated clock variance in `records/notes/rnd-2026-11-26/stepback/STEPBACK.md:66`.

## C9 — citations (L30)

`STEP_01` and `STEP_02` are not in this tree; the inequalities those lines name are the ones proved here and checked above. `CONTINUOUS_A6:26–28` is the right attribution, as in C3. The cut comparison is an application of that chain rule, not a new characterization of Shannon entropy.

## C10 — Lean (L30)

`lake env lean` on `xreview_code/print_axioms.lean`, from `TARGET/lean_work_link`, accepted the imports. Every cited theorem depends only on `propext`, `Classical.choice` and `Quot.sound`. No `sorryAx`.

| Theorem | File lines | What it is | STEP lines it touches |
|---|---|---|---|
| `atom_traffic` | `Transport.lean:29–31` | one scalar traffic identity | algebra inside L5, not the measure \(V\) |
| `split_column` | `Transport.lean:35–40` | finite column splits linearly | finite analogue of the ray merge in L5 |
| `path_chain` | `Transport.lean:44–60` | KL chain on a positive finite two-level tree | finite analogue of L7; no standard Borel object, no infinite term |
| `aggregate_price` | `Certificates.lean:31–35` | \(\sum I_i\le K\sum c_i\) | the finite sum in the charge sentence of L7 |
| `cancel_potential` | `Certificates.lean:38–46` | in/out balance removes one potential | finite graph form of the cancellation at the end of L28 |
| `tilt_square`, `tilt_variance` | `Certificates.lean:50–70` | \(4ab\,\mathrm{Var}\le(b-a)^2 t^2\) on a finite weighted set | the variance step in L28; not Cauchy–Schwarz and not the multiplier |

The cited ranges `Transport.lean:28–40,44–60` and `Certificates.lean:30–46,50–70` match these theorems and do not match any other. `merge_rate_pairs` (`Transport.lean:9–26`) and `tariff_converse` (`Certificates.lean:13–17`) sit outside those ranges; both are finite and use the same three axioms. Nothing in either file is a measurable disintegration, an essential-range multiplier, or an infinite-prefix theorem. `Gap.lean`, `BlindConverse.lean` and `TwoBitPrice.lean` are not cited by `STEP.md`.

## C11 — scripts

Rerun, no mismatch with the printed output or with `PRIOR_XREVIEW.md:136–150`:

- `python3 -B TARGET/code/check_fixpass.py` → `PASS`. Continuous witness as in C6. At one bit the unmixed/mixed costs are \(2\) against \(1.0\), and \(2\) against \(1.5\). At zero error the information price is \(1\) and the true least charge is \(3\).
- `python3 -B TARGET/code/check_limits.py` → `PASS`. Atomic LP optimum = realized heat = `2.21915956`. Priced BSC prior `0.34736195`, units/bit `3.47605550`. Sensor rates `[2.5, 1.5]`. EP `0.54772662 / 0.27898847 / 0.26873815`. Ruin by horizon 2: `0.60141635`. Nested prefix at \(n=32\): `0.2222222222` against \(2/9\).
- `python3 -B TARGET/code/check.py` → `PASS`. 84 designs, transport residual `7.11e-15`, corrected edge minimum `0.000320`, raw edge minimum `-0.580638`, causal path KL = port sum = `0.649597873` bits, tariff list ending at `(2, 3)`.

These are finite or quadrature witnesses. The measurable proof is the argument in C6–C8, not these scripts.

## Scope that this step does not close

`README.md:18` still lists a memory-heat floor under steering, a lower bound above the full-read floor for every noisy sensor, and a derived price above the cell. Line 21 is a fast, memoryless, finite-world, finite-memory bound under positive posteriors and paired rates. It is not that list. Continuous-time progressive feedback remains outside line 7.

## Spend

No paid call. Incremental spend \(0\).
