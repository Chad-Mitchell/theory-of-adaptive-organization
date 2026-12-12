"""Numerical inputs shared by make_figures and the verifier."""
import numpy as np
from balanced import H_alpha, L_floor, Phi, b, rho
from proxy import shortlist

D = .35


def magnetic(nu):
    # nu=inf denotes the limiting impedance, not the optimized crossover.
    m = 1/nu
    slow = 1/(1+2*m+36/2+24**2/(1+2*m+1.e4/2))
    fast = 1/(2+2*m+36/(nu+2)+24**2/(2+2*m+1.e4/(nu+2)))
    return 5.5**2*(b*b*slow+rho*fast)


def plot_data():
    al = np.logspace(-2,2,161)
    caps = np.logspace(-2,3,200)
    dots = np.array([1,5,24,100])
    def crossover(B):
        return np.array([H_alpha(1,D,x) for x in B])
    return dict(alpha=al, H=np.array([H_alpha(a,D) for a in al]),
                L=np.array([L_floor(a,D) for a in al]), Phi=Phi(D), H0=H_alpha(0,D),
                proxy=shortlist(2)[0][0], example=magnetic(1.e5), limit=magnetic(np.inf),
                caps=caps, curve=crossover(caps), zero=H_alpha(1,D), dots=dots, values=crossover(dots))
