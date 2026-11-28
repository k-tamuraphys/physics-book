"""図15: 二重スリットのボーム軌道（自分で数値計算したもの）と、終点の分布と |psi|^2 の比較。

単位 hbar = m = 1。t=0 で x=±d/2 にある幅 s の 2 つのガウス波束（スリットを出た直後の波）の重ね合わせが
自由に時間発展する。進行方向の運動は一様とみなし、横軸の時間 t はスリットからの距離に比例する。
検算は checks/ch15_bohm.py（分位点の追跡と KS 距離）。
"""
import numpy as np
from scipy.special import erf  # noqa: F401
import bookstyle as bs

s, d, T = 0.25, 5.0, 10.0
norm = 1 / np.sqrt(2 * (1 + np.exp(-d**2 / (8 * s**2))))


def gauss(x, t, c):
    a = s**2 + 0.5j * t
    return (2 * np.pi * s**2) ** -0.25 * s / np.sqrt(a) * np.exp(-(x - c) ** 2 / (4 * a))


def dgauss(x, t, c):
    a = s**2 + 0.5j * t
    return -(x - c) / (2 * a) * gauss(x, t, c)


def psi(x, t):
    return norm * (gauss(x, t, d / 2) + gauss(x, t, -d / 2))


def vel(x, t):
    return np.imag(norm * (dgauss(x, t, d / 2) + dgauss(x, t, -d / 2)) / psi(x, t))


def integrate(x0, n=8000, save=400):
    xs = np.array(x0, float)
    h = T / n
    ts, out = [0.0], [xs.copy()]
    t = 0.0
    for k in range(n):
        k1 = vel(xs, t); k2 = vel(xs + 0.5 * h * k1, t + 0.5 * h)
        k3 = vel(xs + 0.5 * h * k2, t + 0.5 * h); k4 = vel(xs + h * k3, t + h)
        xs = xs + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; t += h
        if (k + 1) % (n // save) == 0:
            ts.append(t); out.append(xs.copy())
    return np.array(ts), np.array(out)


xg = np.linspace(-200, 200, 200001)
dxg = xg[1] - xg[0]
c0 = np.cumsum(abs(psi(xg, 0.0)) ** 2) * dxg
c0 /= c0[-1]

# 線の密度が確率に比例するように、初期位置を |psi_0|^2 の分位点にとる
nline = 60
u = (np.arange(nline) + 0.5) / nline
ts, xs = integrate(np.interp(u, c0, xg), n=10000, save=1000)

# 終点の分布：|psi_0|^2 から乱数で選んだ 12000 個
rng = np.random.default_rng(7)
x0r = np.interp(rng.random(12000), c0, xg)
_, xr = integrate(x0r, n=6000, save=2)
xend = xr[-1]

fig = bs.plt.figure(figsize=(6.6, 6.4))
# (a) スリットの近く
axa = fig.add_axes([0.09, 0.60, 0.89, 0.34])
tt = np.linspace(0.005, 3.0, 400)
yy = np.linspace(-16, 16, 600)
img = np.array([abs(psi(yy, t)) ** 2 / np.max(abs(psi(yy, t)) ** 2) for t in tt]).T
axa.imshow(img, extent=[0, 3.0, -16, 16], origin="lower", aspect="auto", cmap="Greys", vmin=0, vmax=1.15, alpha=0.85)
for k in range(nline):
    col = bs.C["blue"] if xs[0, k] > 0 else bs.C["orange"]
    axa.plot(ts, xs[:, k], color=col, lw=0.6)
# スリットのある壁（t=0）
for (y0, y1) in [(-16, -2.5 - 2 * s), (-2.5 + 2 * s, 2.5 - 2 * s), (2.5 + 2 * s, 16)]:
    axa.plot([0, 0], [y0, y1], color=bs.INK, lw=4, solid_capstyle="butt")
axa.set_xlim(-0.03, 3.0)
axa.set_ylim(-16, 16)
axa.grid(False)
axa.set_ylabel("横方向の位置 $x$")
axa.set_xlabel("スリットからの距離（飛行時間 $t$ に比例）")
axa.set_title("(a) スリットの近く：灰色の濃淡は各距離での $|\\psi|^2$（各距離の最大値で規格化）", fontsize=9.5)

# (b) 全体
ax = fig.add_axes([0.09, 0.07, 0.58, 0.40])
for k in range(nline):
    col = bs.C["blue"] if xs[0, k] > 0 else bs.C["orange"]
    ax.plot(ts, xs[:, k], color=col, lw=0.9)
ax.axvspan(0, 3.0, color=bs.FILL_GRAY, zorder=0)
ax.text(1.5, 44, "(a) の範囲", fontsize=8, color=bs.INK2, ha="center")
ax.set_xlim(0, T)
ax.set_ylim(-48, 48)
ax.set_xlabel("スリットからの距離（飛行時間 $t$ に比例）")
ax.set_ylabel("横方向の位置 $x$")
ax.grid(False)
ax.set_title("(b) 遠くまで", fontsize=9.5)

ax2 = fig.add_axes([0.71, 0.07, 0.27, 0.40], sharey=ax)
yy2 = np.linspace(-48, 48, 800)
bins = np.linspace(-48, 48, 97)
h, e = np.histogram(xend, bins=bins, density=True)
ax2.barh(0.5 * (e[1:] + e[:-1]), h, height=np.diff(e), color=bs.FILL_BLUE, edgecolor=bs.C["blue"], lw=0.4,
         label="軌道の終点\n（12,000 個）")
ax2.plot(abs(psi(yy2, T)) ** 2, yy2, color=bs.INK, lw=1.4, label="$|\\psi(x,t)|^2$")
ax2.set_xlabel("確率密度")
ax2.tick_params(labelleft=False)
ax2.set_xlim(0, 0.055)
ax2.set_xticks([0, 0.02, 0.04])
ax2.legend(loc="upper right", fontsize=7.5, handlelength=1.2, bbox_to_anchor=(1.04, 1.02))
ax2.set_title("(c) 右端での分布", fontsize=9.5)
bs.save(fig, "fig-15-bohm-double-slit")
print("max |x_end| =", np.max(abs(xend)))
