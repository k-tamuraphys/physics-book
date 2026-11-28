"""図7.x: ベル実験の年表。どの抜け穴を閉じたかで色分けする。"""
import bookstyle as bs

exps = [
    (1972, "フリードマン–クラウザー\n（光子、原子カスケード）", "none", 1.0),
    (1982, "アスペら（設定を\n準周期的に切替）", "loc", -1.0),
    (1998, "ヴァイスら\n（光子、400 m）", "loc", 1.0),
    (2001, "ロウら（イオン、\n検出効率 約 98%）", "det", -1.0),
    (2015, "ヘンセンら（NV 中心、1.3 km）\nジュスティーナら・シャルムら（光子）", "both", 2.15),
    (2017, "ローゼンフェルトら\n（原子、398 m）", "both", -2.15),
    (2018, "天体の光で設定を選ぶ実験\nBIG Bell Test", "choice", 1.0),
    (2023, "シュトルツら\n（超伝導回路、30 m）", "both", -1.0),
]
col = {"none": bs.MUTED, "loc": bs.C["blue"], "det": bs.C["orange"], "both": bs.C["aqua"], "choice": bs.C["violet"]}
fig, ax = bs.diagram(6.6, 3.8, xlim=(1964, 2033), ylim=(-4.3, 3.4))
ax.set_aspect("auto")
ax.plot([1967, 2030], [0, 0], color=bs.INK2, lw=1.4)
for yr in range(1970, 2030, 10):
    ax.plot([yr, yr], [-0.08, 0.08], color=bs.INK2, lw=1)
    ax.text(yr, -0.22, str(yr), ha="center", va="top", color=bs.MUTED, fontsize=8)
for yr, lab, kind, y in exps:
    ax.plot([yr, yr], [0, y * 0.88], color=bs.GRID, lw=1, zorder=1)
    ax.plot(yr, 0, "o", color=col[kind], ms=9, mec="white", mew=1.5, zorder=5)
    ax.text(yr, y, lab, ha="center", va="bottom" if y > 0 else "top", color=bs.INK, fontsize=7.6)
items = [("抜け穴を閉じていない", "none"), ("局所性（アスペは部分的）", "loc"), ("検出",  "det"),
         ("検出と局所性を同時に", "both"), ("選択の自由の源を過去へ", "choice")]
xs = [1966, 1985, 2009, 1966, 1985]
for k, (lab, kind) in enumerate(items):
    y = -3.65 - 0.45 * (k // 3)
    ax.plot(xs[k], y, "o", color=col[kind], ms=7, mec="white", mew=1.2)
    ax.text(xs[k] + 0.9, y, lab, va="center", color=bs.INK2, fontsize=7.6)
bs.save(fig, "fig-07-experiment-timeline")
