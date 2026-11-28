"""図8.x: 一つの物理量 σx⊗σx が、互いに両立しない 2 つの文脈に属する。"""
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(6.2, 3.3, xlim=(0, 12.4), ylim=(0, 6.6))
e1 = mp.Ellipse((4.3, 3.4), 7.0, 3.6, fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.6, alpha=0.9)
e2 = mp.Ellipse((8.1, 3.4), 7.0, 3.6, fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.6, alpha=0.75)
ax.add_patch(e1); ax.add_patch(e2)
ax.text(6.2, 3.4, r"$\hat\sigma_x\otimes\hat\sigma_x$", ha="center", va="center", color=bs.INK, fontsize=12)
ax.text(2.6, 4.1, r"$\hat\sigma_x\otimes\hat I$", ha="center", va="center", color=bs.INK, fontsize=11)
ax.text(2.6, 2.7, r"$\hat I\otimes\hat\sigma_x$", ha="center", va="center", color=bs.INK, fontsize=11)
ax.text(9.8, 4.1, r"$\hat\sigma_y\otimes\hat\sigma_y$", ha="center", va="center", color=bs.INK, fontsize=11)
ax.text(9.8, 2.7, r"$\hat\sigma_z\otimes\hat\sigma_z$", ha="center", va="center", color=bs.INK, fontsize=11)
ax.text(2.9, 5.85, "文脈 1（魔方陣の 1 行目）", ha="center", color=bs.INK, fontsize=9.5)
ax.text(2.9, 0.75, "各量子ビットの $x$ 成分を別々に測る", ha="center", color=bs.INK2, fontsize=8.5)
ax.text(2.9, 0.25, r"（基底 $|{\pm}{\pm}\rangle$）", ha="center", color=bs.INK2, fontsize=8.5)
ax.text(9.5, 5.85, "文脈 2（魔方陣の 3 列目）", ha="center", color=bs.INK, fontsize=9.5)
ax.text(9.5, 0.75, "ベル基底で測る", ha="center", color=bs.INK2, fontsize=8.5)
ax.text(9.5, 0.25, r"（$|\Phi^{\pm}\rangle, |\Psi^{\pm}\rangle$）", ha="center", color=bs.INK2, fontsize=8.5)
bs.save(fig, "fig-08-context")
