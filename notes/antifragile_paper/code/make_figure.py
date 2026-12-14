"""Figure 1: saving against quiet as the error allowance e varies.

Every plotted point is computed by the exact bill() of lead_reports.py in
fractions; matplotlib only draws the straight segments between breakpoints.
"""
from fractions import Fraction as F
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from lead_reports import A0, D, bill, lead_cells

p, a = F(1, 2), A0
bps = [F(0), F(1, 8), F(1, 4), F(5, 8), F(3, 4)]


def gain(kind, e):
    return bill(lead_cells("quiet", 0), a, e, 0) - bill(lead_cells(kind, p), a, e, D * p)


out = sys.argv[1] if len(sys.argv) > 1 else "../fig_allowance.pdf"
fig, ax = plt.subplots(figsize=(5.6, 3.1))
xs = [float(e) for e in bps]
ax.plot(xs, [float(gain("s13", e)) for e in bps], "-o", color="black", label="singleton / triple")
ax.plot(xs, [float(gain("bal", e)) for e in bps], "--s", color="gray", label="balanced pairs")
ax.axhline(0, color="black", lw=0.6)
ax.axvline(0.15, color="gray", lw=0.6, ls=":")
ax.axvline(0.125, color="black", lw=0.6, ls=":")
ax.text(0.152, -0.45, "3/20", fontsize=8)
ax.text(0.085, -0.45, "1/8", fontsize=8)
ax.set_xlabel(r"error allowance $e$")
ax.set_ylabel("saving against quiet")
ax.legend(frameon=False, fontsize=8, loc="lower right")
fig.tight_layout()
fig.savefig(out)
print("wrote", out)
