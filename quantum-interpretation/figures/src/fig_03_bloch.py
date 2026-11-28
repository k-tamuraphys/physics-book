"""図 fig-03-bloch: ブロッホ球。正射影で描き、手前を実線、奥を破線にする。"""
import numpy as np
import bookstyle as bs

AZ, EL = np.radians(28), np.radians(18)
er = np.array([-np.sin(AZ), np.cos(AZ), 0.0])                       # 画面の右
eu = np.array([-np.sin(EL) * np.cos(AZ), -np.sin(EL) * np.sin(AZ), np.cos(EL)])  # 画面の上
ev = np.array([np.cos(EL) * np.cos(AZ), np.cos(EL) * np.sin(AZ), np.sin(EL)])    # 観察者の方向


def P(v):
    v = np.asarray(v, dtype=float)
    return v @ er, v @ eu


def curve(pts, ax, color, lw=1.0, front_only=False, zorder=2):
    pts = np.asarray(pts)
    vis = pts @ ev >= -1e-9
    u, w = pts @ er, pts @ eu
    # 手前と奥で線種を変えて描く（連続区間ごとに）
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or vis[i] != vis[start]:
            seg = slice(start, min(i + 1, len(pts)))
            if vis[start]:
                ax.plot(u[seg], w[seg], color=color, lw=lw, zorder=zorder)
            elif not front_only:
                ax.plot(u[seg], w[seg], color=color, lw=lw * 0.8, ls=(0, (3, 3)), zorder=zorder)
            start = i


fig, ax = bs.diagram(width=5.4, height=5.0, xlim=(-1.75, 1.75), ylim=(-1.45, 1.55))

# 球の輪郭
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=bs.MUTED, lw=1.2)
ax.fill(np.cos(t), np.sin(t), color=bs.FILL_GRAY, alpha=0.35, lw=0)
# 赤道（xy 面）と x–z 面の大円
curve(np.c_[np.cos(t), np.sin(t), 0 * t], ax, bs.MUTED, lw=1.0)
curve(np.c_[np.sin(t), 0 * t, np.cos(t)], ax, bs.GRID, lw=1.0)

# 座標軸
for v, lab, off in (((1.45, 0, 0), "$x$", (-0.02, -0.10)), ((0, 1.45, 0), "$y$", (0.08, 0.0)),
                    ((0, 0, 1.45), "$z$", (0.0, 0.07))):
    p0, p1 = P((0, 0, 0)), P(v)
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=0.9, mutation_scale=9))
    ax.text(p1[0] + off[0], p1[1] + off[1], lab, color=bs.INK, fontsize=11, ha="center", va="center")
for v in ((-1, 0, 0), (0, -1, 0), (0, 0, -1)):
    a, b = P((0, 0, 0)), P(v)
    ax.plot([a[0], b[0]], [a[1], b[1]], color=bs.MUTED, lw=0.7, ls=(0, (2, 2)))

# 特別な 6 点
special = [((0, 0, 1), r"$|0\rangle=|{\uparrow_z}\rangle$", (0.12, 0.10), "left"),
           ((0, 0, -1), r"$|1\rangle=|{\downarrow_z}\rangle$", (0.12, -0.10), "left"),
           ((1, 0, 0), r"$|+\rangle$", (-0.06, 0.12), "right"),
           ((-1, 0, 0), r"$|-\rangle$", None, "center"),
           ((0, 1, 0), r"$|{+i}\rangle$", (0.10, -0.12), "left"),
           ((0, -1, 0), r"$|{-i}\rangle$", (-0.10, 0.10), "right")]
for v, lab, off, ha in special:
    u, w = P(v)
    front = np.dot(v, ev) >= -0.35  # 極は輪郭上に近いので手前扱い
    ax.plot(u, w, "o", ms=6.5, mfc=bs.INK if front else bs.SURFACE, mec=bs.INK, mew=1.2, zorder=5)
    if off is None:
        # |−> は n の矢印の近くで混み合うので、引き出し線で外へ出す
        ax.annotate(lab, xy=(u, w), xytext=(u + 0.80, w - 0.02), color=bs.INK, fontsize=10,
                    ha="left", va="center", zorder=6,
                    arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.7, shrinkA=2, shrinkB=4))
    else:
        ax.text(u + off[0], w + off[1], lab, color=bs.INK, fontsize=10, ha=ha, va="center", zorder=6)

# 一般の状態 n(theta, phi)
th, ph = np.radians(50), np.radians(100)
n = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
nxy = np.array([n[0], n[1], 0])
pn = P(n)
ax.annotate("", xy=pn, xytext=P((0, 0, 0)),
            arrowprops=dict(arrowstyle="-|>", color=bs.C["blue"], lw=2.2, mutation_scale=13), zorder=7)
ax.plot(pn[0], pn[1], "o", ms=7, color=bs.C["blue"], zorder=8)
ax.text(pn[0] + 0.08, pn[1] + 0.10, r"$|{\uparrow_{\boldsymbol{n}}}\rangle$", color=bs.INK,
        fontsize=11, ha="left", va="bottom", zorder=9)
ax.text(pn[0] + 0.10, pn[1] - 0.08, r"$\boldsymbol{n}$", color=bs.INK, fontsize=11, ha="left", va="top")
# 赤道面への射影と垂線
a, b = P((0, 0, 0)), P(nxy)
ax.plot([a[0], b[0]], [a[1], b[1]], color=bs.C["blue"], lw=1.0, ls=(0, (3, 2)))
ax.plot([b[0], pn[0]], [b[1], pn[1]], color=bs.C["blue"], lw=1.0, ls=(0, (3, 2)))
# 角 theta（z 軸から n へ）
s = np.linspace(0, th, 40)
r0 = 0.38
arc = np.c_[r0 * np.sin(s) * np.cos(ph), r0 * np.sin(s) * np.sin(ph), r0 * np.cos(s)]
u, w = arc @ er, arc @ eu
ax.plot(u, w, color=bs.INK, lw=1.0)
mid = arc[len(arc) // 2] * 1.35
ax.text(*P(mid), r"$\theta$", color=bs.INK, fontsize=11, ha="center", va="center")
# 角 phi（x 軸から射影へ）
s = np.linspace(0, ph, 40)
r1 = 0.45
arc = np.c_[r1 * np.cos(s), r1 * np.sin(s), 0 * s]
u, w = arc @ er, arc @ eu
ax.plot(u, w, color=bs.INK, lw=1.0)
mid = arc[len(arc) // 2] * 1.4
ax.text(*P(mid), r"$\varphi$", color=bs.INK, fontsize=11, ha="center", va="center")

ax.text(-1.72, -1.38,
        r"$|{\uparrow_{\boldsymbol{n}}}\rangle=\cos\frac{\theta}{2}\,|0\rangle+e^{i\varphi}\sin\frac{\theta}{2}\,|1\rangle$",
        color=bs.INK, fontsize=10.5, ha="left", va="center")
ax.text(1.72, 1.45, "白丸は球の裏側の点", color=bs.INK2, fontsize=8.5, ha="right", va="center")

bs.save(fig, "fig-03-bloch")
