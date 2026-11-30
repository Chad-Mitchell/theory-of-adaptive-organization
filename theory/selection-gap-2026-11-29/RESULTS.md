# Growth-optimal design against the cost minimum and the THEORY §3 band (CONSISTENCY_CHECK)

*Sunday 29 November 2026, America/New_York. Worked out by calculation; the numbers in `tools/selection_gap_checks.py` (run by `tools/test_selection_gap_checks.py`) check the algebra and test nothing about nature. The predictions were committed first, in `PREREG.md` in this folder (commit `6a2bf75`), labeled `CONSISTENCY_CHECK` because the author sketched them before the lock; no hit is claimed. A self-check by the author session, not an independent review. It edits no locked file; `CORE.md`, `THEORY.md` and `README.md` are not touched.*

## 0. The answer in plain words

Selection pushes toward the design with the highest long-run growth. The theory's design is the one with the lowest expected cost \(J=\dot Q+w\,\mathbb{E}[\ell]\) under the ruin cap. The two agree exactly when the cost does not add shared risk to fitness. When it does, the growth-optimal design pays a little more expected cost to carry less shared risk. That extra cost is the **gap**.

- **Exact agreement (gap 0).** (i) Each design's cost is the same every generation, with any decreasing map from cost to fitness. (ii) Log fitness falls linearly in the realized cost (costs paid as a fraction of the reserve), with noise shared by a design's carriers. (iii) The cost's noise is independent across individuals, offspring fall linearly in cost, and the population is infinite. At finite \(N\), Gillespie's within-generation term adds a gap near the drift barrier. (§2)
- **Gap in general.** The gap is never more than the drop in the risk premium between the two designs: \(J(x_G)-J^*\le\pi(x_J)-\pi(x_G)\le\pi(x_J)\). Here \(\pi\) is the extra cost a design's shared risk is worth to growth, about \(\tfrac{A}{2}\mathrm{Var}\) with \(A\) the fitness map's risk aversion (Pratt 1964). On a smooth, strongly convex cost with an interior optimum the gap is second order, \(|\nabla\pi|^2/(2m)\): a small premium moves the design to first order and the cost only to second. On a menu, a kink or a corner it is first order, and the bound is reached. (§1)
- **Inside the band.** The THEORY §3 band is \(J\le(1+\varepsilon+\delta)J^*\) with \(\varepsilon=10/(\sigma N_e)\) (`THEORY.md:48`, `:55`). In the multiplicative-noise class the growth optimum is inside the band for every menu when \(\sigma\,\mathrm{CV}^2\le 2(\varepsilon+\delta)\). Here CV is the coefficient of variation of the cost-optimal design's shared per-generation cost. In the smooth class it is inside when \(\sigma^2|\nabla\eta^2|^2/(8mJ^{*3})\le\varepsilon+\delta\). Weak selection per generation at a fixed band meets both conditions. (§3)
- **Where it falls outside.** Without measurement error (\(\delta=0\)), the kinked condition reads \(\sigma^2N_e\,\mathrm{CV}^2\le 20\). Its left side grows with selection strength, so strong selection alone does not put the growth optimum in the band. Three counterexample classes, each worked: a two-design menu with shared cost noise (gap 0.03 against a band of 0.01); a smooth well whose cost variance falls across the well faster than its curvature (gap 0.02 against 0.01); and shared ruin admitted by the cap, where growth is \(-\infty\) at the cost optimum and the gap has no bound from the band. Bet-hedging mixtures (CT42) are a fourth, already in the repository. (§3, §4)
- **The SEL-EXCESS step.** As \(\beta\to\infty\), \(\beta(\mathbb{E}[J]-J^*)\to d/2\) for any \(C^2\) cost with a unique, interior, nondegenerate minimum. This is Laplace's method, KNOWN, proved here in-model, and it closes the asymptotic step from a near-quadratic minimum to the exact-quadratic identity. A bound at finite \(\beta\) is not shown yet. A degenerate or boundary minimum gives a different constant. With shared noise the stationary weight, if it is Boltzmann at all, sits on the growth optimum, so the measured excess carries the offset \(J(x_G)-J^*\). (§5)

