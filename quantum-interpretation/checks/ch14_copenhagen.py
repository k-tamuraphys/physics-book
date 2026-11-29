"""第14章「コペンハーゲン解釈」の検算。

1. SG 測定の連鎖（スピン → 原子の位置 → 検出器 → 記録 → 観測者）で、
   切断を 3 か所（＋さらに 2 か所）に置いたときの確率と条件付き状態。
2. SG の再合流実験（第2章の実験 4）で、切断を誤った位置に置いたときの誤った予言。
   再合流が不完全な場合（重なり gamma）の一般式 (1+Re gamma)/2。
3. 相補性：識別可能性 D と明瞭度 V。純粋状態の記録では D^2+V^2=1、
   記録装置が混合状態の例では D^2+V^2<1。
4. 状態の収縮を「記述の更新」と読む例：一重項状態でのアリスの結果による条件付け、
   ボブの縮約状態が変わらないこと。手袋の例との比較。
5. ウィグナーの友人の 1 と 1/2（第12章の再確認、T3 の表で使う）。
6. 不完全な再合流の例（gamma=0.6i）。
7. 情報理論的なコペンハーゲン解釈の節（sec:14-info）の数値：確率の一覧、
   アリスとボブの状態割り当て、Pi の測定の 1・0.7・0.58。

実行：python3 checks/ch14_copenhagen.py
"""
import math

import numpy as np

TOL = 1e-12
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / math.sqrt(2)
km = (k0 - k1) / math.sqrt(2)


def kron(*xs):
    out = np.array([1], dtype=complex)
    for x in xs:
        out = np.kron(out, x)
    return out


def proj(v):
    return np.outer(v, v.conj())


# 標準の数値例（第11章と同じ）
alpha = math.sqrt(0.7)
beta = 1j * math.sqrt(0.3)
psi_spin = alpha * k0 + beta * k1

# ---------------------------------------------------------------
# 1. SG の連鎖と 3 つの切断の位置
# ---------------------------------------------------------------
# 原子の z 方向の位置を格子で離散化する。
N = 4000
L = 30.0  # 単位は sigma
z = np.linspace(-L, L, N)
dz = z[1] - z[0]
sigma = 1.0
d = 10.0  # 二つの波束の中心の距離（10 sigma）


def gauss(center):
    g = (2 * math.pi * sigma**2) ** (-0.25) * np.exp(-((z - center) ** 2) / (4 * sigma**2))
    return g * math.sqrt(dz)  # 離散化した規格化


psi_up = gauss(+d / 2)
psi_dn = gauss(-d / 2)
assert abs(np.vdot(psi_up, psi_up) - 1) < 1e-9
overlap = np.vdot(psi_up, psi_dn).real
assert abs(overlap - math.exp(-d**2 / (8 * sigma**2))) < 1e-9  # 式 eq:11-pointer-overlap
print(f"波束の重なり (d=10σ): {overlap:.3e}")

# 切断 (1)：スピンの直後。SG 装置全体を箱とみなし、スピンに要請2 を適用。
P1_up = abs(np.vdot(k0, psi_spin)) ** 2
assert abs(P1_up - 0.7) < TOL

# 切断 (2)：原子の位置の後。状態 alpha|0>psi_up + beta|1>psi_dn、位置 z>0 を「上」と読む。
state2 = np.kron(alpha * k0, psi_up) + np.kron(beta * k1, psi_dn)
Pi_upper = np.diag((z > 0).astype(float))
Op_upper = np.kron(np.eye(2), Pi_upper)
P2_up = np.vdot(state2, Op_upper @ state2).real
# 交差項は <0|1>=0 のため厳密に 0。値は |alpha|^2 (1-eps) + |beta|^2 eps
eps = 0.5 * math.erfc(5 / math.sqrt(2))  # 中心から 5 sigma 以上ずれる確率（片側）
print(f"ガウス波束の裾が反対側に入る確率 eps = {eps:.3e}")
assert abs(P2_up - (0.7 * (1 - eps) + 0.3 * eps)) < 1e-8
assert abs(P2_up - 0.7) < 2e-7

