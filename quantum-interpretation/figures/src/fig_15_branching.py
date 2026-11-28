"""図15: 多世界解釈から見た試金石 T1。系・装置・観測者・環境の状態ベクトルは要請4 に従って
二つの項の和になる。環境の状態が直交に近づく（デコヒーレンス）と二つの項は実用上干渉しなくなり、
それぞれが「分岐（世界）」と呼ばれる。基本法則に現れるのは全体の状態ベクトルだけである。
"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig, ax = bs.diagram(width=6.6, height=3.5, xlim=(0, 13.2), ylim=(0, 7))


def box(x, y, w, h, fc, ec):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.18", fc=fc, ec=ec, lw=1.3))


box(0.05, 2.7, 4.0, 1.6, bs.FILL_GRAY, bs.MUTED)
ax.text(2.05, 3.85, "測定の前", ha="center", fontsize=9, color=bs.INK2)
ax.text(2.05, 3.2, "$(\\alpha|0\\rangle+\\beta|1\\rangle)\\,|M_{\\mathrm{r}}\\rangle|O_{\\mathrm{r}}\\rangle|E_{\\mathrm{r}}\\rangle$",
        ha="center", fontsize=8.0, color=bs.INK)
ax.annotate("", xy=(5.05, 3.5), xytext=(4.15, 3.5), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.5))
ax.text(4.6, 3.85, "要請4", ha="center", fontsize=8.5, color=bs.INK2)
# 全体の状態ベクトル（大きな枠）
ax.add_patch(FancyBboxPatch((5.1, 0.9), 7.9, 5.2, boxstyle="round,pad=0.02,rounding_size=0.25", fc="white",
                            ec=bs.MUTED, lw=1.2, ls="--"))
ax.text(9.05, 6.45, "一つの状態ベクトル（基本法則に現れるのはこれだけ）", ha="center", fontsize=8.5, color=bs.INK2)
box(5.5, 4.0, 7.1, 1.55, bs.FILL_BLUE, bs.C["blue"])
ax.text(9.05, 5.05, "$\\alpha\\,|0\\rangle|M_0\\rangle|O_0\\rangle|E_0\\rangle$", ha="center", fontsize=10, color=bs.INK)
ax.text(9.05, 4.35, "分岐 0：観測者の記録は「0」　重み $|\\alpha|^2$", ha="center", fontsize=8.5, color=bs.INK)
ax.text(6.4, 3.5, "+", ha="center", va="center", fontsize=14, color=bs.INK)
box(5.5, 1.45, 7.1, 1.55, bs.FILL_ORANGE, bs.C["orange"])
ax.text(9.05, 2.5, "$\\beta\\,|1\\rangle|M_1\\rangle|O_1\\rangle|E_1\\rangle$", ha="center", fontsize=10, color=bs.INK)
ax.text(9.05, 1.8, "分岐 1：観測者の記録は「1」　重み $|\\beta|^2$", ha="center", fontsize=8.5, color=bs.INK)
ax.text(7.0, 3.5, "$\\langle E_1|E_0\\rangle\\approx0$：二つの項は実用上干渉しない", ha="left", va="center", fontsize=8,
        color=bs.INK2)
ax.text(6.6, 0.45, "「分岐」「世界」は、デコヒーレンスで互いに干渉しなくなった成分につけた名前（近似的な概念）",
        ha="center", fontsize=8, color=bs.INK2)
bs.save(fig, "fig-15-branching")
