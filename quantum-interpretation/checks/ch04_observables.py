"""第4章の数値・恒等式の検算。

実行: python3 checks/ch04_observables.py
"""
import numpy as np

rng = np.random.default_rng(4)
s2 = np.sqrt(2.0)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.array([[1, 0], [0, -1]], dtype=complex)
ket0 = np.array([1, 0], dtype=complex)
ket1 = np.array([0, 1], dtype=complex)
plus = (ket0 + ket1) / s2
minus = (ket0 - ket1) / s2
plus_i = (ket0 + 1j * ket1) / s2
minus_i = (ket0 - 1j * ket1) / s2


def dag(M):
    return M.conj().T


def outer(a, b):
    return np.outer(a, b.conj())


def ev(A, psi):
    return np.vdot(psi, A @ psi)


def sd(A, psi):
    m = ev(A, psi).real
    return np.sqrt(max(ev(A @ A, psi).real - m**2, 0))


def comm(A, B):
    return A @ B - B @ A


def rand_state(d=2):
    z = rng.normal(size=d) + 1j * rng.normal(size=d)
    return z / np.linalg.norm(z)


def rand_herm(d=2):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (z + dag(z)) / 2


def up(theta, phi):
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])


def down(theta, phi):
    return np.array([np.sin(theta / 2), -np.exp(1j * phi) * np.cos(theta / 2)])


def nvec(theta, phi):
    return np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])


# ---------------------------------------------------------------
# sec:04-observable 外積・射影・スペクトル分解
P0, P1 = outer(ket0, ket0), outer(ket1, ket1)
assert np.allclose(P0 @ P0, P0) and np.allclose(P0 + P1, I2) and np.allclose(P0 @ P1, 0)
Pp = outer(plus, plus)
assert np.allclose(Pp, np.array([[1, 1], [1, 1]]) / 2)
assert np.allclose(Pp @ Pp, Pp) and np.allclose(dag(Pp), Pp)
# 外積の作用: |a><b| |c> = <b|c> |a>
a, b, c = rand_state(), rand_state(), rand_state()
assert np.allclose(outer(a, b) @ c, np.vdot(b, c) * a)
# (|a><b|)^† = |b><a|
assert np.allclose(dag(outer(a, b)), outer(b, a))
# (A|psi>)^† = <psi|A^† : <phi|(A|psi>) = <A^† phi|psi>
A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
assert np.isclose(np.vdot(a, A @ b), np.vdot(dag(A) @ a, b))
# (AB)^† = B^† A^†
Bm = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
assert np.allclose(dag(A @ Bm), dag(Bm) @ dag(A))
# sigma_z = |0><0| - |1><1|, sigma_x = |+><+| - |-><-|, sigma_y = |+i><+i| - |-i><-i|
assert np.allclose(sz, P0 - P1)
assert np.allclose(sx, outer(plus, plus) - outer(minus, minus))
assert np.allclose(sy, outer(plus_i, plus_i) - outer(minus_i, minus_i))
# 2x2 エルミート行列の固有値の公式
for _ in range(200):
    H = rand_herm()
    aa, dd, cc = H[0, 0].real, H[1, 1].real, H[0, 1]
    lam = (aa + dd) / 2 + np.array([-1, 1]) * np.sqrt(((aa - dd) / 2) ** 2 + abs(cc) ** 2)
    w, V = np.linalg.eigh(H)
    assert np.allclose(w, lam)
    assert np.allclose(dag(V) @ V, I2)
    # スペクトル分解
    assert np.allclose(H, sum(w[k] * outer(V[:, k], V[:, k]) for k in range(2)))
    # 一般形 a0 I + a.sigma
    a0 = np.trace(H).real / 2
    av = [np.trace(H @ s).real / 2 for s in (sx, sy, sz)]
    assert np.allclose(H, a0 * I2 + av[0] * sx + av[1] * sy + av[2] * sz)
    assert np.allclose(lam, a0 + np.array([-1, 1]) * np.linalg.norm(av))
