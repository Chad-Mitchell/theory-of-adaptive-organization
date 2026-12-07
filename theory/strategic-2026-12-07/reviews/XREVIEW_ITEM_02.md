# XREVIEW — ITEM_02 cycling (what cycles measure)

Hostile referee pass. Fields: game theory, decision theory, information theory, convex analysis, stochastic thermodynamics, Lean 4.

Status: finished

Outcome: **PASS WITH FIXES**

Scope: `TARGET/ITEM.md`. `TARGET/prior/` was not re-reviewed. `TARGET/lean/` contains no `.lean` files. `repo/` is main `44b4885`.

The theorems that are actually new here — the active-path total-variation bound, the weak-influence bound, the finite staircase, and the read contest — check out. The zero tests for current, the matching-pennies calibration, and the gain-two runaway are correct and already in the repo or in the cited papers. Three labeling fixes are listed at the end. No Friston or Beer. No CT29, CT31, CT32, U3, SWARM-*, or NEST-* row is restated as a new theorem.

## Per-claim table

| ID | Line | Label in ITEM | Claim (short) | Rating |
|---|---:|---|---|---|
| S1 | 5 | PROVED | Loop vs reverse detects directional bias | CORRECT BUT KNOWN |
| S2 | 6 | PROVED | Shared-cost changes sum to 0 on a round trip | CORRECT BUT KNOWN |
| S3 | 7 | PROVED | Harmonic part detects exactly whether a steady current flows | CORRECT BUT KNOWN |
| S4 | 8 | KNOWN-IN-REPO | Matching pennies: uniform designs, directed traffic | CORRECT BUT KNOWN |
| S5 | 9 | PROVED | Realized-opponent saving is 1/2 per party | CORRECT BUT KNOWN |
| S6 | 10 | PROVED-IN-CLASS | Weak influence ⇒ frequencies near the reference | CORRECT |
| S7 | 11 | COUNTEREXAMPLE | Small biases can pile up without that control | CORRECT |
| S8 | 12 | COUNTEREXAMPLE | Spending can hit the cap with zero current | CORRECT |
| S9 | 13 | COUNTEREXAMPLE | Both pay to read; joint cancellation would save | CORRECT |
| S10 | 14 | PROVED | Traffic, spending, and regret answer three questions | CORRECT |
| C1 | 19 | KNOWN-IN-REPO; FULLY GENERAL | CA1 rate-ratio model | CORRECT BUT KNOWN |
| C2 | 21 | KNOWN; FULLY GENERAL | Candogan decomposition and the fiber isometry | CORRECT BUT KNOWN |
| C3 | 28 | PROVED; FULLY GENERAL | Explicit potential / harmonic / nonstrategic split | CORRECT BUT KNOWN |
| C4 | 34 | PROVED; FULLY GENERAL | Affinity, entropy production, three zero-tests | CORRECT BUT KNOWN |
| C5 | 46 | KNOWN-IN-REPO/PROVED; RESTRICTS | F1: A=4β, uniform π, regret 1/2, I=(q_d−q_u)/4, σ=4βI | CORRECT BUT KNOWN |
| C6 | 48 | NUMERICALLY CHECKED; RESTRICTS | Moran and heat-bath clocks | CORRECT |
| C7 | 52 | PROVED-IN-CLASS / COUNTEREXAMPLE | Answer to NESTING.md:174 | CORRECT |
| C8 | 54 | FULLY GENERAL | Benchmark, ε, TV definitions | CORRECT |
| C9 | 57 | PROVED; FULLY GENERAL | Path-norm TV bound | CORRECT |
| C10 | 64 | PROVED-IN-CLASS; RESTRICTS | Weak-influence TV bound | CORRECT |
| C11 | 73 | PROVED; FULLY GENERAL | Distance-to-cost translation | CORRECT |
| C12 | 80 | COUNTEREXAMPLE; RESTRICTS witness | No absolute cost from H alone | CORRECT |
| C13 | 82 | COUNTEREXAMPLE; RESTRICTS witness | No menu-size-free TV modulus in ε | CORRECT |
| C14 | 97 | COUNTEREXAMPLE; RESTRICTS | Cycling need not escalate (F1) | CORRECT BUT KNOWN |
| C15 | 99 | COUNTEREXAMPLE; RESTRICTS | Escalation need not cycle (gain-two) | CORRECT |
| C16 | 107 | COUNTEREXAMPLE; RESTRICTS | Costly stalemate can be equilibrium | CORRECT |
| N1 | 116 | NUMERICALLY CHECKED | `c_currents.py` table | CORRECT |
| N2 | 125 | NUMERICALLY CHECKED | `c_bounds.py` fractions and staircase | CORRECT |
| N3 | 126 | NUMERICALLY CHECKED | `c_arms.py` cap mass, costs, zero current | CORRECT |
| K1 | 130 | KNOWN | Candogan–Menache–Ozdaglar–Parrilo 2011; Schnakenberg 1976 | CORRECT |
| K2 | 131 | KNOWN | Candogan–Ozdaglar–Parrilo 2013; Rebeschini–van Handel 2014 | CORRECT |
| K3 | 132 | KNOWN-IN-REPO | CA1, CA6(a), F1, F3 already in repo; packaging listed | CORRECT |
| F1 | 136 | COUNTEREXAMPLE | “Arms race = harmonic” is the wrong identification | CORRECT |
| F2 | 137 | COUNTEREXAMPLE | Histogram or small per-move bias does not certify near-min | CORRECT |
| F3 | 138 | PROVED-IN-CLASS | F1 window cost and regret equal s/2 | CORRECT BUT KNOWN |
| O1 | 142 | OPEN | Sparse Moran regret, deadlines, which mechanism | CORRECT |

