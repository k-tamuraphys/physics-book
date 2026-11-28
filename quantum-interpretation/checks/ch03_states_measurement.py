"""第3章の数値・恒等式の検算。

実行: python3 checks/ch03_states_measurement.py
"""
import numpy as np

rng = np.random.default_rng(3)
s2 = np.sqrt(2.0)
ket0 = np.array([1, 0], dtype=complex)
ket1 = np.array([0, 1], dtype=complex)
plus = (ket0 + ket1) / s2
minus = (ket0 - ket1) / s2
plus_i = (ket0 + 1j * ket1) / s2
minus_i = (ket0 - 1j * ket1) / s2


def ip(u, v):
    """内積 <u|v>（第1引数を複素共役）。"""
    return np.vdot(u, v)


def prob(e, psi):
    return abs(ip(e, psi)) ** 2


# ---------------------------------------------------------------
# sec:03-amplitude 経路の振幅による MZ 干渉計の計算
# 規約: 透過 t = 1/sqrt2, 反射 r = i/sqrt2（対称なビームスプリッター）
t, r = 1 / s2, 1j / s2
# D0 に至る経路: (BS1 透過, BS2 反射) と (BS1 反射, BS2 透過)
# D1 に至る経路: (透過, 透過) と (反射, 反射)
amp_D0 = t * r + r * t
amp_D1 = t * t + r * r
assert np.isclose(amp_D0, 1j)
assert np.isclose(amp_D1, 0)
assert np.isclose(abs(amp_D0) ** 2, 1) and np.isclose(abs(amp_D1) ** 2, 0)
# 各経路の振幅の絶対値の 2 乗は 1/4
assert np.isclose(abs(t * r) ** 2, 0.25)
# 実数 1/sqrt2 を反射にも割り当てると確率の和が 2 になってしまう
tt, rr = 1 / s2, 1 / s2
assert np.isclose(abs(tt * rr + rr * tt) ** 2 + abs(tt * tt + rr * rr) ** 2, 2.0)
# r = ±i t が TT+RR=0 の解
assert np.isclose(t * t + (-1j / s2) ** 2, 0)
# 片方の経路（BS1 で反射した経路）を遮る: 残るのは透過経路のみ
assert np.isclose(abs(t * r) ** 2, 0.25)  # D0
assert np.isclose(abs(t * t) ** 2, 0.25)  # D1
# 遮蔽板に吸収される確率 1/2
assert np.isclose(abs(r) ** 2, 0.5)
# 位相 phi を下の経路（BS1 で透過した経路。第2章の配置）に入れる
for phi in np.linspace(0, 2 * np.pi, 13):
    a0 = (t * np.exp(1j * phi)) * r + r * t
    a1 = (t * np.exp(1j * phi)) * t + r * r
    assert np.isclose(a0, 0.5j * (np.exp(1j * phi) + 1))
    assert np.isclose(a1, 0.5 * (np.exp(1j * phi) - 1))
    assert np.isclose(abs(a0) ** 2, np.cos(phi / 2) ** 2)
    assert np.isclose(abs(a1) ** 2, np.sin(phi / 2) ** 2)
    assert np.isclose(abs(a0) ** 2 + abs(a1) ** 2, 1)
# 経路を区別できる場合: 確率を足す
p_D0_wp = abs(t * r) ** 2 + abs(r * t) ** 2
p_D1_wp = abs(t * t) ** 2 + abs(r * r) ** 2
assert np.isclose(p_D0_wp, 0.5) and np.isclose(p_D1_wp, 0.5)

# 数値例: phi = pi/2 で 0.5, phi = pi/3 で 0.75, phi = 2pi/3 で 0.25
assert np.isclose(np.cos(np.pi / 4) ** 2, 0.5)
assert np.isclose(np.cos(np.pi / 6) ** 2, 0.75)
assert np.isclose(np.cos(np.pi / 3) ** 2, 0.25)

