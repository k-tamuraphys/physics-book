"""図6.x: 全体と部分の関係。古典では全体の純粋状態から各部分の純粋状態が決まる（C4）。
量子では全体が純粋状態 |Φ+> でも、部分は完全混合状態 I/2 になる。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig, ax = bs.diagram(6.4, 3.6, xlim=(0, 12.8), ylim=(0, 7.2))


def box(x, y, w, h, text, fc, fs=10):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.2",
                                fc=fc, ec=bs.MUTED, lw=1))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=bs.INK, fontsize=fs, linespacing=1.5)


def arrow(x0, y0, x1, y1, lab=None):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
    if lab:
        ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.22, lab, ha="center", color=bs.INK2, fontsize=8)


ax.text(0.1, 6.85, "古典", color=bs.INK, fontsize=11)
box(0.2, 4.4, 3.8, 1.9, "全体の純粋状態\n$(q_1,p_1,q_2,p_2)$\n（相空間の 1 点）", bs.FILL_GRAY)
box(6.0, 5.5, 3.0, 1.1, "部分 1：$(q_1,p_1)$\n純粋状態", bs.FILL_GRAY, 9)
box(6.0, 4.0, 3.0, 1.1, "部分 2：$(q_2,p_2)$\n純粋状態", bs.FILL_GRAY, 9)
arrow(4.1, 5.6, 5.9, 6.0)
arrow(4.1, 5.0, 5.9, 4.6)
ax.text(9.3, 5.3, "部分を完全に\n知っている（C4）", color=bs.INK2, fontsize=9, va="center")

ax.text(0.1, 3.3, "量子", color=bs.INK, fontsize=11)
box(0.2, 0.6, 3.8, 2.1, "全体の純粋状態\n$|\\Phi^+\\rangle$\n$\\mathrm{Tr}\\,\\hat\\rho^2=1$", bs.FILL_BLUE)
box(6.0, 1.95, 3.0, 1.1, "$\\hat\\rho_{\\mathrm{A}}=\\hat I/2$\n$\\mathrm{Tr}\\,\\hat\\rho_{\\mathrm{A}}^2=1/2$", bs.FILL_ORANGE, 9)
box(6.0, 0.35, 3.0, 1.1, "$\\hat\\rho_{\\mathrm{B}}=\\hat I/2$\n$\\mathrm{Tr}\\,\\hat\\rho_{\\mathrm{B}}^2=1/2$", bs.FILL_ORANGE, 9)
arrow(4.1, 2.1, 5.9, 2.5, "$\\mathrm{Tr}_{\\mathrm{B}}$")
arrow(4.1, 1.2, 5.9, 0.9, "$\\mathrm{Tr}_{\\mathrm{A}}$")
ax.text(9.3, 1.75, "部分は完全混合状態。\n部分の組からは全体を\n復元できない\n（相関は全体にだけある）", color=bs.INK2, fontsize=9, va="center")
bs.save(fig, "fig-06-reduced")
