"""第4章の改稿で追加・訂正した主張の検算。

中心は「非可換なら両方の値を確定させる状態は存在しない」という一般化の反例と、
正しい主張（可換 ⇔ 同時固有基底がある。量子ビットでは非可換 ⇒ 同時固有状態が一つもない）の確認。

実行: python3 checks/ch04_noncommuting.py
"""
import numpy as np

rng = np.random.default_rng(404)
s2 = np.sqrt(2.0)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.array([[1, 0], [0, -1]], dtype=complex)


def dag(M):
    return M.conj().T


def comm(A, B):
    return A @ B - B @ A


def ev(A, psi):
    return np.vdot(psi, A @ psi)


def sd(A, psi):
    m = ev(A, psi).real
    return np.sqrt(max(ev(A @ A, psi).real - m ** 2, 0))


def rand_herm(d):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (z + dag(z)) / 2


def is_eigvec(A, v, tol=1e-9):
    lam = np.vdot(v, A @ v) / np.vdot(v, v)
    return np.linalg.norm(A @ v - lam * v) < tol


def common_eigvecs(A, B, tol=1e-9):
    """A の各固有空間の中で B を対角化し、共通の固有ベクトルの最大個数（次元）を返す。"""
    w, V = np.linalg.eigh(A)
    count = 0
    vals = []
    for lam in w:
        if not any(np.isclose(lam, x) for x in vals):
            vals.append(lam)
    for lam in vals:
        P = V[:, np.isclose(w, lam)]          # 固有空間の正規直交基底
        Bsub = dag(P) @ B @ P
        # B が固有空間を保つ部分（B P = P Bsub となる方向）だけが共通固有ベクトルを作る
        wb, Vb = np.linalg.eigh(Bsub)
        for k in range(len(wb)):
            v = P @ Vb[:, k]
            if is_eigvec(B, v, tol=1e-7):
                count += 1
    return count


# ---------------------------------------------------------------
# 1. 反例：3 次元のブロック対角。A = (5) ⊕ σz, B = (7) ⊕ σx
A = np.zeros((3, 3), dtype=complex)
B = np.zeros((3, 3), dtype=complex)
A[0, 0], B[0, 0] = 5, 7
A[1:, 1:], B[1:, 1:] = sz, sx
assert np.allclose(A, dag(A)) and np.allclose(B, dag(B))
C = comm(A, B)
assert not np.allclose(C, 0)
assert np.isclose(np.max(abs(C)), 2)            # 成分に ±2 が現れる
e1 = np.array([1, 0, 0], dtype=complex)
assert np.allclose(A @ e1, 5 * e1) and np.allclose(B @ e1, 7 * e1)
# この状態では A は確率 1 で 5、B は確率 1 で 7（標準偏差 0）
assert np.isclose(sd(A, e1), 0) and np.isclose(sd(B, e1), 0)
# ロバートソンの右辺もこの状態では 0（矛盾しない）
assert np.isclose(abs(ev(C, e1)) / 2, 0)
# 共通の固有ベクトルは e1 の方向だけ（1 次元）。同時固有基底（3 本）はない
assert common_eigvecs(A, B) == 1
# 残りの 2 次元では共通の固有ベクトルがない：A の固有値 1, -1 の固有ベクトル e2, e3 は B の固有ベクトルでない
for k in (1, 2):
    v = np.zeros(3, dtype=complex); v[k] = 1
    assert not is_eigvec(B, v)
# 測定値の組 (5,7) は確定させられるが、たとえば A=1 を確定させた状態 e2 では B は ±1 が 1/2 ずつ
e2 = np.array([0, 1, 0], dtype=complex)
wB, VB = np.linalg.eigh(B)
probs = sorted(abs(VB.conj().T @ e2) ** 2)
assert np.allclose(probs, [0, 0.5, 0.5])

# ---------------------------------------------------------------
# 2. 物理的な例の予告：2 つのスピン 1/2 の合計のスピン成分と一重項状態
ket0, ket1 = np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)
Sx = np.kron(sx, I2) + np.kron(I2, sx)
Sy = np.kron(sy, I2) + np.kron(I2, sy)
Sz = np.kron(sz, I2) + np.kron(I2, sz)
assert np.allclose(comm(Sx, Sz), -2j * Sy) and not np.allclose(comm(Sx, Sz), 0)
singlet = (np.kron(ket0, ket1) - np.kron(ket1, ket0)) / s2
for S in (Sx, Sy, Sz):
    assert np.allclose(S @ singlet, 0)            # 固有値 0（確率 1 で 0）
