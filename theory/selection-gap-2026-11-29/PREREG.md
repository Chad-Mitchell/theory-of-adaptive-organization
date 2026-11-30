# PREREG (CONSISTENCY_CHECK): growth-optimal design against the cost minimum and the THEORY §3 band

*Sunday 29 November 2026, America/New_York. Written and committed before `RESULTS.md` in this folder. A calculation worked out by hand, not a run on data or a simulation. It edits no locked file. `CORE.md:7` and `THEORY.md` are not touched.*

## Gate

**Label: `CONSISTENCY_CHECK` (fails G2).** The author sketched the derivation of P1–P6 before writing this file, so the outcomes are close to fixed by the formulas they start from. Per `process/PREREG_GATE.md` §2–§3 this is logged as a consistency check with one ledger line. No hit is claimed from it, and no gate read is owed. The file exists so that the predicted forms are on record before the written result, and so that a reader can see which parts the written proof changed.

| Field | Entry |
|---|---|
| G1. Miss | Any of P1–P6 below that the written derivation does not establish as stated, or establishes only under an extra condition not listed here, is a miss of this file. Rough odds: low for P1, P2, P4, P6; moderate for the exact constant in P3 and for P5's scope. |
| G2. Not an identity | Fails, as said above: sketched before the lock. |
| G3. Named rival | `theory/GROWTH_BRIDGE.md` §3, §6 (growth and expected-cost argmaxes differ; no size of the gap and no band condition) and `CORE.md:31` ("Growth and that currency have different argmins"). The rival reading this file tests against: "the growth gap is of first order in the noise wherever it is non-zero". |
| G4. Reach | (b): `CORE.md:31`, `CORE.md:124` and the SEL-EXCESS row (`measurement/CLAIM_MAP_v2.md:1005`). No real system. |
| G5. Next step | If P1–P3 hold: state the band condition in the ledger and name the class-specific numbers a DATA-ONE prereg would need (CV of per-generation cost, σ, N_e). If they miss: record the miss and the needed extra condition. |

## Setting

Designs \(x\) in a set \(D\). Time unit one generation. Realized cost \(c(x,\omega)\) per generation in the theory's currency, \(J(x)=\mathbb{E}[c(x,\omega)]\), \(J^*=\min J\) at \(x_J\). Offspring factor \(W=\varphi(c)\), \(\varphi>0\) strictly decreasing, \(u=\log\varphi\). Long-run growth \(\lambda(x)=\mathbb{E}[\log W]\) (Lewontin and Cohen 1969) when the noise \(\omega\) is shared by every carrier of a design. Growth optimum \(x_G=\arg\max\lambda\). Cost certainty equivalent \(\mathrm{CE}(x)=u^{-1}(\lambda(x))\), premium \(\pi(x)=\mathrm{CE}(x)-J(x)\). Band (THEORY §3, `THEORY.md:48`, `:55`): \(J(x)\le(1+\varepsilon+\delta)J^*\), \(\varepsilon=10/(\sigma N_e)\).

## Predictions

- **P1 (exact gap bound).** For any strictly decreasing \(\varphi\): \(0\le J(x_G)-J^*\le\pi(x_J)-\pi(x_G)\); if \(\log\varphi\) is concave, \(\le\pi(x_J)\). Sharp on two-design menus.
- **P2 (smooth interior gap is second order).** If \(J\) is \(m\)-strongly convex on a convex \(D\), \(x_G\) interior and \(J,\pi\) differentiable there: \(J(x_G)-J^*\le|\nabla\pi(x_G)|^2/(2m)\), with equality for quadratic \(J\) and affine \(\pi\). With \(\pi\approx(A/2)\mathrm{Var}\) (Pratt 1964) the gap is of order \(A^2\), not \(A\).
- **P3 (band units).** In the multiplicative-noise class \(dN/N=(r-\alpha J)\,dt-\alpha\eta\,dB\), \(\pi=(\alpha/2)\eta^2\) exactly, \(\sigma=\alpha J^*\), and the kinked-case ratio of premium to band is \(\sigma^2N_e\,\eta^2/(20J^{*2})\): it grows with selection strength.
- **P4 (exact agreement).** Gap zero when (i) the cost is deterministic per design, or (ii) \(\log W\) is affine in \(c\), or (iii) the noise is independent across individuals, \(\varphi\) affine, and the population infinite (finite \(N\): Gillespie 1974's within-generation term).
- **P5 (shared ruin).** If ruin is shared and the cost cap admits a ruin chance \(p\in(0,\varepsilon_r]\) at \(x_J\), growth is \(-\infty\) there; the growth optimum then sits at least the cost of the cheapest zero-shared-ruin design above \(J^*\), with no bound from the band.
- **P6 (SEL-EXCESS step).** Under a Boltzmann law \(\propto e^{-\beta J}\rho_0\), \(J\in C^2\) near a unique interior minimum with positive definite Hessian, \(\rho_0\) continuous and positive there, and an integrability condition: \(\beta(\mathbb{E}[J]-J^*)\to d/2\) as \(\beta\to\infty\) (Laplace's method, KNOWN). A degenerate quartic minimum gives \(d/4\); a boundary minimum with non-zero slope gives \(1/\beta\) per such coordinate. A bound at finite \(\beta\) is not claimed.