# ---------------------------------------------------------------
# sec:03-state-vector 内積とノルムの例
u = np.array([1, 1j]) / s2
v = np.array([1, -1j]) / s2
assert np.isclose(ip(u, u), 1)
assert np.isclose(ip(u, v), 0)  # |+i> と |-i> は直交
# 複素共役をとらない「内積」だと (1, i) の長さの 2 乗は 0 になってしまう
w = np.array([1, 1j])
assert np.isclose(w @ w, 0)
assert np.isclose(ip(w, w), 2)
# 例: |psi> = (3|0> + 4i|1>)/5
psi = np.array([3, 4j]) / 5
assert np.isclose(ip(psi, psi), 1)
assert np.isclose(prob(ket0, psi), 9 / 25) and np.isclose(prob(ket1, psi), 16 / 25)
assert np.isclose(prob(plus, psi), 0.5)  # |3+4i|^2/50 = 25/50
assert np.isclose(prob(plus_i, psi), 49 / 50)  # |3+4|^2/50
assert np.isclose(prob(minus_i, psi), 1 / 50)
# <phi|psi>* = <psi|phi>
for _ in range(100):
    a = rng.normal(size=2) + 1j * rng.normal(size=2)
    b = rng.normal(size=2) + 1j * rng.normal(size=2)
    assert np.isclose(np.conj(ip(a, b)), ip(b, a))

# ---------------------------------------------------------------
# sec:03-born 確率の和が 1、基底によらない
def rand_state(d=2):
    z = rng.normal(size=d) + 1j * rng.normal(size=d)
    return z / np.linalg.norm(z)


def rand_unitary(d=2):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, rr_ = np.linalg.qr(z)
    return q * (np.diag(rr_) / abs(np.diag(rr_)))


for _ in range(200):
    psi = rand_state()
    U = rand_unitary()
    basis = [U[:, 0], U[:, 1]]
    assert np.isclose(sum(prob(e, psi) for e in basis), 1)
    # 「絶対値の 1 乗」では和が 1 にならない（一般には）
# |+> の z 基底での振幅の絶対値の和は sqrt2
assert np.isclose(abs(ip(ket0, plus)) + abs(ip(ket1, plus)), s2)

# SGy の基底は z と x のどちらに対しても確率 1/2 を与える
for e in (plus_i, minus_i):
    for f in (ket0, ket1, plus, minus):
        assert np.isclose(prob(f, e), 0.5)
# 実数ベクトル (a, b) で、z でも x でも 1/2 になるのは ±|+>, ±|-> だけ
for th in np.linspace(0, 2 * np.pi, 721):
    vr = np.array([np.cos(th), np.sin(th)])
    if np.isclose(vr[0] ** 2, 0.5, atol=1e-9):
        assert np.isclose(prob(plus, vr), 1) or np.isclose(prob(plus, vr), 0)

# ---------------------------------------------------------------
# sec:03-projection 実験 1〜3
# 実験 1: SGz + → SGz
assert np.isclose(prob(ket0, ket0), 1)
# 実験 2: SGz + → SGx
assert np.isclose(prob(plus, ket0), 0.5) and np.isclose(prob(minus, ket0), 0.5)
# 実験 3: SGz + → SGx + → SGz （全体に対する割合: 1/2 × 1/2）
p_x = prob(plus, ket0)
assert np.isclose(p_x * prob(ket0, plus), 0.25)
assert np.isclose(p_x * prob(ket1, plus), 0.25)
# 素朴な説明 A の予言: SGz を通った時点で z=+1 は確定 → 最後は 100% +
# 状態が測定で変化しないと仮定した場合: 実験 1 の 2 回目の SGz は |+> に対して 50%
assert np.isclose(prob(ket0, plus), 0.5)

# ---------------------------------------------------------------
# sec:03-bloch
def up(theta, phi):
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])


def down(theta, phi):
    return np.array([np.sin(theta / 2), -np.exp(1j * phi) * np.cos(theta / 2)])


def nvec(theta, phi):
    return np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])


assert np.allclose(up(0, 0), ket0)
assert np.allclose(up(np.pi, 0), ket1)
assert np.allclose(up(np.pi / 2, 0), plus)
assert np.allclose(up(np.pi / 2, np.pi), minus)
assert np.allclose(up(np.pi / 2, np.pi / 2), plus_i)
assert np.allclose(up(np.pi / 2, -np.pi / 2), minus_i)
# |down_n> = 全体位相を除いて |up_{-n}>
for _ in range(100):
    th, ph = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
    assert np.isclose(ip(up(th, ph), down(th, ph)), 0)
    assert np.isclose(abs(ip(up(np.pi - th, ph + np.pi), down(th, ph))), 1)
