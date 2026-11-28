"""図15: SG 装置のボーム模型と文脈依存性。磁場の勾配の向きだけが違う 2 つの装置で、同じ初期位置の
粒子が逆の結果を出す（アルバートの例。SEP "Bohmian Mechanics" による）。

模型：1 次元の z だけを考え、磁石を通る間の運動量の付与を t=0 の瞬間的な ±kappa で近似し、その後は自由に飛ぶ。
スピン状態は |+> = (|0>+|1>)/sqrt2。v = Im(psi^† d_z psi)/(psi^† psi)。検算は checks/ch15_bohm.py。
"""
import numpy as np
from scipy.special import erfinv
import bookstyle as bs

s, kap, T = 1.0, 3.0, 4.0


def gauss(z, t, p0):
    a = s**2 + 0.5j * t
    return (2 * np.pi * s**2) ** -0.25 * s / np.sqrt(a) * np.exp(-(z - p0 * t) ** 2 / (4 * a) + 1j * p0 * z - 0.5j * p0**2 * t)


def dgauss(z, t, p0):
    a = s**2 + 0.5j * t
    return (-(z - p0 * t) / (2 * a) + 1j * p0) * gauss(z, t, p0)


def vel(z, t, sign, w0=0.5):
    w1 = 1 - w0
    gu, gd = gauss(z, t, sign * kap), gauss(z, t, -sign * kap)
    num = w0 * np.imag(np.conj(gu) * dgauss(z, t, sign * kap)) + w1 * np.imag(np.conj(gd) * dgauss(z, t, -sign * kap))
    return num / (w0 * abs(gu) ** 2 + w1 * abs(gd) ** 2)


def run(z0, sign, n=4000):
    h = T / n
    zz = np.array(z0, float); t = 0.0; ts = [0.0]; out = [zz.copy()]
    for k in range(n):
        f = lambda z, tt: vel(z, tt, sign)
        k1 = f(zz, t); k2 = f(zz + 0.5 * h * k1, t + 0.5 * h); k3 = f(zz + 0.5 * h * k2, t + 0.5 * h); k4 = f(zz + h * k3, t + h)
        zz = zz + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; t += h
        if (k + 1) % 20 == 0:
            ts.append(t); out.append(zz.copy())
    return np.array(ts), np.array(out)


n = 24
u = (np.arange(n) + 0.5) / n
z0 = s * np.sqrt(2) * erfinv(2 * u - 1)
fig, axes = bs.plt.subplots(1, 2, figsize=(6.6, 3.4), sharey=True)
for ax, sign, title in [(axes[0], +1, "(a) 通常の向きの装置"), (axes[1], -1, "(b) 磁場の勾配を反転した装置")]:
    ts, zs = run(z0, sign)
    for k in range(n):
        ax.plot(ts, zs[:, k], color=bs.C["blue"] if zs[-1, k] > 0 else bs.C["orange"], lw=0.9)
    ts1, z1 = run([0.5], sign)
    ax.plot(ts1, z1[:, 0], color=bs.INK, lw=2.2)
    ax.plot([0], [0.5], "o", color=bs.INK, ms=5)
    up_res, dn_res = ("+1", "−1") if sign > 0 else ("−1", "+1")
    up_spin, dn_spin = ("$|0\\rangle$", "$|1\\rangle$") if sign > 0 else ("$|1\\rangle$", "$|0\\rangle$")
    ax.text(0.08, 14.6, f"上の出口：結果 {up_res}\n（{up_spin} の波束）", ha="left", va="top", fontsize=8.5, color=bs.INK, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.text(0.08, -14.6, f"下の出口：結果 {dn_res}\n（{dn_spin} の波束）", ha="left", va="bottom", fontsize=8.5, color=bs.INK, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.set_title(title, fontsize=9.5)
    ax.set_xlabel("磁石を出てからの時間 $t$")
    ax.set_xlim(0, T); ax.set_ylim(-15, 15)
    ax.grid(False)
axes[0].set_ylabel("原子の位置 $z$")
axes[0].annotate("$z_0=0.5$ から\n出発した粒子", xy=(0.05, 0.6), xytext=(0.6, 5.2), fontsize=8.5, color=bs.INK,
                 arrowprops=dict(arrowstyle="-|>", color=bs.INK2, lw=1))
fig.tight_layout()
bs.save(fig, "fig-15-bohm-sg")
