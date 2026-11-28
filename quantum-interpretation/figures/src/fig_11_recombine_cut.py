"""図11.x: SG の再合流（第2章の実験 4）で、原子の位置の記録をどの時点で確定したものとして扱うか。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = bs.diagram(width=6.8, height=4.6, xlim=(0, 15.0), ylim=(0, 10.2))
w, h = 2.05, 1.25


def box(x, y, text, quantum=True):
    fc = bs.FILL_BLUE if quantum else bs.FILL_GRAY
    ec = bs.C["blue"] if quantum else bs.MUTED
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.3, color=bs.INK, linespacing=1.15)


def arrow(x0, x1, y):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>", mutation_scale=10, lw=1.2, color=bs.INK2))


def cut(x, y, label):
    ax.plot([x, x], [y - 0.3, y + h + 0.3], color=bs.C["red"], lw=2.0, ls=(0, (4, 2)))
    ax.text(x, y - 0.5, label, ha="center", va="top", fontsize=7.8, color=bs.INK2)


xs = [0.2, 2.75, 5.3, 7.85]
rows = [
    (7.7, "(A) 合流の後まで原子の位置を状態ベクトルで記述する",
     ["SG$z$\n（＋出口）", "SG$x$ の磁場\nで分離", "逆向きの磁場\nで再合流", "SG$z$ で\n測定"], 4, "記録を確定", "$\\Pr(+1)=1$\n実験 4 と一致"),
    (4.4, "(B) 分かれた直後に、原子の位置を確定した記録として扱う",
     ["SG$z$\n（＋出口）", "SG$x$ の磁場\nで分離", "逆向きの磁場\nで再合流", "SG$z$ で\n測定"], 2, "記録を確定", "$\\Pr(+1)=1/2$\n実験 4 と不一致"),
    (1.1, "(C) 比較：合流させない通常の SG$x$ の測定",
     ["SG$z$\n（＋出口）", "SG$x$ の磁場\nで分離", "そのまま\nスクリーンへ"], 2, "記録を確定", "どちらの扱いでも\n上下 1/2 ずつ"),
]
for y, title, names, ncut, clab, pred in rows:
    ax.text(0.2, y + h + 0.45, title, fontsize=9, color=bs.INK, va="bottom")
    for i, nm in enumerate(names):
        box(xs[i], y, nm)
        if i < len(names) - 1:
            arrow(xs[i] + w + 0.04, xs[i + 1] - 0.04, y + h / 2)
    if ncut < len(names):
        xc = (xs[ncut - 1] + w + xs[ncut]) / 2
    else:
        xc = xs[ncut - 1] + w + 0.25
    cut(xc, y, clab)
    ax.text(11.0, y + h / 2, pred, fontsize=8.8, color=bs.INK, va="center", linespacing=1.3)
ax.add_patch(FancyArrowPatch((0.2, 0.15), (10.0, 0.15), arrowstyle="-|>", mutation_scale=10, lw=1.0, color=bs.MUTED))
ax.text(10.15, 0.15, "原子が装置を通る順（時間の順）", fontsize=8, color=bs.INK2, va="center")
bs.save(fig, "fig-11-recombine-cut")
