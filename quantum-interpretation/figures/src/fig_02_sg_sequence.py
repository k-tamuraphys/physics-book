"""第2章：SG 装置を直列に並べた実験 1〜4 の模式図（理想化した構成）。"""
import numpy as np
import matplotlib.patches as mp

import bookstyle as bs

fig, ax = bs.diagram(width=6.6, height=5.6, xlim=(0, 16.5), ylim=(-0.2, 14.0))
BW, BH = 2.0, 1.5
DY = 0.4  # 出口の上下のずれ


def sg(x, y, label, fill=bs.FILL_BLUE):
    ax.add_patch(mp.FancyBboxPatch((x, y - BH / 2), BW, BH, boxstyle="round,pad=0.02,rounding_size=0.12",
                                   fc=fill, ec=bs.MUTED, lw=0.8))
    ax.text(x + BW / 2, y, label, ha="center", va="center", fontsize=10, color=bs.INK)
    ax.text(x + BW + 0.08, y + DY, "+", ha="left", va="center", fontsize=9, color=bs.INK2)
    ax.text(x + BW + 0.08, y - DY, "−", ha="left", va="center", fontsize=9, color=bs.INK2)
    return x + BW


def beam(x0, y0, x1, y1):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=bs.C["orange"], lw=1.8, shrinkA=0, shrinkB=0))


def block(x, y):
    ax.plot([x + 0.35, x + 0.75], [y, y], color=bs.C["orange"], lw=1.8)
    ax.plot([x + 0.8, x + 0.8], [y - 0.28, y + 0.28], color=bs.INK, lw=3)


def result(x, y, plus, minus):
    ax.text(x + 0.5, y + DY, f"{plus}", ha="left", va="center", fontsize=9.5, color=bs.INK)
    ax.text(x + 0.5, y - DY, f"{minus}", ha="left", va="center", fontsize=9.5, color=bs.INK)


def source(y):
    ax.text(0.2, y, "原子", ha="left", va="center", fontsize=8.5, color=bs.INK2)
    beam(1.05, y, 1.7, y)


def row_title(y, title, note):
    ax.text(0.2, y + 1.35, title, ha="left", va="center", fontsize=10, color=bs.INK, weight="bold")
    ax.text(1.75, y + 1.35, note, ha="left", va="center", fontsize=8.5, color=bs.INK2)


X1, X2, X3 = 1.7, 5.3, 8.9

# 実験 1
y = 12.0
row_title(y, "実験 1", "SG$z$ の + 出口 → SG$z$")
source(y)
e = sg(X1, y, "SG$z$")
block(e, y - DY)
beam(e + 0.35, y + DY, X2, y)
e = sg(X2, y, "SG$z$")
result(e, y, "100%", "0%")

# 実験 2
y = 8.6
row_title(y, "実験 2", "SG$z$ の + 出口 → SG$x$")
source(y)
e = sg(X1, y, "SG$z$")
block(e, y - DY)
beam(e + 0.35, y + DY, X2, y)
e = sg(X2, y, "SG$x$", fill=bs.FILL_ORANGE)
result(e, y, "50%", "50%")

# 実験 3
y = 5.2
row_title(y, "実験 3", "SG$z$ の + 出口 → SG$x$ の + 出口 → SG$z$")
source(y)
e = sg(X1, y, "SG$z$")
block(e, y - DY)
beam(e + 0.35, y + DY, X2, y)
e = sg(X2, y, "SG$x$", fill=bs.FILL_ORANGE)
block(e, y - DY)
beam(e + 0.35, y + DY, X3, y)
e = sg(X3, y, "SG$z$")
result(e, y, "50%", "50%")
ax.text(e + 1.9, y - DY, "← − が再び現れる", ha="left", va="center", fontsize=8.5, color=bs.INK2)

# 実験 4：SGx の 2 本を区別せずに再合流
y = 1.8
row_title(y, "実験 4", "SG$z$ の + 出口 → SG$x$ で分けた 2 本を、区別せずに再合流 → SG$z$")
source(y)
e = sg(X1, y, "SG$z$")
block(e, y - DY)
xr0, xr1 = X2, X3 - 0.35
ax.add_patch(mp.FancyBboxPatch((xr0, y - BH / 2 - 0.15), xr1 - xr0, BH + 0.3,
                               boxstyle="round,pad=0.02,rounding_size=0.12", fc=bs.FILL_ORANGE,
                               ec=bs.MUTED, lw=0.8))
beam(e + 0.35, y + DY, xr0, y)
t = np.linspace(0, 1, 100)
for sgn in (+1, -1):
    xx = xr0 + 0.15 + (xr1 - xr0 - 0.3) * t
    yy = y + sgn * 0.5 * np.sin(np.pi * t)
    ax.plot(xx, yy, color=bs.C["orange"], lw=1.6)
ax.text((xr0 + xr1) / 2, y - 1.05, "SG$x$ と逆向きの磁石の組", ha="center", va="top", fontsize=7.5,
        color=bs.INK2)
ax.text((xr0 + xr1) / 2, y, "+／−", ha="center", va="center", fontsize=7.5, color=bs.INK2)
beam(xr1, y, X3, y)
e = sg(X3, y, "SG$z$")
result(e, y, "100%", "0%")
ax.text(e + 1.9, y + DY, "← 実験 1 と同じに戻る", ha="left", va="center", fontsize=8.5, color=bs.INK2)

bs.save(fig, "fig-02-sg-sequence")