# 任意の方向の合計スピン成分でも 0
for _ in range(10):
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    Sn = n[0] * Sx + n[1] * Sy + n[2] * Sz
    assert np.allclose(Sn @ singlet, 0)

# ---------------------------------------------------------------
# 3. 量子ビットでは、非可換なら共通の固有ベクトルは一つもない
for _ in range(300):
    A2, B2 = rand_herm(2), rand_herm(2)
    assert not np.allclose(comm(A2, B2), 0)
    assert common_eigvecs(A2, B2) == 0
# 証明の要点：2 次元で v が A の固有ベクトルなら、v に直交する w も A の固有ベクトル
for _ in range(100):
    A2 = rand_herm(2)
    w, V = np.linalg.eigh(A2)
    v = V[:, 0]
    wv = np.array([-np.conj(v[1]), np.conj(v[0])])   # v に直交
    assert np.isclose(np.vdot(v, wv), 0)
    assert np.isclose(np.vdot(v, A2 @ wv), 0)        # <v|A|w> = 0
    assert is_eigvec(A2, wv)
# 一般の d：エルミート演算子は固有ベクトルの直交補空間を自分自身に移す
for _ in range(50):
    A4 = rand_herm(4)
    w, V = np.linalg.eigh(A4)
    v = V[:, 2]
    u = rng.normal(size=4) + 1j * rng.normal(size=4)
    u -= np.vdot(v, u) * v                            # v に直交
    assert np.isclose(np.vdot(v, A4 @ u), 0, atol=1e-9)
# 可換な組（縮退あり）でも同時固有基底は作れる
A3 = np.diag([1, 1, -1]).astype(complex)
B3 = np.zeros((3, 3), dtype=complex); B3[0, 1] = B3[1, 0] = 1     # |e1><e2| + |e2><e1|
assert np.allclose(comm(A3, B3), 0)
assert common_eigvecs(A3, B3) == 3

# ---------------------------------------------------------------
# 4. 両立する物理量では、逐次測定の同時分布が順序によらない
def projectors(H):
    w, V = np.linalg.eigh(H)
    out = {}
    for k, lam in enumerate(np.round(w, 9)):
        out.setdefault(lam, np.zeros_like(H))
        out[lam] = out[lam] + np.outer(V[:, k], V[:, k].conj())
    return out


def seq(H1, H2, psi):
    res = {}
    for a, P in projectors(H1).items():
        for b, Q in projectors(H2).items():
            v = Q @ P @ psi
            res[(a, b)] = np.vdot(v, v).real
    return res


for _ in range(20):
    psi = rng.normal(size=3) + 1j * rng.normal(size=3); psi /= np.linalg.norm(psi)
    ab = seq(A3, B3, psi)
    ba = seq(B3, A3, psi)
    for (a, b), p in ab.items():
        assert np.isclose(p, ba[(b, a)])
        # = <psi| P_a P_b |psi>
        P, Q = projectors(A3)[a], projectors(B3)[b]
        assert np.isclose(p, np.vdot(psi, P @ Q @ psi).real)
# 3 経路の例：経路 3 の検出器が鳴らなかった後も経路 1, 2 の重ね合わせが残る
psi = np.array([1, 1, 1], dtype=complex) / np.sqrt(3)
Pnot3 = np.diag([1, 1, 0]).astype(complex)
assert np.allclose(Pnot3 @ Pnot3, Pnot3)
p_not3 = np.vdot(psi, Pnot3 @ psi).real
assert np.isclose(p_not3, 2 / 3)
after = Pnot3 @ psi / np.sqrt(p_not3)
assert np.allclose(after, np.array([1, 1, 0]) / s2)
# 非可換な σz, σx では順序で分布が変わる（本文の例 ex:04-order）
psi0 = np.array([1, 0], dtype=complex)
zx = seq(sz, sx, psi0); xz = seq(sx, sz, psi0)
assert not np.isclose(zx[(1.0, 1.0)], xz[(1.0, 1.0)])

