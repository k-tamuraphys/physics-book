"""第16章「認識論的・関係論的な解釈と拡張されたウィグナーの友人」の検算。

実行: python3 checks/ch16_extended_friend.py

1. 賭けの整合性（ダッチブック）の数値例（sec:16-qbism）
2. 無矛盾歴史の量子ビットの例（sec:16-others）
3. フラウヒガー–レナーの議論：確率 0 の事象と確率 1/12 の事象（sec:16-fr）
4. 局所的友好性：不等式（決定論的な割り当ての数え上げと、(A)(L)(I) を満たす
   ランダムな模型）、友人の測定を元に戻す操作、量子力学による破れ S=-2√2、
   友人のところで収縮が起きる場合の予言、雑音のある場合（sec:16-lf）
"""
import itertools

import numpy as np

rng = np.random.default_rng(16)

k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def proj(v):
    return np.outer(v, np.conj(v))


def kron(*ops):
    out = np.array([[1.0 + 0j]])
    for o in ops:
        out = np.kron(out, o)
    return out


def kronv(*vs):
    out = np.array([1.0 + 0j])
    for v in vs:
        out = np.kron(out, v)
    return out


def spin(theta):
    """x–z 平面内で z 軸から角度 theta（ラジアン）の方向のスピン成分 n・σ。"""
    return np.cos(theta) * Z + np.sin(theta) * X


def up(theta):
    return np.cos(theta / 2) * k0 + np.sin(theta / 2) * k1


def down(theta):
    return -np.sin(theta / 2) * k0 + np.cos(theta / 2) * k1


# ---------------------------------------------------------------------------
# 1. ダッチブックの例
# ---------------------------------------------------------------------------
# 「E なら 1 円」の券に 0.7 円、「E でないなら 1 円」の券に 0.5 円の値を付ける人は、
# 両方を買わされると、E が起きても起きなくても 1 円しか受け取れず、0.2 円を必ず失う。
p_E, p_notE = 0.7, 0.5
for E_happens in (True, False):
    payoff = (1 if E_happens else 0) + (0 if E_happens else 1)
    assert np.isclose(payoff - (p_E + p_notE), -0.2)
# 値の和が 0.8 なら、逆に両方を売らされて 0.2 円を必ず失う
p_E2, p_notE2 = 0.3, 0.5
for E_happens in (True, False):
    payoff_seller = (p_E2 + p_notE2) - 1
    assert np.isclose(payoff_seller, -0.2)

# 負の値 q(E) = -0.1：券を売らされると、売るときに 0.1 円払い、E が起きればさらに 1 円払う
for E_happens in (True, False):
    assert (-0.1) - (1 if E_happens else 0) < 0
# q(E) = 1.2：買わされると、払い戻しはたかだか 1 円
for E_happens in (True, False):
    assert (1 if E_happens else 0) - 1.2 <= -0.2 + 1e-12
# 加法性：q(E1)=0.2, q(E2)=0.3, q(E1 or E2)=0.6。「E1 または E2」を買い、E1・E2 を売る
for outcome in ("E1", "E2", "neither"):
    pay_in = -0.6 + 0.2 + 0.3
    got = (1 if outcome in ("E1", "E2") else 0)
    paid = (1 if outcome == "E1" else 0) + (1 if outcome == "E2" else 0)
    assert np.isclose(pay_in + got - paid, -0.1)

# ---------------------------------------------------------------------------
# 2. 無矛盾歴史：量子ビット、時間発展なし、初期状態 |0>
# ---------------------------------------------------------------------------
rho0 = proj(k0)
Pz = [proj(k0), proj(k1)]
Px = [proj(kp), proj(km)]


def decoherence_functional(fam1, fam2, rho):
    """歴史 (j at t1, k at t2) の演算子 C = P_k P_j。D(α,β)=Tr(C_α ρ C_β†)。"""
    hist = [(j, k) for j in range(2) for k in range(2)]
    C = {h: fam2[h[1]] @ fam1[h[0]] for h in hist}
    D = np.zeros((4, 4), dtype=complex)
    for a, ha in enumerate(hist):
        for b, hb in enumerate(hist):
            D[a, b] = np.trace(C[ha] @ rho @ C[hb].conj().T)
    return hist, D


