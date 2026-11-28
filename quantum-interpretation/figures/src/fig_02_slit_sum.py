"""第2章：二重スリット。片方ずつ通れるようにしたときの分布、その和（素朴な説明の予言）、
両方を通れるときの干渉縞を重ねて描く（模式的な計算。checks/ch02_experiments.py と同じ式）。

片側だけのときの分布 P_L(y), P_R(y) は中心が ±a にずれたガウス型、
両方のときは (P_L + P_R + 2 sqrt(P_L P_R) cos(2π y / s)) / 2、
素朴な説明の予言は (P_L + P_R) / 2（各電子が確率 1/2 ずつ一方を通る）。
"""
import numpy as np

import bookstyle as bs

s, a, w = 1.0, 1.0, 3.0
y = np.linspace(-6, 6, 3000)
PL = np.exp(-((y + a) / w) ** 2)
PR = np.exp(-((y - a) / w) ** 2)
naive = (PL + PR) / 2
both = (PL + PR + 2 * np.sqrt(PL * PR) * np.cos(2 * np.pi * y / s)) / 2

fig, ax = bs.figure(width=6.2, height=3.4)
ax.plot(y, both, color=bs.C["blue"], label="両方を通れるとき（実験：干渉縞）")
ax.plot(y, naive, color=bs.C["orange"], label="素朴な説明の予言（片側ずつの分布の和）")
ax.plot(y, PL / 2, color=bs.C["aqua"], lw=1.2, ls="--", label="左側だけを通れるとき（×1/2）")
ax.plot(y, PR / 2, color=bs.C["yellow"], lw=1.2, ls="--", label="右側だけを通れるとき（×1/2）")
yd = 0.5
ax.axvline(yd, color=bs.MUTED, lw=0.8, ls=":")
ax.annotate("暗い縞の位置：\n素朴な説明では電子が来るが、\n実験ではほとんど来ない",
            xy=(yd, 0.02), xytext=(2.3, 1.55), fontsize=8, color=bs.INK2,
            arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=0.9))
ax.set_xlim(-6, 6)
ax.set_ylim(0, 2.25)
ax.set_xlabel("スクリーン上の位置 $y$（単位：縞の間隔）")
ax.set_ylabel("到着の確率密度（相対値）")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=8, ncol=2)
bs.save(fig, "fig-02-slit-sum")
