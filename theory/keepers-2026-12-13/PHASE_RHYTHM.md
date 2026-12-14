# A predictable rotation

*14 December 2026. A self-check, not an independent review. The hypothesis sentence is unchanged.*

This is an illustration of a known fact, not a theorem: a Hamiltonian rotation produces no entropy, so a phase that advances at a known rate \(\omega\) drops out of the error. If \(\mathrm d\theta=\omega\,\mathrm dt+\mathrm{noise}\) and the judge advances at the same \(\omega\) plus a pull on the error, the error equation has no \(\omega\) left, and the rate that holds the error variance is set by the jitter alone. In the Bloch check, a qubit that cancels a turn only up to that jitter rate pays nothing extra at or below the rate, and pays \(100\%\) and \(300\%\) more when the turn is twice and four times the jitter rate, because it spends relaxation rate to cancel the residual and still hold contrast \(0.8\). A quoted quantum addition of a few percent is not this model.

`python3 theory/keepers-2026-12-13/code/phase_rhythm_checks.py` checks the cancellation and those three extras and prints `ALL PHASE CHECKS PASS`.
