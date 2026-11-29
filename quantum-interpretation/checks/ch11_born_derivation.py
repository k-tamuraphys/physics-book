"""第11章「ボルンの規則は導出できるか」（sec:11-born-derivation）の検算。

実行: python3 checks/ch11_born_derivation.py
本文に現れる数値・恒等式をすべて assert で確かめる。
"""
import numpy as np

rng = np.random.default_rng(1103)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
SIG = [sx, sy, sz]


def dot_sigma(v):
    return v[0] * sx + v[1] * sy + v[2] * sz


def proj(n):
    """単位ベクトル n 方向の上向きへの射影 (I + n.sigma)/2。"""
    return 0.5 * (I2 + dot_sigma(np.asarray(n, dtype=float)))


def rand_unit():
    v = rng.normal(size=3)
    return v / np.linalg.norm(v)


def rand_bloch():
    """ブロッホ球の中（表面を含む）のランダムな点。"""
    return rand_unit() * rng.uniform(0, 1) ** (1 / 3)


def rand_effect():
    """ランダムな効果 a0 I + a.sigma（固有値 a0 ± |a| が [0,1] に入る）。"""
    a0 = rng.uniform(0, 1)
    amax = min(a0, 1 - a0)
    a = rand_unit() * rng.uniform(0, amax)
    return a0, a, a0 * I2 + dot_sigma(a)


def is_effect(E, tol=1e-12):
    w = np.linalg.eigvalsh(E)
    return np.allclose(E, E.conj().T) and w.min() >= -tol and w.max() <= 1 + tol


# ---------------------------------------------------------------
# 「絶対値の 2 乗」以外の規則はどこで困るか
# ---------------------------------------------------------------
def rule(amps, p):
    """規格化つきの別規則 |amp|^p / sum |amp|^p。"""
    w = np.abs(np.asarray(amps)) ** p
    return w / w.sum()


# 第3章の例の復習：規格化しない 1 乗では |+> の z 測定で和が sqrt(2)
kp = np.array([1, 1]) / np.sqrt(2)
assert np.isclose(np.abs(kp).sum(), np.sqrt(2))

# 3 準位系。|psi> = (|0>+|1>+|2>)/sqrt(3)
psi = np.ones(3) / np.sqrt(3)
e0, e1, e2 = np.eye(3)
u1 = (e1 + e2) / np.sqrt(2)
u2 = (e1 - e2) / np.sqrt(2)
basis_I = [e0, e1, e2]
basis_II = [e0, u1, u2]
for B in (basis_I, basis_II):  # どちらも正規直交基底
    G = np.array([[a @ b for b in B] for a in B])
    assert np.allclose(G, np.eye(3))
amps_I = [b @ psi for b in basis_I]
amps_II = [b @ psi for b in basis_II]
assert np.allclose(amps_I, [1 / np.sqrt(3)] * 3)
assert np.allclose(amps_II, [1 / np.sqrt(3), np.sqrt(2 / 3), 0])
# 1 乗を規格化した規則：|0> の確率が残りの測り分け方で変わる
assert np.isclose(rule(amps_I, 1)[0], 1 / 3)
assert np.isclose(rule(amps_II, 1)[0], 1 / (1 + np.sqrt(2)))
assert np.isclose(1 / (1 + np.sqrt(2)), np.sqrt(2) - 1)
assert abs((np.sqrt(2) - 1) - 0.414) < 5e-4
# 分母の値
assert np.isclose(np.abs(amps_I).sum(), np.sqrt(3))
assert np.isclose(np.abs(amps_II).sum(), (1 + np.sqrt(2)) / np.sqrt(3))
assert abs(np.sqrt(3) - 1.732) < 5e-4 and abs((1 + np.sqrt(2)) / np.sqrt(3) - 1.394) < 5e-4
# 2 乗なら変わらない（分母は基底によらず 1）
assert np.isclose(rule(amps_I, 2)[0], 1 / 3) and np.isclose(rule(amps_II, 2)[0], 1 / 3)
assert np.isclose((np.abs(amps_I) ** 2).sum(), 1) and np.isclose((np.abs(amps_II) ** 2).sum(), 1)
# 一般の p でも、p != 2 なら二つの基底で値が違う
for p in (0.5, 1, 1.5, 3, 4):
    assert not np.isclose(rule(amps_I, p)[0], rule(amps_II, p)[0])