## 1. Setting and the exact gap bound

Designs \(x\in D\). Time is in generations. The realized cost per generation is \(c(x,\omega)\), in the theory's currency, with \(J(x)=\mathbb{E}[c(x,\omega)]\), \(J^*=\min_D J\) attained at \(x_J\). Both optima are taken over the same feasible set \(D\) (for the ruin cap, see §4). Offspring factor \(W=\varphi(c)\), \(\varphi>0\) strictly decreasing, \(u=\log\varphi\). When \(\omega\) is shared by every carrier of a design (an environment, not individual luck), long-run growth is \(\lambda(x)=\mathbb{E}[u(c(x,\omega))]\) (KNOWN: Lewontin and Cohen 1969). Let \(x_G\in\arg\max_D\lambda\). Define the cost certainty equivalent \(\mathrm{CE}(x)=u^{-1}(\lambda(x))\) and the premium \(\pi(x)=\mathrm{CE}(x)-J(x)\). Since \(u\) is strictly decreasing, \(x_G\) minimizes \(\mathrm{CE}\).

**Theorem SG1 (PROVED in-model).** \(0\le J(x_G)-J^*\le\pi(x_J)-\pi(x_G)\). If \(u\) is concave on the support (offspring log-concave in cost, which holds for \(\varphi\) affine), then \(\pi\ge 0\) and \(J(x_G)-J^*\le\pi(x_J)\).

*Proof.* \(J(x_G)\ge J^*\) by definition of \(J^*\). \(\mathrm{CE}(x_G)\le\mathrm{CE}(x_J)\) reads \(J(x_G)+\pi(x_G)\le J^*+\pi(x_J)\). If \(u\) is concave, Jensen gives \(\mathbb{E}[u(c)]\le u(J)\), and since \(u\) is decreasing, \(\mathrm{CE}\ge J\), so \(\pi\ge 0\). □

**Sharpness.** On a two-design menu, take \(B\) with mean \(J^*\) and premium \(\pi_B\), and \(A\) with a sure cost \(J^*+\Delta\), so \(\pi_A=0\). Growth picks \(A\) iff \(\Delta<\pi_B\), with gap \(\Delta\). The gap therefore reaches any value below \(\pi(x_J)\), and SG1 cannot be improved on menus.

**Size of the premium (KNOWN: Pratt 1964).** For small shared noise, \(\pi(x)=\tfrac{A(J)}{2}\mathrm{Var}(c(x,\cdot))+O(\mathbb{E}|c-J|^3)\), with \(A=u''/u'\), the risk aversion of the map in cost units. For an affine offspring map \(\varphi=1+s(b-c)\), \(A=s/\varphi=|u'|\). In general \(A=|u'|+\varphi''/\varphi'\). A log-affine map \(\varphi=e^{-\alpha c}\) has \(A=0\). The checks confirm the leading term on a discrete per-generation factor (relative error \(2\times10^{-5}\) at \(\eta=0.2\), `tools/selection_gap_checks.py` item 5).

**Theorem SG2 (PROVED in-model; smooth interior case).** Let \(D\subset\mathbb{R}^d\) be convex, \(J\) differentiable and \(m\)-strongly convex on \(D\), \(x_G\) interior, and \(\pi\) differentiable at \(x_G\). Then
\[
J(x_G)-J^*\le\frac{|\nabla\pi(x_G)|^2}{2m},\qquad |x_G-x_J|\le\frac{|\nabla\pi(x_G)|}{m}.
\]
Equality holds in the first for \(J=J^*+\tfrac m2|x-x_J|^2\) and affine \(\pi\).

