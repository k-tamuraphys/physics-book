"""図7.x: CHSH 不等式を最も大きく破る測定方向の配置（x–z 面内）。

インタラクティブ図 chsh と同じく、アリスの方向は実線、ボブの方向は破線の矢印で描く
（青・橙は、章内の他の図と同じく「量子力学」「ベルの模型」の系列色に取っておく）。
隣り合う方向の組には、鎖の不等式（式 eq:07-chain）で使う「食い違いの確率」を書き込む。
"""
import numpy as np
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(5.4, 4.4, xlim=(-1.95, 2.15), ylim=(-1.6, 1.75))
circ = mp.Circle((0, 0), 1.0, fill=False, ec=bs.GRID, lw=1.2)
ax.add_patch(circ)
ax.plot([-1.25, 1.25], [0, 0], color=bs.GRID, lw=0.8)
ax.plot([0, 0], [-1.25, 1.25], color=bs.GRID, lw=0.8)
ax.text(1.32, -0.02, "$x$", color=bs.INK2, va="center", fontsize=10)
ax.text(0.07, 1.27, "$z$", color=bs.INK2, ha="left", fontsize=10)


def arrow(theta, dashed, label, dx=0.0, dy=0.0):
    x, y = np.sin(theta), np.cos(theta)
    ax.plot([0, 0.93 * x], [0, 0.93 * y], color=bs.INK, lw=2.0, ls=(0, (4, 2.5)) if dashed else "-",
            solid_capstyle="butt")
    ax.annotate("", xy=(x, y), xytext=(0.9 * x, 0.9 * y),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK, lw=2.0, mutation_scale=14))
    ax.text(1.17 * x + dx, 1.17 * y + dy, label, color=bs.INK, ha="center", va="center", fontsize=10)


arrow(0, False, r"$\boldsymbol{a}_0$（0°）", dx=-0.45, dy=0.08)
arrow(np.pi / 2, False, r"$\boldsymbol{a}_1$（90°）", dx=0.2, dy=0.14)
arrow(np.pi / 4, True, r"$\boldsymbol{b}_0$（45°）", dx=0.28)
arrow(-np.pi / 4, True, r"$\boldsymbol{b}_1$（−45°）", dx=-0.28)

# 隣り合う方向の組（鎖のつなぎ目）：なす角 45°、一重項で「符号を反転したボブ」と食い違う確率 0.146
for t0, t1, r in ((0, np.pi / 4, 0.3), (np.pi / 4, np.pi / 2, 0.3), (-np.pi / 4, 0, 0.3)):
    ts = np.linspace(t0, t1, 40)
    ax.plot(r * np.sin(ts), r * np.cos(ts), color=bs.INK2, lw=0.9)
    tm = (t0 + t1) / 2
    ax.text((r + 0.17) * np.sin(tm), (r + 0.17) * np.cos(tm), "45°\n0.146", color=bs.INK2, fontsize=7.5,
            ha="center", va="center", linespacing=1.0)
# 両端の組 a1–b1：なす角 135°、食い違いの確率 0.854
ts = np.linspace(-np.pi / 4, np.pi / 2, 80)
ax.plot(0.74 * np.sin(ts), 0.74 * np.cos(ts), color=bs.INK2, lw=0.9, ls=":")
ax.text(0.62, -0.42, "$\\boldsymbol{a}_1$ と $\\boldsymbol{b}_1$（点線の弧）\n135°, 0.854",
        color=bs.INK2, fontsize=7.5, ha="left", va="center", linespacing=1.1)

ax.text(0.1, -1.38, "実線：アリスの方向　破線：ボブの方向", color=bs.INK, ha="center", fontsize=9)
ax.text(0.1, -1.56, "数字はなす角と、食い違いの確率 $\\sin^2(\\Theta/2)$", color=bs.INK2, ha="center", fontsize=8.5)
bs.save(fig, "fig-07-chsh-angles")