# 族 1：t1 で z、t2 で x → 無矛盾（非対角成分がすべて 0）
hist, D1 = decoherence_functional(Pz, Px, rho0)
assert np.allclose(D1 - np.diag(np.diag(D1)), 0)
w1 = np.real(np.diag(D1))
assert np.allclose(w1, [0.5, 0.5, 0, 0])  # (z=0,x=+),(z=0,x=-) が 1/2 ずつ
# 族 2：t1 で x、t2 で z → 無矛盾でない
hist, D2 = decoherence_functional(Px, Pz, rho0)
# (+,0) と (-,0) の間の非対角成分 1/4
i_p0 = hist.index((0, 0))
i_m0 = hist.index((1, 0))
assert np.isclose(D2[i_p0, i_m0], 0.25)
w2 = np.real(np.diag(D2))
assert np.allclose(w2, [0.25, 0.25, 0.25, 0.25])
# 「t2 で z=0」の確率は 1 のはずだが、t1 の x の値について足すと 1/4+1/4=1/2 にしかならない
assert np.isclose(w2[i_p0] + w2[i_m0], 0.5)
assert np.isclose(np.trace(Pz[0] @ rho0).real, 1.0)
# 差 1/2 は干渉項 2 Re D((+,0),(-,0)) = 1/2
assert np.isclose(w2[i_p0] + w2[i_m0] + 2 * D2[i_p0, i_m0].real, 1.0)

# ---------------------------------------------------------------------------
# 3. フラウヒガー–レナー
# ---------------------------------------------------------------------------
# 量子ビットの順序：R（コイン）, Fb（友人 F̄ の記憶）, S（スピン）, F（友人 F の記憶）
# R: |h>=|0>, |t>=|1>。S: |↑>=|0>, |↓>=|1>（NOTATION の規約）。記憶は CNOT で写す（準備完了状態 = |0>）。
h, t = k0, k1
s_up, s_dn = k0, k1
s_right = (s_dn + s_up) / np.sqrt(2)  # |→>
R0 = np.sqrt(1 / 3) * h + np.sqrt(2 / 3) * t

# 時刻 n:00 まで：F̄ がコインを測り（R の値を記憶 Fb に写す）、S を準備する
# 全体を一つの状態ベクトルで書く（W̄・W から見たユニタリな記述）
psi = (np.sqrt(1 / 3) * kronv(h, k0, s_dn, k0)
       + np.sqrt(2 / 3) * kronv(t, k1, s_right, k0))
# 時刻 n:10：F が S を z で測る（S → F の CNOT。|↑> なら記憶 0、|↓> なら記憶 1）
CNOT_SF = kron(I2, I2, proj(k0), I2) + kron(I2, I2, proj(k1), X)
psi = CNOT_SF @ psi
# 期待される形：(|h,F̄h>|↓,F↓> + |t,F̄t>|↑,F↑> + |t,F̄t>|↓,F↓>)/√3
labb_h = kronv(h, k0)
labb_t = kronv(t, k1)
lab_up = kronv(s_up, k0)
lab_dn = kronv(s_dn, k1)
psi_expected = (np.kron(labb_h, lab_dn) + np.kron(labb_t, lab_up) + np.kron(labb_t, lab_dn)) / np.sqrt(3)
assert np.allclose(psi, psi_expected)

# W̄ と W の測定基底（実験室の状態について）
okb = (labb_h - labb_t) / np.sqrt(2)
failb = (labb_h + labb_t) / np.sqrt(2)
ok = (lab_dn - lab_up) / np.sqrt(2)
fail = (lab_dn + lab_up) / np.sqrt(2)


def P_lab_b(v):  # 実験室 L̄（R,Fb）の 4 次元空間の中の射影を全体に拡張
    return np.kron(proj(v), np.eye(4))


def P_lab(v):  # 実験室 L（S,F）
    return np.kron(np.eye(4), proj(v))


def prob(P, state):
    return np.vdot(state, P @ state).real


# (i) 両方が ok：1/12
p_okok = prob(P_lab_b(okb) @ P_lab(ok), psi)
assert np.isclose(p_okok, 1 / 12)
# W̄ が ok を得る確率 1/6、その後 W が ok を得る条件付き確率 1/2
assert np.isclose(prob(P_lab_b(okb), psi), 1 / 6)
assert np.isclose(p_okok / prob(P_lab_b(okb), psi), 0.5)
# 内積の値 1/(2√3)
amp = np.vdot(np.kron(okb, ok), psi)
assert np.isclose(abs(amp), 1 / (2 * np.sqrt(3)))

