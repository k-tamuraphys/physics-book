"""図7.x: EPR–ボームの実験配置。中央の源から一重項状態の対が左右へ飛び、
アリスとボブがそれぞれ設定（測定方向）を選んで ±1 の結果を得る。"""
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(6.4, 3.3, xlim=(0, 12.8), ylim=(-0.9, 5.7))

def box(x, y, w, h, fc, ec=bs.INK2, lw=1.2):
    ax.add_patch(mp.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.15",
                                   fc=fc, ec=ec, lw=lw))

# 源
box(5.6, 2.2, 1.6, 1.3, bs.FILL_GRAY)
ax.text(6.4, 3.05, "源", ha="center", va="center", color=bs.INK, fontsize=11)
ax.text(6.4, 2.55, r"$|\Psi^-\rangle$", ha="center", va="center", color=bs.INK, fontsize=10)
# 粒子の飛行
for x0, x1 in ((5.5, 3.3), (7.3, 9.5)):
    ax.annotate("", xy=(x1, 2.85), xytext=(x0, 2.85),
                arrowprops=dict(arrowstyle="-|>", color=bs.C["blue"], lw=2))
ax.text(4.4, 3.15, "粒子 A", ha="center", color=bs.INK2, fontsize=9)
ax.text(8.4, 3.15, "粒子 B", ha="center", color=bs.INK2, fontsize=9)
# アリスとボブの装置
for xc, who, s, r, dirs in ((1.9, "アリス", "x", "a", (r"$\boldsymbol{a}_0$", r"$\boldsymbol{a}_1$")),
                            (10.9, "ボブ", "y", "b", (r"$\boldsymbol{b}_0$", r"$\boldsymbol{b}_1$"))):
    box(xc - 1.3, 1.9, 2.6, 1.9, bs.FILL_BLUE)
    ax.text(xc, 3.35, "測定装置（箱）", ha="center", va="center", color=bs.INK, fontsize=9)
    ax.text(xc, 2.45, f"方向 {dirs[0]} か {dirs[1]}", ha="center", va="center", color=bs.INK, fontsize=9)
    # 設定の入力（上）
    ax.annotate("", xy=(xc, 3.85), xytext=(xc, 4.75),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
    ax.text(xc, 5.1, f"{who}が設定 ${s}\\in\\{{0,1\\}}$ を選ぶ", ha="center", va="center",
            color=bs.INK, fontsize=9)
    # 結果の出力（下）
    ax.annotate("", xy=(xc, 0.95), xytext=(xc, 1.85),
                arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
    ax.text(xc, 0.6, f"結果 ${r}=+1$ か $-1$", ha="center", va="center", color=bs.INK, fontsize=9)
# 距離
ax.annotate("", xy=(1.9, -0.05), xytext=(10.9, -0.05),
            arrowprops=dict(arrowstyle="<->", color=bs.MUTED, lw=0.9))
ax.text(6.4, -0.3, "遠く離れている（設定の選択から結果の確定までの間に、光でも情報が届かない）",
        ha="center", va="top", color=bs.INK2, fontsize=8.5)
bs.save(fig, "fig-07-epr-setup")