## Side checks

| Check | Status |
|---|---|
| No mention of Friston or Beer in `TARGET/ITEM.md` | Pass |
| Cited commands rerun | Pass; printed numbers match the note |
| Lean (`TARGET/lean/` empty) | No files. No Lean claim in the note. Not machine-checked |
| Novelty vs CLAIM_MAP (CT29, CT31, CT32, U3, SWARM-, NEST-) | Pass; none of those rows is claimed as new |
| FULLY GENERAL / RESTRICTS labels | Accurate inside finite CA1, as the header says |

## Claims

### S1–S3, C1, C4 — zero tests (CORRECT BUT KNOWN)

Restated. On a finite product, one party moves at a time on a connected design graph, both directions positive, and \(q_{xy}/q_{yx}=\exp[-(g_i(y)-g_i(x))]\) with \(g_i=\beta_i J_i\) (ITEM.md:19). For a closed active walk, \(A(C)=-\sum Dg=-\sum H\) (ITEM.md:34–37). Stationary entropy production is \(\sigma=\sum I_{xy}\log(\pi_x q_{xy}/\pi_y q_{yx})=-\sum I_{xy} H(x,y)\), and \(\sigma=0\) if and only if every active edge is balanced (ITEM.md:39–44). The three zeros \(H=0\), all affinities zero, and detailed balance are equivalent (ITEM.md:44).

Checked. The rate ratio is CA1 (`theory/COADAPTATION.md:43–55`). The cycle sum of a gradient vanishes, so only \(H\) remains; that is the definition of the projection in C3. Each summand \(I\log(\pi q/\pi q)\) is nonnegative for positive rates and vanishes only when forward and reverse traffic match, so \(\sigma=0\) if and only if detailed balance. Kirchhoff’s distribution \(\sum_y I_{xy}=0\) rules out both \(d\log\pi\) and \(d\Psi\), which gives \(\sigma=-\sum I H\). This is Schnakenberg’s edge form (citation checked below). If \(H=0\), then \(\mu\propto e^{-\Psi}\) is reversible. If every active affinity vanishes, \(Dg\) is a gradient on the active graph; every own-action fiber is connected because the design graph is, so the same differences hold on every full comparison and the residual \(H\) is zero. Detailed balance makes affinities telescope. Scaling every clock by ten leaves ratios and \(H\) fixed and multiplies \(I\) and \(\sigma\) by ten, so \(H\) detects whether current flows and not its size. That is exactly S3, and it is CA1 plus the Candogan residual, not a new criterion.

