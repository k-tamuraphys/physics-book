"""第11章「測定過程の量子力学」の検算。

実行: python3 checks/ch11_measurement.py
本文に現れる数値・恒等式をすべて assert で確かめる。
"""
import numpy as np

rng = np.random.default_rng(11)
I2 = np.eye(2)
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)


def kron(*vs):
    out = np.array([1.0 + 0j])
    for v in vs:
        out = np.kron(out, v)
    return out


def proj(v):
    v = np.asarray(v, dtype=complex)
    return np.outer(v, v.conj())


def ptrace_second(rho, dA, dB):
    """A⊗B の密度行列から B を部分トレースする。"""
    r = rho.reshape(dA, dB, dA, dB)
    return np.einsum("ikjk->ij", r)


def ptrace_first(rho, dA, dB):
    r = rho.reshape(dA, dB, dA, dB)
    return np.einsum("kikj->ij", r)


# ---------------------------------------------------------------------------
# 1. フォン・ノイマンの測定模型：CNOT による前測定（sec:11-von-neumann）
# ---------------------------------------------------------------------------
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
assert np.allclose(CNOT.conj().T @ CNOT, np.eye(4))  # ユニタリ
Mr, M0, M1 = k0, k0, k1  # 装置量子ビット：準備完了 = |0>, 指針 0 = |0>, 指針 1 = |1>
assert np.allclose(CNOT @ kron(k0, Mr), kron(k0, M0))
assert np.allclose(CNOT @ kron(k1, Mr), kron(k1, M1))
# 本文の数値例 alpha = sqrt(0.7), beta = i sqrt(0.3)
alpha, beta = np.sqrt(0.7), 1j * np.sqrt(0.3)
psi = alpha * k0 + beta * k1
out = CNOT @ kron(psi, Mr)
assert np.allclose(out, alpha * kron(k0, M0) + beta * kron(k1, M1))
# エンタングルしている：係数行列の行列式（第6章の判定）が 0 でない
C = out.reshape(2, 2)
assert abs(np.linalg.det(C)) > 0.1
# 系の縮約密度演算子は非選択的測定 eq:05-nonselective と同じ形
rhoS = ptrace_second(proj(out), 2, 2)
assert np.allclose(rhoS, np.diag([0.7, 0.3]))
P0, P1 = proj(k0), proj(k1)
assert np.allclose(rhoS, P0 @ proj(psi) @ P0 + P1 @ proj(psi) @ P1)
# 装置側の縮約も同じ
rhoM = ptrace_first(proj(out), 2, 2)
assert np.allclose(rhoM, np.diag([0.7, 0.3]))
# 純粋度は 0.7^2+0.3^2 = 0.58
assert np.isclose(np.trace(rhoS @ rhoS).real, 0.58)

# 線形性：結果が一つに決まった状態 |0>|M0> へは移せない（内積の保存）
# <+ r | + r> = 1, しかし U が |0>|M0> へ送るなら <0 r|+ r> = 1/sqrt2 と <0M0|0M0> = 1 が矛盾
lhs = np.vdot(kron(k0, Mr), kron(kp, Mr))  # 1/sqrt2
rhs = np.vdot(CNOT @ kron(k0, Mr), kron(k0, M0))  # 1
assert np.isclose(lhs, 1 / np.sqrt(2)) and np.isclose(rhs, 1)

