"""図 fig-06-nosignaling: アリスの測定の選択と、ボブの系の条件付き状態。z を測れば |0>,|1>、x を測れば |+>,|->。
どちらでも平均（結果を知らないときの状態）はブロッホ球の中心 I/2 になる。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 2, figsize=(6.8, 3.5))
t = np.linspace(0, 2 * np.pi, 300)
# (x, z, ラベル, ラベルの位置)
cfg = [("アリスが $z$ を測定した場合",
        [(0, 1, "$|0\\rangle$（アリスの結果 $+1$、確率 1/2）", (0.12, 1.12)),
         (0, -1, "$|1\\rangle$（アリスの結果 $-1$、確率 1/2）", (0.12, -1.25))]),
       ("アリスが $x$ を測定した場合",
        [(1, 0, "$|+\\rangle$（アリスの結果 $+1$、確率 1/2）", (0.12, 1.12)),
         (-1, 0, "$|-\\rangle$（アリスの結果 $-1$、確率 1/2）", (-1.45, -1.25))])]
for ax, (title, pts) in zip(axes, cfg):
    ax.set_aspect("equal"); ax.axis("off")
    ax.fill(np.cos(t), np.sin(t), color=bs.FILL_BLUE)
    ax.plot(np.cos(t), np.sin(t), color=bs.C["blue"], lw=2)
    ax.plot([-1.1, 1.1], [0, 0], color=bs.MUTED, lw=0.6); ax.plot([0, 0], [-1.1, 1.1], color=bs.MUTED, lw=0.6)
    ax.text(1.14, -0.04, "$x$", color=bs.INK2, fontsize=9, va="center")
    ax.text(-0.22, 1.13, "$z$", color=bs.INK2, fontsize=9)
    for x, z, lab, (tx, tz) in pts:
        ax.plot([0, x], [0, z], color=bs.C["orange"], lw=1.2, ls="--")
        ax.plot(x, z, "o", color=bs.C["orange"], ms=8, zorder=4)
        if z != 0:
            ax.text(tx, tz, lab, color=bs.INK, fontsize=8, va="center")
        else:
            ax.annotate(lab, xy=(x, z), xytext=(tx, tz), color=bs.INK, fontsize=8, va="center",
                        arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.7, shrinkA=2, shrinkB=5))
    ax.plot(0, 0, "o", color=bs.C["aqua"], ms=9, zorder=5)
    ax.annotate("平均 $=\\hat I/2$", xy=(0, 0), xytext=(0.22, -0.45), color=bs.INK, fontsize=8,
                arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.7, shrinkA=1, shrinkB=5))
    ax.set_title(title, fontsize=10, color=bs.INK)
    ax.set_xlim(-1.5, 2.2); ax.set_ylim(-1.4, 1.35)
fig.text(0.5, 0.02, "ボブの系の条件付き状態（橙）と、結果を知らないときの状態（緑）", ha="center", color=bs.INK2, fontsize=9)
fig.tight_layout(rect=(0, 0.06, 1, 1))
bs.save(fig, "fig-06-nosignaling")
