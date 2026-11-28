"""図15: GRW の局在化。(a) 局在化の前の波動関数（2 つの位置の重ね合わせ、重み 0.7 と 0.3）と、
局在化関数 L_c（幅 r_C）。(b) 局在化の中心 c の確率密度。(c) c が左の波束の位置に選ばれた後の波動関数。
長さの単位は r_C。検算は checks/ch15_collapse_everett.py。
"""
import numpy as np
import bookstyle as bs

r, w, D = 1.0, 0.25, 6.0
a, b = -D / 2, D / 2
x = np.linspace(-7, 7, 2000)
phi = lambda xx, c: (2 * np.pi * w**2) ** -0.25 * np.exp(-(xx - c) ** 2 / (4 * w**2))
L = lambda xx, c: (np.pi * r**2) ** -0.25 * np.exp(-(xx - c) ** 2 / (2 * r**2))
al, be = np.sqrt(0.7), np.sqrt(0.3)
psi = al * phi(x, a) + be * phi(x, b)
var = (r**2 + 2 * w**2) / 2
G = lambda u: np.exp(-u**2 / (2 * var)) / np.sqrt(2 * np.pi * var)
pc = 0.7 * G(x - a) + 0.3 * G(x - b)
after = L(x, a) * psi
after /= np.sqrt(np.sum(abs(after) ** 2) * (x[1] - x[0]))

fig, axes = bs.plt.subplots(1, 3, figsize=(6.6, 2.6), sharex=True)
ax = axes[0]
ax.plot(x, abs(psi) ** 2, color=bs.C["blue"], label="$|\\psi(x)|^2$")
Lsc = L(x, a) / L(a, a) * 1.0
ax.plot(x, Lsc, color=bs.C["orange"], ls="--", lw=1.6, label="$L_c(x)$（$c$ は左）")
ax.set_title("(a) 局在化の前", fontsize=9.5)
ax.text(0.9, 0.06, r"$D=6r_{\mathrm{C}}$" "\n" r"$w=0.25r_{\mathrm{C}}$", ha="center", va="bottom", fontsize=7.5, color=bs.INK2)
ax.set_ylim(0, 1.25)
ax.text(a, 1.13, "重み 0.7", ha="center", fontsize=8, color=bs.INK2)
ax.text(b, 0.55, "重み 0.3", ha="center", fontsize=8, color=bs.INK2)
ax.legend(loc="upper right", fontsize=7, handlelength=1.4, bbox_to_anchor=(1.05, 0.93))
ax = axes[1]
ax.fill_between(x, pc, color=bs.FILL_BLUE)
ax.plot(x, pc, color=bs.C["blue"])
ax.set_title("(b) 中心 $c$ の確率密度", fontsize=9.5)
ax.text(a, 0.4, "面積 0.7", ha="center", fontsize=8, color=bs.INK)
ax.text(b, 0.19, "面積 0.3", ha="center", fontsize=8, color=bs.INK)
ax.set_ylim(0, 0.5)
ax = axes[2]
ax.plot(x, abs(after) ** 2, color=bs.C["blue"])
ax.set_title("(c) $c$ が左に選ばれた後", fontsize=9.5)
ax.text(b, 0.25, r"右の成分の確率は" "\n" r"左の約 $5\times10^{-15}$ 倍" "\n" r"（図では見えない）", ha="center", fontsize=7.5, color=bs.INK2)
ax.set_ylim(0, 1.8)
for ax in axes:
    ax.set_xlabel("位置 $x$（単位 $r_{\\mathrm{C}}$）")
    ax.set_xticks([-6, -3, 0, 3, 6])
fig.tight_layout()
bs.save(fig, "fig-15-grw")
# 右の成分の確率の比（本文・キャプションの確認用）
right = np.sum(abs(after[x > 0]) ** 2) / np.sum(abs(after[x < 0]) ** 2)
print("右/左 の確率比:", right)
