"""第2章：マッハ–ツェンダー干渉計の模式図。"""
import numpy as np
import matplotlib.patches as mp

import bookstyle as bs

fig, ax = bs.diagram(width=6.2, height=3.9, xlim=(-0.8, 15.5), ylim=(-0.3, 9.4))

A = (3.0, 1.5)    # BS1
B = (3.0, 7.0)    # 鏡 M1（上の経路）
Cc = (11.0, 1.5)  # 鏡 M2（下の経路）
Dd = (11.0, 7.0)  # BS2
OR = bs.C["orange"]


def seg(p, q, **kw):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=OR, lw=2.0, solid_capstyle="butt", zorder=2, **kw)


def mid_arrow(p, q, f=0.55):
    x = p[0] + f * (q[0] - p[0])
    y = p[1] + f * (q[1] - p[1])
    dx, dy = (q[0] - p[0]) * 0.01, (q[1] - p[1]) * 0.01
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=OR, lw=0, mutation_scale=14), zorder=3)


def splitter(c, label, dx=0.0, dy=0.0, ha="left"):
    L = 0.75
    rect = mp.Rectangle((c[0] - L, c[1] - 0.09), 2 * L, 0.18, angle=45, rotation_point="center",
                        fc=bs.FILL_BLUE, ec=bs.SERIES[0], lw=1.2, zorder=4)
    ax.add_patch(rect)
    ax.text(c[0] + dx, c[1] + dy, label, ha=ha, va="center", fontsize=8.5, color=bs.INK, linespacing=1.2)


def mirror(c, label, dx, dy, ha="left"):
    L = 0.75
    rect = mp.Rectangle((c[0] - L, c[1] - 0.13), 2 * L, 0.26, angle=45, rotation_point="center",
                        fc=bs.INK2, ec=bs.INK2, lw=1.0, zorder=4)
    ax.add_patch(rect)
    ax.text(c[0] + dx, c[1] + dy, label, ha=ha, va="center", fontsize=8.5, color=bs.INK)


def detector(c, label, orient):
    w, h = (1.0, 1.3) if orient == "right" else (1.3, 1.0)
    ax.add_patch(mp.FancyBboxPatch((c[0] - w / 2, c[1] - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.2",
                                   fc=bs.FILL_GRAY, ec=bs.INK2, lw=1.0, zorder=4))
    ax.text(c[0], c[1], label, ha="center", va="center", fontsize=9.5, color=bs.INK, weight="bold", zorder=5)


# 光源
ax.add_patch(mp.FancyBboxPatch((-0.1, 0.9), 1.6, 1.2, boxstyle="round,pad=0.02,rounding_size=0.15",
                               fc=bs.FILL_ORANGE, ec=bs.MUTED, lw=0.8))
ax.text(0.7, 1.5, "光源", ha="center", va="center", fontsize=9, color=bs.INK)
ax.text(0.7, 0.55, "光子を 1 個ずつ", ha="center", va="top", fontsize=7.5, color=bs.INK2)

seg((1.5, 1.5), A)
mid_arrow((1.5, 1.5), A, 0.5)
seg(A, B)
mid_arrow(A, B)
seg(B, Dd)
mid_arrow(B, Dd, 0.35)
seg(A, Cc)
mid_arrow(A, Cc, 0.3)
seg(Cc, Dd)
mid_arrow(Cc, Dd)
D0 = (13.6, 7.0)
D1 = (11.0, 8.9)
seg(Dd, (D0[0] - 0.5, D0[1]))
seg(Dd, (D1[0], D1[1] - 0.5))

splitter(A, "BS1", dx=0.55, dy=-0.55)
mirror(B, "鏡", dx=-0.65, dy=0.55, ha="right")
mirror(Cc, "鏡", dx=0.65, dy=-0.55)
splitter(Dd, "BS2", dx=-0.6, dy=0.6, ha="right")
detector(D0, "D0", "right")
detector(D1, "D1", "up")

# 経路の名前
ax.text(2.6, 4.25, "上の経路\n（経路 B：反射）", ha="right", va="center", fontsize=8.5, color=bs.INK2)
ax.text(7.0, 1.05, "下の経路（経路 A：透過）", ha="center", va="top", fontsize=8.5, color=bs.INK2)

# 位相板（下の経路）
ax.add_patch(mp.Rectangle((8.0, 1.0), 0.35, 1.0, fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.0, zorder=5))
ax.text(8.17, 2.25, r"位相板 $\varphi$", ha="center", va="bottom", fontsize=8.5, color=bs.INK)

# 遮蔽板・経路検出器を置く位置（上の経路、破線）
ax.add_patch(mp.Rectangle((6.4, 6.35), 0.5, 1.3, fc="none", ec=bs.INK2, lw=1.0, ls="--", zorder=5))
ax.text(6.65, 7.9, "遮蔽板または\n経路検出器を置く位置", ha="center", va="bottom", fontsize=7.5, color=bs.INK2,
        linespacing=1.2)

bs.save(fig, "fig-02-mz")
