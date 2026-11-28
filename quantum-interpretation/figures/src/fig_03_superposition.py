"""図 fig-03-superposition: |+> と「確率 1/2 ずつで |0> か |1>」を、z 測定と x 測定で比べる。"""
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.0), sharey=True)
labels = ["$+1$", "$-1$"]
data = {"$z$ 方向の測定（SG$z$）": ([0.5, 0.5], [0.5, 0.5]),
        "$x$ 方向の測定（SG$x$）": ([1.0, 0.0], [0.5, 0.5])}
x = np.arange(2)
wdt = 0.36
for ax, (title, (sup, mix)) in zip(axes, data.items()):
    b1 = ax.bar(x - wdt / 2 - 0.01, sup, wdt, color=bs.C["blue"], label=r"重ね合わせ $|+\rangle$")
    b2 = ax.bar(x + wdt / 2 + 0.01, mix, wdt, color=bs.C["orange"],
                label=r"確率 1/2 ずつで $|0\rangle$ か $|1\rangle$")
    for bars in (b1, b2):
        for r in bars:
            hgt = r.get_height()
            ax.text(r.get_x() + r.get_width() / 2, hgt + 0.02, f"{hgt:.1f}".replace("1.0", "1").replace("0.0", "0"),
                    ha="center", va="bottom", color=bs.INK, fontsize=9)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_xlabel("測定結果")
    ax.set_title(title, fontsize=10)
    ax.set_ylim(0, 1.15)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("確率")
handles, labs = axes[0].get_legend_handles_labels()
fig.legend(handles, labs, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.07))
fig.tight_layout(rect=(0, 0, 1, 0.92))
bs.save(fig, "fig-03-superposition")
