"""図16.1: 「状態は誰か（何か）に相対的である」の模式図。左：QBism、右：関係的量子力学。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, Ellipse

fig = bs.plt.figure(figsize=(7.0, 3.5))


def box(ax, x, y, w, h, fc, ec, text, fs=9.5, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=1.2, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=bs.INK)


# 左：QBism
ax = fig.add_axes([0.0, 0.0, 0.49, 1.0])
ax.set_xlim(0, 7)
ax.set_ylim(0, 5)
ax.axis("off")
ax.text(3.5, 4.75, "QBism：状態は各行為者の信念", ha="center", fontsize=10.5, color=bs.INK)
ax.add_patch(FancyBboxPatch((0.3, 0.5), 3.6, 2.6, boxstyle="round,pad=0.02,rounding_size=0.2", fc="white", ec=bs.MUTED, lw=1.2, ls="--"))
ax.text(0.45, 2.85, "実験室", fontsize=8.5, color=bs.INK2)
box(ax, 0.6, 0.9, 1.2, 1.0, bs.FILL_BLUE, bs.C["blue"], "系 S")
box(ax, 2.4, 0.9, 1.2, 1.0, bs.FILL_ORANGE, bs.C["orange"], "友人 F")
box(ax, 4.9, 0.9, 1.8, 1.0, bs.FILL_GRAY, bs.MUTED, "ウィグナー\nW")
# 吹き出し
ax.add_patch(Ellipse((2.0, 3.85), 3.2, 0.95, fc="white", ec=bs.C["orange"], lw=1.2))
ax.text(2.0, 3.85, "F の信念：S は $|0\\rangle$\n（自分の経験 0 による）", ha="center", va="center", fontsize=8.3, color=bs.INK)
ax.plot([2.9, 3.0], [3.38, 1.95], color=bs.C["orange"], lw=1.0)
ax.add_patch(Ellipse((5.6, 3.55), 2.6, 1.15, fc="white", ec=bs.MUTED, lw=1.2))
ax.text(5.6, 3.55, "W の信念：\n実験室は $|\\Psi\\rangle$", ha="center", va="center", fontsize=8.3, color=bs.INK)
ax.plot([5.7, 5.8], [2.97, 1.95], color=bs.MUTED, lw=1.0)
ax.text(3.5, 0.12, "二つの割り当ては、それぞれの行為者の信念として両立する", ha="center", fontsize=8, color=bs.INK2)

# 右：関係的量子力学
ax = fig.add_axes([0.51, 0.0, 0.49, 1.0])
ax.set_xlim(0, 7)
ax.set_ylim(0, 5)
ax.axis("off")
ax.text(3.5, 4.75, "関係的量子力学：値は系の対に相対的", ha="center", fontsize=10.5, color=bs.INK)
box(ax, 0.4, 1.6, 1.3, 1.0, bs.FILL_BLUE, bs.C["blue"], "系 S")
box(ax, 2.9, 1.6, 1.3, 1.0, bs.FILL_ORANGE, bs.C["orange"], "系 F")
box(ax, 5.4, 1.6, 1.4, 1.0, bs.FILL_GRAY, bs.MUTED, "系 W")
ax.annotate("", xy=(2.85, 2.1), xytext=(1.75, 2.1), arrowprops=dict(arrowstyle="<|-|>", color=bs.C["orange"], lw=1.4))
ax.text(2.3, 3.3, "F に対して：\nS の値は 0（事実）", ha="center", va="center", fontsize=8.3, color=bs.INK)
ax.add_patch(FancyBboxPatch((0.25, 1.35), 4.1, 1.5, boxstyle="round,pad=0.02,rounding_size=0.2", fc="none", ec=bs.MUTED, lw=1.0, ls=":"))
ax.annotate("", xy=(4.4, 2.1), xytext=(5.35, 2.1), arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=1.2, ls="--"))
ax.text(4.6, 0.75, "W に対して（まだ相互作用していない）：\nS+F の状態は $|\\Psi\\rangle$、値は定まっていない", ha="center", va="center", fontsize=8.3, color=bs.INK)
ax.text(3.5, 0.12, "どの系も「観測者」になれる。事実は相互作用した系の対ごとにある", ha="center", fontsize=8, color=bs.INK2)
bs.save(fig, "fig-16-agent")
