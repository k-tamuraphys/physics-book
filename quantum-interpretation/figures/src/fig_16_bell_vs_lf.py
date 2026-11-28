"""図16.5: ベルの定理と局所的友好性の定理の仮定の比較。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig, ax = bs.diagram(7.4, 5.0, xlim=(0, 15.6), ylim=(0, 10.6))


def box(x, y, w, h, fc, ec, text, fs=8.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=bs.INK)


ax.text(3.45, 10.1, "ベルの定理（第7章）", ha="center", fontsize=10.5, color=bs.INK)
ax.text(12.15, 10.1, "局所的友好性の定理（本章）", ha="center", fontsize=10.5, color=bs.INK)
rows = [7.9, 6.1, 4.5, 2.9]
L = ["隠れた変数 $\\lambda$ による記述\n（各回の結果の確率を $\\lambda$ が決める）",
     "(L) 因子分解：$\\lambda$ のもとで同時確率が積に分かれ、\n各自の確率は自分の設定だけによる",
     "(I) $\\lambda$ の分布は設定によらない",
     "暗黙の仮定：各測定は\n一つの確定した結果を持つ"]
R = ["$\\lambda$ は立てない\n（実際に行われた測定の結果だけを使う）",
     "(L) 友人の結果 $c,d$ を与えたとき、\n手元の結果は遠方の設定によらない\n（積に分かれることは要求しない）",
     "(I) 友人の結果 $c,d$ の分布は設定によらない",
     "(A) として明示：後で記憶が消される\n友人の結果も誰にとっても一つの値"]
for t, y in zip(L, rows):
    box(0.1, y, 6.7, 1.35, bs.FILL_GRAY, bs.INK2, t)
for t, y in zip(R, rows):
    box(8.8, y, 6.7, 1.35, bs.FILL_BLUE, bs.C["blue"], t)
# 左の四つ全体を囲む括弧と、全体から全体への矢印
ax.plot([6.95, 7.15, 7.15, 6.95], [9.25, 9.25, 2.9, 2.9], color=bs.C["orange"], lw=1.6)
ax.plot([8.65, 8.45, 8.45, 8.65], [9.25, 9.25, 2.9, 2.9], color=bs.C["orange"], lw=1.6)
ax.annotate("", xy=(8.4, 6.08), xytext=(7.2, 6.08), arrowprops=dict(arrowstyle="-|>", color=bs.C["orange"], lw=2.0))
ax.text(7.8, 6.5, "全体から\n全体が\n導ける", ha="center", va="bottom", fontsize=7.6, color=bs.INK2)
box(0.1, 0.9, 6.7, 1.0, "white", bs.INK2, "結論：$|S|\\leq 2$（CHSH 不等式）", fs=9)
box(8.8, 0.9, 6.7, 1.0, "white", bs.C["blue"], "結論：局所的友好性の不等式\n（各側 2 設定では $|S|\\leq 2$ と同じ形）", fs=8.8)
for x in (3.45, 12.15):
    ax.annotate("", xy=(x, 1.95), xytext=(x, 2.85), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.4))
ax.text(7.8, 0.25, "左の仮定の全体からは右の仮定の全体が導けるが、逆は導けない（右のほうが弱い仮定）", ha="center", fontsize=8.3, color=bs.INK2)
bs.save(fig, "fig-16-bell-vs-lf")
