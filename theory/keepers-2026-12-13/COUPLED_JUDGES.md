# Two judges, one telegraph, a free coupling

*14 December 2026. A self-check, not an independent review. The hypothesis sentence is unchanged.*

**NUMERICALLY CHECKED.** Two models. The coupling is free in both: it is not given a separate link price.

**Cost \(J=\) heat \(+\) stake \(\times\) error, \(N\) exchangeable memories.** Each memory is Glauber with field \(u x + k\) times the mean of the others, and bath rate at most \(G\). The coupling is conservative, so the heat per judge is exactly \(2 r u z\). Running the Dec 12–13 solver reproduces its own headline: at \(G=50\), stake \(8\), \(r=1\), uncoupled \(J=2.4676\), and the best coupling gives \(J=1.4546\) at \(N=20\), \(k=1.3\) (\(-41.1\%\)) and \(J=1.4100\) at \(N=100\), \(k=1.3\) (\(-42.9\%\)). The quoted band \(31\)–\(43\%\) is this drop in \(J\) at \(G=50\) across stakes; the \(42.9\%\) point is the one rerun here. The mean-field spinodal \(u=k q-\operatorname{atanh} q\), \(q=\sqrt{1-1/k}\), equals \(u=0.3\) at \(k=1.6530\).

**Heat at correlation \(0.5\), two judges, no stake.** Each flips at \((\gamma/2)(1-s\tanh(h x+k s_{\mathrm{other}}))\). A grid of spacing \(0.05\) cuts heat per judge by \(11.2\%\), \(21.2\%\) and \(24.4\%\) at \(\gamma=4,8,16\). That is a different quantity from \(J\), and a different range of \(\gamma\). A conditional mean-field trajectory at \(r=0.25\), \(\gamma=8\), \(h=0.4\) falls from correlation \(0.682\) at \(k=1.6\) to \(0.117\) at \(k=1.81\). That drop is not the spinodal value \(1.653\), which is the \(u=0.3\) root above.

Zhang and Barato (J. Stat. Mech. 2016, 113207, arXiv:1607.04602) treat an Ising model as a sensor of a field and track entropy production through a transition. They do not give these cuts. Once the link is priced, a central record can beat separate copies: that comparison is the pooling paragraph of `CORE.md`.

`python3 theory/keepers-2026-12-13/code/coupled_judges_checks.py` recomputes the exchangeable optima, the spinodal, the two-judge grid and the mean-field drop, and prints `ALL COUPLED JUDGE CHECKS PASS`. The Dec 12–13 working scripts are not in this pull request.