*Proof.* At the interior minimum of \(\mathrm{CE}=J+\pi\), \(\nabla J(x_G)=-\nabla\pi(x_G)\). Strong convexity gives \(J(y)\ge J(x_G)+\nabla J(x_G)\cdot(y-x_G)+\tfrac m2|y-x_G|^2\ge J(x_G)-|\nabla J(x_G)|^2/(2m)\) for every \(y\in D\). Put \(y=x_J\). For the displacement, first-order optimality of \(x_J\) on convex \(D\) gives \(\nabla J(x_J)\cdot(x_G-x_J)\ge 0\). Strong monotonicity then gives \(m|x_G-x_J|^2\le(\nabla J(x_G)-\nabla J(x_J))\cdot(x_G-x_J)\le|\nabla\pi(x_G)|\,|x_G-x_J|\). For the equality case, the minimizer of \(\tfrac m2|x|^2-g\cdot x\) is \(g/m\), with gap \(|g|^2/(2m)\). □

The inequality is the strong-convexity gradient bound (KNOWN: Nesterov 2004, Thm 2.1.10, stated on \(\mathbb{R}^n\) with \(y=x^*\); on a convex \(D\) the one-line argument above gives the same bound), and it has the form of CT34 (iii)'s regret \((\varepsilon L)^2/(2\mu)\) (`THEORY.md:53`). With \(\pi\approx\tfrac A2\mathrm{Var}\), the smooth gap is about \(A^2|\nabla\mathrm{Var}|^2/(8m)\), second order in the risk aversion. The design moves to first order. Read against THEORY §3's design band \(\sqrt{2\varepsilon J^*/H_{ii}}\) (`THEORY.md:55`), the cost gap and the design displacement therefore have to be checked separately. The check runs the bound on 223 random interior instances with nonlinear \(\pi\) (item 4).

## 2. When the gap is exactly zero

**(i) Deterministic cost per design.** \(\lambda=u(J)\), and \(u\) is decreasing, so \(\arg\max\lambda=\arg\min J\) for every decreasing map. The SEL-EXCESS setting (fixed fitness per genotype; Iwasa 1988; Sella and Hirsh 2005) is this case.

**(ii) Log-affine fitness, shared noise.** \(\log W=r-\alpha c\) gives \(\lambda=r-\alpha J\) at any size of noise shared by a design's carriers. This is the exponential map of `theory/GROWTH_BRIDGE.md` §3 and CT43 (i), and it assumes the cost. It does not hold for noise independent across individuals. With an infinite population the growth factor is then the mean offspring number, \(\lambda=\log\mathbb{E}[e^{-\alpha c}]+r=r-\alpha J+\tfrac{\alpha^2}{2}\mathrm{Var}(c)+\dots\), which favours variance (\(\pi<0\)). Example, \(\alpha=1\), \(r=0\): a sure cost of 1 gives \(-1\); a mean of 1.03 with variance 0.1 gives about \(-0.98\) (exactly \(-1.03+\log\cosh\sqrt{0.1}=-0.98081\) for a two-point distribution). Growth picks the costlier design, a gap of 0.03 (item 6).

**(iii) Idiosyncratic noise, affine offspring, infinite population.** With \(\omega\) independent across individuals, the population's growth factor is the mean offspring number, so \(\lambda=\log\mathbb{E}[\varphi(c)]=\log(1+s(b-J))\), maximized at \(x_J\) (item 6). At finite \(N\), within-generation variance in offspring number lowers effective fitness by about \(\mathrm{Var}(W)/N\) (KNOWN: Gillespie 1974). In cost units that is a fractional gap of about \(\Delta\mathrm{Var}(W)/(N\sigma)\), a cost gap of \(J^*\Delta\mathrm{Var}(W)/(N\sigma)\), against a band \(10/(\sigma N_e)\), a ratio of \(\Delta\mathrm{Var}(W)\,N_e/(10N)\). It does not grow with \(\sigma\). With \(N_e\approx N\), it stays inside the band while the two designs' offspring variances differ by less than about 10. This is the diffusion approximation as Gillespie uses it, not a bound proved here.

So "fitness linear in the cost", the wording of `CORE.md:124`, needs a qualifier once the cost is noisy. Offspring linear in cost gives \(\arg\min J\) under (i) and (iii); log fitness linear in cost gives it under (i) and under shared noise; neither does in general when noise is mixed.

## 3. Band units, and where the growth optimum leaves the band

