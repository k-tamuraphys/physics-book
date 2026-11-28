"""図8.x: 2 次元と 3 次元での、一つのベクトルを含む正規直交基底の違い。

(a) 2 次元：ベクトル u に直交する単位ベクトルは（符号を除いて）一つしかなく、u を含む基底は一つに決まる。
(b) 3 次元：u=(1,0,0) を共有する二つの正規直交基底
    {(1,0,0),(0,1,0),(0,0,1)} と {(1,0,0),(0,1,1)/√2,(0,1,-1)/√2}。
    残りの 2 本どうしは直交しないので、二つの基底による測定は両立しない。
"""
import numpy as np
import bookstyle as bs
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.6, 3.3), gridspec_kw={"width_ratios": [1, 1.35]})
for ax in (ax1, ax2):
    ax.set_aspect("equal")
    ax.axis("off")


def arrow(ax, p, color, ls="-", lab=None, off=(0, 0), fs=9):
    ax.annotate("", xy=p, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=color, lw=2.0, ls=ls))
    if lab:
        ax.text(p[0] * 1.12 + off[0], p[1] * 1.12 + off[1], lab, color=bs.INK, fontsize=fs, ha="center",
                va="center")


# (a) 2 次元
ax1.set_xlim(-1.3, 1.4)
ax1.set_ylim(-1.35, 1.35)
t = np.radians(30)
arrow(ax1, (np.cos(t), np.sin(t)), bs.INK, lab=r"$|u\rangle$", off=(0.08, 0.02))
arrow(ax1, (-np.sin(t), np.cos(t)), bs.INK, ls="--", lab=r"$|u^\perp\rangle$", off=(-0.08, 0.05))
ax1.text(0.05, -1.05, "(a) 2 次元：$|u\\rangle$ に直交する\n向きは一つだけ。基底は一つ", ha="center",
         va="center", color=bs.INK, fontsize=8.5, linespacing=1.3)

# (b) 3 次元（斜投影）：x=(1,0,0) を上向き、y を右下、z を左下に描く
ax2.set_xlim(-1.45, 1.6)
ax2.set_ylim(-1.35, 1.35)
P = np.array([[0.0, 1.0], [0.92, -0.42], [-0.92, -0.42]])  # e1, e2, e3 の投影


def proj(v):
    v = np.asarray(v, float)
    return v @ P


tt = np.linspace(0, 2 * np.pi, 200)
circ = np.array([proj([0, np.cos(a), np.sin(a)]) for a in tt])
ax2.plot(circ[:, 0], circ[:, 1], color=bs.GRID, lw=1.0)
ax2.text(-1.25, 0.25, "$|u\\rangle$ に垂直な\n平面", color=bs.INK2, fontsize=7.5, ha="center")
arrow(ax2, proj([1, 0, 0]), bs.INK, lab=r"$|u\rangle=(1,0,0)$", off=(0.0, 0.05), fs=8.5)
arrow(ax2, proj([0, 1, 0]), bs.C["blue"], lab=r"$(0,1,0)$", off=(0.12, -0.05), fs=8)
arrow(ax2, proj([0, 0, 1]), bs.C["blue"], lab=r"$(0,0,1)$", off=(-0.12, -0.05), fs=8)
r = 1 / np.sqrt(2)
arrow(ax2, proj([0, r, r]), bs.C["orange"], ls="--", lab=r"$(0,1,1)/\sqrt{2}$", off=(0.0, -0.13), fs=8)
arrow(ax2, proj([0, r, -r]), bs.C["orange"], ls="--", lab=r"$(0,1,-1)/\sqrt{2}$", off=(0.35, 0.1), fs=8)
ax2.text(0.1, -1.18, "(b) 3 次元：$|u\\rangle$ を共有する基底が無数にある\n青（実線）の基底と橙（破線）の基底は両立しない",
         ha="center", va="center", color=bs.INK, fontsize=8.5, linespacing=1.3)
bs.save(fig, "fig-08-bases")
