"""図5.x: 古典の状態空間（単体）と量子ビットの状態空間（ブロッホ球の断面）。
古典では内部の点を端点（純粋状態）の混合に分ける方法は一通り。量子では無数にある。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 3, figsize=(6.6, 2.7), gridspec_kw=dict(width_ratios=[1, 1.15, 1.3]))
for ax in axes:
    ax.set_aspect("equal")
    ax.axis("off")
# (1) 古典ビット: 線分
ax = axes[0]
ax.plot([0, 0], [-1, 1], color=bs.C["blue"], lw=3)
for z, lab in ((1, "表（純粋）"), (-1, "裏（純粋）")):
    ax.plot(0, z, "o", color=bs.C["blue"], ms=8)
    ax.text(0.12, z, lab, va="center", color=bs.INK, fontsize=9)
ax.plot(0, 0.5, "o", color=bs.C["orange"], ms=7)
ax.text(0.12, 0.5, "Pr(表) = 3/4", va="center", color=bs.INK, fontsize=9)
ax.set_xlim(-0.3, 1.4); ax.set_ylim(-1.3, 1.3)
ax.set_title("古典ビット：線分", fontsize=10, color=bs.INK)
# (2) 3 状態: 三角形
ax = axes[1]
V = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
ax.fill(V[:, 0], V[:, 1], color=bs.FILL_GRAY)
ax.plot(np.append(V[:, 0], 0), np.append(V[:, 1], 0), color=bs.C["blue"], lw=2)
for v in V:
    ax.plot(*v, "o", color=bs.C["blue"], ms=8)
p = np.array([0.5, 0.3])
for v in V:
    ax.plot([p[0], v[0]], [p[1], v[1]], color=bs.MUTED, lw=0.8, ls="--")
ax.plot(*p, "o", color=bs.C["orange"], ms=7)
ax.text(-0.05, -0.15, "1", color=bs.INK, fontsize=9); ax.text(1.0, -0.15, "2", color=bs.INK, fontsize=9)
ax.text(0.47, 0.93, "3", color=bs.INK, fontsize=9)
ax.text(0.5, -0.38, "混合の重みは一通り", ha="center", color=bs.INK2, fontsize=9)
ax.set_xlim(-0.15, 1.15); ax.set_ylim(-0.5, 1.05)
ax.set_title("3 状態系：三角形", fontsize=10, color=bs.INK)
# (3) ブロッホ球の断面
ax = axes[2]
t = np.linspace(0, 2 * np.pi, 300)
ax.fill(np.cos(t), np.sin(t), color=bs.FILL_BLUE)
ax.plot(np.cos(t), np.sin(t), color=bs.C["blue"], lw=2)
r = np.array([0.0, 0.5])
# 分解 1: |0> と |1>（重み 3/4, 1/4）
ax.plot([0, 0], [-1, 1], color=bs.C["aqua"], lw=1.6)
# 分解 2: 60 度の 2 点（重み 1/2 ずつ）
a = np.array([np.sqrt(3) / 2, 0.5]); b = np.array([-np.sqrt(3) / 2, 0.5])
ax.plot([a[0], b[0]], [a[1], b[1]], color=bs.C["yellow"], lw=1.6)
# 分解 3: 重み 2/3, 1/3
z1 = 7 / 8; r1 = np.array([np.sqrt(1 - z1 ** 2), z1]); r2 = 3 * r - 2 * r1
ax.plot([r1[0], r2[0]], [r1[1], r2[1]], color=bs.C["magenta"], lw=1.6)
for q, c in ((np.array([0, 1]), bs.C["aqua"]), (np.array([0, -1]), bs.C["aqua"]), (a, bs.C["yellow"]),
             (b, bs.C["yellow"]), (r1, bs.C["magenta"]), (r2, bs.C["magenta"])):
    ax.plot(*q, "o", color=c, ms=6)
ax.plot(*r, "o", color=bs.C["orange"], ms=7, zorder=5)
ax.text(0.06, 1.08, "$|0\\rangle$", color=bs.INK, fontsize=9)
ax.text(0.06, -1.2, "$|1\\rangle$", color=bs.INK, fontsize=9)
ax.text(0, -1.55, "同じ点を作る分け方が無数にある", ha="center", color=bs.INK2, fontsize=9)
ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.65, 1.3)
ax.set_title("量子ビット：ブロッホ球（断面）", fontsize=10, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-05-simplex-vs-ball")
