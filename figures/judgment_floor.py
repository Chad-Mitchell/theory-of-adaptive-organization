"""Front-page figure: task bit minimum, a metered read cost curve, the ideal reset comparison, two illustrative systems.
Spec and sources: figures/judgment_floor.md. Run: python3 figures/judgment_floor.py"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 22})
fig, ax = plt.subplots(figsize=(6.4, 6), dpi=200)
# task minimum: hatched region left of 1 bit + thick vertical line
ax.axvspan(0, 1, facecolor="none", hatch="//", edgecolor="#bbbbbb", linewidth=0)
ax.axvline(1, color="black", lw=3, ls=(0, (1, 1.2)))
# read technology: (0,0)-(1,1)-(2,3)
ax.plot([0, 1, 2], [0, 1, 3], color="#1f4e9c", lw=5, solid_capstyle="round")
# ideal reset benchmark: (0,0)-(2,2), dashed; draw distinct segment only (b>1) solid-overlap avoided
ax.plot([1, 2], [1, 2], color="#c0392b", lw=4, ls=(0, (4, 2)))
ax.plot([0, 1], [0, 1], color="#c0392b", lw=2, ls=(0, (4, 2)), alpha=0.6)
# illustrative systems above frontier
ax.scatter([1.1, 1.65], [1.65, 2.85], s=260, facecolors="white", edgecolors="#333333", linewidths=3, zorder=5)
# direct labels
ax.text(1.05, 3.55, "Task minimum", fontsize=22, ha="left", va="center")
ax.text(2.06, 3.0, "Read\ntechnology", color="#1f4e9c", fontsize=21, ha="left", va="center", fontweight="bold")
ax.text(2.06, 1.95, "Ideal\nreset", color="#c0392b", fontsize=21, ha="left", va="center", fontweight="bold")
ax.text(0.5, 2.3, "Too few bits:\ncannot\nbeat blind", fontsize=17, ha="center", va="center", color="#333333", bbox=dict(facecolor="white", edgecolor="none", pad=3))
ax.text(1.03, 2.45, "illustrative\nsystems", fontsize=16, ha="left", va="center", color="#333333")
ax.annotate("", xy=(1.11, 1.75), xytext=(1.15, 2.25), arrowprops=dict(arrowstyle="-", color="#555555", lw=1.5))
ax.annotate("", xy=(1.59, 2.83), xytext=(1.45, 2.62), arrowprops=dict(arrowstyle="-", color="#555555", lw=1.5))
ax.set_xlim(0, 2.95); ax.set_ylim(0, 3.8)
ax.set_xticks([0, 1, 2]); ax.set_yticks([0, 1, 2, 3])
ax.set_xlabel("Bits acquired", fontsize=24); ax.set_ylabel("Relative cost", fontsize=24)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_bounds(0, 2)
ax.tick_params(labelsize=20, width=2, length=6)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "judgment_floor.png"), facecolor="white", metadata={"Software": None})
