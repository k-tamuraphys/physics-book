"""図11.5: 経路を記録する装置と干渉縞。明瞭度は記録状態の重なり |<M0|M1>| に等しい。"""
import numpy as np
import bookstyle as bs

fig, (ax1, ax2) = bs.plt.subplots(1, 2, figsize=(6.4, 3.2), gridspec_kw={"width_ratios": [1.25, 1]})
phi = np.linspace(0, 2 * np.pi, 400)
cases = [(0.0, "$|\\langle M_0|M_1\\rangle|=1$（記録なし）"), (np.pi / 3, "$|\\langle M_0|M_1\\rangle|=0.5$"),
         (np.pi / 2, "$|\\langle M_0|M_1\\rangle|=0$（完全な記録）")]
for (th, lab), col in zip(cases, [bs.C["blue"], bs.C["orange"], bs.C["aqua"]]):
    V = abs(np.cos(th))
    ax1.plot(phi, 0.5 * (1 + V * np.cos(phi)), color=col, label=lab)
ax1.set_xticks([0, np.pi, 2 * np.pi])
ax1.set_xticklabels(["0", "$\\pi$", "$2\\pi$"])
ax1.set_xlabel("位相 $\\varphi$")
ax1.set_ylabel("$\\Pr(\\mathrm{D0})$")
ax1.set_ylim(0, 1.05)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), fontsize=8.5, labelcolor=bs.INK)
th = np.linspace(0, np.pi / 2, 200)
ax2.plot(np.degrees(th), np.abs(np.cos(th)), color=bs.C["blue"], label="明瞭度 $V$")
for t, col in zip([0, 60, 90], [bs.C["blue"], bs.C["orange"], bs.C["aqua"]]):
    ax2.plot([t], [abs(np.cos(np.radians(t)))], "o", color=col, ms=7)
ax2.set_xlabel("記録状態の間の角度 $\\vartheta$（度）")
ax2.set_ylabel("明瞭度 $V$")
ax2.text(5, 0.12, "$V=|\\cos\\vartheta|=|\\langle M_0|M_1\\rangle|$", fontsize=9, color=bs.INK2)
ax2.set_xticks([0, 30, 60, 90])
ax2.set_ylim(0, 1.05)
fig.tight_layout()
bs.save(fig, "fig-11-visibility")
