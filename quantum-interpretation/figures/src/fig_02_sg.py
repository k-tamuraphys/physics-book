"""第2章：シュテルン–ゲルラッハ装置の模式図と、スクリーン上の分布（古典論の予想と実験結果）。"""
import numpy as np
import matplotlib.patches as mp

import bookstyle as bs

fig, ax = bs.diagram(width=6.6, height=3.6, xlim=(0, 18.6), ylim=(-0.2, 9.9))

yb = 5.6  # ビームの高さ

# ---- 炉
ax.add_patch(mp.FancyBboxPatch((0.2, yb - 0.8), 1.6, 1.6, boxstyle="round,pad=0.02,rounding_size=0.15",
                               fc=bs.FILL_ORANGE, ec=bs.MUTED, lw=0.8))
ax.text(1.0, yb, "炉", ha="center", va="center", fontsize=9.5, color=bs.INK)
ax.text(1.0, yb - 1.25, "銀原子が\n飛び出す", ha="center", va="top", fontsize=7.5, color=bs.INK2,
        linespacing=1.25)
# ---- スリット（2 枚）
for xs in (2.6, 3.4):
    ax.plot([xs, xs], [yb + 0.12, yb + 1.0], color=bs.INK2, lw=2.2)
    ax.plot([xs, xs], [yb - 1.0, yb - 0.12], color=bs.INK2, lw=2.2)
ax.text(3.0, yb + 1.25, "スリット", ha="center", va="bottom", fontsize=7.5, color=bs.INK2)

# ---- 磁石（側面図）：上が尖った極 N、下が溝のある極 S
xm0, xm1 = 4.6, 9.4
top = mp.Polygon([[xm0, yb + 2.4], [xm1, yb + 2.4], [xm1, yb + 0.7], [xm0, yb + 0.7]],
                 closed=True, fc=bs.FILL_BLUE, ec=bs.MUTED, lw=0.8)
bot = mp.Polygon([[xm0, yb - 2.4], [xm1, yb - 2.4], [xm1, yb - 0.9], [xm0, yb - 0.9]],
                 closed=True, fc=bs.FILL_GRAY, ec=bs.MUTED, lw=0.8)
ax.add_patch(top)
ax.add_patch(bot)
ax.text((xm0 + xm1) / 2, yb + 1.6, "N", ha="center", va="center", fontsize=11, color=bs.INK, weight="bold")
ax.text((xm0 + xm1) / 2, yb - 1.7, "S", ha="center", va="center", fontsize=11, color=bs.INK, weight="bold")
ax.text((xm0 + xm1) / 2, yb + 2.7, "不均一な磁場をつくる磁石", ha="center", va="bottom", fontsize=8.5,
        color=bs.INK)

# ---- ビーム：磁石の中で 2 本に分かれる
xs_ = np.linspace(3.4, 13.6, 300)
ax.plot([1.8, xm0], [yb, yb], color=bs.C["orange"], lw=2.2)


def path(sign):
    x = np.linspace(xm0, 13.6, 300)
    # 磁石の中は一定の力で放物線、出た後は直線
    y = np.where(x < xm1, yb + sign * 0.021 * (x - xm0) ** 2,
                 yb + sign * (0.021 * (xm1 - xm0) ** 2 + 0.042 * (xm1 - xm0) * (x - xm1)))
    return x, y


for sgn in (+1, -1):
    x, y = path(sgn)
    ax.plot(x, y, color=bs.C["orange"], lw=2.2)
y_up = path(+1)[1][-1]
y_dn = path(-1)[1][-1]

# ---- スクリーン
ax.plot([13.6, 13.6], [yb - 3.3, yb + 3.3], color=bs.INK2, lw=3)
ax.text(13.6, yb + 3.5, "スクリーン", ha="center", va="bottom", fontsize=8.5, color=bs.INK)
ax.text(13.9, y_up, "上の跡", ha="left", va="center", fontsize=8, color=bs.INK2)
ax.text(13.9, y_dn, "下の跡", ha="left", va="center", fontsize=8, color=bs.INK2)

# ---- 座標軸の向き
ax.annotate("", xy=(0.6, 9.4), xytext=(0.6, 8.0), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.1))
ax.annotate("", xy=(2.0, 8.0), xytext=(0.6, 8.0), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.1))
ax.text(0.85, 9.35, "$z$", fontsize=10, color=bs.INK, va="center")
ax.text(2.1, 8.0, "$y$", fontsize=10, color=bs.INK, va="center")
ax.text(1.3, 7.65, "進行方向", fontsize=7.5, color=bs.INK2, va="top", ha="center")

# ---- 磁石の断面（ビームの進行方向から見た図）
cx, cy = 7.0, 1.2
ax.text(cx - 1.8, cy + 0.0, "磁石の断面\n（進行方向から\n見た図）", ha="right", linespacing=1.2, va="center", fontsize=8, color=bs.INK2)
# 上の極：下向きに尖った楔
ax.add_patch(mp.Polygon([[cx - 1.5, cy + 1.25], [cx + 1.5, cy + 1.25], [cx + 0.2, cy + 0.35],
                         [cx - 0.2, cy + 0.35]], closed=True, fc=bs.FILL_BLUE, ec=bs.MUTED, lw=0.8))
# 下の極：溝つき
ax.add_patch(mp.Polygon([[cx - 1.5, cy - 1.15], [cx + 1.5, cy - 1.15], [cx + 1.5, cy - 0.35],
                         [cx + 0.55, cy - 0.35], [cx + 0.35, cy - 0.65], [cx - 0.35, cy - 0.65],
                         [cx - 0.55, cy - 0.35], [cx - 1.5, cy - 0.35]], closed=True,
                        fc=bs.FILL_GRAY, ec=bs.MUTED, lw=0.8))
ax.plot([cx], [cy - 0.1], "o", ms=4, color=bs.C["orange"])
ax.text(cx + 1.8, cy + 0.35, "上の尖った極に近いほど\n磁場が強い", ha="left", va="center", fontsize=7.5,
        color=bs.INK2, linespacing=1.25)

# ---- 右：スクリーン上の分布の比較
def screen(x0, title, kind):
    ax.add_patch(mp.Rectangle((x0, 0.3), 1.0, 3.2, fc=bs.SURFACE, ec=bs.MUTED, lw=0.8))
    ax.text(x0 + 0.5, 3.75, title, ha="center", va="bottom", fontsize=7.5, color=bs.INK, linespacing=1.2)
    if kind == "classical":
        ax.add_patch(mp.Rectangle((x0 + 0.3, 0.6), 0.4, 2.6, fc=bs.C["orange"], ec="none", alpha=0.55))
    else:
        for yc in (0.95, 2.85):
            ax.add_patch(mp.Ellipse((x0 + 0.5, yc), 0.42, 0.45, fc=bs.C["orange"], ec="none"))


screen(15.6, "古典論の\n予想", "classical")
screen(17.2, "実験\n結果", "observed")
ax.text(16.85, 4.75, "スクリーン上の跡", ha="center", va="bottom", fontsize=8, color=bs.INK)
bs.save(fig, "fig-02-sg")