**Multiplicative-noise class (PROVED in-model).** Per-capita growth falls linearly in the cost rate with shared noise: \(dN/N=(r-\alpha J(x))\,dt-\alpha\eta(x)\,dB\). Itô gives \(\lambda=r-\alpha J-\alpha^2\eta^2/2\). This is GB-diff of `theory/GROWTH_BRIDGE.md` §3 read in cost units, checked by a small-step factor in item 1. Hence \(\mathrm{CE}=J+\tfrac\alpha2\eta^2\) and \(\pi=\tfrac\alpha2\eta^2\) exactly. THEORY §3 (a) defines \(\sigma\) as the fractional change in growth per fractional change in \(J\). Here "growth" is read as the per-generation factor \(W\), so its fractional change is \(\Delta\log W\), the selection coefficient per generation, as item (c) uses it with \(s=\sigma\varepsilon\) (`THEORY.md:48`). With time in generations, \(\sigma=\alpha J^*\). Write \(\mathrm{CV}^2=\eta^2(x_J)/J^{*2}\) for the cost-optimal design's shared variance per generation over its squared cost per generation. Both \(\sigma\) and \(\mathrm{CV}^2\) are per generation, so \(\mathrm{CV}^2\) depends on the choice of generation as the time unit (a variance rate over a squared cost rate scales with the unit).

- **Menus, kinks, corners.** The fractional premium is \(\pi(x_J)/J^*=\sigma\,\mathrm{CV}^2/2\). By SG1 the growth optimum lies in the band for every menu with this cost-optimal design whenever \(\sigma\,\mathrm{CV}^2\le 2(\varepsilon+\delta)\). With \(\delta=0\) that is \(\sigma^2N_e\,\mathrm{CV}^2\le 20\). By the sharpness construction, whenever \(\sigma\,\mathrm{CV}^2>2(\varepsilon+\delta)\) some two-design menu puts it outside. The condition is sharp over menus.
- **Smooth well.** If \(J\) is \(m\)-strongly convex (in currency per squared design unit) and \(\nabla\eta^2\) is bounded by \(G\) near \(x_G\), SG2 gives a fractional gap of at most \(\sigma^2G^2/(8mJ^{*3})\). It is inside when this is at most \(\varepsilon+\delta\). For a quadratic \(J\) and affine \(\eta^2\) the gap equals the bound.

**Counterexample 1, a menu (worked).** \(\sigma=1\), \(N_e=1000\), so \(\varepsilon=0.01\); \(J^*=1\), \(\alpha=1\). Design \(B\) has mean cost 1 and \(\eta^2=0.1\) (CV about 0.32). Design \(A\) has a sure cost of 1.03. \(\mathrm{CE}_B=1.05>\mathrm{CE}_A=1.03\), so growth picks \(A\). The gap is 0.03, three times the band. \(\sigma^2N_e\mathrm{CV}^2/20=5\). Every \(\Delta\in(0.01,0.05)\) does the same (item 2).

**Counterexample 2, a smooth well (worked).** Same \(\sigma,N_e,J^*,\alpha\). \(J=1+x^2/2\) (\(m=1\)), \(\eta^2(x)=0.1-0.4x\), on \(D=[-1,0.25]\) (\(\eta^2\ge0\) on \(D\); \(x_G=0.2\) and \(x_J=0\) interior). Then \(x_G=\alpha g/(2m)=0.2\), \(\eta^2(x_G)=0.02\ge0\), and the gap is \(\alpha^2g^2/(8m)=0.02\), twice the band. With \(g=0.1\) the gap is 0.00125, inside (item 3).

