"""第1章：手袋の例。相関は準備のときに作られ、箱を開けることは無知の解消にすぎない。"""
import matplotlib.patches as mp

import bookstyle as bs

fig, ax = bs.diagram(width=6.4, height=3.4, xlim=(0, 16), ylim=(-0.4, 8.2))


def boxed(x, y, w, h, text, fill, fs=9, bold=False):
    ax.add_patch(mp.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15",
                                   fc=fill, ec=bs.MUTED, lw=0.8))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=bs.INK,
            linespacing=1.3, weight="bold" if bold else "normal")


# 準備（中央）
boxed(5.6, 5.6, 4.8, 2.0, "準備\n手袋の左右を無作為に\n箱 A・箱 B に入れる", bs.FILL_GRAY, fs=8.5)
# 箱 A, B
boxed(0.4, 3.0, 2.6, 1.6, "箱 A", bs.FILL_BLUE, fs=10, bold=True)
boxed(13.0, 3.0, 2.6, 1.6, "箱 B", bs.FILL_BLUE, fs=10, bold=True)
for (x0, y0), (x1, y1) in (((5.6, 6.2), (1.7, 4.65)), ((10.4, 6.2), (14.3, 4.65))):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.3, connectionstyle="arc3,rad=0.15"
                                if x0 < 8 else "arc3,rad=-0.15"))
# 距離
ax.annotate("", xy=(12.9, 3.8), xytext=(3.1, 3.8),
            arrowprops=dict(arrowstyle="<->", color=bs.MUTED, lw=1.0, linestyle="--"))
ax.text(8.0, 4.05, "遠く離れている（たとえば 1 光年）", ha="center", va="bottom", fontsize=8.5, color=bs.INK2)

# 開けた結果
ax.text(1.7, 2.45, "アリスが開ける：\n「左」", ha="center", va="top", fontsize=9, color=bs.INK, linespacing=1.3)
ax.text(14.3, 2.45, "開けなくても、アリスには\n中身が「右」と分かる", ha="center", va="top", fontsize=9,
        color=bs.INK, linespacing=1.3)
ax.text(8.0, 0.35,
        "箱 B の中身は、準備のときから「右」だった。\nアリスが知ったのは、すでに決まっていたことにすぎない。",
        ha="center", va="center", fontsize=8.5, color=bs.INK2, linespacing=1.4)
bs.save(fig, "fig-01-gloves")