# 量子ビットの射影測定だけでは、規格化した 1 乗の規則は和が 1 で、射影だけの関数になる
for _ in range(200):
    r = rand_unit()
    n = rand_unit()
    c = n @ r
    amp_up = np.sqrt((1 + c) / 2)  # |<up_n|psi>|
    amp_dn = np.sqrt((1 - c) / 2)
    g_up = rule([amp_up, amp_dn], 1)[0]
    g_dn = rule([amp_dn, amp_up], 1)[0]
    assert np.isclose(g_up + g_dn, 1)

# ---------------------------------------------------------------
# 効果の基本的な性質（証明で使うもの）
# ---------------------------------------------------------------
for _ in range(500):
    a0, a, E = rand_effect()
    assert is_effect(E)
    # 固有値は a0 ± |a|（式 eq:04-herm-pauli の後の式）
    assert np.allclose(np.linalg.eigvalsh(E), sorted([a0 - np.linalg.norm(a), a0 + np.linalg.norm(a)]))
    # I - E も効果、E/n と (m/n)E も効果
    assert is_effect(I2 - E)
    n_ = rng.integers(1, 8)
    m_ = rng.integers(0, n_ + 1)
    assert is_effect(E / n_) and is_effect(m_ / n_ * E)
    # E <= F なら F - E も効果（段階 2）
    t = rng.uniform(0, 1)
    F = E + t * (I2 - E)  # E <= F <= I
    assert is_effect(F) and is_effect(F - E)

# 射影 (I + n.sigma)/2 は固有値 0, 1 を持つ効果
for _ in range(100):
    n = rand_unit()
    P = proj(n)
    assert np.allclose(P @ P, P) and np.allclose(np.linalg.eigvalsh(P), [0, 1])

# エルミート演算子は半正定値の差で書ける：A = (A + c I) - c I
for _ in range(100):
    b = rng.normal(size=4)
    A = b[0] * I2 + dot_sigma(b[1:])
    c = max(0.0, -np.linalg.eigvalsh(A).min())
    assert np.linalg.eigvalsh(A + c * I2).min() >= -1e-12

# ---------------------------------------------------------------
# 定理 thm:11-busch の量子ビット版：f(E) = a0 + a.r = Tr(rho E)
# ---------------------------------------------------------------
# パウリ行列のトレース（式 eq:05-pauli-trace）
for j in range(3):
    assert np.isclose(np.trace(SIG[j]), 0)
    for k in range(3):
        assert np.isclose(np.trace(SIG[j] @ SIG[k]), 2 * (j == k))

for _ in range(2000):
    r = rand_bloch()
    rho = 0.5 * (I2 + dot_sigma(r))
    a0, a, E = rand_effect()
    lhs = a0 + a @ r
    rhs = np.trace(rho @ E).real
    assert np.isclose(lhs, rhs)
    assert -1e-12 <= lhs <= 1 + 1e-12
    # 効果でないエルミート演算子でも同じ式（線形に拡張した f）
    b = rng.normal(size=4)
    A = b[0] * I2 + dot_sigma(b[1:])
    assert np.isclose(b[0] + b[1:] @ r, np.trace(rho @ A).real)

# r_k = f(sigma_k) = Tr(rho sigma_k) = 2 Tr(rho P_k) - 1
for _ in range(200):
    r = rand_bloch()
    rho = 0.5 * (I2 + dot_sigma(r))
    for k in range(3):
        ek = np.eye(3)[k]
        assert np.isclose(np.trace(rho @ SIG[k]).real, r[k])
        assert np.isclose(2 * np.trace(rho @ proj(ek)).real - 1, r[k])

# |r| <= 1 の導出：n = -r/|r| の射影では f = (1 - |r|)/2。|r| > 1 なら負になる
for _ in range(200):
    r = rand_unit() * rng.uniform(0.01, 3)
    n = -r / np.linalg.norm(r)
    val = 0.5 * (1 + n @ r)
    assert np.isclose(val, 0.5 * (1 - np.linalg.norm(r)))
    assert (val < 0) == (np.linalg.norm(r) > 1)

