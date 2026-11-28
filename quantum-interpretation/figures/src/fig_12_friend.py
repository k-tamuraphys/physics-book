"""図12.3: ウィグナーの友人。実験室の内と外の二つの記述と、それらを区別する測定の予言。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig = bs.plt.figure(figsize=(6.6, 3.2))
ax = fig.add_axes([0.0, 0.0, 0.64, 1.0])
ax.set_xlim(0, 8.4)
ax.set_ylim(0, 6.0)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.3, 2.5), 4.4, 3.1, boxstyle="round,pad=0.02,rounding_size=0.2",
                            fc="white", ec=bs.MUTED, lw=1.4, ls="--"))
ax.text(0.5, 5.25, "実験室（閉じている）", fontsize=9, color=bs.INK2, va="center")
ax.add_patch(FancyBboxPatch((0.7, 3.0), 1.5, 1.4, boxstyle="round,pad=0.02,rounding_size=0.12", fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.2))
ax.text(1.45, 3.7, "系 S\n$|+\\rangle$", ha="center", va="center", fontsize=9.5, color=bs.INK)
ax.add_patch(FancyBboxPatch((2.8, 3.0), 1.5, 1.4, boxstyle="round,pad=0.02,rounding_size=0.12", fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.2))
ax.text(3.55, 3.7, "友人 F", ha="center", va="center", fontsize=9.5, color=bs.INK)
ax.annotate("", xy=(2.75, 3.7), xytext=(2.25, 3.7), arrowprops=dict(arrowstyle="<|-|>", color=bs.INK2, lw=1.3))
ax.add_patch(FancyBboxPatch((5.6, 3.0), 2.2, 1.4, boxstyle="round,pad=0.02,rounding_size=0.12", fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.2))
ax.text(6.7, 3.7, "ウィグナー W", ha="center", va="center", fontsize=9.5, color=bs.INK)
ax.annotate("", xy=(4.75, 3.7), xytext=(5.55, 3.7), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.3))
ax.text(6.7, 5.0, "実験室全体を\n量子系として測定", fontsize=8.5, color=bs.INK2, ha="center", va="center")
ax.text(0.4, 1.85, "F の記述（切断①）：", fontsize=9, color=bs.INK, va="center")
ax.text(3.0, 1.85, "$|0\\rangle|F_0\\rangle$ か $|1\\rangle|F_1\\rangle$（1/2 ずつ）", fontsize=9, color=bs.INK, va="center")
ax.text(0.4, 0.95, "W の記述（切断②）：", fontsize=9, color=bs.INK, va="center")
ax.text(3.0, 0.95, "$|\\Psi\\rangle=\\frac{1}{\\sqrt{2}}(|0\\rangle|F_0\\rangle+|1\\rangle|F_1\\rangle)$", fontsize=9, color=bs.INK, va="center")

for xc, lab in ((2.5, "切断①"), (5.15, "切断②")):
    ax.plot([xc, xc], [2.75, 4.65], color=bs.C["red"], lw=2.0, ls=(0, (4, 2)))
    ax.text(xc, 4.75, lab, ha="center", va="bottom", fontsize=8.5, color=bs.INK)

ax2 = fig.add_axes([0.72, 0.2, 0.26, 0.66])
vals = [1.0, 0.5]
ax2.bar([0, 1], vals, width=0.6, color=[bs.C["blue"], bs.C["orange"]], edgecolor="white", lw=2)
for x, v in zip([0, 1], vals):
    ax2.text(x, v + 0.02, f"{v:.1f}" if v < 1 else "1", ha="center", va="bottom", fontsize=10, color=bs.INK)
ax2.set_xticks([0, 1])
ax2.set_xticklabels(["W の\n記述", "F の記述\n（混合）"], fontsize=8.5)
ax2.set_ylim(0, 1.15)
ax2.set_yticks([0, 0.5, 1])
ax2.grid(axis="x", visible=False)
ax2.set_title("$\\hat\\Pi=|\\Psi\\rangle\\langle\\Psi|$ で\n「はい」が出る確率", fontsize=9)
bs.save(fig, "fig-12-friend")
