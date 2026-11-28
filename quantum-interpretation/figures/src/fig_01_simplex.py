"""第1章：古典的な状態空間。2 状態系（線分）と 3 状態系（三角形 = 単体）。"""
import numpy as np

import bookstyle as bs

fig, ax = bs.diagram(width=6.4, height=3.4, xlim=(0, 14), ylim=(-1.4, 6.3))

# ---- 左：古典ビット（線分）
x0, x1, y = 0.8, 5.8, 2.6
ax.plot([x0, x1], [y, y], color=bs.SERIES[0], lw=3, solid_capstyle="round")
for x, lab, sub in ((x0, "表", "Pr(表) = 1"), (x1, "裏", "Pr(表) = 0")):
    ax.plot([x], [y], "o", ms=10, color=bs.SERIES[0], zorder=5)
    ax.text(x, y + 0.55, lab, ha="center", va="bottom", fontsize=10, color=bs.INK, weight="bold")
    ax.text(x, y - 1.15, sub, ha="center", va="top", fontsize=8, color=bs.INK2)
pp = 0.7
xm = x0 + (1 - pp) * (x1 - x0)
ax.plot([xm], [y], "o", ms=8, color=bs.C["orange"], zorder=6)
ax.text(xm, y - 0.55, "Pr(表) = 0.7", ha="center", va="top", fontsize=8.5, color=bs.INK)
ax.text((x0 + x1) / 2, 5.9, "2 つの状態の系（古典ビット）", ha="center", fontsize=10, color=bs.INK)
ax.text((x0 + x1) / 2, -0.9, "端点 = 純粋状態、内部 = 混合状態", ha="center", fontsize=8.5, color=bs.INK2)

# ---- 右：3 状態系（三角形）
V = np.array([[8.0, 1.2], [13.2, 1.2], [10.6, 1.2 + 2.6 * np.sqrt(3)]])
V[:, 1] = V[:, 1] * 0.82 + 0.2
tri = np.vstack([V, V[0]])
ax.fill(V[:, 0], V[:, 1], color=bs.FILL_BLUE, zorder=0)
ax.plot(tri[:, 0], tri[:, 1], color=bs.SERIES[0], lw=2)
names = ["状態 1", "状態 2", "状態 3"]
offs = [(-0.2, -0.45, "right"), (0.2, -0.45, "left"), (0.3, 0.05, "left")]
for (vx, vy), nm, (dx, dy, ha) in zip(V, names, offs):
    ax.plot([vx], [vy], "o", ms=9, color=bs.SERIES[0], zorder=5)
    ax.text(vx + dx, vy + dy, nm, ha=ha, va="center", fontsize=9, color=bs.INK)
w = np.array([0.5, 0.3, 0.2])
P = w @ V
for k in range(3):
    ax.plot([P[0], V[k, 0]], [P[1], V[k, 1]], color=bs.MUTED, lw=0.8, ls="--", zorder=1)
ax.plot([P[0]], [P[1]], "o", ms=8, color=bs.C["orange"], zorder=6)
ax.text(P[0] + 0.25, P[1] + 0.25, "(0.5, 0.3, 0.2)", fontsize=8.5, color=bs.INK)
ax.text(10.6, 5.9, "3 つの状態の系", ha="center", fontsize=10, color=bs.INK)
ax.text(10.6, -0.75, "頂点 = 純粋状態。内部の点は頂点の混合として\n一通りに書ける", ha="center",
        fontsize=8.5, color=bs.INK2)
bs.save(fig, "fig-01-simplex")
