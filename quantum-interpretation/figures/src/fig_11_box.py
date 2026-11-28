"""図11.1: 装置を箱として扱う記述（第3〜10章）と、箱を開けた記述（第11章）の対比。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


def box(ax, x, y, w, h, text, fc=bs.FILL_GRAY, ec=bs.MUTED, fs=10, ls="-", color=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec=ec, lw=1.2, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color or bs.INK)


def arrow(ax, x0, y0, x1, y1, color=bs.INK2):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=12, lw=1.4, color=color))


fig, ax = bs.diagram(width=6.4, height=3.9, xlim=(0, 12.8), ylim=(0, 7.8))
# (a) 箱として扱う
ax.text(0.1, 7.4, "(a) 装置を箱として扱う（第3〜10章）", fontsize=10.5, color=bs.INK, va="center")
box(ax, 0.4, 5.1, 2.6, 1.4, "系 S\n$\\alpha|0\\rangle+\\beta|1\\rangle$", fc=bs.FILL_BLUE, ec=bs.C["blue"])
arrow(ax, 3.1, 5.8, 4.2, 5.8)
box(ax, 4.3, 4.9, 3.4, 1.8, "測定装置\n（中身を問わない箱）", fc="#4a4a48", ec="#4a4a48", color="white")
arrow(ax, 7.8, 5.8, 8.9, 5.8)
ax.text(9.0, 6.25, "結果 0：確率 $|\\alpha|^2$", fontsize=9.5, color=bs.INK, va="center")
ax.text(9.0, 5.35, "結果 1：確率 $|\\beta|^2$", fontsize=9.5, color=bs.INK, va="center")
ax.text(9.0, 4.65, "（要請2・3 を S に適用）", fontsize=8.5, color=bs.INK2, va="center")
# (b) 箱を開ける
ax.text(0.1, 3.55, "(b) 箱を開ける（本章）", fontsize=10.5, color=bs.INK, va="center")
box(ax, 0.4, 1.3, 2.6, 1.4, "系 S\n$\\alpha|0\\rangle+\\beta|1\\rangle$", fc=bs.FILL_BLUE, ec=bs.C["blue"])
ax.add_patch(FancyBboxPatch((4.5, 0.6), 3.0, 2.6, boxstyle="round,pad=0.02,rounding_size=0.12",
                            fc="white", ec=bs.MUTED, lw=1.2, ls="--"))
ax.text(6.0, 2.85, "装置 M も量子系", fontsize=9.5, color=bs.INK, ha="center")
box(ax, 4.9, 1.0, 2.2, 1.3, "指針\n$|M_{\\mathrm{r}}\\rangle$", fc=bs.FILL_ORANGE, ec=bs.C["orange"], fs=9.5)
arrow(ax, 3.1, 1.95, 4.8, 1.65)
ax.text(3.75, 2.45, "相互作用", fontsize=8.5, color=bs.INK2, ha="center")
arrow(ax, 7.6, 1.9, 8.9, 1.9)
ax.text(9.0, 2.35, "$\\alpha|0\\rangle|M_0\\rangle+\\beta|1\\rangle|M_1\\rangle$", fontsize=10, color=bs.INK, va="center")
ax.text(9.0, 1.55, "（要請4 だけで計算）", fontsize=8.5, color=bs.INK2, va="center")
ax.text(9.0, 0.95, "確率はどこで出るのか？", fontsize=9.5, color=bs.INK, va="center")
bs.save(fig, "fig-11-box")
