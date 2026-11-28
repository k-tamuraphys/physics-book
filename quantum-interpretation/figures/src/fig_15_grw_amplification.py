"""図15: GRW の増幅。位置が r_C 以上ずれた構成粒子が N 個あるとき、最初の局在化までの平均時間 1/(N λ_GRW)。
λ_GRW = 1e-16 s^-1（GRW の原案）。参考の点は質量（Da）を核子の数と見なした目安。
"""
import numpy as np
import bookstyle as bs

lam = 1e-16
N = np.logspace(0, 24, 200)
year = 365.25 * 24 * 3600
fig, ax = bs.figure(width=6.0, height=3.6)
ax.loglog(N, 1 / (N * lam), color=bs.C["blue"])
pts = [(1, "粒子 1 個"), (720, "C$_{60}$（720 Da）"), (1.7e5, "微粒子（170 kDa）"), (1e23, "巨視的な指針\n（$10^{23}$ 個）")]
for n_, lab in pts:
    ax.plot(n_, 1 / (n_ * lam), "o", color=bs.C["blue"], ms=6)
    off = (8, 4) if n_ < 1e20 else (-8, 10)
    ax.annotate(lab, (n_, 1 / (n_ * lam)), textcoords="offset points", xytext=off, fontsize=8.5, color=bs.INK,
                ha="left" if n_ < 1e20 else "right")
for val, lab in [(year * 1e8, "1 億年"), (year, "1 年"), (1.0, "1 秒"), (1e-3, "1 ミリ秒")]:
    ax.axhline(val, color=bs.MUTED, lw=0.8, ls=":")
    ax.text(1.5e24, val * 1.4, lab, fontsize=8, color=bs.INK2, ha="right", va="bottom")
ax.set_xlabel("位置が $r_{\\mathrm{C}}$ 以上ずれた構成粒子の数 $N$")
ax.set_ylabel("最初の局在化までの平均時間（秒）")
ax.set_xlim(0.5, 3e24)
ax.set_ylim(1e-9, 1e18)
ax.set_title("GRW の原案（$\\lambda_{\\mathrm{GRW}}=10^{-16}\\,\\mathrm{s^{-1}}$）での $1/(N\\lambda_{\\mathrm{GRW}})$", fontsize=10)
bs.save(fig, "fig-15-grw-amplification")