# 例: A = [[2, 1-i],[1+i, 3]] の固有値は 1, 4
Aex = np.array([[2, 1 - 1j], [1 + 1j, 3]])
w, V = np.linalg.eigh(Aex)
assert np.allclose(w, [1, 4])
v4 = np.array([1 - 1j, 2]) / np.sqrt(6)
v1 = np.array([-2, 1 + 1j]) / np.sqrt(6)
assert np.allclose(Aex @ v4, 4 * v4) and np.allclose(Aex @ v1, 1 * v1)
assert np.isclose(np.vdot(v1, v4), 0)
assert np.allclose(Aex, 4 * outer(v4, v4) + 1 * outer(v1, v1))

# ---------------------------------------------------------------
# sec:04-general-postulates
psi = np.array([3, 4j]) / 5
# sigma_z 測定
assert np.isclose(ev(P0, psi).real, 9 / 25)
assert np.isclose(ev(sz, psi).real, 9 / 25 - 16 / 25)
assert np.isclose(sd(sz, psi), np.sqrt(1 - (7 / 25) ** 2))
assert np.isclose(sd(sz, psi), 24 / 25)
# 期待値の 2 通りの計算
for _ in range(100):
    H = rand_herm()
    ps = rand_state()
    w, V = np.linalg.eigh(H)
    prs = [abs(np.vdot(V[:, k], ps)) ** 2 for k in range(2)]
    assert np.isclose(sum(w * prs), ev(H, ps).real)
    var1 = sum(prs * (w - sum(w * prs)) ** 2)
    assert np.isclose(var1, sd(H, ps) ** 2)
# 3 次元の縮退した例: A = diag(1, 1, -1)
A3 = np.diag([1.0, 1.0, -1.0]).astype(complex)
P_plus = np.diag([1, 1, 0]).astype(complex)
P_minus = np.diag([0, 0, 1]).astype(complex)
assert np.allclose(A3, 1 * P_plus - 1 * P_minus)
psiA = np.array([1, 1, 1]) / np.sqrt(3)
psiB = np.array([1, -1, 1]) / np.sqrt(3)
for ps in (psiA, psiB):
    pr = ev(P_plus, ps).real
    assert np.isclose(pr, 2 / 3)
postA = P_plus @ psiA / np.sqrt(2 / 3)
postB = P_plus @ psiB / np.sqrt(2 / 3)
assert np.allclose(postA, np.array([1, 1, 0]) / s2)
assert np.allclose(postB, np.array([1, -1, 0]) / s2)
assert np.isclose(abs(np.vdot(postA, postB)), 0)  # 直交: 測定後の状態が元に依存する
# 測定後の状態で再測定すると確率 1
assert np.isclose(ev(P_plus, postA).real, 1)

# ---------------------------------------------------------------
# sec:04-pauli
for s in (sx, sy, sz):
    assert np.allclose(s @ s, I2) and np.allclose(dag(s), s)
    assert np.isclose(np.trace(s), 0)
assert np.allclose(sx @ sy, 1j * sz)
assert np.allclose(comm(sx, sy), 2j * sz)
assert np.allclose(comm(sy, sz), 2j * sx)
assert np.allclose(comm(sz, sx), 2j * sy)
# 反交換
assert np.allclose(sx @ sy + sy @ sx, 0)
for _ in range(200):
    th, ph = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
    n = nvec(th, ph)
    sn = n[0] * sx + n[1] * sy + n[2] * sz
    expected = np.array([[np.cos(th), np.sin(th) * np.exp(-1j * ph)],
                         [np.sin(th) * np.exp(1j * ph), -np.cos(th)]])
    assert np.allclose(sn, expected)
    assert np.allclose(sn @ up(th, ph), up(th, ph))
    assert np.allclose(sn @ down(th, ph), -down(th, ph))
    # 期待値ベクトル = n
    u = up(th, ph)
    assert np.allclose([ev(s, u).real for s in (sx, sy, sz)], n)
    assert np.isclose(ev(sz, u).real, np.cos(th))
    # 方向 m の測定の期待値 = n.m = cos Theta
    t2, p2 = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
    m = nvec(t2, p2)
    sm = m[0] * sx + m[1] * sy + m[2] * sz
    assert np.isclose(ev(sm, u).real, n @ m)
    assert np.isclose(sd(sm, u), np.sqrt(1 - (n @ m) ** 2))

