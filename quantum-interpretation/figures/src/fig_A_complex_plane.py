"""図 fig-A-complex-plane: 複素平面上の z, z^*, 絶対値と偏角、位相因子。

実行: python3 figures/src/fig_A_complex_plane.py
"""
import numpy as np
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(width=4.6, height=4.0, xlim=(-1.55, 2.45), ylim=(-1.75, 1.95))

# 軸
for (p, q) in (((-1.45, 0), (2.3, 0)), ((0, -1.65), (0, 1.8))):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=bs.MUTED, lw=0.9, mutation_scale=10,
                                shrinkA=0, shrinkB=0))
ax.text(2.33, -0.05, "実軸", ha="right", va="top", color=bs.INK2, fontsize=9)
ax.text(0.06, 1.8, "虚軸", ha="left", va="top", color=bs.INK2, fontsize=9)

# 単位円
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=bs.GRID, lw=1.2)
ax.text(-0.74, -0.76, "単位円", ha="right", va="top", color=bs.INK2, fontsize=8.5)

# z = a + ib
gam = np.deg2rad(38)
r = 1.9
a, b = r * np.cos(gam), r * np.sin(gam)
ax.plot([0, a], [0, b], color=bs.C["blue"], lw=2)
ax.plot([0, a], [0, -b], color=bs.C["orange"], lw=2)
ax.plot([a, a], [-b, b], color=bs.MUTED, lw=0.9, ls=(0, (3, 2)))
ax.plot([0, a], [b, b], color=bs.MUTED, lw=0.9, ls=(0, (3, 2)))
ax.plot([0, a], [-b, -b], color=bs.MUTED, lw=0.9, ls=(0, (3, 2)))
ax.plot([a], [b], "o", color=bs.C["blue"], ms=6.5)
ax.plot([a], [-b], "o", color=bs.C["orange"], ms=6.5)
ax.text(a + 0.08, b + 0.05, r"$z=a+ib$", ha="left", va="bottom", color=bs.INK, fontsize=10.5)
ax.text(a + 0.08, -b - 0.05, r"$z^*=a-ib$", ha="left", va="top", color=bs.INK, fontsize=10.5)
ax.text(a, -0.07, r"$a$", ha="left", va="top", color=bs.INK, fontsize=10.5)
ax.text(-0.07, b, r"$b$", ha="right", va="center", color=bs.INK, fontsize=10.5)
ax.text(-0.07, -b, r"$-b$", ha="right", va="center", color=bs.INK, fontsize=10.5)
ax.text(0.62 * a - 0.12, 0.62 * b + 0.13, r"$|z|$", ha="center", va="bottom", color=bs.INK, fontsize=10.5)

# 偏角
ax.add_patch(mp.Arc((0, 0), 0.9, 0.9, theta1=0, theta2=np.rad2deg(gam), color=bs.INK2, lw=1.0))
ax.text(0.56 * np.cos(gam / 2), 0.56 * np.sin(gam / 2), r"$\gamma$", ha="center", va="center",
        color=bs.INK, fontsize=10.5)

# 位相因子 e^{i gamma}（単位円上の点）
ax.plot([np.cos(gam)], [np.sin(gam)], "o", mfc="white", mec=bs.C["blue"], mew=1.6, ms=6.5, zorder=5)
ax.annotate(r"$e^{i\gamma}$", xy=(np.cos(gam) + 0.05, np.sin(gam) - 0.04), xytext=(1.42, 0.36),
            ha="center", va="center", color=bs.INK, fontsize=10.5,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8, shrinkA=2, shrinkB=2))
# 目盛の 1 と i（i は b のラベルと紛れないように、軸の左下に離して置く）
ax.text(1.03, -0.07, r"$1$", ha="left", va="top", color=bs.INK, fontsize=10.5)
ax.text(-0.07, 0.95, r"$i$", ha="right", va="top", color=bs.INK, fontsize=10.5)

bs.save(fig, "fig-A-complex-plane")
