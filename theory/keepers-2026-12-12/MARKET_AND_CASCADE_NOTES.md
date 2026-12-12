# Two worked examples: finite-message trade and the stopped cascade

*Saturday 12 December 2026. One referee pass with independent checks, folded here with a check script. A self-check, not an independent review. The hypothesis sentence is unchanged.*

Labels: **PROVED** (proved in the stated model), **KNOWN** (published and credited), **OPEN**.

## 1. Finite-message trade: the communication price of a market

**Setting.** A buyer and a seller with independent uniform values \(b,s\in[0,1]\), quasilinear utilities, simultaneous reports from at most \(M\) messages each, no side signals, interim participation, Bayesian best responses and no outside funding (balanced transfers). The miss is the probability that an efficient trade (\(b>s\)) does not happen.

**Claim (PROVED, 99%).** The least achievable miss is
\[
P(\text{miss})=\frac{7}{32}+\frac{9}{32(2M-1)^2},\qquad M\ge1 .
\]
At \(M=1\) this is \(1/2\) (no trade), at \(M=2\) it is \(1/4\), and as \(M\to\infty\) it falls to \(7/32\) at rate \(1/M^2\).

**Lower bound (short proof, every \(M\ge1\)).** Incentive compatibility and participation give rents at least \(\mathbb E[(1-b+s)x]\) for allocation \(x\), so budget balance forces \(\mathbb E[(2g-1)x]\ge0\) with \(g=b-s\). Hence the trade probability on efficient pairs is at most \(\mathbb E[4(g-1/4)x]\), and only the region \(g>1/4\) can help. Restrict to the square \([0,L]^2\), \(L=3/4\), in coordinates \(y=b-1/4\) and \(s\), and maximize the relaxed integral of \(4(y-s)x\). With \(M\) messages each, the buyer's best responses split the \(y\)-axis into at most \(M\) intervals and the seller's split the \(s\)-axis likewise; their common refinement has at most \(2M-1\) intervals of lengths \(l_i\). On each diagonal square the allocation is constant, so its signed integral is zero and the positive triangle \(4l_i^3/6\) is lost. Off-diagonal losses are nonnegative. By convexity the loss is at least \(4L^3/[6(2M-1)^2]=9/[32(2M-1)^2]\) on top of the unrestricted miss \(7/32\). \(\square\)

**Matching mechanism (attainment, \(M\ge2\)).** A midpoint-price staircase double auction. With \(K=M-1\) and \(a=2L/(2K+1)\), buyer interval \(i\) starts at \(1/4+(i-1/2)a\) and seller interval \(j\) is \([(j-1)a,ja]\); they bid and ask the common grid prices \(P_i=a(K+2i)/3\), low buyers bid \(0\), high sellers ask \(1\), and active pairs trade iff \(i\ge j\) at the midpoint. Transfers balance on every outcome, every trade is efficient, and the traded area is \(a^2K(K+1)/2\), which gives the formula. Checked against every deviation at every interval endpoint through \(M=20\).

**Credit and priority (KNOWN / OPEN).** The limit \(7/32\) (the \(b-s\ge1/4\) cutoff, maximum trade probability \(9/32\)) is Myerson and Satterthwaite (1983) and Chatterjee and Samuelson (1983). The \(O(1/k^2)\) rate for a wide class is Blumrosen and Feldman (2013, *GEB* 82:424–443, doi 10.1016/j.geb.2013.03.005). The math above is verified (99%). **Priority is unverified:** the allocation geometry matches the priority-game staircase of Blumrosen, Nisan and Segal (2007, *JAIR* 28), and the step prices are an equilibrium of the midpoint double auction, so Leininger, Linhart and Radner (1989) is a real prior-art risk. Neither full text has been read. Subjective odds that the exact finite-\(M\) optimum is new: about 65%; the staircase itself, about 10%. Keep this as a repo worked example; do not headline it.

## 2. The stopped cascade is the Yule–Simon tail

**Setting.** A cascade starts at one node; each live node spawns at rate \(\alpha\) (total birth rate \(j\alpha\) at \(j\) nodes), and **one shared detector** stops everything at rate \(h\). Put \(s=h/\alpha\).

**KNOWN, 99%.** By exponential races,
\[
P(N\ge n)=\prod_{j=1}^{n-1}\frac{j}{j+s}=\frac{\Gamma(n)\Gamma(1+s)}{\Gamma(n+s)}\sim\Gamma(1+s)\,n^{-s},\qquad P(N=n)=s\,\mathrm B(n,s+1).
\]
This is exactly the Yule–Simon distribution (Simon 1955). The mechanism, exponential growth stopped at an exponential time, is Reed and Hughes (2002, *Phys. Rev. E* 66, 067103). It is a known distribution applied to error cascades, not a new result. The mean is finite iff \(s>1\) and the variance iff \(s>2\).

**What changes the tail (PROVED, 99%).**

- **The heavy tail needs one shared detector clock.** With a detector per node and the first alarm stopping all, birth wins each race with probability \(1/(1+s)\), so \(P(N\ge n)=(1+s)^{-(n-1)}\): geometric, not heavy-tailed.
- If each alarm removes only its own node, the total is a branching (Catalan-type) total with a survival atom: \(P(T=n)=\binom{2n-2}{n-1}p^{n-1}q^n/n\), \(p=\alpha/(\alpha+h)\).
- Removals plus a global stop need a two-dimensional recursion; batch births can skip states; a replenished reserve needs the running supremum of net draws, not a terminal count.

**Correction to an earlier workspace figure.** A quoted "1.7% at a 100-node reserve" at a parameter value of 0.9 used an unstated mapping from that parameter to \(s\). The product gives \(P(N\ge100)=0.63\%\) at \(s=1/0.9\) and \(1.0\%\) at \(s=1\). The 1.7% figure never entered the repo.

## 3. Reproduce

`python3 theory/keepers-2026-12-12/code/market_cascade_checks.py` checks the cutoff integrals, the one-message bound, the mechanism's trade area, balance and every endpoint deviation through \(M=20\) in exact arithmetic, the Yule–Simon identities, the per-node geometric tail, and the two \(n=100\) values. Related: [cross-scale antifragility](CROSS_SCALE_ANTIFRAGILITY.md).
