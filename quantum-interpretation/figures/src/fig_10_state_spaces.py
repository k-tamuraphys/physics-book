"""図10.x: 状態空間の形の比較。古典（線分・三角形＝単体）、量子ビット（球。図は断面の円板）、
ボックスワールドの基本系（正方形）。正方形の中心は 2 通りの対角線の中点として作れる。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 4, figsize=(7.4, 2.5))
for ax in axes:
    ax.set_aspect("equal"); ax.axis("off")
ax = axes[0]
ax.plot([0, 0], [-1, 1], color=bs.C["blue"], lw=3)
for z in (-1, 1):
    ax.plot(0, z, "o", color=bs.C["blue"], ms=7)
ax.set_xlim(-0.8, 0.8); ax.set_ylim(-1.3, 1.3)
ax.set_title("古典ビット\n（線分）", fontsize=9.5, color=bs.INK)
ax = axes[1]
V = np.array([[-1, -0.6], [1, -0.6], [0, 1.13]])
ax.fill(V[:, 0], V[:, 1], color=bs.FILL_GRAY)
ax.plot(np.append(V[:, 0], V[0, 0]), np.append(V[:, 1], V[0, 1]), color=bs.C["blue"], lw=2)
for v in V:
    ax.plot(*v, "o", color=bs.C["blue"], ms=7)
ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.3, 1.3)
ax.set_title("古典 3 状態系\n（三角形＝単体）", fontsize=9.5, color=bs.INK)
ax = axes[2]
t = np.linspace(0, 2 * np.pi, 300)
ax.fill(np.cos(t), np.sin(t), color=bs.FILL_BLUE)
ax.plot(np.cos(t), np.sin(t), color=bs.C["blue"], lw=2)
for ang, col in ((np.pi / 6, bs.C["aqua"]), (-np.pi / 3, bs.C["yellow"])):
    ax.plot([np.cos(ang), -np.cos(ang)], [np.sin(ang), -np.sin(ang)], color=col, lw=1.5)
    for sg in (1, -1):
        ax.plot(sg * np.cos(ang), sg * np.sin(ang), "o", color=bs.C["blue"], ms=5)
ax.plot(0, 0, "o", color=bs.C["orange"], ms=6, zorder=5)
ax.text(0.08, -0.28, "$\\hat{I}/2$", fontsize=8, color=bs.INK)
ax.set_xlim(-1.2, 1.2); ax.set_ylim(-1.3, 1.3)
ax.set_title("量子ビット\n（球。図は断面）", fontsize=9.5, color=bs.INK)
ax = axes[3]
# 座標 (p1, p2) = (Pr(0|M1), Pr(0|M2))。原点を左下にとる
S = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
ax.fill(S[:, 0], S[:, 1], color=bs.FILL_GRAY)
ax.plot(S[:, 0], S[:, 1], color=bs.C["blue"], lw=2)
for v in S[:4]:
    ax.plot(*v, "o", color=bs.C["blue"], ms=7)
ax.plot([0, 1], [0, 1], color=bs.C["aqua"], lw=1.5)
ax.plot([0, 1], [1, 0], color=bs.C["yellow"], lw=1.5)
ax.plot(0.5, 0.5, "o", color=bs.C["orange"], ms=6, zorder=5)
ax.annotate("", xy=(1.3, -0.36), xytext=(-0.26, -0.36), arrowprops=dict(arrowstyle="->", color=bs.MUTED, lw=0.8))
ax.annotate("", xy=(-0.26, 1.3), xytext=(-0.26, -0.36), arrowprops=dict(arrowstyle="->", color=bs.MUTED, lw=0.8))
ax.text(1.33, -0.36, "$p_1$", fontsize=8.5, color=bs.INK2, va="center")
ax.text(-0.26, 1.33, "$p_2$", fontsize=8.5, color=bs.INK2, ha="center", va="bottom")
lab = {(1, 1): "$\\omega_{00}$", (1, 0): "$\\omega_{01}$", (0, 1): "$\\omega_{10}$", (0, 0): "$\\omega_{11}$"}
for (x0, y0), t_ in lab.items():
    ax.text(x0, y0 + (0.08 if y0 else -0.08), t_, fontsize=8.5, color=bs.INK,
            ha="center", va="bottom" if y0 else "top")
ax.set_xlim(-0.45, 1.5); ax.set_ylim(-0.5, 1.5)
ax.set_title("ボックスワールドの\n基本系（正方形）", fontsize=9.5, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-10-state-spaces")