# 定理の読み方の例：x, y, z の上向きの確率が 0.8, 0.5, 0.3 なら r = (0.6, 0, -0.4)
pr = np.array([0.8, 0.5, 0.3])
r_ex = 2 * pr - 1
assert np.allclose(r_ex, [0.6, 0.0, -0.4])
assert np.linalg.norm(r_ex) <= 1
assert np.isclose(r_ex @ r_ex, 0.52)
rho_ex = 0.5 * (I2 + dot_sigma(r_ex))
# n = (x + z)/sqrt(2) 方向の上向きの確率
n_ex = np.array([1, 0, 1]) / np.sqrt(2)
val_ex = np.trace(rho_ex @ proj(n_ex)).real
assert np.isclose(val_ex, 0.5 * (1 + 0.2 / np.sqrt(2)))
assert abs(val_ex - 0.571) < 5e-4
# 効果 E = 0.5 I + 0.3 sigma_x（固有値 0.2, 0.8）の確率
E_ex = 0.5 * I2 + 0.3 * sx
assert is_effect(E_ex) and np.allclose(np.linalg.eigvalsh(E_ex), [0.2, 0.8])
assert np.isclose(np.trace(rho_ex @ E_ex).real, 0.5 + 0.3 * 0.6)
assert np.isclose(0.5 + 0.3 * 0.6, 0.68)

# ---------------------------------------------------------------
# 2 次元で射影だけを考えたときの反例 f(P_n) = (1 + (n.r)^3)/2
# ---------------------------------------------------------------
def f_cubic(n, r):
    return 0.5 * (1 + (np.asarray(n) @ np.asarray(r)) ** 3)


def f_born(n, r):
    return 0.5 * (1 + np.asarray(n) @ np.asarray(r))


# (1) 値は 0 以上 1 以下、向かい合う射影の和は 1（グリーソンの定理の条件を 2 次元で満たす）
for _ in range(2000):
    r = rand_bloch()
    n = rand_unit()
    assert -1e-12 <= f_cubic(n, r) <= 1 + 1e-12
    assert np.isclose(f_cubic(n, r) + f_cubic(-n, r), 1)
    assert np.allclose(proj(n) + proj(-n), I2)

# (2) Tr(rho P) の形には書けない。r = z のとき、z, x, y の射影の値から s = (0,0,1) が
#     決まるが、z から 60 度傾いた方向で食い違う（1/8 と 1/2）。
rz = np.array([0.0, 0.0, 1.0])
s = np.array([2 * f_cubic(np.eye(3)[k], rz) - 1 for k in range(3)])
assert np.allclose(s, [0, 0, 1])
n60 = np.array([np.sin(np.pi / 3), 0, np.cos(np.pi / 3)])
assert np.isclose(n60 @ rz, 0.5)
assert np.isclose(f_cubic(n60, rz), 0.5 * (1 + 1 / 8)) and np.isclose(f_cubic(n60, rz), 9 / 16)
assert np.isclose(f_born(n60, s), 0.75)
assert not np.isclose(f_cubic(n60, rz), f_born(n60, s))