# (ii) 推論 1（F̄）：r = t なら W は確実に fail。すなわち「r=t かつ W=ok」の確率は 0
P_t = np.kron(proj(labb_t), np.eye(4))
assert np.isclose(prob(P_t @ P_lab(ok), psi), 0)
# r = t のとき、実験室 L の状態はちょうど fail
psi_t = P_t @ psi
psi_t /= np.linalg.norm(psi_t)
assert np.isclose(prob(P_lab(fail), psi_t), 1)
# (iii) 推論 2（F）：z = ↑ なら r = t。すなわち「z=↑ かつ r=h」の確率は 0
P_h = np.kron(proj(labb_h), np.eye(4))
P_up = np.kron(np.eye(4), proj(lab_up))
assert np.isclose(prob(P_h @ P_up, psi), 0)
# (iv) 推論 3（W̄）：W̄ が ok なら z = ↑。W̄ の測定の後の状態で「z=↓」の確率は 0
psi_okb = P_lab_b(okb) @ psi
psi_okb /= np.linalg.norm(psi_okb)
P_dn = np.kron(np.eye(4), proj(lab_dn))
assert np.isclose(prob(P_dn, psi_okb), 0)
assert np.isclose(prob(P_up, psi_okb), 1)
# W̄ の測定の後の L の状態は lab_up（位相を除く）
red = psi_okb.reshape(4, 4)  # 行: L̄, 列: L
rhoL = red.T @ red.conj()
assert np.isclose(np.vdot(lab_up, rhoL @ lab_up).real, 1)
# 推論の連鎖が導く結論「W は確実に fail」と、(i) の 1/12 > 0 が両立しない
# ハーディ型の状態との対応：基底の名前を付け替えると (|00>+|01>+|10>)/√3
hardy = (kronv(k0, k0) + kronv(k0, k1) + kronv(k1, k0)) / np.sqrt(3)
# 対応：L̄ の t→0, h→1、L の ↓→0, ↑→1
M = np.zeros((16, 4), dtype=complex)
basis_b = {0: labb_t, 1: labb_h}
basis_l = {0: lab_dn, 1: lab_up}
for a in range(2):
    for b in range(2):
        M[:, 2 * a + b] = np.kron(basis_b[a], basis_l[b])
assert np.allclose(M @ hardy, psi)

# ---------------------------------------------------------------------------
# 4. 局所的友好性
# ---------------------------------------------------------------------------
# 4a. 決定論的な割り当て：c, d, a1, b1 ∈ {±1} の 16 通りで S は ±2
vals = set()
for c, d, a1, b1 in itertools.product([1, -1], repeat=4):
    vals.add(c * d + c * b1 + a1 * d - a1 * b1)
assert vals == {2, -2}

# 4b. (A)(L)(I) を満たすランダムな模型
#     同時分布 Q(a1,b1,c,d) を任意に取り、x=0 なら a=c、y=0 なら b=d とする
for _ in range(2000):
    Q = rng.random(16)
    Q /= Q.sum()
    Q = Q.reshape(2, 2, 2, 2)  # 添字 0→+1, 1→-1
    v = np.array([1, -1])
    Ecd = np.einsum("ijkl,k,l->", Q, v, v)
    Ecb = np.einsum("ijkl,j,k->", Q, v, v)
    Ead = np.einsum("ijkl,i,l->", Q, v, v)
    Eab = np.einsum("ijkl,i,j->", Q, v, v)
    S = Ecd + Ecb + Ead - Eab
    assert abs(S) <= 2 + 1e-12

# 4c. 量子力学の予言
# 量子ビットの順序：A（アリス側の粒子）, C（チャーリーの記憶）, B（ボブ側の粒子）, D（デビーの記憶）
a0, a1 = 0.0, np.pi / 2  # 第7章 eq:07-angles
b0, b1 = np.pi / 4, -np.pi / 4
singlet = (kronv(k0, k1) - kronv(k1, k0)) / np.sqrt(2)
# 記憶の準備完了状態 |C_r> = |C_+> = |0>, |C_-> = |1>
Cr = k0
# チャーリーは a0 = z 方向を測る：A を制御、C を標的とする CNOT
U_C = kron(proj(k0), I2, I2, I2) + kron(proj(k1), X, I2, I2)
# デビーは b0 方向を測る：|↑_b0> なら記憶はそのまま、|↓_b0> なら反転
U_D = kron(I2, I2, proj(up(b0)), I2) + kron(I2, I2, proj(down(b0)), X)
assert np.allclose(U_C.conj().T @ U_C, np.eye(16))
assert np.allclose(U_D.conj().T @ U_D, np.eye(16))
# 初期状態：一重項 ⊗ 記憶の準備完了。並べ替えて A,C,B,D の順にする
psi0 = np.einsum("ab,c,d->acbd", singlet.reshape(2, 2), Cr, Cr).reshape(16)
psi_f = U_D @ U_C @ psi0  # 二人の友人が測定した後（アリス・ボブから見たユニタリな記述）
# 測定の相互作用は別々の実験室に働くので可換
assert np.allclose(U_C @ U_D, U_D @ U_C)

