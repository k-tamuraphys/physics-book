"""図7.x: ベルの模型で、二つの結果の符号が異なる λ の範囲（a–b 平面への射影）。

λ を a と b の張る平面に射影した向きを角度 α（a の向きを 0）で表す。
a·λ>0 は a に垂直な直径の右側、b·λ>0 は b に垂直な直径の b 側。
二つの符号が異なるのは、幅 Θ のくさび形 2 つ（90°<α<90°+Θ と −90°<α<−90°+Θ）。
"""
import numpy as np
import matplotlib.patches as mp
import bookstyle as bs

TH = 50.0  # 図示する Θ（度）
fig, ax = bs.diagram(5.2, 4.3, xlim=(-1.75, 1.95), ylim=(-1.55, 1.5))

# 符号が異なる 2 つのくさび（塗り）
for start in (90.0, -90.0):
    ax.add_patch(mp.Wedge((0, 0), 1.0, start, start + TH, fc=bs.FILL_ORANGE, ec="none"))
ax.add_patch(mp.Circle((0, 0), 1.0, fill=False, ec=bs.MUTED, lw=1.2))

# a, b に垂直な直径（符号の境目）
for ang, ls in ((90.0, "-"), (90.0 + TH, "--")):
    t = np.radians(ang)
    ax.plot([-1.08 * np.cos(t), 1.08 * np.cos(t)], [-1.08 * np.sin(t), 1.08 * np.sin(t)],
            color=bs.INK2, lw=1.0, ls=ls)

# ベクトル a, b
for ang, lab, dx, dy in ((0.0, r"$\boldsymbol{a}$", 0.12, 0.0), (TH, r"$\boldsymbol{b}$", 0.08, 0.08)):
    t = np.radians(ang)
    ax.annotate("", xy=(np.cos(t), np.sin(t)), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK, lw=2.0))
    ax.text(1.08 * np.cos(t) + dx, 1.08 * np.sin(t) + dy, lab, color=bs.INK, fontsize=12, ha="center", va="center")
ts = np.radians(np.linspace(0, TH, 30))
ax.plot(0.28 * np.cos(ts), 0.28 * np.sin(ts), color=bs.INK2, lw=0.9)
ax.text(0.40 * np.cos(np.radians(TH / 2)), 0.40 * np.sin(np.radians(TH / 2)), r"$\Theta$", color=bs.INK2,
        fontsize=10, ha="center", va="center")

# くさびのラベル
for mid, s in ((90 + TH / 2, "$\\boldsymbol{a}\\cdot\\lambda<0$\n$\\boldsymbol{b}\\cdot\\lambda>0$"),
               (-90 + TH / 2, "$\\boldsymbol{a}\\cdot\\lambda>0$\n$\\boldsymbol{b}\\cdot\\lambda<0$")):
    t = np.radians(mid)
    ax.text(0.62 * np.cos(t), 0.62 * np.sin(t), s, color=bs.INK, fontsize=8, ha="center", va="center",
            linespacing=1.1)
ax.text(-1.0, 1.25, "実線：$\\boldsymbol{a}\\cdot\\lambda=0$ の境目", color=bs.INK2, fontsize=8.5, ha="center")
ax.text(1.15, -1.25, "破線：$\\boldsymbol{b}\\cdot\\lambda=0$ の境目", color=bs.INK2, fontsize=8.5, ha="center")
ax.text(0.1, -1.48, "塗った 2 つのくさび（各幅 $\\Theta$）で、二人の結果の符号が異なる", color=bs.INK, fontsize=9,
        ha="center")
bs.save(fig, "fig-07-bell-wedge")
