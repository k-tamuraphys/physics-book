"""図 fig-03-precession: z 方向の磁場中でのスピンの歳差運動。
左：ブロッホベクトルが z 軸のまわりを角速度 ω で回る。右：x 方向で +1 が出る確率の時間変化。"""
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

AZ, EL = np.radians(28), np.radians(18)
er = np.array([-np.sin(AZ), np.cos(AZ), 0.0])
eu = np.array([-np.sin(EL) * np.cos(AZ), -np.sin(EL) * np.sin(AZ), np.cos(EL)])
ev = np.array([np.cos(EL) * np.cos(AZ), np.cos(EL) * np.sin(AZ), np.sin(EL)])


def proj(pts):
    pts = np.atleast_2d(pts)
    return pts @ er, pts @ eu


def curve(ax, pts, color, lw=1.0):
    pts = np.asarray(pts)
    vis = pts @ ev >= 0
    u, w = proj(pts)
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or vis[i] != vis[start]:
            seg = slice(start, min(i + 1, len(pts)))
            ax.plot(u[seg], w[seg], color=color, lw=lw if vis[start] else lw * 0.8,
                    ls="-" if vis[start] else (0, (3, 3)))
            start = i


fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw=dict(width_ratios=[1, 1.35]))
a1.set_xlim(-1.35, 1.35)
a1.set_ylim(-1.25, 1.45)
a1.set_aspect("equal")
a1.axis("off")
t = np.linspace(0, 2 * np.pi, 400)
a1.plot(np.cos(t), np.sin(t), color=bs.MUTED, lw=1.0)
curve(a1, np.c_[np.cos(t), np.sin(t), 0 * t], bs.GRID, lw=1.0)
for v, lab in (((1.35, 0, 0), "$x$"), ((0, 1.3, 0), "$y$"), ((0, 0, 1.3), "$z$")):
    u, w = proj(v)
    a1.annotate("", xy=(u[0], w[0]), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=0.9, mutation_scale=9))
    a1.text(u[0] * 1.08, w[0] * 1.08 + (0.05 if lab == "$z$" else -0.04), lab, color=bs.INK,
            fontsize=10, ha="center", va="center")
th0 = np.radians(60)
circ = np.c_[np.sin(th0) * np.cos(t), np.sin(th0) * np.sin(t), np.cos(th0) + 0 * t]
curve(a1, circ, bs.C["blue"], lw=1.6)
for k, ph in enumerate(np.radians([0, 70, 140])):
    n = np.array([np.sin(th0) * np.cos(ph), np.sin(th0) * np.sin(ph), np.cos(th0)])
    u, w = proj(n)
    a1.annotate("", xy=(u[0], w[0]), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=bs.C["blue"], lw=1.8 if k == 0 else 1.0,
                                alpha=1.0 if k == 0 else 0.55, mutation_scale=11))
p_a, p_b = np.radians(95), np.radians(118)
qa = proj(np.array([np.sin(th0) * np.cos(p_a), np.sin(th0) * np.sin(p_a), np.cos(th0)]))
qb = proj(np.array([np.sin(th0) * np.cos(p_b), np.sin(th0) * np.sin(p_b), np.cos(th0)]))
a1.annotate("", xy=(qb[0][0], qb[1][0]), xytext=(qa[0][0], qa[1][0]),
            arrowprops=dict(arrowstyle="-|>", color=bs.INK, lw=1.2, mutation_scale=12))
a1.text(-1.3, 1.3, r"$z$ 軸のまわりを" "\n" r"角速度 $\omega$ で回転", color=bs.INK, fontsize=9, ha="left", va="center")
# 極角 theta（z 軸から最初の矢印まで）
s_ = np.linspace(0, th0, 30)
arc = np.c_[0.42 * np.sin(s_), 0 * s_, 0.42 * np.cos(s_)]
ua, wa = proj(arc)
a1.plot(ua, wa, color=bs.INK, lw=1.0)
um, wm = proj(arc[len(arc) // 2] * 1.4)
a1.text(um[0], wm[0], r"$\theta$", color=bs.INK, fontsize=10, ha="center", va="center")
u, w = proj((0, 0, -1.25))
a1.text(0, -1.2, r"磁場は $z$ 方向", color=bs.INK2, fontsize=9, ha="center")

wt = np.linspace(0, 4 * np.pi, 400)
for k, (thd, lab) in enumerate(((90, r"$\theta=90^\circ$（$|+\rangle$ から出発）"), (60, r"$\theta=60^\circ$"))):
    th = np.radians(thd)
    a2.plot(wt / np.pi, (1 + np.sin(th) * np.cos(wt)) / 2, color=bs.SERIES[k], label=lab)
a2.set_xlabel(r"$\omega t\,/\,\pi$")
a2.set_ylabel(r"$x$ 方向で $+1$ の確率")
a2.set_xlim(0, 4)
a2.set_ylim(0, 1.05)
a2.set_xticks([0, 1, 2, 3, 4])
a2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=2)
fig.tight_layout()
bs.save(fig, "fig-03-precession")
