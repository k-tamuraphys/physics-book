"""図15: CSL 模型の収縮率 λ_CSL に対する実験的な上限（r_C = 1e-7 m のとき）。
数値は、上の 2 本が Arnquist et al. 2022（PRL 129, 080401。Majorana 実験。λ/r_C^2 < 0.494 と 17.4 s^-1 m^-2）、
残りが Carlesso et al. 2022（Nature Physics 18, 243）の本文と表 1 による。いずれも白色雑音・質量比例の CSL。
境界線を補間・創作せず、各方法の上限値をそのまま横棒で示す概念図。
"""
import numpy as np
import bookstyle as bs

rows = [("X 線（Majorana、原子核を含む）", 4.9e-15), ("X 線（Majorana、電子のみ）", 1.7e-13),
        ("X 線（グランサッソ）", 5.2e-13), ("固体の自発的な加熱", 3.3e-11), ("海王星の熱収支", 6.6e-11),
        ("カンチレバー", 2.0e-10), ("LISA Pathfinder", 3.8e-9), ("冷却原子", 5.1e-8), ("物質波干渉", 1e-7),
        ("中性子星", 9.4e-7)]
fig, ax = bs.figure(width=6.4, height=4.1)
xmax = 1e-2
for i, (lab, v) in enumerate(rows):
    y = len(rows) - 1 - i
    ax.barh(y, np.log10(xmax) - np.log10(v), left=np.log10(v), height=0.6, color=bs.FILL_ORANGE, edgecolor=bs.C["orange"], lw=0.8)
    ax.text(np.log10(v) + 0.15, y, lab, ha="left", va="center", fontsize=8.5, color=bs.INK)
ax.axvline(-16, color=bs.C["blue"], lw=2)
ax.text(-16 + 0.2, -1.0, "GRW の原案 $10^{-16}$", fontsize=8.5, color=bs.INK, va="center")
lo, mid, hi = np.log10(4e-10), np.log10(4e-8), np.log10(4e-6)
ax.errorbar([mid], [-0.95], xerr=[[mid - lo], [hi - mid]], fmt="o", color=bs.C["aqua"], capsize=3, lw=1.6)
ax.text(mid, -1.55, "アドラーの提案 $4\\times10^{-8\\pm2}$", fontsize=8.5, color=bs.INK, ha="center", va="top")
ax.set_xlim(-17, -2)
ax.set_ylim(-2.1, len(rows) - 0.2)
ax.set_yticks([])
ax.set_xticks(range(-16, -1, 2))
ax.set_xticklabels([f"$10^{{{k}}}$" for k in range(-16, -1, 2)])
ax.set_xlabel("$\\lambda_{\\mathrm{CSL}}$（s$^{-1}$）、$r_{\\mathrm{C}}=10^{-7}$ m")
ax.grid(axis="y", visible=False)
ax.spines["left"].set_visible(False)
ax.set_title("各方法の上限（棒の左端）と排除された範囲（棒）", fontsize=10)
bs.save(fig, "fig-15-collapse-bounds")
