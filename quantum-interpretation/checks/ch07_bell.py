"""第7章「EPR の議論とベルの定理」の検算。

実行: python3 checks/ch07_bell.py
基底の順序は |00>, |01>, |10>, |11>（A が左、B が右。np.kron(A, B)）。
測定方向は x–z 面内の角度 θ（z 軸から x 軸へ測る）で表す: n = (sin θ, 0, cos θ)。
"""
import itertools

import numpy as np

rng = np.random.default_rng(7)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
kron = np.kron
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
singlet = (kron(k0, k1) - kron(k1, k0)) / np.sqrt(2)
phi_plus = (kron(k0, k0) + kron(k1, k1)) / np.sqrt(2)


def close(a, b, tol=1e-12):
    return np.allclose(a, b, atol=tol)


def sig(n):
    return n[0] * sx + n[1] * sy + n[2] * sz


def nplane(theta):
    return np.array([np.sin(theta), 0.0, np.cos(theta)])


def corr(state, A, B):
    return np.real(state.conj() @ kron(A, B) @ state)


deg = np.pi / 180

# ---------------------------------------------------------------
# sec:07-lhv  ベルの模型 A = sign(a·λ), B = -sign(b·λ)
# ---------------------------------------------------------------
N = 2_000_000
lam = rng.normal(size=(N, 3))
lam /= np.linalg.norm(lam, axis=1, keepdims=True)


def bell_model_E(Theta):
    a = np.array([0, 0, 1.0])
    b = np.array([np.sin(Theta), 0, np.cos(Theta)])
    A = np.sign(lam @ a)
    B = -np.sign(lam @ b)
    return np.mean(A * B)


for d in (0, 30, 45, 60, 90, 120, 135, 180):
    T = d * deg
    mc = bell_model_E(T)
    exact = -1 + 2 * T / np.pi
    assert abs(mc - exact) < 3e-3, (d, mc, exact)
# 同じ方向・直交・逆向きでは量子力学と一致、45° では -0.5 と -0.707
assert close(-1 + 2 * 0 / np.pi, -np.cos(0)) and close(-1 + 2 * (np.pi / 2) / np.pi, -np.cos(np.pi / 2))
assert close(-1 + 2 * np.pi / np.pi, -np.cos(np.pi))
assert close(-1 + 2 * (45 * deg) / np.pi, -0.5)
assert abs(-np.cos(45 * deg) - (-0.7071)) < 1e-4
# 最大のずれ: d/dΘ(-cosΘ + 1 - 2Θ/π) = sinΘ - 2/π = 0 → Θ = asin(2/π)
Tmax = np.arcsin(2 / np.pi)
gap = abs(-np.cos(Tmax) - (-1 + 2 * Tmax / np.pi))
print(f"ベル模型と量子力学の差が最大になる角度 {Tmax/deg:.1f}°, 差 {gap:.3f}")
assert abs(Tmax / deg - 39.5) < 0.1 and abs(gap - 0.211) < 1e-3

# ---------------------------------------------------------------
# 2 方向の手袋模型（sec:07-epr / sec:07-lhv）
# 一重項で、二人とも z か x を選ぶ場合の 4 つの相関を再現する
# ---------------------------------------------------------------
# λ = (s_z, s_x) を 4 通り等確率。アリスは s を、ボブは -s を出す
E_glove = {}
for x, y in itertools.product((0, 1), repeat=2):
    vals = []
    for sz_, sx_ in itertools.product((1, -1), repeat=2):
        s = (sz_, sx_)
        vals.append(s[x] * (-s[y]))
    E_glove[(x, y)] = np.mean(vals)
dirs2 = [nplane(0), nplane(np.pi / 2)]
for x, y in itertools.product((0, 1), repeat=2):
    Eq = corr(singlet, sig(dirs2[x]), sig(dirs2[y]))
    assert close(Eq, E_glove[(x, y)]), (x, y, Eq, E_glove[(x, y)])
# 同じく |Φ+> の E_zz = E_xx = 1, E_zx = E_xz = 0 も（ボブが s をそのまま出せば）再現
assert close(corr(phi_plus, sz, sz), 1) and close(corr(phi_plus, sx, sx), 1)
assert close(corr(phi_plus, sz, sx), 0) and close(corr(phi_plus, sx, sz), 0)

