"""図 fig-05-bloch-ball: ブロッホ球の断面（x-z 面）。表面が純粋状態、内部が混合状態、中心が I/2。
点 r の測定確率は、r を測定方向 n に射影した符号つきの長さで決まる。
ベクトルは本文の \\vb に合わせて太字の斜体（\\boldsymbol）で書く。
初期値（r = (0.45, 0, 0.35)、n は z 軸から 30°）と色（青：球、橙：r と射影、緑：中心）は
インタラクティブ図 bloch-sphere の fig:05-bloch-ball と同じにしてある。"""
import numpy as np
import bookstyle as bs

fig, ax = bs.diagram(6.0, 4.0, xlim=(-2.2, 2.6), ylim=(-1.45, 1.6))
t = np.linspace(0, 2 * np.pi, 300)
ax.fill(np.cos(t), np.sin(t), color=bs.FILL_BLUE, zorder=0)
ax.plot(np.cos(t), np.sin(t), color=bs.C["blue"], lw=2)
ax.plot([-1.15, 1.15], [0, 0], color=bs.MUTED, lw=0.8)
ax.plot([0, 0], [-1.15, 1.15], color=bs.MUTED, lw=0.8)
ax.text(1.2, -0.02, "$x$", color=bs.INK2, va="center")
ax.text(-0.15, 1.2, "$z$", color=bs.INK2)
pts = {"$|0\\rangle$": (0, 1, (0.08, 0.1)), "$|1\\rangle$": (0, -1, (0.08, -0.22)),
       "$|+\\rangle$": (1, 0, (0.06, 0.08)), "$|-\\rangle$": (-1, 0, (-0.38, 0.08))}
for lab, (x, z, off) in pts.items():
    ax.plot(x, z, "o", color=bs.C["blue"], ms=6)
    ax.text(x + off[0], z + off[1], lab, color=bs.INK, fontsize=11)
ax.plot(0, 0, "o", color=bs.C["aqua"], ms=7, zorder=4)
ax.text(-0.55, -0.22, "$\\hat I/2$", color=bs.INK, fontsize=11)
# 点 r と測定方向 n
r = np.array([0.45, 0.35])
th = np.radians(30)
n = np.array([np.sin(th), np.cos(th)])
ax.plot([-1.0 * n[0], 1.0 * n[0]], [-1.0 * n[1], 1.0 * n[1]], color=bs.INK2, lw=1, ls="--")
ax.annotate("", xy=1.3 * n, xytext=1.0 * n,
            arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1, ls="--", mutation_scale=10))
ax.plot([-1.15 * n[0], -1.0 * n[0]], [-1.15 * n[1], -1.0 * n[1]], color=bs.INK2, lw=1, ls="--")
ax.text(1.33 * n[0] + 0.03, 1.33 * n[1] - 0.02, "測定方向 $\\boldsymbol{n}$", color=bs.INK2, fontsize=9)
# 軸上の確率の目盛り
for k, lab, off in ((1.0, "$\\Pr(+1)=1$", (0.07, -0.10)), (-1.0, "$\\Pr(+1)=0$", (0.07, -0.05))):
    q = k * n
    ax.plot(*q, "o", ms=4, mfc=bs.SURFACE, mec=bs.INK2, zorder=5)
    ax.text(q[0] + off[0], q[1] + off[1], lab, color=bs.INK2, fontsize=8)
ax.text(-0.24, 0.06, "$1/2$", color=bs.INK2, fontsize=8)
ax.annotate("", xy=r, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=bs.C["orange"], lw=2))
ax.text(r[0] + 0.05, r[1] - 0.12, "$\\boldsymbol{r}$", color=bs.INK, fontsize=12)
proj = (r @ n) * n
ax.plot([r[0], proj[0]], [r[1], proj[1]], color=bs.C["orange"], lw=1, ls=":")
ax.plot(*proj, "s", color=bs.C["orange"], ms=5, zorder=6)
# 注記
ax.text(1.45, 0.95, "表面：純粋状態（$|\\boldsymbol{r}|=1$）", color=bs.INK, fontsize=9)
ax.text(1.45, 0.62, "内部：混合状態（$|\\boldsymbol{r}|<1$）", color=bs.INK, fontsize=9)
ax.text(1.45, 0.29, "中心：完全混合状態 $\\hat I/2$", color=bs.INK, fontsize=9)
ax.text(1.45, -0.25, "$\\Pr(+1\\mid\\boldsymbol{n})=\\frac{1}{2}(1+\\boldsymbol{r}\\cdot\\boldsymbol{n})$", color=bs.INK, fontsize=10)
ax.text(1.45, -0.55, "$\\boldsymbol{r}\\cdot\\boldsymbol{n}$ は $\\boldsymbol{r}$ を $\\boldsymbol{n}$ の軸に", color=bs.INK2, fontsize=9)
ax.text(1.45, -0.78, "射影した符号つきの長さ", color=bs.INK2, fontsize=9)
ax.text(1.45, -1.01, "（", color=bs.INK2, fontsize=9)
ax.text(1.55, -1.01, "■", color=bs.C["orange"], fontsize=9)
ax.text(1.66, -1.01, "の位置）", color=bs.INK2, fontsize=9)
bs.save(fig, "fig-05-bloch-ball")