# 理想化：台が重ならない波束（z>0 と z<0 に完全に分かれる）なら厳密に 0.7。
psi_up_ideal = psi_up * (z > 0)
psi_up_ideal /= np.linalg.norm(psi_up_ideal)
psi_dn_ideal = psi_dn * (z < 0)
psi_dn_ideal /= np.linalg.norm(psi_dn_ideal)
state2i = np.kron(alpha * k0, psi_up_ideal) + np.kron(beta * k1, psi_dn_ideal)
P2i = np.vdot(state2i, Op_upper @ state2i).real
assert abs(P2i - 0.7) < 1e-12

# 切断 (3)：検出器の後。検出器 D（量子ビット：|D_r>=|D_d>=|0>, |D_u>=|1> と簡略化。
# 実際には D_r, D_u, D_d の 3 状態だが、ここでは 3 次元で書く）
Dr = np.array([1, 0, 0], dtype=complex)
Du = np.array([0, 1, 0], dtype=complex)
Dd = np.array([0, 0, 1], dtype=complex)
# U_D: z>0 の成分は D_r -> D_u、z<0 の成分は D_r -> D_d（D_r の部分空間でだけ定義すれば十分）
def apply_detector(state_spin_pos):
    # state_spin_pos: (2*N,) ベクトル。出力 (2*N*3,)
    s = state_spin_pos.reshape(2, N)
    out = np.zeros((2, N, 3), dtype=complex)
    upper = z > 0
    out[:, upper, :] = s[:, upper, None] * Du[None, None, :]
    out[:, ~upper, :] = s[:, ~upper, None] * Dd[None, None, :]
    return out.reshape(-1)

state3 = apply_detector(state2)
assert abs(np.linalg.norm(state3) - 1) < 1e-9
P3_up = np.linalg.norm(state3.reshape(2, N, 3)[:, :, 1]) ** 2
assert abs(P3_up - P2_up) < 1e-12  # 切断 (2) と (3) は厳密に一致
# 結果「上」を条件としたスピンの状態
s3 = state3.reshape(2, N, 3)[:, :, 1]
rho_spin_given_up = s3 @ s3.conj().T / P3_up
assert abs(rho_spin_given_up[0, 0].real - 0.7 * (1 - eps) / P2_up) < 1e-8
print(f"切断(1) Pr(上)={P1_up:.6f}  切断(2)={P2_up:.9f}  切断(3)={P3_up:.9f}")
print(f"  (2)(3) の差 {abs(P3_up-P2_up):.1e}、(1) との差 {abs(P2_up-P1_up):.2e}")

# 切断 (4)(5)：記録・観測者まで量子ビットの CNOT で延ばす（第11章の例 ex:11-chain-numeric）
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
# S(スピンの「上下」をまとめた指針) M R O の 4 量子ビット
st = kron(psi_spin, k0, k0, k0)
I2 = np.eye(2)
for k in range(3):
    ops = [I2] * k + [CNOT] + [I2] * (2 - k)
    U = ops[0]
    for o in ops[1:]:
        U = np.kron(U, o)
    st = U @ st
    for j in range(k + 2):
        Pj = [I2] * 4
        Pj[j] = proj(k0)
        Op = Pj[0]
        for o in Pj[1:]:
            Op = np.kron(Op, o)
        assert abs(np.vdot(st, Op @ st).real - 0.7) < TOL

# ---------------------------------------------------------------
# 2. 再合流実験（実験 4）と誤った切断
# ---------------------------------------------------------------
# SGz の + 出口：スピン |0> = (|+> + |->)/sqrt2。SGx で位置とエンタングル。
# 位置は 2 状態（上の経路 L、下の経路 R）＋合流後の 1 状態で表す。
pL = np.array([1, 0, 0], dtype=complex)
pR = np.array([0, 1, 0], dtype=complex)
p0 = np.array([0, 0, 1], dtype=complex)
p_in = p0
# SGx の分離：|+>p0 -> |+>pL, |->p0 -> |->pR
after_split = (np.kron(kp, pL) + np.kron(km, pR)) / math.sqrt(2)
assert abs(np.vdot(after_split, after_split) - 1) < TOL
# 正しい記述：曲げ戻して合流（pL, pR -> p0）
def recombine(v):
    s = v.reshape(2, 3)
    out = np.zeros((2, 3), dtype=complex)
    out[:, 2] = s[:, 0] + s[:, 1] + s[:, 2]
    return out.reshape(-1)