`FULLY GENERAL` here means finite CA1. That matches the header. It does not extend to simultaneous revision.

### C2, C3 — decomposition (CORRECT BUT KNOWN)

Restated. The full unilateral comparison graph carries \(\langle F,G\rangle_E=\tfrac12\sum_x\sum_{y\sim x} F(x,y)G(x,y)\). On a fiber of \(m\) actions the unordered pair-difference sum equals \(m\sum_a(g_a-\bar g)(k_a-\bar k)\), so \(D\) is an isometry on fiber-centered games for the inner product \(\sum_i m_i\sum_x g_i k_i\) (ITEM.md:21–26). The least-squares projection onto gradients, fixed by \(\sum\Psi=0\), splits \(g_i=P_i\Psi+h_i+n_i\) with \(n_i\) independent of \(x_i\), \(H\perp d\psi\), and \(\sum_y H(x,y)=0\). Triangles lie inside one fiber, so \(H\) is an own-cost difference there. On a sparse active graph one restricts this \(H\) and does not reproject (ITEM.md:28–32).

Checked. The fiber identity is the standard expansion \(\sum_{a,b}(g_a-g_b)(k_a-k_b)=2m\sum(g-\bar g)(k-\bar k)\); the factor \(\tfrac12\) leaves \(m\sum(g-\bar g)(k-\bar k)\). An exact fraction check for \(m=5\) matched. Summation by parts gives \(\langle H,d\psi\rangle=-\sum_x\psi(x)\sum_{y\sim x}H(x,y)\), so orthogonality to all gradients is zero divergence on the full graph. A triangle cannot change two coordinates, because those profiles would differ in two places and would not be neighbors. Centering rules out the nonstrategic summand. The three subspaces are Candogan, Menache, Ozdaglar, and Parrilo (2011). The \(\beta_i\)-scaling is the right CA1 input and is stated as such. The sparse-graph warning is correct: a partial edge set need not keep zero divergence. It is not a separate theorem in the repo. `FULLY GENERAL` for finite products with the full comparison graph is accurate.

### C5, S4, S5, C6, N1, C14, F3 — matching pennies (CORRECT BUT KNOWN, except the clock arithmetic)

Restated. \(J_1=\mathbf 1[x_1\neq x_2]\), \(J_2=1-J_1\), equal \(\beta\), equal clocks. Around \(00\to01\to11\to10\to00\) each forward step cuts that mover’s cost by 1, outgoing differences cancel, \(A=4\beta\), \(\mu=\pi=\) uniform, realized regret is \(1/2\), and \(I=(q_d-q_u)/4\), \(\sigma=4\beta I\) (ITEM.md:46). Moran: \(N=10\), \(\alpha=\beta/9\), \(q_d=(1-e^{-\alpha})/(1-e^{-N\alpha})\), \(q_u=e^{-\beta}q_d\), currents \(0.025,0.106,0.223\) at \(\beta=1,5,20\). Binary unit-clock heat bath: \(I=\tfrac14\tanh(\beta/2)\) (ITEM.md:48). The table is ITEM.md:119–123.

Checked. This is F1 (`theory/COADAPTATION.md:249`), including the three quoted currents and \(\mathbb E[J_i]=\tfrac12\) with best-reply cost 0. Against a fair mixed rival every pure action costs \(1/2\), so the ex ante gain is 0; the \(1/2\) is realized-opponent regret. The same sentence is already in `TARGET/prior/ITEM_01_transfer.md:88`. Uniformity holds whenever every state has the same downhill rate and the same uphill rate, at every \(\beta>0\). The four-edge sum gives \(\sigma=4\beta I\).

