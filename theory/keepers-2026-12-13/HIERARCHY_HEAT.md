# Heat of a symmetric relay chain

*14 December 2026. Re-derived and checked in this folder. A self-check, not an independent review. The hypothesis sentence is unchanged.*

Labels below use the repository's status words. The identities are **PROVED-IN-CLASS**. The speed-box asymptotic and the stored profiles are **NUMERICALLY CHECKED**. The minimum over every sign-dependent rate is **OPEN**.

## 1. What holds

A chain of \(L\) symmetric two-state relays copies a parent through noise. The world flips at rate \(r\) in each direction. Each relay \(i\) has repair rate \(\alpha_i\) and spoil rate \(\beta_i\). Symmetric means those rates do not depend on the parent's sign. Write \(\Gamma_i=\alpha_i+\beta_i\) and \(m_i=(\alpha_i-\beta_i)/\Gamma_i\), and set \(k_BT=1\).

Two menus were checked.

**Speed box.** Every relay's clock is \(G=4L\) (in units \(r=1\)). An explicit copy-bias profile from the Dec 12–13 derivation has per-stage heat \(10.565\), \(13.213\) and \(15.659\) at \(L=64,256,1024\), with end correlation about \(0.59\) (the target \(1/2\) is met). Subtract \((1-1/L)\lambda+(1-2/L)\ln\lambda\), where \(\lambda=\ln(G\sqrt L)\). The remainders are \(+1.091\), \(+1.292\) and \(+1.425\). These three observations are consistent with a bounded remainder; they do not prove one. The intended large-\(L\) form is \(\lambda+\ln\lambda+O(1)\) per stage. When \(G\) is a constant times \(L\), \(\lambda=\tfrac32\ln L+\ln(\mathrm{const})\), so the leading terms are \(\tfrac32\ln L+\ln\ln L\), and a gap of order 1 per stage at finite \(L\) is part of the statement. The Dec 12–13 table's \(10.66155\) at \(L=64\), \(G=4L\) sits in this band. **NUMERICALLY CHECKED** in this box.

**Speeds free.** Stored profiles at end correlation exactly \(1/2\) have total heat \(36.675\) at \(L=8\) and \(90.880\) at \(L=16\). A penalty search returned \(45.141\) and \(115.798\) at correlations \(0.499976\) and \(0.499955\), both below \(1/2\). Those points are not feasible optima at correlation \(1/2\). Enforcing the product identity \(m=2^{-1/L}(1+2/\Gamma)\) and minimizing numerically over \(\Gamma\) returned \(45.142\) and \(115.802\). Those totals sit above \(L(\tfrac32\ln L+\ln\ln L)=30.81\) and \(82.86\) because the speeds are not held in the box \(G=\Theta(L)\) and the \(O(L)\) remainder is not the thing being subtracted. This menu does not test the boxed asymptotic.

## 2. Identities (PROVED-IN-CLASS)

Spins \(s_i=\pm 1\). The world \(s_0\) flips at rate \(r\) each way. Relay \(i\) flips at rate \((\Gamma_i/2)(1-m_i s_i s_{i-1})\).

The drift of a relay is \(\mathrm d\langle s_i\rangle/\mathrm dt=-\Gamma_i\langle s_i\rangle+\Gamma_i m_i\langle s_{i-1}\rangle\). On \(C_i=\langle s_0 s_i\rangle\) the world contributes \(-2r C_i\). In stationarity
\[
C_i=\frac{\Gamma_i m_i}{\Gamma_i+2r}\,C_{i-1},\qquad C_0=1,
\]
so the end correlation is the product
\[
Z=\prod_{i=1}^{L}\frac{\Gamma_i m_i}{\Gamma_i+2r}.
\]

