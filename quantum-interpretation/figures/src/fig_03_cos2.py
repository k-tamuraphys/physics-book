"""図 fig-03-cos2: n 方向に準備し m 方向で測ったときの確率の、2 方向のなす角 Θ への依存性。"""
import numpy as np
import bookstyle as bs

fig, ax = bs.figure(width=6.0, height=3.3)
T = np.linspace(0, 180, 361)
ax.plot(T, np.cos(np.radians(T) / 2) ** 2, color=bs.C["blue"], label=r"結果 $+1$：$\cos^2(\Theta/2)$")
ax.plot(T, np.sin(np.radians(T) / 2) ** 2, color=bs.C["orange"], label=r"結果 $-1$：$\sin^2(\Theta/2)$")
pts = [(0, "SG$z$→SG$z$\n（実験 1）"), (45, None), (90, "SG$z$→SG$x$\n（実験 2）"), (180, None)]
for deg, lab in pts:
    p = np.cos(np.radians(deg) / 2) ** 2
    ax.plot(deg, p, "o", color=bs.C["blue"], ms=7, zorder=5)
ax.annotate("1", xy=(0, 1), xytext=(8, 0.97), color=bs.INK, fontsize=9, va="top")
ax.annotate("0.854", xy=(45, 0.854), xytext=(52, 0.90), color=bs.INK, fontsize=9)
ax.text(90, 0.37, "0.5", color=bs.INK, fontsize=9, ha="center", va="center")
ax.text(2, 0.10, "同じ向き", color=bs.INK2, fontsize=9)
ax.text(178, 0.10, "逆向き", color=bs.INK2, fontsize=9, ha="right")
ax.annotate("直交する向き\n（$z$ と $x$ など）", xy=(91.5, 0.48), xytext=(112, 0.40), color=bs.INK2, fontsize=9,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax.set_xlim(0, 180)
ax.set_ylim(-0.02, 1.05)
ax.set_xticks([0, 45, 90, 135, 180])
ax.set_xticklabels(["0°", "45°", "90°", "135°", "180°"])
ax.set_xlabel(r"準備の方向 $\boldsymbol{n}$ と測定の方向 $\boldsymbol{m}$ のなす角 $\Theta$")
ax.set_ylabel("確率")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
bs.save(fig, "fig-03-cos2")
