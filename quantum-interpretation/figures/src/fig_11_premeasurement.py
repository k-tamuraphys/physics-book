"""図11.2: 前測定の回路図（CNOT）と状態の変化。"""
import bookstyle as bs
from matplotlib.patches import Circle, FancyBboxPatch

fig, ax = bs.diagram(width=6.6, height=2.9, xlim=(0, 14.2), ylim=(0, 6.2))
yS, yM = 4.3, 2.0
# 線
ax.plot([1.6, 5.9], [yS, yS], color=bs.INK, lw=1.6)
ax.plot([1.6, 5.9], [yM, yM], color=bs.INK, lw=1.6)
ax.text(1.4, yS, "系 S  $\\alpha|0\\rangle+\\beta|1\\rangle$", ha="right", va="center", fontsize=9.5, color=bs.INK)
ax.text(1.4, yM, "装置 M  $|M_{\\mathrm{r}}\\rangle=|0\\rangle$", ha="right", va="center", fontsize=9.5, color=bs.INK)
xc = 3.9
ax.add_patch(Circle((xc, yS), 0.16, color=bs.INK))
ax.plot([xc, xc], [yS, yM - 0.38], color=bs.INK, lw=1.6)
ax.add_patch(Circle((xc, yM), 0.38, fc="white", ec=bs.INK, lw=1.6))
ax.plot([xc - 0.38, xc + 0.38], [yM, yM], color=bs.INK, lw=1.6)
ax.text(xc, 5.3, "測定相互作用 $\\hat U$（CNOT）", ha="center", fontsize=9.5, color=bs.INK2)
ax.text(xc, 0.55, "S が $|1\\rangle$ のときだけ\nM を反転する", ha="center", fontsize=8.5, color=bs.INK2)
# 右側：対応表
ax.add_patch(FancyBboxPatch((6.4, 0.45), 7.7, 5.2, boxstyle="round,pad=0.02,rounding_size=0.15",
                            fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.0))
lines = [
    ("$|0\\rangle|M_{\\mathrm{r}}\\rangle\\ \\to\\ |0\\rangle|M_0\\rangle$", "（$|M_0\\rangle=|0\\rangle$）"),
    ("$|1\\rangle|M_{\\mathrm{r}}\\rangle\\ \\to\\ |1\\rangle|M_1\\rangle$", "（$|M_1\\rangle=|1\\rangle$）"),
]
ax.text(10.25, 5.15, "固有状態を入れると（設計の条件）", ha="center", fontsize=9, color=bs.INK2)
for i, (l, r) in enumerate(lines):
    ax.text(6.8, 4.4 - 0.75 * i, l, fontsize=10, color=bs.INK, va="center")
    ax.text(11.6, 4.4 - 0.75 * i, r, fontsize=8.5, color=bs.INK2, va="center")
ax.plot([6.8, 13.7], [2.75, 2.75], color=bs.MUTED, lw=0.8)
ax.text(10.25, 2.3, "重ね合わせを入れると（線形性から決まる）", ha="center", fontsize=9, color=bs.INK2)
ax.text(10.25, 1.55, "$(\\alpha|0\\rangle+\\beta|1\\rangle)|M_{\\mathrm{r}}\\rangle\\ \\to\\ \\alpha|0\\rangle|M_0\\rangle+\\beta|1\\rangle|M_1\\rangle$",
        ha="center", fontsize=9.5, color=bs.INK, va="center")
ax.text(10.25, 0.85, "（エンタングルした状態）", ha="center", fontsize=9, color=bs.INK2)
bs.save(fig, "fig-11-premeasurement")
