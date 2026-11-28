"""図 fig-04-double-slit: 二重スリットの干渉縞。振幅を足した場合と確率を足した場合の比較。"""
import numpy as np
import bookstyle as bs

u = np.linspace(-3.2, 3.2, 2000)   # スクリーン上の位置 y を λL/d 単位で
ratio = 0.25                         # スリット幅 / スリット間隔
env = np.sinc(ratio * u) ** 2       # 1 つのスリットによる回折の包絡線（np.sinc(x)=sin(πx)/(πx)）
I_amp = 4 * env * np.cos(np.pi * u) ** 2   # |ψ1+ψ2|^2
I_prob = 2 * env                            # |ψ1|^2+|ψ2|^2
fig, ax = bs.figure(width=6.0, height=3.2)
ax.plot(u, I_amp, color=bs.C["blue"], label=r"振幅を足す：$|\psi_1+\psi_2|^2$（両方のスリットが開いている）")
ax.plot(u, I_prob, color=bs.C["orange"], label=r"確率を足す：$|\psi_1|^2+|\psi_2|^2$")
ax.annotate("", xy=(1, 4.35), xytext=(0, 4.35),
            arrowprops=dict(arrowstyle="<->", color=bs.INK2, lw=1.0, mutation_scale=8))
ax.text(0.5, 4.45, r"$\lambda L/d$", ha="center", va="bottom", fontsize=9.5, color=bs.INK)
ax.set_xlim(-3.2, 3.2)
ax.set_ylim(0, 5.0)
ax.set_xlabel(r"スクリーン上の位置 $y$（単位 $\lambda L/d$）")
ax.set_ylabel("検出の確率密度（相対値）")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=8.5)
bs.save(fig, "fig-04-double-slit")
