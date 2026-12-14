# Notes from 13 December 2026

Re-derived here. A self-check, not an independent review. Status words are the repository's: **PROVED-IN-CLASS**, **NUMERICALLY CHECKED**, **KNOWN**, **OPEN**.

The relay chain is the note that carries a proof. The other three are short records, and they are not the same kind of result.

1. **[Symmetric relay heat](HIERARCHY_HEAT.md).** **PROVED-IN-CLASS** for the correlation product and the heat identity; **NUMERICALLY CHECKED** profiles at lengths 8 and 16 (heat 36.675 and 90.880 at correlation \(1/2\)), below the best common rate and above \(L(1.5\ln L+\ln\ln L)\). The sign-bias factor and the branching expression were not recovered. The minimum over all two-state relays is **OPEN**.
2. **[Unvisited symbol](SIMULATION_PERSISTENCE.md).** **KNOWN.** One use of a binary record separates \(N\) states or "not visited" in \(\lceil\log_2(N+1)\rceil\) bits.
3. **[Coupled judges](COUPLED_JUDGES.md).** **NUMERICALLY CHECKED.** A free Glauber coupling cuts per-judge heat by \(11.2\%\), \(21.2\%\) and \(24.4\%\) on the computed grid, not by \(31\)–\(43\%\). The conditional mean-field drop for the stated parameters sits near \(k=1.8\), not at \(1.653\).
4. **[Predictable rotation](PHASE_RHYTHM.md).** An illustration. The carrier cancels in the error equation. The Bloch extras are \(0\%\), \(100\%\) and \(300\%\), not a few percent.

Checks: `python3 theory/keepers-2026-12-13/code/hierarchy_heat_checks.py` and the three scripts beside it.
