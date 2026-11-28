"""図11.6: 強さ χ の測定で得られる情報と、状態の擾乱。"""
import numpy as np
import bookstyle as bs

chi = np.linspace(0, np.pi / 2, 300)
fig, ax = bs.figure(width=5.6, height=3.2)
ax.plot(np.degrees(chi), (1 + np.sin(chi)) / 2, color=bs.C["blue"], label="情報：結果から S の $z$ を正しく推定する確率")
ax.plot(np.degrees(chi), (1 - np.cos(chi)) / 2, color=bs.C["orange"], label="擾乱：測定後の $x$ 測定で $-1$ が出る確率")
for c in (0.2, np.pi / 6):
    for f, col in (((1 + np.sin(c)) / 2, bs.C["blue"]), ((1 - np.cos(c)) / 2, bs.C["orange"])):
        ax.plot([np.degrees(c)], [f], "o", color=col, ms=6)
ax.set_xlabel("測定の強さ $\\chi$（度）。$0$：何も測らない、$90$：射影測定")
ax.set_ylabel("確率")
ax.set_xticks([0, 15, 30, 45, 60, 75, 90])
ax.set_ylim(0, 1.05)
ax.text(1.5, 0.43, "当て推量（0.5）", fontsize=8.5, color=bs.INK2)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), fontsize=8.5, labelcolor=bs.INK)
bs.save(fig, "fig-11-weak")
