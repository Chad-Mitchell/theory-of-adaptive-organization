# Classical versus quantum memory on the tracking floor

*Saturday 12 December 2026. One referee pass with an independent re-derivation of every number below, folded here with a compact check script. A self-check, not an independent review. The hypothesis sentence is unchanged.*

Labels: **PROVED** (proved inside the stated class), **KNOWN** (published and credited), **NUMERICAL** (computed, not proved), **OPEN**.

## 1. The result

On the cost of judgment's tracking task, **quantum memory adds no edge over classical memory**. Beating the old reset-only floor was never a quantum effect: it comes from free, energy-conserving (reversible) motion. A classical rotor that moves reversibly between thermal contacts spends **less** heat than the best possible qubit at the same accuracy, and approaches the information floor \(2rz\operatorname{atanh}z\), which bounds quantum memories too. **PROVED, 98–99%.** The qubit wins only against restricted menus: memories that relax by jumps and cannot move reversibly.

## 2. The task and the numbers

A fair sign flips at rate \(r\). A memory tracks it at a common bath-rate cap \(\Gamma\); the charge is heat delivered to the memory's bath (in \(k_BT\) per unit time), the loss is the single-snapshot error \((1-z)/2\) at contrast \(z\) (total-variation distance between the two conditional states), and the ruin cap is common and slack. Two rate budgets: **decay** (every relaxation mode decays at rate \(\le\Gamma\)) and **escape** (thermal escape intensity \(\le\Gamma\) from every state). Here \(r=1\), \(\Gamma=4\), \(a=2r/\Gamma=1/2\), and \(z_*=\sqrt{103}/54=0.18794\) is the contrast of the finite qubit example.

| Memory | Heat at \(z_*\) | Heat at \(z=0.222\) | Status |
|---|---:|---:|---|
| Reset-only floor \(J=2rz\operatorname{atanh}((1+a)z)\): every finite detailed-balance jump memory, decay budget | 0.108916 | 0.153712 | PROVED |
| Qubit, finite example (\(s=t=1/2\), \(\omega=\Gamma\)): \(Q=5\ln3/54\) | 0.101723 | — | PROVED |
| One classical bit, escape budget: \(E_0=rz\ln\frac{1+z}{1-(1+a)z}\) | 0.094608 | 0.134411 | PROVED |
| **Best possible qubit**, decay budget (free frequency) | **0.083995** | 0.121563 | PROVED |
| Best possible qubit, escape budget | 0.081571 | 0.117565 | PROVED |
| Classical rotor, rigorous finite certificate (\(b=0.1907\), \(M=512\), \(V=10^5\)) | \(\le\)0.071953 at contrast \(\ge\)0.188187 | — | PROVED |
| **Classical infimum = information floor** \(2rz\operatorname{atanh}z\) | **0.071495** | 0.100237 | PROVED |

The best qubit envelope is \(Q_R(z)=2r\min_{0<l\le z}l\operatorname{atanh}(z^2/l+al)\) (decay budget) and \(Q_E(z)=2r\min_l l\operatorname{atanh}\frac{z^2/l+cl}{1-cl}\), \(c=r/\Gamma\) (escape budget). At \(z_*\) the classical floor is \(0.656\) of the reset-only floor; the best qubit is \(0.771\).

**Finite devices.** A smaller rigorous certificate (\(b=0.20\), \(M=16\), \(V=10^4\)) reaches contrast \(\ge0.190707>z_*\) at heat \(\le0.081617\): below the best decay-budget qubit (0.083995), though not below the best escape-budget qubit (0.081571). The larger certificate in the table beats both. **NUMERICAL:** event-driven simulations of small rotors at contrast \(\approx z_*\) give heat 0.0800 (\(M=4\), \(V=10\), maximum speed about 55) and 0.0747 (\(M=10\), \(V=10\)), each more than two standard errors below the best qubit at the measured contrast; those simulations are not part of this folder's script.

## 3. Why

- **The floor holds for quantum states too (PROVED, 99%).** Heat \(=\) conditional entropy production \(+\) learning rate, and the learning rate is at least \(2rz\operatorname{atanh}z\). For classical states this is Jensen on \(x\operatorname{atanh}x\); for density matrices a matrix Cauchy–Schwarz inequality on the derivative of the logarithm gives the same bound without assuming commutation. The inequality family is **KNOWN** (arXiv:1405.7241, 1702.06041, 1502.06428, 1903.08311); what is shown here is that it is reachable at a bounded bath rate.
- **The classical rotor reaches it (PROVED, 98%).** A particle on a circle with logarithmic kinetic energy, a \(\pm b\) potential on two halves and energy-conserving reflections, plus Poisson Gibbs resets at exactly rate \(\Gamma\). Every relaxation mode decays at exactly \(\Gamma\), so it meets both budgets. Heat equals switch work \(2rbC\), and as the energy range and speed grow its heat tends to \(2rz\operatorname{atanh}z\) at every contrast.
- **What the qubit used is classical (PROVED, 99%).** Free reversible rotation (precession, Hamiltonian flow), zero-heat contraction of the part of the state the new target ignores, and tilted targets (classically: two energy functions with different level sets). A bit cannot rotate continuously; a qubit can; a classical rotor can too.
- **Where the qubit does win (PROVED, 99%).** Against every finite detailed-balance jump memory under the decay budget, \(J\) is exact, so the qubit beats that menu. Broken detailed balance shaves about 0.01% below \(J\) in a three-state example; the exact infimum for driven jump memories under the decay budget alone is **OPEN**.

## 4. Scope

- The classical infimum needs free reversible speed, energy range and phase-space resolution; the qubit envelope itself needs a free frequency scale (\(\omega\to\infty\)). Fix the same field form, gap range or speed norm on both sides and no general ordering is established (**OPEN**).
- No priority claim: the information-floor inequalities are prior art. Related: classical emulation of coherence-linked thermal-machine advantages (Gonzalez et al., arXiv:1810.04174), minimum entropy production at fixed activity (Dechant, arXiv:2110.01141), sensory capacity (Hartich, Barato and Seifert, PRE 93, 022116), logarithmic oscillators (Campisi et al., arXiv:1203.5968).
- Nothing in the repo stated a quantum edge; this note closes the question for this task.

## 5. Reproduce

`python3 theory/keepers-2026-12-12/code/tracking_floor_checks.py` recomputes every PROVED number in the table to \(2\times10^{-10}\) (the qubit example by solving the stationary Bloch equations, both qubit envelopes by scalar minimization, and both rotor certificates from their closed-form bounds) and prints `ALL TRACKING CHECKS PASS`. Related: [noisy-sensor and heat floors](../universal-floor-2026-12-05/NOTE.md), [heat and tracking](../unified-2026-12-05/COMPANION.md#heat-and-tracking).
