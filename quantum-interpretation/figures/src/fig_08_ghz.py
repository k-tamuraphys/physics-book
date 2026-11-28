"""図8.x: GHZ の議論の測定配置。3 人がそれぞれ x か y を測る。4 通りの組合せでの結果の積の予言。"""
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(6.4, 3.6, xlim=(0, 13.0), ylim=(0, 7.2))
# 源と 3 人
ax.add_patch(mp.FancyBboxPatch((0.2, 4.7), 3.0, 1.3, boxstyle="round,pad=0.05,rounding_size=0.15", fc=bs.FILL_GRAY, ec=bs.INK2))
ax.text(1.7, 5.55, "源", ha="center", va="center", color=bs.INK, fontsize=10)
ax.text(1.7, 5.05, r"$(|000\rangle+|111\rangle)/\sqrt{2}$", ha="center", va="center", color=bs.INK, fontsize=8.5)
for k, (name, y) in enumerate((("1", 6.4), ("2", 5.35), ("3", 4.3))):
    ax.annotate("", xy=(4.6, y), xytext=(3.3, 5.35), arrowprops=dict(arrowstyle="-|>", color=bs.C["blue"], lw=1.6))
    ax.add_patch(mp.FancyBboxPatch((4.7, y - 0.35), 3.1, 0.7, boxstyle="round,pad=0.02,rounding_size=0.1", fc=bs.FILL_BLUE, ec=bs.INK2))
    ax.text(6.25, y, f"量子ビット {name}：$x$ か $y$", ha="center", va="center", color=bs.INK, fontsize=8.5)
# 予言の表
rows = [("測る組合せ", "積の予言"), (r"$x\ y\ y$", "必ず $-1$"), (r"$y\ x\ y$", "必ず $-1$"),
        (r"$y\ y\ x$", "必ず $-1$"), (r"$x\ x\ x$", "必ず $+1$")]
for i, (a, b) in enumerate(rows):
    y = 6.5 - i * 0.62
    ax.text(9.0, y, a, ha="center", va="center", color=bs.INK, fontsize=9.5 if i else 9)
    ax.text(11.4, y, b, ha="center", va="center", color=bs.INK, fontsize=9.5 if i else 9,
            fontweight="bold" if i == 4 else "normal")
ax.plot([8.1, 12.8], [6.2, 6.2], color=bs.GRID, lw=1)
# 局所的な値の議論
ax.text(6.4, 2.55, r"値を前もって割り当てると：$(x_1y_2y_3)(y_1x_2y_3)(y_1y_2x_3)=x_1x_2x_3\,(y_1y_2y_3)^2=x_1x_2x_3$",
        ha="center", va="center", color=bs.INK, fontsize=9)
ax.text(6.4, 1.7, r"上の 3 行から $x_1x_2x_3=(-1)^3=-1$。ところが 4 行目は $x_1x_2x_3=+1$ を要求する。",
        ha="center", va="center", color=bs.INK, fontsize=9)
ax.text(6.4, 0.85, "1 回の測定の予言どうしが矛盾する（不等式も統計も要らない）", ha="center", va="center",
        color=bs.INK2, fontsize=8.5)
bs.save(fig, "fig-08-ghz")
