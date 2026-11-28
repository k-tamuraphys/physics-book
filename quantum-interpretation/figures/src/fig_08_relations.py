"""図8.x: ベルの定理・コッヘン–シュペッカーの定理・GHZ の議論の関係。"""
import matplotlib.patches as mp
import bookstyle as bs

fig, ax = bs.diagram(6.6, 3.9, xlim=(0, 13.2), ylim=(-0.8, 7.8))

def box(x, y, w, h, title, body, fc):
    ax.add_patch(mp.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.15", fc=fc, ec=bs.INK2, lw=1.1))
    ax.text(x + w / 2, y + h - 0.35, title, ha="center", va="top", color=bs.INK, fontsize=9, fontweight="bold")
    ax.text(x + w / 2, y + h - 0.95, body, ha="center", va="top", color=bs.INK, fontsize=7.6, linespacing=1.45)

box(0.1, 5.2, 6.0, 2.3, "値の割り当ての条件", "(V1) 値は固有値の一つ\n(V2) 可換な物理量の関数関係を保つ\n(V3) 非文脈性：一緒に測るものによらない", bs.FILL_GRAY)
box(7.1, 5.2, 6.0, 2.3, "局所性 (L)", "遠方で何を測るかは\n手元の結果に影響しない\n（相対論が動機づける）", bs.FILL_GRAY)
box(0.1, 0.4, 4.15, 3.2, "コッヘン–シュペッカー", "状態によらない\n3 次元以上で矛盾\n（魔方陣は 4 次元）\n値を持たせるなら文脈依存\nか、値を割り当てない", bs.FILL_BLUE)
box(4.5, 0.4, 4.15, 3.2, "GHZ の議論", "特定の状態（3 量子ビット）\n不等式も統計も不要\n1 回の測定で矛盾", bs.FILL_ORANGE)
box(8.9, 0.4, 4.15, 3.2, "ベルの定理（CHSH）", "特定の状態（一重項など）\n不等式と統計を使う\n確率的な模型も含む\n（左上からの矢印は\n決定論的な模型の場合）", bs.FILL_ORANGE)
def arr(x0, y0, x1, y1, lab=None, lx=0, ly=0):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
    if lab:
        ax.text((x0 + x1) / 2 + lx, (y0 + y1) / 2 + ly, lab, color=bs.INK2, fontsize=8, ha="center", va="center")
arr(2.2, 5.15, 2.2, 3.65)
arr(4.0, 5.15, 6.2, 3.65)
arr(5.9, 5.15, 10.0, 3.65)
arr(9.4, 5.15, 7.4, 3.65)
arr(10.6, 5.15, 10.9, 3.65)
ax.text(6.6, -0.35, "GHZ とベルの状況では、遠方で何を測るかが「文脈」にあたり、(L) が (V3) を物理的に正当化する", color=bs.INK2, fontsize=8.2, ha="center", va="center")
bs.save(fig, "fig-08-relations")
