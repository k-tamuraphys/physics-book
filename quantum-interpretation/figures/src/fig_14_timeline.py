"""図14.x: コペンハーゲン解釈とハイゼンベルク切断をめぐる年表（1927〜2004）。"""
import bookstyle as bs

events = [
    (1927, "ボーアのコモ講演（相補性。刊行は 1928 年）", "K1"),
    (1930, "ディラックの教科書", "K3"),
    (1932, "フォン・ノイマンの著書：測定過程の模型、切断を動かしても統計は不変", "K3"),
    (1934, "ハイゼンベルクの講演・論考（1934〜35）：装置を古典的に、対象を波動関数で", "K2"),
    (1935, "EPR 論文とボーアの応答。ハイゼンベルクの未公刊原稿：切断の移動の範囲", "K1/K2"),
    (1949, "ボーア「アインシュタインとの議論」：古典的概念と「現象」", "K1"),
    (1952, "ボーム力学（隠れた変数による対案。ボームは批判者の一人）", ""),
    (1955, "ハイゼンベルクが「コペンハーゲン解釈」の語を使う", "K2"),
    (1958, "ハイゼンベルク『物理学と哲学』：可能性から現実への移行", "K2"),
    (1961, "ウィグナーの友人（意識が収縮を起こす可能性を論じた）", ""),
    (1970, "バレンタインの統計的解釈", ""),
    (1989, "マーミンのコラム（「黙って計算せよ」）", ""),
    (1990, "ベル「『測定』に反対して」（移ろう境界の批判）", ""),
    (2004, "ハワード「誰が『コペンハーゲン解釈』を発明したか」", ""),
]
n = len(events)
fig, ax = bs.diagram(width=7.2, height=4.9, xlim=(0, 15.6), ylim=(-0.5, n + 0.2))
ax.set_aspect("auto")
ax.plot([1.55, 1.55], [0, n - 0.6], color=bs.INK2, lw=1.4)
for i, (yr, txt, k) in enumerate(events):
    y = n - 1 - i
    ax.plot([1.55], [y], "o", color=bs.C["blue"], ms=5)
    ax.text(1.2, y, str(yr), ha="right", va="center", fontsize=9, color=bs.INK)
    ax.text(1.9, y, txt, ha="left", va="center", fontsize=8.6, color=bs.INK)
    if k:
        ax.text(15.5, y, k, ha="right", va="center", fontsize=8.2, color=bs.INK2)
ax.text(15.5, n - 0.1, "関係する立場", ha="right", va="center", fontsize=8.2, color=bs.INK2)
bs.save(fig, "fig-14-timeline")