# cos^2(Theta/2) = (1 + n.m)/2
for _ in range(500):
    t1, p1, t2, p2 = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi), rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
    n, m = nvec(t1, p1), nvec(t2, p2)
    Th = np.arccos(np.clip(n @ m, -1, 1))
    pr = prob(up(t2, p2), up(t1, p1))
    assert np.isclose(pr, (1 + n @ m) / 2)
    assert np.isclose(pr, np.cos(Th / 2) ** 2)
    # 途中式: c1^2 c2^2 + s1^2 s2^2 + 2 c1 c2 s1 s2 cos(dphi)
    c1, s1, c2, s2_ = np.cos(t1 / 2), np.sin(t1 / 2), np.cos(t2 / 2), np.sin(t2 / 2)
    mid = c1**2 * c2**2 + s1**2 * s2_**2 + 2 * c1 * c2 * s1 * s2_ * np.cos(p1 - p2)
    assert np.isclose(pr, mid)
# 任意の正規化ベクトルは全体位相を除いて up(theta, phi)
for _ in range(200):
    psi = rand_state()
    th = 2 * np.arccos(abs(psi[0]))
    ph = np.angle(psi[1]) - np.angle(psi[0])
    assert np.isclose(abs(ip(up(th, ph), psi)), 1)
# 数値例: Theta = 60°, 90°, 120°, 180°
assert np.isclose(np.cos(np.radians(60) / 2) ** 2, 0.75)
assert np.isclose(np.cos(np.radians(90) / 2) ** 2, 0.5)
assert np.isclose(np.cos(np.radians(120) / 2) ** 2, 0.25)
assert np.isclose(np.cos(np.radians(45) / 2) ** 2, 0.8535533905932737)
assert round(np.cos(np.radians(45) / 2) ** 2, 3) == 0.854
# 全体位相は確率を変えないが、相対位相は変える
psi = plus
assert np.isclose(prob(plus, np.exp(0.7j) * psi), prob(plus, psi))
assert np.isclose(prob(plus, (ket0 + np.exp(1j * np.pi) * ket1) / s2), 0)

# ---------------------------------------------------------------
# sec:03-superposition 重ね合わせと「どちらか分からない」の比較
# (a) |+> を x で測る: + の確率 1
assert np.isclose(prob(plus, plus), 1)
# (b) 確率 q で |0>, 1-q で |1>: x で + の確率は常に 1/2
for q in np.linspace(0, 1, 11):
    assert np.isclose(q * prob(plus, ket0) + (1 - q) * prob(plus, ket1), 0.5)
# z ではどちらも 1/2（q=1/2）
assert np.isclose(prob(ket0, plus), 0.5)
assert np.isclose(0.5 * prob(ket0, ket0) + 0.5 * prob(ket0, ket1), 0.5)
# N=1000 回の期待計数
N = 1000
assert np.isclose(N * prob(plus, plus), 1000) and np.isclose(N * 0.5, 500)

# ---------------------------------------------------------------
# sec:03-unitary
B = np.array([[1, 1j], [1j, 1]]) / s2  # ビームスプリッター
X = np.array([[0, 1], [1, 0]], dtype=complex)  # 鏡（進行方向の入れ替え）


def Phase(phi):
    return np.diag([np.exp(1j * phi), 1])  # BS1 直後に水平(|0>)に進む下の経路に位相


Id = np.eye(2)
for M in (B, X, Phase(0.3)):
    assert np.allclose(M.conj().T @ M, Id)
# 両経路開放
out = B @ X @ Phase(0) @ B @ ket0
assert np.allclose(out, 1j * ket0)
for phi in np.linspace(0, 2 * np.pi, 25):
    out = B @ X @ Phase(phi) @ B @ ket0
    assert np.isclose(abs(out[0]) ** 2, np.cos(phi / 2) ** 2)
    assert np.isclose(abs(out[1]) ** 2, np.sin(phi / 2) ** 2)
# 中間状態
s1 = B @ ket0
assert np.allclose(s1, (ket0 + 1j * ket1) / s2)
s2v = X @ s1
assert np.allclose(s2v, (1j * ket0 + ket1) / s2)
# 中間状態（位相つき）
for phi in (0.3, 1.1):
    assert np.allclose(Phase(phi) @ B @ ket0, (np.exp(1j * phi) * ket0 + 1j * ket1) / s2)
    assert np.allclose(X @ Phase(phi) @ B @ ket0, (1j * ket0 + np.exp(1j * phi) * ket1) / s2)
    assert np.allclose(B @ X @ Phase(phi) @ B @ ket0,
                       0.5j * (1 + np.exp(1j * phi)) * ket0 + 0.5 * (np.exp(1j * phi) - 1) * ket1)
# D0 に対応する実効的な測定ベクトル: (BX)^† |0> （第5章との対応の確認用）
d0vec = (B @ X).conj().T @ ket0
for phi in (0.0, 0.7):
    chi = Phase(phi) @ B @ ket0
    assert np.isclose(abs(np.vdot(d0vec, chi)) ** 2, np.cos(phi / 2) ** 2)
