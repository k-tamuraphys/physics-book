"""序章：本書の地図。部と章の依存関係、各章が答える到達目標（①〜⑦）。"""
import matplotlib.patches as mp

import bookstyle as bs

W, Y0, Y1 = 16.0, -3.2, 19.2
fig, ax = bs.diagram(width=6.6, height=6.6 * (Y1 - Y0) / W, xlim=(0, W), ylim=(Y0, Y1))

CIRC = "①②③④⑤⑥⑦"


def goals(gs):
    if gs == "all":
        return "全目標"
    return "".join(CIRC[g - 1] for g in gs)


def chap(x, y, w, h, num, title, gs, fs=8.0):
    ax.add_patch(mp.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                   fc=bs.SURFACE, ec=bs.MUTED, lw=0.8))
    ax.text(x + 0.15, y + h - 0.27, num, fontsize=7, color=bs.INK2, va="center")
    ax.text(x + w - 0.12, y + h - 0.27, goals(gs), fontsize=7, color=bs.INK2, va="center", ha="right")
    ax.text(x + w / 2, y + (h - 0.45) / 2, title, fontsize=fs, color=bs.INK, va="center", ha="center",
            linespacing=1.2)
    return x, y, w, h


def arrow(p, q):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.1, shrinkA=0, shrinkB=0))


def line(xs, ys):
    ax.plot(xs, ys, color=bs.INK2, lw=1.1, solid_capstyle="butt")


def band(x, y_top, w, h, label, sub=None, dx=0.25):
    ax.add_patch(mp.FancyBboxPatch((x, y_top - h), w, h, boxstyle="round,pad=0.02,rounding_size=0.2",
                                   fc=bs.FILL_GRAY, ec="none"))
    ax.text(x + dx, y_top - 0.38, label, fontsize=9, color=bs.INK, weight="bold", va="center")
    if sub:
        ax.text(x + dx, y_top - 0.92, sub, fontsize=7.5, color=bs.INK2, va="center")


# ---- 序章
band(0.2, 19.0, 15.6, 2.3, "序章")
chap(5.6, 16.95, 4.8, 1.4, "序章", "本書の問いと地図", "all")

# ---- 第I部
band(0.2, 16.2, 15.6, 2.3, "第I部　古典的世界観", "前提を言葉にする")
chap(4.6, 14.15, 6.8, 1.4, "第1章", "古典力学の状態・物理量・測定・確率\n→ 本書の対照軸 C1〜C5", [3, 4, 5])
arrow((8.0, 16.95), (8.0, 15.55))

# ---- 第II部
band(0.2, 13.4, 15.6, 2.3, "第II部　量子力学の形式（第II部・第III部では測定装置を「箱」として扱う）", dx=0.9)
y2, h2, w2 = 11.35, 1.4, 2.8
xs2 = [0.4 + k * (w2 + 0.3) for k in range(5)]
t2 = [("第2章", "素朴な古典的説明\nが行き詰まる実験", [3]),
      ("第3章", "量子状態と\n測定の規則", [3, 4]),
      ("第4章", "物理量とは何か", [5]),
      ("第5章", "混合状態と\n密度演算子", [2, 3]),
      ("第6章", "複合系と\nエンタングルメント", [2, 3])]
for x, (n, t, g) in zip(xs2, t2):
    chap(x, y2, w2, h2, n, t, g, fs=7.1)
for x in xs2[:-1]:
    arrow((x + w2, y2 + 0.5), (x + w2 + 0.3, y2 + 0.5))
# 第1章 → 第2章（帯の間の通路を通す）
line([8.0, 8.0], [14.15, 13.65])
line([8.0, 0.75], [13.65, 13.65])
arrow((0.75, 13.65), (0.75, y2 + h2))

# ---- 第III部と第IV部（第6章のあと並行して読める）
yt = 10.25
band(0.2, yt, 9.4, 5.5, "第III部　古典的な説明の限界", "問い：測定の前から値が決まっているのでは？")
band(9.8, yt, 6.0, 5.5, "第IV部　測定とは何か", "測定装置という箱を開ける")
w3, h3 = 4.4, 1.4
c7 = chap(0.45, 7.45, w3, h3, "第7章", "EPR の議論とベルの定理", [3])
c8 = chap(5.0, 7.45, w3, h3, "第8章", "文脈依存性\nコッヘン–シュペッカーの定理", [5], fs=7.2)
c9 = chap(0.45, 5.75, w3, h3, "第9章", "量子状態は実在か知識か\n（PBR 定理）", [3])
c10 = chap(5.0, 5.75, w3, h3, "第10章", "情報理論から見た量子力学", [2, 3])
w4, h4 = 5.5, 1.05
c11 = chap(10.05, 7.9, w4, h4, "第11章", "測定過程とハイゼンベルク切断", [4, 7])
c12 = chap(10.05, 6.6, w4, h4, "第12章", "観測問題", [1])
c13 = chap(10.05, 5.3, w4, h4, "第13章", "デコヒーレンス", [1, 4])
# 第III部の中の順序：第7章 → 第8章 → 第9章 → 第10章
arrow((c7[0] + w3, 8.0), (c8[0], 8.0))
arrow((c8[0] + 0.5, c8[1]), (c9[0] + w3 - 0.4, c9[1] + h3))
arrow((c9[0] + w3, 6.3), (c10[0], 6.3))
arrow((12.8, 7.9), (12.8, 7.65))
arrow((12.8, 6.6), (12.8, 6.35))
# 第6章 → 第III部・第IV部
x6 = xs2[4] + w2 / 2
line([x6, x6], [y2, 10.6])
line([4.9, x6], [10.6, 10.6])
arrow((4.9, 10.6), (4.9, yt))
arrow((x6, 10.6), (x6, yt))

# ---- 第V部
yv = 4.2
band(0.2, yv, 15.6, 2.3, "第V部　解釈", None)
ax.text(8.0, yv - 0.38, "（第III部・第IV部の結果をすべて使う）", fontsize=7.5, color=bs.INK2,
        va="center", ha="center")
w5, h5 = 4.9, 1.4
chap(0.45, 2.15, w5, h5, "第14章", "コペンハーゲン解釈", [6, 7])
chap(5.55, 2.15, w5, h5, "第15章", "実在論的な解釈\n多世界・ボーム力学・客観的収縮", [1], fs=7.2)
chap(10.65, 2.15, w5, h5, "第16章", "認識論的・関係論的な解釈と\n拡張されたウィグナーの友人", [1, 6], fs=7.2)
arrow((4.9, 4.75), (4.9, yv))
arrow((12.8, 4.75), (12.8, yv))

# ---- 第17章
chap(5.1, 0.05, 5.8, 1.3, "第17章", "総括 — 合意と論争の地図", "all")
arrow((8.0, 1.9), (8.0, 1.35))

# ---- 到達目標の凡例
leg = ["① 観測問題とは何か", "② 量子情報は古典的な情報と何が違うか", "③ 量子力学に特有の構造は何か",
       "④ 測定とは何か", "⑤ 物理量とは何か", "⑥ コペンハーゲン解釈とは何か", "⑦ ハイゼンベルク切断とは何か"]
ax.text(0.3, -0.55, "右上の丸数字 = その章が答える到達目標", fontsize=7.5, color=bs.INK2, va="center")
for k, s in enumerate(leg):
    col, row = k % 2, k // 2
    ax.text(0.3 + col * 7.8, -1.2 - row * 0.55, s, fontsize=7.5, color=bs.INK, va="center")

bs.save(fig, "fig-00-map")