**Reading.** At a fixed shared CV, the kinked ratio \(\sigma^2N_e\mathrm{CV}^2/20\) rises with both \(\sigma\) and \(N_e\). Qualification under THEORY §3 needs \(\sigma N_e\) large enough for the band to exclude a rival. That same strength makes a fixed shared risk more visible to selection. The hypothesis read against \(J\) therefore needs a stated bound on shared cost noise, or a log-affine cost-to-fitness map with no independent noise, in the class's preregistration. Weak selection per generation at a fixed band (\(\sigma\to0\) with \(\sigma N_e\) fixed) sends the ratio to 0. This is the sense in which a small-variance, weak-selection expansion puts the growth optimum inside the band. The shared-noise premium \(\pi\) can also be read as a cost left out of \(J\): condition 3 of `CORE.md` §5 (a cost that includes the relevant terms). Adding \(\pi\) to the term list makes growth and cost agree again, at the price of a term that depends on the fitness map.

## 4. Shared ruin, and mixtures

**Counterexample 3, shared ruin (PROVED in-model).** Suppose ruin is shared by every carrier of a design: one environment state sends \(W=0\) for all of them, with chance \(p(x)>0\) per generation. Then \(\lambda(x)=-\infty\) (with \(\log 0=-\infty\); `theory/GROWTH_BRIDGE.md` §4 already notes this sits outside H2). The cost's cap \(P(\mathrm{ruin})\le\varepsilon_r\) admits \(p\in(0,\varepsilon_r]\). If \(p(x_J)>0\), as it can be whenever the cap admits any ruin at all, growth never picks \(x_J\). The growth optimum, if any design has finite growth, is a design with \(p=0\). Its gap \(J(x_0)-J^*\) is the cost of removing the shared ruin, which the band does not bound. Example: \(x_J\) at cost 1 with \(p=\varepsilon_r\), and the cheapest zero-shared-ruin design at cost 1.5. The gap is 0.5, outside every band with \(\varepsilon+\delta<0.5\) (\(\delta=0\): \(\sigma N_e>20\)). Ruin that strikes individuals independently only lowers mean offspring and falls under §2 (iii).

**Counterexample 4, mixtures (KNOWN, already in the repository).** Under a shared shock, growth can pick a mixed population (CT42, \(q^\star=0.26\); Cohen 1966; `theory/REPRESENTATION.md` R2). A linear expected cost on the simplex does not pick it. Not reworked here.

## 5. The SEL-EXCESS step: from near-quadratic to the exact-quadratic identity

SEL-EXCESS (`measurement/CLAIM_MAP_v2.md:1005`) has the exact-quadratic identity machine-checked (`formal/lean/GTAO/Equipartition.lean`, `gibbs_excess_quadratic`). It leaves the near-quadratic step open.

