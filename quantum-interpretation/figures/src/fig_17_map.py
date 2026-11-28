"""第17章：本書の地図の完成版。序章の地図（fig_00_map.py）の配置を土台に、各章の結論を一言で書き込む。"""
import unicodedata

import matplotlib.patches as mp

import bookstyle as bs

W, Y0, Y1 = 16.0, -0.4, 27.4
fig, ax = bs.diagram(width=6.8, height=6.8 * (Y1 - Y0) / W, xlim=(0, W), ylim=(Y0, Y1))

CIRC = "①②③④⑤⑥⑦"


def goals(gs):
    return "全目標" if gs == "all" else "".join(CIRC[g - 1] for g in gs)


def wrap(s, width):
    """表示幅（全角 2、半角 1）で折り返す。閉じ括弧・句読点は行頭に置かない。"""
    lines, cur, w = [], "", 0
    for ch in s:
        cw = 2 if unicodedata.east_asian_width(ch) in "WFA" else 1
        if w + cw > width and cur and ch not in "）)。、・":
            lines.append(cur.rstrip())
            cur, w = "", 0
            if ch == " ":
                continue
        cur += ch
        w += cw
    if cur:
        lines.append(cur)
    return "\n".join(lines)


def chap(x, y, w, h, num, title, gs, concl, fs=7.4, cw=None):
    ax.add_patch(mp.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                   fc=bs.SURFACE, ec=bs.MUTED, lw=0.8))
    ax.text(x + 0.15, y + h - 0.25, num, fontsize=6.5, color=bs.INK2, va="center")
    ax.text(x + w - 0.12, y + h - 0.25, goals(gs), fontsize=6.5, color=bs.INK2, va="center", ha="right")
    ax.text(x + w / 2, y + h - 0.72, title, fontsize=fs, color=bs.INK, va="center", ha="center",
            weight="bold", linespacing=1.15)
    width = cw if cw else int(w * 5.6)
    ax.text(x + w / 2, y + 0.12, wrap(concl, width), fontsize=6.2, color=bs.INK2, va="bottom",
            ha="center", linespacing=1.2)
    return x, y, w, h


def arrow(p, q):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.1, shrinkA=0, shrinkB=0))


def line(xs, ys):
    ax.plot(xs, ys, color=bs.INK2, lw=1.1, solid_capstyle="butt")


def band(x, y_top, w, h, label, sub=None, dx=0.25):
    ax.add_patch(mp.FancyBboxPatch((x, y_top - h), w, h, boxstyle="round,pad=0.02,rounding_size=0.2",
                                   fc=bs.FILL_GRAY, ec="none"))
    ax.text(x + dx, y_top - 0.36, label, fontsize=8.5, color=bs.INK, weight="bold", va="center")
    if sub:
        ax.text(x + dx, y_top - 0.82, sub, fontsize=7, color=bs.INK2, va="center")


# ---- 序章
band(0.2, 27.2, 15.6, 2.3, "序章")
chap(4.6, 25.15, 6.8, 1.75, "序章", "本書の問いと地図", "all",
     "予言の計算には合意があるが、理論が世界について何を述べているかには合意がない")
arrow((8.0, 25.15), (8.0, 24.35))

# ---- 第I部
band(0.2, 24.3, 15.6, 2.7, "第I部　古典的世界観", "前提を言葉にする")
chap(4.6, 21.85, 6.8, 1.75, "第1章", "古典力学の状態・物理量・測定・確率", [3, 4, 5],
     "古典的世界観を C1〜C5（値の確定性・非侵襲性・確率＝無知・分離可能性・局所性）として書き出した", cw=50)

# ---- 第II部
band(0.2, 21.1, 15.6, 3.7, "第II部　量子力学の形式（第II部・第III部では測定装置を「箱」として扱う）", dx=0.9)
y2, h2, w2 = 17.75, 2.75, 2.8
xs2 = [0.4 + k * (w2 + 0.3) for k in range(5)]
t2 = [("第2章", "行き詰まる実験", [3], "確率は経路ごとの確率の和にならず、経路を区別できると干渉が消える"),
      ("第3章", "状態と測定の規則", [3, 4], "複素振幅の和の絶対値の2乗が確率。重ね合わせは「知らないだけ」ではない"),
      ("第4章", "物理量とは何か", [5], "物理量は測定の手順。可換でない量は同時に測れない"),
      ("第5章", "混合状態", [2, 3], "混合の分け方は一通りでなく、どの分け方かは測定で区別できない"),
      ("第6章", "エンタングルメント", [2, 3], "全体は純粋でも部分は混合（C4 の破れ）。それでも信号は送れない")]
for x, (n, t, g, c) in zip(xs2, t2):
    chap(x, y2, w2, h2, n, t, g, c, fs=7.0, cw=15)
for x in xs2[:-1]:
    arrow((x + w2, y2 + 1.6), (x + w2 + 0.3, y2 + 1.6))
