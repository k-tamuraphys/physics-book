"""図10.x: 量子テレポーテーションの手順（回路図ふうの模式図）。
実線は量子ビット、二重線は古典的な通信（2 ビット）。時間は左から右。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig, ax = bs.diagram(7.0, 3.2, xlim=(0, 14), ylim=(0, 6.2))
y1, y2, y3 = 5.0, 3.6, 1.0
ax.text(0.1, y1, "1：$|\\chi\\rangle=\\alpha|0\\rangle+\\beta|1\\rangle$", va="center", fontsize=9, color=bs.INK)
ax.text(0.1, y2, "2", va="center", fontsize=9, color=bs.INK)
ax.text(0.1, y3, "3", va="center", fontsize=9, color=bs.INK)
ax.plot([3.4, 7.0], [y1, y1], color=bs.INK, lw=1.5)
ax.plot([0.6, 7.0], [y2, y2], color=bs.INK, lw=1.5)
ax.plot([0.6, 11.0], [y3, y3], color=bs.INK, lw=1.5)
ax.plot([11.0 + 1.6, 13.4], [y3, y3], color=bs.INK, lw=1.5)
# 共有されたベル状態
ax.plot([1.2, 1.2], [y3, y2], color=bs.C["aqua"], lw=3)
ax.text(1.4, 3.0, "共有した $|\\Phi^+\\rangle_{23}$", fontsize=9, color=bs.INK, va="center")
ax.add_patch(FancyBboxPatch((7.0, y2 - 0.5), 2.0, y1 - y2 + 1.0, boxstyle="round,pad=0.05", fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.5))
ax.text(8.0, (y1 + y2) / 2, "ベル基底\nでの測定", ha="center", va="center", fontsize=9, color=bs.INK)
for dy in (-0.07, 0.07):
    ax.plot([9.0, 11.8], [(y1 + y2) / 2 + dy] * 2, color=bs.INK2, lw=1)
    ax.plot([11.8 + dy, 11.8 + dy], [(y1 + y2) / 2, y3 + 0.55], color=bs.INK2, lw=1)
ax.text(10.4, (y1 + y2) / 2 + 0.35, "結果 2 ビット", ha="center", fontsize=9, color=bs.INK)
ax.add_patch(FancyBboxPatch((11.0, y3 - 0.5), 1.6, 1.0, boxstyle="round,pad=0.05", fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.5))
ax.text(11.8, y3, "補正", ha="center", va="center", fontsize=9, color=bs.INK)
ax.text(13.0, y3 - 0.6, "$|\\chi\\rangle$", fontsize=10, color=bs.INK)
ax.plot([0.4, 13.6], [2.3, 2.3], color=bs.MUTED, lw=0.8, ls=":")
ax.text(13.6, 5.9, "アリス", ha="right", fontsize=9, color=bs.INK2)
ax.text(13.6, 1.85, "ボブ", ha="right", fontsize=9, color=bs.INK2)
ax.text(4.0, 0.2, "時間 →", fontsize=8.5, color=bs.INK2)
bs.save(fig, "fig-10-teleportation")
