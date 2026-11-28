"""図15: 自由なガウス波束のボーム軌道（解析解と数値積分）と、遠方での速度の分布。

単位 hbar = m = 1、初期幅 sigma = 1、p0 = 0。解析解 x(t) = x0 sigma_t / sigma。
検算は checks/ch15_bohm.py。
"""
import numpy as np
from scipy.special import erfinv
import bookstyle as bs

s = 1.0


def sig_t(t):
    return s * np.sqrt(1 + (t / (2 * s**2)) ** 2)


def gauss(x, t):
    a = s**2 + 0.5j * t
    return (2 * np.pi * s**2) ** -0.25 * s / np.sqrt(a) * np.exp(-x**2 / (4 * a))


def vel(x, t):
    a = s**2 + 0.5j * t
    return np.imag(-x / (2 * a))


T = 8.0
n = 21
u = (np.arange(n) + 0.5) / n
x0 = s * np.sqrt(2) * erfinv(2 * u - 1)
h = T / 2000
ts = [0.0]; xs = [x0.copy()]; xx = x0.copy(); t = 0.0
for k in range(2000):
    k1 = vel(xx, t); k2 = vel(xx + 0.5 * h * k1, t + 0.5 * h); k3 = vel(xx + 0.5 * h * k2, t + 0.5 * h); k4 = vel(xx + h * k3, t + h)
    xx = xx + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; t += h
    ts.append(t); xs.append(xx.copy())
ts = np.array(ts); xs = np.array(xs)
assert np.allclose(xs, x0[None, :] * sig_t(ts)[:, None] / s, atol=1e-8)

fig = bs.plt.figure(figsize=(6.6, 3.3))
ax = fig.add_axes([0.08, 0.15, 0.52, 0.74])
tt = np.linspace(0, T, 300)
yy = np.linspace(-14, 14, 500)
img = np.array([abs(gauss(yy, t)) ** 2 / np.max(abs(gauss(yy, t)) ** 2) for t in tt]).T
ax.imshow(img, extent=[0, T, -14, 14], origin="lower", aspect="auto", cmap="Greys", vmin=0, vmax=1.25, alpha=0.75)
for k in range(n):
    ax.plot(ts, xs[:, k], color=bs.C["blue"], lw=1.0)
ax.plot(tt, sig_t(tt), color=bs.C["orange"], lw=1.6, ls="--", label="$\\pm\\sigma_t$")
ax.plot(tt, -sig_t(tt), color=bs.C["orange"], lw=1.6, ls="--")
ax.set_xlim(0, T); ax.set_ylim(-14, 14)
ax.grid(False)
ax.set_xlabel("時刻 $t$（$\\hbar=m=\\sigma=1$ の単位）")
ax.set_ylabel("位置 $x$")
ax.legend(loc="upper left", fontsize=8.5)
ax.set_title("(a) 軌道（線の密度は確率に比例）", fontsize=9.5)

ax2 = fig.add_axes([0.70, 0.15, 0.28, 0.74])
# 遠方での速度 x(t)/t の分布（t=200 の解析解）と、運動量の分布 |psi~(p)|^2
rng = np.random.default_rng(2)
x0r = rng.normal(0, s, 20000)
tl = 200.0
vend = x0r * sig_t(tl) / s / tl
bins = np.linspace(-2, 2, 41)
ax2.hist(vend, bins=bins, density=True, color=bs.FILL_BLUE, edgecolor=bs.C["blue"], lw=0.5, label="$mQ(t)/t$\n（$t=200$）")
pp = np.linspace(-2, 2, 300)
sp = 1 / (2 * s)
ax2.plot(pp, np.exp(-pp**2 / (2 * sp**2)) / np.sqrt(2 * np.pi * sp**2), color=bs.INK, lw=1.4, label="$|\\tilde\\psi(p)|^2$")
ax2.set_xlabel("$mQ(t)/t$ と運動量 $p$")
ax2.set_ylabel("確率密度")
ax2.legend(loc="upper right", fontsize=7.5, handlelength=1.2, bbox_to_anchor=(1.08, 1.02))
ax2.set_ylim(0, 1.15)
ax2.set_title("(b) 遠方での速度の分布", fontsize=9.5)
bs.save(fig, "fig-15-bohm-gaussian")
