"""図16.2: フラウヒガー–レナーの思考実験の配置、時刻の順序、推論の連鎖。"""
import bookstyle as bs
from matplotlib.patches import FancyBboxPatch

fig, ax = bs.diagram(7.0, 5.6, xlim=(0, 14), ylim=(0, 11.2))


def box(x, y, w, h, fc, ec, text, fs=9, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=1.2, ls=ls))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=bs.INK)


Lb = "$\\bar{\\mathrm{L}}$"
Fb = "$\\bar{\\mathrm{F}}$"
Wb = "$\\bar{\\mathrm{W}}$"

# 時刻の順序（上段）
ax.text(0.3, 10.75, "時刻の順序", fontsize=9, color=bs.INK2)
steps = [("0", Fb + " が R を測り\nS を準備"), ("1", "F が S を\n$z$ で測る"),
         ("2", Wb + " が " + Lb + "\n全体を測る"), ("3", "W が L\n全体を測る")]
x = 0.3
for k, (tk, txt) in enumerate(steps):
    box(x, 9.0, 2.9, 1.45, bs.FILL_GRAY, bs.MUTED, f"時刻 {tk}\n" + txt, fs=8.2)
    if k < 3:
        ax.annotate("", xy=(x + 3.45, 9.72), xytext=(x + 2.95, 9.72), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.2))
    x += 3.5

# 実験室 L̄ と L（中段）
ax.add_patch(FancyBboxPatch((0.3, 5.4), 5.4, 3.0, boxstyle="round,pad=0.02,rounding_size=0.2", fc="white", ec=bs.MUTED, lw=1.2, ls="--"))
ax.text(0.5, 8.05, "実験室 " + Lb, fontsize=9, color=bs.INK2)
box(0.5, 5.9, 2.5, 1.6, bs.FILL_BLUE, bs.C["blue"], "コイン R\n$\\sqrt{1/3}\\,|\\mathrm{h}\\rangle$\n$+\\sqrt{2/3}\\,|\\mathrm{t}\\rangle$", fs=7.8)
box(3.3, 5.9, 2.2, 1.6, bs.FILL_ORANGE, bs.C["orange"], "友人 " + Fb + "\nR を測り\nS を準備", fs=8.3)
ax.add_patch(FancyBboxPatch((8.3, 5.4), 5.4, 3.0, boxstyle="round,pad=0.02,rounding_size=0.2", fc="white", ec=bs.MUTED, lw=1.2, ls="--"))
ax.text(8.5, 8.05, "実験室 L", fontsize=9, color=bs.INK2)
box(8.7, 5.9, 2.0, 1.6, bs.FILL_BLUE, bs.C["blue"], "スピン S\nh なら $|\\downarrow\\rangle$\nt なら $|+\\rangle$", fs=7.8)
box(11.2, 5.9, 2.2, 1.6, bs.FILL_ORANGE, bs.C["orange"], "友人 F\nS を $z$ で測る", fs=8.3)
ax.annotate("", xy=(8.65, 6.7), xytext=(5.45, 6.7), arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1.3))
ax.text(7.05, 6.95, "S を送る", ha="center", fontsize=8.3, color=bs.INK2)
ax.text(7.0, 4.95, Wb + "（時刻 2）と W（時刻 3）は、それぞれの実験室の外から実験室全体を測る", ha="center", va="center", fontsize=7.8, color=bs.INK2)

# 推論の連鎖（下段）
ys = 2.95
items = [(Wb + " が ok", 0.3), ("F は $\\uparrow$ を見た", 3.8), (Fb + " は t を見た", 7.3), ("W は必ず fail", 10.8)]
for t, x in items:
    box(x, ys, 2.9, 1.0, "white", bs.INK2, t, fs=8.8)
labels = ["推論 3（" + Wb + "）", "推論 2（F）", "推論 1（" + Fb + "）"]
for k in range(3):
    x0 = items[k][1] + 2.9
    x1 = items[k + 1][1]
    ax.annotate("", xy=(x1 - 0.05, ys + 0.5), xytext=(x0 + 0.05, ys + 0.5), arrowprops=dict(arrowstyle="-|>", color=bs.C["blue"], lw=1.6))
    ax.text((x0 + x1) / 2, ys + 1.25, labels[k], ha="center", fontsize=7.6, color=bs.INK2)
ax.text(7.0, 2.25, "推論の連鎖（確率 1 の予言をつなぐ）：" + Wb + " が ok なら、W は fail のはず", ha="center", fontsize=9, color=bs.INK)
box(2.2, 0.2, 9.6, 1.3, bs.FILL_ORANGE, bs.C["orange"], "量子力学の直接の計算：$\\Pr(\\bar{\\mathrm{W}}=$ ok, $\\mathrm{W}=$ ok$)=1/12>0$\n→ (Q)(C)(S) は同時には保てない", fs=9)
bs.save(fig, "fig-16-fr")