**Theorem SG3 (PROVED in-model; KNOWN as Laplace's method, Wong 2001).** Let \(D\subset\mathbb{R}^d\) be measurable, and let the stationary weight be \(\pi_\beta(dx)\propto e^{-\beta J(x)}\rho_0(x)\,dx\). Assume:

- (a) \(J\) attains its minimum \(J^*\) at a single point \(x^*\) interior to \(D\);
- (b) \(J\) is \(C^2\) near \(x^*\) with a positive definite Hessian \(H\);
- (c) \(\rho_0\) is continuous near \(x^*\) with \(\rho_0(x^*)>0\), and bounded there;
- (d) \(\inf_{|x-x^*|\ge r}(J-J^*)>0\) for every \(r>0\);
- (e) \(\int_D(1+|J|)e^{-\beta_0J}\rho_0<\infty\) for some \(\beta_0\).

Then \(\beta\,(\mathbb{E}_{\pi_\beta}[J]-J^*)\to d/2\) as \(\beta\to\infty\).

*Proof.* Write \(q=J-J^*\). Then \(\mathbb{E}[q]=N_\beta/Z_\beta\), with \(N_\beta=\int q\,e^{-\beta q}\rho_0\) and \(Z_\beta=\int e^{-\beta q}\rho_0\).

1. *Local bounds.* Let \(0<h_-\le h_+\) be the extreme eigenvalues of \(H\). By (b) there is \(r>0\) with \(\tfrac{h_-}{4}|y|^2\le q(x^*+y)\le h_+|y|^2\) for \(|y|<r\).
2. *Inner part.* Substitute \(y=z/\sqrt\beta\) and multiply both inner integrals by \(\beta^{d/2}\) (and \(N\) also by \(\beta\)). The integrands tend pointwise to \(\tfrac12z^\top Hz\,e^{-\frac12z^\top Hz}\rho_0(x^*)\) and \(e^{-\frac12z^\top Hz}\rho_0(x^*)\). They are dominated by \(C|z|^2e^{-h_-|z|^2/4}\) and \(Ce^{-h_-|z|^2/4}\). By dominated convergence the scaled inner integrals tend to \(\rho_0(x^*)\int\tfrac12z^\top Hz\,e^{-\frac12z^\top Hz}dz\) and \(\rho_0(x^*)\int e^{-\frac12z^\top Hz}dz\).
3. *Tails.* On \(|y|\ge r\), \(q\ge c_r>0\) by (d). For \(\beta>2\beta_0\), \(e^{-\beta q}\le e^{-(\beta-\beta_0)c_r}e^{-\beta_0q}\) and \(q\,e^{-\beta q}\le e^{-(\beta/2-\beta_0)c_r}\,\sup_{t\ge0}t\,e^{-\beta t/2}\,e^{-\beta_0q}\). By (e) both tails are \(O(e^{-\kappa\beta})\) for some \(\kappa>0\), and they vanish after the polynomial scaling.
4. *Ratio.* \(\beta N_\beta/Z_\beta\) tends to the Gaussian mean of \(\tfrac12z^\top Hz\), which is \(d/2\). That is `gibbs_excess_quadratic` at \(\beta=1\). □

No Morse chart is needed; \(C^2\) at the minimum suffices. What this proves is the limit. A rate, \(d/(2\beta)+O(\beta^{-2})\) under more smoothness, is the standard Laplace expansion (Wong 2001). It is not proved here. A bound at finite \(\beta\) is not shown yet.

**Where the step does not hold (PROVED in-model).** Each counterexample changes one hypothesis.

- A degenerate minimum, \(q=|x|^4\), is homogeneous of degree 4. It gives \(d/(4\beta)\) exactly (`gibbs_mean_homog` with \(p=4\)).
- A boundary minimum with non-zero slope, \(q=x\) on \(x\ge0\), gives \(1/\beta\) for that coordinate: a direct integral, \(\int_0^\infty x e^{-\beta x}dx/\int_0^\infty e^{-\beta x}dx=1/\beta\). It is also `gibbs_mean_homog` with \(q=|x|\), \(p=1\), on \(\mathbb{R}\) (continuous, nonnegative, positive off 0, degree-1 homogeneous for \(r>0\)), since by evenness \(|x|\) under \(e^{-\beta|x|}\) on \(\mathbb{R}\) has the same distribution as \(x\) under \(e^{-\beta x}\) on \(x\ge0\). The evenness step is not in Lean.
- A finite menu with gap \(\Delta\) gives an excess of order \(e^{-\beta\Delta}\), not \(d/(2\beta)\): in-model, by direct computation; not in Lean.

Checked: \(\beta\mathbb{E}[q]\) is 0.49818 and 0.49982 at \(\beta=10^3,10^4\) for an asymmetric \(C^2\) well in \(d=1\). It is 0.99140 at \(\beta=400\) in \(d=2\), 0.250000 for the quartic and 0.99975 for the boundary slope (item 7).

**With shared noise.** If the stationary distribution over designs is Boltzmann in the growth objective, \(\propto e^{-\beta\,\mathrm{CE}}\), SG3 applied to \(\mathrm{CE}\) puts its limit at \(x_G\). Then \(\mathbb{E}[J]\to J(x_G)\), and the measured excess over \(J^*\) is the gap of §1–§3 plus a term of order \(1/\beta\). That term's coefficient is \(d/2\) only when \(\nabla J(x_G)=0\); the rest of it is not worked out here. Whether the origination–fixation chain has that Boltzmann form under shared environmental noise is not shown yet. KNOWN pieces: in a haploid model with fluctuating selection the type with the larger geometric-mean fitness is favored (Gillespie 1973), and fixation under temporally fluctuating selection in small populations is treated by Karlin and Levikson 1974.

## 6. Scored against the prereg

The miss rule is `PREREG.md`, G1. Every row is a `CONSISTENCY_CHECK`, with information about 0. This is not a hit.

| id | locked | outcome | miss |
|---|---|---|---|
| P1 | exact bound, sharp on menus | as locked (SG1) | none |
| P2 | smooth gap \(\le|\nabla\pi|^2/(2m)\), equality case | as locked (SG2); a displacement bound added | none |
| P3 | ratio \(\sigma^2N_e\eta^2/(20J^{*2})\) | as locked; the condition is sharp over menus | none |
| P4 | three exact-agreement cases | as locked, within the prereg's shared-noise setting for (ii); the finite-\(N\) term is Gillespie's approximation, not proved here. The first RESULTS text stated (ii) "at any noise"; the independent read found that false for independent noise, corrected in §2 (ii) | none for the prereg; a scope overclaim in RESULTS, corrected |
| P5 | shared ruin gives \(-\infty\) | as locked (needs only \(p(x_J)>0\)) | none |
| P6 | Laplace limit; quartic \(d/4\); boundary \(1/\beta\) | as locked; finite-\(\beta\) bound not claimed | none |

## 7. What is proved, and what is not shown yet

**Proved in-model:** SG1 with its sharpness, SG2 with its equality case, the multiplicative-noise premium, the band conditions of §3 in that class, counterexamples 1–3, and SG3 with its three boundary cases.

**KNOWN:**

- Lewontin and Cohen 1969 (growth is an expected log);
- Pratt 1964 (premium \(\approx\tfrac A2\mathrm{Var}\));
- Markowitz 1952 (mean–variance trade);
- Kelly 1956 (growth-optimal stake);
- Gillespie 1973, 1974 (geometric mean; within-generation variance);
- Karlin and Levikson 1974;
- Iwasa 1988 and Sella and Hirsh 2005 (Boltzmann distribution with fixed fitness);
- Nesterov 2004 (strong-convexity gradient bound);
- Wong 2001 (Laplace's method);
- Cohen 1966 and CT42 (mixtures).

**Not shown yet:**

- a finite-\(\beta\) bound for SEL-EXCESS;
- the Boltzmann form of the stationary distribution under shared noise;
- the \(1/\beta\) coefficient when the two optima differ;
- a proved finite-\(N\) version of §2 (iii);
- any real class's shared CV, \(\sigma\) or \(N_e\);
- whether any real system's cost-to-fitness map is log-affine.

None of this measures a real system. The hypothesis stays untested.

## 8. Prior art, DOIs resolved on Crossref 29 November 2026

Already credited in the repository: Kelly 1956, doi 10.1002/j.1538-7305.1956.tb03809.x; Lewontin and Cohen 1969, doi 10.1073/pnas.62.4.1056; Gillespie 1974, doi 10.1093/genetics/76.3.601; Iwasa 1988, doi 10.1016/S0022-5193(88)80243-1; Sella and Hirsh 2005, doi 10.1073/pnas.0501865102; Cohen 1966 (`theory/GROWTH_BRIDGE.md` §7).

New here:

- Pratt 1964, "Risk Aversion in the Small and in the Large", doi 10.2307/1913738.
- Markowitz 1952, "Portfolio Selection", doi 10.1111/j.1540-6261.1952.tb01525.x.
- Gillespie 1973, "Natural selection with varying selection coefficients – a haploid model", doi 10.1017/S001667230001329X.
- Karlin and Levikson 1974, "Temporal fluctuations in selection intensities: case of small population size", doi 10.1016/0040-5809(74)90017-3.
- Nesterov 2004, *Introductory Lectures on Convex Optimization*, doi 10.1007/978-1-4419-8853-9.
- Wong 2001, *Asymptotic Approximations of Integrals*, doi 10.1137/1.9780898719260.

What this note adds is the reading in the theory's own terms: the gap bound in cost units, the band conditions in \(\sigma\), \(N_e\) and the shared CV, the worked counterexamples against the §3 band, and the SEL-EXCESS limit with its boundary cases.
