# The least entropy production of a two-way coupled network, as a convex program

*Saturday 5 December 2026 (America/New_York). A packaging note for a result proved independently by two author sessions on 4 December 2026 (gpt-6.2-astra, eq. 4 of its solve; claude-opus-5-5, B3 of its solve), working blind to each other outside this repository. Each solve was partly cross-reviewed by the other. The maintaining agent re-checked both directions with its own code. It changes no locked file, not `THEORY.md`, and not the hypothesis sentence.*

**Result (NETWORK-FLOOR).** Take a finite Markov jump network on states \(z\). Some channels are *fixed*, with rates \(w_e\) that may depend on the whole state: for example, world transitions whose rates depend on the memory, which is a world the memory steers. The other channels are *designable*: here, the memory's own transitions, which may depend on the world state. Charge all reservoir entropy, with local detailed balance on every channel. In the full-support class, the least steady total entropy production rate at expected loss at most \(D\) is

$$\Psi(D)=\min_{p}\ S_F(p),\qquad S_F(p)=\sum_{e\in\text{fixed}}\bigl(p_z w_e-p_{z'}w_{\bar e}\bigr)\ln\frac{p_z w_e}{p_{z'}w_{\bar e}},$$

over joint distributions \(p\) that are balanced (the fixed channels' net probability flow into each designable block, here each world state \(x\), is zero) and that have \(\mathbb{E}_p\ell\le D\). \(S_F\) is convex in \(p\) and the constraints are linear, so \(\Psi\) is a convex program, and \(\Psi\) is convex and nonincreasing in \(D\). Fast designable channels approach it.

**Proof in three lines.**
- **Converse.** At any stationary design the total entropy production is \(S_F(p)\) plus the designable channels' own production, which is \(\ge0\). The realized \(p\) is balanced, because designable moves do not change the block.
- **Achievability.** For any balanced positive \(p\), route the required block currents on a tree of designable channels with traffic \(t\). This realizes \(p\) exactly, and their production falls as \(1/t\).
- **Convexity.** Each term \((a-b)\ln(a/b)\) is jointly convex in \((a,b)\), and \(a,b\) are linear in \(p\).

**One-way limit.** If the fixed rates do not depend on the memory (an exogenous world with stationary distribution \(\pi\)), balance forces \(p=\pi\circ q\). Then \(S_F(\pi\circ q)=\sigma_{\rm world}+\sum_{x\ne y}\pi_xL_{xy}\,\mathrm{KL}(q_x\Vert q_y)\) exactly. So \(\Psi\) reduces to the world's own production plus the FLUX-FLOOR program of `theory/flux-floor-2026-12-04/NOTE.md`. Both Mission 2 solves recovered the BLIND-RULE thresholds 8.729469 and 2.026969 from this limit.

## What is ours and what is not

- **KNOWN (the inner step).** For a fixed target \(p^*\), the least entropy production with free ancillary control equals the fixed channels' production at \(p^*\). Each control link contributes \(\ge0\), and the minimum is reached by fast reversible control. This is Horowitz, Zhou and England, PRE 95, 042102 (2017), eq. (10), [arXiv:1703.04722](https://arxiv.org/abs/1703.04722). It is unified across control mechanisms in Horowitz and England, Entropy 19, 333 (2017), [arXiv:1707.00367](https://arxiv.org/abs/1707.00367). Link-wise positivity: Shiraishi and Sagawa, PRE 91, 012130 (2015).
- **KNOWN (the bookkeeping).** Cut accounting and nesting of information flows: Horowitz and Esposito, PRX 4, 031015 (2014); Horowitz, J. Stat. Mech. P03006 (2015); Ptaszyński and Esposito, PRL 122, 150603 (2019).
- **Not found after search (5 December 2026), so treated as new but small.** Three steps are ours: restricting the designable channels to one part's own moves, so that the reachable set is the linear balance constraint; admitting fixed channels that respond to the designable part (two-way coupling); and minimizing over that set under a loss cap. Together they give a convex program whose one-way limit is FLUX-FLOOR.

**What it does not give.** It is a floor on *total* production. Under feedback the memory's own heat has no positive floor (`CORE.md` §3), although its entropy flow has a sharp, possibly negative, floor over the same set. When the designable part sees the world only through a sensor, indistinguishable states must share rates. That constraint is dropped here, so \(\Psi\) is then only a lower bound. The sensor case is `theory/sensor-price-2026-12-05/NOTE.md`.

## Reproduce

`python3 theory/network-floor-2026-12-05/network_floor_check.py` (about 1 s; output `network_floor_check.out`; run by `tools/test_network_floor_check.py`):
- Converse on 3000 random steered networks: minimum of total production minus \(S_F(p)\) is \(\ge0\), and the balance residual is below \(10^{-13}\).
- Achievability: the realized \(p\) matches to \(10^{-13}\), and total production falls from 2.816768 to 1.774133 against \(S_F(p)=1.772714\) as traffic goes 1 → 1000.
- Midpoint convexity on 2000 random pairs.
- The one-way identity on 500 random worlds, to \(3\times10^{-15}\).

`bipartite.py` evaluates any bipartite network.
