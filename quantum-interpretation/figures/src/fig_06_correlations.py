"""図6.x: |Φ+> と古典的な混合 (|00><00|+|11><11|)/2 の、z 測定・x 測定での同時確率。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 2, figsize=(6.4, 3.0), sharey=True)
outs = {"両者が $z$ を測定": ["$(+1,+1)$", "$(+1,-1)$", "$(-1,+1)$", "$(-1,-1)$"],
        "両者が $x$ を測定": ["$(+1,+1)$", "$(+1,-1)$", "$(-1,+1)$", "$(-1,-1)$"]}
vals = {"両者が $z$ を測定": ([0.5, 0, 0, 0.5], [0.5, 0, 0, 0.5]),
        "両者が $x$ を測定": ([0.5, 0, 0, 0.5], [0.25, 0.25, 0.25, 0.25])}
w = 0.36
for ax, (title, (q, c)) in zip(axes, vals.items()):
    x = np.arange(4)
    ax.bar(x - w / 2 - 0.01, q, w, color=bs.C["blue"], label="エンタングルした状態 $|\\Phi^+\\rangle$")
    ax.bar(x + w / 2 + 0.01, c, w, color=bs.C["orange"], label="古典的な混合（$|00\\rangle$ か $|11\\rangle$）")
    for xi, v in zip(x, q):
        ax.text(xi - w / 2, v + 0.015, f"{v:g}", ha="center", fontsize=8, color=bs.INK)
    for xi, v in zip(x, c):
        ax.text(xi + w / 2, v + 0.015, f"{v:g}", ha="center", fontsize=8, color=bs.INK)
    ax.set_xticks(x)
    ax.set_xticklabels(outs[title], fontsize=8)
    ax.set_title(title, color=bs.INK)
    ax.set_ylim(0, 0.62)
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)
    ax.set_xlabel("（アリスの結果, ボブの結果）", fontsize=8)
axes[0].set_ylabel("同時確率")
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.03), labelcolor=bs.INK)
fig.tight_layout(rect=(0, 0.1, 1, 1))
bs.save(fig, "fig-06-correlations")
