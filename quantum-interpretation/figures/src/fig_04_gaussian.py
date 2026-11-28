"""図 fig-04-gaussian: ガウス波束の位置分布と運動量分布（ħ=1）。幅の異なる 2 つの波束を比べる。"""
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

hb = 1.0
x = np.linspace(-4, 4, 800)
p = np.linspace(-4, 4, 800)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.1), sharey=False)
for k, sig in enumerate((0.5, 1.0)):
    rho_x = np.exp(-x**2 / (2 * sig**2)) / np.sqrt(2 * np.pi * sig**2)
    sp = hb / (2 * sig)
    rho_p = np.exp(-p**2 / (2 * sp**2)) / np.sqrt(2 * np.pi * sp**2)
    lab = rf"$\sigma={sig:g}$"
    a1.plot(x, rho_x, color=bs.SERIES[k], label=lab)
    a2.plot(p, rho_p, color=bs.SERIES[k], label=rf"$\sigma={sig:g}$（$\Delta p={sp:g}$）")
    # 幅の目印
    yv = np.exp(-0.5) / np.sqrt(2 * np.pi * sig**2)
    a1.annotate("", xy=(sig, yv), xytext=(-sig, yv),
                arrowprops=dict(arrowstyle="<->", color=bs.SERIES[k], lw=1.0, mutation_scale=8))
    yp = np.exp(-0.5) / np.sqrt(2 * np.pi * sp**2)
    a2.annotate("", xy=(sp, yp), xytext=(-sp, yp),
                arrowprops=dict(arrowstyle="<->", color=bs.SERIES[k], lw=1.0, mutation_scale=8))
a1.text(0.72, 0.47, r"$2\Delta x$", fontsize=9, color=bs.INK)
a1.set_xlabel(r"位置 $x$")
a1.set_ylabel(r"確率密度 $|\psi(x)|^2$")
a1.set_title("位置の分布", fontsize=10)
a1.legend(loc="upper right")
a2.set_xlabel(r"運動量 $p$（$p_0=0$）")
a2.set_ylabel(r"確率密度 $|\tilde\psi(p)|^2$")
a2.set_title("運動量の分布", fontsize=10)
a2.legend(loc="upper left", fontsize=8.2)
fig.text(0.5, -0.04, r"どちらの波束でも $\Delta x\,\Delta p=\hbar/2$（ここでは $\hbar=1$）", ha="center",
         fontsize=9.5, color=bs.INK)
fig.tight_layout()
bs.save(fig, "fig-04-gaussian")
