"""第15章「実在論的な解釈」の検算（1）：ボーム力学。

実行: python3 checks/ch15_bohm.py

単位は hbar = m = 1。図 fig-15-bohm-* のスクリプト（figures/src/fig_15_bohm_*.py）は、ここと同じ波動関数・同じ数値（二重スリット s=0.25, d=5, T=10、SG s=1, kappa=3, T=4）を独立に実装している。

確かめること
1. 連続の方程式と確率の流れ j = Im(psi* d_x psi)（数値微分で）。
2. 自由なガウス波束の時間発展の解析解がシュレーディンガー方程式を満たすこと。
3. ガウス波束のボーム軌道：数値積分 = 解析解 x(t) = x0 sigma_t/sigma + p0 t。
4. 同変性：|psi_0|^2 で分布した初期位置が、時刻 t で |psi_t|^2 に分布すること
   （ガウス波束と二重スリットの両方。分位点を追跡する厳密な形と、乱数の形）。
5. 二重スリットの軌道は交差しない（順序が保たれる）。上半分から出た軌道は上半分にとどまる。
6. 終時刻 T での速度分布（飛行時間）と運動量分布 |psi~(p)|^2 の一致。
7. SG 装置のボーム模型：結果は初期位置の閾値 z* で決まり、磁場の向きを反転すると
   同じ初期位置から逆の結果が出る（文脈依存性）。
8. 2 粒子のエンタングルした波動関数で、粒子 1 の速度が粒子 2 の位置に依存すること。
"""
import numpy as np
from scipy.special import erf, erfinv

rng = np.random.default_rng(15)


# ---------------------------------------------------------------------------
# 自由なガウス波束（中心 c、初期幅 sigma、運動量 p0）
#   psi(x,0) = (2 pi s^2)^(-1/4) exp(-(x-c)^2/(4 s^2) + i p0 (x-c))
#   psi(x,t) = (2 pi s^2)^(-1/4) (s/sqrt(a)) exp(-(x-c-p0 t)^2/(4a) + i p0 (x-c) - i p0^2 t/2),
#   a = s^2 + i t/2
# ---------------------------------------------------------------------------
def gauss(x, t, c=0.0, s=1.0, p0=0.0):
    a = s**2 + 0.5j * t
    return ((2 * np.pi * s**2) ** -0.25 * s / np.sqrt(a)
            * np.exp(-(x - c - p0 * t) ** 2 / (4 * a) + 1j * p0 * (x - c) - 0.5j * p0**2 * t))


def dgauss(x, t, c=0.0, s=1.0, p0=0.0):
    a = s**2 + 0.5j * t
    return (-(x - c - p0 * t) / (2 * a) + 1j * p0) * gauss(x, t, c, s, p0)


def sigma_t(t, s=1.0):
    return s * np.sqrt(1 + (t / (2 * s**2)) ** 2)


# 1-2. シュレーディンガー方程式と連続の方程式（数値微分）
x = np.linspace(-8, 8, 4001)
dx = x[1] - x[0]
for (s, p0) in [(1.0, 0.0), (0.7, 1.3)]:
    t, dt = 0.9, 1e-5
    ps = gauss(x, t, 0.3, s, p0)
    dpsi_dt = (gauss(x, t + dt, 0.3, s, p0) - gauss(x, t - dt, 0.3, s, p0)) / (2 * dt)
    d2 = (np.roll(ps, -1) - 2 * ps + np.roll(ps, 1)) / dx**2
    inner = slice(5, -5)
    assert np.allclose((1j * dpsi_dt)[inner], (-0.5 * d2)[inner], atol=1e-5)  # i dpsi/dt = -(1/2) d2psi
    rho = lambda tt: abs(gauss(x, tt, 0.3, s, p0)) ** 2
    j = np.imag(np.conj(ps) * dgauss(x, t, 0.3, s, p0))
    drho_dt = (rho(t + dt) - rho(t - dt)) / (2 * dt)
    dj_dx = np.gradient(j, dx)
    assert np.allclose(drho_dt[inner], -dj_dx[inner], atol=1e-5)  # 連続の方程式
    # v = j/rho = Im(psi'/psi)
    v = j / abs(ps) ** 2
    assert np.allclose(v, np.imag(dgauss(x, t, 0.3, s, p0) / ps))
    # 規格化と幅
    assert np.isclose(np.sum(abs(ps) ** 2) * dx, 1.0, atol=1e-8)
    m1 = np.sum(x * abs(ps) ** 2) * dx
    m2 = np.sum((x - m1) ** 2 * abs(ps) ** 2) * dx
    assert np.isclose(np.sqrt(m2), sigma_t(t, s), atol=1e-6)
    assert np.isclose(m1, 0.3 + p0 * t, atol=1e-8)
