# Claims for the all-level judge

*14 December 2026. One line per claim. `proved` is a proof in `NOTE.md`, `SNAP.md`, or `PROOFS.md` under the hypotheses named there. `numerical` is an exact fraction in a check script, or a float marked NUMERICAL in that script. `known` is published or already in this repository, with the credit used here.*

## Standing assumptions

These are the hypotheses that change the answer. A line below uses one of them only for the result that names it.

- Cooperative team: one designer minimizes the joint cost. A self-interested block also needs the stake share of the priced ruin term (CORE, many parties).
- One ex ante cap. Several task constraints can require more than two plans (CORE).
- Finite menus wherever Theorem Pε is invoked, and free ex ante lotteries for the dual equality. The diffusion statement that cap 0 need not have a finite price is CORE's curved-frontier caveat, an infinite set of stopping times, and it does not contradict Pε.
- Additive charge and additive ruin for separation, for the tie-break sums \((C,L,U)\), and for mixing in one block.
- For \(K(d)\): ruin occurs only when a reset fails, and the conditional failure probabilities add and stay in \([0,1]\).
- Fourth-root scaling uses the zero-discount scalar band, slack ruin, a common \((w,\sigma^2)\), and the assumed geometric lump schedule. A quoted hitting probability in that argument is for scalar Brownian motion.
- The static cap signal is \(\lambda^*\). The reset block price is \(d=\lambda-H(0)\). They are not the same scalar. At the example band the actions tie at \(d=1\), while \(\lambda=1+H(0)>1\) selects the safe reset.

