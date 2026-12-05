# The sensor price: what a memory pays when it sees its world through a noisy sensor

*Saturday 5 December 2026 (America/New_York). A packaging note for results found on 3–5 December 2026 by separate author sessions (Grok Build: grok-4.6 and grok-4.7; Mission 2 also gpt-6.2-astra and claude-opus-5-5), each cross-reviewed by another session, and re-checked by the maintaining agent with its own code. It changes no locked file, not `THEORY.md`, and not the hypothesis sentence. Prior art was searched on 5 December 2026 (§6). Heat is in units of \(kT\) per unit time.*

## The face

- **The floor does not move.** Through any sensor, the memory's heat is at least the full-read floor \(\Phi_X(D)\) of `CORE.md` §3, which depends only on the world and the loss. KNOWN (Horowitz and Esposito 2014, with Jensen); re-checked here.
- **No memory reaches it.** Every memory that reads a binary world through a noisy sensor and beats chance pays strictly more than the floor (proved per design). KNOWN in substance: a memory at equilibrium learns nothing (Bo, Del Giudice and Celani 2015).
- **With a fast binary sensor, the best memories found pay 6 to 24 times the floor.** For a fair telegraph read through a fast binary symmetric sensor with error \(e\), the best memory found is a sequential test: two slow wells joined by a fast corridor. Its heat has a closed form, \(\Psi_{\rm cont}(e,D)\). That is 9.2 times the floor at \(e=0.2\), \(D=0.35\), and 23.6 times at \(e=0.3\). Exact for that family. Its optimality is NUMERICAL, within the toy designs searched (any graph, cycles, up to 7 states); no lower bound for all designs is claimed.
- **When the sensor noise is slow, a data-processing estimate rises above the floor.** Mission 4's observation bound \(\Phi^B\) computes above \(\Phi_X\) (2.1 times at noise refresh rate \(\nu=0.5\)); at fast noise \(\Phi^B=\Phi_X\). It is computed here but not re-proved, so it is not carried as a bound.
- **Not shown.** A lower bound above \(\Phi_X\) for every memory, at any noise speed; a formula at finite noise speed; the timing (count) sensor.

## 1. Setting

The world \(X\) is a fair telegraph with flip rate \(r=1\). The memory reads \(Y=X\oplus N\). The noise \(N\) is a two-state process with \(P(N=1)=e\) that refreshes at rate \(\nu\); \(\nu=\infty\) is a memoryless binary symmetric channel (BSC). Some cases use other fast channels: a binary asymmetric channel (BAC), a binomial count of \(k-1\) independent looks, a 3-state world, or a world that the action steers. The memory is any finite Markov chain whose rates depend on its own state and on \(y\). It has one bath with local detailed balance and pays heat \(s_M\), and it outputs an action scored by Hamming loss, with expected loss at most \(D\).

The full-read floor is \(\Phi_X(D)=r(1-2D)\ln\frac{1-D}{D}\), the telegraph floor of `CORE.md` §3. For a world steered with bias \(\kappa\) it is \((1-2D-\kappa)\ln\frac{1-D}{D}\). For the symmetric 3-state world at \(D=\tfrac12\) it is \(\tfrac12\ln2\).

## 2. Results and their status