final = recombine(after_split)
P_correct = np.linalg.norm(final.reshape(2, 3)[0, :]) ** 2  # 最後の SGz で +1（スピン |0>）
assert abs(P_correct - 1) < TOL
assert np.allclose(final, np.kron(k0, p0))
# 誤った切断：SGx の後の原子の位置に要請2・3 を適用（経路を「読む」）
P_wrong = 0.0
for pos, sp in ((pL, kp), (pR, km)):
    prob = np.linalg.norm(np.kron(np.eye(2), proj(pos)) @ after_split) ** 2
    assert abs(prob - 0.5) < TOL
    collapsed = np.kron(sp, pos)
    fin = recombine(collapsed)
    P_wrong += prob * np.linalg.norm(fin.reshape(2, 3)[0, :]) ** 2
assert abs(P_wrong - 0.5) < TOL
print(f"実験 4：正しい予言 Pr(+1)={P_correct:.3f}、誤った切断の予言={P_wrong:.3f}")

# 不完全な再合流：合流後の位置の状態 phi_L, phi_R の重なり gamma
for g in (1.0, 0.8, 0.5, 0.2, 0.0, 0.6 * np.exp(1j * 0.7)):
    phiL = np.array([1, 0], dtype=complex)
    gg = complex(g)
    phiR = np.array([gg, math.sqrt(max(0.0, 1 - abs(gg) ** 2))], dtype=complex)
    st = (np.kron(kp, phiL) + np.kron(km, phiR)) / math.sqrt(2)
    P = np.linalg.norm(st.reshape(2, 2)[0, :]) ** 2
    gamma = np.vdot(phiL, phiR)
    assert abs(P - (1 + gamma.real) / 2) < 1e-12
    # 誤った切断（分離の直後に位置を読む）では gamma によらず 1/2
# γ=i のとき：SGz の確率は 1/2（誤った切断と一致）だが、スピンの縮約状態は I/2 ではない
for g in (1j, 0.5j, 0.3 + 0.4j):
    phiL = np.array([1, 0], dtype=complex)
    phiR = np.array([g, math.sqrt(1 - abs(g) ** 2)], dtype=complex)
    st = (np.kron(kp, phiL) + np.kron(km, phiR)) / math.sqrt(2)
    M = st.reshape(2, 2)
    rho_s = M @ M.conj().T  # スピンの縮約密度行列（標準基底）
    B = np.column_stack([kp, km])
    rho_pm = B.conj().T @ rho_s @ B  # {|+>,|->} 基底
    gam = np.vdot(phiL, phiR)
    assert abs(rho_pm[0, 1] - np.conj(gam) / 2) < 1e-12 or abs(rho_pm[0, 1] - gam / 2) < 1e-12
    if abs(gam.real) < 1e-12:
        assert abs(rho_s[0, 0].real - 0.5) < 1e-12  # SGz の確率は 1/2
    assert not np.allclose(rho_s, np.eye(2) / 2)  # y 方向などの測定では区別できる
    # y 方向の +1 の確率
    ky = (k0 + 1j * k1) / math.sqrt(2)
    py = np.vdot(ky, rho_s @ ky).real
    if abs(g - 1j) < 1e-12:
        assert abs(py - 0.5) > 0.4  # 誤った切断なら 1/2
print("不完全な再合流：Pr(+1)=(1+Re γ)/2 を確認（γ=0 で誤った切断の値 1/2 と一致）")

# ---------------------------------------------------------------
# 3. 相補性：D と V
# ---------------------------------------------------------------
def helstrom_D_pure(a, b):
    return math.sqrt(max(0.0, 1 - abs(np.vdot(a, b)) ** 2))