# 遮蔽: 上の経路（BS1 直後に鉛直に進む |1> 成分）を除く（射影 diag(1,0)）
Block = np.diag([1, 0])
out = B @ X @ Block @ B @ ket0
assert np.isclose(abs(out[0]) ** 2, 0.25) and np.isclose(abs(out[1]) ** 2, 0.25)
assert np.isclose(np.linalg.norm(out) ** 2, 0.5)
assert np.allclose(out, (1j * ket0 + ket1) / 2)
# B^2 = i X
assert np.allclose(B @ B, 1j * X)

# ユニタリは内積を保つ
for _ in range(100):
    U = rand_unitary()
    a, b = rand_state(), rand_state()
    assert np.isclose(ip(U @ a, U @ b), ip(a, b))

# ノルムを保つ ⇒ U^†U=I の証明で使う関係: <v|M|v> = <v|v> for v = e_j, e_j+e_k, e_j+i e_k
# （U^†U=I の行列については自明なので、反例として非ユニタリ行列がノルムを変えることを見る）
Mbad = np.array([[1, 1], [0, 1]], dtype=complex)
assert not np.isclose(np.linalg.norm(Mbad @ plus), 1)

# 時間発展: H = (hbar w / 2) diag(1,-1), U(t) = diag(e^{-iwt/2}, e^{iwt/2})
hbar = 1.0
w = 2.0
H = hbar * w / 2 * np.diag([1, -1])
for tt_ in np.linspace(0, 5, 11):
    # 行列の指数関数（固有値分解で）
    evals, V = np.linalg.eigh(H)
    U = V @ np.diag(np.exp(-1j * evals * tt_ / hbar)) @ V.conj().T
    assert np.allclose(U, np.diag([np.exp(-1j * w * tt_ / 2), np.exp(1j * w * tt_ / 2)]))
    assert np.allclose(U.conj().T @ U, Id)
    th0, ph0 = 1.0, 0.4
    psi_t = U @ up(th0, ph0)
    # 全体位相 e^{-iwt/2} を除いて up(th0, ph0 + w t)
    assert np.allclose(psi_t, np.exp(-1j * w * tt_ / 2) * up(th0, ph0 + w * tt_))
    # x 方向で + の確率 = (1 + sin th cos(ph + wt))/2
    assert np.isclose(prob(plus, psi_t), (1 + np.sin(th0) * np.cos(ph0 + w * tt_)) / 2)
    # |+> から出発すると cos^2(wt/2)
    assert np.isclose(prob(plus, U @ plus), np.cos(w * tt_ / 2) ** 2)
# シュレーディンガー方程式を数値的に確認（差分）
dt = 1e-6
psi0 = up(1.0, 0.4)
Ud = np.diag([np.exp(-1j * w * dt / 2), np.exp(1j * w * dt / 2)])
lhs = 1j * hbar * (Ud @ psi0 - psi0) / dt
assert np.allclose(lhs, H @ psi0, atol=1e-5)
# 無限小ユニタリ: (I + i H^† dt)(I - i H dt) = I + i (H^† - H) dt + O(dt^2)
Hn = np.array([[1, 2], [0, 1]], dtype=complex)  # エルミートでない
dt = 1e-4
Ut = Id - 1j * Hn * dt
dev = Ut.conj().T @ Ut - Id
assert np.allclose(dev, 1j * (Hn.conj().T - Hn) * dt, atol=1e-7)

# 電子スピンの歳差運動の周波数: g mu_B B / h（B = 1 T）
g_e = 2.00231930436
mu_B = 9.2740100783e-24  # J/T (CODATA 2018)
h = 6.62607015e-34
f = g_e * mu_B * 1.0 / h
assert abs(f / 1e9 - 28.0) < 0.05  # 約 28 GHz

# ---------------------------------------------------------------
# sec:03-summary 実験 4: SGx で分けて区別せずに再合流 = 恒等変換
# x 基底で展開して、各成分の振幅をそのまま足し戻す
recombined = ip(plus, ket0) * plus + ip(minus, ket0) * minus
assert np.allclose(recombined, ket0)
assert np.isclose(prob(ket0, recombined), 1)
# 経路を区別すると: 確率 1/2 で |+>, 1/2 で |-> → z で + は 1/2
assert np.isclose(0.5 * prob(ket0, plus) + 0.5 * prob(ket0, minus), 0.5)

print("ch03: all checks passed")