| # | Result | Status | Check |
|---|---|---|---|
| R1 | \(s_M\ge l_M\ge\Phi_X(L)\) for every design, steering included; the floor depends only on world and loss (LP floors 0.185712; steered 0.495231 at \(\kappa=-0.5\), \(D=0.35\), and 0.138629 at \(\kappa=+0.5\), \(D=0.2\); 3-state 0.346574) | KNOWN (Horowitz–Esposito 2014 plus Jensen) | Mission 6/8 records |
| R2 | Per design, \(s_M>\Phi_X\) strictly: zero memory entropy production forces loss \(\tfrac12\) | PROVED in-model; KNOWN in substance (Bo–Del Giudice–Celani 2015) | Mission 4 records |
| R3 | Observation floor \(\Phi^B\) (data processing through the optimal filter), offered by Mission 4 as a lower bound for every memory. \(\Phi^B=\Phi_X\) only if both fibre total-variation distances (of the noise state given the filter) are at least \(1-2D\). At \(e=0.2\), \(D=0.35\): \(\Phi^B=0.185712=\Phi_X\) at \(\nu=5\); \(\approx0.348\) at \(\nu=1\); \(\approx0.390\) at \(\nu=0.5\) (the best memory found there is the snapshot reader, 0.637) | Mission 4 argument, not re-proved here and not carried as a result; values NUMERICAL (1-D discretization, converging) | `phib.py` → `phib.out` |
| R4 | Symmetric 2-state memory at any \(\nu\): loss \(L=(r+e\alpha+(1-e)\beta)/(\alpha+\beta+2r)\), heat \(s=(\alpha-\beta)\frac{\rho(\alpha+\beta)+r(2r+\nu)}{(\alpha+\beta+2r)(\alpha+\beta+2r+\nu)}\ln\frac{\alpha}{\beta}\), \(\rho=r+2\nu e(1-e)\). It beats the snapshot reader iff \(\psi(2r+\nu)\ln\lambda_\infty>4r\theta\rho/(1-\theta^2)\), with \(\psi=2\nu e(1-e)\), \(\theta=\frac{1-2D}{1-2e}\), \(\lambda_\infty=\frac{1+\theta}{1-\theta}\); \(\nu^\star=2.976074\) at \(e=0.2\), \(D=0.35\) | PROVED in-model (that family) | `sensor_price_check.py` §3–4 |
| R5 | More memory states help at fast noise: a 3-state design has heat 7.219107 at \(e=0.3\), \(\nu=20\), \(D=0.35\), against the best 2-state design's 7.998650 (refutes the earlier conjecture that the best heat is flat in the number of states) | counterexample, exact evaluation | `sensor_price_check.py` §5, `counterexample_m3.json` |
| R6 | Corridor closed form at \(\nu=\infty\): \(\Psi_{\rm cont}(e,D)=\frac{r(1-2D)}{(1-2e)^2}\min_{c>\lambda}\Bigl[c+\frac{4e(1-e)(1-2D)(e^c-1)}{De^c-(1-D)}\Bigr]\), \(\lambda=\ln\frac{1-D}{D}\), minimised at \(c^\star=2\ln\xi\), \(\xi=\frac{s+\sqrt{s^2+4D(1-D)}}{2D}\), \(s=2\sqrt{e(1-e)}(1-2D)\). Values: 1.71490713525 at \((0.2,0.35)\); 4.39045942357 at \((0.3,0.35)\) | exact in the constant-bias corridor family (scaling derivation, matched by finite-\(n\) corridors to 7 digits) | `sensor_price_check.py` §1, `continuum_program_check.py` A |
| R7 | \(\Psi_{\rm cont}>\Phi_X/(1-2e)^2>\Phi_X\); small \(e\): \(\Psi_{\rm cont}-\Phi_X\approx4(1-2D)^2\sqrt{e/(D(1-D))}\) (0.754765\(\sqrt e\) at \(D=0.35\)); as \(D\to\tfrac12\), \((1-2e)^2\Psi_{\rm cont}/\Phi_X\to g(e)=(1+2\sqrt{e(1-e)})^2\) | PROVED (algebra on R6); within the symmetric 2-state family, \(s(1-2e)^2/\Phi_X(L)>g(e)\) at every loss, PROVED | `sensor_price_check.py` §2 |
| R8 | The corridor is the best memory in the toy family searched: no design found has \(s_M<\Psi_{\rm cont}(e,L)\) | CONJECTURE. NUMERICAL: never violated in 1190 adversarial searches (any graph, cycles, \(m\le7\)); large-\(m\) ladder optima reach ratio 1.000028; \(n=1000\) corridor 1.7149075 | Mission 7 records |
| R9 | General continuum program for any fast channel, with steering: a 4-state program in tilted drift, second moment and speed per output. Values: bin3 1.1880292, BAC(.1,.3) 1.4917172, BAC(.05,.35) 1.2057974, steered 4.5730857 and 1.4231591 | scaling derivation as R6; NUMERICALLY CHECKED against finite-\(n\) corridors in 7 cases | `continuum_program_check.py` A |
| R10 | Extreme-LLR reduction: at \(\nu=\infty\) the optimal corridor uses only the two outputs with extreme log-likelihood ratios; with symmetric extremes \(\pm\Lambda\) the value is \(\Psi_{\rm cont}(e^*)\), \(e^*=1/(1+e^\Lambda)\) (binomial \(k=3,4,5\): 1.1880292, 0.5983150, 0.3949490) | symmetric two-output reduction PROVED in-model; "only the extremes are used" NUMERICAL (CONJECTURE) | `sensor_price_check.py` §6, `continuum_program_check.py` C |
| R11 | Steering scale, symmetric sensor: corridor value \(=\frac{1-2D-\kappa}{1-2D}\Psi_{\rm cont}(e,D)\), the same factor as the floor, so the ratio to the floor does not depend on steering. It fails for an asymmetric sensor: BAC(.1,.3) at \(\kappa=-0.5\) gives 2.659644 against the factor 2.666667 | PROVED within the corridor family on the BSC; matched to \(\le10^{-6}\) at 6 points; the asymmetric failure is a counterexample | `continuum_program_check.py` B, D |
| R12 | Refuted on the way: the best heat is set by the channel's KL rate (bin3 1.188 against a KL-matched BSC 2.132); a chi-square constant is optimal (only for equal-speed corridors; bin3 2.370 vs 1.188); "short ladders beat the corridor" (per-output speeds restore the corridor: 1.1880, 1.2058, 1.4917) | counterexamples | Mission 8 records |
| R13 | Memories whose rate ratios ignore the reading and satisfy Kolmogorov's cycle condition are blind (loss \(\tfrac12\)) | PROVED in-model; KNOWN in substance (Bo–Del Giudice–Celani 2015) | Mission 6 records |