# 平面波では v = p
pw = lambda xx: np.exp(1j * 2.5 * xx)
assert np.allclose(np.imag(1j * 2.5 * pw(x) / pw(x)), 2.5)


# ---------------------------------------------------------------------------
# 軌道の積分（RK4、多数の粒子を同時に）
# ---------------------------------------------------------------------------
def integrate(vel, x0, T, n=4000, save=200):
    xs = np.array(x0, dtype=float)
    h = T / n
    out_t, out_x = [0.0], [xs.copy()]
    t = 0.0
    for k in range(n):
        k1 = vel(xs, t)
        k2 = vel(xs + 0.5 * h * k1, t + 0.5 * h)
        k3 = vel(xs + 0.5 * h * k2, t + 0.5 * h)
        k4 = vel(xs + h * k3, t + h)
        xs = xs + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        t += h
        if (k + 1) % max(1, n // save) == 0:
            out_t.append(t)
            out_x.append(xs.copy())
    return np.array(out_t), np.array(out_x)


# 3. ガウス波束の軌道
s, p0, T = 1.0, 0.0, 6.0
velG = lambda xx, tt: np.imag(dgauss(xx, tt, 0.0, s, p0) / gauss(xx, tt, 0.0, s, p0))
x0 = np.linspace(-2.5, 2.5, 11)
tt, xx = integrate(velG, x0, T)
for k, t in enumerate(tt):
    assert np.allclose(xx[k], x0 * sigma_t(t, s) / s, atol=1e-7)
s2, p02 = 0.6, 1.5
velG2 = lambda xx_, t_: np.imag(dgauss(xx_, t_, 0.0, s2, p02) / gauss(xx_, t_, 0.0, s2, p02))
tt2, xx2 = integrate(velG2, x0 * s2, 5.0)
assert np.allclose(xx2[-1], x0 * s2 * sigma_t(5.0, s2) / s2 + p02 * 5.0, atol=1e-7)
# 初期速度は p0（中心）だけでなく全員 p0：t=0 で v = p0
assert np.allclose(velG2(x0, 0.0), p02)
# 数値例（本文）：sigma=1, t=6 で sigma_t = sqrt(10) = 3.162
assert np.isclose(sigma_t(6.0, 1.0), np.sqrt(10))
assert np.isclose(sigma_t(2.0, 1.0), np.sqrt(2))
# 遠方での速度 x/t -> x0/(2 s^2)。x0 ~ N(0, s^2) なら速度 ~ N(0, 1/(4 s^2)) = |psi~(p)|^2
tl = 1e4
assert np.isclose(x0[-1] * sigma_t(tl, s) / s / tl, x0[-1] / (2 * s**2), rtol=1e-6)

# 4a. 同変性（ガウス）：分位点は分位点のまま
N = 2001
u = (np.arange(N) + 0.5) / N
x0q = s * np.sqrt(2) * erfinv(2 * u - 1)
_, xq = integrate(velG, x0q, T, n=2000, save=4)
F = 0.5 * (1 + erf(xq[-1] / (np.sqrt(2) * sigma_t(T, s))))
assert np.max(abs(F - u)) < 1e-9


# ---------------------------------------------------------------------------
# 二重スリット：t=0 で x=±d/2 にある 2 つのガウス波束の重ね合わせ
# ---------------------------------------------------------------------------
DS = dict(s=0.25, d=5.0, T=10.0)
s_ds, d_ds, T_ds = DS["s"], DS["d"], DS["T"]
norm_ds = 1 / np.sqrt(2 * (1 + np.exp(-d_ds**2 / (8 * s_ds**2))))


def psi_ds(x_, t_):
    return norm_ds * (gauss(x_, t_, d_ds / 2, s_ds) + gauss(x_, t_, -d_ds / 2, s_ds))


def dpsi_ds(x_, t_):
    return norm_ds * (dgauss(x_, t_, d_ds / 2, s_ds) + dgauss(x_, t_, -d_ds / 2, s_ds))


def vel_ds(x_, t_):
    return np.imag(dpsi_ds(x_, t_) / psi_ds(x_, t_))


xg = np.linspace(-200, 200, 400001)
dxg = xg[1] - xg[0]


def cdf_ds(t_):
    p = abs(psi_ds(xg, t_)) ** 2
    c = np.cumsum(p) * dxg
    return c / c[-1]


assert np.isclose(np.sum(abs(psi_ds(xg, 0.0)) ** 2) * dxg, 1.0, atol=1e-6)
assert np.isclose(np.sum(abs(psi_ds(xg, T_ds)) ** 2) * dxg, 1.0, atol=1e-6)


def ds_trajectories(n_traj, n_steps=20000, save=400, quantile=True, seed=None):
    if quantile:
        uu = (np.arange(n_traj) + 0.5) / n_traj
    else:
        uu = np.sort(np.random.default_rng(seed).random(n_traj))
    c0 = cdf_ds(0.0)
    x0_ = np.interp(uu, c0, xg)
    tt_, xx_ = integrate(vel_ds, x0_, T_ds, n=n_steps, save=save)
    return uu, tt_, xx_


if __name__ == "__main__":
    # 4b. 同変性（二重スリット、分位点）
    uq, tq, xq = ds_trajectories(801, n_steps=20000, save=10)
    FT = np.interp(xq[-1], xg, cdf_ds(T_ds))
    err_q = np.max(abs(FT - uq))
    assert err_q < 2e-3, err_q
    # 途中の時刻でも
    for k in [3, 6]:
        Fk = np.interp(xq[k], xg, cdf_ds(tq[k]))
        assert np.max(abs(Fk - uq)) < 2e-3
    # 5. 軌道は交差しない（順序が保たれる）・中心線を越えない
    assert np.all(np.diff(xq, axis=1) > 0)
    assert np.all(np.sign(xq[-1]) == np.sign(xq[0]))
    # 4c. 乱数の初期位置：終点のヒストグラムと |psi_T|^2（コルモゴロフ–スミルノフ距離）
    ur, tr, xr = ds_trajectories(20000, n_steps=8000, save=2, quantile=False, seed=3)
    xs_sorted = np.sort(xr[-1])
    Femp = (np.arange(1, xs_sorted.size + 1)) / xs_sorted.size
    Fth = np.interp(xs_sorted, xg, cdf_ds(T_ds))
    ks = np.max(abs(Femp - Fth))
    assert ks < 1.36 / np.sqrt(xs_sorted.size) * 1.2, ks  # 95% 水準の目安
    # 干渉縞の間隔（遠方）：2 pi T / d
    p = abs(psi_ds(xg, T_ds)) ** 2
    sel = (xg > -20) & (xg < 20)
    pk = xg[sel][1:-1][(p[sel][1:-1] > p[sel][:-2]) & (p[sel][1:-1] > p[sel][2:])]
    spacing = np.median(np.diff(pk))
    assert abs(spacing - 2 * np.pi * T_ds / d_ds) / (2 * np.pi * T_ds / d_ds) < 0.03, spacing
    print(f"二重スリット: 分位点の最大ずれ {err_q:.1e}, KS 距離 {ks:.4f}, 縞の間隔 {spacing:.2f} (2πT/d={2*np.pi*T_ds/d_ds:.2f})")

# 二重スリットの縞の間隔：二つの波束の位相差 x d T / (4 s^2 sigma_T^2) から 2π/係数
coef = d_ds * T_ds / (4 * s_ds**2 * sigma_t(T_ds, s_ds) ** 2)
assert np.isclose(2 * np.pi / coef, 12.568, atol=1e-3)
assert np.isclose(2 * np.pi * T_ds / d_ds, 12.566, atol=1e-3)

# ---------------------------------------------------------------------------
# 6. SG 装置のボーム模型（1 次元 z、瞬間的な運動量の付与 ±kappa の後、自由に飛ぶ）
#   psi = alpha phi_{+s kappa}(z,t)|0> + beta phi_{-s kappa}(z,t)|1>,  s = +1（通常）/ -1（反転）
#   v = Im(psi^dagger d_z psi) / (psi^dagger psi)
# ---------------------------------------------------------------------------
SG = dict(s=1.0, kappa=3.0, T=4.0)


def vel_sg(z, t, alpha, beta, sign):
    g_up = gauss(z, t, 0.0, SG["s"], sign * SG["kappa"])
    g_dn = gauss(z, t, 0.0, SG["s"], -sign * SG["kappa"])
    dg_up = dgauss(z, t, 0.0, SG["s"], sign * SG["kappa"])
    dg_dn = dgauss(z, t, 0.0, SG["s"], -sign * SG["kappa"])
    num = abs(alpha) ** 2 * np.imag(np.conj(g_up) * dg_up) + abs(beta) ** 2 * np.imag(np.conj(g_dn) * dg_dn)
    den = abs(alpha) ** 2 * abs(g_up) ** 2 + abs(beta) ** 2 * abs(g_dn) ** 2
    return num / den


for (al2, sign) in [(0.5, +1), (0.5, -1), (0.7, +1), (0.7, -1)]:
    al, be = np.sqrt(al2), np.sqrt(1 - al2)
    z0 = np.linspace(-3, 3, 241)
    _, zz = integrate(lambda z, t: vel_sg(z, t, al, be, sign), z0, SG["T"], n=4000, save=4)
    up = zz[-1] > 0
    # 閾値 z*：上側の割合が「上へ行く成分の重み」に等しい
    w_up = al2 if sign > 0 else 1 - al2
    zstar = SG["s"] * np.sqrt(2) * erfinv(2 * (1 - w_up) - 1)
    assert np.all(up == (z0 > zstar + 1e-9)) or np.all(up[abs(z0 - zstar) > 0.03] == (z0[abs(z0 - zstar) > 0.03] > zstar))
    assert np.all(np.diff(zz[-1]) > 0)  # 交差しない
    if al2 == 0.5:
        assert np.isclose(zstar, 0.0)
# alpha^2 = 0.7 のとき z* = sigma * Phi^{-1}(0.3) = -0.5244 sigma
assert np.isclose(np.sqrt(2) * erfinv(2 * 0.3 - 1), -0.5244, atol=1e-4)
# 同じ初期位置 z0 = 0.5 から：通常の向きでは上（+1）、反転では上だが上は -1
for sign, expect_result in [(+1, +1), (-1, -1)]:
    _, zz = integrate(lambda z, t: vel_sg(z, t, np.sqrt(0.5), np.sqrt(0.5), sign), [0.5], SG["T"], n=4000, save=4)
    went_up = zz[-1][0] > 0
    result = (+1 if went_up else -1) * sign  # 上の出口は通常 +1、反転すると -1
    assert went_up and result == expect_result

# ---------------------------------------------------------------------------
# 8. 2 粒子の非局所性：psi(x1,x2) = [g_a(x1) g_a(x2) + g_b(x1) g_b(x2)]/N
#    粒子 1 の速度は x2 に依存する。積状態なら依存しない。
# ---------------------------------------------------------------------------
def v1_entangled(x1, x2, t=1.0):
    ga1, gb1 = gauss(x1, t, -2, 1, +1.0), gauss(x1, t, 2, 1, -1.0)
    ga2, gb2 = gauss(x2, t, -2, 1, 0.0), gauss(x2, t, 2, 1, 0.0)
    dga1, dgb1 = dgauss(x1, t, -2, 1, +1.0), dgauss(x1, t, 2, 1, -1.0)
    psi = ga1 * ga2 + gb1 * gb2
    return np.imag((dga1 * ga2 + dgb1 * gb2) / psi)


def v1_product(x1, x2, t=1.0):
    ga1, gb1 = gauss(x1, t, -2, 1, +1.0), gauss(x1, t, 2, 1, -1.0)
    dga1, dgb1 = dgauss(x1, t, -2, 1, +1.0), dgauss(x1, t, 2, 1, -1.0)
    return np.imag((dga1 + dgb1) / (ga1 + gb1)) + 0 * x2


assert abs(v1_entangled(0.0, -2.0) - v1_entangled(0.0, 2.0)) > 0.5
assert np.isclose(v1_product(0.0, -2.0), v1_product(0.0, 2.0))

print("ch15 bohm: all checks passed")