# ---------------------------------------------------------------
# sec:07-chsh  決定論的な 16 通り
# ---------------------------------------------------------------
table = {}
for A0, A1, B0, B1 in itertools.product((1, -1), repeat=4):
    v = A0 * (B0 + B1) + A1 * (B0 - B1)
    assert v in (2, -2)
    # S の定義どおりに 4 項の和としても同じ
    assert v == A0 * B0 + A0 * B1 + A1 * B0 - A1 * B1
    table[(A0, A1, B0, B1)] = v
assert len(table) == 16
print("16 通りの値（行 (A0,A1)、列 (B0,B1)）:")
cols = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
for A in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
    print("  ", A, [table[A + c] for c in cols])
# 本文の表（行 (A0,A1), 列 (B0,B1)）
expected = {
    (1, 1): [2, 2, -2, -2],
    (1, -1): [2, -2, 2, -2],
    (-1, 1): [-2, 2, -2, 2],
    (-1, -1): [-2, -2, 2, 2],
}
for A, row in expected.items():
    assert [table[A + c] for c in cols] == row

# |u+v| + |u-v| = 2 max(|u|,|v|)（確率的な場合の証明の補題）
for _ in range(10000):
    u, v = rng.uniform(-1, 1, 2)
    assert abs(abs(u + v) + abs(u - v) - 2 * max(abs(u), abs(v))) < 1e-12

# 確率的な局所模型（ランダム）: |S| <= 2
for _ in range(2000):
    K = rng.integers(1, 6)
    mu = rng.dirichlet(np.ones(K))
    Abar = rng.uniform(-1, 1, (K, 2))  # Ā_x(λ)
    Bbar = rng.uniform(-1, 1, (K, 2))  # B̄_y(λ)
    E = np.einsum("k,kx,ky->xy", mu, Abar, Bbar)
    S = E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]
    assert abs(S) <= 2 + 1e-12

# (I) を破ると |S| = 4 も作れる（λ の分布が設定に依存する例）
# 設定 (x,y) ごとに別の決定論的戦略を選べば E(0,0)=E(0,1)=E(1,0)=1, E(1,1)=-1
S_dep = 1 + 1 + 1 - (-1)
assert S_dep == 4

# ---------------------------------------------------------------
# sec:07-quantum  一重項の相関、CHSH の最適角度、S(φ)
# ---------------------------------------------------------------
for _ in range(200):
    a = rng.normal(size=3); a /= np.linalg.norm(a)
    b = rng.normal(size=3); b /= np.linalg.norm(b)
    assert close(corr(singlet, sig(a), sig(b)), -a @ b)
    # 結果ごとの同時確率からも E を計算（ab の期待値）
    P = []
    for sa, sb in itertools.product((1, -1), repeat=2):
        Pa = (I2 + sa * sig(a)) / 2
        Pb = (I2 + sb * sig(b)) / 2
        P.append((sa * sb, np.real(singlet.conj() @ kron(Pa, Pb) @ singlet)))
    assert close(sum(p for _, p in P), 1)
    assert close(sum(s * p for s, p in P), -a @ b)

ang = {"a0": 0 * deg, "a1": 90 * deg, "b0": 45 * deg, "b1": -45 * deg}
A = [sig(nplane(ang["a0"])), sig(nplane(ang["a1"]))]
B = [sig(nplane(ang["b0"])), sig(nplane(ang["b1"]))]
E = np.array([[corr(singlet, A[x], B[y]) for y in (0, 1)] for x in (0, 1)])
assert close(E[0, 0], -np.cos(45 * deg)) and close(E[0, 1], -np.cos(45 * deg))
assert close(E[1, 0], -np.cos(45 * deg)) and close(E[1, 1], -np.cos(135 * deg))
S_q = E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]
assert close(S_q, -2 * np.sqrt(2))
print(f"一重項・最適角度での E: {E.round(4).tolist()}, S = {S_q:.4f}")
assert abs(2 * np.sqrt(2) - 2.828) < 1e-3