The Moran formula is the Sella–Hirsh fixation probability. With relative fitness \(e^{\alpha}\) and \(\beta=\alpha(N-1)\), the uphill fixation is \(e^{-\beta}\) times the downhill one. That is exactly `repo/tools/coadaptation_checks.py:37–48` and the s4 call at line 272: \(\alpha=\beta/9\), \(N=10\), \(u=1\). Independent evaluation reproduced the table to the printed nine digits:

| \(\beta\) | Moran \(I\) | Moran \(\sigma=4\beta I\) | heat-bath \(I\) |
|---:|---:|---:|---:|
| 1 | 0.024773977 | 0.099095908 | 0.115529289 |
| 5 | 0.106254409 | 2.125088183 | 0.246653575 |
| 20 | 0.222907994 | 17.832639503 | 0.249999999 |

`python3 -B code/c_currents.py` printed these values and passed its asserts. Displayed \(I\) and displayed \(\sigma\) are each rounded from the exact product; \(20\times 0.106254409\) is \(2.125088180\), three units off the printed \(2.125088183\) in the last digit. That is rounding, not a failed identity.

Line 48’s phrase “compatible calibration, not an inspection of its script” is the wrong provenance. The generator is s4’s generator. Fix 2.

The window claim (ITEM.md:138) integrates the same stationary means: both \(\mathbb E\int_0^s J_i\) and \(\mathbb E\int_0^s R_i\) equal \(s/2\). `CONSULT.md:58` and `ITEM_01_transfer.md:86–88,98–102` say what they are cited for. CORRECT BUT KNOWN.

### C7–C13, S6, S7, N2 — distance to the potential Gibbs distribution (CORRECT)

Restated. Drop \(h\) and keep the nonstrategic ledger: \(\mu\propto e^{-\Psi}\), not \(-\log\pi\) (ITEM.md:54). \(L(H)\) is the maximum absolute \(H\)-sum over vertex-simple active paths. Then \(\mathrm{TV}(\pi,\mu)\le\tanh(L(H)/4)\le L(H)/4\) and \(L(H)\le(|S|-1)\varepsilon\) (ITEM.md:57–60). Under complete menus, constant per-party clocks, and heat-bath redraws, if \(c=\max_j\sum_i C_{ij}<1\) then \(\mathrm{TV}\le\min\{1,\sum_i\tanh(\varepsilon_i/4)/(1-c)\}\) (ITEM.md:64–67). Cost and regret translate by \(\mathrm{osc}\cdot\mathrm{TV}\) plus at most \(\varepsilon_i/\beta_i\) (ITEM.md:73–76). A nonstrategic surcharge \(M\mathbf 1[x_1=1]\) makes the cost gap arbitrarily large at fixed \(H\) (ITEM.md:80). A finite staircase of length \(2m-1\) has \(\varepsilon=2a\to0\) and \(\mathrm{TV}\to1\) (ITEM.md:82–93).

