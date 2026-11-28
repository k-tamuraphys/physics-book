"""図11.4: フォン・ノイマン連鎖と 3 通りの切断の位置。どこに切断を置いても予言は同じ。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = bs.diagram(width=6.6, height=4.9, xlim=(0, 14.4), ylim=(0, 10.8))
names = ["系 S", "装置 M", "装置 M′", "観測者 O"]
xs = [1.0, 3.9, 6.8, 9.7]
w, h = 2.1, 1.1
rows = [(8.1, 1, "(a) 切断を S と M の間に置く"), (5.2, 2, "(b) 切断を M と M′ の間に置く"), (2.3, 3, "(c) 切断を M′ と O の間に置く")]
for y, ncut, title in rows:
    ax.text(0.2, y + h + 0.35, title, fontsize=10, color=bs.INK, va="bottom")
    for i, (x, nm) in enumerate(zip(xs, names)):
        quantum = i < ncut
        fc = bs.FILL_BLUE if quantum else bs.FILL_GRAY
        ec = bs.C["blue"] if quantum else bs.MUTED
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.2))
        ax.text(x + w / 2, y + h / 2, nm, ha="center", va="center", fontsize=9.5, color=bs.INK)
        if i < 3:
            ax.add_patch(FancyArrowPatch((x + w + 0.05, y + h / 2), (xs[i + 1] - 0.05, y + h / 2),
                                         arrowstyle="-|>", mutation_scale=10, lw=1.2, color=bs.INK2))
    xc = (xs[ncut - 1] + w + xs[ncut]) / 2
    ax.plot([xc, xc], [y - 0.35, y + h + 0.3], color=bs.C["red"], lw=2.0, ls=(0, (4, 2)))
    ax.text(xc, y - 0.55, "切断", color=bs.INK, fontsize=8.5, ha="center", va="top")
    ax.text(12.15, y + h / 2 + 0.25, "$\\Pr(0)=|\\alpha|^2$", fontsize=9.5, color=bs.INK, va="center")
    ax.text(12.15, y + h / 2 - 0.3, "$\\Pr(1)=|\\beta|^2$", fontsize=9.5, color=bs.INK, va="center")
ax.text(13.1, 10.2, "予言", fontsize=9.5, color=bs.INK, ha="center")
for x0, fc, ec, lab in ((0.6, bs.FILL_BLUE, bs.C["blue"], "内側：状態ベクトルで記述（要請4）"),
                        (7.6, bs.FILL_GRAY, bs.MUTED, "外側：結果を出力するもの（要請2・3）")):
    ax.add_patch(FancyBboxPatch((x0, 0.25), 0.6, 0.45, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.0))
    ax.text(x0 + 0.8, 0.47, lab, fontsize=8.5, color=bs.INK2, va="center")
bs.save(fig, "fig-11-chain")
