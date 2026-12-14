# A predictable rotation

*14 December 2026. A self-check, not an independent review. The hypothesis sentence is unchanged.*

A known carrier drops out of the error equation: if \(\mathrm d\theta=\omega\,\mathrm dt+\mathrm{noise}\) and the judge advances at the same \(\omega\) plus a pull on the error, the error equation has no \(\omega\) left. That is an illustration, not a theorem. Spending the relaxation rate itself to cancel a residual, and still holding Bloch contrast \(0.8\), costs \(0\%\) extra at or below the jitter rate and \(100\%\) / \(300\%\) more at twice / four times that rate. That percentage is the cost of the residual, not a quantum-versus-classical gap.

The few percent in the Dec 12–13 working scripts is the other comparison. At matched size \(M=2\), rate cap \(4\), stake \(8\) and diffusion \(1\), the optimized costs are classical \(5.312\) and quantum \(6.133\) at \(\omega=0\) (quantum higher by \(15.5\%\)), and classical \(7.566\) and quantum \(7.359\) at \(\omega=8\) (quantum lower by \(2.7\%\)). The quantum memory is turning at frequency \(5.711\), close to the world's \(8\). **NUMERICALLY CHECKED** at those four points. The edge is a few percent, and only when the world turns faster than the cap. In the slow case the classical ring is cheaper.

`python3 theory/keepers-2026-12-13/code/phase_rhythm_checks.py` checks the cancellation, the residual extras, and the four matched costs, and prints `ALL PHASE CHECKS PASS`. The Dec 12–13 working scripts are not in this pull request.