# 角度族 a0=0, a1=2φ, b0=φ, b1=-φ での S(φ) = -(3cosφ - cos3φ)
for phi in np.linspace(0, np.pi, 181):
    A = [sig(nplane(0)), sig(nplane(2 * phi))]
    B = [sig(nplane(phi)), sig(nplane(-phi))]
    E = np.array([[corr(singlet, A[x], B[y]) for y in (0, 1)] for x in (0, 1)])
    S = E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]
    assert close(S, -(3 * np.cos(phi) - np.cos(3 * phi)))
# ベルの模型での同じ角度族: φ∈[0,60°] で -2, [60,120] で直線, [120,180] で +2


def Ebell(Theta):
    Theta = np.mod(Theta, 2 * np.pi)
    Theta = np.where(Theta > np.pi, 2 * np.pi - Theta, Theta)
    return -1 + 2 * Theta / np.pi


def S_bell(phi):
    return 3 * Ebell(phi) - Ebell(3 * phi)


for d in (0, 20, 45, 60):
    assert close(S_bell(d * deg), -2)
for d in (120, 150, 180):
    assert close(S_bell(d * deg), 2)
assert close(S_bell(90 * deg), 0)
# 量子力学の S(φ) は |S|>2 となる範囲: |3cosφ - cos3φ| > 2
phis = np.linspace(0, np.pi, 100001)
Sq = -(3 * np.cos(phis) - np.cos(3 * phis))
viol = phis[np.abs(Sq) > 2]
print(f"|S|>2 となる φ: 0°<φ<{viol[viol < np.pi/2].max()/deg:.1f}° と {viol[viol > np.pi/2].min()/deg:.1f}°<φ<180°")
phi_c = np.arccos((np.sqrt(3) - 1) / 2)  # 4c^3 - 6c + 2 = (c-1)(4c^2+4c-2) = 0
assert abs(viol[viol < np.pi / 2].max() - phi_c) < 1e-4 and abs(phi_c / deg - 68.53) < 0.01
assert abs(Sq.min() + 2 * np.sqrt(2)) < 1e-8 and abs(phis[np.argmin(Sq)] / deg - 45) < 0.01
# 3cosφ - cos3φ = 6cosφ - 4cos^3φ の確認（cos3φ = 4cos^3φ - 3cosφ）
assert close(3 * np.cos(phis) - np.cos(3 * phis), 6 * np.cos(phis) - 4 * np.cos(phis) ** 3)

# ---------------------------------------------------------------
# ツィレルソン限界: S^2 = 4 I - [A0,A1]⊗[B0,B1]
# ---------------------------------------------------------------


def rand_pm1_obs(d):
    """固有値 ±1 のエルミート演算子（ランダムな次元 d の反射）。"""
    X = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    Q, _ = np.linalg.qr(X)
    signs = rng.choice([1, -1], size=d)
    return Q @ np.diag(signs) @ Q.conj().T


maxS = 0
for trial in range(300):
    dA, dB = rng.integers(2, 5, 2)
    A0, A1 = rand_pm1_obs(dA), rand_pm1_obs(dA)
    B0, B1 = rand_pm1_obs(dB), rand_pm1_obs(dB)
    for O in (A0, A1, B0, B1):
        assert close(O @ O, np.eye(len(O)))
    Shat = kron(A0, B0) + kron(A0, B1) + kron(A1, B0) - kron(A1, B1)
    assert close(Shat, kron(A0, B0 + B1) + kron(A1, B0 - B1))
    comm = lambda X, Y: X @ Y - Y @ X  # noqa: E731
    assert close(Shat @ Shat, 4 * np.eye(dA * dB) - kron(comm(A0, A1), comm(B0, B1)))
    ev = np.linalg.eigvalsh(Shat)
    maxS = max(maxS, np.abs(ev).max())
    assert np.abs(ev).max() <= 2 * np.sqrt(2) + 1e-9
    # 交換子の積の期待値は絶対値 4 以下
    psi = rng.normal(size=dA * dB) + 1j * rng.normal(size=dA * dB)
    psi /= np.linalg.norm(psi)
    val = psi.conj() @ kron(comm(A0, A1), comm(B0, B1)) @ psi
    assert abs(val) <= 4 + 1e-9