# 友人の記憶を読む物理量（+1: 記憶 |0>, -1: 記憶 |1>）
memC = kron(I2, Z, I2, I2)
memD = kron(I2, I2, I2, Z)


def alice_ops(x):
    """設定 x のときアリスが行う（ユニタリ, 測る物理量）。"""
    if x == 0:
        return np.eye(16), memC  # チャーリーに尋ねる（記憶を読む）
    return U_C.conj().T, kron(spin(a1), I2, I2, I2)  # 元に戻して a1 を測る


def bob_ops(y):
    if y == 0:
        return np.eye(16), memD
    return U_D.conj().T, kron(I2, I2, spin(b1), I2)


E = {}
for x in (0, 1):
    for y in (0, 1):
        Ua, Oa = alice_ops(x)
        Ub, Ob = bob_ops(y)
        st = Ub @ Ua @ psi_f
        E[(x, y)] = np.vdot(st, Oa @ Ob @ st).real
assert np.isclose(E[(0, 0)], -1 / np.sqrt(2))
assert np.isclose(E[(0, 1)], -1 / np.sqrt(2))
assert np.isclose(E[(1, 0)], -1 / np.sqrt(2))
assert np.isclose(E[(1, 1)], +1 / np.sqrt(2))
S_q = E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)]
assert np.isclose(S_q, -2 * np.sqrt(2))
# 一重項に直接 a_x, b_y を測る場合と同じ（第7章 eq:07-S-quantum）
ang_a = {0: a0, 1: a1}
ang_b = {0: b0, 1: b1}
for (x, y), e in E.items():
    direct = np.vdot(singlet, np.kron(spin(ang_a[x]), spin(ang_b[y])) @ singlet).real
    assert np.isclose(e, direct)
    assert np.isclose(e, -np.cos(ang_a[x] - ang_b[y]))

# 元に戻す操作：U_C† を施すと、C の記憶は準備完了状態に戻る（友人の記録は消える）
st = U_C.conj().T @ psi_f
# 縮約密度行列 ρ_C を直接計算
st4 = st.reshape(2, 2, 2, 2)  # A,C,B,D
rhoC = np.einsum("acbd,aebd->ce", st4, st4.conj())
assert np.allclose(rhoC, proj(Cr))
# 一方、元に戻す前の C の縮約密度行列は I/2（どちらの記録も確率 1/2）
st4f = psi_f.reshape(2, 2, 2, 2)
rhoC_f = np.einsum("acbd,aebd->ce", st4f, st4f.conj())
assert np.allclose(rhoC_f, I2 / 2)
# U_C† U_C = I：二重に施すと元の状態
assert np.allclose(U_C.conj().T @ U_C @ psi0, psi0)

# 友人の記憶を読むことは、友人が測った物理量を粒子について直接測ることと同じ予言を与える
# 例：E(0,0) = <singlet| σz ⊗ (b0・σ) |singlet>
assert np.isclose(E[(0, 0)], np.vdot(singlet, np.kron(Z, spin(b0)) @ singlet).real)

# 4d. 友人のところで収縮が物理的に起きると仮定した場合（客観的収縮理論の T3 の答え）
#     友人の測定の後、全体は |c,d> の固有状態の混合
rho_coll = np.zeros((16, 16), dtype=complex)
for vc, cc in ((k0, 0), (k1, 1)):
    for vd, dd in ((up(b0), 0), (down(b0), 1)):
        P = kron(proj(vc), I2, proj(vd), I2)
        st = U_D @ U_C @ (P @ psi0)
        rho_coll += np.outer(st, st.conj())
assert np.isclose(np.trace(rho_coll).real, 1)
E_coll = {}
for x in (0, 1):
    for y in (0, 1):
        Ua, Oa = alice_ops(x)
        Ub, Ob = bob_ops(y)
        r = Ub @ Ua @ rho_coll @ Ua.conj().T @ Ub.conj().T
        E_coll[(x, y)] = np.trace(r @ Oa @ Ob).real
