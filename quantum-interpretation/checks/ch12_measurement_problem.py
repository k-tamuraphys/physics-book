"""第12章「観測問題」の検算。

実行: python3 checks/ch12_measurement_problem.py
"""
import numpy as np

rng = np.random.default_rng(12)
I2 = np.eye(2)
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)


def proj(v):
    return np.outer(v, np.conj(v))


CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
Mr, M0, M1 = k0, k0, k1

# ---------------------------------------------------------------------------
# 1. 三つ組の不整合（sec:12-statement）
# ---------------------------------------------------------------------------
fin0 = CNOT @ np.kron(k0, Mr)
fin1 = CNOT @ np.kron(k1, Mr)
finp = CNOT @ np.kron(kp, Mr)
assert np.allclose(fin0, np.kron(k0, M0))
assert np.allclose(fin1, np.kron(k1, M1))
assert np.allclose(finp, (np.kron(k0, M0) + np.kron(k1, M1)) / np.sqrt(2))  # 線形性
# 指針の物理量 P = I ⊗ (0|M0><M0| + 1|M1><M1|) の固有状態ではない
Pptr = np.kron(I2, 0 * proj(M0) + 1 * proj(M1))
v = Pptr @ finp
# v が finp の定数倍かどうか：|<finp|v>|^2 = |v|^2 |finp|^2 なら定数倍
assert not np.isclose(abs(np.vdot(finp, v)) ** 2, np.linalg.norm(v) ** 2)
# 分散が 1/4（0 でない）
mean = np.vdot(finp, Pptr @ finp).real
var = np.vdot(finp, Pptr @ Pptr @ finp).real - mean**2
assert np.isclose(mean, 0.5) and np.isclose(var, 0.25)
# 0 と 1 の入れ替え（S と M の両方の X）で不変：対称性
X = np.array([[0, 1], [1, 0]], dtype=complex)
assert np.allclose(np.kron(X, X) @ finp, finp)
# 一般の alpha, beta でも指針の固有状態にならない（alpha beta != 0）
for a, b in [(np.sqrt(0.7), 1j * np.sqrt(0.3)), (0.99, np.sqrt(1 - 0.99**2))]:
    f = a * np.kron(k0, M0) + b * np.kron(k1, M1)
    m = np.vdot(f, Pptr @ f).real
    var = np.vdot(f, Pptr @ Pptr @ f).real - m**2
    assert np.isclose(var, abs(a) ** 2 * abs(b) ** 2) and var > 0

# ---------------------------------------------------------------------------
# 2. ウィグナーの友人（sec:12-cat-friend）
# ---------------------------------------------------------------------------
Psi = finp  # W から見た実験室全体：(|0 F0> + |1 F1>)/sqrt2
rho_mix = 0.5 * (proj(np.kron(k0, M0)) + proj(np.kron(k1, M1)))  # 友人の記述を混合として
Pi = proj(Psi)
p_sup = np.vdot(Psi, Pi @ Psi).real
p_mix = np.trace(rho_mix @ Pi).real
assert np.isclose(p_sup, 1.0) and np.isclose(p_mix, 0.5)
# 各成分との重なり |<Psi|0F0>|^2 = 1/2
assert np.isclose(abs(np.vdot(Psi, np.kron(k0, M0))) ** 2, 0.5)
# 射影の行列（基底 00, 01, 10, 11）
assert np.allclose(Pi, 0.5 * np.array([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]]))
# 直交補の射影 Psi^- = (|0F0> - |1F1>)/sqrt2 に対しては 0 と 1/2
Psim = (np.kron(k0, M0) - np.kron(k1, M1)) / np.sqrt(2)
assert np.isclose(abs(np.vdot(Psim, Psi)) ** 2, 0)
assert np.isclose(np.trace(rho_mix @ proj(Psim)).real, 0.5)
# 実現法：CNOT を逆に（CNOT† = CNOT）かけてから S を x で測る
back_sup = CNOT.conj().T @ Psi
assert np.allclose(back_sup, np.kron(kp, Mr))
Px = np.kron(proj(kp), I2)
assert np.isclose(np.vdot(back_sup, Px @ back_sup).real, 1.0)
rho_back = CNOT.conj().T @ rho_mix @ CNOT
assert np.isclose(np.trace(rho_back @ Px).real, 0.5)
# 「逆にかけて x 測定」は Psi への射影と同じ確率を与える（等価な測定）
P_equiv = CNOT @ Px @ CNOT.conj().T
# S を x、F を z で読み (+, 0) が出る射影は、逆にかける前の言葉では |Psi><Psi| そのもの
P_plus0 = CNOT @ np.kron(proj(kp), proj(Mr)) @ CNOT.conj().T
assert np.allclose(P_plus0, Pi)
# P_equiv は Psi と、もう一つのベクトル (|0 1> + |1 0>)/sqrt2 への射影の和
Phi2 = (np.kron(k0, k1) + np.kron(k1, k0)) / np.sqrt(2)
assert np.allclose(P_equiv, Pi + proj(Phi2))
# 友人の結果だけを見る測定（F を z で読む）では区別できない
PF0 = np.kron(I2, proj(M0))
assert np.isclose(np.vdot(Psi, PF0 @ Psi).real, np.trace(rho_mix @ PF0).real)
# S と F の縮約状態はどちらの記述でも同じ
def ptr2(rho):
    return np.einsum("ikjk->ij", rho.reshape(2, 2, 2, 2))