**Ratios to the floor** (best design found over the floor, \(D=0.35\) unless noted): BSC \(e=0.2\) 9.23; BSC \(e=0.3\) 23.64; bin3 6.40; BAC(.1,.3) 8.03; BAC(.05,.35) 6.49; steered \(\kappa=-0.5\) 9.23; steered \(\kappa=+0.5\) (\(D=0.2\)) 10.27; 3-state world (three wells and pairwise corridors, 1.7557231) 5.07; timing sensor at most 83 (§4). The ratio grows with sensor noise; R7's proved part gives at least \(1/(1-2e)^2\) inside the corridor family.

## 3. Why the corridor, in one paragraph

A memory that reads a flickering \(y\) must make its rate *ratios* depend on \(y\) (R13), so every flicker it follows costs heat. The corridor pays that cost only while it is deciding. In a well the memory is committed and ignores \(y\). On leaving a well it walks a fast corridor biased by \(y\) and commits again only on reaching the far well. That is Wald's sequential test (Wald 1945; its entropy-production reading is Roldán et al. 2015). The bias \(c\) trades the heat of each excursion against the rate of wrong commitments. The loss cap fixes the entry rate, which leaves the one-dimensional minimum of R6. In economics the same shape appears as the cost of Wald sampling, proportional to the expected change of the log-likelihood ratio (Morris and Strack 2019). This note does not derive one result from the other.

## 4. Open

- **An all-design lower bound** strictly above \(\Phi_X\), at any noise speed. None is claimed. Candidates: \(\Psi_{\rm cont}\) (no design searched in the toy family goes below it, R8) or the weaker \(g(e)\Phi_X/(1-2e)^2\) (proved only inside the 2-state family, R7). R3 (slow noise) is Mission 4's argument, computed here but not carried.
- **Finite \(\nu\).** No formula. The best ladder heat at \(e=0.2\), \(D=0.35\) is not monotone in \(\nu\): 1.8628 (\(\nu=20\)), 1.9205 (50), 1.8939 (100), 1.8563 (200), 1.8114 (500), 1.7852 (1000), \(\Psi_{\rm cont}=1.7149\) (\(\infty\)). The limits \(\nu\to\infty\) and \(e\to0\) do not commute (gap \(\propto e\) at finite \(\nu\), \(\propto\sqrt e\) at \(\nu=\infty\)).
- **The timing (count) sensor** (Poisson clicks at rate 5 or 15 by world state, counted modulo 3): heat 26.45, 19.59, 18.62, 15.34 at \(m=4,6,9,12\) states, still falling. Upper bounds only; none of R6–R11 applies.