assert np.isclose(E_coll[(0, 0)], -1 / np.sqrt(2))
assert np.isclose(E_coll[(0, 1)], 0)
assert np.isclose(E_coll[(1, 0)], 0)
assert np.isclose(E_coll[(1, 1)], 0)
S_coll = E_coll[(0, 0)] + E_coll[(0, 1)] + E_coll[(1, 0)] - E_coll[(1, 1)]
assert np.isclose(S_coll, -1 / np.sqrt(2))
assert abs(S_coll) <= 2

# 4e. 雑音：一重項を可視度 μ のヴェルナー状態 μ|Ψ-><Ψ-| + (1-μ) I/4 に置き換えると S = -2√2 μ
for mu in (0.6, 0.707, 0.8, 0.9, 1.0):
    rhoW = mu * proj(singlet) + (1 - mu) * np.eye(4) / 4
    S_mu = 0
    for (x, y), sgn in (((0, 0), 1), ((0, 1), 1), ((1, 0), 1), ((1, 1), -1)):
        S_mu += sgn * np.trace(rhoW @ np.kron(spin(ang_a[x]), spin(ang_b[y]))).real
    assert np.isclose(S_mu, -2 * np.sqrt(2) * mu)
mu_th = 1 / np.sqrt(2)
assert np.isclose(mu_th, 0.7071, atol=1e-4)
# プロイエッティらの値 S = 2.416 ± 0.075：上限 2 から約 5.5 標準偏差
assert np.isclose((2.416 - 2) / 0.075, 5.55, atol=0.01)
# 2.416 に対応する可視度 2.416/(2√2) ≈ 0.854
assert np.isclose(2.416 / (2 * np.sqrt(2)), 0.854, atol=1e-3)


# ---------------------------------------------------------------------------
# 5. 改稿で追加した検算
# ---------------------------------------------------------------------------
# 5a. 無矛盾歴史：対角成分 D((j,k),(j,k)) は、t1 と t2 に実際に測定を行い、要請2・3 を
#     続けて使ったときに j, k が順に得られる確率と同じ（族 2：t1 で x、t2 で z）
rho0 = proj(k0)
for v1 in (kp, km):
    for v2 in (k0, k1):
        C_ = proj(v2) @ proj(v1)
        diag = np.trace(C_ @ rho0 @ C_.conj().T).real
        p1 = abs(np.vdot(v1, k0)) ** 2           # t1 で v1 が出る確率
        p2 = abs(np.vdot(v2, v1)) ** 2           # 収縮後の v1 から t2 で v2 が出る確率
        assert np.isclose(diag, p1 * p2)
# 「t1 で z=0 かつ x=+1」に対応する射影はない：P0 P+ は射影ではない（2 乗して自分に戻らない）
P0P = proj(k0) @ proj(kp)
assert not np.allclose(P0P @ P0P, P0P) or not np.allclose(P0P, P0P.conj().T)
assert not np.allclose(P0P, P0P.conj().T)

# 5b. フラウヒガー–レナー：推論 1 の確率 0 は、時刻 2 の W̄ の測定をはさんでも 0 のまま
#     （F̄ の記述：時刻 0 で t を見たので、その時点で状態を t の項に更新する）
for v in (okb, failb):
    st = P_lab_b(v) @ psi_t                      # W̄ が ok / fail を得る
    if np.linalg.norm(st) < 1e-12:
        continue
    st = st / np.linalg.norm(st)
    assert np.isclose(prob(P_lab(ok), st), 0)    # それでも W が ok を得る確率は 0
# W̄ の測定は L̄ にだけ作用するので、L の縮約密度演算子は fail のまま
for v in (okb, failb):
    st = P_lab_b(v) @ psi_t
    st = st / np.linalg.norm(st)
    r = st.reshape(4, 4)
    rhoL_ = r.T @ r.conj()
    assert np.isclose(np.vdot(fail, rhoL_ @ fail).real, 1)
# F̄ 自身の記述：S を |+> に準備し、F の測定をユニタリ発展として計算すると L は fail
lab_after = (kronv(s_up, k0) + kronv(s_dn, k1)) / np.sqrt(2)
assert np.allclose(lab_after, fail)
# 一方、F̄ の記録を時刻 0 で確定させない記述（W̄・W の記述）では、W̄=ok の回の半分で W=ok
assert np.isclose(p_okok, 1 / 12)

