"""図13.2: デコヒーレンス因子 |r(t)| = |prod_k cos(2 g_k t/hbar)|。
g_k は g の 0.5〜1.5 倍の一様乱数（乱数の種 2024）。時間の単位は hbar/g。"""
import numpy as np
import bookstyle as bs

rng = np.random.default_rng(2024)
gs = {N: rng.uniform(0.5, 1.5, N) for N in [1, 5, 20, 100]}


def r(g, t):
    return np.prod(np.cos(2 * np.outer(t, g)), axis=1)


fig, (ax1, ax2) = bs.plt.subplots(1, 2, figsize=(6.6, 3.45), gridspec_kw={"width_ratios": [1, 1.15]})
t = np.linspace(0, 1.6, 1600)
cols = [bs.C["blue"], bs.C["orange"], bs.C["aqua"], bs.C["yellow"]]
for (N, g), col in zip(gs.items(), cols):
    ax1.plot(t, np.abs(r(g, t)), color=col, label=f"$N={N}$")
G = np.sqrt(2 * np.sum(gs[100] ** 2))
ax1.plot(t, np.exp(-(G * t) ** 2), color=bs.INK2, lw=1.2, ls="--", label="$e^{-\\Gamma^2t^2}$ ($N=100$)")
ax1.set_xlabel("時間 $t$（単位 $\\hbar/g$）")
ax1.set_ylabel("$|r(t)|$")
ax1.set_ylim(0, 1.05)
ax1.set_xlim(0, 1.6)
ax1.set_title("(a) 短い時間", fontsize=10, color=bs.INK)
ax1.legend(fontsize=7.5, loc="upper right", labelcolor=bs.INK)

t2 = np.linspace(0, 12, 24000)
ax2.semilogy(t2, np.abs(r(gs[5], t2)) + 1e-300, color=bs.C["orange"], lw=0.9, label="$N=5$（ランダムな $g_k$）")
ax2.semilogy(t2, np.abs(r(gs[20], t2)) + 1e-300, color=bs.C["aqua"], lw=1.0, label="$N=20$（ランダムな $g_k$）")
ax2.semilogy(t2, np.abs(np.cos(2 * t2)) ** 20 + 1e-300, color=bs.C["violet"], lw=1.0,
             label="$N=20$（すべて $g_k=g$）")
ax2.axhline(2 ** -10, color=bs.INK2, lw=1.0, ls=":")
# 点線のラベルは右端の余白に置き、曲線と重ねない
ax2.text(12.25, 2 ** -10, "2 乗平均の\n平方根\n$2^{-10}$", ha="left", va="center", fontsize=7.5,
         color=bs.INK2, clip_on=False)
ax2.set_ylim(1e-6, 2)
ax2.set_xlim(0, 12)
ax2.set_xlabel("時間 $t$（単位 $\\hbar/g$）")
ax2.set_ylabel("$|r(t)|$（対数目盛）")
ax2.set_title("(b) 長い時間", fontsize=10, color=bs.INK)
h, l = ax2.get_legend_handles_labels()
fig.tight_layout(rect=(0, 0.07, 0.97, 1))
fig.legend(h, l, fontsize=7.4, loc="lower right", bbox_to_anchor=(0.98, 0.0), ncol=3, labelcolor=bs.INK,
           frameon=False, columnspacing=1.0, handlelength=1.6)
bs.save(fig, "fig-13-factor")
for N, g in gs.items():
    GN = np.sqrt(2 * np.sum(g ** 2))
    print(N, "tau_D =", 1 / GN, "g1=", g[0] if N == 1 else "")
