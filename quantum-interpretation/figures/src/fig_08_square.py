"""図8.x: マーミン–ペレスの魔方陣。各行・各列の 3 つの物理量は互いに可換で、
行の積はすべて +I、列の積は +I, +I, -I。"""
import matplotlib.patches as mp
import bookstyle as bs

ops = [[r"$\hat\sigma_x\otimes\hat I$", r"$\hat I\otimes\hat\sigma_x$", r"$\hat\sigma_x\otimes\hat\sigma_x$"],
       [r"$\hat I\otimes\hat\sigma_y$", r"$\hat\sigma_y\otimes\hat I$", r"$\hat\sigma_y\otimes\hat\sigma_y$"],
       [r"$\hat\sigma_x\otimes\hat\sigma_y$", r"$\hat\sigma_y\otimes\hat\sigma_x$", r"$\hat\sigma_z\otimes\hat\sigma_z$"]]
fig, ax = bs.diagram(5.6, 4.3, xlim=(-0.2, 5.4), ylim=(-1.0, 3.1))
w = 1.3
for r in range(3):
    for c in range(3):
        x, y = c * w, (2 - r) * 0.95 + 0.25
        fc = bs.FILL_ORANGE if c == 2 else bs.FILL_BLUE
        ax.add_patch(mp.FancyBboxPatch((x + 0.05, y + 0.05), w - 0.1, 0.85, boxstyle="round,pad=0.0,rounding_size=0.08",
                                       fc=fc, ec=bs.INK2, lw=1.0))
        ax.text(x + w / 2, y + 0.475, ops[r][c], ha="center", va="center", color=bs.INK, fontsize=11)
    ax.text(3 * w + 0.15, (2 - r) * 0.95 + 0.725, "積 $=+\\hat I$", va="center", color=bs.INK, fontsize=10)
for c, s in enumerate(["$+\\hat I$", "$+\\hat I$", "$-\\hat I$"]):
    ax.text(c * w + w / 2, 0.05, "積 $=$" + s, ha="center", va="top", color=bs.INK, fontsize=10,
            fontweight="bold" if c == 2 else "normal")
ax.text(1.95, -0.65, "9 マスに ±1 を書くと：行の積の積は $+1$、列の積の積は $-1$ でなければならず、両立しない",
        ha="center", va="center", color=bs.INK, fontsize=8.5)
bs.save(fig, "fig-08-square")