print(f"ランダムな ±1 物理量での |S| の最大固有値（の最大）: {maxS:.4f} ≤ 2√2 = {2*np.sqrt(2):.4f}")
# 最適な場合: 一重項と上の角度で Ŝ の固有値 ±2√2 に達する
A = [sig(nplane(0)), sig(nplane(np.pi / 2))]
B = [sig(nplane(np.pi / 4)), sig(nplane(-np.pi / 4))]
Shat = kron(A[0], B[0] + B[1]) + kron(A[1], B[0] - B[1])
assert close(np.linalg.eigvalsh(Shat).min(), -2 * np.sqrt(2))
assert close(np.real(singlet.conj() @ Shat @ singlet), -2 * np.sqrt(2))
# パウリ行列では [σz,σx] = 2iσy、[B0,B1] = [σ·b0, σ·b1]
assert close(A[0] @ A[1] - A[1] @ A[0], 2j * sy)
assert close(B[0] @ B[1] - B[1] @ B[0], -2j * sy)  # b0×b1 = (0,-1,0)
# このとき [A0,A1]⊗[B0,B1] = 4 σy⊗σy、Ŝ^2 = 4 - 4 σy⊗σy。一重項では σy⊗σy = -1 なので <Ŝ^2> = 8
assert close(Shat @ Shat, 4 * np.eye(4) - 4 * kron(sy, sy))
assert close(np.real(singlet.conj() @ kron(sy, sy) @ singlet), -1)
val_SS = np.real(singlet.conj() @ (Shat @ Shat) @ singlet)
assert close(val_SS, 8)
print("一重項での <Ŝ^2> =", round(val_SS, 6))

# ---------------------------------------------------------------
# sec:07-game  CHSH ゲーム
# ---------------------------------------------------------------
# 古典: 決定論的戦略 16 通りの最大勝率 3/4
best = 0
for a0, a1, b0, b1 in itertools.product((0, 1), repeat=4):
    a = (a0, a1); b = (b0, b1)
    win = np.mean([((a[x] ^ b[y]) == (x & y)) for x in (0, 1) for y in (0, 1)])
    best = max(best, win)
assert best == 0.75
# 勝率と S の関係: P = 1/2 + S/8（±1 表示、勝ちの条件: (1,1) 以外は同じ、(1,1) は異なる）
for A0, A1, B0, B1 in itertools.product((1, -1), repeat=4):
    Ax = (A0, A1); By = (B0, B1)
    win = np.mean([(Ax[x] == By[y]) if (x, y) != (1, 1) else (Ax[x] != By[y])
                   for x in (0, 1) for y in (0, 1)])
    S = A0 * B0 + A0 * B1 + A1 * B0 - A1 * B1
    assert close(win, 0.5 + S / 8)
# 量子: 一重項でボブが結果の符号を反転して答える → S = +2√2、勝率 cos^2(π/8)
A = [sig(nplane(0)), sig(nplane(np.pi / 2))]
B = [-sig(nplane(np.pi / 4)), -sig(nplane(-np.pi / 4))]  # 符号反転
E = np.array([[corr(singlet, A[x], B[y]) for y in (0, 1)] for x in (0, 1)])
S = E[0, 0] + E[0, 1] + E[1, 0] - E[1, 1]
Pwin = 0.5 + S / 8
assert close(S, 2 * np.sqrt(2)) and close(Pwin, np.cos(np.pi / 8) ** 2)
# 各問題ごとの勝率も cos^2(π/8)
for x, y in itertools.product((0, 1), repeat=2):
    sgn = -1 if (x, y) == (1, 1) else 1
    assert close((1 + sgn * E[x, y]) / 2, np.cos(np.pi / 8) ** 2)
print(f"CHSH ゲーム: 古典 {best}, 量子 {Pwin:.4f}")
assert abs(Pwin - 0.8536) < 1e-4
# 1000 回あたりの期待勝ち数
assert round(1000 * Pwin) == 854

# ---------------------------------------------------------------
# マーミンの装置: 3 設定（同一平面内で 120° ずつ）、ボブは色を反転
# ---------------------------------------------------------------
dirs3 = [nplane(k * 120 * deg) for k in range(3)]
P_same = np.zeros((3, 3))
for i in range(3):
    for j in range(3):
        # 一重項の生の結果が「逆」になる確率 = ボブの反転後に「同じ色」
        P_same[i, j] = (1 - corr(singlet, sig(dirs3[i]), sig(dirs3[j]))) / 2
