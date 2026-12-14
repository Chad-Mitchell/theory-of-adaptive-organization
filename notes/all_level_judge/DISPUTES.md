# Disputes

*14 December 2026. The twelve fixes in `astraA7/SYNTHESIS.md` §3 were re-derived from the menus and the generators. None is rejected. The repaired sentences are in `NOTE.md` and `SNAP.md`, and the fractions are in `checks.py` and `snap_checks.py`.*

## Fixes

1. Confirmed. At price \(0\), risks \(0\) and \(1/4\) both meet cap \(1/2\), so a singleton argmin is not the exact test. The root report \((C,L,U)\) is.
2. Confirmed. The old spike made C+spike risk \(3/2\). Spike \((1,0)\) keeps every risk a probability and keeps pure value \(3\), lottery value \(2\).
3. Confirmed. In CE1b the pure profile one-safe-one-cheap costs \(1\) at risk \(1/2\). Weight \(1/2\) is sufficient and not necessary.
4. Confirmed. Cost at most \(10/21\) bounds the sum of the unsafe probabilities, not each one. The square comparison gives survival at most \(289/441<2/3\).
5. Confirmed. Profile CS is a product and optimal while two joints with the same marginals have risks \(1/2\) and \(3/4\). The right test is that no product distribution is optimal.
6. Confirmed. With the reset removed, the gap hits \(0\) with probability \(1\) and the mean time is infinite. Exit from \(1\) against barrier \(16\) has mean \(15\) and hit probability \(15/16\).
7. Confirmed. The balance \((\alpha+\beta)m+u=\alpha\) ranks every reset rate, including a delay. Never resetting is optimal exactly when \(k>1/(\alpha+\beta)\).
8. Confirmed. The mixture in which each player chooses \(1\) with probability \(1/3\) costs \(7/3\), so ratio \(2\) is the pure-equilibrium ratio. The CRED point \(\lambda sc=1\) is the indifferent endpoint; \(\lambda sc=3/2\) lies inside the window.
9. Confirmed. An equal lottery of perpetual exposure and zero exposure has ruin probability \(1/2\) and neither realigns nor stops.
10. Confirmed. At cap \(1/2\), cheap alone costs \(0\), so the half mix is not optimal. Cap \(1/4\) uses price \(2\) and weight \(1/2\); cap \(0\) keeps price \(2\) and sets the weight to \(0\).
11. Confirmed. Tripling the grandchild charges moves the support from \([2,4]\) to \([6,12]\) with the risks held fixed. Reuse a protocol only while it still implements an optimum.
12. Confirmed. At the optimal band, \(h(x)=w(b^2 x^2-x^4/2)/(3\sigma^2)\) inside and \(k\) outside has generator \(wb^2/3\) inside and at least that outside. At the checked point the rate is \(1/3\).

## Verifier sentences that were not adopted

The infinite-mean initial delay is real mathematics and is not a correction of `SNAP.md`. A delay with survival \(1/((1+t)\log(e+t))\) has infinite mean, and prepending it to the band need not spoil the long-run rate. SNAP states finite mean for the band policy. It does not state finite mean for every average-optimal policy. No sentence was rewritten for that delay. It is not one of the twelve fixes.

The coverage sketch says that \(K\) vanishes at a negative \(d\) where \(H(0)\to 0\), and that this puts price zero in range. At that endpoint \(\lambda\to d<0\). Price zero is the later root of \(d+H(0)=0\). Every positive cap is still met; the repaired argument is `PROOFS.md`. This was a missing proof, not one of the twelve fixes.

## Referee fixes of 14 December 2026

None of the seven required fixes is rejected.

The earlier decision to leave Radner 1962 as the quadratic-Gaussian class is withdrawn. The sufficiency theorem is the concave differentiable case, with a bounded expected payoff and local finiteness. The quadratic-Gaussian case later in the same paper is the one in which the optimal rules are linear. Neither is this finite cap. The credit in `NOTE.md` and claim 14 now say so.

The earlier decision to leave Piunovskiy and Zhang unread is withdrawn. arXiv:2504.18387 is an occupation-measure primal and a Lagrange dual for discounted impulse control of a deterministic semiflow, with \((J+1)\)-mixed strategies. It is cited on the continuation price and on cap coverage. It is not used as a proof of the Brownian band, of \(d=\lambda-H(0)\), or of the cap-0 failure.
