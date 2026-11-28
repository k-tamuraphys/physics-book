"""図 fig-03-amplitudes: マッハ–ツェンダー干渉計の経路と確率振幅。"""
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(width=6.6, height=3.15, xlim=(-0.6, 18.2), ylim=(-1.2, 7.0))

BS1, M1, M2, BS2 = (2.0, 1.0), (7.0, 1.0), (2.0, 5.0), (7.0, 5.0)
D0, D1 = (9.6, 5.0), (7.0, 6.5)


def beam(p, q, color=bs.C["blue"], lw=2.0, ls="-"):
    ax.annotate("", xy=q, xytext=p,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, ls=ls, mutation_scale=12,
                                shrinkA=0, shrinkB=0))


# 光線
beam((-0.3, 1.0), (1.85, 1.0), color=bs.INK2)
ax.plot([2.0, 7.0], [1.0, 1.0], color=bs.C["blue"], lw=2)          # 下の経路
ax.plot([7.0, 7.0], [1.0, 5.0], color=bs.C["blue"], lw=2)
ax.plot([2.0, 2.0], [1.0, 5.0], color=bs.C["orange"], lw=2)        # 上の経路
ax.plot([2.0, 7.0], [5.0, 5.0], color=bs.C["orange"], lw=2)
beam((4.4, 1.0), (4.6, 1.0), color=bs.C["blue"])
beam((7.0, 2.9), (7.0, 3.1), color=bs.C["blue"])
beam((2.0, 2.9), (2.0, 3.1), color=bs.C["orange"])
beam((5.4, 5.0), (5.6, 5.0), color=bs.C["orange"])
beam((7.0, 5.0), (D0[0] - 0.35, 5.0), color=bs.INK2)
beam((7.0, 5.0), (7.0, D1[1] - 0.3), color=bs.INK2, ls=(0, (3, 2)))

# ビームスプリッター（半透明の板）と鏡
for (x, y), lab in ((BS1, "BS1"), (BS2, "BS2")):
    ax.plot([x - 0.45, x + 0.45], [y - 0.45, y + 0.45], color=bs.INK, lw=1.2)
    ax.add_patch(mp.Polygon([[x - 0.45, y - 0.45], [x + 0.45, y + 0.45], [x + 0.55, y + 0.35],
                             [x - 0.35, y - 0.55]], closed=True, fc=bs.FILL_BLUE, ec=bs.INK, lw=0.8))
ax.text(BS1[0] - 0.6, BS1[1] + 0.6, "BS1", ha="right", va="center", color=bs.INK, fontsize=9)
ax.text(BS2[0] - 0.55, BS2[1] + 0.6, "BS2", ha="right", va="center", color=bs.INK, fontsize=9)
for (x, y) in (M1, M2):
    ax.add_patch(mp.Polygon([[x - 0.45, y - 0.45], [x + 0.45, y + 0.45], [x + 0.6, y + 0.3],
                             [x - 0.3, y - 0.6]], closed=True, fc=bs.FILL_GRAY, ec=bs.INK, lw=0.8,
                            hatch="////"))
    # 鏡の反射面は太い実線で描き、薄い板のビームスプリッターと区別する
    ax.plot([x - 0.45, x + 0.45], [y - 0.45, y + 0.45], color=bs.INK, lw=3.0, solid_capstyle="butt")
ax.text(M1[0] + 0.75, M1[1], "鏡", ha="left", va="center", color=bs.INK2, fontsize=9)
ax.text(M2[0] - 0.55, M2[1] + 0.55, "鏡", ha="right", va="center", color=bs.INK2, fontsize=9)

# 位相板
ax.add_patch(mp.Rectangle((5.6, 0.6), 0.35, 0.8, fc=bs.FILL_BLUE, ec=bs.INK, lw=0.8))
ax.text(5.77, 1.55, "位相板 $\\varphi$", ha="center", va="bottom", color=bs.INK2, fontsize=8.5)

# 検出器
for (x, y), lab, ha, off in ((D0, "D0", "left", (0.15, 0)), (D1, "D1", "left", (0.35, 0))):
    ax.add_patch(mp.FancyBboxPatch((x - 0.3, y - 0.3), 0.6, 0.6, boxstyle="round,pad=0.02",
                                   fc=bs.INK, ec=bs.INK))
ax.text(D0[0] + 0.45, D0[1], "D0", ha="left", va="center", color=bs.INK, fontsize=10)
ax.text(D1[0] + 0.45, D1[1], "D1", ha="left", va="center", color=bs.INK, fontsize=10)
ax.text(-0.3, 0.75, "光子", ha="left", va="top", color=bs.INK2, fontsize=9)

# 経路のラベルと振幅
ax.text(4.5, 0.35, "下の経路（BS1 で透過）  振幅 $t=1/\\sqrt{2}$", ha="center", va="top",
        color=bs.INK, fontsize=9)
ax.text(1.65, 3.0, "上の経路\n（BS1 で反射）\n振幅 $r=i/\\sqrt{2}$", ha="right", va="center",
        color=bs.INK, fontsize=9, linespacing=1.4)

# 第 3.7 節の行列計算で使う、進行方向による基底のラベル
for (x, y, lab) in ((3.2, 1.3, r"$|0\rangle$"), (7.25, 2.2, r"$|1\rangle$"),
                    (2.25, 4.1, r"$|1\rangle$"), (3.3, 5.3, r"$|0\rangle$")):
    ax.text(x, y, lab, ha="left", va="center", color=bs.INK2, fontsize=8.5)
ax.text(9.0, -0.95, r"$|0\rangle$：右向きに進む状態　$|1\rangle$：上向きに進む状態", ha="left", va="center",
        color=bs.INK2, fontsize=8.5)

# 結果の計算
ax.text(11.6, 3.0,
        "$\\varphi=0$ のとき\n\n"
        "D0 へ：下は BS2 で反射、上は透過\n"
        "  $tr+rt=\\frac{i}{2}+\\frac{i}{2}=i$\n"
        "  確率 $|i|^2=1$\n\n"
        "D1 へ：下は透過、上は反射\n"
        "  $tt+rr=\\frac{1}{2}-\\frac{1}{2}=0$\n"
        "  確率 $0$",
        ha="left", va="center", color=bs.INK, fontsize=8.8, linespacing=1.35,
        bbox=dict(boxstyle="round,pad=0.35", fc=bs.SURFACE, ec=bs.GRID))

bs.save(fig, "fig-03-amplitudes")