for i in range(3):
    assert close(P_same[i, i], 1)
    for j in range(3):
        if i != j:
            assert close(P_same[i, j], 0.25)
overall = P_same.mean()
assert close(overall, 0.5)
# 指示書モデル: 8 通りすべてで、異なる設定のとき同じ色の確率 >= 1/3
for inst in itertools.product("RG", repeat=3):
    pairs = [(i, j) for i in range(3) for j in range(3) if i != j]
    same = np.mean([inst[i] == inst[j] for i, j in pairs])
    assert same >= 1 / 3 - 1e-12
    allp = np.mean([inst[i] == inst[j] for i in range(3) for j in range(3)])
    assert allp >= 5 / 9 - 1e-12
# 設定が 2 つだけなら指示書で再現できる: RR,GG 合わせて 1/4、RG,GR 合わせて 3/4
mix = {("R", "R"): 1 / 8, ("G", "G"): 1 / 8, ("R", "G"): 3 / 8, ("G", "R"): 3 / 8}
assert close(sum(mix.values()), 1)
p_same_diff = sum(w for inst, w in mix.items() if inst[0] == inst[1])
assert close(p_same_diff, 0.25)  # 異なる設定 (1,2) で同じ色
# 同じ設定なら左右は同じ指示書を持つので必ず同じ色（定義より）
print("マーミンの装置: 量子 1/4（異なる設定）・全体 1/2、指示書 >= 1/3・全体 >= 5/9")

# ---------------------------------------------------------------
# sec:07-implications  パラメータ独立性・結果独立性
# λ = 一重項そのもの（標準的な量子力学）: PI は成り立ち、OI は破れる
# ---------------------------------------------------------------
a, b, b2 = nplane(0), nplane(60 * deg), nplane(120 * deg)
for bb in (b, b2):
    for sa in (1, -1):
        Pa = (I2 + sa * sig(a)) / 2
        # ボブの設定によらず Pr(a|x,y,λ) = 1/2 （PI）
        marg = sum(np.real(singlet.conj() @ kron(Pa, (I2 + sb * sig(bb)) / 2) @ singlet) for sb in (1, -1))
        assert close(marg, 0.5)
# ボブの結果で条件づけると変わる（OI の破れ）: Θ=60° で Pr(a=+1 | b=+1) = sin^2(30°) = 1/4
Pa = (I2 + sig(a)) / 2
Pb = (I2 + sig(b)) / 2
joint = np.real(singlet.conj() @ kron(Pa, Pb) @ singlet)
assert close(joint / 0.5, 0.25)

# ---------------------------------------------------------------
# sec:07-beyond  PR 箱
# ---------------------------------------------------------------


def pr(a, b, x, y):  # a,b ∈ {0,1}
    return 0.5 if (a ^ b) == (x & y) else 0.0


for x, y in itertools.product((0, 1), repeat=2):
    assert close(sum(pr(a, b, x, y) for a in (0, 1) for b in (0, 1)), 1)
    for a in (0, 1):  # アリスの周辺確率はボブの設定 y によらない
        assert close(sum(pr(a, b, x, y) for b in (0, 1)), 0.5)
    for b in (0, 1):
        assert close(sum(pr(a, b, x, y) for a in (0, 1)), 0.5)
E_pr = {(x, y): sum((1 - 2 * a) * (1 - 2 * b) * pr(a, b, x, y) for a in (0, 1) for b in (0, 1))
        for x in (0, 1) for y in (0, 1)}
S_pr = E_pr[(0, 0)] + E_pr[(0, 1)] + E_pr[(1, 0)] - E_pr[(1, 1)]
assert close(S_pr, 4)
# PR 箱は CHSH ゲームに確率 1 で勝つ
assert close(0.5 + S_pr / 8, 1)

