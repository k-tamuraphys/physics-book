"""図9.x: 存在的状態と認識的状態。古典（点と分布）、ψ存在的、ψ認識的の模式図。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 3, figsize=(7.2, 2.6))
x = np.linspace(0, 10, 600)


def bump(c, w):
    y = np.exp(-0.5 * ((x - c) / w) ** 2)
    return y / (y.sum() * (x[1] - x[0]))


def cbump(c, hw):
    """台が [c - hw, c + hw] に限られる山（外では厳密に 0）。"""
    y = np.where(abs(x - c) < hw, np.cos(np.pi * (x - c) / (2 * hw)) ** 2, 0.0)
    return y / (y.sum() * (x[1] - x[0]))


# (a) 古典：相空間の点と分布
ax = axes[0]
ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 2 * np.pi, 200)
ax.fill(5 + 2.6 * np.cos(t), 5 + 1.6 * np.sin(t), color=bs.FILL_ORANGE)
ax.plot(5 + 2.6 * np.cos(t), 5 + 1.6 * np.sin(t), color=bs.C["orange"], lw=1.5)
ax.plot(5.6, 5.3, "o", color=bs.C["blue"], ms=8)
ax.annotate("相空間の点\n（存在的状態）", xy=(5.6, 5.3), xytext=(6.5, 8.3), fontsize=8.5, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.text(5, 2.6, "確率分布 $\\mu(q,p)$\n（認識的状態）", ha="center", va="top", fontsize=8.5, color=bs.INK)
ax.arrow(0.6, 1.2, 8.8, 0, head_width=0.25, color=bs.MUTED, lw=0.8)
ax.arrow(0.6, 1.2, 0, 8.5, head_width=0.25, color=bs.MUTED, lw=0.8)
ax.text(9.7, 0.85, "$q$", fontsize=9, color=bs.INK2, ha="center", va="top")
ax.text(0.15, 9.7, "$p$", fontsize=9, color=bs.INK2, ha="right", va="center")
ax.set_xlim(0, 10.2); ax.set_ylim(-0.6, 10.2)
ax.set_title("(a) 古典力学", fontsize=10, color=bs.INK)

for ax, (y1, y2), title in ((axes[1], (0.8 * cbump(2.4, 1.6), 0.8 * cbump(7.6, 1.6)), "(b) ψ存在的"),
                           (axes[2], (bump(4.2, 0.75), bump(5.8, 0.75)), "(c) ψ認識的")):
    ax.fill_between(x, y1, color=bs.C["blue"], alpha=0.25, lw=0)
    ax.fill_between(x, y2, color=bs.C["orange"], alpha=0.25, lw=0)
    ax.plot(x, y1, color=bs.C["blue"], label="$\\mu_\\psi(\\lambda)$")
    ax.plot(x, y2, color=bs.C["orange"], label="$\\mu_\\phi(\\lambda)$")
    ax.set_xlabel("存在的状態 $\\lambda$（の集合 $\\Lambda$）", fontsize=9)
    ax.set_yticks([]); ax.set_xticks([])
    ax.set_ylim(0, 0.75); ax.grid(False)
    ax.set_title(title, fontsize=10, color=bs.INK)
axes[1].legend(loc="upper center", ncol=2, fontsize=8.5, handlelength=1.2)
ov = np.minimum(bump(4.2, 0.75), bump(5.8, 0.75))
axes[2].fill_between(x, ov, color=bs.C["aqua"], alpha=0.6, lw=0)
axes[2].annotate("重なり：どちらの\n準備とも両立する λ", xy=(5.0, 0.12), xytext=(6.4, 0.55), fontsize=8.5,
                 color=bs.INK, arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
axes[1].annotate("重ならない", xy=(5.0, 0.01), xytext=(5.0, 0.30), ha="center", fontsize=8.5,
                 color=bs.INK2, arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
fig.tight_layout()
bs.save(fig, "fig-09-ontic-epistemic")
