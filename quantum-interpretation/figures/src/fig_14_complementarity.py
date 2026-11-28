"""図14.x: 経路の識別可能性 D と干渉縞の明瞭度 V。純粋な記録は円弧 D^2+V^2=1 の上、混合した記録は内側。"""
import numpy as np
import bookstyle as bs

fig, ax = bs.figure(width=4.6, height=4.2)
t = np.linspace(0, np.pi / 2, 200)
ax.fill_between(np.cos(t), 0, np.sin(t), color=bs.FILL_BLUE, lw=0)
ax.plot(np.cos(t), np.sin(t), color=bs.C["blue"], label="純粋な記録：$D^2+V^2=1$")
for deg in (0, 30, 45, 60, 90):
    th = np.radians(deg)
    V, D = abs(np.cos(th)), abs(np.sin(th))
    ax.plot(D, V, "o", color=bs.C["blue"])
    ax.text(D + 0.025, V + 0.025, f"{deg}°", fontsize=8.5, color=bs.INK2)
q = np.linspace(0, 1, 50)
ax.plot(1 - q, q, color=bs.C["orange"], ls=(0, (5, 2)), label="ときどき壊れる記録装置（$D=1-q$, $V=q$）")
ax.plot([0.5], [0.5], "o", color=bs.C["orange"])
ax.text(0.39, 0.42, "$q=1/2$", fontsize=8.5, color=bs.INK2)
ax.set_xlim(0, 1.12)
ax.set_ylim(0, 1.22)
ax.set_aspect("equal")
ax.set_xlabel("経路の識別可能性 $D$")
ax.set_ylabel("干渉縞の明瞭度 $V$")
ax.text(0.03, 1.09, "干渉を見る配置", fontsize=8.5, color=bs.INK)
ax.text(1.02, 0.14, "経路を知る\n配置", fontsize=8.5, color=bs.INK, ha="center")
ax.text(0.2, 0.2, "$D^2+V^2<1$\n（混合した記録）", fontsize=8.5, color=bs.INK2)
ax.legend(loc="upper center", fontsize=8, bbox_to_anchor=(0.5, -0.15))
bs.save(fig, "fig-14-complementarity")
