"""図15: 2 粒子の配位空間 (x1, x2) で見た GRW の増幅（例 ex:15-grw-two）。
(a) エンタングルした指針 α φa(x1)φa(x2) + β φb(x1)φb(x2)：粒子 1 の局在化（x1=c のまわりの縦の帯）は
一方の山だけを残し、粒子 2 も一緒に局在する。(b) 積状態 (α φa(x1) + β φb(x1)) χ(x2)：粒子 2 の局在化
（x2=c のまわりの横の帯）は二つの山を同じ割合で残し、粒子 1 の重ね合わせは壊れない。長さの単位は r_C。
"""
import numpy as np
import bookstyle as bs

r, w, D = 1.0, 0.35, 6.0
a, b = -D / 2, D / 2
x = np.linspace(-6, 6, 400)
X1, X2 = np.meshgrid(x, x, indexing="xy")
phi = lambda u, c: np.exp(-(u - c) ** 2 / (4 * w**2))
al2 = 0.7
ent = al2 * (phi(X1, a) * phi(X2, a)) ** 2 + (1 - al2) * (phi(X1, b) * phi(X2, b)) ** 2
prod = (al2 * phi(X1, a) ** 2 + (1 - al2) * phi(X1, b) ** 2) * phi(X2, 0) ** 2
fig, axes = bs.plt.subplots(1, 2, figsize=(6.6, 3.3))
for ax, Z, title in [(axes[0], ent, "(a) エンタングルした指針"), (axes[1], prod, "(b) 積状態（粒子 2 は一か所）")]:
    ax.contourf(X1, X2, Z / Z.max(), levels=[0.05, 0.3, 0.6, 1.01], colors=[bs.FILL_BLUE, "#9cc3f0", bs.C["blue"]])
    ax.set_aspect("equal")
    ax.set_xlim(-6, 6); ax.set_ylim(-6, 6)
    ax.set_xlabel("粒子 1 の位置 $x_1$（単位 $r_{\\mathrm{C}}$）")
    ax.set_title(title, fontsize=9.5)
    ax.grid(False)
axes[0].set_ylabel("粒子 2 の位置 $x_2$")
axes[0].axvspan(a - r, a + r, color=bs.C["orange"], alpha=0.22, lw=0)
axes[0].text(a + 1.3, 4.3, "粒子 1 の局在化\n（$c=a$）", ha="left", fontsize=8, color=bs.INK)
axes[0].text(a, a - 1.4, "残る", ha="center", fontsize=8.5, color=bs.INK)
axes[0].text(b, b - 1.4, "ほぼ消える", ha="center", fontsize=8.5, color=bs.INK)
axes[1].axhspan(-r, r, color=bs.C["orange"], alpha=0.22, lw=0)
axes[1].text(0, 1.5, "粒子 2 の局在化（$c=0$）", ha="center", fontsize=8, color=bs.INK)
axes[1].text(a, -1.9, "残る", ha="center", fontsize=8.5, color=bs.INK)
axes[1].text(b, -1.9, "残る", ha="center", fontsize=8.5, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-15-grw-two")
