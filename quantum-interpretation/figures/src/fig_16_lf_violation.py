"""図16.5: 局所的友好性の不等式に対する予言。重み w の関数としての |S|。"""
import numpy as np
import bookstyle as bs

w = np.linspace(0, 1, 201)
fig, ax = bs.figure(6.0, 3.5)
ax.axvspan(1 / np.sqrt(2), 1, color=bs.FILL_ORANGE, alpha=0.6, lw=0)
ax.plot(w, 2 * np.sqrt(2) * w, color=bs.C["blue"], label="量子力学を実験室全体に適用（$2\\sqrt{2}\\,w$）")
ax.plot(w, w / np.sqrt(2), color=bs.C["orange"], label="友人のところで収縮が起きる（$w/\\sqrt{2}$）")
ax.axhline(2, color=bs.INK2, lw=1.4, ls="--")
ax.text(0.02, 2.07, "(A)(L)(I) からの上限 $|S|=2$", fontsize=8.5, color=bs.INK2)
ax.text(0.855, 1.05, "破れる範囲\n$w>1/\\sqrt{2}$", fontsize=8.5, color=bs.INK2, ha="center")
ax.set_xlabel("一重項状態の重み $w$（雑音が少ないほど 1 に近い）")
ax.set_ylabel("$|S|$")
ax.set_xlim(0, 1)
ax.set_ylim(0, 3.0)
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.93))
bs.save(fig, "fig-16-lf-violation")
