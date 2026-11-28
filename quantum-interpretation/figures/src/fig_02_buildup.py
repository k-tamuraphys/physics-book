"""第2章：電子が 1 個ずつ到着して干渉縞が現れる様子（シミュレーション）。

到着位置 x は強度 I(x) ∝ cos^2(π x / s)·exp(-(x/w)^2) に従う乱数（checks/ch02_experiments.py と同じ分布）、
縦方向 y は一様乱数。実験データではない。
"""
import numpy as np
import matplotlib.pyplot as plt

import bookstyle as bs

rng = np.random.default_rng(1989)
s, w = 1.0, 4.0


def sample(n):
    out = []
    while len(out) < n:
        x = rng.uniform(-8, 8, 4 * n)
        u = rng.uniform(0, 1, 4 * n)
        keep = x[u < np.cos(np.pi * x / s) ** 2 * np.exp(-(x / w) ** 2)]
        out.extend(keep.tolist())
    return np.array(out[:n])


Ns = [10, 100, 1000, 10000]
xs_all = sample(Ns[-1])
ys_all = rng.uniform(0, 1, Ns[-1])
fig, axes = plt.subplots(1, 4, figsize=(6.6, 2.6), sharey=True)
for ax, n in zip(axes, Ns):
    ms = {10: 9, 100: 5, 1000: 2.2, 10000: 0.8}[n]
    ax.scatter(xs_all[:n], ys_all[:n], s=ms, color=bs.INK, lw=0)
    ax.set_xlim(-7, 7)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_color(bs.MUTED)
    ax.set_title(f"N = {n:,}", fontsize=9.5)
fig.text(0.5, 0.02, "スクリーン上の位置（横方向）", ha="center", fontsize=9, color=bs.INK)
fig.subplots_adjust(wspace=0.08, bottom=0.12)
bs.save(fig, "fig-02-buildup")