def best_D_numeric(rho0, rho1):
    # 等確率で rho0, rho1 を推定。D = 2 P_max - 1 = (1/2)||rho0 - rho1||_1（トレース距離）
    ev = np.linalg.eigvalsh(rho0 - rho1)
    return 0.5 * np.sum(np.abs(ev))


for th_deg in (0, 30, 45, 60, 90):
    th = math.radians(th_deg)
    M0 = k0
    M1 = math.cos(th) * k0 + math.sin(th) * k1
    V = abs(np.vdot(M0, M1))
    D = helstrom_D_pure(M0, M1)
    Dn = best_D_numeric(proj(M0), proj(M1))
    assert abs(D - Dn) < 1e-12
    assert abs(D**2 + V**2 - 1) < 1e-12
    # 干渉縞の明瞭度を直接計算（第11章の MZ）
    phis = np.linspace(0, 2 * math.pi, 721)
    pd0 = []
    for ph in phis:
        Phi = (np.kron(k0, M0) + np.exp(1j * ph) * np.kron(k1, M1)) / math.sqrt(2)
        Pp = np.kron(proj(kp), np.eye(2))
        pd0.append(np.vdot(Phi, Pp @ Phi).real)
    pd0 = np.array(pd0)
    Vdirect = (pd0.max() - pd0.min()) / (pd0.max() + pd0.min())
    assert abs(Vdirect - V) < 1e-4
    # 成功確率
    Psucc = (1 + D) / 2
    print(f"  記録の角度 {th_deg:2d}°: V={V:.3f}, D={D:.3f}, D^2+V^2={D*D+V*V:.3f}, 経路を当てる確率 {Psucc:.3f}")

# 60° の例：V=0.5, D=sqrt(3)/2=0.866, 成功確率 0.933
th = math.radians(60)
assert abs(math.cos(th) - 0.5) < 1e-12
assert abs(math.sin(th) - math.sqrt(3) / 2) < 1e-12
assert abs((1 + math.sqrt(3) / 2) / 2 - 0.9330127) < 1e-6

# 記録装置が混合状態の例：確率 q で「壊れている」（何も記録しない）
for q in (0.0, 0.25, 0.5, 0.75, 1.0):
    # 光子と記録装置の密度演算子：働く場合 |Phi_ok>, 壊れた場合 |Phi_broken>
    phis = np.linspace(0, 2 * math.pi, 361)
    pd0 = []
    for ph in phis:
        ok = (np.kron(k0, k0) + np.exp(1j * ph) * np.kron(k1, k1)) / math.sqrt(2)
        br = (np.kron(k0, k0) + np.exp(1j * ph) * np.kron(k1, k0)) / math.sqrt(2)
        rho = (1 - q) * proj(ok) + q * proj(br)
        pd0.append(np.trace(rho @ np.kron(proj(kp), np.eye(2))).real)
    pd0 = np.array(pd0)
    V = (pd0.max() - pd0.min()) / (pd0.max() + pd0.min())
    rho0 = proj(k0)  # 経路 A のときの記録装置
    rho1 = (1 - q) * proj(k1) + q * proj(k0)  # 経路 B のとき
    D = best_D_numeric(rho0, rho1)
    assert abs(V - q) < 1e-4
    assert abs(D - (1 - q)) < 1e-12
    assert D**2 + V**2 <= 1 + 1e-12
    print(f"  壊れる確率 q={q:.2f}: V={V:.3f}, D={D:.3f}, D^2+V^2={D*D+V*V:.4f}")
assert abs(0.5**2 + 0.5**2 - 0.5) < TOL

# ---------------------------------------------------------------
# 4. 状態の収縮を記述の更新と読む（一重項状態）
# ---------------------------------------------------------------
singlet = (np.kron(k0, k1) - np.kron(k1, k0)) / math.sqrt(2)
rho = proj(singlet)


def ptrace_A(rho4):
    r = rho4.reshape(2, 2, 2, 2)
    return np.einsum("ijik->jk", r)