# ---------------------------------------------------------------
# sec:04-commutator
# 可換なら同時固有基底: 例 A = sz, B = 2 I + 3 sz
Bc = 2 * I2 + 3 * sz
assert np.allclose(comm(sz, Bc), 0)
# 同時固有基底を持つ行列は可換
for _ in range(50):
    Q, _r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    A_ = Q @ np.diag(rng.normal(size=2)) @ dag(Q)
    B_ = Q @ np.diag(rng.normal(size=2)) @ dag(Q)
    assert np.allclose(comm(A_, B_), 0)
# 順序の違う逐次測定の同時分布: |0> から
def seq_joint(first_basis, second_basis, ps):
    out = {}
    for j, e in enumerate(first_basis):
        p1 = abs(np.vdot(e, ps)) ** 2
        for k, f in enumerate(second_basis):
            out[(j, k)] = p1 * abs(np.vdot(f, e)) ** 2
    return out


zb, xb = [ket0, ket1], [plus, minus]
J_zx = seq_joint(zb, xb, ket0)
J_xz = seq_joint(xb, zb, ket0)
assert np.allclose([J_zx[(0, 0)], J_zx[(0, 1)], J_zx[(1, 0)], J_zx[(1, 1)]], [0.5, 0.5, 0, 0])
assert np.allclose([J_xz[(0, 0)], J_xz[(0, 1)], J_xz[(1, 0)], J_xz[(1, 1)]], [0.25] * 4)
# 可換な場合 (sz と 2I+3sz) は順序によらない（ともに z 基底）
# sz の固有ベクトルは sx の固有ベクトルでない
for e in zb:
    v = sx @ e
    assert np.isclose(abs(np.vdot(e, v)), 0)  # sx|0> = |1> は |0> に平行でない

# ---------------------------------------------------------------
# sec:04-uncertainty
# コーシー–シュワルツ
for _ in range(500):
    u, v = rng.normal(size=2) + 1j * rng.normal(size=2), rng.normal(size=2) + 1j * rng.normal(size=2)
    assert abs(np.vdot(u, v)) ** 2 <= np.vdot(u, u).real * np.vdot(v, v).real + 1e-12
# ロバートソン（2 次元と 3 次元、ランダム）
for d in (2, 3, 5):
    for _ in range(500):
        A_, B_, ps = rand_herm(d), rand_herm(d), rand_state(d)
        lhs = sd(A_, ps) * sd(B_, ps)
        rhs = 0.5 * abs(ev(comm(A_, B_), ps))
        assert lhs >= rhs - 1e-10
        # <[A,B]> は純虚数
        assert abs(ev(comm(A_, B_), ps).real) < 1e-10
        # 証明の途中式: Im<u|v> = <[A,B]>/(2i)
        uu = (A_ - ev(A_, ps).real * np.eye(d)) @ ps
        vv = (B_ - ev(B_, ps).real * np.eye(d)) @ ps
        assert np.isclose(np.vdot(uu, vv).imag, (ev(comm(A_, B_), ps) / 2j).real)
        assert np.isclose(np.vdot(uu, uu).real, sd(A_, ps) ** 2)
# |0> で sx, sy: 等号
assert np.isclose(sd(sx, ket0) * sd(sy, ket0), 1)
assert np.isclose(0.5 * abs(ev(comm(sx, sy), ket0)), 1)
# 図 fig-04-uncertainty の曲線: phi = 0 と phi = pi/4
for th in np.linspace(0, np.pi, 50):
    for ph in (0, np.pi / 4):
        u = up(th, ph)
        x, y, z = nvec(th, ph)
        assert np.isclose(sd(sx, u) * sd(sy, u), np.sqrt((1 - x**2) * (1 - y**2)))
        assert np.isclose(0.5 * abs(ev(comm(sx, sy), u)), abs(z))
    u = up(th, np.pi / 4)
    assert np.isclose(sd(sx, u) * sd(sy, u), 1 - np.sin(th) ** 2 / 2)
