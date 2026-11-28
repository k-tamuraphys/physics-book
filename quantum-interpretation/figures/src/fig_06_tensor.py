"""図6.x: 状態を指定するのに必要な実数の個数。古典の n 粒子（純粋状態）、n 個の古典ビットの確率分布、
n 量子ビットの純粋状態。縦軸は対数。"""
import numpy as np
import bookstyle as bs

n = np.arange(1, 21)
fig, ax = bs.figure(6.0, 3.4)
ax.semilogy(n, 6 * n, "o-", color=bs.C["blue"], ms=5, label="古典の $n$ 粒子の純粋状態：$6n$")
ax.semilogy(n, 2.0 ** n - 1, "s-", color=bs.C["orange"], ms=5, label="$n$ 個の古典ビットの確率分布：$2^n-1$")
ax.semilogy(n, 2.0 ** (n + 1) - 2, "^-", color=bs.C["aqua"], ms=5, label="$n$ 量子ビットの純粋状態：$2^{n+1}-2$")
ax.set_xlabel("部分系の個数 $n$")
ax.set_ylabel("必要な実数の個数")
ax.set_xticks([1, 5, 10, 15, 20])
ax.legend(loc="upper left", labelcolor=bs.INK)
ax.text(20.3, 6 * 20, "$6n$", color=bs.INK2, va="center", fontsize=9)
ax.text(20.3, 2.0 ** 21, "$2^{n+1}-2$", color=bs.INK2, va="center", fontsize=9)
ax.text(20.3, 2.0 ** 20 / 1.6, "$2^n-1$", color=bs.INK2, va="center", fontsize=9)
ax.set_xlim(0.5, 22.5)
bs.save(fig, "fig-06-tensor")
