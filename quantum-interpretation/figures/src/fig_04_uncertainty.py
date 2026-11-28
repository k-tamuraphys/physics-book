"""図 fig-04-uncertainty: ブロッホ球上の状態 (θ, φ) について Δσx Δσy とロバートソンの下限 |<σz>| を比べる。"""
import numpy as np
import bookstyle as bs

th = np.linspace(0, np.pi, 400)
fig, ax = bs.figure(width=6.0, height=3.5)
for k, (ph, lab) in enumerate(((0.0, r"$\Delta\sigma_x\Delta\sigma_y$（$\varphi=0$：$x$–$z$ 面内）"),
                               (np.pi / 4, r"$\Delta\sigma_x\Delta\sigma_y$（$\varphi=45^\circ$）"))):
    x, y = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph)
    ax.plot(np.degrees(th), np.sqrt((1 - x**2) * (1 - y**2)), color=bs.SERIES[k], label=lab,
            lw=4.5 if k == 0 else 2.0, alpha=0.55 if k == 0 else 1.0)
ax.plot(np.degrees(th), np.abs(np.cos(th)), color=bs.INK, lw=1.3, ls=(0, (4, 2)),
        label=r"下限 $\frac{1}{2}|\langle[\hat\sigma_x,\hat\sigma_y]\rangle|=|\cos\theta|$")
ax.annotate(r"$|0\rangle$：等号", xy=(0, 1), xytext=(14, 1.04), fontsize=9, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax.annotate(r"$\varphi=0$ では全域で等号", xy=(60, 0.5), xytext=(10, 0.30), fontsize=9, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax.annotate("赤道上では下限が 0", xy=(90, 0.0), xytext=(100, 0.12), fontsize=9, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax.set_xlim(0, 180)
ax.set_ylim(0, 1.12)
ax.set_xticks([0, 45, 90, 135, 180])
ax.set_xticklabels(["0°", "45°", "90°", "135°", "180°"])
ax.set_xlabel(r"ブロッホ球上の極角 $\theta$")
ax.set_ylabel("標準偏差の積と下限")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, fontsize=8.5)
bs.save(fig, "fig-04-uncertainty")
