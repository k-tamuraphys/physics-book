"""図10.x: 2 値エントロピー h(p) = -p log p - (1-p) log(1-p)（底 2）。"""
import numpy as np
import bookstyle as bs

p = np.linspace(1e-6, 1 - 1e-6, 801)
h = -p * np.log2(p) - (1 - p) * np.log2(1 - p)
fig, ax = bs.figure(5.6, 3.3)
ax.plot(p, h, color=bs.C["blue"])
for q, lab, dx in ((0.5, "公平なコイン：1 ビット", 0.03), (0.9, "表が 0.9：0.469 ビット", -0.02), (0.99, "0.99：0.081 ビット", -0.02)):
    hv = -q * np.log2(q) - (1 - q) * np.log2(1 - q)
    ax.plot(q, hv, "o", color=bs.C["orange"], ms=7, zorder=5)
    ax.annotate(lab, xy=(q, hv), xytext=(q + dx - (0.33 if q > 0.6 else 0), hv + (0.08 if q == 0.5 else 0.12)),
                fontsize=9, color=bs.INK, arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.7))
ax.set_xlabel("表の確率 $p$"); ax.set_ylabel("$h(p)$ [ビット]")
ax.set_xlim(0, 1); ax.set_ylim(0, 1.15)
bs.save(fig, "fig-10-binary-entropy")
