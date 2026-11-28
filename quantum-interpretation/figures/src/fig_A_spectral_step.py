"""図 fig-A-spectral-step: スペクトル分解の証明の第 2 段（d=3 の模式図）。

固有ベクトル |e_1> に直交するケットの全体 W（平面）と、W のケット |w> が
エルミート演算子 A で W の中のケット A|w> に移る様子。

実行: python3 figures/src/fig_A_spectral_step.py
"""
import numpy as np
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(width=5.4, height=3.4, xlim=(-3.3, 3.4), ylim=(-1.3, 2.25))

# 斜投影：3 次元の (x, y, z) を紙面の点に移す
EX, EY, EZ = np.array([1.0, 0.0]), np.array([0.6, 0.4]), np.array([0.0, 1.0])


def proj(x, y, z=0.0):
    return x * EX + y * EY + z * EZ


def arrow(p, q, color, lw=2.0, ms=14, z=4):
    ax.annotate("", xy=q, xytext=p, zorder=z,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=ms,
                                shrinkA=0, shrinkB=0))


# 平面 W
corners = [proj(2.2, 1.5), proj(2.2, -1.5), proj(-2.2, -1.5), proj(-2.2, 1.5)]
ax.add_patch(mp.Polygon(corners, closed=True, fc=bs.FILL_BLUE, ec=bs.MUTED, lw=0.9, zorder=1))
ax.text(*(proj(-2.2, -1.5) + np.array([0.45, 0.12])), r"$W$", ha="left", va="bottom",
        color=bs.INK, fontsize=12, zorder=3)

# |e_1>（W に垂直）
O = proj(0, 0)
ax.plot([O[0], O[0]], [O[1], -1.15], color=bs.MUTED, lw=0.9, ls=(0, (3, 2)), zorder=2)
arrow(O, proj(0, 0, 1.85), bs.INK2, lw=1.8)
ax.text(0.12, 1.9, r"$|e_1\rangle$", ha="left", va="center", color=bs.INK, fontsize=11.5)
ax.text(0.12, 1.42, r"$\hat{A}|e_1\rangle=\lambda_1|e_1\rangle$", ha="left", va="center",
        color=bs.INK2, fontsize=9.5)
# 直角の印
s = 0.16
ax.plot([s, s, 0], [0, s, s], color=bs.INK2, lw=0.8, zorder=3)

# W の中の |w> と A|w>
w = proj(1.25, -0.95)
Aw = proj(0.75, 1.0)
arrow(O, w, bs.C["blue"])
arrow(O, Aw, bs.C["orange"])
ax.text(w[0] + 0.1, w[1] - 0.02, r"$|w\rangle$", ha="left", va="center", color=bs.INK, fontsize=11.5,
        zorder=5)
ax.text(Aw[0] + 0.1, Aw[1] - 0.03, r"$\hat{A}|w\rangle$", ha="left", va="center", color=bs.INK,
        fontsize=11.5, zorder=5)

# A による移り方
ax.annotate("", xy=Aw + np.array([0.0, -0.13]), xytext=w + np.array([0.12, 0.2]), zorder=4,
            arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.0, mutation_scale=10,
                            connectionstyle="arc3,rad=0.35", shrinkA=2, shrinkB=2))
ax.text(1.64, -0.13, r"$\hat{A}$", ha="left", va="center", color=bs.INK, fontsize=11.5, zorder=5)

ax.plot([O[0]], [O[1]], "o", color=bs.INK, ms=3.5, zorder=6)

bs.save(fig, "fig-A-spectral-step")