rhoB = ptrace_A(rho)
assert np.allclose(rhoB, np.eye(2) / 2)
# アリスが z を測って +1（|0>）を得た場合のボブの条件付き状態
PA = np.kron(proj(k0), np.eye(2))
pa = np.vdot(singlet, PA @ singlet).real
assert abs(pa - 0.5) < TOL
post = PA @ singlet / math.sqrt(pa)
assert np.allclose(ptrace_A(proj(post)), proj(k1))
# 結果を知らないボブにとっての状態（結果について平均）は I/2 のまま
avg = np.zeros((2, 2), dtype=complex)
for kk in (k0, k1):
    P = np.kron(proj(kk), np.eye(2))
    p = np.vdot(singlet, P @ singlet).real
    avg += p * ptrace_A(proj(P @ singlet / math.sqrt(p)))
assert np.allclose(avg, np.eye(2) / 2)
# アリスが x を測った場合も平均は I/2
avg = np.zeros((2, 2), dtype=complex)
for kk in (kp, km):
    P = np.kron(proj(kk), np.eye(2))
    p = np.vdot(singlet, P @ singlet).real
    avg += p * ptrace_A(proj(P @ singlet / math.sqrt(p)))
assert np.allclose(avg, np.eye(2) / 2)
# 手袋：Pr(B=R | A=L) = (1/2)/(1/2) = 1
Pab = np.array([[0, 0.5], [0.5, 0]])
assert abs(Pab[0, 1] / Pab[0, :].sum() - 1) < TOL
print("一重項：アリスの結果で条件づけるとボブは純粋状態、平均すると I/2 のまま（信号不可能性）")

# ---------------------------------------------------------------
# 5. ウィグナーの友人（T3）
# ---------------------------------------------------------------
Psi = (np.kron(k0, k0) + np.kron(k1, k1)) / math.sqrt(2)
Pi = proj(Psi)
assert abs(np.vdot(Psi, Pi @ Psi).real - 1) < TOL
rho_mix = 0.5 * (proj(np.kron(k0, k0)) + proj(np.kron(k1, k1)))
assert abs(np.trace(rho_mix @ Pi).real - 0.5) < TOL
print("ウィグナーの友人：重ね合わせで 1、混合で 1/2")

# ---------------------------------------------------------------
# 6. 不完全な再合流で、SGz では区別できなくても y 方向では区別できる例（本文の gamma=0.6i）
#    合流後のスピンの縮約密度演算子は {|+>,|->} 基底で <+|rho|-> = gamma*/2、
#    y 方向で +1 の確率は (1 - Im gamma)/2。誤った記述ではどちらも 1/2。
# ---------------------------------------------------------------
kyp = (k0 + 1j * k1) / math.sqrt(2)
for gam in (0.6j, 0.3 + 0.4j, 0.5, 0.0):
    chiP = np.array([1, 0], dtype=complex)
    chiM = np.array([gam, math.sqrt(1 - abs(gam) ** 2)], dtype=complex)
    st = (np.kron(kp, chiP) + np.kron(km, chiM)) / math.sqrt(2)
    rho = np.outer(st, st.conj()).reshape(2, 2, 2, 2).trace(axis1=1, axis2=3)
    assert abs(np.vdot(chiP, chiM) - gam) < TOL
    assert abs(np.vdot(kp, rho @ km) - np.conj(gam) / 2) < TOL
    assert abs(np.vdot(k0, rho @ k0).real - (1 + gam.real) / 2) < TOL
    assert abs(np.vdot(kyp, rho @ kyp).real - (1 - gam.imag) / 2) < TOL
assert abs((1 - 0.6) / 2 - 0.2) < TOL
print("不完全な再合流：gamma=0.6i で SGz は 1/2（誤った記述と同じ）、y 方向は 0.2（誤った記述は 1/2）")

