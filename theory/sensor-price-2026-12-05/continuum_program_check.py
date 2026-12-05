#!/usr/bin/env python3
"""Slow check (a few minutes) for theory/sensor-price-2026-12-05/NOTE.md section 3: the nu = infinity corridor program.

reduced.py is the continuum limit of a memory with two slow wells joined by a fast corridor, for any fast
sensor channel w[x, y] and optional steering (per-output corridor speed and bias free). It is an upper
bound on the least heat over all memories; whether it is the least heat is open (NOTE.md section 4).
Writes nothing; compare its stdout with continuum_program_check.out.
"""
import os, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
from reduced import solve  # noqa: E402
from cases import CASES, steer, W2  # noqa: E402
from psi_cont import psi_cont  # noqa: E402

print("A. Corridor values for seven binary sensors (r = 1), and their ratio to the floor Phi_X(D)")
for name in ("bsc2", "bsc3", "bin3", "bac13", "bac0535", "steer-", "steer+"):
    cs, D = CASES[name]; v, l = solve(cs, D)[:2]
    kap = {"steer-": -.5, "steer+": .5}.get(name, 0.)
    floor = (1 - 2 * D - kap) * np.log((1 - D) / D)
    print(f"  {name:8s} D={D}: corridor heat={v:.7f} loss={l:.6f} floor={floor:.6f} ratio={v / floor:.2f}")

print("B. Steering scale: corridor value = ((1-2D-kappa)/(1-2D)) Psi_cont(e, D)")
for e, kap, D in [(.2, -.5, .35), (.2, .5, .2), (.1, .3, .25), (.3, -.3, .4), (.2, .8, .05), (.05, -.8, .3)]:
    v = solve(steer(e, kap), D, starts=30)[0]; f = (1 - 2 * D - kap) / (1 - 2 * D) * psi_cont(e, D)
    print(f"  e={e:.2f} kappa={kap:+.1f} D={D:.2f}: program={v:.7f} formula={f:.7f} agree={abs(v - f) / f < 1e-6}")

print("C. Extreme-LLR invariance: a 3-output sensor with bac13's two extreme LLRs and a neutral middle output")
for label, w in (("bac13, 2 outputs", [[.9, .1], [.3, .7]]), ("3 outputs, same extremes", [[.45, .5, .05], [.15, .5, .35]])):
    w = np.array(w); cs = dict(H=[W2], w=w, xof=[0, 1], K=2)
    print(f"  {label:26s} LLRs={np.round(np.log(w[1] / w[0]), 4).tolist()} value={solve(cs, .35)[0]:.7f}")

print("D. The steering scale needs a symmetric sensor: steered/unsteered corridor value at kappa = -0.5, D = .35")
from cases import bac, bsc  # noqa: E402
for label, ch in (("BSC(.2)", bsc(.2)), ("BAC(.1,.3)", bac(.1, .3))):
    base = solve(dict(H=ch["H"], w=ch["w"], xof=[0, 1], K=2), .35)[0]
    cs = steer(.2, -.5); cs["w"] = ch["w"]
    print(f"  {label:10s}: ratio={solve(cs, .35)[0] / base:.6f}  factor (1-2D-kappa)/(1-2D)={(1 - .7 + .5) / .3:.6f}")