Checked, path bound. Orient each active edge with the nonnegative current, both ways on a tie. Stationarity says every nontrivial cut has an outgoing oriented edge, so a minimum of \(f=\pi/\mu\) reaches a maximum by a simple directed path. On that orientation \(\log f_y-\log f_x\le -H(x,y)\), hence \(\mathrm{osc}\log f\le L(H)\). For a density in \([a,b]\) with mean 1, convexity of \((f-1)_+\) puts it under the chord, so \(\mathrm{TV}\le(b-1)(1-a)/(b-a)\). At fixed \(b/a=s\) the maximum is \((\sqrt s-1)/(\sqrt s+1)\), attained at \(a=1/\sqrt s\). With \(s\le e^{L}\) this is \(\tanh(L/4)\). The algebra was checked in decimals. The bound uses only forward/reverse ratios, so it is not CA6(a)’s tree comparison (`theory/COADAPTATION.md:149–155`), which needs \(|\log(q_1/q_0)|\le\eta\) on directed rates and gives \(\tanh(a/2)\) with \(a=(|S|-1)\eta\). A separate stress script put independent log-uniform prefactors on unordered edges of random \(3\times3\) games, preserving the CA1 ratio. Over 8 seeds and 40 clocks each, the worst \(\mathrm{TV}/\tanh(L/4)\) was \(0.674\). No violation. `FULLY GENERAL` inside CA1, including unequal edge prefactors, is earned. The coarse majorant \((|S|-1)\varepsilon\) does saturate in the trivial sense that it tends to 1 on large menus; the staircase shows why an \(\varepsilon\)-only modulus cannot replace it.

Checked, weak influence. Heat-bath conditionals of \(g_i=P_i\Psi+h_i+n_i\) are the reference conditionals tilted by \(e^{-h_i}\). Full comparisons give \(\mathrm{osc}\,h_i\le\varepsilon_i\), so the conditional TV is at most \(\tanh(\varepsilon_i/4)\). The generator balance for \(Z=\mathbf 1[X_i\neq Y_i]\) at a constant clock rate \(u_i\) equates stationary disagreement with disagreement just after a maximal coupling of the two conditionals. Triangle inequality along rival coordinates produces \(d_i\le\delta_i+\sum_j C_{ij}d_j\). Summing and using \(c<1\) gives the display. \(\mathrm{TV}\le\Pr(X\neq Y)\le\sum d_i\). Separable \(\Psi\) makes \(c=0\). No hypothesis is placed on the true game’s Dobrushin coefficient or on the numerical size of \(u_i\), and the bound does not claim a mixing time. `RESTRICTS THE CLASS` to complete menus and constant clocks is accurate and necessary for this proof. This is the classical Dobrushin comparison, applied to one Gibbs specification and one non-Gibbs heat bath. Rebeschini and van Handel (2014) is the right “see” citation; the proof does not quote their Gibbs-to-Gibbs theorem as a black box.

The two-bit witness was solved independently, not by importing `c_bounds.py`. Weights \(e^{-\Psi}\propto(1,1,1,1/2)\), tilt \(11/10\), and
\[
p=(1-s)\frac{121}{221}+s\frac{50}{171},\qquad s=(1-p)\frac{100}{221}+p\frac{121}{321}
\]
give \(p-3/7=4505169/375609316\). The same fraction is the exact total variation, not only the marginal gap. Also \(c=1/6\) and \(\mathrm{TV}\le4/35\). The code’s print matches. Adding \(M\mathbf 1[x_1=1]\) to party 2 is constant on party 2’s fibers, so \(H\), both distributions, and both regrets are unchanged, while the benchmark cost gap moves by \(M(p-3/7)\). The coefficient is positive. An absolute cost does need a range or a ledger normalization. `RESTRICTS THE CLASS only for the witness` is the right label: the obstruction is the existence of one family.

Checked, staircase. \(A\) has row and column sums zero, so \((A,-A)\) is centered and divergence-free, and \(d\Phi\) carries the potential. Thus \(\varepsilon=2a\) with \(a=\log(1+m^{-1/2})\). Low cells are a path of \(2m-1\) profiles; nonconsecutive low profiles do not share a row or column. Heat-bath probability of a high action is at most \(\eta=m e^{-B+2a}\) because every line has a low weight at least \(e^{-2a}\) and every high weight is at most \(e^{-B}\). Hence \(\pi(\mathrm{high})\le\eta\). Across a low prefix the only low-to-low cut edge has net discrete-kernel current at most \(\eta\). The forward kernel probability is at least \((1-\eta)/4\) and the reverse is \(e^{-2a}\) times the forward, so \(|p_k-e^{-2a}p_{k+1}|\le4\eta/(1-\eta)\). Backward iteration and the last \(K=\lceil m^{3/4}\rceil\) states give sets whose \(\pi\)-mass tends to 1 and whose \(\mu\)-mass tends to 0. Total variation, as a supremum over events, tends to 1 while \(\sum_i\varepsilon_i\to0\). No infinite-state limit is used. The weak-influence hypothesis fails here because the reference potential is not weakly influential, so C10 is not contradicted.