## 5. What this changes in the theory

`CORE.md` §3 listed "which memories attain the floor outside the telegraph" as open. For a world read through a noisy sensor the answer is none: the floor is never attained (R2). The best memories found are sequential tests whose heat \(\Psi_{\rm cont}\) is known exactly. Whether they are optimal is still open (R8). For the cost of judgment this means no design attains \(kT\Phi_X+wD\) once a sensor sits between world and memory. In the toy family the best designs found carry a sensor price that the full-read floor does not show, many times the floor in every case computed. That price is numerical: no lower bound above the floor is claimed for all designs.

## 6. Prior art (searched 5 December 2026; full table in the maintaining agent's notes, summarized here)

- Bipartite second law and the full-read bound: Horowitz and Esposito, PRX 4, 031015 (2014); Hartich, Barato and Seifert, J. Stat. Mech. P02016 (2014). (R1)
- Memory on a sensor's history needs entropy production; an equilibrium memory adds nothing: Bo, Del Giudice and Celani, J. Stat. Mech. P01014 (2015), [arXiv:1408.5128](https://arxiv.org/abs/1408.5128). (R2, R13)
- Sensory capacity and the factor-two cost of sufficiency: Hartich, Barato and Seifert, PRE 93, 022116 (2016), [arXiv:1509.02111](https://arxiv.org/abs/1509.02111); Matsumoto and Sagawa, PRE 97, 042103 (2018), [arXiv:1711.00264](https://arxiv.org/abs/1711.00264). The cost-optimal predictor is off the information bound in linear networks: Tjalma et al., PNAS 120, e2303078120 (2023), [arXiv:2301.03964](https://arxiv.org/abs/2301.03964). These give the qualitative fact that sensing through noise costs more than the information bound. They do not give its size for a discrete world, and they do not give the corridor.
- Sequential tests and entropy production: Roldán, Neri, Dörpinghaus, Meyr and Jülicher, PRL 115, 250602 (2015), [arXiv:1508.02018](https://arxiv.org/abs/1508.02018). Wald cost as expected log-likelihood-ratio change: Morris and Strack (2019 working paper), [pdf](https://economics.mit.edu/sites/default/files/2024-08/the%20wald%20problem.pdf). Most-informative-experiment selection: Chernoff, Ann. Math. Stat. 30, 755 (1959). (Context for R6, R10.)
- Also read, not overlapping: Lang, Fisher, Mora and Mehta, PRL 113, 148103 (2014); Mehta and Schwab, PNAS 109, 17978 (2012); Govern and ten Wolde, PNAS 111, 17486 (2014); Sandberg et al., PRE 90, 042119 (2014); Still, PRL 124, 050601 (2020); Marzen and Crutchfield, Bull. Math. Biol. 82, 25 (2020); Tanabe, [arXiv:2611.35518](https://arxiv.org/abs/2611.35518) (storage under noise, not tracking).
- Not found after search: the heat-optimal tracking memory through a noisy channel, \(\Psi_{\rm cont}\) or any closed form like it, the extreme-LLR reduction, or the steering scale. These are treated as new, at the statuses above.

## 7. Reproduce

From the repository root:

- `python3 theory/sensor-price-2026-12-05/sensor_price_check.py`: about 1 s; R4–R7, R10; output `sensor_price_check.out`; run by `tools/test_sensor_price_check.py`.
- `python3 theory/sensor-price-2026-12-05/continuum_program_check.py`: about 2 min; R9–R11; output `continuum_program_check.out`.
- `python3 theory/sensor-price-2026-12-05/phib.py 5,1,0.5 0.01,0.003,0.001`: about 5 s; R3; output `phib.out`.

Helpers: `twostate.py`, `mem.py` (exact steady state of any \(m\)-state memory on the fixture), `reduced.py` and `cases.py` (the continuum program and its channels), `psi_cont.py`.

**Review state.** Each mission's results were solved by two blind sessions, each cross-reviewed by the other model, and re-checked by the maintaining agent's own code. Mission records (solves, reviews, check code) are kept outside the repository. Before merge, this note had one further read by a separate Grok Build session that did not write it (see the PR).
