"""図10.x: 量子力学の性質の三層の整理（概念図）。各層について、その性質を持つ理論・持たない理論の例を添える。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig, ax = bs.diagram(7.0, 4.6, xlim=(0, 14), ylim=(0, 9.3))
H = 2.75
layers = [
    (0.3, bs.FILL_GRAY, bs.MUTED, "第1層：非古典的な理論に広く共通",
     "分解の非一意性・両立しない測定・測定による擾乱・複製不可能性\n"
     "（干渉計の基本的な事実も、経路ごとに位相を持たせた同じ型の模型で再現できる）\n"
     "→ 知識に制限のある古典的な模型（スペッケンズのトイモデル）でも再現できる"),
    (0.3 + H + 0.25, bs.FILL_ORANGE, bs.C["orange"], "第2層：局所的で非文脈的な古典的変数による説明を許さない",
     "ベル非局所性・文脈依存性（とそれに結びついた干渉の定量的な性質）\n"
     "→ トイモデル型の模型では再現できない\n"
     "→ ただし量子力学に固有ではない（ボックスワールドは CHSH 量 4 に達する）"),
    (0.3 + 2 * (H + 0.25), bs.FILL_BLUE, bs.C["blue"], "第3層：量子力学を他の非古典的な理論から区別する（の組み合わせ）",
     "局所トモグラフィー（成り立たない例：実数の量子論）・純粋化（例：古典論）\n"
     "純粋状態をつなぐ連続的な可逆変換（例：古典論、ボックスワールド）\n"
     "相関の上限がちょうど 2√2（例：古典論は 2、ボックスワールドは 4）"),
]
for y, fc, ec, title, body in layers:
    ax.add_patch(FancyBboxPatch((0.4, y), 13.2, H, boxstyle="round,pad=0.05", fc=fc, ec=ec, lw=1.5))
    ax.text(0.8, y + H - 0.45, title, fontsize=10, color=bs.INK, va="center", fontweight="bold")
    ax.text(0.8, y + 1.0, body, fontsize=8.4, color=bs.INK, va="center", linespacing=1.55)
ax.annotate("", xy=(13.3, 8.7), xytext=(13.3, 0.6), arrowprops=dict(arrowstyle="->", color=bs.INK2, lw=1.2))
ax.text(13.05, 4.65, "量子力学に\n固有の度合い", fontsize=8, color=bs.INK2, ha="right", va="center")
bs.save(fig, "fig-10-three-layers")