# ---------------------------------------------------------------
# sec:07-experiments  実験の数値（本文での比較）
# ---------------------------------------------------------------
# Hensen 2015: S = 2.42 ± 0.20、(S-2)/σ ≈ 2.1
assert abs((2.42 - 2) / 0.20 - 2.1) < 1e-9
# Storz 2023: S = 2.0747 ± 0.0033 → 約 23σ
assert abs((2.0747 - 2) / 0.0033 - 22.6) < 0.1
# Rosenfeld 2017: S = 2.221 ± 0.033 → 約 6.7σ
assert abs((2.221 - 2) / 0.033 - 6.7) < 0.05
# Hensen の局所性の条件: 1280 m を光が進む時間 ≈ 4.27 μs
c = 299_792_458
assert abs(1280 / c * 1e6 - 4.27) < 0.01
# 245 試行 / 220 時間 ≈ 1.1 回/時
assert abs(245 / 220 - 1.11) < 0.01
# 量子力学の理想値に対する比
print(f"Hensen: (S-2)/σ = {(2.42-2)/0.20:.1f}, Storz: {(2.0747-2)/0.0033:.1f}, Rosenfeld: {(2.221-2)/0.033:.1f}")

print("ch07: all checks passed")

# 鎖の不等式（eq:07-chain）: Pr(A1≠B̃1) <= 3 Pr(つなぎ目の食い違い)
p45 = np.sin(np.radians(22.5)) ** 2
p135 = np.sin(np.radians(67.5)) ** 2
assert abs(p45 - 0.146) < 1e-3 and abs(3 * p45 - 0.439) < 1e-3 and abs(p135 - 0.854) < 1e-3
assert p135 > 3 * p45
# ベルの模型では等号: 3 × (45/180) = 135/180
assert close(3 * 45 / 180, 135 / 180)
# 決定論的戦略 16 通りで、鎖の不等式が成り立つこと（B̃ = -B）
for A0, A1, B0, B1 in itertools.product((1, -1), repeat=4):
    Bt0, Bt1 = -B0, -B1
    lhs = int(A1 != Bt1)
    rhs = int(A1 != Bt0) + int(Bt0 != A0) + int(A0 != Bt1)
    assert lhs <= rhs
# Pr(A≠B̃) = (1+E)/2 を代入すると S >= -2 と同値
for _ in range(1000):
    E = rng.uniform(-1, 1, 4)  # E00, E01, E10, E11
    lhs = (1 + E[3]) / 2
    rhs = (1 + E[2]) / 2 + (1 + E[0]) / 2 + (1 + E[1]) / 2
    S = E[0] + E[1] + E[2] - E[3]
    assert (lhs <= rhs + 1e-12) == (S >= -2 - 1e-12)
print("ch07: chain checks passed")

# ---------------------------------------------------------------
# 改稿で追加：「4 方向が欠かせない」は誤り。何が必要かの確認
# ---------------------------------------------------------------
from itertools import product as _product
from scipy.optimize import linprog as _linprog


def singlet_E_deg(t):
    return -np.cos(np.radians(t))


def lhv_exists(Es):
    """各側 2 設定・結果 ±1。相関 E(x,y)（周辺は 0）を、16 通りの決定論的作戦の混合で
    再現できるか（線形計画）。周辺が 0 になるように、各作戦とその全反転を対にして使う。"""
    strats = list(_product([1, -1], repeat=4))  # (A0,A1,B0,B1)
    Aeq, beq = [], []
    for (x, y), e in Es.items():
        Aeq.append([s[x] * s[2 + y] for s in strats]); beq.append(e)
    for k in range(4):  # 周辺の期待値 0
        Aeq.append([s[k] for s in strats]); beq.append(0.0)
    Aeq.append([1.0] * 16); beq.append(1.0)
    r = _linprog(np.zeros(16), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=[(0, 1)] * 16)
    return r.status == 0


# (1) 3 方向で破れる例：a0=0°, b0=60°, a1=120°, b1=0°（b1 = a0）。S = -2.5
d = dict(a0=0, b0=60, a1=120, b1=0)
E3 = {(0, 0): singlet_E_deg(d["a0"] - d["b0"]), (0, 1): singlet_E_deg(d["a0"] - d["b1"]),
      (1, 0): singlet_E_deg(d["a1"] - d["b0"]), (1, 1): singlet_E_deg(d["a1"] - d["b1"])}
