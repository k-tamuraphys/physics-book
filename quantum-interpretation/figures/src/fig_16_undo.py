"""図16.4: アリスの側の回路。チャーリーの測定（CNOT）と、設定 0・設定 1 での操作。"""
import bookstyle as bs
from matplotlib.patches import Circle, FancyBboxPatch

fig, ax = bs.diagram(7.2, 4.4, xlim=(0, 14.4), ylim=(0, 8.8))


def box(x, y, w, h, fc, ec, text, fs=8.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=bs.INK)


def cnot(x, yc, yt):
    ax.plot([x, x], [yt - 0.28, yc], color=bs.INK, lw=1.4)
    ax.add_patch(Circle((x, yc), 0.12, fc=bs.INK, ec=bs.INK))
    ax.add_patch(Circle((x, yt), 0.28, fc="white", ec=bs.INK, lw=1.4))
    ax.plot([x - 0.28, x + 0.28], [yt, yt], color=bs.INK, lw=1.4)
    ax.plot([x, x], [yt - 0.28, yt + 0.28], color=bs.INK, lw=1.4)


def panel(y0, title, second):
    ya, yc = y0 + 2.2, y0 + 0.9
    ax.text(0.2, y0 + 3.25, title, fontsize=9.5, color=bs.INK)
    ax.text(0.2, ya, "粒子 A", va="center", fontsize=8.6, color=bs.INK2)
    ax.text(0.2, yc, "記憶 C", va="center", fontsize=8.6, color=bs.INK2)
    ax.text(1.75, yc, "$|C_{\\mathrm{r}}\\rangle$", va="center", ha="center", fontsize=9, color=bs.INK)
    # チャーリーの実験室（CNOT）
    ax.add_patch(FancyBboxPatch((3.2, y0 + 0.5), 2.6, 2.4, boxstyle="round,pad=0.02,rounding_size=0.15", fc=bs.FILL_ORANGE, ec=bs.C["orange"], lw=1.0, alpha=0.6))
    ax.text(4.5, y0 + 0.12, "チャーリーの測定 $\\hat{U}_{\\mathrm{C}}$", ha="center", fontsize=7.8, color=bs.INK2)
    if second:
        end = 13.2
        ax.plot([2.3, end - 1.6], [ya, ya], color=bs.INK, lw=1.4)
        ax.plot([2.3, end - 1.6], [yc, yc], color=bs.INK, lw=1.4)
        cnot(4.5, ya, yc)
        ax.add_patch(FancyBboxPatch((6.6, y0 + 0.5), 2.6, 2.4, boxstyle="round,pad=0.02,rounding_size=0.15", fc=bs.FILL_BLUE, ec=bs.C["blue"], lw=1.0, alpha=0.6))
        ax.text(7.9, y0 + 0.12, "アリスが元に戻す $\\hat{U}_{\\mathrm{C}}^{\\dagger}$", ha="center", fontsize=7.8, color=bs.INK2)
        cnot(7.9, ya, yc)
        ax.text(10.2, yc + 0.35, "$|C_{\\mathrm{r}}\\rangle$ に戻る", ha="center", fontsize=8, color=bs.INK2)
        box(end - 1.6, ya - 0.45, 1.9, 0.9, "white", bs.INK2, "$\\mathbf{a}_1$ 方向\nを測る→ $a$", fs=8)
    else:
        end = 9.6
        ax.plot([2.3, 12.0], [ya, ya], color=bs.INK, lw=1.4)
        ax.plot([2.3, end], [yc, yc], color=bs.INK, lw=1.4)
        cnot(4.5, ya, yc)
        box(end, yc - 0.45, 2.4, 0.9, "white", bs.INK2, "記憶を読む\n→ $a=c$", fs=8)
        ax.text(12.15, ya, "（粒子はそのまま）", va="center", fontsize=7.8, color=bs.INK2)


panel(4.7, "設定 0：チャーリーに尋ねる", False)
panel(0.4, "設定 1：元に戻してから別の方向を測る", True)
bs.save(fig, "fig-16-undo")
