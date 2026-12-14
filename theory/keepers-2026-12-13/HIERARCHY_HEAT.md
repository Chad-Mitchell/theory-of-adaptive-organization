# Heat of a symmetric relay chain

*14 December 2026. Re-derived and checked in this folder. A self-check, not an independent review. The hypothesis sentence is unchanged.*

Labels below use the repository's status words. The identities are **PROVED-IN-CLASS**. Explicit profiles are **NUMERICALLY CHECKED**. The sharp minimum, including every sign-dependent rate and every branching tree, is **OPEN**.

## 1. What was asked, and what holds

A chain of \(L\) symmetric two-state relays copies a parent through noise. The world flips at rate \(r\) in each direction. Each relay \(i\) has repair rate \(\alpha_i\) (it flips toward its parent) and spoil rate \(\beta_i\) (it flips away). Symmetric means those two rates do not depend on which sign the parent carries. Write \(\Gamma_i=\alpha_i+\beta_i\) and \(m_i=(\alpha_i-\beta_i)/\Gamma_i\), and set \(k_BT=1\).

At end-to-end correlation \(1/2\), stored rate profiles have total steady heat \(36.675\) at \(L=8\) and \(90.880\) at \(L=16\) (units of \(r\), here \(r=1\)). The best common rate on the same chain costs \(45.141\) and \(115.798\). A quoted total of about \(L(1.5\ln L+\ln\ln L)\) is \(30.81\) and \(82.86\) at these lengths, below the profiles, so it is not the heat of a design exhibited here and it is not shown to be a lower bound. The factor \(1.5(1-e^{-D})/D\) for a sign bias \(D\), and the branching expression \(\ln L/(b-1)+\ln\ln L/(b(b-1))\), were not recovered.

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

Heat is the entropy production of the relay flips. With agreement probability \(p=(1+\zeta)/2\) and adjacent correlation \(\zeta=\langle s_{i-1}s_i\rangle\),
\[
\sigma_i=\Gamma_i(m_i-\zeta_i)\operatorname{artanh}(m_i).
\]
The two-point functions close: the drift of \(\langle s_j s_k\rangle\) only involves two-point functions, because the rate is linear in the neighboring spin. The script solves that hierarchy and matches the master equation on random chains of length 1, 2 and 3 to \(10^{-8}\).

This is the one-way Glauber chain. Ayyer (J. Stat. Mech. 2011, P02034, arXiv:1012.0875) gives its spectrum and steady density and does not optimize heat. Ayyer and Mallick (J. Phys. A 43, 045003, 2010, arXiv:0910.0693) is the domain-wall form of the totally asymmetric case. Godrèche (J. Stat. Mech. 2011, P04005, arXiv:1102.0141) is the directed Ising chain; at full bias each spin feels only one neighbor, with the equilibrium Ising measure, not this heat. Ouldridge, Govern and ten Wolde (Phys. Rev. X 7, 021004, 2017) bound one biochemical copy. None of these is a minimization of chain heat.

## 3. Profiles (NUMERICALLY CHECKED)

\(F_i=\ln(\alpha_i/\beta_i)=2\operatorname{artanh}(m_i)\). The stored \((F_i,\Gamma_i)\) are recomputed by the script.

| \(L\) | free profile | best common \(\Gamma,m\) | \(L(1.5\ln L+\ln\ln L)\) |
|---:|---:|---:|---:|
| 8 | 36.675 | 45.141 at \(\Gamma=24.07\) | 30.81 |
| 16 | 90.880 | 115.798 at \(\Gamma=46.97\) | 82.86 |

On the equal-rate chain the per-stage heat minus \(\ln(\Gamma/r)+\tfrac12\ln L+\ln\ln(\Gamma\sqrt{L}/r)\) is \(-0.018\) at \(L=8\) and \(+0.346\) at \(L=16\). That difference is computed, not proved, and the equal-rate chain is not the minimum in the table.

A 6-start symmetric search and an 8-start sign-dependent search at \(L=3\), fixed seed, master equation in full, give heats \(7.955\) and \(8.592\) at correlation about \(0.500\). The sign-dependent search did not undercut the symmetric one. The factor \(1.5(1-e^{-D})/D\) does not appear. The minimum over relays that react faster to one sign than the other is **OPEN**.

## 4. A branching tree

Same relays, on a tree: the world is the root, every node has \(b\) children, and a node's joint distribution with its parent is the chain's, because children do not feed back. Total heat weights each level by its population.

For \(b=2\) and depth 2 the stored rates give total heat \(9.913\) at correlation \(1/2\) (level sizes 2 and 4). The expression \(\ln L/(b-1)+\ln\ln L/(b(b-1))\) equals \(0.510\) there, which is not that heat. The branching asymptotic is **OPEN**.

## 5. Reproduce

`python3 theory/keepers-2026-12-13/code/hierarchy_heat_checks.py` checks the identities against the master equation, recomputes both profiles, the equal-rate comparison, the length-3 sign-dependent search, and the depth-2 tree, and prints `ALL HIERARCHY CHECKS PASS`.