# (3) 互いに 120 度をなす 3 方向。(2/3) P_k の和は I なので、これは POVM である。
trine = [np.array([np.sin(t), 0, np.cos(t)]) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
assert np.allclose(sum(trine), 0)
assert np.allclose(sum(2 / 3 * proj(n) for n in trine), I2)
for n in trine:
    assert is_effect(2 / 3 * proj(n))
assert np.allclose([n @ rz for n in trine], [1, -0.5, -0.5])
# 反例の値：1, 7/16, 7/16。加法性から f((2/3)P) = (2/3) f(P) なので、和は 5/4 になり 1 でない。
vals = [f_cubic(n, rz) for n in trine]
assert np.allclose(vals, [1, 7 / 16, 7 / 16])
total_cubic = 2 / 3 * sum(vals)
assert np.isclose(total_cubic, 5 / 4)
# ボルンの規則なら 1, 1/4, 1/4 で、和は 1
vals_b = [f_born(n, rz) for n in trine]
assert np.allclose(vals_b, [1, 0.25, 0.25])
assert np.isclose(2 / 3 * sum(vals_b), 1)
# 任意の r でもボルンの規則なら和は 1、反例では一般に 1 でない
for _ in range(500):
    r = rand_bloch()
    assert np.isclose(2 / 3 * sum(f_born(n, r) for n in trine), 1)
    assert np.isclose(2 / 3 * sum(np.trace(0.5 * (I2 + dot_sigma(r)) @ proj(n)).real for n in trine), 1)
# 規格化した 1 乗の規則（量子ビット）も同じ 3 方向で和が 1 にならない
def g_abs(c):
    return np.sqrt((1 + c) / 2) / (np.sqrt((1 + c) / 2) + np.sqrt((1 - c) / 2))


vals_g = [g_abs(n @ rz) for n in trine]
assert np.allclose(vals_g, [1, 1 / (1 + np.sqrt(3)), 1 / (1 + np.sqrt(3))])
total_g = 2 / 3 * sum(vals_g)
assert np.isclose(total_g, 2 / 3 * (1 + 2 / (1 + np.sqrt(3))))
assert abs(total_g - 1.155) < 5e-4
assert abs(1 / (1 + np.sqrt(3)) - 0.366) < 5e-4

# ---------------------------------------------------------------
# 逆向きの読み方（操作的な導出）：ブロッホ球の上の 1 次式 a0 + a.r が
# すべての状態で 0 以上 1 以下になる条件は、a0 I + a.sigma が効果であること
# ---------------------------------------------------------------
for _ in range(2000):
    a0 = rng.uniform(-0.5, 1.5)
    a = rand_unit() * rng.uniform(0, 1.2)
    na = np.linalg.norm(a)
    # 球の上での最小値・最大値は a0 ∓ |a|
    lo, hi = a0 - na, a0 + na
    in_range = (lo >= 0) and (hi <= 1)
    assert in_range == is_effect(a0 * I2 + dot_sigma(a), tol=0)

# ---------------------------------------------------------------
# 0 か 1 だけをとる割り当ては、効果の上では不可能：f(I/2) = 1/2
# ---------------------------------------------------------------
assert is_effect(0.5 * I2) and np.allclose(0.5 * I2 + 0.5 * I2, I2)
for _ in range(100):
    r = rand_bloch()
    assert np.isclose(np.trace(0.5 * (I2 + dot_sigma(r)) @ (0.5 * I2)).real, 0.5)

# ---------------------------------------------------------------
# 本文の補足の数値
# ---------------------------------------------------------------
# 三つの確率を勝手に選ぶと破綻する例：x, y, z すべて 1 なら r = (1,1,1)、|r| = sqrt(3) > 1 で、
# r と逆向きの方向の確率が (1 - sqrt(3))/2 ≈ -0.366 と負になる
r_bad = 2 * np.array([1.0, 1.0, 1.0]) - 1
assert np.isclose(np.linalg.norm(r_bad), np.sqrt(3))
n_bad = -r_bad / np.linalg.norm(r_bad)
assert np.isclose(0.5 * (1 + n_bad @ r_bad), 0.5 * (1 - np.sqrt(3)))
assert abs(0.5 * (1 - np.sqrt(3)) - (-0.366)) < 5e-4
# 1 乗の規則の値の出どころ：Θ = 120° で振幅の絶対値は cos60° = 1/2 と sin60° = sqrt(3)/2
th = np.radians(120)
assert np.isclose(np.cos(th / 2), 0.5) and np.isclose(np.sin(th / 2), np.sqrt(3) / 2)
assert np.isclose(0.5 / (0.5 + np.sqrt(3) / 2), 1 / (1 + np.sqrt(3)))
psi0 = np.array([1, 0], dtype=complex)  # ブロッホベクトル z
for n in trine:
    w, v = np.linalg.eigh(dot_sigma(n))
    up = v[:, 1]
    cth = n @ rz
    assert np.isclose(abs(up.conj() @ psi0), np.sqrt((1 + cth) / 2))
# 「2 乗」の出どころ：Tr(|psi><psi| |e><e|) = |<e|psi>|^2
for _ in range(200):
    a = rng.normal(size=2) + 1j * rng.normal(size=2)
    b = rng.normal(size=2) + 1j * rng.normal(size=2)
    a /= np.linalg.norm(a)
    b /= np.linalg.norm(b)
    rho_p = np.outer(a, a.conj())
    P_e = np.outer(b, b.conj())
    assert np.isclose(np.trace(rho_p @ P_e).real, abs(b.conj() @ a) ** 2)
# 加法性の導出で使った二つの POVM：{E, F, G} と {E+F, G}
for _ in range(200):
    a0, a, E = rand_effect()
    F = rng.uniform(0, 1) * (I2 - E) * rng.uniform(0, 1)
    G = I2 - E - F
    assert is_effect(F) and is_effect(E + F) and is_effect(G)
# 信号の例（3 本の経路）：1 乗の規則では、経路 2・3 の側の選択で経路 1 の確率が変わる
assert not np.isclose(rule(amps_I, 1)[0], rule(amps_II, 1)[0])
assert np.isclose(rule(amps_I, 2)[0], rule(amps_II, 2)[0])

print("ch11_born_derivation: all checks passed")
