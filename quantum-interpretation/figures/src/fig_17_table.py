"""第17章：解釈の比較表の静止図（HTML 版では interpretation-table に置き換わる）。

セルの内容は fig_17_table_data.json から読む（表の本文・インタラクティブ図と共通のデータ）。
"""
import json
import os
import unicodedata

import matplotlib.patches as mp

import bookstyle as bs

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "fig_17_table_data.json"), encoding="utf-8") as f:
    D = json.load(f)

cols, rows, cells = D["columns"], D["rows"], D["cells"]
LW, CW, HH, RH = 1.45, 0.92, 0.62, 0.74  # 行名の幅、セルの幅、見出しの高さ、行の高さ（任意単位）
W = LW + CW * len(cols)
H = HH + RH * len(rows)
fig, ax = bs.diagram(width=7.6, height=7.6 * (H + 0.72) / W, xlim=(0, W), ylim=(-H - 0.7, 0.02))

# 列の見出しの帯（三つの表に対応する列のまとまりを薄い色で区別する）
groups = [(0, 4, "基本の立場"), (4, 8, "不可能性定理・友人との関係"), (8, 11, "測定の扱いと課題")]
for a, b, _ in groups:
    ax.add_patch(mp.Rectangle((LW + CW * a, -HH), CW * (b - a), HH, fc=bs.FILL_GRAY, ec="none"))


def wrap(s, width):
    """表示幅（全角 2、半角 1）が width を超えないように折り返す。"""
    lines, cur, w = [], "", 0
    for ch in s:
        cw = 2 if unicodedata.east_asian_width(ch) in "WFA" else 1
        if w + cw > width and cur and ch not in "）)。、・":  # 閉じ括弧・句読点は行頭に置かない
            lines.append(cur.rstrip())
            cur, w = "", 0
            if ch == " ":
                continue
        cur += ch
        w += cw
    if cur:
        lines.append(cur)
    return "\n".join(lines)


for j, c in enumerate(cols):
    ax.text(LW + CW * (j + 0.5), -HH / 2, wrap(c["short"], 10), ha="center", va="center",
            fontsize=6.0, color=bs.INK, weight="bold", linespacing=1.1)

for i, r in enumerate(rows):
    y = -HH - RH * (i + 1)
    if i % 2 == 1:
        ax.add_patch(mp.Rectangle((0, y), W, RH, fc="#f7f7f5", ec="none"))
    ax.text(0.06, y + RH / 2, wrap(r["short"], 14), ha="left", va="center", fontsize=6.2,
            color=bs.INK, weight="bold", linespacing=1.1)
    for j, c in enumerate(cols):
        s = cells[r["id"]][c["id"]]["short"]
        # キャプションで読み取ってほしい二点を淡い色で強調する：
        # 予言が異なる唯一の行と、局所的友好性で (A) を捨てる立場
        if (c["id"] == "prediction" and s.startswith("異なる")) or (c["id"] == "lf" and s.startswith("(A)")):
            fc = bs.FILL_ORANGE if c["id"] == "prediction" else bs.FILL_BLUE
            ax.add_patch(mp.Rectangle((LW + CW * j + 0.02, y + 0.02), CW - 0.04, RH - 0.04, fc=fc, ec="none"))
        ax.text(LW + CW * (j + 0.5), y + RH / 2, wrap(s, 11), ha="center", va="center",
                fontsize=5.3, color=bs.INK2 if s == "—" else bs.INK, linespacing=1.1)

# 罫線
ax.plot([0, W], [-HH, -HH], color=bs.MUTED, lw=0.8)
ax.plot([0, W], [-H, -H], color=bs.MUTED, lw=0.8)
for j in range(len(cols) + 1):
    x = LW + CW * j
    lw = 0.8 if j in (0, 4, 8, 11) else 0.3
    ax.plot([x, x], [0, -H], color=bs.MUTED if lw > 0.5 else bs.GRID, lw=lw)
for i in range(1, len(rows)):
    y = -HH - RH * i
    ax.plot([0, W], [y, y], color=bs.GRID, lw=0.3)

ax.text(0.06, -H - 0.36, "† 客観的収縮理論は解釈ではなく、予言の異なる別の理論。　— 本書で扱っていない項目。\n"
        "橙：標準的な量子力学と予言が異なる立場。　青：局所的友好性の定理で (A) を捨てる立場。",
        fontsize=5.8, color=bs.INK2, va="center", linespacing=1.4)
bs.save(fig, "fig-17-table")