`python3 -B code/c_bounds.py` matched the note: \(c=1/6\), TV \(=4505169/375609316=0.011994295\), bound \(4/35\); \(m=4\) TV \(=0.519512310\); certificates \(0.949951974>0.9499\) at \(m=10\,000\) (\(\varepsilon=0.019900662<0.020\)) and \(0.974999922>0.9749\) at \(m=160\,000\) (\(\varepsilon=0.004993760<0.005\)). The certificate arithmetic was recomputed from the displayed formula.

What this does not answer. `NESTING.md:174` asks, in the same paragraph, whether the excess in proposition C3 is bounded by the harmonic norm. Proposition C3 (`NESTING.md:112`) is a linear-quadratic diffusion: potential excess stays \(d/2\), and the parent’s marginal covariance moves with the antisymmetric block. The item bounds discrete CA1 total variation. It says so in the next sentence, and it correctly refuses a time-to-Nash theorem. Fix 3 asks for one explicit pointer so “answer to line 174” is not read as closing the diffusion statement. The rating stays CORRECT because the yes/no that the item actually states is the one it proves.

### C11 (CORRECT)

Restated. \(|\mathbb E_\pi J_i-\mathbb E_\mu J_i|\le\mathrm{osc}(J_i)\,\mathrm{TV}\), and the regret and benchmark-ledger gaps add at most \(\varepsilon_i/\beta_i\) (ITEM.md:73–78).

Checked. Subtracting the minimum and integrating against the positive and negative parts of \(\pi-\mu\), each of mass \(\mathrm{TV}\), gives the oscillation bound. It is sharper than \(\mathrm{osc}\cdot\|\pi-\mu\|_1\) by the usual factor 2. On a full comparison graph every pair of own actions is an edge, so \(\mathrm{osc}\,h_i\le\varepsilon_i\) and a fiber-centered \(h_i\) satisfies \(|h_i|\le\varepsilon_i\). Regret differs from the benchmark regret by at most that oscillation. In F1, \(R_i^0=0\), \(\mathrm{TV}=0\), and \(\mathbb E R_i=1/2\), so the gap sits in the incentive term. `FULLY GENERAL` inside the finite CA1 definitions is accurate. The signed gap is not a penalty; the note says that.

### C15, C16, S8, S9, N3, F1 — three mechanisms (CORRECT; F1’s model is known)

Restated. (a) F1 cycles at bounded cost, is not in detailed balance, and is not a deterministic orbit (ITEM.md:97). (b) \(J_s=(x-\theta)^2/2\), \(J_w=(\theta-2x)^2/2\), \(\beta_s=2t\), \(\beta_w=t\), \(\Psi=t[(x-\theta)^2-\theta^2/2]\). On the nonnegative integers the Gibbs sum diverges and alternating best replies from \((1,1)\) double. On \(\{0,\ldots,M\}\) the unique minimum is \((M,M)\), \(\pi(M,M)\to1\) as \(t\to\infty\), and \(H=\sigma=0\) at every finite \(t\) (ITEM.md:99–105). (c) A read costing \(b\in(0,V/2)\) strictly dominates skipping; both reading is the unique Nash equilibrium; both skipping saves \(b\) each; the team ledger is \(V+b(s_1+s_2)\); \(H=0\) (ITEM.md:107–111).

