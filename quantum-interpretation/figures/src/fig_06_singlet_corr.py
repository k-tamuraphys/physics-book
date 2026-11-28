"""図 fig-06-singlet-corr: 一重項状態の相関 E = -cos Θ と、同じ結果が出る確率 sin^2(Θ/2)。"""
import numpy as np
import bookstyle as bs

T = np.linspace(0, np.pi, 300)
fig, ax = bs.figure(6.0, 3.4)
ax.plot(T, -np.cos(T), color=bs.C["blue"], label="相関 $E=-\\cos\\Theta$")
ax.plot(T, np.sin(T / 2) ** 2, color=bs.C["orange"], label="同じ結果の確率 $\\sin^2(\\Theta/2)$")
ax.axhline(0, color=bs.MUTED, lw=0.8)
for deg in (0, 45, 60, 90, 120, 180):  # 表 tbl:06-singlet と同じ角度
    t = np.radians(deg)
    ax.plot(t, -np.cos(t), "o", color=bs.C["blue"], ms=6, mec="white", mew=1.5, zorder=5)
    ax.plot(t, np.sin(t / 2) ** 2, "o", color=bs.C["orange"], ms=6, mec="white", mew=1.5, zorder=5)
ax.annotate("$\\Theta=60^\\circ$：同じ結果 1/4", xy=(np.radians(60), 0.25), xytext=(0.25, 0.62),
            color=bs.INK, fontsize=9, arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.set_xticks(np.radians([0, 45, 60, 90, 120, 180]))
ax.set_xticklabels(["0°", "45°", "60°", "90°", "120°", "180°"])
ax.set_xlabel("2 つの測定方向のなす角 $\\Theta$")
ax.set_ylabel("相関 $E$（青）・確率（橙）")
ax.set_ylim(-1.1, 1.1)
ax.legend(loc="lower right", labelcolor=bs.INK)
bs.save(fig, "fig-06-singlet-corr")
