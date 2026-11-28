"""図 fig-04-observable: 古典の物理量（相空間上の関数）と量子の物理量（基底と数値の組）の対比。"""
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.6))

# --- 古典 ---
q = np.linspace(-2, 2, 200)
Q, Pm = np.meshgrid(q, q)
A = 0.5 * (Pm**2 + Q**2)
cs = a1.contour(Q, Pm, A, levels=[0.25, 0.75, 1.25, 1.75], colors=[bs.MUTED], linewidths=0.9)
a1.clabel(cs, fmt=lambda v: f"{v:.2f}", fontsize=7.5, colors=bs.INK2)
pt = (0.9, float(np.sqrt(1.5 - 0.81)))   # A = 0.75 の等高線上の点
a1.plot(*pt, "o", color=bs.C["blue"], ms=8, zorder=5)
Aval = 0.5 * (pt[0] ** 2 + pt[1] ** 2)
a1.annotate(rf"状態 $(q,p)$：$A={Aval:.2f}$", xy=pt, xytext=(0.35, 1.6), fontsize=9.5, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
a1.text(0.0, -2.55, "値 $A(q,p)$ が状態から一つに決まる\n（すべての物理量が同時に）", ha="center",
        va="top", fontsize=9, color=bs.INK)
a1.set_xlabel("$q$")
a1.set_ylabel("$p$")
a1.set_title("古典：物理量＝相空間上の関数 $A(q,p)$", fontsize=10)
a1.set_aspect("equal")
a1.set_xlim(-2, 2)
a1.set_ylim(-2, 2)
a1.set_xticks([])
a1.set_yticks([])

# --- 量子 ---
a2.set_xlim(-1.5, 1.7)
a2.set_ylim(-1.45, 1.6)
a2.set_aspect("equal")
a2.axis("off")
ang = np.radians(25)
e1 = np.array([np.cos(ang), np.sin(ang)])
e2 = np.array([-np.sin(ang), np.cos(ang)])
for e, lab, val in ((e1, r"$|a_1\rangle$", r"値 $a_1$"), (e2, r"$|a_2\rangle$", r"値 $a_2$")):
    a2.annotate("", xy=e * 1.25, xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK, lw=1.6, mutation_scale=12))
    a2.text(*(e * 1.25 + np.array([0.12, 0.0]) + (np.array([0, 0.2]) if e[0] < 0 else np.array([0.1, 0.0]))), lab + "  " + val, ha="left" if e[0] > 0 else "center", va="center", fontsize=9.5, color=bs.INK)
psi_ang = np.radians(62)
psi = np.array([np.cos(psi_ang), np.sin(psi_ang)])
a2.annotate("", xy=psi, xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=bs.C["blue"], lw=2.0, mutation_scale=12))
a2.text(psi[0] - 0.05, psi[1] + 0.12, r"状態 $|\psi\rangle$", ha="center", fontsize=9.5, color=bs.INK)
for k, e in enumerate((e1, e2)):
    proj = (psi @ e) * e
    a2.plot([psi[0], proj[0]], [psi[1], proj[1]], color=bs.C["blue"], lw=0.9, ls=(0, (3, 2)))
    a2.plot(*proj, "o", color=bs.C["blue"], ms=4)
    pr = (psi @ e) ** 2
    off = np.array([0.05, -0.17]) if k == 0 else np.array([-0.12, -0.05])
    a2.text(*(proj + off), rf"確率 {pr:.2f}", ha="left" if k == 0 else "right", va="center",
            fontsize=8.5, color=bs.INK2)
a2.text(0.1, -0.75, r"$\hat{A}=a_1|a_1\rangle\langle a_1|+a_2|a_2\rangle\langle a_2|$", ha="center",
        fontsize=10, color=bs.INK)
a2.text(0.1, -1.15, r"結果 $a_j$ が確率 $|\langle a_j|\psi\rangle|^2$ で出る", ha="center", fontsize=9,
        color=bs.INK)
a2.set_title("量子：物理量＝基底（測定の仕方）と数値の組", fontsize=10)

fig.tight_layout()
bs.save(fig, "fig-04-observable")
