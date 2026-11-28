"""図13.1: 系と環境。第11章の記録装置 M 一つを、誰も読まない多数の環境の粒子に置き換える。"""
import numpy as np
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse


def box(ax, x, y, w, h, text, fc=bs.FILL_GRAY, ec=bs.MUTED, fs=9.5, color=None, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec=ec, lw=1.2, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color or bs.INK)


def arrow(ax, x0, y0, x1, y1, color=bs.INK2, lw=1.4, ms=11):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms, lw=lw, color=color))


fig, ax = bs.diagram(width=6.6, height=5.4, xlim=(0, 13.2), ylim=(0, 10.8))

# (a) 第11章：記録装置が一つ
ax.text(0.1, 10.4, "(a) 第11章：経路を記録する装置 M が一つ", fontsize=10.5, color=bs.INK, va="center")
box(ax, 0.4, 7.6, 2.8, 1.6, "系 S\n$\\alpha|0\\rangle+\\beta|1\\rangle$", fc=bs.FILL_BLUE, ec=bs.C["blue"])
arrow(ax, 3.3, 8.4, 4.6, 8.4)
box(ax, 4.7, 7.6, 2.6, 1.6, "記録装置 M\n（誰も読まない）", fc=bs.FILL_ORANGE, ec=bs.C["orange"])
arrow(ax, 7.4, 8.4, 8.4, 8.4)
ax.text(8.5, 8.85, "$\\alpha|0\\rangle|M_0\\rangle+\\beta|1\\rangle|M_1\\rangle$", fontsize=10, color=bs.INK, va="center")
ax.text(8.5, 8.0, "明瞭度 $=|\\langle M_0|M_1\\rangle|$", fontsize=9.5, color=bs.INK2, va="center")

# (b) 本章：環境
ax.text(0.1, 6.6, "(b) 本章：環境 E（多数の粒子）が同じ役割を果たす", fontsize=10.5, color=bs.INK, va="center")
# 物体の二つの位置（重ね合わせの二つの成分）
cx0, cx1, cy = 2.0, 4.4, 3.4
ax.add_patch(Circle((cx0, cy), 0.55, fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.5))
ax.add_patch(Circle((cx1, cy), 0.55, fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.5))
ax.text(cx0, cy, "$x$", ha="center", va="center", fontsize=10, color=bs.INK)
ax.text(cx1, cy, "$x'$", ha="center", va="center", fontsize=10, color=bs.INK)
ax.annotate("", xy=(cx1, 2.45), xytext=(cx0, 2.45), arrowprops=dict(arrowstyle="<->", color=bs.INK2, lw=1.0))
ax.text((cx0 + cx1) / 2, 2.05, "間隔 $\\Delta x$", ha="center", fontsize=9, color=bs.INK2)
ax.text((cx0 + cx1) / 2, 0.55, "系 S：二つの位置の重ね合わせ", ha="center", fontsize=9, color=bs.INK)
# 入射する環境の粒子（灰色）と、散乱後の粒子（成分ごとに少し違う向き）
rng = np.random.default_rng(3)
angles_in = [150, 200, 95, 60, 235]
for k, a in enumerate(np.radians(angles_in)):
    sx, sy = 3.2 + 2.6 * np.cos(a), cy + 2.3 * np.sin(a)
    ax.add_patch(Circle((sx, sy), 0.13, fc=bs.MUTED, ec="none"))
    arrow(ax, sx + 0.18 * np.cos(a + np.pi), sy + 0.18 * np.sin(a + np.pi),
          sx + 0.75 * np.cos(a + np.pi), sy + 0.75 * np.sin(a + np.pi), color=bs.MUTED, lw=1.1, ms=8)
ax.text(0.15, 5.6, "環境の粒子\n（空気分子・光子）", fontsize=8.5, color=bs.INK2, va="center")
for a0, col, dx in [(20, bs.C["blue"], -0.08), (32, bs.C["orange"], 0.08)]:
    a = np.radians(a0)
    arrow(ax, 5.1 + dx, cy + 0.5, 5.1 + dx + 1.4 * np.cos(a), cy + 0.5 + 1.4 * np.sin(a), color=col, lw=1.4, ms=9)
for a0, col, dx in [(-15, bs.C["blue"], -0.08), (-27, bs.C["orange"], 0.08)]:
    a = np.radians(a0)
    arrow(ax, 5.1 + dx, cy - 0.4, 5.1 + dx + 1.4 * np.cos(a), cy - 0.4 + 1.4 * np.sin(a), color=col, lw=1.4, ms=9)
ax.text(7.0, 5.55, "散乱された粒子の状態は物体の位置に", fontsize=8.5, color=bs.INK2, va="center")
ax.text(7.0, 5.1, "よって少し違う：$|e^{(k)}_x\\rangle$（青）, $|e^{(k)}_{x'}\\rangle$（橙）", fontsize=8.5, color=bs.INK2, va="center")
# 全体の状態と r
ax.text(7.3, 4.1, "$\\alpha|x\\rangle|E_0\\rangle+\\beta|x'\\rangle|E_1\\rangle$", fontsize=10.5, color=bs.INK, va="center")
ax.text(7.3, 3.2, "$r=\\langle E_1|E_0\\rangle=\\prod_k\\langle e^{(k)}_{x'}|e^{(k)}_x\\rangle$", fontsize=10, color=bs.INK, va="center")
ax.text(7.3, 2.15, "一つ一つの重なりは 1 に近くても、", fontsize=8.5, color=bs.INK2, va="center")
ax.text(7.3, 1.7, "積は急速に 0 に近づく", fontsize=8.5, color=bs.INK2, va="center")
bs.save(fig, "fig-13-environment")