Checked. (a) is F1 again. Every pure profile has one profitable reply. The fair mixed profile is Nash because each pure action costs \(1/2\). Both directions have positive rate. (b) is F3 at gain 2 (`theory/COADAPTATION.md:251`): \(\beta_w=\beta_s/g\) is the weighted-potential condition, and the edge differences of the displayed \(\Psi\) match \(\beta_s\Delta J_s\) and \(\beta_w\Delta J_w\) on \(\{0,\ldots,5\}^2\). Along \(x=\theta=z\), \(\Psi=-tz^2/2\), so \(\sum e^{-\Psi}\) diverges. From \((1,1)\), \(\theta\leftarrow2x\) then \(x\leftarrow\theta\) produces \(1,2,4,8,16,32\). On the cap, \(\Psi/t\ge -M^2/2\) with equality only at \((M,M)\). Finite Gibbs concentration gives \(\pi(M,M)\to1\). Detailed balance holds at every finite \(t\), so the pile-up is not a current and not a failure of reversibility on the capped menu. The uncapped divergence is the absence of a normalizable potential. That separation is not written out in F3; the model is. `RESTRICTS THE CLASS` to this pair is correct.

(c) Against either rival action the contest-loss difference of reading versus skipping is \(V/2\), so the net difference is \(b-V/2<0\). Strict dominance gives a unique Nash equilibrium at both reading. Team cost is \(V+b(s_1+s_2)\) because a decisive contest charges \(V\) once and a tie charges \(V/2\) twice. The equilibrium gap is \(2b\). \(\Delta g_i=\beta_i(b-V/2)\) independent of the rival, so \(\Psi=(b-V/2)(\beta_1 s_1+\beta_2 s_2)\) is an exact potential and \(H=\sigma=0\). Both strengths to infinity concentrate on both reading. This witness is not F3 and not CT29. `RESTRICTS THE CLASS` to two binary purchases is correct.

`python3 -B code/c_arms.py` matched the note. Independent Gibbs masses on the cap, in exact powers of 2, round to \(0.789832\), \(0.941102\), \(0.996109\) at \(t=2,4,8\) times \(\log 2\). The reply path is \(1,2,4,8,16,32\). With \(b=1\), \(V=4\), team costs are 6 and 4. The script’s base-2 Metropolis chain at strengths \((1,3)\) has \(P(\mathrm{both\ read})=16/27\) and zero current; the item does not quote \(16/27\). Zero current is the potential-game fact, not an artifact of base 2.

S10 and F1 follow: F1 has current and regret \(1/2\) at bounded cost; the capped gain-two game has no current and piles at the cap; the read contest has no current, a strict Nash equilibrium, and a team gap of \(2b\). `theory/COADAPTATION.md:296` says predator–prey, arms races, and pursuit are not \(\beta\)-potential. F3 and the read contest are potential cost models with runaway or with rent, so that sentence needs a specified cost model. The note does not claim a field measurement.

F2 is the same pair of examples: F1 matches the reference histogram at every strength, and the staircase separates typical sets while the per-edge drive vanishes. Total variation does not determine the current or the regret.

### K1–K3 — citations and repo credit (CORRECT)

