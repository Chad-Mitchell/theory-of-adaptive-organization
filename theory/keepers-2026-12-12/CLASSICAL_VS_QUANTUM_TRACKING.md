# Classical versus quantum memory on the tracking floor

*Saturday 12 December 2026. One referee pass with an independent re-derivation of every number below, folded here with a compact check script. A self-check, not an independent review. The hypothesis sentence is unchanged. 13 December 2026: the confidence percentages are removed, and the qubit and quantum-edge sentences are narrowed (`process/THEORY_ERRATA.md`).*

Labels: **proof sketch / numerically checked** (a closed form or a sketch, recomputed; not a derivation of optimality), **KNOWN** (published and credited), **NUMERICAL**, **OPEN**, **unverified**.

## 1. The result

On this tracking task the information floor, heat at least \(2rz\operatorname{atanh}z\), binds quantum memories too when the memory is finite-dimensional and Gibbs-preserving. A reversible classical rotor with Gibbs resets approaches the floor at a bounded bath rate (heat 0.0719 at contrast 0.1886, \(M=512\), \(V=10^5\), matching the certificates below). A single qubit does not reach the floor. The comparison at matched resources, for example a quantum rotor or oscillator, is **OPEN**.

## 2. The task and the numbers

A fair sign flips at rate \(r\). A memory tracks it at a common bath-rate cap \(\Gamma\); the charge is heat delivered to the memory's bath (in \(k_BT\) per unit time), the loss is the single-snapshot error \((1-z)/2\) at contrast \(z\) (total-variation distance between the two conditional states), and the ruin cap is common and slack. Two rate budgets: **decay** (every relaxation mode decays at rate \(\le\Gamma\)) and **escape** (thermal escape intensity \(\le\Gamma\) from every state). Here \(r=1\), \(\Gamma=4\), \(a=2r/\Gamma=1/2\), and \(z_*=\sqrt{103}/54=0.18794\) is the contrast of the finite qubit example.

| Memory | Heat at \(z_*\) | Heat at \(z=0.222\) | Status |
|---|---:|---:|---|
| Reset-only floor \(J=2rz\operatorname{atanh}((1+a)z)\): every finite detailed-balance jump memory, decay budget | 0.108916 | 0.153712 | proof sketch / numerically checked |
| Qubit, finite example (\(s=t=1/2\), \(\omega=\Gamma\)): \(Q=5\ln3/54\) | 0.101723 | — | numerically checked |
| One classical bit, escape budget: \(E_0=rz\ln\frac{1+z}{1-(1+a)z}\) | 0.094608 | 0.134411 | proof sketch / numerically checked |
| Qubit envelope \(Q_R\), decay budget, narrow Bloch class (\(g\le\Gamma\)) | 0.083995 | 0.121563 | proof sketch / numerically checked |
| Qubit envelope \(Q_E\), escape budget, population-escape cap | 0.081571 | 0.117565 | proof sketch / numerically checked |
| Classical rotor, finite certificate (\(b=0.1907\), \(M=512\), \(V=10^5\)) | \(\le\)0.071953 at contrast \(\ge\)0.188187 | — | numerically checked |
| Information floor \(2rz\operatorname{atanh}z\) | 0.071495 | 0.100237 | proof sketch / numerically checked |

\(Q_R(z)=2r\min_{0<l\le z}l\operatorname{atanh}(z^2/l+al)\) is the decay-budget envelope under a longitudinal damping cap \(g\le\Gamma\). That cap is automatic for a phase-covariant or Davies generator. \(Q_E(z)=2r\min_l l\operatorname{atanh}\frac{z^2/l+cl}{1-cl}\), \(c=r/\Gamma\), is the escape-budget envelope under a population-escape cap. \(Q_R\) and \(Q_E\) are proof sketches for those narrow classes. Over all qubit memories, under the spectral cap alone, \(Q_R\) is **not** optimal: cap-feasible commuting-class qubits (the Hamiltonian of each sign commutes with that sign's own stationary state \(\tau\); longitudinal damping \(g\approx 1.14\text{--}1.16\,\Gamma\), outside \(Q_R\)'s class \(g\le\Gamma\)) beat it at \(z=0.50\) (heat \(0.885550\) vs \(Q_R=0.935160\)) and at \(z=0.59\) (heat \(1.481084\) vs \(Q_R=1.649947\)). A reported search, not reproduced by the two-point check `code/qubit_beats_QR_check.py`, places the crossover near \(z\approx 0.335\). At the benchmark \(z_*=0.1879424\), a reported search, also not reproduced by that check, finds a commuting-class design equal to \(Q_R(z_*)=0.0839947\) to about \(10^{-11}\); whether \(Q_R\) is optimal there is still **OPEN**. The two checked devices pass the spectral cap and have longitudinal damping above \(\Gamma\), so they do not refute the narrower bound \(g\le\Gamma\). Driven qubits, whose Hamiltonian does not commute with \(\tau\), reach lower values of \(\operatorname{Tr}[(L\rho)\log\tau]\), but that quantity is not the heat delivered to the bath when a drive does work, so they are not counted. No design found lies below the classical information floor \(2rz\operatorname{atanh}z\). Whether the escape-budget envelope \(Q_E\) is best over all qubit memories is not decided here. The x-axis partner in the recorded check misses: heat \(1.648346>1.640105\) at contrast \(0.589106\). The audit used a different partner, about \(n-sk\); the failure log reports \(1.648346<1.649947\) at \(0.590000\). That second construction is not in the check script, so this note does not call it reproduced. The x-axis check does not refute that construction. At \(z_*\) the information floor is \(0.656\) of the reset-only floor, and \(Q_R\) is \(0.771\) of it.

