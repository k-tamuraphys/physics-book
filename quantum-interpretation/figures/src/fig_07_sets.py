"""図7.x: 相関の集合の包含関係（模式図）。局所的 ⊂ 量子力学 ⊂ 信号不可能。
上方向が CHSH 量 S の増える向き。決定論的な作戦は 内側の集合の頂点で、3 つの集合のどれにも属する。"""
import numpy as np
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(6.2, 3.9, xlim=(-5.6, 5.8), ylim=(-3.4, 3.6))
v = 1.5  # 局所的な多角形（正方形）の頂点 (±v, ±v)
corners = [(v, v), (v, -v), (-v, -v), (-v, v)]
# 信号不可能：正方形の頂点に、各辺の外側の頂点（PR 箱）を加えた八角形
P = 3.25
ns = [(0, P), (v, v), (P, 0), (v, -v), (0, -P), (-v, -v), (-P, 0), (-v, v)]
ax.add_patch(mp.Polygon(ns, closed=True, fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.6, zorder=1))
# 量子力学：各辺の上に、頂点を通って外へふくらむ円弧
Q = 2.15
c = (Q**2 - 2 * v**2) / (2 * (Q - v))  # 中心 (0,c)、(±v, v) と (0, Q) を通る円
R = Q - c
pts = []
for k in range(4):
    rot = np.array([[np.cos(-k * np.pi / 2), -np.sin(-k * np.pi / 2)], [np.sin(-k * np.pi / 2), np.cos(-k * np.pi / 2)]])
    a0 = np.arctan2(v - c, -v)  # 左端 (-v, v)
    a1 = np.arctan2(v - c, v)   # 右端 (v, v)
    ts = np.linspace(a0, a1, 80)
    arc = np.c_[R * np.cos(ts), c + R * np.sin(ts)]
    pts.append(arc @ rot.T)
ax.add_patch(mp.Polygon(np.vstack(pts), closed=True, fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.6, zorder=2))
ax.add_patch(mp.Polygon(corners, closed=True, fc=bs.FILL_GRAY, ec=bs.INK2, lw=1.6, zorder=3))
ax.text(0, 0.25, "局所的な\n隠れた変数", ha="center", va="center", color=bs.INK, fontsize=9, zorder=4)
ax.text(0, -0.6, r"$|S|\leq 2$", ha="center", va="center", color=bs.INK, fontsize=9, zorder=4)
for (x, y) in corners:
    ax.plot([x], [y], "o", color=bs.INK2, ms=6, mec="white", mew=1.2, zorder=5)
ax.plot([0], [P], "o", color=bs.C["orange"], ms=7, mec="white", mew=1.5, zorder=5)
ax.text(0.3, P + 0.05, "PR 箱（$S=4$）", color=bs.INK, fontsize=9, va="center")
ax.plot([0], [Q], "o", color=bs.C["blue"], ms=7, mec="white", mew=1.5, zorder=5)
ax.annotate(r"ツィレルソン限界（$S=2\sqrt{2}$）", xy=(0, Q), xytext=(-1.0, 2.9), color=bs.INK, fontsize=8.5, ha="right", va="center", zorder=6,
            arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.annotate("決定論的な作戦\n（内側の集合の頂点。\n3 つの集合のどれにも属する）", xy=(v, -v), xytext=(2.6, -2.55), color=bs.INK, fontsize=8.5,
            arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.text(3.0, 2.3, "外側：信号不可能性を\n満たす相関\n（$|S|\\leq 4$）", color=bs.INK, fontsize=9, va="center")
ax.annotate("", xy=(2.2, 0.9), xytext=(3.0, 1.75), arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.text(-5.5, -1.9, "中間：量子力学で\n実現できる相関\n（$|S|\\leq 2\\sqrt{2}$）", color=bs.INK, fontsize=9, va="center")
ax.annotate("", xy=(-1.85, -0.8), xytext=(-3.05, -1.35), arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.annotate("", xy=(0, 3.45), xytext=(-4.9, 3.45), arrowprops=dict(arrowstyle="-", color=bs.GRID, lw=0))
ax.annotate("$S$ が大きい向き", xy=(-4.6, 1.9), xytext=(-4.6, 0.4), color=bs.INK2, fontsize=8.5, ha="center",
            arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.0))
bs.save(fig, "fig-07-sets")
