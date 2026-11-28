"""図12.1: 観測問題の三つ組 M1〜M3 と、どれを捨てるかによる三つの出口。"""
import numpy as np
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, Polygon

fig, ax = bs.diagram(width=6.4, height=4.6, xlim=(0, 12.8), ylim=(0, 9.2))
P = {"M1": (6.4, 8.0), "M2": (2.4, 2.4), "M3": (10.4, 2.4)}
ax.add_patch(Polygon([P["M1"], P["M2"], P["M3"]], closed=True, fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.2))
txt = {"M1": "M1　状態ベクトルによる\n記述は完全である",
       "M2": "M2　状態ベクトルは常に\n要請4（線形）に従う",
       "M3": "M3　測定は確定した\n結果を一つもたらす"}
for k, (x, y) in P.items():
    ax.add_patch(FancyBboxPatch((x - 2.1, y - 0.65), 4.2, 1.3, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc="white", ec=bs.C["blue"], lw=1.4))
    ax.text(x, y, txt[k], ha="center", va="center", fontsize=9, color=bs.INK)
ax.text(6.4, 4.4, "三つは同時には\n成り立たない", ha="center", va="center", fontsize=10.5, color=bs.INK)
# 各辺は「両端の二つを保つ」ことを表す。その辺の外側に、捨てる残りの一つを書く
ax.text(6.4, 0.75, "M2・M3 を保ち M1 を捨てる／問い直す：状態ベクトル以外の変数を加える（ボーム力学）、\nあるいは状態ベクトルを物理的状況の記述とみなさない（ボーアの立場、QBism など）",
        fontsize=8.3, color=bs.INK2, ha="center", va="center")
ax.text(9.0, 5.9, "M1・M3 を保ち M2 を捨てる\n収縮は実在の物理過程\n（客観的収縮理論）", fontsize=8.3, color=bs.INK2, ha="left", va="center")
ax.text(3.8, 5.9, "M1・M2 を保ち M3 を捨てる\nすべての結果が実現する\n（多世界解釈）", fontsize=8.3, color=bs.INK2, ha="right", va="center")
bs.save(fig, "fig-12-trilemma")
