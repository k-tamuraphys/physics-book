"""図14.x: 切断を置ける範囲。

左：再合流実験での予言と、合流後の二つの位置状態の重なり γ。
右：記録を確定したものとして扱ってよい「時点」の模式図。横軸は時間。
    後で干渉させる自由度は、干渉が済むまで確定させてはならない（内側に入れておく）。
    後で干渉させない自由度は、いつ確定させてもよい。
"""
import numpy as np
import bookstyle as bs
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

fig = plt.figure(figsize=(7.4, 3.5))
ax = fig.add_axes([0.08, 0.16, 0.33, 0.70])
g = np.linspace(0, 1, 201)
ax.plot(g, (1 + g) / 2, color=bs.C["blue"], label="干渉が済むまで内側に入れる（正しい）")
ax.plot(g, 0.5 * np.ones_like(g), color=bs.C["orange"], ls=(0, (5, 2)),
        label="分かれた直後に位置を確定（誤り）")
ax.plot([1], [1], "o", color=bs.C["blue"])
ax.plot([0], [0.5], "o", color=bs.C["orange"])
ax.set_xlim(-0.02, 1.02)
ax.set_ylim(0.4, 1.12)
ax.set_xlabel("合流後の二つの位置状態の重なり γ")
ax.set_ylabel("最後の SG$z$ で +1 の確率")
ax.annotate("実験 4\n（完全な再合流）", xy=(1, 1), xytext=(0.62, 0.6), fontsize=8.3, color=bs.INK2,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax.annotate("経路が記録された\n（γ = 0）", xy=(0, 0.5), xytext=(0.2, 0.42), fontsize=8.3, color=bs.INK2,
            arrowprops=dict(arrowstyle="-", color=bs.MUTED, lw=0.8))
ax.legend(loc="upper left", fontsize=7.6, bbox_to_anchor=(-0.02, 1.18))

ax2 = fig.add_axes([0.46, 0.04, 0.54, 0.92])
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 7.5)
ax2.axis("off")
ax2.text(5.0, 7.05, "記録を確定したものとして扱ってよい時点", ha="center", fontsize=9.6, color=bs.INK)
ax2.add_patch(Rectangle((3.0, 6.5), 0.4, 0.25, fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.0))
ax2.text(3.5, 6.62, "内側", fontsize=7.6, color=bs.INK, va="center")
ax2.add_patch(Rectangle((4.3, 6.5), 0.4, 0.25, fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.0))
ax2.text(4.8, 6.62, "外側に出してよい", fontsize=7.6, color=bs.INK, va="center")

XA, XB = 0.3, 9.7       # 時間軸の範囲
T_SPLIT, T_INT = 2.6, 6.4  # 分かれる時点・干渉が済む時点
for t, lab in [(T_SPLIT, "分かれる"), (T_INT, "干渉が済む")]:
    ax2.plot([t, t], [1.5, 5.75], color=bs.MUTED, lw=1.0, ls=(0, (2, 2)), zorder=0)
    ax2.text(t, 5.85, lab, ha="center", va="bottom", fontsize=8.0, color=bs.INK2)

BH = 0.6
# 行 1：後で干渉させる自由度
y1 = 4.2
ax2.text(XA, y1 + BH + 0.12, "後で干渉させる自由度（例：再合流させる原子の位置）", fontsize=8.0,
         color=bs.INK, va="bottom", bbox=dict(fc="white", ec="none", pad=0.5), zorder=3)
ax2.add_patch(Rectangle((T_SPLIT, y1), T_INT - T_SPLIT, BH, fc=bs.FILL_BLUE, ec=bs.C["red"], lw=1.8))
ax2.text((T_SPLIT + T_INT) / 2, y1 + BH / 2, "内側に入れておく\n（確定させてはならない）", ha="center",
         va="center", fontsize=7.6, color=bs.INK, linespacing=1.05)
ax2.add_patch(Rectangle((T_INT, y1), XB - T_INT, BH, fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.0))
ax2.text((T_INT + XB) / 2, y1 + BH / 2, "確定させてよい\n（外側に出してよい）", ha="center", va="center", fontsize=7.6, color=bs.INK, linespacing=1.05)

# 行 2：後で干渉させない自由度
y2 = 2.3
ax2.text(XA, y2 + BH + 0.12, "後で干渉させない自由度（例：通常の SG の原子の位置、指針）", fontsize=8.0,
         color=bs.INK, va="bottom", bbox=dict(fc="white", ec="none", pad=0.5), zorder=3)
ax2.add_patch(Rectangle((T_SPLIT, y2), XB - T_SPLIT, BH, fc=bs.FILL_GRAY, ec=bs.MUTED, lw=1.0))
ax2.text((T_SPLIT + XB) / 2, y2 + BH / 2, "いつ確定させてもよい（予言は変わらない）", ha="center", va="center",
         fontsize=7.6, color=bs.INK)

ax2.annotate("", xy=(XB, 1.35), xytext=(XA, 1.35), arrowprops=dict(arrowstyle="->", color=bs.INK2, lw=1.0))
ax2.text(5.0, 1.15, "時間", ha="center", va="top", fontsize=8.0, color=bs.INK2)
ax2.text(5.0, 0.75, "デコヒーレンスを受けた自由度は、後でどんな操作をしても干渉しないので、\n下の行に入る（十分条件）",
         ha="center", va="top", fontsize=7.6, color=bs.INK2, linespacing=1.1)
bs.save(fig, "fig-14-cut-range")
