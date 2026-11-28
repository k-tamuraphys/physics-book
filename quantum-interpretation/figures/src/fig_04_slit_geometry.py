"""図 fig-04-slit-geometry: 二重スリットの幾何。スリット間隔 d、スクリーンまでの距離 L、
スクリーン上の点 y までの距離 r1, r2 と、経路差 r2 - r1 ≈ d y / L。"""
import numpy as np
import bookstyle as bs

fig, ax = bs.diagram(width=6.4, height=3.0, xlim=(-1.6, 11.2), ylim=(-2.9, 3.3))

# スリットの板とスクリーン（縦方向を誇張して描く）
d = 1.2
Lx = 8.0
ax.plot([0, 0], [-2.6, -d / 2 - 0.15], color=bs.INK, lw=3)
ax.plot([0, 0], [-d / 2 + 0.15, d / 2 - 0.15], color=bs.INK, lw=3)
ax.plot([0, 0], [d / 2 + 0.15, 2.6], color=bs.INK, lw=3)
ax.plot([Lx, Lx], [-2.6, 2.9], color=bs.INK2, lw=2)
ax.text(Lx + 0.15, -2.55, "スクリーン", ha="left", va="bottom", color=bs.INK2, fontsize=9)
ax.text(-0.15, -2.55, "スリット", ha="right", va="bottom", color=bs.INK2, fontsize=9)
S1, S2 = np.array([0, d / 2]), np.array([0, -d / 2])
ax.text(-0.2, d / 2, "1", ha="right", va="center", color=bs.INK, fontsize=10)
ax.text(-0.2, -d / 2, "2", ha="right", va="center", color=bs.INK, fontsize=10)
# 中心線
ax.plot([0, Lx], [0, 0], color=bs.MUTED, lw=0.8, ls=(0, (3, 3)))
# 点 y
y = 2.1
Y = np.array([Lx, y])
ax.plot(*Y, "o", color=bs.INK, ms=5)
ax.text(Lx + 0.15, y, "点 $y$", ha="left", va="center", color=bs.INK, fontsize=10)
ax.annotate("", xy=(Lx + 0.9, y), xytext=(Lx + 0.9, 0),
            arrowprops=dict(arrowstyle="<->", color=bs.INK2, lw=0.9, mutation_scale=8))
ax.text(Lx + 1.0, y / 2, "$y$", ha="left", va="center", color=bs.INK, fontsize=10)
for S, lab, c, off in ((S1, "$r_1$", bs.C["blue"], 0.25), (S2, "$r_2$", bs.C["orange"], -0.35)):
    ax.plot([S[0], Y[0]], [S[1], Y[1]], color=c, lw=2)
    mid = (S + Y) / 2
    ax.text(mid[0], mid[1] + off, lab, ha="center", va="center", color=bs.INK, fontsize=10)
# 間隔 d と距離 L
ax.annotate("", xy=(-0.9, d / 2), xytext=(-0.9, -d / 2),
            arrowprops=dict(arrowstyle="<->", color=bs.INK2, lw=0.9, mutation_scale=8))
ax.text(-1.05, 0, "$d$", ha="right", va="center", color=bs.INK, fontsize=10)
ax.annotate("", xy=(Lx, -2.0), xytext=(0, -2.0),
            arrowprops=dict(arrowstyle="<->", color=bs.INK2, lw=0.9, mutation_scale=8))
ax.text(Lx / 2, -2.1, "$L$", ha="center", va="top", color=bs.INK, fontsize=10)
ax.text(1.1, 2.75, r"$r_2-r_1\approx d\,y/L$（$d,\ |y|\ll L$ のとき）", ha="left", va="center",
        color=bs.INK, fontsize=9.5)
ax.text(1.1, 2.25, "縦方向は誇張して描いている", ha="left", va="center", color=bs.INK2, fontsize=8.5)
bs.save(fig, "fig-04-slit-geometry")