- Candogan, Menache, Ozdaglar, and Parrilo, Math. Oper. Res. 36(3), 474–503 (2011), doi:10.1287/moor.1110.0500. Title, authors, year, journal, and DOI match. The decomposition is the one they introduce.
- Schnakenberg, Rev. Mod. Phys. 48, 571 (1976), doi:10.1103/RevModPhys.48.571. Title, year, volume, and DOI match. The edge entropy-production formula is the standard attribution. The note’s “[not checked in this run]” can come off; the citation is accurate.
- Candogan, Ozdaglar, and Parrilo, Games Econ. Behav. 82, 66–90 (2013), doi:10.1016/j.geb.2013.07.001. This is the paper CA6(a) already credits (`theory/COADAPTATION.md:149–155,315`). Theorem 4.1 and Corollary 4.2 are the tree comparison, including the renumbering Theorem 5.1 / Corollary 5.2 in arXiv:1107.4386v1 recorded at `NESTING.md:174`. They are not the weak-influence argument.
- Rebeschini and van Handel, “Comparison Theorems for Gibbs Measures,” J. Stat. Phys. 157, 234–281 (2014), doi:10.1007/s10955-014-1087-7. Title, authors, and year match. The note omits the journal and DOI; it does not state a wrong one.
- Kolmogorov is correctly deferred to `theory/COADAPTATION.md:276,321` (the range 275–276 includes the neighboring Sella–Hirsh row). CA1, CA6(a), F1, and F3 sit at `theory/COADAPTATION.md:36–57,149–155,249–251`.

### O1 (CORRECT)

The staircase refutes the \(\varepsilon\)-only bound for all finite CA1 games. A deadline from a fixed start is not determined by rate ratios: multiplying all clocks by ten preserves \(H\) and \(\pi\) and divides hitting times by ten. Which of the three mechanisms fits a measured contest is not a theorem. Leaving those open is right.

## Commands

Run from `TARGET/`. All three finished with asserts passed. Printed values match ITEM.md:119–126, including nine-digit currents, the exact weak-influence fraction, staircase TV \(0.519512310\), the two certificate floors, the three cap masses to the printed rounding, the reply path, and team costs 6 and 4.

- `python3 -B code/c_currents.py`
- `python3 -B code/c_bounds.py`
- `python3 -B code/c_arms.py`

`code/t_transfer.py` is not cited by this note and was not used.

## Lean

`TARGET/lean/` is empty. There is nothing to run under `lake env lean`. The note does not claim a Lean proof. Sorry-count and axiom audit: not applicable. The prose proofs above were checked by hand and by the scripts in `xreview_code/`.

## Generality labels

| Place | Outcome |
|---|---|
| Header: “fully general” means finite CA1 | Accurate, and the proofs stay inside it |
| C1–C4, C8, C9, C11 `FULLY GENERAL` | Accurate for finite products, full comparisons, and arbitrary positive CA1 clocks |
| C5, C6, C10, C14–C16 `RESTRICTS` | The stated game, clock, or menu is exactly what is proved |
| C12, C13 “restricts only the witness” | Right: one explicit family rules out the general modulus or the cost bound |
| C9 “no rate regularity” | Checked for unequal edge prefactors; the proof never uses a lower bound beyond positivity |
| C10 menu-size-free numerator | True under \(c\) bounded away from 1; false for \(\varepsilon\) alone, which is the staircase |

## Fixes required

1. In the plain-words list (ITEM.md:5–9) and on the banners at ITEM.md:34 and ITEM.md:46, mark the loop test, the round-trip cancellation, the current/potential equivalence, and the matching-pennies regret \(1/2\) as KNOWN or KNOWN-IN-REPO. They are Kolmogorov’s criterion, Schnakenberg’s entropy production, Candogan–Menache–Ozdaglar–Parrilo (2011), and `theory/COADAPTATION.md:51–55,249`. The credits paragraph already says this. The summary currently says PROVED.

2. Replace “compatible calibration, not an inspection of its script” (ITEM.md:48) with the generator that was actually evaluated: `repo/tools/coadaptation_checks.py:37–48,272`, haploid Moran, \(N=10\), \(\alpha=\beta/9\), unit origination clock. Line 249 does not restate \(N\) and \(u\); the nine-digit table is that script’s current, not a three-digit coincidence.

3. At the pointer to `theory/nesting-2026-11-28/NESTING.md:174` (ITEM.md:52), add one sentence that proposition C3 there (`NESTING.md:112`) is a linear-quadratic diffusion whose marginal covariance is not this discrete total-variation bound. The yes/no in the item is the CA1 distance to \(e^{-\Psi}/Z\).
