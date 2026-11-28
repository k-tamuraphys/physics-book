"""図5.1: 二つの準備法 (a)(b) の、z 測定と x 測定での結果 +1 の確率。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 2, figsize=(6.0, 2.9), sharey=True)
labels = ["(a) $|+\\rangle$ を準備", "(b) コインで $|0\\rangle$ か $|1\\rangle$"]
data = {"$z$ 測定（SG$z$）": [0.5, 0.5], "$x$ 測定（SG$x$）": [1.0, 0.5]}
colors = [bs.C["blue"], bs.C["orange"]]
for ax, (title, vals) in zip(axes, data.items()):
    xs = np.arange(2)
    bars = ax.bar(xs, vals, width=0.55, color=colors, edgecolor="white", linewidth=2)
    for x, v in zip(xs, vals):
        ax.text(x, v + 0.03, f"{v:.1f}", ha="center", va="bottom", color=bs.INK, fontsize=10)
    ax.set_xticks(xs)
    ax.set_xticklabels(["(a)", "(b)"], fontsize=10)
    ax.set_title(title, color=bs.INK)
    ax.set_ylim(0, 1.15)
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)
axes[0].set_ylabel("結果 $+1$ の確率")
handles = [bs.plt.Rectangle((0, 0), 1, 1, color=c) for c in colors]
fig.legend(handles, labels, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.04), labelcolor=bs.INK)
fig.tight_layout(rect=(0, 0.1, 1, 1))
bs.save(fig, "fig-05-two-sources")