# ---------------------------------------------------------------
# 7. 情報理論的なコペンハーゲン解釈の節（sec:14-info）の数値
#    S: |psi> = alpha|0> + beta|1>。アリスの記憶は 3 準位（A_r, A_0, A_1、互いに直交）。
# ---------------------------------------------------------------
# 主張 1：確率の一覧。z で 0.7、x で 0.5、y で (sqrt0.7+sqrt0.3)^2/2 ≈ 0.958
assert abs(abs(np.vdot(k0, psi_spin)) ** 2 - 0.7) < TOL
assert abs(abs(np.vdot(kp, psi_spin)) ** 2 - 0.5) < TOL
py = abs(np.vdot(kyp, psi_spin)) ** 2
assert abs(py - (math.sqrt(0.7) + math.sqrt(0.3)) ** 2 / 2) < TOL
assert abs(py - 0.958) < 1e-3
# 違い 1：|0> に更新した後、y で +1 の確率は 0.5
assert abs(abs(np.vdot(kyp, k0)) ** 2 - 0.5) < TOL
# ボブの記述：U |psi>|A_r> = alpha|0>|A_0> + beta|1>|A_1>
Ar, A0, A1 = np.eye(3, dtype=complex)
# U を「|0>|A_r> <-> |0>|A_0>」「|1>|A_r> <-> |1>|A_1>」の入れ替えとして作る（ユニタリ）
U = np.eye(6, dtype=complex)
for a, b in ((np.kron(k0, Ar), np.kron(k0, A0)), (np.kron(k1, Ar), np.kron(k1, A1))):
    U = U - proj(a) - proj(b) + np.outer(a, b.conj()) + np.outer(b, a.conj())
assert np.allclose(U.conj().T @ U, np.eye(6))
PsiB = U @ np.kron(psi_spin, Ar)
assert np.allclose(PsiB, alpha * np.kron(k0, A0) + beta * np.kron(k1, A1))
# S の縮約密度演算子は 0.7|0><0| + 0.3|1><1|
rhoS = np.outer(PsiB, PsiB.conj()).reshape(2, 3, 2, 3).trace(axis1=1, axis2=3)
assert np.allclose(rhoS, np.diag([0.7, 0.3]))
# 場面 1：ボブが S の z を測ると +1 が 0.7。S=+1 かつ記憶=-1 の確率は 0
assert abs(np.vdot(k0, rhoS @ k0).real - 0.7) < TOL
assert np.linalg.norm(np.kron(proj(k0), proj(A1)) @ PsiB) ** 2 < TOL
assert np.linalg.norm(np.kron(proj(k1), proj(A0)) @ PsiB) ** 2 < TOL
# 場面 2：アリスに尋ねると「+1」が 0.7。更新後の状態は |0>|A_0>、S は |0>
PA0 = np.kron(np.eye(2), proj(A0))
pA0 = np.linalg.norm(PA0 @ PsiB) ** 2
assert abs(pA0 - 0.7) < TOL
post = PA0 @ PsiB / math.sqrt(pA0)
assert abs(abs(np.vdot(np.kron(k0, A0), post)) - 1) < TOL
# 場面 3：Pi = |Psi><Psi|。ボブの記述で 1、|0>|A_0> で 0.7、|1>|A_1> で 0.3、平均 0.58
PiB = proj(PsiB)
assert abs(np.vdot(PsiB, PiB @ PsiB).real - 1) < TOL
y0 = np.vdot(np.kron(k0, A0), PiB @ np.kron(k0, A0)).real
y1 = np.vdot(np.kron(k1, A1), PiB @ np.kron(k1, A1)).real
assert abs(y0 - 0.7) < TOL and abs(y1 - 0.3) < TOL
assert abs(0.7 * y0 + 0.3 * y1 - 0.58) < TOL
assert abs(abs(alpha) ** 4 + abs(beta) ** 4 - 0.58) < TOL
# 逆操作の後、アリスの記憶は A_r に戻る
back = U.conj().T @ PsiB
assert np.allclose(back, np.kron(psi_spin, Ar))
print("sec:14-info：確率の一覧 0.7/0.5/0.958、ボブの記述で食い違い 0、Pi の「はい」は 1・0.7・0.3・平均 0.58")

print("ch14: all checks passed")
