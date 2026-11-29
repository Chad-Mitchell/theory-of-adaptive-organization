# Derivation: pricing each actuator, and what is and is not derived

*Saturday 28 November 2026 (America/New_York). Written after the lock (`PREREG.md`, sha256 and lock commit in `LOCK.txt`) and after the helper hashes (`checks/OUTPUTS.hashes.txt`). Checks: `checks/apc_*.py`, outputs in `checks/run/`. Lean: `lean/APC.lean`, output `lean/APC.out`. Same-agent work, no independent read yet.*

## 1. What is derived

**Setup.** The chain, prices and symbols are those of `PREREG.md` section 1. For a placement \(S\) the free-of-price cost is \(J_{\mathrm{LQ}}(S)=\sigma^2\,\mathrm{tr}\,P_{yy}\), where \(P\) is the stabilizing solution of the Riccati equation for \((A,B_S,Q,r)\). The priced cost is \(J_c(S)=J_{\mathrm{LQ}}(S)+c|S|\) (arm U) or \(J_{\mathrm{LQ}}(S)+an|S|\) (arm CH).

**D1. A larger actuator set does not raise the optimal cost (Lean `APC.inf_mono`).** If \(T\subseteq U\) are control sets, \(\inf_U\le\inf_T\). With \(B_{S'}\supseteq B_S\) the controls \(u\) of \(S\) embed in those of \(S'\) (extra inputs zero), so \(J_{\mathrm{LQ}}(S')\le J_{\mathrm{LQ}}(S)\), hence \(J^*(m)=\min_{|S|=m}J_{\mathrm{LQ}}\) is non-increasing in \(m\). At \(c=0\) the dense array is therefore always a minimizer, so the dense end of AC-2 is a statement about how large \(c\) must be before any actuator is dropped, not about whether it is.

**D2. The minimizing count is non-increasing in the price (Lean `APC.argmin_antitone`).** If \(m_1\) minimizes \(J^*(m)+c_1m\), \(m_2\) minimizes \(J^*(m)+c_2m\), and \(c_1<c_2\), then \(m_2\le m_1\). This holds for any \(J^*\), so "the count falls as the price rises" is not new and not a TEST; AC-3 (the fall is gradual, not all-or-nothing) and AC-6 (its power-law form) are the content.

**D3. The integer stabilizability test (Lean `APC.node_of_dvd`).** The open-loop modes have shape \(v^{(j)}_k=\sin(kj\pi/(n+1))\) and distinct \(\omega_j\). If \(kj\equiv0\pmod{n+1}\) for every \(k\in S\), the shape is zero at every actuator, the mode is uncontrollable, and \(J_{\mathrm{LQ}}(S)=+\infty\). With distinct \(\omega_j\) the converse holds (PBH, one shape per eigenvalue), so the test is exact: for example \(n=3\), \(S=\{2\}\) and \(j=2\). The Lean step covers the zero shape under divisibility; the rest (zero shape implies uncontrollable implies \(J=+\infty\), and the converse) is by hand.

**D4. The cell model behind the hand estimate (Lean `APC.cell_minimizer`; the model form is assumed, not derived).** If a cell of \(\ell\) stores served by one actuator costs \(A\ell^3\) in total, the cost per store of an equally spaced array with upkeep \(c\) is \(f(\ell)=A\ell^2+c/\ell\). For \(2A\ell^{*3}=c\) one has \(f(\ell)\ge f(\ell^*)\) for every \(\ell>0\) (Lean), so \(\ell^*=(c/2A)^{1/3}\), independent of \(n\): density \(\rho^*=1/\ell^*\) and \(\zeta^*\) of order \(\ell^{*-2}\) at the band top do not depend on \(n\). With a price \(an\) per actuator the same step gives \(\ell^*\propto n^{1/3}\), so \(m^*\propto n^{2/3}\) and the band-top damping falls as \(n^{-2/3}\). This is the hand estimate of `PREREG.md`; the lock's Outcome S says \(\zeta^*\) of order \(1/\ell^*\) (`PREREG.md:72`), while this step gives \(\ell^{*-2}\), and the data fit \(\ell^{*-2}\) (\(-0.68/0.344\approx-1.97\), post-hoc; the lock is not edited); what it assumes (a cost \(\propto\ell^3\) per cell, no interaction between cells) is exactly what the computation tests. The merged chain's arm E gave cost per store \(\propto n^2\) (diagnostic (7) there), which is the \(\ell^3\) per cell.

## 2. What is computed, not derived

\(J^*(m)\) for \(n\le14\) by exhaustive search over all \(2^n\) placements, and for \(n\) up to 48 by the locked relocation search (best found, validated by AC-8 against the exhaustive table at \(n=12,14\)). The Riccati solution is `scipy.linalg.solve_continuous_are`; every solve's relative residual is checked against \(10^{-8}\) (flag list in `checks/run/apc_results.out`). The toy runs (`checks/apc_toy.out`) check a closed form (all stores), a second route (Lyapunov) and the exhaustive table against the search at \(n=6\).

## 3. What is not derived

- The cost of a sparse placement in closed form. The all-store array alone has one (the merged chain's arm D).
- That the exponent \(1/3\) holds; AC-6 measures \(\beta\).
- Any information price from the closed-loop signal. Sensing is free and noiseless (S-INFO), so the learning rate of an actuator's read is not defined; the prices \(c\), \(a\) are in the system's own currency.
- That an optimal gain needs a read of every store (arm CH assumes it; sparsity-promoting gains, Lin, Fardad and Jovanović 2013, are prior art and not run).
- Anything about real systems, quantum theory, gravity or interactions.
