"""図9.x: コッヘン–シュペッカー模型。
(a) x–z 面での断面：|0>（n=z）と |+>（n=x）の半球分布と、その重なり。
(b) 射影座標 (x, y) で見た積分領域：n = z、測定方向 m が n と角 Θ をなすとき、
    結果 +1 になる λ は単位円から半楕円の外側を除いた部分に射影される。"""
import numpy as np
import bookstyle as bs

fig, axes = bs.plt.subplots(1, 2, figsize=(7.0, 3.3))
# (a)
ax = axes[0]
ax.set_aspect("equal"); ax.axis("off")
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=bs.MUTED, lw=1)
# 分布の密度 (1/π) n·λ を円周の外側への膨らみで表す
for c, n, lab in ((bs.C["blue"], np.array([0, 1]), "$\\mu_{0}$"), (bs.C["orange"], np.array([1, 0]), "$\\mu_{+}$")):
    c0 = np.arctan2(n[1], n[0])
    tt = np.linspace(c0 - np.pi / 2, c0 + np.pi / 2, 400)
    u = np.stack([np.cos(tt), np.sin(tt)], 1)
    d = np.clip(u @ n, 0, None)
    r = 1 + 0.45 * d
    ax.fill(np.concatenate([np.cos(tt) * r, np.cos(tt[::-1])]), np.concatenate([np.sin(tt) * r, np.sin(tt[::-1])]),
            color=c, alpha=0.30, lw=0)
    m = d > 0
    ax.plot((np.cos(tt) * r)[m], (np.sin(tt) * r)[m], color=c, lw=1.6, label=lab)
# 重なり（z>0 かつ x>0 の四分円）
tq = np.linspace(0, np.pi / 2, 100)
ax.plot(np.cos(tq), np.sin(tq), color=bs.C["aqua"], lw=5, solid_capstyle="butt")
ax.annotate("", xy=(0, 1.0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=bs.INK, lw=1.2))
ax.annotate("", xy=(1.0, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=bs.INK, lw=1.2))
ax.text(-0.17, 0.75, "$z$", fontsize=10, color=bs.INK); ax.text(0.75, -0.17, "$x$", fontsize=10, color=bs.INK)
ax.text(-0.55, 1.42, "$|0\\rangle$ の分布 $\\mu_0$", fontsize=9, color=bs.INK)
ax.text(1.12, -0.95, "$|+\\rangle$ の分布 $\\mu_+$", fontsize=9, color=bs.INK)
ax.annotate("重なり\n（両方と両立）", xy=(0.72, 0.72), xytext=(1.05, 1.25), fontsize=8.5, color=bs.INK,
            arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.set_xlim(-1.6, 2.1); ax.set_ylim(-1.6, 1.75)
ax.set_title("(a) x–z 面の断面", fontsize=10, color=bs.INK)
# (b)
ax = axes[1]
ax.set_aspect("equal")
T = np.radians(60)
y = np.linspace(-1, 1, 400)
xr = np.sqrt(1 - y ** 2)
ax.fill_betweenx(y, -np.cos(T) * xr, xr, color=bs.FILL_BLUE)
ax.fill_betweenx(y, -xr, -np.cos(T) * xr, color=bs.FILL_ORANGE)
ax.plot(np.cos(t), np.sin(t), color=bs.C["blue"], lw=2)
ax.plot(-np.cos(T) * xr, y, color=bs.C["orange"], lw=2)
ax.text(0.15, 0.0, "結果 $+1$\n（$\\mathbf{m}\\cdot\\lambda>0$）", fontsize=9, color=bs.INK, ha="center", va="center")
ax.annotate("結果 $-1$\n面積 $\\frac{\\pi}{2}(1-\\cos\\Theta)$", xy=(-0.78, 0.05), xytext=(-1.85, 0.75), fontsize=9,
            color=bs.INK, arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.annotate("境界 $x=-\\cos\\Theta\\sqrt{1-y^2}$", xy=(-0.43, -0.5), xytext=(-1.85, -0.95), fontsize=8.5,
            color=bs.INK, arrowprops=dict(arrowstyle="-", color=bs.INK2, lw=0.8))
ax.set_xlabel("$x=\\sin\\theta\\cos\\varphi$"); ax.set_ylabel("$y=\\sin\\theta\\sin\\varphi$")
ax.set_xlim(-1.9, 1.15); ax.set_ylim(-1.15, 1.15)
ax.set_title("(b) 上半球を真上から見る（$\\Theta=60^\\circ$）", fontsize=10, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-09-ks-model")
