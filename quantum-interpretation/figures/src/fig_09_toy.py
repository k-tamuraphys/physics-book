"""図9.x: スペッケンズのトイモデル。4 つの存在的状態（2×2 のマス）と、知識均衡原理を満たす
最大知識の 6 状態、およびそれに対応させる量子ビットの 6 状態。"""
import bookstyle as bs
from matplotlib.patches import Rectangle

pos = {1: (0, 1), 2: (1, 1), 3: (0, 0), 4: (1, 0)}
states = [("z", {1, 2}, "$|0\\rangle$", "+z"), ("z", {3, 4}, "$|1\\rangle$", "-z"),
          ("x", {1, 3}, "$|+\\rangle$", "+x"), ("x", {2, 4}, "$|-\\rangle$", "-x"),
          ("y", {2, 3}, "$|{+i}\\rangle$", "+y"), ("y", {1, 4}, "$|{-i}\\rangle$", "-y")]
fig, axes = bs.plt.subplots(2, 4, figsize=(7.0, 3.9), gridspec_kw=dict(width_ratios=[1.15, 1, 1, 1]))
for ax in axes.flat:
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.3, 2.3); ax.set_ylim(-0.75, 2.35)


def grid(ax, S, color):
    for k, (i, j) in pos.items():
        on = k in S
        ax.add_patch(Rectangle((i, j), 1, 1, facecolor=color if on else "white", edgecolor=bs.INK2, lw=1.0,
                               alpha=0.55 if on else 1))
        ax.text(i + 0.5, j + 0.5, str(k), ha="center", va="center", fontsize=11, color=bs.INK)


# 左上：存在的状態の一覧、左下：完全な無知
grid(axes[0, 0], set(), bs.C["blue"])
axes[0, 0].text(1, 2.12, "4 つの存在的状態", ha="center", fontsize=9, color=bs.INK)
axes[0, 0].text(1, -0.45, "（1 個だけが実際の状態）", ha="center", fontsize=8, color=bs.INK2)
grid(axes[1, 0], {1, 2, 3, 4}, bs.C["yellow"])
axes[1, 0].text(1, 2.12, "1∨2∨3∨4", ha="center", fontsize=9, color=bs.INK)
axes[1, 0].text(1, -0.45, "完全な無知 ↔ $\\hat{I}/2$", ha="center", fontsize=8.5, color=bs.INK)
cols = {"z": bs.C["blue"], "x": bs.C["orange"], "y": bs.C["aqua"]}
for idx, (m, S, ket, d) in enumerate(states):
    col = {"z": 1, "x": 2, "y": 3}[m]
    row = idx % 2
    ax = axes[row, col]
    grid(ax, S, cols[m])
    a, b = sorted(S)
    ax.text(1, 2.12, f"{a}∨{b}", ha="center", fontsize=9, color=bs.INK)
    ax.text(1, -0.45, f"↔ {ket}（{d}）", ha="center", fontsize=9, color=bs.INK)
for col, m in ((1, "z"), (2, "x"), (3, "y")):
    axes[0, col].set_title(f"{m} 測定の 2 結果", fontsize=9.5, color=bs.INK2, pad=10)
fig.tight_layout(h_pad=0.6)
bs.save(fig, "fig-09-toy")
