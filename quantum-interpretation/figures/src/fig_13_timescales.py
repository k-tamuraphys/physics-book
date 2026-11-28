"""図13.5: 散乱によるデコヒーレンスの時間の桁（Schlosshauer 2019 の表 1 による。白抜きは本書の見積もり）。
Δx は物体の大きさ（塵の粒 1e-5 m、大きな分子 1e-8 m）。"""
import numpy as np
import bookstyle as bs

envs = ["宇宙背景放射", "室温の光子", "実験室の最良の真空", "常圧の空気"]
dust = [1e0, 1e-18, 1e-14, 1e-31]
mol = [1e24, 1e6, 1e-2, 1e-19]
fig, ax = bs.figure(width=6.4, height=3.0)
y = np.arange(len(envs))[::-1]
for yi, d, m in zip(y, dust, mol):
    ax.plot([d, m], [yi, yi], color=bs.MUTED, lw=1.0, zorder=1)
ax.plot(dust, y, "o", color=bs.C["blue"], ms=8, label="塵の粒（大きさ $10^{-5}$ m = 10 μm）", zorder=3)
ax.plot(mol, y, "s", color=bs.C["orange"], ms=8, label="大きな分子（大きさ $10^{-8}$ m = 10 nm）", zorder=3)
# 空気中の塵の粒・大きな分子：全散乱率で頭打ちになるとした本書の見積もり（1 / 衝突率）。
# 形式的な値（塗りつぶし）と重ならないよう、行の少し上に置き、矢印で結ぶ。
yo = y[3] + 0.42
for x0, x1, mk, col, lab in [(1e-31, 1.1e-18, "o", bs.C["blue"], "空気中の塵の粒：衝突の回数による本書の見積もり"),
                             (1e-19, 1.1e-12, "s", bs.C["orange"], "空気中の大きな分子：衝突の回数による本書の見積もり")]:
    ax.annotate("", xy=(x1, yo), xytext=(x0, y[3] + 0.08),
                arrowprops=dict(arrowstyle="->", color=col, lw=1.2, shrinkA=5, shrinkB=6))
    ax.plot([x1], [yo], mk, mfc="white", mec=col, mew=1.8, ms=8, label=lab, zorder=3)
ax.set_xscale("log")
ax.set_xlim(1e-34, 1e27)
ax.set_yticks(y)
ax.set_yticklabels(envs)
ax.set_ylim(-0.8, 3.6)
ax.set_xlabel("デコヒーレンスの時間 $\\tau_{\\Delta x}$（秒、桁の見積もり）")
ax.set_xticks([1e-30, 1e-20, 1e-10, 1e0, 1e10, 1e20])
for xv, lab in [(1e0, "1 秒"), (4.4e17, "宇宙年齢")]:
    ax.axvline(xv, color=bs.INK2, lw=0.9, ls=":", zorder=0)
    ax.text(xv, 3.45, lab, ha="center", fontsize=8, color=bs.INK2)
ax.grid(axis="y", visible=False)
ax.legend(fontsize=8, loc="upper center", bbox_to_anchor=(0.45, -0.25), ncol=1, labelcolor=bs.INK)
bs.save(fig, "fig-13-timescales")