# ---------------------------------------------------------------
# 5. 交換子の期待値は純虚数（[A,B]^† = -[A,B]）
for _ in range(50):
    Ar, Br = rand_herm(3), rand_herm(3)
    Cr = comm(Ar, Br)
    assert np.allclose(dag(Cr), -Cr)
    psi = rng.normal(size=3) + 1j * rng.normal(size=3); psi /= np.linalg.norm(psi)
    assert np.isclose(ev(Cr, psi).real, 0, atol=1e-12)
# ロバートソンの右辺が 0 でも同時固有状態とは限らない：|+> で σx, σy
plus = np.array([1, 1], dtype=complex) / s2
assert np.isclose(abs(ev(comm(sx, sy), plus)), 0) and np.isclose(sd(sy, plus), 1)

# ---------------------------------------------------------------
# 6. 分散の 3 つ目の等号、<σx> の計算、量子ビットの任意のエルミート行列の測定
for _ in range(20):
    H = rand_herm(2)
    psi = rng.normal(size=2) + 1j * rng.normal(size=2); psi /= np.linalg.norm(psi)
    m = ev(H, psi).real
    Hp = H - m * I2
    assert np.isclose(ev(Hp @ Hp, psi).real, ev(H @ H, psi).real - m ** 2)
    a0 = np.trace(H).real / 2
    a = np.array([np.trace(H @ s).real / 2 for s in (sx, sy, sz)])
    assert np.allclose(H, a0 * I2 + a[0] * sx + a[1] * sy + a[2] * sz)
    assert np.allclose(np.linalg.eigvalsh(H), [a0 - np.linalg.norm(a), a0 + np.linalg.norm(a)])
for th, ph in rng.uniform(0, np.pi, size=(20, 2)):
    up = np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])
    val = np.cos(th / 2) * np.sin(th / 2) * (np.exp(1j * ph) + np.exp(-1j * ph))
    assert np.isclose(ev(sx, up), val) and np.isclose(val, np.sin(th) * np.cos(ph))
    valy = np.cos(th / 2) * np.sin(th / 2) * (-1j * np.exp(1j * ph) + 1j * np.exp(-1j * ph))
    assert np.isclose(ev(sy, up), valy) and np.isclose(valy, np.sin(th) * np.sin(ph))
# 図 fig-04-uncertainty の式：Δσx = sqrt(1 - sin^2θ cos^2φ) など
for th in np.linspace(0, np.pi, 9):
    ph = np.pi / 4
    up = np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])
    assert np.isclose(sd(sx, up), np.sqrt(1 - np.sin(th) ** 2 * np.cos(ph) ** 2))
    assert np.isclose(sd(sx, up) * sd(sy, up), 1 - np.sin(th) ** 2 / 2)

# ---------------------------------------------------------------
# 7. 二重スリットの幾何：r2 - r1 ≈ y d / L
L, d = 1.0, 100e-9
for y in (1e-6, 25e-6, 1e-4):
    r1 = np.sqrt(L ** 2 + (y - d / 2) ** 2)
    r2 = np.sqrt(L ** 2 + (y + d / 2) ** 2)
    assert np.isclose(r2 ** 2 - r1 ** 2, 2 * y * d)
    assert np.isclose(r2 - r1, y * d / L, rtol=1e-6)

