"""Closed form of the nu = infinity corridor value Psi_cont(e, D) (r = 1, heat in kT per unit time) and the floor Phi_X(D).

Psi_cont(e, D) = r(1-2D)/(1-2e)^2 * min_{c > ln((1-D)/D)} [ c + 4e(1-e)(1-2D)(e^c - 1)/(D e^c - (1-D)) ],
minimised at c* = 2 ln xi, xi = (s + sqrt(s^2 + 4D(1-D)))/(2D), s = 2 sqrt(e(1-e))(1-2D).
"""
import numpy as np

def phiX(D):
    return (1 - 2 * D) * np.log((1 - D) / D)

def F(c, e, D, r=1.0):
    return r * (1 - 2 * D) / (1 - 2 * e) ** 2 * (c + 4 * e * (1 - e) * (1 - 2 * D) * np.expm1(c) / (D * np.exp(c) - (1 - D)))

def c_star(e, D):
    s = 2 * np.sqrt(e * (1 - e)) * (1 - 2 * D)
    xi = (s + np.sqrt(s * s + 4 * D * (1 - D))) / (2 * D)
    return 2 * np.log(xi)

def psi_cont(e, D):
    return F(c_star(e, D), e, D)