S3 = E3[(0, 0)] + E3[(0, 1)] + E3[(1, 0)] - E3[(1, 1)]
assert close(S3, -2.5)
assert not lhv_exists(E3)
# この型（b1=a0, 等間隔 φ）で |S| が最大になるのは φ=60°、そのとき 2.5
phis = np.radians(np.linspace(0, 180, 18001))
S3phi = -2 * np.cos(phis) - 1 + np.cos(2 * phis)
assert close(S3phi.min(), -2.5, 1e-6) and close(np.degrees(phis[S3phi.argmin()]), 60.0, 1e-2)
# 3 方向（b1=a0）の一般配置で、ランダム探索しても |S| は 2.5 を超えない（数値的な確認）
rng3 = np.random.default_rng(3)
best = 0.0
for _ in range(200000):
    a0, a1, b0 = rng3.uniform(0, 360, 3)
    b1 = a0
    S_ = (singlet_E_deg(a0 - b0) + singlet_E_deg(a0 - b1) + singlet_E_deg(a1 - b0) - singlet_E_deg(a1 - b1))
    best = max(best, abs(S_))
assert best <= 2.5 + 1e-9 and best > 2.49
print(f"3 方向（b1=a0）の例：S = {S3:.3f}。この型での |S| の最大は約 {best:.4f}（理論値 2.5）")

# (2) アリスとボブが同じ 2 方向だけを使う場合（b0=a0, b1=a1）は、どんな角度でも局所模型で再現できる
for th in np.linspace(0, 180, 37):
    Es = {(0, 0): -1.0, (1, 1): -1.0, (0, 1): singlet_E_deg(th), (1, 0): singlet_E_deg(th)}
    assert lhv_exists(Es), th
# (3) 2 人が同じ方向だけを測る場合（E(x,x)=-1 だけを問う）は指示書で常に再現できる（自明）：
#     B_y = -A_y とすれば E = -1。上の (2) に含まれる。
# (4) 一方の側の 2 設定が同じ方向（両立する）なら局所模型で再現できる：a1=a0
for _ in range(200):
    a0, b0, b1 = rng3.uniform(0, 360, 3)
    Es = {(0, 0): singlet_E_deg(a0 - b0), (0, 1): singlet_E_deg(a0 - b1),
          (1, 0): singlet_E_deg(a0 - b0), (1, 1): singlet_E_deg(a0 - b1)}
    assert lhv_exists(Es)
# (5) 方向\eqref{eq:07-angles}（4 方向）では再現できない
E4 = {(0, 0): singlet_E_deg(0 - 45), (0, 1): singlet_E_deg(0 + 45),
      (1, 0): singlet_E_deg(90 - 45), (1, 1): singlet_E_deg(90 + 45)}
assert not lhv_exists(E4)
# 角度族の極値：6c-4c^3 の 2 階微分 -24c < 0（c>0）なので c=1/√2 で極大、値 2√2 > 端点 c=1 の値 2
c = 1 / np.sqrt(2)
assert -24 * c < 0 and close(6 * c - 4 * c**3, 2 * np.sqrt(2)) and close(6 * 1 - 4 * 1, 2)

# ヴァイスら：S = 2.73 ± 0.02 を単純に割ると 36.5。原論文の「30 標準偏差（統計誤差のみ）」に
# 対応する誤差は 0.73/30 ≈ 0.024 で、1 桁に丸めると 0.02 になる
assert close((2.73 - 2) / 0.02, 36.5) and round(0.73 / 30, 2) == 0.02
# ヘンセンら：1280 m を光が進む時間 4.27 μs
assert abs(1280 / 299792458 * 1e6 - 4.27) < 0.005
print("ch07: added checks (3 directions, same-direction LHV, Weihs, Hensen) passed")

