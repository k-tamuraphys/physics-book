"""図10.x: 直交しない 2 つの純粋状態（等確率）を 1 回の測定で言い当てる成功確率の最大値
（ヘルストロム限界）と、内積の絶対値の関係。"""
import numpy as np
import bookstyle as bs

s = np.linspace(0, 1, 400)
P = 0.5 * (1 + np.sqrt(1 - s ** 2))
fig, ax = bs.figure(5.6, 3.4)
ax.plot(s, P, color=bs.C["blue"], label="最適な射影測定（ヘルストロム限界）")
ax.axhline(0.5, color=bs.C["orange"], lw=1.5, ls="--", label="当てずっぽう（1/2）")
x0 = 1 / np.sqrt(2)
ax.plot(x0, 0.5 * (1 + np.sqrt(0.5)), "o", color=bs.C["blue"], ms=7, zorder=5)
ax.annotate("$|0\\rangle$ と $|+\\rangle$：0.854", xy=(x0, 0.8536), xytext=(0.74, 0.92), fontsize=9, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.7))
ax.plot(x0, 0.75, "s", color=bs.C["aqua"], ms=7, zorder=5, label="$z$ 測定で推測（0.75）")
ax.text(0.02, 1.015, "直交：確実に区別できる", fontsize=8.5, color=bs.INK2)
ax.text(0.98, 0.53, "同一：区別できない", fontsize=8.5, color=bs.INK2, ha="right")
ax.set_xlabel("内積の絶対値 $|\\langle\\psi|\\phi\\rangle|$"); ax.set_ylabel("成功確率の最大値")
ax.set_xlim(0, 1); ax.set_ylim(0.45, 1.06)
ax.legend(loc="lower left", fontsize=8.5)
bs.save(fig, "fig-10-discrimination")
