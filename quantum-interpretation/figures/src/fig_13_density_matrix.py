"""図13.4: 系の縮約密度行列の成分の変化（alpha=beta=1/sqrt2, phi=0, N=20, 図13.2 と同じ g_k）。"""
import numpy as np
import bookstyle as bs
from matplotlib.patches import Rectangle

rng = np.random.default_rng(2024)
gs = {N: rng.uniform(0.5, 1.5, N) for N in [1, 5, 20, 100]}
g = gs[20]
r = lambda t: np.prod(np.cos(2 * g * t))
times = [0.0, 0.08, 0.16, 0.4]
fig, axes = bs.plt.subplots(1, 4, figsize=(6.6, 2.3))
for ax, t in zip(axes, times):
    rv = r(t)
    rho = np.array([[0.5, 0.5 * rv], [0.5 * rv, 0.5]])
    for i in range(2):
        for j in range(2):
            v = abs(rho[i, j])
            col = bs.C["blue"] if i == j else bs.C["orange"]
            ax.add_patch(Rectangle((j, 1 - i), 1, 1, fc="white", ec=bs.MUTED, lw=0.8))
            s = np.sqrt(v / 0.5) * 0.9  # 面積が |rho_jk| に比例
            ax.add_patch(Rectangle((j + 0.5 - s / 2, 1 - i + 0.5 - s / 2), s, s, fc=col, ec="none", alpha=0.85))
            ax.text(j + 0.5, 1 - i + 0.5, f"{rho[i, j]:.2f}" if abs(rho[i, j]) >= 0.005 else f"{rho[i, j]:.3f}",
                    ha="center", va="center", fontsize=9, color=bs.INK,
                    bbox=dict(fc="white", ec="none", alpha=0.7, pad=1.0))
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_aspect("equal")
    ax.set_xticks([0.5, 1.5])
    ax.set_xticklabels(["$\\langle 0|$", "$\\langle 1|$"])
    ax.set_yticks([1.5, 0.5])
    ax.set_yticklabels(["$|0\\rangle$", "$|1\\rangle$"])
    ax.tick_params(length=0)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.grid(False)
    ax.set_title(f"$t={t:.2f}\\,\\hbar/g$", fontsize=9.5, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-13-density-matrix")