# ---------------------------------------------------------------
# 技術査読で追加：「同じ組の方向なら局所模型」「3 本の軸では |S| ≤ 2.5」の適用範囲
# ---------------------------------------------------------------
# (a) 3 本の軸（b1 = ±a0）で、同一平面にない配置も含めて |S| は 2.5 を超えない（一重項）
#     解析的には、a0 と a1 のなす角を γ、c = cos(γ/2) とする。b1 = a0 のとき
#     -S = 1 + b0·(a0+a1) - a0·a1 で、b0 について最大化すると |a0+a1| = 2c なので
#     -S ≤ 1 + 2c - (2c^2 - 1) = 2 + 2c - 2c^2 ≤ 2.5（c = 1/2）。最小側は -S ≥ 2 - 2c - 2c^2 ≥ -2。
rng4 = np.random.default_rng(11)


def _units(n):
    v = rng4.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1, keepdims=True)


for sgn in (1, -1):
    u, w, v = _units(200000), _units(200000), _units(200000)  # a0, a1, b0
    b1 = sgn * u
    Ed = lambda p, q: -(p * q).sum(1)
    S3d = Ed(u, v) + Ed(u, b1) + Ed(w, v) - Ed(w, b1)
    assert np.abs(S3d).max() <= 2.5 + 1e-9 and np.abs(S3d).max() > 2.49
cg = np.linspace(0, 1, 100001)
assert close((2 + 2 * cg - 2 * cg**2).max(), 2.5, 1e-9)

# (b) 一重項以外の状態では、二人が同じ組の方向（z と x）だけを使っても破れうる。
#     一重項のボブの粒子を y 軸のまわりに 45° 回転させた状態で、負号の位置を変えた
#     CHSH 量 E00 + E01 - E10 + E11 の絶対値が 2√2 になる。
t = np.radians(45)
Ry = np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * sy
psi_rot = kron(I2, Ry) @ singlet
Er = lambda A, B: np.real(psi_rot.conj() @ kron(A, B) @ psi_rot)
S_var = Er(sz, sz) + Er(sz, sx) - Er(sx, sz) + Er(sx, sx)
assert close(abs(S_var), 2 * np.sqrt(2), 1e-12)
# 同じ演算子の組（両側とも σz, σx）でも、状態を選べば CHSH 演算子の固有値は ±2√2 に達する
S_op = kron(sz, sz) + kron(sz, sx) + kron(sx, sz) - kron(sx, sx)
assert close(np.linalg.eigvalsh(S_op).max(), 2 * np.sqrt(2), 1e-12)

# (c) ベル 1964 の不等式は、b1 = a0 と完全な反相関 E(0,1) = -1 のもとでの S >= -2
for _ in range(2000):
    E00, E10, E11 = rng4.uniform(-1, 1, 3)
    S_ = E00 - 1 + E10 - E11
    # ベルの形：1 + P(b,c) >= |P(a,b) - P(a,c)| の一方の向き。a=a1, b=b0, c=a0 として
    # 1 + E00 >= E11 - E10  ⇔  S >= -2
    assert (1 + E00 >= E11 - E10 - 1e-12) == (S_ >= -2 - 1e-12)

# (d) ファインの定理の注意：信号を送れる相関は、CHSH 型の不等式をすべて満たしても局所模型を持たない。
#     例：相関はすべて 0 だが、アリスの周辺確率がボブの設定 y に依存する（y=0 で +1 が確率 1、y=1 で 0）。
def _p(a, b, x, y):  # a,b ∈ {+1,-1}
    pa = 1.0 if ((a == 1) == (y == 0)) else 0.0
    return pa * 0.5
Es_sig = {(x, y): sum(a * b * _p(a, b, x, y) for a in (1, -1) for b in (1, -1)) for x in (0, 1) for y in (0, 1)}
for s0, s1, s2, s3 in [(1, 1, 1, -1), (1, 1, -1, 1), (1, -1, 1, 1), (-1, 1, 1, 1)]:
    assert abs(s0 * Es_sig[(0, 0)] + s1 * Es_sig[(0, 1)] + s2 * Es_sig[(1, 0)] + s3 * Es_sig[(1, 1)]) <= 2
# 周辺確率 Pr(a=+1 | x, y) が y に依存するので、(L)(I) の形（周辺は y によらない）には書けない
assert _p(1, 1, 0, 0) + _p(1, -1, 0, 0) != _p(1, 1, 0, 1) + _p(1, -1, 0, 1)
print("ch07: techreview checks (3D 3-axis bound, non-singlet same-direction violation, Bell 1964, Fine) passed")