# 赤道上の |+> では下限 0 だが、sx は確定し sy は最大のばらつき
assert np.isclose(sd(sx, plus), 0, atol=1e-6) and np.isclose(sd(sy, plus), 1)

# ---------------------------------------------------------------
# sec:04-values
# 固有状態 ⇔ 確率 1
for _ in range(100):
    H = rand_herm()
    w, V = np.linalg.eigh(H)
    ps = V[:, 1] * np.exp(1j * rng.uniform(0, 6))
    assert np.isclose(sd(H, ps), 0, atol=1e-6)
    assert np.isclose(abs(np.vdot(V[:, 1], ps)) ** 2, 1)
# sx + sz
S = sx + sz
w, V = np.linalg.eigh(S)
assert np.allclose(w, [-s2, s2])
n45 = np.array([1, 0, 1]) / s2
assert np.allclose(S, s2 * (n45[0] * sx + n45[2] * sz))
up45 = up(np.pi / 4, 0)
assert np.allclose(S @ up45, s2 * up45)
assert np.allclose(S @ down(np.pi / 4, 0), -s2 * down(np.pi / 4, 0))
# 値の和の候補
sums = sorted({a + b for a in (1, -1) for b in (1, -1)})
assert sums == [-2, 0, 2]
assert not any(np.isclose(s2, s) for s in sums)
# 期待値は加法的: <sx+sz> = <sx> + <sz> （任意の状態）
for _ in range(100):
    ps = rand_state()
    assert np.isclose(ev(S, ps), ev(sx, ps) + ev(sz, ps))
# |0> での sx+sz の測定: +sqrt2 の確率 cos^2(pi/8) = 0.854
p = abs(np.vdot(up45, ket0)) ** 2
assert np.isclose(p, np.cos(np.pi / 8) ** 2)
assert round(p, 3) == 0.854
assert np.isclose(ev(S, ket0).real, 1.0)
assert np.isclose(s2 * p - s2 * (1 - p), 1.0)
# 期待値 1 を出す ±sqrt2 の確率

# ---------------------------------------------------------------
# sec:04-position-momentum
hbar = 1.054571817e-34
h = 2 * np.pi * hbar
Da = 1.66053906660e-27
m60 = 720 * Da
v = 220.0
lam60 = h / (m60 * v)
assert 2.4e-12 < lam60 < 2.6e-12  # 約 2.5 pm
# C60 の直径（約 1 nm）との比
assert 350 < 1e-9 / lam60 < 450
# 縞の間隔 lambda L / d
d_sl, L = 100e-9, 1.0
assert 2.4e-5 < lam60 * L / d_sl < 2.6e-5
# 電子 (例) 50 eV: lambda = h / sqrt(2 m E)
me, eV = 9.1093837015e-31, 1.602176634e-19
lam_e = h / np.sqrt(2 * me * 50 * eV)
assert 1.7e-10 < lam_e < 1.8e-10
# 野球ボール 0.145 kg, 40 m/s
lam_ball = h / (0.145 * 40)
assert 1.1e-34 < lam_ball < 1.2e-34

# [x, p] = i hbar を有限差分で
hb = 1.0
xs = np.linspace(-10, 10, 20001)
dx = xs[1] - xs[0]
f = np.exp(-xs**2 / 2) * (1 + 0.3 * xs)
def p_op(g):
    return -1j * hb * np.gradient(g, dx)
lhs = xs * p_op(f) - p_op(xs * f)
assert np.allclose(lhs[100:-100], 1j * hb * f[100:-100], atol=1e-6)
# 平面波は p の固有関数
p0 = 1.7
pw = np.exp(1j * p0 * xs / hb)
assert np.allclose(p_op(pw)[100:-100], p0 * pw[100:-100], atol=1e-4)

