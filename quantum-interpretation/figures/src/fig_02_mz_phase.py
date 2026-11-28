"""第2章：MZ 干渉計の検出確率の位相依存性（実験事実）と、素朴な説明の予言。"""
import numpy as np

import bookstyle as bs

phi = np.linspace(0, 2 * np.pi, 400)
fig, ax = bs.figure(width=6.0, height=3.3)
ax.plot(phi, np.cos(phi / 2) ** 2, color=bs.SERIES[0], label=r"D0（実験）: $\cos^2(\varphi/2)$")
ax.plot(phi, np.sin(phi / 2) ** 2, color=bs.SERIES[1], label=r"D1（実験）: $\sin^2(\varphi/2)$")
ax.plot(phi, 0.5 + 0 * phi, color=bs.INK2, lw=1.4, ls="--",
        label="素朴な説明の予言（D0・D1 とも）")
ax.plot(phi, 0.25 + 0 * phi, color=bs.MUTED, lw=1.4, ls=":",
        label="片方の経路を塞いだとき（D0・D1 とも）")
ax.set_xlim(0, 2 * np.pi)
ax.set_ylim(-0.03, 1.05)
ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_xlabel(r"位相板の位相 $\varphi$")
ax.set_ylabel("検出される確率")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, fontsize=8.5)
bs.save(fig, "fig-02-mz-phase")
