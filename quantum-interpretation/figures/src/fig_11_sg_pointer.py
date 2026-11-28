"""図11.3: SG 装置での前測定。スピンの成分ごとに原子の z 方向の波束が逆向きに動き、分かれていく。"""
import numpy as np
import bookstyle as bs

z = np.linspace(-9, 9, 1200)
s = 1.0
a2, b2 = 0.7, 0.3


def g(z, c):
    return np.exp(-(z - c) ** 2 / (2 * s**2)) / np.sqrt(2 * np.pi * s**2)


fig, axes = bs.plt.subplots(1, 3, figsize=(6.4, 2.7), sharey=True)
for ax, d, title in zip(axes, [0.0, 2.0, 8.0], ["磁石に入る前", "磁石を出て飛行中", "さらに飛行した後"]):
    ax.fill_between(z, a2 * g(z, d / 2), color=bs.C["blue"], alpha=0.25, lw=0)
    ax.plot(z, a2 * g(z, d / 2), color=bs.C["blue"], label="$|0\\rangle$ の成分（重み 0.7）")
    ax.fill_between(z, b2 * g(z, -d / 2), color=bs.C["orange"], alpha=0.25, lw=0)
    ax.plot(z, b2 * g(z, -d / 2), color=bs.C["orange"], label="$|1\\rangle$ の成分（重み 0.3）")
    ov = np.exp(-d**2 / (8 * s**2))
    ax.set_title(title, fontsize=10)
    ax.text(0.5, 0.93, f"重なり {ov:.2f}" if ov > 0.005 else f"重なり {ov:.0e}".replace("e-0", "×10$^{-") + "}$",
            transform=ax.transAxes, ha="center", va="top", fontsize=8.5, color=bs.INK2)
    ax.set_xticks([-8, -4, 0, 4, 8])
    ax.set_ylim(0, 0.34)
axes[0].set_ylabel("確率密度")
axes[0].set_yticks([0, 0.1, 0.2, 0.3])
fig.supxlabel("原子の位置 $z$（波束の幅を単位として）", fontsize=10, y=0.13)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.06), labelcolor=bs.INK)
fig.tight_layout(rect=(0, 0.14, 1, 1))
bs.save(fig, "fig-11-sg-pointer")
