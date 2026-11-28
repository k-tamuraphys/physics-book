"""図 fig-05-mz-mixed: MZ 干渉計の検出器 D0 の確率。純粋状態・部分的な混合・完全混合状態。"""
import numpy as np
import bookstyle as bs

phi = np.linspace(0, 4 * np.pi, 400)
fig, ax = bs.figure(6.0, 3.2)
cases = [(1.0, "純粋状態（$V=1$）：$|\\rho_{01}|=1/2$", bs.C["blue"]),
         (0.5, "部分的な混合（$V=1/2$）：$|\\rho_{01}|=1/4$", bs.C["orange"]),
         (0.0, "完全混合状態（$V=0$）：$\\rho_{01}=0$", bs.C["aqua"])]
for V, lab, c in cases:
    ax.plot(phi, (1 + V * np.cos(phi)) / 2, color=c, label=lab)
ax.set_xlim(0, 4 * np.pi)
ax.set_ylim(-0.02, 1.05)
ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi])
ax.set_xticklabels(["0", "$\\pi$", "$2\\pi$", "$3\\pi$", "$4\\pi$"])
ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_xlabel("位相 $\\varphi$")
ax.set_ylabel("$\\Pr(\\mathrm{D0})$")
ax.legend(loc="upper center", ncol=2, fontsize=8, bbox_to_anchor=(0.5, -0.2), labelcolor=bs.INK)
bs.save(fig, "fig-05-mz-mixed")
