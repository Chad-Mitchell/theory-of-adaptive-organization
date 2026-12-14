# Two judges, one telegraph, a free coupling

*14 December 2026. A self-check, not an independent review. The hypothesis sentence is unchanged.*

**NUMERICALLY CHECKED**, under two assumptions that do the work. The coupling is free: it enters the flip rates and is not given a separate link price. The drop at strong coupling is mean-field, and it is conditional on the telegraph.

A world bit flips at rate \(r\) each way. Two judges flip at
\[
\frac{\gamma}{2}\bigl(1-s\tanh(h x+k s_{\mathrm{other}})\bigr).
\]
Heat is the entropy production of those flips. On a grid of spacing \(0.05\), at \(r=1\) and correlation \(0.5\), the heat per judge falls by \(11.2\%\) at \(\gamma=4\) (1.0155 to 0.9019), by \(21.2\%\) at \(\gamma=8\) (0.7622 to 0.6003), and by \(24.4\%\) at \(\gamma=16\) (0.6606 to 0.4996). A quoted band of \(31\)–\(43\%\) is not this grid. As \(\gamma\) grows, a lone judge approaches the same floor, so a cut of this kind needs a finite relaxation rate.

In the conditional mean field, \(\mathrm dm/\mathrm dt=\gamma\bigl(-m+\tanh(k m+h x)\bigr)\). At \(r=0.25\), \(\gamma=8\), \(h=0.4\), the correlation is \(0.682\) at \(k=1.6\) and \(0.117\) at \(k=1.81\). The quoted location \(1.653\) is not this drop.

Zhang and Barato (J. Stat. Mech. 2016, 113207, arXiv:1607.04602) treat an Ising model as a sensor of a field and track entropy production through a transition. They do not give these cuts. Once the link is priced, a central record can beat separate copies: that comparison is the pooling paragraph of `CORE.md`.

`python3 theory/keepers-2026-12-13/code/coupled_judges_checks.py` recomputes the grid and the mean-field drop and prints `ALL COUPLED JUDGE CHECKS PASS`.
