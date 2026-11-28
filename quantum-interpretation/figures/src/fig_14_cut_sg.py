"""図14.x: SG 測定の連鎖と 3 つの切断の位置。どこに切断を置いても Pr(上)=|α|^2。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = bs.diagram(width=6.8, height=5.0, xlim=(0, 15.0), ylim=(0, 11.0))
names = ["スピン", "原子の位置", "検出器\n（板の上の跡）", "増幅・記録", "実験者の\n視覚"]
xs = [0.3, 2.65, 5.0, 7.35, 9.7]
w, h = 2.0, 1.25
rows = [(8.3, 1, "(1) スピンの直後に切断"),
        (5.25, 2, "(2) 原子の位置の後に切断"),
        (2.2, 3, "(3) 検出器の後に切断")]
for y, ncut, title in rows:
    ax.text(0.3, y + h + 0.35, title, fontsize=10, color=bs.INK, va="bottom")
    for i, (x, nm) in enumerate(zip(xs, names)):
        quantum = i < ncut
        fc = bs.FILL_BLUE if quantum else bs.FILL_GRAY
        ec = bs.C["blue"] if quantum else bs.MUTED
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    fc=fc, ec=ec, lw=1.2))
        ax.text(x + w / 2, y + h / 2, nm, ha="center", va="center", fontsize=8.6, color=bs.INK,
                linespacing=1.1)
        if i < len(xs) - 1:
            ax.add_patch(FancyArrowPatch((x + w + 0.03, y + h / 2), (xs[i + 1] - 0.03, y + h / 2),
                                         arrowstyle="-|>", mutation_scale=9, lw=1.1, color=bs.INK2))
    xc = (xs[ncut - 1] + w + xs[ncut]) / 2
    ax.plot([xc, xc], [y - 0.3, y + h + 0.25], color=bs.C["red"], lw=2.0, ls=(0, (4, 2)))
    ax.text(xc, y - 0.42, "切断", color=bs.INK, fontsize=8.3, ha="center", va="top")
    ax.text(12.2, y + h / 2 + 0.28, "Pr(上) = 0.7", fontsize=9.5, color=bs.INK, va="center")
    ax.text(12.2, y + h / 2 - 0.3, "Pr(下) = 0.3", fontsize=9.5, color=bs.INK, va="center")
ax.text(13.25, 10.35, "予言", fontsize=9.5, color=bs.INK, ha="center")
for x0, fc, ec, lab in ((0.3, bs.FILL_BLUE, bs.C["blue"], "内側：状態ベクトルで記述する"),
                        (7.3, bs.FILL_GRAY, bs.MUTED, "外側：結果を出力するものとして扱う")):
    ax.add_patch(FancyBboxPatch((x0, 0.25), 0.6, 0.45, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec=ec, lw=1.0))
    ax.text(x0 + 0.8, 0.47, lab, fontsize=8.5, color=bs.INK2, va="center")
bs.save(fig, "fig-14-cut-sg")