# ガウス波束
sig = 0.8
psi = (2 * np.pi * sig**2) ** (-0.25) * np.exp(-xs**2 / (4 * sig**2)) * np.exp(1j * p0 * xs / hb)
norm = np.sum(abs(psi) ** 2) * dx
assert np.isclose(norm, 1, atol=1e-8)
mx = np.sum(xs * abs(psi) ** 2) * dx
vx = np.sum(xs**2 * abs(psi) ** 2) * dx - mx**2
assert np.isclose(np.sqrt(vx), sig, atol=1e-6)
dpsi = np.gradient(psi, dx)
mp = (np.sum(psi.conj() * (-1j * hb) * dpsi) * dx).real
mp2 = hb**2 * np.sum(abs(dpsi) ** 2) * dx
assert np.isclose(mp, p0, atol=1e-5)
assert np.isclose(mp2, p0**2 + hb**2 / (4 * sig**2), atol=1e-5)
dp = np.sqrt(mp2 - mp**2)
assert np.isclose(dp, hb / (2 * sig), atol=1e-5)
assert np.isclose(np.sqrt(vx) * dp, hb / 2, atol=1e-5)
# 運動量分布: phi(p) = (2 pi hbar)^{-1/2} ∫ e^{-ipx/hbar} psi(x) dx はガウス、幅 hbar/(2 sigma)
ps_grid = np.linspace(p0 - 4, p0 + 4, 401)
phi = np.array([np.sum(np.exp(-1j * pp * xs / hb) * psi) * dx for pp in ps_grid]) / np.sqrt(2 * np.pi * hb)
dpg = ps_grid[1] - ps_grid[0]
assert np.isclose(np.sum(abs(phi) ** 2) * dpg, 1, atol=1e-6)
sp = hb / (2 * sig)
analytic = (2 * np.pi * sp**2) ** (-0.5) * np.exp(-(ps_grid - p0) ** 2 / (2 * sp**2))
assert np.allclose(abs(phi) ** 2, analytic, atol=1e-8)
# ガウスでない例（矩形波束は等号を満たさない）: 三角形 psi ∝ (1 - |x|/a)
a_ = 2.0
tri = np.clip(1 - abs(xs) / a_, 0, None)
tri = tri / np.sqrt(np.sum(tri**2) * dx)
sx_tri = np.sqrt(np.sum(xs**2 * tri**2) * dx)
sp_tri = hb * np.sqrt(np.sum(np.gradient(tri, dx) ** 2) * dx)
assert sx_tri * sp_tri > hb / 2 * 1.05
assert np.isclose(sx_tri * sp_tri, hb * np.sqrt(3 / 10), atol=2e-3)

# 二重スリット: 2 つの波の重ね合わせ。強度 ∝ cos^2(pi d y / (lambda L))
lam, dsl, L = 1.0, 20.0, 20000.0
y = np.linspace(-2000, 2000, 4001)
k = 2 * np.pi / lam
r1 = np.sqrt(L**2 + (y - dsl / 2) ** 2)
r2 = np.sqrt(L**2 + (y + dsl / 2) ** 2)
I_q = abs(np.exp(1j * k * r1) + np.exp(1j * k * r2)) ** 2
I_far = 4 * np.cos(np.pi * dsl * y / (lam * L)) ** 2
sel = abs(y) <= 500  # 小角近似の範囲
assert np.allclose(I_q[sel], I_far[sel], atol=0.01)
I_sin = 4 * np.cos(np.pi * dsl * np.sin(np.arctan(y / L)) / lam) ** 2  # 経路差 d sin(theta)
assert np.allclose(I_q, I_sin, atol=1e-4)
# 縞の間隔 = lambda L / d = 1000
assert np.isclose(lam * L / dsl, 1000)

# エーレンフェスト（調和振動子では期待値が古典解に厳密に従う）: スキップ（本文は言及のみ）

print("ch04: all checks passed")