def ptr1(rho):
    return np.einsum("kikj->ij", rho.reshape(2, 2, 2, 2))


assert np.allclose(ptr2(proj(Psi)), ptr2(rho_mix))
assert np.allclose(ptr1(proj(Psi)), ptr1(rho_mix))

# ---------------------------------------------------------------------------
# 3. 応答 2：装置が混合状態から出発しても真の混合にならない（不溶性）
# ---------------------------------------------------------------------------
# 装置：次元 6。準備完了の微視状態 r_0, r_1（直交）、指針 0 の部分空間 H0（次元 2）、H1（次元 2）
dM = 6
for trial in range(10):
    q = rng.dirichlet([1, 1])  # 微視状態の重み
    basis = np.eye(dM, dtype=complex)
    r = [basis[0], basis[1]]
    # 各 j, k について |j>|r_k> -> |j>|m_{jk}>、m_{jk} は H_j 内の正規直交な組
    H0 = basis[:, 2:4]
    H1 = basis[:, 4:6]
    Q0, _ = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    Q1, _ = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    m = {(0, 0): H0 @ Q0[:, 0], (0, 1): H0 @ Q0[:, 1], (1, 0): H1 @ Q1[:, 0], (1, 1): H1 @ Q1[:, 1]}
    # ユニタリを構成：入力の正規直交組 {|j>|r_k>} を出力 {|j>|m_jk>} へ、残りは補空間どうしを対応させる
    ins = [np.kron(kj, r[kk]) for kj in (k0, k1) for kk in (0, 1)]
    outs = [np.kron(kj, m[(j, kk)]) for j, kj in enumerate((k0, k1)) for kk in (0, 1)]
    A = np.column_stack(ins)
    B = np.column_stack(outs)

    def complete(Mat):
        Qf, _ = np.linalg.qr(np.column_stack([Mat, rng.normal(size=(12, 12 - Mat.shape[1]))]))
        # 最初の列は Mat の列と位相だけ違う可能性があるので直交補だけを取り出す
        return Qf[:, Mat.shape[1]:]

    Ac, Bc = complete(A), complete(B)
    U = np.column_stack([B, Bc]) @ np.column_stack([A, Ac]).conj().T
    assert np.allclose(U.conj().T @ U, np.eye(12))
    for (j, kj) in enumerate((k0, k1)):
        for kk in (0, 1):
            assert np.allclose(U @ np.kron(kj, r[kk]), np.kron(kj, m[(j, kk)]))
    rho_in = np.kron(proj(kp), q[0] * proj(r[0]) + q[1] * proj(r[1]))
    rho_out = U @ rho_in @ U.conj().T
    # 指針の部分空間への射影
    Pi0 = np.kron(I2, H0 @ H0.conj().T)
    Pi1 = np.kron(I2, H1 @ H1.conj().T)
    off = Pi0 @ rho_out @ Pi1
    # Tr(off off†) = Σ q_k^2 / 4 > 0
    assert np.isclose(np.trace(off @ off.conj().T).real, np.sum(q**2) / 4)
    # 真の混合 Σ w_j rho_j（rho_j は指針 j の部分空間に台を持つ）なら off = 0
    rho_proper = Pi0 @ rho_out @ Pi0 + Pi1 @ rho_out @ Pi1
    assert np.allclose(Pi0 @ rho_proper @ Pi1, 0)
    # ウィグナー型の測定（U を逆にかけて S を x で測る）で区別できる：1 と 1/2
    Px12 = np.kron(proj(kp), np.eye(dM))
    p_sup = np.trace(U.conj().T @ rho_out @ U @ Px12).real
    p_proper = np.trace(U.conj().T @ rho_proper @ U @ Px12).real
    assert np.isclose(p_sup, 1.0) and np.isclose(p_proper, 0.5)
    # 指針の読みの統計は同じ
    for P in (Pi0, Pi1):
        assert np.isclose(np.trace(rho_out @ P).real, np.trace(rho_proper @ P).real)
        assert np.isclose(np.trace(rho_out @ P).real, 0.5)
    # ユニタリ発展で純粋度は変わらない
    assert np.isclose(np.trace(rho_out @ rho_out).real, np.trace(rho_in @ rho_in).real)
