"""図12.2: シュレーディンガーの猫。連鎖を巨視的な対象まで延ばしたもの。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = bs.diagram(width=6.8, height=3.0, xlim=(0, 15.2), ylim=(0, 6.0))
ax.add_patch(FancyBboxPatch((0.3, 2.3), 12.2, 3.2, boxstyle="round,pad=0.02,rounding_size=0.2",
                            fc="white", ec=bs.MUTED, lw=1.4, ls="--"))
ax.text(0.55, 5.15, "閉じた箱（外からは中が見えない）", fontsize=9, color=bs.INK2, va="center")
items = ["放射性原子\n（S）", "ガイガー\n計数管", "槌と\n毒の瓶", "猫"]
xs = [0.8, 3.9, 7.0, 10.1]
for i, (x, t) in enumerate(zip(xs, items)):
    fc, ec = bs.FILL_BLUE, bs.C["blue"]
    ax.add_patch(FancyBboxPatch((x, 2.8), 2.0, 1.7, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.2))
    ax.text(x + 1.0, 3.65, t, ha="center", va="center", fontsize=9.5, color=bs.INK)
    if i < 3:
        ax.add_patch(FancyArrowPatch((x + 2.05, 3.65), (xs[i + 1] - 0.05, 3.65), arrowstyle="-|>",
                                     mutation_scale=11, lw=1.3, color=bs.INK2))
ax.text(6.4, 1.6, "1 時間後、要請4 だけで計算した箱全体の状態：", fontsize=9.5, color=bs.INK, ha="center")
ax.text(6.4, 0.75, "$\\frac{1}{\\sqrt{2}}$ ( |未崩壊〉|未作動〉|生〉 ＋ |崩壊〉|作動〉|死〉 )",
        fontsize=11, color=bs.INK, ha="center", va="center")
ax.add_patch(FancyBboxPatch((13.2, 2.8), 1.8, 1.7, boxstyle="round,pad=0.02,rounding_size=0.12", fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.2))
ax.text(14.1, 3.65, "箱を\n開ける人", ha="center", va="center", fontsize=9.5, color=bs.INK)
ax.plot([12.85, 12.85], [2.4, 5.3], color=bs.C["red"], lw=2.0, ls=(0, (4, 2)))
ax.text(12.85, 2.25, "切断", ha="center", va="top", fontsize=8.5, color=bs.INK)
bs.save(fig, "fig-12-cat-chain")
