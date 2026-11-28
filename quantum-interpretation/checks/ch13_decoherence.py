"""第13章「デコヒーレンス」の検算。

実行: python3 checks/ch13_decoherence.py

規約（本文 sec:13-model と同じ）
- 相互作用 H = sum_k g_k sigma_z^(S) ⊗ sigma_z^(k)。g_k はエネルギーの次元を持つ。
- 時間発展 U(t) = exp(-i H t / hbar)。数値計算では hbar = 1、エネルギーの単位を g とする。
- 環境の各量子ビットの初期状態は |+>。
- デコヒーレンス因子 r(t) = <E_1(t)|E_0(t)> = prod_k cos(2 g_k t / hbar)。
- 縮約密度行列の非対角成分 rho_01 = alpha beta^* r(t)。
"""
import itertools
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(13)
I2 = np.eye(2, dtype=complex)
sz = np.diag([1.0, -1.0]).astype(complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
ket0 = np.array([1, 0], dtype=complex)
ket1 = np.array([0, 1], dtype=complex)
plus = (ket0 + ket1) / np.sqrt(2)
minus = (ket0 - ket1) / np.sqrt(2)
plus_i = (ket0 + 1j * ket1) / np.sqrt(2)
minus_i = (ket0 - 1j * ket1) / np.sqrt(2)


def kron_all(ops):
    out = np.array([[1.0 + 0j]])
    for o in ops:
        out = np.kron(out, o)
    return out


def kron_vec(vs):
    out = np.array([1.0 + 0j])
    for v in vs:
        out = np.kron(out, v)
    return out


def hamiltonian(g):
    """S を最初の因子とする (N+1) 量子ビットの H を、テンソル積から直接組み立てる。"""
    N = len(g)
    H = np.zeros((2 ** (N + 1), 2 ** (N + 1)), dtype=complex)
    for k, gk in enumerate(g):
        ops = [sz] + [I2] * N
        ops[1 + k] = sz
        H += gk * kron_all(ops)
    return H


def r_formula(g, t):
    return np.prod(np.cos(2 * np.asarray(g) * t))


def reduced_S(psi, N):
    """全体の状態ベクトルから S の縮約密度行列（部分トレース）を求める。"""
    M = psi.reshape(2, 2 ** N)
    return M @ M.conj().T


def close(a, b, tol=1e-10):
    return np.allclose(a, b, atol=tol, rtol=0)


# ---------------------------------------------------------------
# 1. r(t) の式を、状態ベクトルの直接計算（expm）と比較する（N = 6）
# ---------------------------------------------------------------
N = 6
g = rng.uniform(0.5, 1.5, N)
alpha, beta = np.sqrt(0.7), 1j * np.sqrt(0.3)  # 第11章の標準の数値例
H = hamiltonian(g)
psi0 = kron_vec([alpha * ket0 + beta * ket1] + [plus] * N)
for t in [0.0, 0.1, 0.37, 1.0, 2.5]:
    psi_t = expm(-1j * H * t) @ psi0
    rho = reduced_S(psi_t, N)
    r = r_formula(g, t)
    assert close(rho[0, 0], 0.7) and close(rho[1, 1], 0.3), "対角成分は変わらない"
    assert close(rho[0, 1], alpha * np.conj(beta) * r), "rho_01 = alpha beta^* r(t)"
    # 環境の状態を直接取り出して内積を計算する
    E0 = psi_t.reshape(2, -1)[0] / alpha
    E1 = psi_t.reshape(2, -1)[1] / beta
    assert close(np.vdot(E1, E0), r), "r = <E1|E0>"
print("1. N=6: 状態ベクトルの直接計算と r(t)=prod cos(2 g_k t/hbar) が一致")

# 各環境量子ビットの状態 |e_j^(k)(t)> の式
t = 0.83
for gk in g[:2]:
    th = gk * t
    e0 = (np.exp(-1j * th) * ket0 + np.exp(1j * th) * ket1) / np.sqrt(2)
    e1 = (np.exp(1j * th) * ket0 + np.exp(-1j * th) * ket1) / np.sqrt(2)
    assert close(expm(-1j * gk * t * sz) @ plus, e0)
    assert close(expm(+1j * gk * t * sz) @ plus, e1)
    assert close(np.vdot(e1, e0), np.cos(2 * th))

# N = 10 は対角行列として直接計算（2^11 次元）
N = 10
g10 = rng.uniform(0.5, 1.5, N)
diagH = np.real(np.diag(hamiltonian(g10)))
psi0 = kron_vec([alpha * ket0 + beta * ket1] + [plus] * N)
maxdev = 0.0
for t in np.linspace(0, 3, 31):
    psi_t = np.exp(-1j * diagH * t) * psi0
    rho = reduced_S(psi_t, N)
    maxdev = max(maxdev, abs(rho[0, 1] - alpha * np.conj(beta) * r_formula(g10, t)))
assert maxdev < 1e-12
print(f"   N=10（2^11 次元）でも最大のずれ {maxdev:.1e}")

# ---------------------------------------------------------------
# 2. 自明な例：N = 1
# ---------------------------------------------------------------
gg = 1.0
t1 = np.pi / (4 * gg)  # r = 0
e0 = expm(-1j * gg * t1 * sz) @ plus
e1 = expm(+1j * gg * t1 * sz) @ plus
assert close(abs(np.vdot(e1, e0)), 0.0)
assert close(abs(np.vdot(plus_i, e0)), 1.0), "|E_0> は |+i> に比例"
assert close(abs(np.vdot(minus_i, e1)), 1.0), "|E_1> は |-i> に比例"
t2 = np.pi / (2 * gg)  # r = -1
e0 = expm(-1j * gg * t2 * sz) @ plus
e1 = expm(+1j * gg * t2 * sz) @ plus
assert close(np.vdot(e1, e0), -1.0)
assert close(abs(np.vdot(minus, e0)), 1.0) and close(abs(np.vdot(minus, e1)), 1.0)
print("2. N=1: t=pi hbar/4g で r=0（環境は |+i>, |-i>）、t=pi hbar/2g で r=-1（どちらも |->）")

# ---------------------------------------------------------------
# 3. 非自明な例：環境の量子ビットが |0> から出発すると、相互作用があっても |r|=1
# ---------------------------------------------------------------
for t in [0.3, 1.1]:
    e0 = expm(-1j * gg * t * sz) @ ket0
    e1 = expm(+1j * gg * t * sz) @ ket0
    r0 = np.vdot(e1, e0)
    assert close(abs(r0), 1.0) and close(r0, np.exp(-2j * gg * t))
print("3. 環境が |0> から出発: r = e^{-2igt/hbar}、|r| = 1（記録が残らない）")

# ---------------------------------------------------------------
# 4. 結合がすべて等しいとき：r = cos^N(2gt/hbar)、t = pi hbar/(2g) で |r| = 1 に戻る
# ---------------------------------------------------------------
for N in [5, 20, 100]:
    geq = np.ones(N)
    assert close(r_formula(geq, np.pi / 2), (-1.0) ** N)
    assert close(r_formula(geq, np.pi), 1.0)
print("4. 等しい結合: t = pi hbar/(2g) で |r| = 1 に完全に戻る")

# ---------------------------------------------------------------
# 5. 短時間のガウス近似 r ≈ exp(-Gamma^2 t^2), Gamma^2 = 2 sum g_k^2 / hbar^2
# ---------------------------------------------------------------
x = 0.1
assert abs(np.log(np.cos(x)) - (-x ** 2 / 2 - x ** 4 / 12)) < 1e-7
for N in [20, 100, 1000]:
    gN = rng.uniform(0.5, 1.5, N)
    Gamma = np.sqrt(2 * np.sum(gN ** 2))
    tD = 1 / Gamma
    ts = np.linspace(0, 2.5 * tD, 200)
    exact = np.array([r_formula(gN, s) for s in ts])
    gauss = np.exp(-(Gamma * ts) ** 2)
    err = np.max(np.abs(exact - gauss))
    print(f"5. N={N:4d}: tau_D = 1/Gamma = {tD:.4f} hbar/g, 0..2.5 tau_D でのガウス近似の最大誤差 {err:.1e}")
    assert err < 0.25 / N ** 0.5 + 1e-3
    # t = tau_D での各因子の引数 2 g_k t / hbar の最大値は小さい
    assert np.max(2 * gN * tD) < 3.0 / np.sqrt(N) + 1e-12
# 本文の数値（一様分布 [0.5,1.5] g なら <g^2> = 13/12 g^2）
mean_g2 = 1 + 1 / 12
for N, val in [(20, 0.152), (100, 0.068)]:
    assert abs(1 / np.sqrt(2 * N * mean_g2) - val) < 1e-3

# ---------------------------------------------------------------
# 6. 長時間平均 <|r|^2> = 2^{-N}（周波数が整数比でないとき）とマルコフの不等式
# ---------------------------------------------------------------
for N in [3, 5, 8]:
    gN = rng.uniform(0.5, 1.5, N)
    ts = rng.uniform(0, 2e5, 400000)
    r2 = np.prod(np.cos(2 * np.outer(ts, gN)) ** 2, axis=1)
    m = r2.mean()
    assert abs(m / 2.0 ** (-N) - 1) < 0.05, (N, m)
print("6. 長時間平均 <|r|^2> ≈ 2^{-N} を N=3,5,8 で確認")
for N, val in [(20, 2 ** -10), (100, 2 ** -50)]:
    print(f"   N={N}: 典型的な |r| ~ 2^(-N/2) = {val:.1e}")
assert abs(2 ** -10 - 9.8e-4) < 1e-5 and abs(2 ** -50 - 8.9e-16) < 1e-17
bound = 2.0 ** -100 / 0.5 ** 2  # |r| >= 0.5 となる時間の割合の上限
assert abs(bound - 3.2e-30) < 0.1e-30
print(f"   N=100 で |r|>=0.5 となる時間の割合 <= {bound:.1e}")

# ---------------------------------------------------------------
# 7. 干渉縞：Pr(D0) = 1/2 + Re rho_01 = (1 + r cos phi)/2 （alpha=1/sqrt2, beta=e^{-i phi}/sqrt2：第5章の規約、位相板は経路 A）
# ---------------------------------------------------------------
N = 6
H = hamiltonian(g)
for t in [0.0, 0.2, 0.6]:
    for phi in [0.0, 1.0, np.pi]:
        a, b = 1 / np.sqrt(2), np.exp(-1j * phi) / np.sqrt(2)
        psi_t = expm(-1j * H * t) @ kron_vec([a * ket0 + b * ket1] + [plus] * N)
        rho = reduced_S(psi_t, N)
        PD0 = np.real(plus.conj() @ rho @ plus)
        r = r_formula(g, t)
        assert close(PD0, 0.5 * (1 + r * np.cos(phi)))
        assert close(rho[0, 1], 0.5 * np.exp(1j * phi) * r)  # rho_01 = e^{i phi} r / 2
print("7. 干渉縞 Pr(D0) = [1 + r(t) cos phi]/2、明瞭度 = |r(t)|")

# ---------------------------------------------------------------
# 8. 指針基底：|0>,|1> は純粋なまま、|+> は純粋度 (1+|r|^2)/2 に落ちる
# ---------------------------------------------------------------
t = 0.15
r = r_formula(g, t)
for theta in [0.0, np.pi / 4, np.pi / 2, np.pi]:
    a, b = np.cos(theta / 2), np.sin(theta / 2)
    psi_t = expm(-1j * H * t) @ kron_vec([a * ket0 + b * ket1] + [plus] * N)
    rho = reduced_S(psi_t, N)
    purity = np.real(np.trace(rho @ rho))
    assert close(purity, 1 - 0.5 * np.sin(theta) ** 2 * (1 - abs(r) ** 2))
print(f"8. 純粋度 = 1 - (sin^2 theta /2)(1-|r|^2)。t=0.15 で |r|={abs(r):.3f}、|+> の純粋度 {(1+abs(r)**2)/2:.3f}")

# 一般の H_int = S ⊗ E：S の固有状態は積状態のまま
Ssys = np.diag([1.0, -0.4, 2.0]).astype(complex)
Aenv = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
Eenv = Aenv + Aenv.conj().T
Hgen = np.kron(Ssys, Eenv)
Ugen = expm(-1j * Hgen * 0.7)
chi = rng.normal(size=4) + 1j * rng.normal(size=4)
chi /= np.linalg.norm(chi)
for j in range(3):
    sj = np.zeros(3, dtype=complex)
    sj[j] = 1
    out = Ugen @ np.kron(sj, chi)
    M = out.reshape(3, 4)
    assert np.linalg.matrix_rank(M, tol=1e-10) == 1, "固有状態は積状態のまま"
    assert close(M[j], expm(-1j * Ssys[j, j] * Eenv * 0.7) @ chi)

# ---------------------------------------------------------------
# 9. 装置 M と環境 E を含む状態での相関：z の相関は残り、x の相関は Re r に減る
# ---------------------------------------------------------------
def three_party_state(rE):
    """(|0>|M0>|E0> + |1>|M1>|E1>)/sqrt2、<E1|E0> = rE（実数）となる 2 次元の環境。"""
    E0 = ket0
    E1 = rE * ket0 + np.sqrt(1 - rE ** 2) * ket1
    return (kron_vec([ket0, ket0, E0]) + kron_vec([ket1, ket1, E1])) / np.sqrt(2), E0, E1


XM, ZM = sx, sz
for rE in [1.0, 0.6, 0.0]:
    Psi, E0, E1 = three_party_state(rE)
    cz = np.real(Psi.conj() @ np.kron(np.kron(sz, ZM), I2) @ Psi)
    cx = np.real(Psi.conj() @ np.kron(np.kron(sx, XM), I2) @ Psi)
    assert close(cz, 1.0) and close(cx, rE)
print("9. <sz⊗Z_M> = 1 のまま、<sx⊗X_M> = Re r（r=1 で 1、r=0 で 0）")

# ---------------------------------------------------------------
# 10. 見かけの混合：S+M の縮約は真の混合と同じ形だが、S+M+E の射影では 1 と 1/2
# ---------------------------------------------------------------
Psi, E0, E1 = three_party_state(0.0)
rhoSM = np.einsum('ae,be->ab', Psi.reshape(4, 2), Psi.reshape(4, 2).conj())
k00, k11 = kron_vec([ket0, ket0]), kron_vec([ket1, ket1])
proper = 0.5 * (np.outer(k00, k00.conj()) + np.outer(k11, k11.conj()))
assert close(rhoSM, proper), "S+M の縮約密度行列は真の混合と同じ"
Pi = np.outer(Psi, Psi.conj())
p_pure = np.real(Psi.conj() @ Pi @ Psi)
proper3 = 0.5 * (np.outer(kron_vec([ket0, ket0, E0]), kron_vec([ket0, ket0, E0]).conj())
                 + np.outer(kron_vec([ket1, ket1, E1]), kron_vec([ket1, ket1, E1]).conj()))
p_mix = np.real(np.trace(proper3 @ Pi))
assert close(p_pure, 1.0) and close(p_mix, 0.5)
# 分解の非一意性：1/2(|00><00|+|11><11|) = 1/2(|Phi+><Phi+| + |Phi-><Phi-|)
phip, phim = (k00 + k11) / np.sqrt(2), (k00 - k11) / np.sqrt(2)
assert close(proper, 0.5 * (np.outer(phip, phip.conj()) + np.outer(phim, phim.conj())))
print("10. S+M+E の射影で 1（重ね合わせ）と 1/2（真の混合）。S+M の混合は |Phi±> でも分解できる")

# ---------------------------------------------------------------
# 11. ズーレクの見積もり tau_D/tau_R = (lambda_th/Delta x)^2
# ---------------------------------------------------------------
hbar, kB = 1.054571817e-34, 1.380649e-23
m, T, dx = 1e-3, 300.0, 1e-2
lam = hbar / np.sqrt(2 * m * kB * T)
ratio = (lam / dx) ** 2
print(f"11. lambda_th = {lam:.2e} m, tau_D/tau_R = {ratio:.1e}")
assert abs(lam - 3.66e-23) < 0.01e-23 and abs(ratio - 1.34e-41) < 0.01e-41
age = 4.35e17  # 本文では「約 4.4e17 s」  # 宇宙年齢（秒、約 138 億年）
assert abs(13.8e9 * 3.156e7 - age) / age < 0.01
print(f"    tau_R = 宇宙年齢 なら tau_D = {age * ratio:.1e} s")
assert abs(age * ratio - 5.8e-24) < 0.1e-24
# 電子 1 個（300 K）の熱的ド・ブロイ波長も比較のため
lam_e = hbar / np.sqrt(2 * 9.109e-31 * kB * T)
assert 1.2e-9 < lam_e < 1.25e-9   # 約 1.2 nm
# 10 μm の塵の粒（1 g と同じ 300 K）では
rho_grain = 2.0e3  # kg/m^3（密度 2 g/cm^3 と仮定）
m_grain = rho_grain * 4 / 3 * np.pi * (5e-6) ** 3
assert abs(m_grain - 1.05e-12) < 0.01e-12

# ---------------------------------------------------------------
# 12. 常圧の空気中で 10 μm の塵の粒に当たる分子の数（毎秒）
# ---------------------------------------------------------------
p, mN2 = 101325.0, 28 * 1.6605e-27
n = p / (kB * T)
vbar = np.sqrt(8 * kB * T / (np.pi * mN2))
R = 5e-6
rate = n * vbar / 4 * 4 * np.pi * R ** 2
print(f"12. n = {n:.2e} m^-3, 平均の速さ {vbar:.0f} m/s, 衝突 {rate:.1e} 回/秒")
assert abs(n - 2.45e25) < 0.01e25 and abs(vbar - 476) < 2 and 8e17 < rate < 1e18

# 空気の分子のド・ブロイ波長（熱運動の運動量 sqrt(3 m kT)）と、全散乱率で頭打ちになる場合の時間
lam_air = 6.62607015e-34 / np.sqrt(3 * mN2 * kB * T)
print(f"    空気の分子のド・ブロイ波長 {lam_air:.1e} m（塵の間隔 1e-5 m よりはるかに短い）、1/衝突率 = {1/rate:.1e} s")
assert 2e-11 < lam_air < 4e-11 and 1.0e-18 < 1 / rate < 1.2e-18
assert abs(3e8 * 1e-18 - 3e-10) < 1e-12
rate_mol = n * vbar * np.pi * (5e-9) ** 2   # 直径 10 nm の大きな分子
print(f"    直径 10 nm の分子: 衝突 {rate_mol:.1e} 回/秒、1/衝突率 = {1/rate_mol:.1e} s")
assert 1.0e-12 < 1 / rate_mol < 1.2e-12

# ---------------------------------------------------------------
# 13. 長波長の散乱 1 回で重なりが 1 - epsilon なら、Gamma_c t 回で exp(-epsilon Gamma_c t)
# ---------------------------------------------------------------
eps, nsc = 1e-6, 3_000_000
assert abs((1 - eps) ** nsc - np.exp(-eps * nsc)) < 1e-6

# ---------------------------------------------------------------
# 14. 量子ダーウィニズムの最小例：CNOT で N 個の環境量子ビットに写す
# ---------------------------------------------------------------
Nd = 4
a, b = np.sqrt(0.7), 1j * np.sqrt(0.3)
ghz = a * kron_vec([ket0] * (Nd + 1)) + b * kron_vec([ket1] * (Nd + 1))
# 環境の 1 個（最後の量子ビット）と S の縮約状態：完全相関
T5 = ghz.reshape(2, 2, 2, 2, 2)
rho_S_last = np.einsum('abcde,fbcdg->aefg', T5, T5.conj()).reshape(4, 4)
expect = np.diag([0.7, 0, 0, 0.3])
assert close(rho_S_last, expect), "S と環境の断片 1 個は z について完全相関（干渉の項はない）"
print("14. CNOT の写し: S と環境の任意の 1 個の縮約は diag(0.7,0,0,0.3)")

# ---------------------------------------------------------------
# 15. レゲット–ガーグ：古典では K <= 1、量子（歳差 pi/3 ごと）では K = 3/2
# ---------------------------------------------------------------
Kmax = max(q1 * q2 + q2 * q3 - q1 * q3 for q1, q2, q3 in itertools.product([1, -1], repeat=3))
assert Kmax == 1
omega, tau = 1.0, np.pi / 3


def two_time_corr(t1, t2, rho0):
    """H = (hbar omega/2) sigma_x で歳差運動する量子ビットに、t1 と t2 で sigma_z の射影測定。"""
    Uf = lambda s: expm(-1j * 0.5 * omega * sx * s)
    P = [np.diag([1, 0]).astype(complex), np.diag([0, 1]).astype(complex)]
    vals = [1, -1]
    C = 0.0
    rho1 = Uf(t1) @ rho0 @ Uf(t1).conj().T
    for qa, Pa in zip(vals, P):
        post = Pa @ rho1 @ Pa
        post2 = Uf(t2 - t1) @ post @ Uf(t2 - t1).conj().T
        for qb, Pb in zip(vals, P):
            C += qa * qb * np.real(np.trace(Pb @ post2))
    return C


rho_mixed = I2 / 2
C12 = two_time_corr(0, tau, rho_mixed)
C23 = two_time_corr(tau, 2 * tau, rho_mixed)
C13 = two_time_corr(0, 2 * tau, rho_mixed)
assert close(C12, 0.5) and close(C23, 0.5) and close(C13, -0.5)
assert close(C12 + C23 - C13, 1.5)
print("15. レゲット–ガーグ: 古典 K<=1、量子 K = 1/2 + 1/2 + 1/2 = 3/2")

print("\nすべての検算が通った。")

# ---------------------------------------------------------------
# 16. 空洞 QED（Schlosshauer 2019 による数値）：D^2 = 4 nbar sin^2 chi、T_d = 2 T_r / D^2
# ---------------------------------------------------------------
D2a = 4 * 3.3 * np.sin(0.13 * np.pi) ** 2
D2b = 4 * 3.3 * np.sin(0.31 * np.pi) ** 2
assert abs(D2a - 2.1) < 0.05 and abs(D2b - 9.0) < 0.05 and abs(D2b / D2a - 4.3) < 0.1
D2c = 4 * 3.5 * np.sin(0.37 * np.pi) ** 2
Td = 2 * 0.13 / D2c
assert abs(Td - 0.022) < 0.001  # 熱的な雑音の補正前の目安 22 ms（補正後の予言 19.5 ms は文献値）
print(f"16. D^2 = {D2a:.1f}, {D2b:.1f}（比 {D2b/D2a:.1f}）。Deleglise: D^2 = {D2c:.1f}, 2T_r/D^2 = {Td*1e3:.0f} ms")
print("\nここまでの検算が通った。")

# ===============================================================
# 改稿で追加した検算（17〜26）
# ===============================================================
# ---------------------------------------------------------------
# 17. tau_D：g_k^2 の期待値 (13/12) g^2 による値と、図 13.2 の実際の乱数の組による値
# ---------------------------------------------------------------
rng_fig = np.random.default_rng(2024)
gs_fig = {N: rng_fig.uniform(0.5, 1.5, N) for N in [1, 5, 20, 100]}
assert abs(1 / np.sqrt(2 * 20 * 13 / 12) - 0.152) < 0.001
assert abs(1 / np.sqrt(2 * 100 * 13 / 12) - 0.068) < 0.001
tD20 = 1 / np.sqrt(2 * np.sum(gs_fig[20] ** 2))
tD100 = 1 / np.sqrt(2 * np.sum(gs_fig[100] ** 2))
assert abs(np.mean(gs_fig[20] ** 2) - 0.89) < 0.005
assert abs(tD20 - 0.167) < 0.001 and abs(tD100 - 0.072) < 0.001
# 図の組では t=0.16 で |r|=0.39、ガウス近似も 0.40 程度（期待値の 0.15 を使うと 0.33 になる）
r016 = np.prod(np.cos(2 * gs_fig[20] * 0.16))
assert abs(r016 - 0.393) < 0.001 and abs(np.exp(-(0.16 / tD20) ** 2) - 0.40) < 0.01
assert abs(np.exp(-(0.16 / 0.152) ** 2) - 0.33) < 0.01
# 図 13.4 の右端：r(0.40)/2 = 0.0006（表示は 0.001）
r040 = np.prod(np.cos(2 * gs_fig[20] * 0.40))
assert abs(r040 - 0.0012) < 0.0001 and abs(r040 / 2 - 0.0006) < 0.00005
print(f"17. tau_D：期待値で 0.152 / 0.068、図の組で {tD20:.3f} / {tD100:.3f} hbar/g。r(0.40)/2 = {r040/2:.4f}")

# ---------------------------------------------------------------
# 18. |r| の 2 乗平均の平方根 2^{-N/2} と、中央値・点線を超える時間の割合（図 13.2 の N=20 の組）
# ---------------------------------------------------------------
# ln|cos x| の一周期の平均は -ln 2
xs = (np.arange(2_000_000) + 0.5) / 2_000_000 * np.pi
assert abs(np.mean(np.log(np.abs(np.cos(xs)))) + np.log(2)) < 1e-4
tt = np.random.default_rng(1).uniform(0, 1e6, 1_000_000)
lr = np.zeros_like(tt)
for gk in gs_fig[20]:
    lr += np.log(np.abs(np.cos(2 * gk * tt)))
absr = np.exp(lr)
rms = np.sqrt(np.mean(absr ** 2))
med = np.median(absr)
frac = np.mean(absr >= 2 ** -10)
assert abs(rms / 2 ** -10 - 1) < 0.15          # 2 乗平均の平方根は 2^{-10}
assert 1.2e-6 < med < 1.6e-6                     # 中央値は約 1.4e-6（2^{-20} ≈ 9.5e-7 に近い）
assert 0.018 < frac < 0.03                       # 点線以上の時間は約 2%
# 図 (b) の範囲 1 < t < 12 では、N=20 の |r| は点線に届かない
t12 = np.linspace(1, 12, 200001)
assert np.max(np.abs(np.prod(np.cos(2 * np.outer(t12, gs_fig[20])), axis=1))) < 2 ** -10
# N=100 では中央値は 1e-30 程度（log10 で -30 前後）
tt2 = np.random.default_rng(2).uniform(0, 1e5, 200000)
g100 = gs_fig[100]
lr100 = np.zeros_like(tt2)
for gk in g100:
    lr100 += np.log(np.abs(np.cos(2 * gk * tt2)))
assert abs(np.median(lr100) / np.log(10) + 30) < 0.6
print(f"18. N=20：rms {rms:.2e}（2^-10={2**-10:.2e}）、中央値 {med:.1e}、|r|>=2^-10 の時間 {frac*100:.1f}%。"
      f"N=100 の中央値 10^{np.median(lr100)/np.log(10):.1f}")

# ---------------------------------------------------------------
# 19. マルコフの不等式の数値：2^{-100}/0.5^2 = 3.2e-30
# ---------------------------------------------------------------
fb = 2.0 ** -100 / 0.25
assert abs(fb - 3.2e-30) < 0.05e-30
print(f"19. N=100, c=0.5：f <= {fb:.2e}")

# ---------------------------------------------------------------
# 20. 散乱定数 Λ（Joos 2000 の表、cm^-2 s^-1）→ SI と、tau = 1/(Λ Δx^2)
# ---------------------------------------------------------------
Lam_cgs = {  # (塵 a=1e-3 cm, 大きな分子 a=1e-6 cm)
    "CMB": (1e6, 1e-12), "photons300K": (1e19, 1e6), "sunlight": (1e21, 1e13),
    "air": (1e36, 1e30), "vacuum": (1e23, 1e17)}
dx = (1e-5, 1e-8)  # m
tau_book = {"CMB": (1e0, 1e24), "photons300K": (1e-13, 1e6), "sunlight": (1e-15, 1e-1),
            "air": (1e-30, 1e-18), "vacuum": (1e-17, 1e-5)}
tau_S2019 = {"CMB": (1e0, 1e24), "photons300K": (1e-18, 1e6), "vacuum": (1e-14, 1e-2), "air": (1e-31, 1e-19)}
for env, (Ld, Lm) in Lam_cgs.items():
    LdSI, LmSI = Ld * 1e4, Lm * 1e4  # 1 cm^-2 = 1e4 m^-2
    td, tm = 1 / (LdSI * dx[0] ** 2), 1 / (LmSI * dx[1] ** 2)
    # 同じ計算を cm のまま行っても同じ
    assert close(td, 1 / (Ld * 1e-3 ** 2), 1e-9 * td) and close(tm, 1 / (Lm * 1e-6 ** 2), 1e-9 * tm)
    assert close(np.log10(td), np.log10(tau_book[env][0])) and close(np.log10(tm), np.log10(tau_book[env][1]))
# 一致する欄：宇宙背景放射の 2 つ、室温の光子の大きな分子
for env, k in [("CMB", 0), ("CMB", 1), ("photons300K", 1)]:
    assert tau_book[env][k] == tau_S2019[env][k]
# 違いの桁：1〜5 桁
diffs = [abs(np.log10(tau_book[e][k]) - np.log10(tau_S2019[e][k])) for e in tau_S2019 for k in (0, 1)]
assert max(diffs) == 5 and min(d for d in diffs if d > 0) == 1
# 宇宙背景放射の行は a^6、気体の 2 行は a^2 に比例（a の比 1000）
assert close(np.log10(Lam_cgs["CMB"][0] / Lam_cgs["CMB"][1]), 6 * 3)
for env in ["air", "vacuum"]:
    assert close(np.log10(Lam_cgs[env][0] / Lam_cgs[env][1]), 2 * 3)
print("20. Λ を SI に換算し tau=1/(ΛΔx^2) を再現。CMB は a^6、気体は a^2。Schlosshauer 2019 とは 0〜5 桁の違い")

# ---------------------------------------------------------------
# 21. 光が 1e-18 s に進む距離は 3e-10 m（原子 1 個の大きさ 1e-10 m より大きく、原子数個分）
# ---------------------------------------------------------------
d_light = 3e8 * 1e-18
assert close(d_light, 3e-10, 1e-20) and d_light > 1e-10
print(f"21. 光が 1e-18 s に進む距離 {d_light:.0e} m")

# ---------------------------------------------------------------
# 22. 真空（1e3 個/cm^3 = 1e9 個/m^3）での衝突の回数：直径 10 nm の分子で約 7 時間に 1 回
# ---------------------------------------------------------------
kB, T, mN2 = 1.380649e-23, 300.0, 28 * 1.6605e-27
vbar = np.sqrt(8 * kB * T / (np.pi * mN2))
n_vac = 1e9
rate_mol = n_vac * vbar * np.pi * (5e-9) ** 2   # (n vbar/4) * 4 pi R^2
rate_dust = n_vac * vbar * np.pi * (5e-6) ** 2
hour = 3600.0
assert 6 < (1 / rate_mol) / hour < 8
assert 0.02 < 1 / rate_dust < 0.04
print(f"22. 真空 1e9 m^-3：分子の衝突間隔 {1/rate_mol/hour:.1f} 時間、塵 {1/rate_dust:.3f} s")

# ---------------------------------------------------------------
# 23. 高温の極限：k_B T（300 K）と hbar omega（1 MHz）
# ---------------------------------------------------------------
hbar = 1.054571817e-34
kT = kB * 300
hw = hbar * 2 * np.pi * 1e6
assert abs(kT - 4.1e-21) < 0.1e-21 and abs(hw - 6.6e-28) < 0.1e-28 and kT / hw > 1e6
print(f"23. k_B T = {kT:.1e} J、hbar omega(1 MHz) = {hw:.1e} J")

# ---------------------------------------------------------------
# 24. 空洞 QED：原子の回転の後、g の結果を条件とした場は |+chi> + |-chi> に比例
# ---------------------------------------------------------------
# 場を 2 次元の模型（|+chi>, |-chi> を一般の重なり s の 2 つのベクトル）で表す
s_ov = 0.2
fp = np.array([1.0, 0.0]); fm = np.array([s_ov, np.sqrt(1 - s_ov ** 2)])
e, gv = np.array([1.0, 0.0]), np.array([0.0, 1.0])
psi = (np.kron(e, fp) + np.kron(gv, fm)) / np.sqrt(2)
R = np.array([[1, -1], [1, 1]]) / np.sqrt(2)   # 列が像：|e> -> (|e>+|g>)/√2, |g> -> (-|e>+|g>)/√2
assert close(R @ e, (e + gv) / np.sqrt(2)) and close(R @ gv, (-e + gv) / np.sqrt(2))
psi2 = np.kron(R, np.eye(2)) @ psi
target = 0.5 * (np.kron(e, fp - fm) + np.kron(gv, fp + fm))
assert close(psi2, target)
cond_g = psi2.reshape(2, 2)[1]
assert close(cond_g / np.linalg.norm(cond_g), (fp + fm) / np.linalg.norm(fp + fm))
print("24. 空洞 QED：回転の後、g を条件とした場は |+chi>+|-chi>、e なら |+chi>-|-chi> に比例")

# ---------------------------------------------------------------
# 25. 衝突が一度も起きない確率 (1 - n/K)^K -> e^{-n}
# ---------------------------------------------------------------
nbar = 1.7
assert abs((1 - nbar / 1e7) ** 1e7 - np.exp(-nbar)) < 1e-6
print("25. (1-n/K)^K -> e^{-n}")

# ---------------------------------------------------------------
# 26. レゲット–ガーグ：x 軸のまわりの歳差運動で、同じ結果の確率 cos^2(wt/2)、相関 cos(wt)
# ---------------------------------------------------------------
for wt in [0.3, np.pi / 3, 2 * np.pi / 3, 2.5]:
    U = np.cos(wt / 2) * I2 - 1j * np.sin(wt / 2) * sx
    p_same = abs((U @ ket0)[0]) ** 2
    assert close(p_same, np.cos(wt / 2) ** 2)
    assert close(np.cos(wt / 2) ** 2 - np.sin(wt / 2) ** 2, np.cos(wt))
print("26. 歳差運動（x 軸）：同じ結果の確率 cos^2(ωτ/2)、相関 cos ωτ")
print("\nch13: all checks passed")
