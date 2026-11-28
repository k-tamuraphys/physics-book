"""図13.3: 環境との相互作用の時間 t による干渉縞の変化（N=20、図13.2 と同じ g_k）。
Pr(D0) = [1 + r(t) cos(phi)]/2。"""
import numpy as np
import bookstyle as bs

rng = np.random.default_rng(2024)
gs = {N: rng.uniform(0.5, 1.5, N) for N in [1, 5, 20, 100]}
g = gs[20]
r = lambda t: np.prod(np.cos(2 * g * t))
times = [0.0, 0.08, 0.16, 0.4]
phi = np.linspace(0, 4 * np.pi, 600)
fig, ax = bs.figure(width=6.0, height=3.2)
cols = [bs.C["blue"], bs.C["orange"], bs.C["aqua"], bs.C["yellow"]]
for t, col in zip(times, cols):
    rv = r(t)
    ax.plot(phi, 0.5 * (1 + rv * np.cos(phi)), color=col, label=f"$t={t:.2f}\\,\\hbar/g$：$|r|={abs(rv):.2f}$" if abs(rv) >= 0.005 else f"$t={t:.2f}\\,\\hbar/g$：$|r|={abs(rv):.3f}$")
    print(t, rv)
ax.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi])
ax.set_xticklabels(["0", "$\\pi$", "$2\\pi$", "$3\\pi$", "$4\\pi$"])
ax.set_xlabel("位相 $\\varphi$")
ax.set_ylabel("$\\Pr(\\mathrm{D0})$")
ax.set_ylim(0, 1.05)
ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.25), ncol=2, labelcolor=bs.INK)
bs.save(fig, "fig-13-fringes")
