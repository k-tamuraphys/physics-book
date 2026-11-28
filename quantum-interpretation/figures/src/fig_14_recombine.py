"""図14.x: SG の再合流実験（第2章の実験 4）での二つの記述を、時間の流れに沿って描く。

横軸は時間（装置を通る順）である。各記述について、スピンと原子の位置の 2 本の帯を描き、
青（内側：状態ベクトルで記述する）か灰色（外側：確定した記録として扱う）かで塗り分ける。
赤い破線は、原子の位置を確定した記録として扱い始める時点（その時点で切断を置く）を示す。
"""
import bookstyle as bs
from matplotlib.patches import Rectangle

fig, ax = bs.diagram(width=7.0, height=4.4, xlim=(0, 16.6), ylim=(-0.6, 9.6))

# 時間軸上の出来事（x 座標）
T_SPLIT = 4.7   # SGx で分かれる
T_MERGE = 8.1   # 再合流が済む
T_LAST = 10.9   # 最後の SGz
X0, X1 = 1.9, 12.6
events = [(X0, "SG$z$ の +\n（スピン $|0\\rangle$）"), (T_SPLIT, "SG$x$ で\n2 経路に分かれる"),
          (T_MERGE, "曲げ戻して\n再合流（干渉）"), (T_LAST, "最後の\nSG$z$")]

BH = 0.62  # 帯の高さ


def band(y, x_from, x_to, inside):
    fc = bs.FILL_BLUE if inside else bs.FILL_GRAY
    ec = bs.C["blue"] if inside else bs.MUTED
    ax.add_patch(Rectangle((x_from, y), x_to - x_from, BH, fc=fc, ec=ec, lw=1.0))


def panel(y0, title, read_at, result, note):
    ax.text(0.0, y0 + 2.45, title, fontsize=9.3, color=bs.INK, va="bottom")
    ys, yp = y0 + 1.35, y0 + 0.45
    ax.text(X0 - 0.15, ys + BH / 2, "スピン", fontsize=8.4, color=bs.INK, ha="right", va="center")
    ax.text(X0 - 0.15, yp + BH / 2, "原子の位置", fontsize=8.4, color=bs.INK, ha="right", va="center")
    band(ys, X0, X1, True)
    band(yp, X0, read_at, True)
    band(yp, read_at, X1, False)
    ax.plot([read_at, read_at], [yp - 0.3, ys + BH + 0.25], color=bs.C["red"], lw=2.0, ls=(0, (4, 2)))
    ax.text(read_at + 0.12, yp - 0.32, note, fontsize=7.8, color=bs.INK, va="top", ha="left")
    ax.text(X1 + 0.35, y0 + 1.2, result, fontsize=10, color=bs.INK, va="center")


# 出来事の目盛り（上端）
for x, lab in events:
    ax.plot([x, x], [-0.2, 8.6], color=bs.GRID, lw=1.0, zorder=0)
    ax.text(x, 8.7, lab, fontsize=7.9, color=bs.INK2, ha="center", va="bottom", linespacing=1.05)
ax.annotate("", xy=(X1 + 0.1, -0.45), xytext=(X0, -0.45),
            arrowprops=dict(arrowstyle="->", color=bs.INK2, lw=1.0))
ax.text((X0 + X1) / 2, -0.55, "時間（装置を通る順）", fontsize=8.0, color=bs.INK2, ha="center", va="top")

panel(5.0, "正しい記述：干渉が済むまで、原子の位置を内側に入れておく",
      T_LAST + 0.7, "Pr(+1) = 1", "干渉の後に読む（よい）")
panel(0.6, "誤った記述：分かれた直後の時点で、原子の位置を確定した記録として扱う",
      T_SPLIT + 0.35, "Pr(+1) = 1/2", "干渉の前に読む（誤り）")

# 凡例
ax.add_patch(Rectangle((13.0, 8.0), 0.5, 0.35, fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.0))
ax.text(13.65, 8.17, "内側（状態ベクトル）", fontsize=7.6, color=bs.INK, va="center")
ax.add_patch(Rectangle((13.0, 7.45), 0.5, 0.35, fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.0))
ax.text(13.65, 7.62, "外側（確定した記録）", fontsize=7.6, color=bs.INK, va="center")
bs.save(fig, "fig-14-recombine")
