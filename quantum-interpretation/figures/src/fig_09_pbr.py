"""図9.x: PBR 定理の論理。
(a) 2 つの系の存在的状態の組 (λ1, λ2)。|0> と |+> の分布が重なる領域 Δ をとると、
    Δ×Δ に入る組は 4 通りの準備のどれとも両立する。
(b) 量子力学の予言：PBR の測定の 4 結果の確率。各結果はちょうど 1 つの準備で確率 0。"""
import numpy as np
import bookstyle as bs
from matplotlib.patches import Rectangle

fig, axes = bs.plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw=dict(width_ratios=[1, 1.15]))
ax = axes[0]
ax.set_aspect("equal"); ax.grid(False)
# λ を 1 次元に並べる：μ0 の台 [0, 6]、μ+ の台 [4, 10]、重なり Δ = [4, 6]
s0, sp, D = (0, 6), (4, 10), (4, 6)
for v in D:  # 重なり Δ の境界を示す補助線
    ax.plot([v, v], [0, 10], color=bs.MUTED, lw=0.7, ls="--")
    ax.plot([0, 10], [v, v], color=bs.MUTED, lw=0.7, ls="--")
ax.add_patch(Rectangle((0, 0), 10, 10, facecolor="none", edgecolor=bs.INK2, lw=0.8))
ax.add_patch(Rectangle((4, 4), 2, 2, facecolor=bs.C["aqua"], alpha=0.85, edgecolor=bs.INK, lw=1))
ax.text(5, 5, "Δ×Δ", ha="center", va="center", fontsize=9, color=bs.INK)
for (a, b), c, off in ((s0, bs.C["blue"], -0.45), (sp, bs.C["orange"], -0.85)):
    ax.plot([a, b], [off, off], color=c, lw=3, solid_capstyle="butt", clip_on=False)
    ax.plot([off, off], [a, b], color=c, lw=3, solid_capstyle="butt", clip_on=False)
ax.text(3.0, -1.5, "$\\mu_0$ の台", ha="center", fontsize=8.5, color=bs.INK)
ax.text(7.0, -1.5, "$\\mu_+$ の台", ha="center", fontsize=8.5, color=bs.INK)
ax.set_xlim(-1.2, 10.2); ax.set_ylim(-2.2, 10.2)
ax.set_xticks([]); ax.set_yticks([])
ax.set_xlabel("系 1 の存在的状態 $\\lambda_1$", labelpad=14)
ax.set_ylabel("系 2 の存在的状態 $\\lambda_2$", labelpad=12)
ax.set_title("(a) どの準備とも両立する組", fontsize=10, color=bs.INK)
# (b) 確率の表
ax = axes[1]
ax.axis("off")
P = np.array([[0, .25, .25, .5], [.25, 0, .5, .25], [.25, .5, 0, .25], [.5, .25, .25, 0]])
rows = ["$|0\\rangle|0\\rangle$", "$|0\\rangle|+\\rangle$", "$|+\\rangle|0\\rangle$", "$|+\\rangle|+\\rangle$"]
for i in range(4):
    ax.text(-0.15, 3.5 - i, rows[i], ha="right", va="center", fontsize=9.5, color=bs.INK)
    ax.text(i + 0.5, 4.25, f"$\\eta_{i+1}$", ha="center", va="center", fontsize=10, color=bs.INK)
    for j in range(4):
        z = P[i, j] == 0
        ax.add_patch(Rectangle((j, 3 - i), 1, 1, facecolor=bs.FILL_ORANGE if z else "white", edgecolor=bs.INK2, lw=0.8))
        ax.text(j + 0.5, 3.5 - i, "0" if z else f"{P[i, j]:g}", ha="center", va="center", fontsize=10,
                color=bs.INK, fontweight="bold" if z else "normal")
ax.text(2, 4.75, "測定結果", ha="center", fontsize=9, color=bs.INK2)
ax.text(-1.45, 2, "準備", rotation=90, ha="center", va="center", fontsize=9, color=bs.INK2)
ax.text(2, -0.45, "各列に 0 が 1 つ：その結果はその準備では決して出ない", ha="center", fontsize=8.5, color=bs.INK)
ax.set_xlim(-1.75, 4.2); ax.set_ylim(-0.8, 5.0)
ax.set_aspect("equal")
ax.set_title("(b) 量子力学の予言", fontsize=10, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-09-pbr")
