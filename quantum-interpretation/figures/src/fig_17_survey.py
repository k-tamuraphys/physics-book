"""第17章：Nature 2025 の意識調査で「最も支持する解釈」として選ばれた立場（1 系列の横棒グラフ）。

人数は Nature が記事とともに公開した回答データ（1,101 人）による。割合は 1,101 人に対する百分率。
"""
import bookstyle as bs

N = 1101
items = [  # 表示名, 人数
    ("コペンハーゲン解釈", 397),
    ("認識論的・情報論的な立場", 183),
    ("多世界解釈・無矛盾歴史（一つの選択肢）", 165),
    ("その他（自由記述）", 112),
    ("ボーム力学", 73),
    ("自発的収縮（客観的収縮理論）", 41),
    ("どれでもない・不明＊", 41),
    ("関係的量子力学", 39),
    ("解釈は不要（黙って計算せよ）＊", 18),
    ("超決定論", 16),
    ("逆向きの因果", 10),
    ("QBism＊", 6),
]
labels = [a for a, _ in items][::-1]
vals = [100 * b / N for _, b in items][::-1]
counts = [b for _, b in items][::-1]

fig, ax = bs.figure(width=6.0, height=3.9)
y = range(len(items))
ax.barh(y, vals, color=bs.C["blue"], height=0.62)
for yi, v, n in zip(y, vals, counts):
    ax.text(v + 0.5, yi, f"{v:.1f}%（{n} 人）", va="center", fontsize=8, color=bs.INK)
ax.set_yticks(list(y))
ax.set_yticklabels(labels, fontsize=8.5, color=bs.INK)
ax.set_xlim(0, 46)
ax.set_xlabel("1,101 人の回答者に対する割合（%）")
ax.grid(axis="y", visible=False)
ax.tick_params(axis="y", length=0)
bs.save(fig, "fig-17-survey")