- proved: With free ex ante lotteries, on a finite product menu with additive charge, additive ruin, and one ex ante cap, the lottery value \(V_\epsilon\) equals the maximum over \(\lambda\ge 0\) of the sum of the local priced minima, minus \(\lambda\epsilon\). On the repaired CE1 menu that maximum is 2 and the pure value is 3. The block prices are the decomposition of Dantzig and Wolfe 1960; the dual equality on a finite menu is Theorem Pε.
- proved: With child reports added componentwise, every tie resolution attains \(V_\epsilon\) if and only if \(U\le\epsilon\) at price \(0\), or \(L=U=\epsilon\) at a positive price.
- proved: Under additive charge and additive ruin, when a cap-feasible selection on the minimizing face is required, the designer attains it by randomizing in at most one block. Without additive ruin, CE2a is a counterexample: the public coin costs 1 at risk \(1/2\), and every single-block randomization that meets the cap has charge squared at least 2.
- numerical: At price \(0\), costs \(0,0\) and risks \(0,1/4\) both meet cap \(1/2\).
- numerical: Repaired CE1, spike \((1,0)\), has pure value \(3\), lottery value \(2\), and every profile risk in \(\{0,1/2,1\}\); action M is never priced-minimal.
- known: A priced minimizer that lands on a risk level solves the cap at that level (Everett 1963, sufficiency direction); the pure gap on the three-point menu is the one recomputed in ITEM_04.
- numerical: In CE1b the pure profile one-safe-one-cheap costs \(1\) at risk \(1/2\), and so does an independent weight \(1/2\); the weight is sufficient and not necessary.
- numerical: In CE2a every private plan with safe-probabilities \(uv\ge 1/2\) has charge squared at least \(2\), while the public coin attains charge \(1\) at risk \(1/2\).
- numerical: In CE2b the public value is \(10/21\) at price \(32/7\); any private plan of cost at most \(10/21\) has survival at most \(289/441<2/3\).
- proved: Common randomness is necessary if and only if no product distribution attains \(V_\epsilon\), on a finite product menu with linear charge, linear ruin, and one ex ante cap; one shared coin with one bias then suffices.
- numerical: In CE2c the product CS costs \(1\) at risk \(1/2\) and is optimal, while two joints with the same marginals have risks \(1/2\) and \(3/4\); own-failure price \(3\) selects CS after A's safe cost rises to \(2\).
- numerical: In CE3 the cap price is \(0\) and misses the token limit; quotas \((1,0)\) restore cost \(1\) at risk \(1/5\).
- numerical: In the two-leaf menu, both leaves sending costs \(1/4\) at risk \(0\). In the four-bit tree, a matched pairing has width \(6\) and a crossed pairing has width \(8\).
- known: Coarsest one-way messages are the row classes of G2 (KNOWN-IN-REPO); person-by-person optimality is necessary for a team optimum (Marschak and Radner 1972). Radner 1962: if the team payoff is concave and differentiable in the joint action, and the expected payoff is bounded above and locally finite, a stationary person-by-person rule is team-optimal. The quadratic-Gaussian case later in that paper is the one in which the optimal rules are linear. Neither is this finite cap.
- numerical: The positive chain at price \(3\) costs \(29/20\); least-risk tie-breaking at the endpoint price \(4\) costs \(69/20\).
- proved: In the reset model the continuation price \(d=\lambda-H(0)\) prices conditional reset failure, separates across blocks as \(K(d)\), and is the scalar passed down. It is not the static cap price \(\lambda^*\). Piunovskiy and Zhang, arXiv:2504.18387 (25 April 2025; accepted, Journal of Convex Analysis), give occupation-measure primal programs, a Lagrange dual, no duality gap under their conditions, and optimal \((J+1)\)-mixed strategies, for discounted impulse control of a deterministic semiflow. That paper does not contain this Brownian band or the identity \(d=\lambda-H(0)\).
- proved: \(F(b)=(w/\rho)[b^2-(2b/z)\tanh(zb/2)]\) is a bijection of \((0,\infty)\) onto \((0,\infty)\).
- proved: Lifetime ruin from conditional failure \(p\) and hitting chance \(s\) is \(R=sp/(1-s(1-p))\).
- proved: Every cap \(\epsilon>0\) is met by some continuation price with \(\lambda\ge 0\); caps above the zero-price risk are met with slack. The band attains the constrained minimum once \(H'\ge 0\) on \([0,b]\), from \(\sinh u/u\) increasing, so \(H(x)\le H(b)\) and resetting inside the band does not improve on \(H\). If every reset fails with probability at least some positive number, cap \(0\) has no finite supporting price: that is CORE's curved-frontier caveat on an infinite set of stopping times, and it does not contradict Pε. Piunovskiy and Zhang, arXiv:2504.18387, cover a Slater-type positive cap and one extra mixture weight on a deterministic semiflow, and do not contain this cap-0 failure.
- numerical: At \(e^b=2\), \(\cosh b=5/4\), \(\sinh b=3/4\), \(\operatorname{sech} b=4/5\), \(\tanh(b/2)=1/3\); safe and cheap tie at \(d=1\).
- numerical: Always-cheap risk is \(2/3\); a fresh cheap weight \(1/2\) gives risk \(1/2\); a one-time weight \(3/4\) gives risk \(1/2\); reusing \(3/4\) gives risk \(3/5\).
- numerical: Binding fresh weights at caps \(1/5\), \(1/2\), \(3/5\) are \(1/8\), \(1/2\), \(3/4\).
- numerical: NUMERICAL float. The solved \(H\) on the example band has ODE residual below \(10^{-9}\), smooth fit below \(10^{-12}\), and negative second derivative at the boundary; a price sweep drives risk from about \(0.945\) down to \(0\) on the example menu and down to about \(2.6\times 10^{-4}\) on a surely-failing reset.
- known: The fourth-root band and the zero-discount renewal rate are Dixit 1991 and Chalkley 1997, re-derived as CL19. The factor 6 was re-derived from the renewal argument and was not read off Dixit's or Chalkley's displayed equations.
- proved: At \(b^4=6k\sigma^2/w\), the relative cost \(h(x)=w(b^2 x^2-x^4/2)/(3\sigma^2)\) inside the band and \(k\) outside has generator equal to \(wb^2/3\) inside and at least that outside.
- numerical: At \(k=1/6\), \(w=\sigma^2=1\), one has \(b=1\), rate \(1/3\), and \(h(1)-h(0)=1/6\).
- proved: With the reset removed, one-dimensional driftless Brownian motion hits \(0\) with probability \(1\) and the expected time is infinite.
- numerical: From \(x=1\), the mean time to exit \((0,16)\) is \(15\) and the probability of hitting \(0\) before \(16\) is \(15/16\).
- proved: In the two-state balance \((\alpha+\beta)m+u=\alpha\), never resetting is optimal when \(k>1/(\alpha+\beta)\), including \(\beta=0\), and immediate reset is optimal when \(k\) is smaller.
- numerical: At \(\alpha=\beta=1\), \(k=1\), the never-reset rate is \(1/2\), the immediate rate is \(1\), and the delayed fraction \(m=1/4\) costs \(3/4\).
- numerical: On the coordination menu the pure-equilibrium ratio is \(2\) and the mixed equilibrium at probability \(1/3\) costs \(7/3\).
- known: All-leave and all-follow are both equilibria on \(w\Phi_0\le\lambda sc<w(\Phi_0+\Phi_1)\) (CR2, KNOWN-IN-REPO, the threshold form of Granovetter 1978).
- numerical: The CRED example at \(\lambda sc=3/2\) sits strictly inside the window \([1,2)\).
- proved: An equal lottery between perpetual exposure and zero exposure has ruin probability \(1/2\) and meets cap \(1/2\) without a realignment and without ending the horizon.
- numerical: Cap \(1/2\) on safe \((1,0)\) and cheap \((0,1/2)\) is solved by cheap alone at price \(0\); cap \(1/4\) uses price \(2\) and weight \(1/2\); cap \(0\) keeps price \(2\) and weight \(0\).
- proved: A prior ruin probability \(q\) and a conditional continuation risk \(r\) combine as \(q+(1-q)r\).
- numerical: Tripling the grandchild charges moves the supporting interval from \([2,4]\) to \([6,12]\).
- proved: Under the assumed schedule \(k_\ell=k_0 g^\ell\) and a common \((w,\sigma^2)\), bands scale as \(g^{\ell/4}\) and mean waits as \(g^{\ell/2}\).
- numerical: At \(g=16\), \(k_0=1/6\), \(w=\sigma^2=1\), one has \(b_\ell=2^\ell\) and \(T_\ell=4^\ell\).
- proved: For a cooperative team, a fixed receiver record, installed decoders, and one deterministic message, the smallest alphabet has the same cardinality as a minimum hitting set of the acceptable responses, and the construction uses that hitting set as the alphabet.
- known: On a finite menu with a free shared draw and one feasible ex ante ruin cap, some minimum-cost lottery uses one row or two rows straddling the cap (CORE; paper 4's two-row proposition, as restated in `papers/main/ERRATA_2026-12-14.md`).
- known: The \((S,s)\) shape is Scarf 1960; reflection without a jump to zero is Harrison; the two-band cash policy is Constantinides and Richard 1978. Those theorems are cited in `SNAP.md` and not re-derived here.