# 5c. 局所的友好性：友人のところで収縮する場合は (A)(L)(I) を満たす模型の具体例
#     Q(a,b,c,d) = Pr(c,d)·(1/2)·(1/2)、Pr(c,d) = (1 - c d cos45°)/4
vpm = [1, -1]
Pcd = {(c, d): (1 - c * d * np.cos(np.pi / 4)) / 4 for c in vpm for d in vpm}
assert np.isclose(sum(Pcd.values()), 1)
Qc = {(a, b, c, d): Pcd[(c, d)] / 4 for a in vpm for b in vpm for c in vpm for d in vpm}
E_Q = {(0, 0): sum(c * d * q for (a, b, c, d), q in Qc.items()),
       (0, 1): sum(c * b * q for (a, b, c, d), q in Qc.items()),
       (1, 0): sum(a * d * q for (a, b, c, d), q in Qc.items()),
       (1, 1): sum(a * b * q for (a, b, c, d), q in Qc.items())}
for k_ in E_Q:
    assert np.isclose(E_Q[k_], E_coll[k_])
assert np.isclose(E_Q[(0, 0)] + E_Q[(0, 1)] + E_Q[(1, 0)] - E_Q[(1, 1)], -1 / np.sqrt(2))
# 収縮後の粒子 A（σz の固有状態）を a1 = x で測ると ±1 が 1/2 ずつ。B も b1 ⟂ b0 なので 1/2 ずつ
assert np.isclose(abs(np.vdot(up(a1), k0)) ** 2, 0.5)
assert np.isclose(abs(np.vdot(up(b1), up(b0))) ** 2, 0.5)
assert np.isclose(abs(np.vdot(up(b1), down(b0))) ** 2, 0.5)
# Pr(c,d) は、第7章の一重項の確率（a0 と b0 のなす角 45°）
for (c, d), pr in Pcd.items():
    vc = k0 if c == 1 else k1
    vd = up(b0) if d == 1 else down(b0)
    assert np.isclose(abs(np.vdot(np.kron(vc, vd), singlet)) ** 2, pr)

# 5d. 元に戻す操作を項ごとに：U_C† (|0>|C+>|1> - |1>|C->|0>)/√2 = |Ψ-> ⊗ |C_r>
#     （A, C, B の順。デビーの実験室は省く）
Cp, Cm = k0, k1
U_C3 = kron(proj(k0), I2, I2) + kron(proj(k1), X, I2)
after = (kronv(k0, Cp, k1) - kronv(k1, Cm, k0)) / np.sqrt(2)
assert np.allclose(U_C3 @ kronv(k0, Cr, k1), kronv(k0, Cp, k1))
assert np.allclose(U_C3 @ kronv(k1, Cr, k0), kronv(k1, Cm, k0))
back = U_C3.conj().T @ after
expected = np.einsum("ab,c->acb", singlet.reshape(2, 2), Cr).reshape(8)
assert np.allclose(back, expected)

# 5e. 「元に戻してから A を a1 で測る」ことは、A と記憶 C の全体に対する一つの物理量
#     U_C (σ_a1 ⊗ I) U_C† を測ることと同じ。a1 = x のとき、それは σx ⊗ σx
CNOT_AC = kron(proj(k0), I2) + kron(proj(k1), X)
O_joint = CNOT_AC @ np.kron(spin(a1), I2) @ CNOT_AC.conj().T
assert np.allclose(O_joint, np.kron(X, X))
# 全体の状態 psi_f での期待値も一致する（E(1,0) で確かめる）
O_joint4 = kron(spin(a1), I2, I2, I2)
lhs = np.vdot(psi_f, (U_C @ O_joint4 @ U_C.conj().T) @ memD @ psi_f).real
assert np.isclose(lhs, E[(1, 0)])
# σx ⊗ σx は記憶 C だけを読んでも分からない量（記憶だけの物理量 I ⊗ σz と可換でない）
assert not np.allclose(np.kron(X, X) @ np.kron(I2, Z), np.kron(I2, Z) @ np.kron(X, X))

# 5f. 2025 年の Nature の意識調査：超決定論 16 人／1,101 人 ≈ 1.5%
assert np.isclose(16 / 1101 * 100, 1.45, atol=0.01)

print("ch16: all checks passed")
print("  FR: P(okb, ok) =", round(p_okok, 6), "(= 1/12)")
print("  LF: E =", {k: round(v, 4) for k, v in E.items()}, " S =", round(S_q, 4))
print("  LF with collapse at friends: S =", round(S_coll, 4))
