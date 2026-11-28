"""図16.3: 局所的友好性の定理の実験配置。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, Circle

fig, ax = bs.diagram(7.0, 3.9, xlim=(0, 14), ylim=(0, 7.8))


def box(x, y, w, h, fc, ec, text, fs=9, ls="-", lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=lw, ls=ls))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=bs.INK)


# 源
ax.add_patch(Circle((7.0, 4.6), 0.55, fc=bs.FILL_GRAY, ec=bs.INK2, lw=1.2))
ax.text(7.0, 4.6, "源", ha="center", va="center", fontsize=9, color=bs.INK)
ax.text(7.0, 3.65, "一重項 $|\\Psi^-\\rangle$", ha="center", fontsize=8.5, color=bs.INK2)
ax.annotate("", xy=(4.75, 4.6), xytext=(6.4, 4.6), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.3))
ax.annotate("", xy=(9.25, 4.6), xytext=(7.6, 4.6), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.3))
ax.text(5.6, 4.85, "A", fontsize=9, color=bs.INK2, ha="center")
ax.text(8.4, 4.85, "B", fontsize=9, color=bs.INK2, ha="center")
# 実験室
box(1.4, 3.4, 3.3, 2.4, "white", bs.MUTED, None, ls="--")
ax.text(1.55, 5.45, "チャーリーの実験室", fontsize=8.3, color=bs.INK2)
box(1.8, 3.8, 2.5, 1.3, bs.FILL_ORANGE, bs.C["orange"], "チャーリー C\n$\\mathbf{a}_0$ を測る→ $c$", fs=8.3)
box(9.3, 3.4, 3.3, 2.4, "white", bs.MUTED, None, ls="--")
ax.text(9.45, 5.45, "デビーの実験室", fontsize=8.3, color=bs.INK2)
box(9.7, 3.8, 2.5, 1.3, bs.FILL_ORANGE, bs.C["orange"], "デビー D\n$\\mathbf{b}_0$ を測る→ $d$", fs=8.3)
# アリスとボブ
box(0.3, 0.3, 5.6, 2.4, bs.FILL_BLUE, bs.C["blue"], None)
ax.text(3.1, 2.3, "アリス（外）：設定 $x$ を選ぶ", ha="center", fontsize=9, color=bs.INK)
ax.text(0.6, 1.55, "$x=0$：チャーリーに尋ねる（$a=c$）", fontsize=8.4, color=bs.INK)
ax.text(0.6, 0.75, "$x=1$：$\\hat{U}_{\\mathrm{C}}^\\dagger$ で元に戻し、$\\mathbf{a}_1$ を測る", fontsize=8.4, color=bs.INK)
box(8.1, 0.3, 5.6, 2.4, bs.FILL_BLUE, bs.C["blue"], None)
ax.text(10.9, 2.3, "ボブ（外）：設定 $y$ を選ぶ", ha="center", fontsize=9, color=bs.INK)
ax.text(8.4, 1.55, "$y=0$：デビーに尋ねる（$b=d$）", fontsize=8.4, color=bs.INK)
ax.text(8.4, 0.75, "$y=1$：$\\hat{U}_{\\mathrm{D}}^\\dagger$ で元に戻し、$\\mathbf{b}_1$ を測る", fontsize=8.4, color=bs.INK)
ax.annotate("", xy=(3.05, 3.38), xytext=(3.05, 2.72), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
ax.annotate("", xy=(10.95, 3.38), xytext=(10.95, 2.72), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
ax.text(7.0, 6.9, "二つの実験室は空間的に十分離れている（一方の設定の選択は他方に光速でも届かない）", ha="center", fontsize=8.3, color=bs.INK2)
bs.save(fig, "fig-16-lf-setup")
