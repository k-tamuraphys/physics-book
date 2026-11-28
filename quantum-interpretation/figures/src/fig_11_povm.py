"""図11.7: |0> と |+> を誤りなく識別する 3 結果の POVM。実数の 2 次元平面での向きと成功確率。"""
import numpy as np
import bookstyle as bs

fig, (ax1, ax2) = bs.plt.subplots(1, 2, figsize=(6.4, 3.0), gridspec_kw={"width_ratios": [1.15, 1]})
ax1.set_aspect("equal")
ax1.axis("off")
t = np.linspace(0, 2 * np.pi, 300)
ax1.plot(np.cos(t), np.sin(t), color=bs.GRID, lw=1)
vecs = [(0, "$|0\\rangle$", bs.C["blue"], "-"), (45, "$|+\\rangle$", bs.C["blue"], "-"),
        (90, "$|1\\rangle$：$\\hat E_{+}$", bs.C["orange"], "--"), (-45, "$|-\\rangle$：$\\hat E_{0}$", bs.C["orange"], "--"),
        (22.5, "$\\hat E_{?}$", bs.C["aqua"], ":")]
for ang, lab, col, ls in vecs:
    a = np.radians(ang)
    ax1.annotate("", xy=(np.cos(a), np.sin(a)), xytext=(0, 0),
                 arrowprops=dict(arrowstyle="-|>", color=col, lw=2, ls=ls))
    ha = "left" if np.cos(a) > 0.3 else "center"
    ax1.text(1.12 * np.cos(a), 1.12 * np.sin(a), lab, fontsize=9.5, color=bs.INK, ha=ha, va="center")
ax1.set_xlim(-0.4, 1.9)
ax1.set_ylim(-1.0, 1.25)
ax1.set_title("向き（実数の平面で描いたもの）", fontsize=9.5)
labels = ["射影測定\n（$z$ 測定）", "3 結果の\nPOVM"]
vals = [0.25, 1 - 1 / np.sqrt(2)]
bars = ax2.bar([0, 1], vals, width=0.55, color=[bs.C["blue"], bs.C["orange"]], edgecolor="white", lw=2)
for x, v in zip([0, 1], vals):
    ax2.text(x, v + 0.01, f"{v:.3f}", ha="center", va="bottom", fontsize=10, color=bs.INK)
ax2.set_xticks([0, 1])
ax2.set_xticklabels(labels, fontsize=9)
ax2.set_ylim(0, 0.4)
ax2.set_ylabel("誤りなく識別できる確率")
ax2.grid(axis="x", visible=False)
ax2.set_title("成功確率（事前確率 1/2 ずつ）", fontsize=9.5)
fig.tight_layout()
bs.save(fig, "fig-11-povm")
