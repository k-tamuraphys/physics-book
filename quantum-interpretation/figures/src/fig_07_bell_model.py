"""図7.x: 一重項状態の相関 -cosΘ と、ベルの局所的な隠れた変数模型の相関 -1+2Θ/π。"""
import numpy as np
import bookstyle as bs

rng = np.random.default_rng(1)
T = np.linspace(0, np.pi, 300)
fig, ax = bs.figure(6.0, 3.5)
ax.plot(T, -np.cos(T), color=bs.C["blue"], label=r"量子力学（一重項）$E=-\cos\Theta$")
ax.plot(T, -1 + 2 * T / np.pi, color=bs.C["orange"], label=r"ベルの模型 $E=-1+2\Theta/\pi$")
# モンテカルロ（各角度 20000 個の λ）
lam = rng.normal(size=(20000, 3)); lam /= np.linalg.norm(lam, axis=1, keepdims=True)
Ts = np.radians(np.arange(0, 181, 15))
mc = [np.mean(-np.sign(lam[:, 2]) * np.sign(lam @ np.array([np.sin(t), 0, np.cos(t)]))) for t in Ts]
ax.plot(Ts, mc, "o", color=bs.C["orange"], mec="white", mew=1.2, ms=6, label="ベルの模型（乱数で $\\lambda$ を 20000 個生成）")
ax.axhline(0, color=bs.MUTED, lw=0.8)
t45 = np.radians(45)
ax.annotate("", xy=(t45, -np.cos(t45)), xytext=(t45, -0.5),
            arrowprops=dict(arrowstyle="<->", color=bs.INK2, lw=0.9))
ax.text(t45 + 0.05, -0.62, "45° で\n$-0.707$ と $-0.5$", color=bs.INK, fontsize=8.5, va="center")
ax.set_xticks(np.radians([0, 45, 90, 135, 180]))
ax.set_xticklabels(["0°", "45°", "90°", "135°", "180°"])
ax.set_xlabel(r"2 つの測定方向のなす角 $\Theta$")
ax.set_ylabel(r"相関 $E$")
ax.set_ylim(-1.1, 1.1)
ax.legend(loc="upper left", labelcolor=bs.INK)
bs.save(fig, "fig-07-bell-model")
