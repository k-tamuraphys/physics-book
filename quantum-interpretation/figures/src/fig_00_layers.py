"""序章：量子力学の三つの層（形式・操作的な予言・解釈）の概念図。"""
import matplotlib.patches as mp

import bookstyle as bs

fig, ax = bs.diagram(width=6.4, height=4.0, xlim=(0, 13.2), ylim=(0, 8.0))

layers = [
    # (y, 名前, 説明, 例, 塗り)
    (5.5, "(3) 解釈", "形式は世界について何を述べているか",
     "例：測定前に値はあったか／状態ベクトルは実在か知識か", bs.FILL_ORANGE),
    (3.1, "(2) 操作的な予言", "どの準備・どの測定で、どの結果がどの確率で出るか",
     "例：この装置ではこの出口に 50% の原子が来る", bs.FILL_BLUE),
    (0.7, "(1) 形式", "状態・物理量・時間発展・測定を表す数学的な規則",
     "例：確率を計算する規則（第3〜6章で導入）", bs.FILL_BLUE),
]
for y, name, desc, ex, fill in layers:
    box = mp.FancyBboxPatch((0.3, y), 9.0, 1.9, boxstyle="round,pad=0.02,rounding_size=0.15",
                            fc=fill, ec=bs.MUTED, lw=0.8)
    ax.add_patch(box)
    ax.text(0.6, y + 1.42, name, fontsize=11.5, color=bs.INK, weight="bold", va="center")
    ax.text(0.6, y + 0.88, desc, fontsize=9.5, color=bs.INK, va="center")
    ax.text(0.6, y + 0.38, ex, fontsize=8.5, color=bs.INK2, va="center")

# 層の間の矢印（形式 → 予言：計算で導く／予言 → 実験と照合）
for y0, y1 in ((2.6, 3.1), (5.0, 5.5)):
    ax.annotate("", xy=(4.6, y1), xytext=(4.6, y0),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.4))
ax.text(4.85, 2.85, "計算すると予言が出る", fontsize=8, color=bs.INK2, va="center")
ax.text(4.85, 5.25, "形式と予言だけでは決まらない", fontsize=8, color=bs.INK2, va="center")

# 右側：合意／論争の括弧
def bracket(y0, y1, label, sub):
    x = 9.6
    ax.plot([x, x + 0.25, x + 0.25, x], [y0, y0, y1, y1], color=bs.INK2, lw=1.2)
    ym = (y0 + y1) / 2
    ax.plot([x + 0.25, x + 0.5], [ym, ym], color=bs.INK2, lw=1.2)
    ax.text(x + 0.7, ym + 0.25, label, fontsize=11, color=bs.INK, weight="bold", va="center")
    ax.text(x + 0.7, ym - 0.3, sub, fontsize=8.5, color=bs.INK2, va="center")


bracket(0.7, 5.0, "合意がある", "計算法と予言に異論はない")
bracket(5.5, 7.4, "論争がある", "合意のある部分も含む")
# (2) は実験と照合できる
ax.text(9.1, 3.1 + 1.42, "実験と照合できる", fontsize=8, color=bs.INK2, va="center", ha="right")

bs.save(fig, "fig-00-layers")
