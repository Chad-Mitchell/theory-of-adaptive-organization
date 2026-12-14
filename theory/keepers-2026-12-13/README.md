# Notes from 13 December 2026

Re-derived here. A self-check, not an independent review. Status words are the repository's: **PROVED-IN-CLASS**, **NUMERICALLY CHECKED**, **KNOWN**, **OPEN**.

The relay chain is the note that carries a proof. The other three are short records, and they are not the same kind of result.

1. **[Symmetric relay heat](HIERARCHY_HEAT.md).** **PROVED-IN-CLASS** for the correlation product and the heat identity. Inside the speed box \(G=4L\), an explicit profile has per-stage heat \(10.565\), \(13.213\), \(15.659\) at lengths \(64,256,1024\), which is \(\tfrac32\ln L+\ln\ln L\) plus a remainder \(+1.09\) to \(+1.43\). **NUMERICALLY CHECKED.** The factor \(R(D)=(1-e^{-D})/D\) is that derivation's limsup bound for one sign-dependent schedule; the general two-state minimum is **OPEN**.
2. **[Unvisited symbol](SIMULATION_PERSISTENCE.md).** **KNOWN.** One use of a binary record separates \(N\) states or "not visited" in \(\lceil\log_2(N+1)\rceil\) bits.
3. **[Coupled judges](COUPLED_JUDGES.md).** **NUMERICALLY CHECKED.** In the exchangeable model, \(J\) at \(G=50\), stake \(8\), falls \(42.9\%\) at \(N=100\) (\(2.4676\) to \(1.4100\)). The spinodal at field \(0.3\) is \(k=1.653\). A two-judge heat grid at correlation \(0.5\) is a different cut, \(11\)–\(24\%\).
4. **[Predictable rotation](PHASE_RHYTHM.md).** The carrier cancels. At matched \(M=2\), the quantum cost is \(15.5\%\) higher at \(\omega=0\) and \(2.7\%\) lower at \(\omega=8\). **NUMERICALLY CHECKED.** A separate Bloch residual costs \(0\%\), \(100\%\) and \(300\%\).

Checks: `python3 theory/keepers-2026-12-13/code/hierarchy_heat_checks.py` and the three scripts beside it.