# 本文の数値例：q = (1/2, 1/2) なら Σ q^2/4 = 1/8
assert np.isclose(np.sum(np.array([0.5, 0.5]) ** 2) / 4, 0.125)

# ---------------------------------------------------------------------------
# 4. 選好基底の問題：基底の書き換え（sec:12-three-problems）
# ---------------------------------------------------------------------------
Mp = (M0 + M1) / np.sqrt(2)
Mm = (M0 - M1) / np.sqrt(2)
lhs = (np.kron(k0, M0) + np.kron(k1, M1)) / np.sqrt(2)
rhs = (np.kron(kp, Mp) + np.kron(km, Mm)) / np.sqrt(2)
assert np.allclose(lhs, rhs)
# y 基底でも：(|+i>|M_-i> + |-i>|M_+i>)/sqrt2 の形（共役に注意）
kpi = (k0 + 1j * k1) / np.sqrt(2)
kmi = (k0 - 1j * k1) / np.sqrt(2)
Mpi = (M0 + 1j * M1) / np.sqrt(2)
Mmi = (M0 - 1j * M1) / np.sqrt(2)
assert np.allclose(lhs, (np.kron(kpi, Mmi) + np.kron(kmi, Mpi)) / np.sqrt(2))
# alpha != beta では書き換えの基底は一意（シュミット係数が異なる）
a, b = np.sqrt(0.7), np.sqrt(0.3)
C = np.array([[a, 0], [0, b]])
sv = np.linalg.svd(C, compute_uv=False)
assert np.allclose(sorted(sv), sorted([a, b]))
# 一方 alpha = beta ではシュミット係数が縮退 → どの基底でも同じ形
sv2 = np.linalg.svd(np.eye(2) / np.sqrt(2), compute_uv=False)
assert np.allclose(sv2, [1 / np.sqrt(2)] * 2)
# 任意の実回転基底で同じ形になること（alpha = beta）
for t in np.linspace(0, np.pi, 7):
    e0 = np.cos(t) * k0 + np.sin(t) * k1
    e1 = -np.sin(t) * k0 + np.cos(t) * k1
    f0 = np.cos(t) * M0 + np.sin(t) * M1
    f1 = -np.sin(t) * M0 + np.cos(t) * M1
    assert np.allclose(lhs, (np.kron(e0, f0) + np.kron(e1, f1)) / np.sqrt(2))

