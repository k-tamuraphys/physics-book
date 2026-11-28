"""第1章：1 次元調和振動子の相空間。左：純粋状態（点）とその軌道。右：統計的状態（分布）の時間発展。"""
import numpy as np
import matplotlib.pyplot as plt

import bookstyle as bs

m, omega = 1.0, 0.7
fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.2))


def flow(q0, p0, t):
    q = q0 * np.cos(omega * t) + p0 / (m * omega) * np.sin(omega * t)
    p = p0 * np.cos(omega * t) - m * omega * q0 * np.sin(omega * t)
    return q, p


th = np.linspace(0, 2 * np.pi, 400)
ax = axes[0]
for k, E in enumerate((0.3, 1.0, 2.0)):
    rq, rp = np.sqrt(2 * E / (m * omega**2)), np.sqrt(2 * m * E)
    ax.plot(rq * np.cos(th), rp * np.sin(th), color=bs.SERIES[0], lw=1.4 if k != 1 else 2.0,
            alpha=0.45 if k != 1 else 1.0)
ax.text(0.0, -2.35, "等エネルギー線 $H=E$（楕円）", ha="center", va="top", fontsize=8.5, color=bs.INK2)
# 状態点と矢印（時計回り：q が増えると p が減る）
q0, p0 = flow(2.0, 0.0, -1.1)
ax.plot([q0], [p0], "o", color=bs.C["orange"], ms=8, zorder=5)
ax.text(q0 + 0.15, p0 + 0.2, "状態 $(q,p)$", fontsize=9, color=bs.INK)
for t0 in (0.6, 2.2, 3.8, 5.3):
    qa, pa = flow(2.0, 0.0, t0)
    qb, pb = flow(2.0, 0.0, t0 + 0.12)
    ax.annotate("", xy=(qb, pb), xytext=(qa, pa),
                arrowprops=dict(arrowstyle="-|>", color=bs.SERIES[0], lw=1.6, mutation_scale=12))
ax.set_xlabel("位置 $q$")
ax.set_ylabel("運動量 $p$")
ax.set_title("状態が相空間の 1 点に決まる場合", fontsize=10)

# 右：分布（雲）の時間発展
ax = axes[1]
rng = np.random.default_rng(3)
n = 700
# 初めの分布：長方形 [1.9, 2.5] × [-0.45, 0.45] の中に一様（面積が保たれることを輪郭で示す）
qa_, qb_, pa_, pb_ = 1.9, 2.5, -0.45, 0.45
qs = rng.uniform(qa_, qb_, n)
ps = rng.uniform(pa_, pb_, n)
edge = np.linspace(0, 1, 50)
oq = np.concatenate([qa_ + (qb_ - qa_) * edge, np.full(50, qb_), qb_ - (qb_ - qa_) * edge, np.full(50, qa_)])
op = np.concatenate([np.full(50, pa_), pa_ + (pb_ - pa_) * edge, np.full(50, pb_), pb_ - (pb_ - pa_) * edge])
cols = [bs.SERIES[0], bs.SERIES[1], bs.SERIES[2]]
labels = ["$t=0$", r"$t=\pi/(2\omega)$", r"$t=\pi/\omega$"]
for k, t in enumerate((0.0, np.pi / (2 * omega), np.pi / omega)):
    qq, pp = flow(qs, ps, t)
    ax.scatter(qq, pp, s=3, color=cols[k], alpha=0.5, lw=0, label=labels[k])
    eq, ep = flow(oq, op, t)
    ax.plot(eq, ep, color=cols[k], lw=1.0)
ax.text(0.0, -3.25, "輪郭の面積はどの時刻でも同じ", ha="center", va="bottom", fontsize=8, color=bs.INK2)
ax.plot(2.2 * np.cos(th), 2.2 * m * omega * np.sin(th), color=bs.GRID, lw=1.0, zorder=0)
ax.set_xlabel("位置 $q$")
ax.set_title(r"統計的状態：分布 $\mu(q,p)$", fontsize=10)
leg = ax.legend(loc="upper right", markerscale=4, fontsize=8, handletextpad=0.3, borderaxespad=0.1)
for a in axes:
    a.set_aspect("equal")
    a.set_xlim(-3.4, 3.4)
    a.set_ylim(-3.4, 3.4)
    a.set_xticks([-3, 0, 3])
    a.set_yticks([-3, 0, 3])
fig.tight_layout()
bs.save(fig, "fig-01-phase-space")
