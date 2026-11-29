"""図: 量子ビットの射影への確率の割り当て。ボルンの規則と、射影だけなら許される別の割り当て。

左：測定の方向 n と m のなす角 Θ の関数として、ボルンの規則 (1+cosΘ)/2 と
    別の割り当て (1+cos^3Θ)/2 を描く。どちらも Θ と 180°-Θ の値の和が 1 になる。
右：互いに 120° をなす 3 方向の測定（要素 (2/3)P_k）で、3 つの結果の確率の和を比べる。
    ボルンの規則では 1、別の割り当てでは 5/4 になる。
"""
import numpy as np
import bookstyle as bs

fig, (ax1, ax2) = bs.plt.subplots(1, 2, figsize=(6.4, 3.3), gridspec_kw={"width_ratios": [1.45, 1]})

# --- 左：二つの割り当て ---
deg = np.linspace(0, 180, 361)
c = np.cos(np.radians(deg))
born = 0.5 * (1 + c)
cubic = 0.5 * (1 + c**3)
ax1.plot(deg, born, color=bs.C["blue"], label="ボルンの規則 $\\frac{1}{2}(1+\\cos\\Theta)$")
ax1.plot(deg, cubic, color=bs.C["orange"], ls="--", label="別の割り当て $\\frac{1}{2}(1+\\cos^3\\Theta)$")
for t in (0, 120):
    ct = np.cos(np.radians(t))
    ax1.plot([t], [0.5 * (1 + ct**3)], "s", color=bs.C["orange"], ms=9, zorder=5)
    ax1.plot([t], [0.5 * (1 + ct)], "o", color=bs.C["blue"], ms=6, zorder=6)
ax1.annotate("$7/16$", xy=(120, 7 / 16), xytext=(133, 0.60), fontsize=9, color=bs.INK,
             arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax1.annotate("$1/4$", xy=(120, 0.25), xytext=(96, 0.10), fontsize=9, color=bs.INK,
             arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax1.set_xticks([0, 60, 120, 180])
ax1.set_xlabel("測定の方向 $\\mathbf{n}$ と $\\mathbf{m}$ のなす角 $\\Theta$（度）")
ax1.set_ylabel("上向きに割り当てる確率")
ax1.set_ylim(0, 1.05)
ax1.set_xlim(-4, 184)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.24), fontsize=8.5, labelcolor=bs.INK)

# --- 右：120° ずつ離れた 3 方向での確率の和 ---
labels = ["ボルンの\n規則", "別の\n割り当て"]
parts = [
    [2 / 3 * 1.0, 2 / 3 * 0.25, 2 / 3 * 0.25],
    [2 / 3 * 1.0, 2 / 3 * 7 / 16, 2 / 3 * 7 / 16],
]
cols = [bs.C["blue"], bs.C["orange"]]
alphas = [1.0, 0.6, 0.35]
for x, (ps, col) in enumerate(zip(parts, cols)):
    bottom = 0.0
    for p, al in zip(ps, alphas):
        ax2.bar([x], [p], bottom=bottom, width=0.55, color=col, alpha=al, edgecolor="white", lw=1.5)
        bottom += p
    ax2.text(x, bottom + 0.03, "和 $=1$" if x == 0 else "和 $=5/4$", ha="center", va="bottom",
             fontsize=10, color=bs.INK)
ax2.axhline(1.0, color=bs.INK2, lw=1.0, ls=":")
ax2.set_xticks([0, 1])
ax2.set_xticklabels(labels, fontsize=9)
ax2.set_xlim(-0.6, 1.6)
ax2.set_ylim(0, 1.5)
ax2.set_yticks([0, 0.5, 1.0, 1.5])
ax2.set_ylabel("3 つの結果の確率の和")
ax2.grid(axis="x", visible=False)
ax2.set_title("120° ずつ離れた 3 方向の測定", fontsize=9.5)
fig.tight_layout()
bs.save(fig, "fig-11-born-derivation")