line([8.0, 8.0], [21.85, 21.3])
line([8.0, 0.75], [21.3, 21.3])
arrow((0.75, 21.3), (0.75, y2 + h2))

# ---- 第III部と第IV部
yt = 17.05
band(0.2, yt, 9.4, 7.7, "第III部　古典的な説明の限界", "問い：測定の前から値が決まっているのでは？")
band(9.8, yt, 6.0, 7.7, "第IV部　測定とは何か", "測定装置という箱を開ける")
w3, h3 = 4.4, 2.1
c7 = chap(0.45, 13.55, w3, h3, "第7章", "EPR の議論とベルの定理", [3],
          "(L) と (I) を満たす隠れた変数の理論は実験と合わない", cw=24)
c8 = chap(5.0, 13.55, w3, h3, "第8章", "文脈依存性\nコッヘン–シュペッカーの定理", [5],
          "3 次元以上では、測定の文脈によらない値を割り当てられない", cw=24, fs=7.0)
c9 = chap(0.45, 10.75, w3, h3, "第9章", "状態は実在か知識か（PBR）", [3],
          "(O)(PI) のもとで、状態を背後の実在についての知識とだけは読めない", cw=26)
c10 = chap(5.0, 10.75, w3, h3, "第10章", "情報理論から見た量子力学", [2, 3],
           "古典的な情報の 4 性質がすべて破れる。特有なのは第3層の組み合わせ", cw=26)
w4, h4 = 5.5, 1.95
c11 = chap(10.05, 13.7, w4, h4, "第11章", "測定過程とハイゼンベルク切断", [4, 7],
           "予言の計算には切断が要る。観測者の側へは動かしてよい", cw=30)
c12 = chap(10.05, 11.5, w4, h4, "第12章", "観測問題", [1],
           "M1・M2・M3 は同時には成り立たない", cw=30)
c13 = chap(10.05, 9.3, w4, h4, "第13章", "デコヒーレンス", [1, 4],
           "P3（干渉が見えない）と、分け方を与えれば P2（基底の選択）に答え、P1（結果の確定）には答えない", cw=32)
arrow((c7[0] + w3, 14.4), (c8[0], 14.4))
arrow((c8[0] + 0.5, c8[1]), (c9[0] + w3 - 0.4, c9[1] + h3))
arrow((c9[0] + w3, 11.6), (c10[0], 11.6))
arrow((12.8, 13.7), (12.8, 13.45))
arrow((12.8, 11.5), (12.8, 11.25))
x6 = xs2[4] + w2 / 2
line([x6, x6], [y2, 17.4])
line([4.9, x6], [17.4, 17.4])
arrow((4.9, 17.4), (4.9, yt))
arrow((x6, 17.4), (x6, yt))

# ---- 第V部
yv = 8.6
band(0.2, yv, 15.6, 3.3, "第V部　解釈", None)
ax.text(8.0, yv - 0.36, "（第III部・第IV部の結果をすべて使う）", fontsize=7, color=bs.INK2,
        va="center", ha="center")
w5, h5 = 4.9, 2.45
chap(0.45, 5.5, w5, h5, "第14章", "コペンハーゲン解釈", [6, 7],
     "単一の定義はなく、共通の核を定義とした。後で干渉させる記録を先に確定させない限り、切断は動かせる", cw=27)
chap(5.55, 5.5, w5, h5, "第15章", "多世界・ボーム・客観的収縮", [1],
     "M3・M1・M2 をそれぞれ捨て、確率の意味・非局所性・予言のずれを代償に引き受ける", cw=27)
chap(10.65, 5.5, w5, h5, "第16章", "QBism・関係的・拡張された友人", [1, 6],
     "状態を相対化する。友人ごと量子力学が成り立つなら、結果を全員の事実とするには (L) か (I) を捨てる", cw=30)
arrow((4.9, 9.35), (4.9, yv))
arrow((12.8, 9.35), (12.8, yv))

# ---- 第17章
chap(4.4, 2.75, 7.2, 1.75, "第17章", "総括：合意と論争の地図", "all",
     "合意と論争を整理し、7 つの到達目標への答えを、量子力学を知らない人への説明にする", cw=46)
arrow((8.0, 5.3), (8.0, 4.5))

# ---- 到達目標の凡例
leg = ["① 観測問題とは何か", "② 量子情報は古典的な情報と何が違うか", "③ 量子力学に特有の構造は何か",
       "④ 測定とは何か", "⑤ 物理量とは何か", "⑥ コペンハーゲン解釈とは何か", "⑦ ハイゼンベルク切断とは何か"]
ax.text(0.3, 2.2, "右上の丸数字 = その章が答える到達目標", fontsize=7, color=bs.INK2, va="center")
for k, s in enumerate(leg):
    col, row = k % 2, k // 2
    ax.text(0.3 + col * 7.8, 1.65 - row * 0.5, s, fontsize=7, color=bs.INK, va="center")

bs.save(fig, "fig-17-map")
