"""第2章：二重スリットと電子線バイプリズムの対応（模式図。縮尺は正確でない）。

左：二重スリット。2 つのスリットを通る 2 本の道筋がスクリーン上で重なる。
右：電子線バイプリズム。紙面に垂直に張った細い糸（正の電圧）の両側を通る電子が、
糸に引き寄せられて互いに近づく向きに曲がり、その先で重なる。
"""
import numpy as np

import bookstyle as bs

fig, ax = bs.diagram(width=6.6, height=2.9, xlim=(0, 20), ylim=(-0.6, 8.0))
LINE = dict(color=bs.C["orange"], lw=1.8)


def source(x, y):
    ax.plot([x], [y], "o", ms=9, color=bs.INK2)
    ax.text(x, y - 0.75, "電子源", ha="center", va="top", fontsize=8, color=bs.INK2)


def screen(x, y0, y1):
    ax.plot([x, x], [y0, y1], color=bs.INK, lw=3)
    ax.text(x, y0 - 0.25, "スクリーン", ha="center", va="top", fontsize=8, color=bs.INK2)


def overlap(x0, x1, yc, h):
    ax.fill([x0, x1, x1, x0], [yc, yc + h, yc - h, yc], color=bs.FILL_BLUE, zorder=0)


# ---- 左：二重スリット
yc = 3.7
source(0.6, yc)
ax.plot([4.0, 4.0], [0.6, 3.1], color=bs.INK, lw=3)
ax.plot([4.0, 4.0], [3.5, 3.9], color=bs.INK, lw=3)
ax.plot([4.0, 4.0], [4.3, 6.8], color=bs.INK, lw=3)
ax.text(4.0, 7.05, "スリットの板", ha="center", va="bottom", fontsize=8, color=bs.INK2)
for ys in (3.3, 4.1):
    ax.plot([0.6, 4.0], [yc, ys], **LINE)
    ax.plot([4.0, 8.6], [ys, yc + (yc - ys) * 2.2], **LINE)
overlap(5.6, 8.6, yc, 1.3)
screen(8.6, 0.8, 6.6)
ax.text(4.6, 0.1, "二重スリット", ha="center", fontsize=9.5, color=bs.INK, weight="bold")

# ---- 右：電子線バイプリズム
x0 = 11.0
source(x0, yc)
xf = 14.5
ax.plot([xf], [yc], "o", ms=5, color=bs.INK, zorder=5)
ax.annotate("細い糸（正の電圧。\n紙面に垂直に張る）", xy=(xf, yc - 0.12), xytext=(xf, 1.3),
            ha="center", va="center", fontsize=8, color=bs.INK2,
            arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=0.8))
for sgn in (+1, -1):
    yb = yc + sgn * 1.1
    ax.plot([x0, xf], [yc, yb], **LINE)
    ax.plot([xf, 19.2], [yb, yc - sgn * 1.6], **LINE)
overlap(16.4, 19.2, yc, 1.4)
screen(19.2, 0.8, 6.6)
ax.text(15.1, 0.1, "電子線バイプリズム", ha="center", fontsize=9.5, color=bs.INK, weight="bold")
ax.text(17.8, 6.0, "重なる領域", ha="center", fontsize=8, color=bs.INK2)
ax.text(7.2, 6.0, "重なる領域", ha="center", fontsize=8, color=bs.INK2)

bs.save(fig, "fig-02-biprism")
