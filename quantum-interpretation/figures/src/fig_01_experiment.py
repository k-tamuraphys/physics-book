"""第1章：実験の基本構造（準備 → 時間発展 → 測定 → 測定結果）の模式図。"""
import matplotlib.patches as mp

import bookstyle as bs

fig, ax = bs.diagram(width=6.4, height=2.6, xlim=(0, 16), ylim=(0, 6.5))


def box(x, y, w, h, title, sub, fill):
    ax.add_patch(mp.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.2",
                                   fc=fill, ec=bs.MUTED, lw=0.8))
    ax.text(x + w / 2, y + h - 0.55, title, ha="center", va="center", fontsize=10.5, color=bs.INK,
            weight="bold")
    ax.text(x + w / 2, y + h / 2 - 0.45, sub, ha="center", va="center", fontsize=8, color=bs.INK2,
            linespacing=1.35)


def arrow(x0, x1, y, label=None):
    ax.annotate("", xy=(x1, y), xytext=(x0, y),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.4))
    if label:
        ax.text((x0 + x1) / 2, y + 0.4, label, ha="center", va="bottom", fontsize=8, color=bs.INK2)


box(0.2, 1.6, 3.6, 3.4, "準備", "装置のつまみを\n決めて系を用意する\n例：球を斜面の\n高さ h に置く", bs.FILL_BLUE)
box(5.0, 1.6, 2.9, 3.4, "時間発展", "放っておく\n（または外から\n力を加える）", bs.FILL_GRAY)
box(9.1, 1.6, 3.4, 3.4, "測定", "装置を選んで\n系に作用させる\n例：斜面の下で\n速さを測る", bs.FILL_ORANGE)
# 測定結果（装置の表示）
ax.add_patch(mp.FancyBboxPatch((13.6, 2.5), 2.2, 1.6, boxstyle="round,pad=0.02,rounding_size=0.2",
                               fc=bs.SURFACE, ec=bs.INK2, lw=1.0))
ax.text(14.7, 3.55, "測定結果", ha="center", va="center", fontsize=9.5, color=bs.INK, weight="bold")
ax.text(14.7, 2.95, "「1.18 m/s」", ha="center", va="center", fontsize=8.5, color=bs.INK2)

arrow(3.85, 4.95, 3.3)
arrow(7.95, 9.05, 3.3)
arrow(12.55, 13.55, 3.3)

ax.text(8.0, 0.75, "同じ準備を何度も繰り返し、測定結果の頻度（確率）を調べる", ha="center",
        va="center", fontsize=8.5, color=bs.INK2)
ax.annotate("", xy=(0.6, 1.45), xytext=(15.4, 1.45),
            arrowprops=dict(arrowstyle="-|>", color=bs.MUTED, lw=1.0, connectionstyle="arc3,rad=-0.0",
                            linestyle="--"))
ax.text(8.0, 5.7, "「状態」＝ 準備の手続きを要約し、あらゆる測定の各結果の確率を定めるもの",
        ha="center", va="center", fontsize=9, color=bs.INK)
bs.save(fig, "fig-01-experiment")