# ---------------------------------------------------------------------------
# 2. 連続的な指針：e^{-i c p/hbar} は平行移動、ガウス波束の重なり（sec:11-von-neumann）
# ---------------------------------------------------------------------------
N = 4096
L = 80.0
x = (np.arange(N) - N // 2) * (L / N)
dx = L / N
sigma = 1.0


def phi(x, s=sigma):
    return (2 * np.pi * s**2) ** (-0.25) * np.exp(-x**2 / (4 * s**2))


assert np.isclose(np.sum(np.abs(phi(x)) ** 2) * dx, 1.0)
# 標準偏差が sigma
assert np.isclose(np.sqrt(np.sum(x**2 * np.abs(phi(x)) ** 2) * dx), sigma)
# 運動量表示で e^{-i c p / hbar} を掛けると phi(x - c)（hbar = 1）
k = 2 * np.pi * np.fft.fftfreq(N, d=dx)
c = 3.7
shifted = np.fft.ifft(np.exp(-1j * c * k) * np.fft.fft(phi(x)))
assert np.allclose(shifted, phi(x - c), atol=1e-8)
# 重なり <phi(x-d/2)|phi(x+d/2)> = exp(-d^2/(8 sigma^2))
for d in [0.5, 1.0, 2.0, 4.0, 6.0]:
    ov = np.sum(phi(x - d / 2) * phi(x + d / 2)) * dx
    assert np.isclose(ov, np.exp(-d**2 / (8 * sigma**2)), atol=1e-10)
# 本文の数値：d = 6 sigma で exp(-4.5) = 0.011、d = 10 sigma で 3.7e-6
assert np.isclose(np.exp(-36 / 8), 0.0111, atol=1e-4)
assert np.isclose(np.exp(-100 / 8), 3.73e-6, rtol=1e-2)
# d = 2 sigma で exp(-0.5) = 0.607
assert np.isclose(np.exp(-4 / 8), 0.6065, atol=1e-4)

# ---------------------------------------------------------------------------
# 3. SG：H ∝ sigma_z ⊗ z は運動量を ±kappa t だけずらす（sec:11-von-neumann）
# ---------------------------------------------------------------------------
# e^{+i kappa t z/hbar} を掛けた波束の運動量期待値が kappa t だけずれる
kap_t = 2.0
for sgn in (+1, -1):
    w = np.exp(1j * sgn * kap_t * x) * phi(x)
    dw = np.gradient(w, dx)
    pexp = np.real(np.sum(w.conj() * (-1j) * dw) * dx)
    assert np.isclose(pexp, sgn * kap_t, atol=1e-3)

# ---------------------------------------------------------------------------
# 4. フォン・ノイマン連鎖：3 段の連鎖で切断の位置によらない（sec:11-chain）
# ---------------------------------------------------------------------------
# S, M, M', O の 4 量子ビット。各段は直前の指針を写す CNOT。
def cnot(n, c, t):
    """n 量子ビット上で制御 c、標的 t の CNOT。"""
    dim = 2**n
    U = np.zeros((dim, dim))
    for b in range(dim):
        bits = [(b >> (n - 1 - q)) & 1 for q in range(n)]
        if bits[c]:
            bits[t] ^= 1
        b2 = sum(bit << (n - 1 - q) for q, bit in enumerate(bits))
        U[b2, b] = 1
    return U


def pointer_proj(n, q, j):
    """量子ビット q（0 番目が S）を j と読む射影 I⊗…⊗|j><j|⊗…⊗I。"""
    ops = [I2] * n
    ops[q] = proj(k0 if j == 0 else k1)
    out = np.array([[1.0]])
    for o in ops:
        out = np.kron(out, o)
    return out


n = 4
init = kron(psi, k0, k0, k0)
U1, U2, U3 = cnot(n, 0, 1), cnot(n, 1, 2), cnot(n, 2, 3)
states = [init, U1 @ init, U2 @ U1 @ init, U3 @ U2 @ U1 @ init]
probs = {}
for cut in range(4):  # cut = 0: S に適用, 1: M に, 2: M' に, 3: O に
    st = states[cut]
    pr = [np.real(np.vdot(st, pointer_proj(n, cut, j) @ st)) for j in (0, 1)]
    probs[cut] = pr
    assert np.allclose(pr, [0.7, 0.3])
    # 結果 j を条件とした S の状態は |j>
    for j in (0, 1):
        post = pointer_proj(n, cut, j) @ st
        post = post / np.linalg.norm(post)
        rho_post = proj(post)
        rS = rho_post.reshape(2, 8, 2, 8)
        rS = np.einsum("ikjk->ij", rS)
        assert np.allclose(rS, proj(k0 if j == 0 else k1))
# 早い位置で要請3 を使ってから連鎖を進めても、後の指針は同じ j を確率 1 で示す
for j in (0, 1):
    post = pointer_proj(n, 0, j) @ init
    post = post / np.linalg.norm(post)
    fin = U3 @ U2 @ U1 @ post
    for q in range(4):
        assert np.isclose(np.real(np.vdot(fin, pointer_proj(n, q, j) @ fin)), 1.0)
# S だけについての予言（縮約密度演算子）は、切断をどこに置いても同じ
rho_S_list = []
for cut in range(4):
    st = states[cut]
    rho = sum(pointer_proj(n, cut, j) @ proj(st) @ pointer_proj(n, cut, j) for j in (0, 1))
    r = rho.reshape(2, 8, 2, 8)
    rho_S_list.append(np.einsum("ikjk->ij", r))
for r in rho_S_list:
    assert np.allclose(r, np.diag([0.7, 0.3]))

# 一般の物理量 A（基底 |a_j>）と一般の直交指針でも成り立つ（ランダム）
for trial in range(20):
    Q, _ = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    a = [Q[:, 0], Q[:, 1]]
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    v /= np.linalg.norm(v)
    cj = [np.vdot(a[j], v) for j in (0, 1)]
    # 指針 3 準位：r, 0, 1 → 直交する |m_0>, |m_1> を 3 次元の中にランダムに
    Qm, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    m = [Qm[:, 0], Qm[:, 1]]
    final = sum(cj[j] * np.kron(a[j], m[j]) for j in (0, 1))
    for j in (0, 1):
        Pm = np.kron(I2, proj(m[j]))
        PA = np.kron(proj(a[j]), np.eye(3))
        assert np.isclose(np.vdot(final, Pm @ final).real, abs(cj[j]) ** 2)
        assert np.isclose(np.vdot(final, PA @ final).real, abs(cj[j]) ** 2)

# ただし書き (ii)：S+M 全体の干渉を見る測定では切断の位置で予言が変わる
Psi = (kron(k0, M0) + kron(k1, M1)) / np.sqrt(2)  # alpha = beta = 1/sqrt2
PiPsi = proj(Psi)
p_quantum = np.real(np.vdot(Psi, PiPsi @ Psi))
rho_cut_at_S = 0.5 * (proj(kron(k0, M0)) + proj(kron(k1, M1)))
p_cut_S = np.real(np.trace(rho_cut_at_S @ PiPsi))
assert np.isclose(p_quantum, 1.0) and np.isclose(p_cut_S, 0.5)

# ---------------------------------------------------------------------------
# 5. 経路情報と干渉：明瞭度 = |<M0|M1>|（sec:11-which-path、eq:11-visibility）
# ---------------------------------------------------------------------------
def pD0(phi_, m0, m1):
    """光子 (|0> + e^{-i phi}|1>)/sqrt2（第5章の規約：位相板は経路 A）と記録装置。D0 は |+> への射影。"""
    st = (np.kron(k0, m0) + np.exp(-1j * phi_) * np.kron(k1, m1)) / np.sqrt(2)
    dM = len(m0)
    rho_ph = ptrace_second(proj(st), 2, dM)
    return np.real(np.vdot(kp, rho_ph @ kp)), rho_ph


phis = np.linspace(0, 2 * np.pi, 721)
for trial in range(30):
    dM = 3
    m0 = rng.normal(size=dM) + 1j * rng.normal(size=dM)
    m1 = rng.normal(size=dM) + 1j * rng.normal(size=dM)
    m0 /= np.linalg.norm(m0)
    m1 /= np.linalg.norm(m1)
    ov = np.vdot(m1, m0)  # <M1|M0>
    vals = np.array([pD0(f, m0, m1)[0] for f in phis])
    V = (vals.max() - vals.min()) / (vals.max() + vals.min())
    assert np.isclose(V, abs(ov), atol=1e-4)
    # 非対角成分 rho_01 = (1/2) e^{+i phi} <M1|M0>
    f = 0.9
    _, r = pD0(f, m0, m1)
    assert np.isclose(r[0, 1], 0.5 * np.exp(1j * f) * ov)
    assert np.isclose(r[0, 0], 0.5) and np.isclose(r[1, 1], 0.5)
    # Pr(D0) = (1 + |ov| cos(phi + arg ov))/2
    assert np.isclose(pD0(f, m0, m1)[0], 0.5 * (1 + abs(ov) * np.cos(f + np.angle(ov))))
# 記録装置がないとき（M0 = M1）は第5章と同じ Pr(D0) = cos^2(phi/2)、rho_01 = e^{i phi}/2
for f in [0.0, 0.7, 2.0]:
    pr, r = pD0(f, k0, k0)
    assert np.isclose(pr, np.cos(f / 2) ** 2) and np.isclose(r[0, 1], 0.5 * np.exp(1j * f))
# 記録装置を量子ビットの角度 theta で：|M1> = cos th |M0> + sin th |M0perp>、明瞭度 |cos th|
for th in [0, np.pi / 6, np.pi / 4, np.pi / 3, np.pi / 2]:
    m0 = k0
    m1 = np.cos(th) * k0 + np.sin(th) * k1
    vals = np.array([pD0(f, m0, m1)[0] for f in phis])
    V = (vals.max() - vals.min()) / (vals.max() + vals.min())
    assert np.isclose(V, abs(np.cos(th)), atol=1e-4)
# 本文の数値：theta = 60° で明瞭度 0.5、Pr(D0) は 0.25〜0.75
th = np.pi / 3
vals = np.array([pD0(f, k0, np.cos(th) * k0 + np.sin(th) * k1)[0] for f in phis])
assert np.isclose(vals.max(), 0.75, atol=1e-4) and np.isclose(vals.min(), 0.25, atol=1e-4)

# 量子消去：記録装置を |M±> = (|M0> ± |M1>)/sqrt2 で測り、結果ごとに分ける
for f in [0.0, 0.7, np.pi / 2, 2.0, np.pi]:
    st = (np.kron(k0, k0) + np.exp(-1j * f) * np.kron(k1, k1)) / np.sqrt(2)
    tot = 0
    for s, mm in ((+1, kp), (-1, km)):
        Pjoint = np.kron(proj(kp), proj(mm))  # D0 かつ 記録装置が ±
        Pm = np.kron(I2, proj(mm))
        pm = np.real(np.vdot(st, Pm @ st))
        assert np.isclose(pm, 0.5)
        cond = np.real(np.vdot(st, Pjoint @ st)) / pm
        expect = np.cos(f / 2) ** 2 if s > 0 else np.sin(f / 2) ** 2
        assert np.isclose(cond, expect)
        tot += pm * cond
    assert np.isclose(tot, 0.5)  # 合計すると縞は消えている

# ---------------------------------------------------------------------------
# 6. 間接測定模型から測定演算子・POVM（sec:11-general）
# ---------------------------------------------------------------------------
for trial in range(20):
    dS, dM = 2, 3
    Z = rng.normal(size=(dS * dM, dS * dM)) + 1j * rng.normal(size=(dS * dM, dS * dM))
    U, _ = np.linalg.qr(Z)
    r = np.zeros(dM, dtype=complex)
    r[0] = 1
    Ms = []
    for mi in range(dM):
        bm = np.zeros(dM, dtype=complex)
        bm[mi] = 1
        # M_m = (I ⊗ <m|) U (I ⊗ |r>)
        left = np.kron(I2, bm.conj()[None, :])
        right = np.kron(I2, r[:, None])
        Ms.append(left @ U @ right)
    S = sum(Mm.conj().T @ Mm for Mm in Ms)
    assert np.allclose(S, I2)  # 完全性
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    v /= np.linalg.norm(v)
    full = U @ np.kron(v, r)
    for mi, Mm in enumerate(Ms):
        bm = np.zeros(dM)
        bm[mi] = 1
        pr_full = np.real(np.vdot(full, np.kron(I2, proj(bm)) @ full))
        assert np.isclose(pr_full, np.real(np.vdot(v, Mm.conj().T @ Mm @ v)))
        # 結果 m の後の S の状態（全体の状態の S 成分）
        post_full = np.kron(I2, proj(bm)) @ full
        post_S = (np.kron(I2, bm.conj()[None, :]) @ post_full)
        assert np.allclose(post_S, Mm @ v)
        E = Mm.conj().T @ Mm
        assert np.all(np.linalg.eigvalsh(E) >= -1e-12)  # 半正定値

# 理想的なフォン・ノイマン模型では M_j = |j><j|（射影測定）
Ms = []
for j, mj in ((0, k0), (1, k1)):
    left = np.kron(I2, mj.conj()[None, :])
    right = np.kron(I2, k0[:, None])
    Ms.append(left @ CNOT @ right)
assert np.allclose(Ms[0], P0) and np.allclose(Ms[1], P1)

# --- 例 (1) 弱い測定 ---------------------------------------------------------
def weak_ops(theta):
    eps = (np.pi / 2 - theta) / 2
    M0w = np.diag([np.cos(eps), np.sin(eps)])
    M1w = np.diag([np.sin(eps), np.cos(eps)])
    return M0w, M1w, eps


for theta in np.linspace(0, np.pi / 2, 11):
    M0w, M1w, eps = weak_ops(theta)
    assert np.allclose(M0w.T @ M0w + M1w.T @ M1w, I2)
    # 指針状態 |mu_0> = cos eps|0> + sin eps|1>, |mu_1> = sin eps|0> + cos eps|1>、重なり cos theta
    mu0 = np.cos(eps) * k0 + np.sin(eps) * k1
    mu1 = np.sin(eps) * k0 + np.cos(eps) * k1
    assert np.isclose(np.vdot(mu0, mu1).real, np.cos(theta))
    # 制御ユニタリで実現：U|j>|0> = |j>|mu_j>
    R0 = np.column_stack([mu0, np.array([-np.sin(eps), np.cos(eps)])])
    R1 = np.column_stack([mu1, np.array([np.cos(eps), -np.sin(eps)])])
    Uw = np.kron(P0, R0) + np.kron(P1, R1)
    assert np.allclose(Uw.conj().T @ Uw, np.eye(4))
    for j, Mm in ((0, M0w), (1, M1w)):
        bm = k0 if j == 0 else k1
        left = np.kron(I2, bm.conj()[None, :])
        right = np.kron(I2, k0[:, None])
        assert np.allclose(left @ Uw @ right, Mm)
    # 情報：S が |0> のとき推定（結果 0 なら |0>）が当たる確率 = cos^2 eps = (1 + sin theta)/2
    Pc = np.real(np.vdot(k0, M0w.T @ M0w @ k0))
    assert np.isclose(Pc, (1 + np.sin(theta)) / 2)
    # 擾乱：|+> の非対角成分は cos theta 倍になる（非選択的）
    rho = proj(kp)
    rho2 = M0w @ rho @ M0w.T + M1w @ rho @ M1w.T
    assert np.isclose(rho2[0, 1].real, 0.5 * np.cos(theta))
    # 測定後に x を測って -1 が出る確率 (1 - cos theta)/2
    assert np.isclose(np.real(np.vdot(km, rho2 @ km)), (1 - np.cos(theta)) / 2)
    # 釣り合いの関係 (2Pc - 1)^2 + cos^2 theta = 1
    assert np.isclose((2 * Pc - 1) ** 2 + np.cos(theta) ** 2, 1)
# 本文の数値例 theta = 0.2 rad（弱い）と theta = pi/2（強い）
M0w, M1w, eps = weak_ops(0.2)
assert np.isclose((1 + np.sin(0.2)) / 2, 0.5993, atol=1e-4)
assert np.isclose((1 - np.cos(0.2)) / 2, 0.00997, atol=1e-5)
# theta = pi/6
assert np.isclose((1 + np.sin(np.pi / 6)) / 2, 0.75)
assert np.isclose((1 - np.cos(np.pi / 6)) / 2, 0.0670, atol=1e-4)

# --- 例 (2) |0> と |+> の誤りのない識別 ---------------------------------------
s = abs(np.vdot(k0, kp))  # 1/sqrt2
kk = 1 / (1 + s)
assert np.isclose(kk, 2 - np.sqrt(2))
E_plus = kk * proj(k1)  # 「|+> だった」と結論する
E_zero = kk * proj(km)  # 「|0> だった」と結論する
E_q = I2 - E_plus - E_zero  # 判定不能
assert np.all(np.linalg.eigvalsh(E_q) >= -1e-12)
assert np.isclose(min(np.linalg.eigvalsh(E_q)), 0, atol=1e-12)  # k は最大
# 誤りがない
assert np.isclose(np.vdot(k0, E_plus @ k0).real, 0)
assert np.isclose(np.vdot(kp, E_zero @ kp).real, 0)
ps_plus = np.vdot(kp, E_plus @ kp).real
ps_zero = np.vdot(k0, E_zero @ k0).real
assert np.isclose(ps_plus, 1 - s) and np.isclose(ps_zero, 1 - s)
assert np.isclose(1 - s, 0.2929, atol=1e-4)
assert np.isclose(s, 0.7071, atol=1e-4)
# E_q の行列 = (1/sqrt2) * |+i'>... 具体的に：成分を確認
Eq_expected = np.array([[1 - kk / 2, kk / 2], [kk / 2, 1 - kk / 2 - kk]])
assert np.allclose(E_q, Eq_expected)
assert np.isclose(kk / 2, 0.2929, atol=1e-4)
# E_q = (1-s)/... ：|psi_q> ∝ (|0>+|+>) 方向の射影の定数倍であることを確認
v_q = (k0 + kp)
v_q = v_q / np.linalg.norm(v_q)
lam = np.trace(E_q).real
assert np.allclose(E_q, lam * proj(v_q))
# lam = 2 - 2k + ... 数値で
assert np.isclose(lam, 2 - 2 * kk, atol=1e-12)
assert np.isclose(lam, 2 * np.sqrt(2) - 2, atol=1e-12)
# 射影測定で誤りなく識別する最良の方法は z 測定（または x 測定）で成功確率 1/4（事前確率 1/2 ずつ）
best_proj = 0.5 * 0.5
assert np.isclose(best_proj, 0.25)
assert 0.5 * ps_plus + 0.5 * ps_zero > best_proj
# 2 次元のあらゆる射影測定（基底を角度で走査）で、誤りなし条件を満たすものの最良値
best = 0
for a in np.linspace(0, np.pi, 3601):
    b0 = np.array([np.cos(a), np.sin(a)], dtype=complex)
    b1 = np.array([-np.sin(a), np.cos(a)], dtype=complex)
    # 結果 b に「|+>」「|0>」「不明」のどれかを割り当てる。誤りなしの条件を満たす割り当てのみ
    for lab0 in ("plus", "zero", "q"):
        for lab1 in ("plus", "zero", "q"):
            ok = True
            succ = 0
            for b, lab in ((b0, lab0), (b1, lab1)):
                if lab == "plus":
                    if abs(np.vdot(b, k0)) ** 2 > 1e-9:
                        ok = False
                    succ += 0.5 * abs(np.vdot(b, kp)) ** 2
                if lab == "zero":
                    if abs(np.vdot(b, kp)) ** 2 > 1e-9:
                        ok = False
                    succ += 0.5 * abs(np.vdot(b, k0)) ** 2
            if ok:
                best = max(best, succ)
assert np.isclose(best, 0.25, atol=1e-6)
# ヘルストロム（第10章）：誤りを許すと 0.854
assert np.isclose(0.5 * (1 + np.sqrt(1 - s**2)), 0.8536, atol=1e-4)
# ナイマルク：V = Σ |m>_M ⊗ sqrt(E_m) は等長（V†V = I）
from scipy.linalg import sqrtm

Ms_d = [np.array(sqrtm(E)) for E in (E_plus, E_zero, E_q)]
V = sum(np.kron(Mm, np.eye(3)[:, [mi]]) for mi, Mm in enumerate(Ms_d))
assert np.allclose(V.conj().T @ V, I2)

# --- 例 (3) 光子の検出：測定後に光子は残らない -------------------------------
vac, one = k0, k1  # 光子の数 0, 1
M_click = np.outer(vac, one.conj())
M_none = np.outer(vac, vac.conj())
assert np.allclose(M_click.conj().T @ M_click + M_none.conj().T @ M_none, I2)
st = 0.6 * vac + 0.8 * one
assert np.isclose(np.linalg.norm(M_click @ st) ** 2, 0.64)
post = M_click @ st / np.linalg.norm(M_click @ st)
assert np.allclose(post, vac)
# 再測定すると「検出」の確率は 0：再現性がない
assert np.isclose(np.linalg.norm(M_click @ post) ** 2, 0)


# ---------------------------------------------------------------------------
# 7. 改稿で追加した検算
# ---------------------------------------------------------------------------
# 7a. thm:11-unitary-extension：正規直交な組を正規直交な組に移す対応はユニタリに拡張できる
def complete_basis(vs, d):
    basis = [v / np.linalg.norm(v) for v in vs]
    for e in np.eye(d, dtype=complex):
        w = e - sum(b * np.vdot(b, e) for b in basis)
        if np.linalg.norm(w) > 1e-8:
            basis.append(w / np.linalg.norm(w))
        if len(basis) == d:
            break
    return basis

d = 6
Q1, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
Q2, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
us = [Q1[:, i] for i in range(3)]
vs = [Q2[:, i] for i in range(3)]
ub, vb = complete_basis(us, d), complete_basis(vs, d)
U_ext = sum(np.outer(v, u.conj()) for u, v in zip(ub, vb))
assert np.allclose(U_ext.conj().T @ U_ext, np.eye(d)) and np.allclose(U_ext @ U_ext.conj().T, np.eye(d))
for u, v in zip(us, vs):
    assert np.allclose(U_ext @ u, v)

# 7b. thm:11-linearity（一般形）：系を乱し、指針の部分空間が多次元でも、出力の指針 0 の重みは |alpha|^2
dM = 6  # 装置：0..1 が準備完了の候補, 2..3 が「0 を示す」部分空間 H0, 4..5 が「1 を示す」H1
Pi0 = np.zeros((dM, dM)); Pi0[2, 2] = Pi0[3, 3] = 1
Pi1 = np.zeros((dM, dM)); Pi1[4, 4] = Pi1[5, 5] = 1
r = np.zeros(dM, complex); r[0] = 1
def rand_unit(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return v / np.linalg.norm(v)
# 出力 Phi_0 ∈ H_S ⊗ H0、Phi_1 ∈ H_S ⊗ H1（系の部分は任意＝乱されてよい、エンタングルしてもよい）
Phi0 = np.zeros(2 * dM, complex); Phi1 = np.zeros(2 * dM, complex)
c0 = rand_unit(4); c1 = rand_unit(4)
for idx, (sj, mk) in enumerate([(0, 2), (0, 3), (1, 2), (1, 3)]):
    Phi0[sj * dM + mk] = c0[idx]
for idx, (sj, mk) in enumerate([(0, 4), (0, 5), (1, 4), (1, 5)]):
    Phi1[sj * dM + mk] = c1[idx]
inp0, inp1 = np.kron(k0, r), np.kron(k1, r)
ub2 = complete_basis([inp0, inp1], 2 * dM)
vb2 = complete_basis([Phi0, Phi1], 2 * dM)
Ug = sum(np.outer(v, u.conj()) for u, v in zip(ub2, vb2))
assert np.allclose(Ug.conj().T @ Ug, np.eye(2 * dM))
al, be = np.sqrt(0.7), 1j * np.sqrt(0.3)
out = Ug @ np.kron(al * k0 + be * k1, r)
w0 = np.linalg.norm(np.kron(I2, Pi0) @ out) ** 2
w1 = np.linalg.norm(np.kron(I2, Pi1) @ out) ** 2
assert np.isclose(w0, 0.7) and np.isclose(w1, 0.3)

# 7c. ただし書き (ii)：Pi = |Psi><Psi| の測定は、U† をかけてから (S=+, M=M_r) を見ることと同じ
U = np.kron(proj(k0), I2) + np.kron(proj(k1), np.array([[0, 1], [1, 0]]))
Psi = U @ np.kron(kp, k0)
for _ in range(5):
    chi = rand_unit(4)
    a1 = abs(np.vdot(np.kron(kp, k0), U.conj().T @ chi)) ** 2
    a2 = abs(np.vdot(Psi, chi)) ** 2
    assert np.isclose(a1, a2)
# 手続き (A) は 1、手続き (B) は 1/2
assert np.isclose(abs(np.vdot(Psi, Psi)) ** 2, 1)
mixB = 0.5 * proj(np.kron(k0, k0)) + 0.5 * proj(np.kron(k1, k1))
assert np.isclose(np.trace(mixB @ proj(Psi)).real, 0.5)
# (B) を U† で実行：|0>|M0> → |0>|M_r>、S を ± で読むと + が 1/2
assert np.allclose(U.conj().T @ np.kron(k0, k0), np.kron(k0, k0))
assert np.isclose(abs(np.vdot(kp, k0)) ** 2, 0.5)

# 7d. 実験 4 の模型：スピン（x 基底）を位置 L/R に写し、再合流で戻す
psi0, psiL, psiR = np.eye(3, dtype=complex)
spin0 = k0
# 分離：|+>ψ0 → |+>ψL, |->ψ0 → |->ψR
Usplit = complete_basis([np.kron(kp, psi0), np.kron(km, psi0)], 6)
Vsplit = complete_basis([np.kron(kp, psiL), np.kron(km, psiR)], 6)
Us = sum(np.outer(v, u.conj()) for u, v in zip(Usplit, Vsplit))
after = Us @ np.kron(spin0, psi0)
recomb = Us.conj().T  # 再合流 = 分離の逆
final_A = recomb @ after
pA = np.linalg.norm(np.kron(proj(k0), np.eye(3)) @ final_A) ** 2
assert np.isclose(pA, 1.0)
pB = 0
for Ppos in (proj(psiL), proj(psiR)):
    branch = np.kron(I2, Ppos) @ after
    pb = np.linalg.norm(branch) ** 2
    fin = recomb @ (branch / np.sqrt(pb))
    pB += pb * np.linalg.norm(np.kron(proj(k0), np.eye(3)) @ fin) ** 2
assert np.isclose(pB, 0.5)

# 7e. 部分的な記録の制御回転 U_theta はユニタリで、<M0|M1> = cos theta
for th in np.linspace(0, np.pi / 2, 5):
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    Ut = np.kron(proj(k0), I2) + np.kron(proj(k1), R)
    assert np.allclose(Ut.conj().T @ Ut, np.eye(4))
    assert np.isclose(np.vdot(k0, R @ k0).real, np.cos(th))

# 7f. 誤りのない識別：det E_? = 1 - 2k + k^2/2、根は 2 ± sqrt2、trace 2 - 2k
for kk in np.linspace(0.05, 0.9, 18):
    Eq = I2 - kk * proj(k1) - kk * proj(km)
    assert np.isclose(np.linalg.det(Eq).real, 1 - 2 * kk + kk**2 / 2)
    assert np.isclose(np.trace(Eq).real, 2 - 2 * kk)
    psd = np.all(np.linalg.eigvalsh(Eq) > -1e-12)
    assert psd == (kk <= 2 - np.sqrt(2) + 1e-12)
# 一般の重なり s：k_max = 1/(1+s)、成功確率 1 - s
for s_ in (0.2, 0.5, 1 / np.sqrt(2), 0.9):
    th = np.arccos(s_)
    a = k0; b = np.cos(th) * k0 + np.sin(th) * k1
    aperp = np.array([0, 1], complex); bperp = np.sin(th) * k0 - np.cos(th) * k1
    kmax = 1 / (1 + s_)
    Eq = I2 - kmax * proj(aperp) - kmax * proj(bperp)
    ev = np.linalg.eigvalsh(Eq)
    assert ev.min() > -1e-12 and np.isclose(ev.min(), 0, atol=1e-12)
    assert np.isclose(kmax * abs(np.vdot(aperp, b)) ** 2, 1 - s_)
# 弱い測定：記録状態のなす角が chi
for chi in np.linspace(0, np.pi / 2, 7):
    g = (np.pi / 2 - chi) / 2
    mu0 = np.array([np.cos(g), np.sin(g)]); mu1 = np.array([np.sin(g), np.cos(g)])
    assert np.isclose(np.arccos(np.clip(mu0 @ mu1, -1, 1)), chi)

print("ch11: all checks passed")