# ---------------------------------------------------------------------------
# 5. シュレーディンガーの猫：一時間後の重ね合わせ（確率 1/2）とその主張の確認
# ---------------------------------------------------------------------------
alive, dead = k0, k1
und, dec = k0, k1
cat = (np.kron(und, alive) + np.kron(dec, dead)) / np.sqrt(2)
Palive = np.kron(I2, proj(alive))
assert np.isclose(np.vdot(cat, Palive @ cat).real, 0.5)
# 「生」の固有状態でも「死」の固有状態でもない
assert not np.allclose(Palive @ cat, cat) and not np.allclose(Palive @ cat, 0 * cat)


# ---------------------------------------------------------------------------
# 6. 改稿で追加した検算
# ---------------------------------------------------------------------------
rng = np.random.default_rng(12)
def rand_unit(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return v / np.linalg.norm(v)
# 6a. 別証 2：系の状態が変わる一般の場合 alpha|s0>|M0> + beta|s1>|M1> の指針の分散 = |alpha|^2 |beta|^2
al, be = np.sqrt(0.7), 1j * np.sqrt(0.3)
s0, s1 = rand_unit(2), rand_unit(2)
M0_, M1_ = k0, k1
Phi = al * np.kron(s0, M0_) + be * np.kron(s1, M1_)
N = np.kron(I2, proj(M1_))
mean = np.vdot(Phi, N @ Phi).real
var = np.vdot(Phi, N @ N @ Phi).real - mean**2
assert np.isclose(mean, 0.3) and np.isclose(var, 0.21)
# 6b. 友人の記憶を 3 状態（F_r, F_0, F_1）で表しても 1 と 1/2、U† の後 F は F_r に戻る
Fr, F0, F1 = np.eye(3, dtype=complex)
def kron3(a, b):
    return np.kron(a, b)
ins = [kron3(k0, Fr), kron3(k1, Fr)]
outs = [kron3(k0, F0), kron3(k1, F1)]
def complete(vs, d):
    basis = list(vs)
    for e in np.eye(d, dtype=complex):
        w = e - sum(b * np.vdot(b, e) for b in basis)
        if np.linalg.norm(w) > 1e-8:
            basis.append(w / np.linalg.norm(w))
        if len(basis) == d:
            break
    return basis
Ub = sum(np.outer(v, u.conj()) for u, v in zip(complete(ins, 6), complete(outs, 6)))
assert np.allclose(Ub.conj().T @ Ub, np.eye(6))
Psi3 = Ub @ kron3(kp, Fr)
assert np.allclose(Psi3, (kron3(k0, F0) + kron3(k1, F1)) / np.sqrt(2))
Pi3 = proj(Psi3)
mix3 = 0.5 * proj(kron3(k0, F0)) + 0.5 * proj(kron3(k1, F1))
assert np.isclose(np.vdot(Psi3, Pi3 @ Psi3).real, 1) and np.isclose(np.trace(mix3 @ Pi3).real, 0.5)
back = Ub.conj().T @ Psi3
assert np.allclose(back, kron3(kp, Fr))  # F は「まだ何も見ていない」状態に戻る
# 6c. Tr(X X†) は成分の絶対値の 2 乗の和、真の混合ではまたぐ成分が 0
X = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
assert np.isclose(np.trace(X @ X.conj().T).real, np.sum(np.abs(X) ** 2))
P0 = np.kron(I2, proj(k0)); P1 = np.kron(I2, proj(k1))
rho0 = P0 @ proj(rand_unit(4)) @ P0; rho0 /= np.trace(rho0)
rho1 = P1 @ proj(rand_unit(4)) @ P1; rho1 /= np.trace(rho1)
rt = 0.4 * rho0 + 0.6 * rho1
assert np.allclose(P0 @ rt @ P1, 0)
# 6d. 応答 3：系を乱す相互作用でも |+> の出力は指針 0 と 1 の重ね合わせ（重み 1/2 ずつ）
outp = (np.kron(s0, M0_) + np.kron(s1, M1_)) / np.sqrt(2)
assert np.isclose(np.linalg.norm(np.kron(I2, proj(M0_)) @ outp) ** 2, 0.5)

print("ch12: all checks passed")