The quantity below is the bath entropy flow of the relay flips. In steady state the chain's total entropy production equals the sum of these flows and the world's. The formula is not, by itself, each relay's total entropy production. With agreement probability \(p=(1+\zeta)/2\) and adjacent correlation \(\zeta=\langle s_{i-1}s_i\rangle\),
\[
\sigma_i=\Gamma_i(m_i-\zeta_i)\operatorname{artanh}(m_i).
\]
The two-point functions close: the drift of \(\langle s_j s_k\rangle\) only involves two-point functions, because the rate is linear in the neighboring spin. The script solves that hierarchy and matches the master equation on random chains of length 1, 2 and 3 to \(10^{-8}\).

This is the one-way Glauber chain. Ayyer (J. Stat. Mech. 2011, P02034, arXiv:1012.0875) gives its spectrum and steady density and does not optimize heat. Ayyer and Mallick (J. Phys. A 43, 045003, 2010, arXiv:0910.0693) is the domain-wall form of the totally asymmetric case. Godrèche (J. Stat. Mech. 2011, P04005, arXiv:1102.0141) is the directed Ising chain; at full bias each spin feels only one neighbor, with the equilibrium Ising measure, not this heat. Ouldridge, Govern and ten Wolde (Phys. Rev. X 7, 021004, 2017) bound one biochemical copy. None of these is a minimization of chain heat.

## 3. Profiles (NUMERICALLY CHECKED)

\(F_i=\ln(\alpha_i/\beta_i)=2\operatorname{artanh}(m_i)\). The stored \((F_i,\Gamma_i)\) are recomputed by the script.

| \(L\) | free profile | penalty search \(\Gamma,m\) (correlation below \(1/2\)) | \(L(1.5\ln L+\ln\ln L)\) |
|---:|---:|---:|---:|
| 8 | 36.675 | 45.141 at \(\Gamma=24.07\) | 30.81 |
| 16 | 90.880 | 115.798 at \(\Gamma=46.97\) | 82.86 |

On the equal-rate chain the per-stage heat minus \(\ln(\Gamma/r)+\tfrac12\ln L+\ln\ln(\Gamma\sqrt{L}/r)\) is \(-0.018\) at \(L=8\) and \(+0.346\) at \(L=16\). That difference is computed, not proved, and the equal-rate chain is not the minimum in the table.

A 6-start symmetric search and an 8-start sign-dependent search at \(L=3\), fixed seed, give heats \(7.955\) and \(8.592\) at correlation about \(0.500\). That search is outside the speed box of section 4.

## 4. Sign-dependent rates, and a tree

The sign-dependent limsup and the tree formula in this section are copied from the Dec 12–13 derivation. They were not re-derived here, and this note does not treat them as bounds it has checked.

That derivation states an upper bound, not a value of the minimum, and the bound is unverified in this release: relays that run at speed \(FL\) on parent \(+\) and \(sL\) on parent \(-\), with \(D=1/s-1/F>0\), have
\[
\limsup\frac{P}{L\ln L}\le\tfrac32 R(D),\qquad R(D)=\frac{1-e^{-D}}{D}<1,
\]
and a tree leaf bound \(e^{-D}/(b-1)\) in place of \(1/(b-1)\). The finite depth at which they separate the symmetric leading term is stated as \(L\ge e^{1000}\). That depth was not rerun. A length-3 search over sign-dependent rates, outside that box, gave heat \(8.592\) against a symmetric \(7.955\) and does not test the limsup. The minimum over all two-state kernels stays **OPEN**.

On a tree the same unverified derivation states a per-leaf heat \(\ln L/(b-1)+\ln\ln L/(b(b-1))+O(1)\) when \(G=\Theta(L)\). A depth-2 binary tree with free rates has total heat \(9.913\) at correlation \(1/2\). That total is not the per-leaf large-\(L\) expression (which equals \(0.510\) at \(L=2\), \(b=2\)). The tree expansion was not re-summed here.

## 5. Reproduce

`python3 theory/keepers-2026-12-13/code/hierarchy_heat_checks.py` checks the identities against the master equation, recomputes the free-speed profiles, and recomputes the speed-box construction at \(L=64,256,1024\). It prints `ALL HIERARCHY CHECKS PASS`. The Dec 12–13 working scripts are not in this pull request.