For the broader class limited only by the spectral cap (every relaxation mode decays at rate \(\le\Gamma\)), the only stated lower bound is heat at least \(0.0810927\) at \(z_*\). That derivation is sketched and not fully re-verified.

The x-axis partner in the recorded check, which misses \(Q_R\) at the contrast it reaches, is an anisotropic bath, axis \(n=e_3\),
\[
A/\Gamma=\begin{pmatrix}0.84&0&0.1\\0&1.14&0\\0.1&0&1.001\end{pmatrix},
\]
\(\omega=-\Gamma\), together with the device given by a \(\pi\) rotation about \(x\). It is Gibbs-stationary and completely positive. The bath is non-covariant (non-Davies). The heat convention is \(\operatorname{Tr}[(L\rho)\log\tau]\). At Gibbs bias \(t=0.885208186\), the stationary contrast is \(0.589106\), the heat is \(1.648346\), the Kossakowski minimum eigenvalue is \(0.015816\) per unit \(\Gamma\), and the fastest relaxation mode decays at \(0.999563\Gamma\). The heat is above \(Q_R(0.589106)=1.640105\). A comparison with the rounded value \(Q_R(0.59)=1.649947\) is lower only because \(0.59\) is above the contrast reached.

**Finite devices.** A smaller certificate (\(b=0.20\), \(M=16\), \(V=10^4\)) reaches contrast \(\ge0.190707>z_*\) at heat \(\le0.081617\): below \(Q_R(z_*)\) and above \(Q_E(z_*)\). The larger certificate beats both envelopes. The event-driven figures heat 0.0800 (\(M=4\), \(V=10\)) and 0.0747 (\(M=10\), \(V=10\)) are not reproduced by any script in the repo and are unverified.

## 3. Why

- **The floor binds these quantum states (proof sketch).** Heat \(=\) conditional entropy production \(+\) learning rate, and the learning rate is at least \(2rz\operatorname{atanh}z\), for a finite-dimensional Gibbs-preserving memory. For classical states this is Jensen on \(x\operatorname{atanh}x\); for density matrices a matrix Cauchy–Schwarz inequality on the derivative of the logarithm gives the same bound without assuming commutation. The inequality family is **KNOWN** (arXiv:1405.7241, 1702.06041, 1502.06428, 1903.08311). Reaching it at a bounded bath rate is separate: the classical rotor below approaches it; a single qubit does not; a quantum rotor is open.
- **The classical rotor approaches the floor (proof sketch / numerically checked).** A particle on a circle with logarithmic kinetic energy, a \(\pm b\) potential on two halves and energy-conserving reflections, plus Poisson Gibbs resets at rate \(\Gamma\). Every relaxation mode decays at \(\Gamma\), so it meets both budgets. Heat equals switch work \(2rbC\), and as the energy range and speed grow the heat tends to \(2rz\operatorname{atanh}z\) at every contrast. The finite certificates recompute that closed form.
- **The qubit's useful pieces are available classically (proof sketch).** Free reversible rotation, zero-heat contraction of the part of the state the new target ignores, and tilted targets. A bit cannot rotate continuously. A qubit can. A classical rotor can too.
- **Where a narrow-class qubit beats jump memories (proof sketch / numerically checked).** Against every finite detailed-balance jump memory under the decay budget, \(J\) is the value used here, so that qubit beats that menu. A three-state driven jump memory beats \(J\) by about 0.0203%. The exact infimum for driven jump memories under the decay budget alone is **OPEN**.

## 4. Scope

- The classical approach to the floor needs free reversible speed, energy range and phase-space resolution. The narrow qubit envelope needs a free frequency (\(\omega\to\infty\)). The same field form, gap range or speed norm on both sides leaves the ordering open, including a quantum rotor or oscillator against the classical rotor (**OPEN**).
- No priority claim: the information-floor inequalities are prior art. Related: classical emulation of coherence-linked thermal-machine advantages (Gonzalez et al., arXiv:1810.04174), minimum entropy production at fixed activity (Dechant, arXiv:2110.01141), sensory capacity (Hartich, Barato and Seifert, PRE 93, 022116), logarithmic oscillators (Campisi et al., arXiv:1203.5968).
- The sentence that quantum memory adds no edge on this task is withdrawn. The matched-resource comparison is open.

## 5. Reproduce

`python3 theory/keepers-2026-12-12/code/tracking_floor_checks.py` recomputes the closed forms in the table to \(2\times10^{-10}\) (the qubit example by solving the stationary Bloch equations, both envelopes by scalar minimization, and both rotor certificates from their closed-form bounds) and prints `ALL TRACKING CHECKS PASS`.

`python3 theory/keepers-2026-12-12/code/anisotropic_qubit_check.py` builds the \(2\times2\) GKSL generator for that x-axis partner, checks complete positivity, Gibbs stationarity, decay rates, contrast and heat, asserts that the heat is above \(Q_R\) at the achieved contrast, and prints `ALL ANISOTROPIC QUBIT CHECKS PASS`. It does not build the audit's other partner.

`python3 theory/keepers-2026-12-12/code/qubit_beats_QR_check.py` builds the two repaired commuting-class pairs at \(z=0.59\) and \(z=0.50\) from explicit \(2\times2\) matrices, checks complete positivity, Gibbs stationarity, \([H,\tau]=0\), the spectral cap (eigenvalues and a 50-digit Routh–Hurwitz test), \(g>\Gamma\), contrast and heat, asserts that the heat is below \(Q_R\) at the achieved contrast and above the information floor, and prints `ALL QUBIT BEATS Q_R CHECKS PASS`.

Related: [noisy-sensor and heat floors](../universal-floor-2026-12-05/NOTE.md), [heat and tracking](../unified-2026-12-05/COMPANION.md#heat-and-tracking).
