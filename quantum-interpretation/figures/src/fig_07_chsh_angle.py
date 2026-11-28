"""図7.x: CHSH 量 S の測定角度依存性。a0=0, a1=2φ, b0=φ, b1=-φ（x–z 面内）。
量子力学（一重項）と、ベルの局所的な隠れた変数模型の比較。"""
import numpy as np
import bookstyle as bs

phi = np.linspace(0, np.pi, 721)
Sq = -(3 * np.cos(phi) - np.cos(3 * phi))

def Eb(T):
    T = np.mod(T, 2 * np.pi)
    T = np.where(T > np.pi, 2 * np.pi - T, T)
    return -1 + 2 * T / np.pi

Sb = 3 * Eb(phi) - Eb(3 * phi)
fig, ax = bs.figure(6.0, 3.6)
ax.axhspan(-2, 2, color=bs.FILL_GRAY, zorder=0)
ax.text(np.radians(27), 1.3, "局所的な隠れた変数で\n実現できる範囲 $|S|\\leq 2$", ha="center", va="center",
        color=bs.INK2, fontsize=8.5)
for yv in (2, -2):
    ax.axhline(yv, color=bs.MUTED, lw=1.0)
for yv in (2 * np.sqrt(2), -2 * np.sqrt(2)):
    ax.axhline(yv, color=bs.MUTED, lw=1.0, ls="--")
ax.text(np.radians(181), 2 * np.sqrt(2), r"$2\sqrt{2}$", va="center", color=bs.INK2, fontsize=9)
ax.text(np.radians(181), -2 * np.sqrt(2), r"$-2\sqrt{2}$", va="center", color=bs.INK2, fontsize=9)
ax.text(np.radians(181), 2, "2", va="center", color=bs.INK2, fontsize=9)
ax.text(np.radians(181), -2, "−2", va="center", color=bs.INK2, fontsize=9)
ax.plot(phi, Sq, color=bs.C["blue"], label="量子力学（一重項）")
ax.plot(phi, Sb, color=bs.C["orange"], label="ベルの模型")
for d in (45, 135):
    t = np.radians(d)
    ax.plot(t, -(3 * np.cos(t) - np.cos(3 * t)), "o", color=bs.C["blue"], mec="white", mew=1.5, zorder=5)
ax.annotate("$\\varphi=45^\\circ$：$S=-2\\sqrt{2}\\approx-2.83$", xy=(np.radians(45), -2 * np.sqrt(2)),
            xytext=(np.radians(62), -2.55), color=bs.INK, fontsize=9,
            arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.set_xticks(np.radians([0, 45, 90, 135, 180]))
ax.set_xticklabels(["0°", "45°", "90°", "135°", "180°"])
ax.set_xlim(0, np.pi)
ax.set_ylim(-3.1, 3.1)
ax.set_xlabel(r"角度 $\varphi$（$\boldsymbol{a}_0=0,\ \boldsymbol{b}_0=\varphi,\ \boldsymbol{a}_1=2\varphi,\ \boldsymbol{b}_1=-\varphi$）")
ax.set_ylabel(r"CHSH 量 $S$")
ax.legend(loc="upper left", labelcolor=bs.INK)
bs.save(fig, "fig-07-chsh-angle")