# ---------------------------------------------------------------
# 8. 運動量の分布：長さ ℓ の区間で周期的な波 e^{i p_n x/ħ}/√ℓ（p_n = 2πħ n/ℓ）は規格化できる。
#    展開係数 c_n と ψ~(p) = (2πħ)^{-1/2} ∫ e^{-ipx/ħ} ψ dx の関係 |c_n|^2 = |ψ~(p_n)|^2 Δp
hb = 1.0
ell, N = 40.0, 4096
x = np.linspace(-ell / 2, ell / 2, N, endpoint=False)
dx = x[1] - x[0]
sig, p0 = 0.7, 1.3
psi = (2 * np.pi * sig ** 2) ** -0.25 * np.exp(-x ** 2 / (4 * sig ** 2)) * np.exp(1j * p0 * x / hb)
assert np.isclose(np.sum(abs(psi) ** 2) * dx, 1)
ns = np.arange(-60, 61)
pn = 2 * np.pi * hb * ns / ell
cn = np.array([np.sum(np.exp(-1j * p * x / hb) / np.sqrt(ell) * psi) * dx for p in pn])
assert np.isclose(np.sum(abs(cn) ** 2), 1, atol=1e-6)
psit = np.array([np.sum(np.exp(-1j * p * x / hb) * psi) * dx for p in pn]) / np.sqrt(2 * np.pi * hb)
dp = 2 * np.pi * hb / ell
assert np.allclose(abs(cn) ** 2, abs(psit) ** 2 * dp)
# 平均 p0、標準偏差 ħ/(2σ) の正規分布
assert np.allclose(abs(psit) ** 2, np.exp(-(pn - p0) ** 2 / (2 * (hb / (2 * sig)) ** 2)) / np.sqrt(2 * np.pi * (hb / (2 * sig)) ** 2), atol=1e-6)

# ---------------------------------------------------------------
# 9. 交換子 [x, p^2] = 2iħ p、[p, V(x)] = -iħ V'(x) を格子上で確認
xg = np.linspace(-6, 6, 4001); hgrid = xg[1] - xg[0]
f = np.exp(-xg ** 2) * (1 + 0.3 * xg)
D = lambda g: np.gradient(g, hgrid)
p_op = lambda g: -1j * hb * D(g)
lhs = xg * p_op(p_op(f)) - p_op(p_op(xg * f))
rhs = 2j * hb * p_op(f)
assert np.allclose(lhs[50:-50], rhs[50:-50], atol=1e-4)
V = np.sin(xg) + 0.1 * xg ** 3
Vp = np.cos(xg) + 0.3 * xg ** 2
lhs = p_op(V * f) - V * p_op(f)
assert np.allclose(lhs[50:-50], (-1j * hb * Vp * f)[50:-50], atol=1e-4)

# ---------------------------------------------------------------
# 10. 自由粒子のガウス波束の広がり Δx(t) = σ sqrt(1 + (ħt/(2mσ^2))^2)
m = 1.0
x = np.linspace(-200, 200, 2 ** 15, endpoint=False); dx = x[1] - x[0]
k = 2 * np.pi * np.fft.fftfreq(x.size, d=dx)
sig, p0 = 1.0, 2.0
psi0 = (2 * np.pi * sig ** 2) ** -0.25 * np.exp(-x ** 2 / (4 * sig ** 2)) * np.exp(1j * p0 * x / hb)
for t in (0.0, 1.0, 3.0, 10.0):
    psit = np.fft.ifft(np.exp(-1j * hb * k ** 2 * t / (2 * m)) * np.fft.fft(psi0))
    rho = abs(psit) ** 2 * dx
    mean = np.sum(x * rho)
    width = np.sqrt(np.sum((x - mean) ** 2 * rho))
    assert np.isclose(mean, p0 * t / m, atol=1e-6)                    # 中心は古典的に進む
    assert np.isclose(width, sig * np.sqrt(1 + (hb * t / (2 * m * sig ** 2)) ** 2), rtol=1e-6)
    # Δx(t)^2 = σ^2 + (Δp t/m)^2 （Δp = ħ/(2σ)）
    assert np.isclose(width ** 2, sig ** 2 + (hb / (2 * sig) * t / m) ** 2, rtol=1e-6)
# 広がりの時間の目安 τ = 2mσ^2/ħ
HBAR = 1.054571817e-34
me = 9.1093837015e-31
Da = 1.66053906660e-27
tau_e = 2 * me * (1e-10) ** 2 / HBAR          # 電子、σ = 0.1 nm
assert 1.6e-16 < tau_e < 1.8e-16
tau_60 = 2 * 720 * Da * (1e-9) ** 2 / HBAR      # C60、σ = 1 nm
assert 2.2e-8 < tau_60 < 2.3e-8
tau_dust = 2 * 1e-9 * (1e-6) ** 2 / HBAR       # 1 μg の粒、σ = 1 μm
assert 1e13 < tau_dust < 1e14                   # 約 2×10^13 s（約 60 万年）
assert 5e5 < tau_dust / 3.156e7 < 7e5

print("ch04 noncommuting: all checks passed")
