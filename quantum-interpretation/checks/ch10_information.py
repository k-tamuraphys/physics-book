"""第10章「情報理論から見た量子力学」の検算。

実行: python3 checks/ch10_information.py

 1. シャノンエントロピー（偏ったコイン、4 記号の符号、同時・条件付きエントロピー、手袋）
 2. 直交しない 2 状態の識別（射影測定での最適値 = ヘルストロム限界、|0>,|+> で 0.854）
 3. 複製不可能定理（線形性の反例、内積による証明、CNOT による直交状態の複製）
 4. BB84（傍受・再送攻撃の誤り率 25%：厳密計算とモンテカルロ）
 5. 超高密度符号とテレポーテーション（恒等式をランダムな状態で、ボブの無条件状態 I/2）
 6. フォン・ノイマンエントロピー（純粋・完全混合・装置 (c)・|0>/|+> の混合・ベル状態・
    条件付きエントロピー -1・相互情報量 2・ρ_cl・部分的なエンタングルメント）
 7. 一般確率論：正方形の状態空間（中心の 2 通りの分解、同時測定の不可能性）、PR 箱
 8. 改稿で加えた数値：裏の間隔による符号化の見積もり、0.854 が二度現れる理由、
    最適な測定の方向（二等分線では 0.5）、複製できたら信号が送れること、
    測定して作り直す方法の平均忠実度 2/3、局所トモグラフィーの数え上げ（複素 15 = 3+3+9、
    実数 9 ≠ 2+2+4）と、実数の理論で局所測定では区別できない 2 状態
"""
import itertools
import numpy as np

rng = np.random.default_rng(10)
tol = 1e-12
log2 = np.log2


def H(ps):
    ps = np.asarray(ps, float)
    ps = ps[ps > 0]
    return float(-(ps * log2(ps)).sum())


def h2(p):
    return H([p, 1 - p])


# ---------------------------------------------------------------- 1. シャノン
assert abs(H([0.5, 0.5]) - 1) < tol
assert abs(h2(0.9) - 0.4690) < 1e-4
assert abs(h2(0.99) - 0.0808) < 1e-4
# 4 記号 1/2, 1/4, 1/8, 1/8：H = 1.75、符号 0,10,110,111 の平均長も 1.75
p4 = [1 / 2, 1 / 4, 1 / 8, 1 / 8]
code = ["0", "10", "110", "111"]
assert abs(H(p4) - 1.75) < tol
assert abs(sum(p * len(c) for p, c in zip(p4, code)) - 1.75) < tol
# 接頭語条件（どの符号語も他の符号語の先頭部分でない）→ 区切りなしで復号できる
for a, b in itertools.permutations(code, 2):
    assert not b.startswith(a)
# 2 値エントロピーの最大は p = 1/2
ps = np.linspace(0.001, 0.999, 999)
assert abs(ps[np.argmax([h2(p) for p in ps])] - 0.5) < 1e-3
# 手袋：同時分布 Pr(L,R)=Pr(R,L)=1/2
joint = np.array([[0, 0.5], [0.5, 0]])
HA, HB, HAB = H(joint.sum(1)), H(joint.sum(0)), H(joint.flatten())
assert (abs(HA - 1) < tol and abs(HB - 1) < tol and abs(HAB - 1) < tol)
assert abs((HAB - HB) - 0) < tol and abs((HA + HB - HAB) - 1) < tol
# 独立な 2 つのコイン：H(X,Y)=2、I=0
ind = np.full((2, 2), 0.25)
assert abs(H(ind.flatten()) - 2) < tol
# H(X,Y) >= H(X) をランダムな分布で
for _ in range(2000):
    J = rng.random((3, 4)); J /= J.sum()
    assert H(J.flatten()) >= H(J.sum(1)) - 1e-12
    # 条件付きエントロピー = Σ_y Pr(y) H(X|Y=y)
    Py = J.sum(0)
    cond = sum(Py[y] * H(J[:, y] / Py[y]) for y in range(4))
    assert abs(cond - (H(J.flatten()) - H(Py))) < 1e-10
print(f"[1] h(0.9) = {h2(0.9):.4f}, h(0.99) = {h2(0.99):.4f}, 4 記号: H = 平均符号長 = 1.75")

# ---------------------------------------------------------------- 2. 識別
k0 = np.array([1, 0], complex); k1 = np.array([0, 1], complex)
kp = (k0 + k1) / np.sqrt(2); km = (k0 - k1) / np.sqrt(2)
I2 = np.eye(2)
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)


def ket_n(th, ph):
    return np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])


def helstrom(ov):
    return 0.5 * (1 + np.sqrt(1 - ov ** 2))


for _ in range(200):
    a = ket_n(rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi))
    b = ket_n(rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi))
    D = 0.5 * (np.outer(a, a.conj()) - np.outer(b, b.conj()))
    lam = np.linalg.eigvalsh(2 * D)  # ρψ - ρφ の固有値
    ov = abs(np.vdot(a, b))
    assert np.allclose(sorted(lam), [-np.sqrt(1 - ov ** 2), np.sqrt(1 - ov ** 2)])
    # 最大固有値の固有ベクトルで測ると成功確率がヘルストロム値
    w, V = np.linalg.eigh(2 * D)
    e0 = V[:, 1]; e1 = V[:, 0]
    succ = 0.5 * abs(np.vdot(e0, a)) ** 2 + 0.5 * abs(np.vdot(e1, b)) ** 2
    assert abs(succ - helstrom(ov)) < 1e-10
P0p = helstrom(1 / np.sqrt(2))
assert abs(P0p - np.cos(np.pi / 8) ** 2) < tol and abs(P0p - 0.8536) < 1e-4
# 最適な方向は n = (z - x)/√2：極角 45°、方位角 180°
e0 = ket_n(np.pi / 4, np.pi); e1 = ket_n(np.pi - np.pi / 4, 0)  # e1 は反対方向
assert abs(abs(np.vdot(e0, e1))) < 1e-12
succ = 0.5 * abs(np.vdot(e0, k0)) ** 2 + 0.5 * abs(np.vdot(e1, kp)) ** 2
assert abs(succ - P0p) < 1e-12
# ブロッホ角 Θ で書くと sin(Θ/2) = sqrt(1 - |<ψ|φ>|^2)
for T in np.linspace(0, np.pi, 7):
    assert abs(helstrom(np.cos(T / 2)) - 0.5 * (1 + np.sin(T / 2))) < 1e-12
print(f"[2] ヘルストロム限界 |0>,|+>: {P0p:.4f}（z 測定だけなら 0.75）")

# ---------------------------------------------------------------- 3. 複製不可能
CNOT = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], complex)
for k in (k0, k1):
    assert np.allclose(CNOT @ np.kron(k, k0), np.kron(k, k))
out = CNOT @ np.kron(kp, k0)
phi_p = (np.kron(k0, k0) + np.kron(k1, k1)) / np.sqrt(2)
assert np.allclose(out, phi_p)
assert not np.allclose(out, np.kron(kp, kp))
# |<Φ+|++>|^2 = 1/2
assert abs(abs(np.vdot(np.kron(kp, kp), phi_p)) ** 2 - 0.5) < tol
# 内積による証明：<φ|ψ> = <φ|ψ>^2 は 0 か 1 のみ
for s in (0, 1 / np.sqrt(2), 0.3):
    assert (abs(s - s * s) < tol) == (s in (0, 1))
print("[3] CNOT は |0>,|1> を複製するが |+> を |Φ+> にする（|++> との重なり 1/2）")

# ---------------------------------------------------------------- 4. BB84
# 傍受・再送：基底が一致したビットのうちイブが誤った基底を選ぶ確率 1/2、そのときボブの結果は 1/2 で誤り
bases = {"z": (k0, k1), "x": (kp, km)}
err = 0
for ab in "zx":  # アリス = ボブの基底
    for bit in (0, 1):
        for eb in "zx":
            for ebit in (0, 1):
                pe = abs(np.vdot(bases[eb][ebit], bases[ab][bit])) ** 2
                pbob_wrong = abs(np.vdot(bases[ab][1 - bit], bases[eb][ebit])) ** 2
                err += 0.5 * 0.5 * 0.5 * pe * pbob_wrong
assert abs(err - 0.25) < tol
N = 200000
a_bit = rng.integers(0, 2, N); a_bas = rng.integers(0, 2, N); b_bas = rng.integers(0, 2, N); e_bas = rng.integers(0, 2, N)
# イブ：同じ基底なら正しいビット、違えばランダム。ボブ：イブの送った状態を測る
e_bit = np.where(e_bas == a_bas, a_bit, rng.integers(0, 2, N))
b_bit = np.where(b_bas == e_bas, e_bit, rng.integers(0, 2, N))
sift = a_bas == b_bas
mc = (b_bit[sift] != a_bit[sift]).mean()
assert abs(mc - 0.25) < 0.01
# 盗聴がなければ誤り 0、ふるい分けで残るビットは約半分
b_bit0 = np.where(b_bas == a_bas, a_bit, rng.integers(0, 2, N))
assert (b_bit0[sift] != a_bit[sift]).mean() == 0
assert abs(sift.mean() - 0.5) < 0.01
print(f"[4] BB84 傍受・再送の誤り率：厳密 {err}、モンテカルロ {mc:.4f}")

# ---------------------------------------------------------------- 5. 超高密度符号・テレポーテーション
bell = {
    "Phi+": (np.kron(k0, k0) + np.kron(k1, k1)) / np.sqrt(2),
    "Phi-": (np.kron(k0, k0) - np.kron(k1, k1)) / np.sqrt(2),
    "Psi+": (np.kron(k0, k1) + np.kron(k1, k0)) / np.sqrt(2),
    "Psi-": (np.kron(k0, k1) - np.kron(k1, k0)) / np.sqrt(2),
}
ops = {"I": I2, "X": sx, "Z": sz, "ZX": sz @ sx}
target = {"I": "Phi+", "X": "Psi+", "Z": "Phi-", "ZX": "Psi-"}
for o, t in target.items():
    assert np.allclose(np.kron(ops[o], I2) @ bell["Phi+"], bell[t])
assert np.allclose(sz @ sx, 1j * sy)  # ZX = iY
G = np.array([[np.vdot(a, b) for b in bell.values()] for a in bell.values()])
assert np.allclose(G, np.eye(4))
# テレポーテーション
corr = {"Phi+": I2, "Phi-": sz, "Psi+": sx, "Psi-": sz @ sx}
bob_before = {"Phi+": lambda a, b: np.array([a, b]), "Phi-": lambda a, b: np.array([a, -b]),
              "Psi+": lambda a, b: np.array([b, a]), "Psi-": lambda a, b: np.array([-b, a])}
for _ in range(500):
    v = rng.normal(size=2) + 1j * rng.normal(size=2); v /= np.linalg.norm(v)
    al, be = v
    lhs = np.kron(v, bell["Phi+"])  # 量子ビット 1 ⊗ (2,3)
    rhs = 0.5 * sum(np.kron(bell[k], bob_before[k](al, be)) for k in bell)
    assert np.allclose(lhs, rhs)
    rho_bob = np.zeros((2, 2), complex)
    for k in bell:
        proj = np.kron(np.outer(bell[k], bell[k].conj()), I2)
        post = proj @ lhs
        pk = np.vdot(post, post).real
        assert abs(pk - 0.25) < 1e-12
        # ボブの条件付き状態と補正
        M = post.reshape(4, 2)
        rb = M.T @ M.conj() / pk
        bvec = bob_before[k](al, be)
        assert np.allclose(rb, np.outer(bvec, bvec.conj()))
        fixed = corr[k] @ bvec
        assert abs(abs(np.vdot(fixed, v)) - 1) < 1e-12
        rho_bob += pk * rb
    assert np.allclose(rho_bob, I2 / 2)
    # 1/2(ρ + ZρZ) で非対角が消え、さらに 1/2(D + XDX) で I/2
    r = np.outer(v, v.conj())
    Dg = 0.5 * (r + sz @ r @ sz)
    assert np.allclose(Dg, np.diag(np.diag(r)))
    assert np.allclose(0.5 * (Dg + sx @ Dg @ sx), I2 / 2)
print("[5] 超高密度符号の 4 操作、テレポーテーションの恒等式・確率 1/4・補正・ボブの I/2 OK")

# ---------------------------------------------------------------- 6. フォン・ノイマン
def S(rho):
    w = np.linalg.eigvalsh(rho)
    return H(np.clip(w.real, 0, 1))


def ptrace_B(rho):
    return np.trace(rho.reshape(2, 2, 2, 2), axis1=1, axis2=3)


def ptrace_A(rho):
    return np.trace(rho.reshape(2, 2, 2, 2), axis1=0, axis2=2)


assert abs(S(np.outer(kp, kp.conj()))) < 1e-12
assert abs(S(I2 / 2) - 1) < tol
rho_c = np.array([[2 / 3, 1 / 3], [1 / 3, 1 / 3]])
wc = np.linalg.eigvalsh(rho_c)
assert np.allclose(sorted(wc), sorted([(1 - np.sqrt(5) / 3) / 2, (1 + np.sqrt(5) / 3) / 2]))
Sc = S(rho_c)
assert abs(Sc - 0.5500) < 1e-3 and abs(H([1 / 3, 2 / 3]) - 0.9183) < 1e-4
rho_0p = 0.5 * (np.outer(k0, k0) + np.outer(kp, kp.conj()))
w0p = np.linalg.eigvalsh(rho_0p)
assert np.allclose(sorted(w0p), [np.sin(np.pi / 8) ** 2, np.cos(np.pi / 8) ** 2])
S0p = S(rho_0p)
assert abs(S0p - 0.6009) < 1e-4
# ブロッホベクトル長 |r| の状態：S = h((1+|r|)/2)
for rr in (0, 0.3, 0.5, 0.9, 1):
    rho = 0.5 * (I2 + rr * sz)
    assert abs(S(rho) - h2((1 + rr) / 2)) < 1e-12
# ベル状態
for k, v in bell.items():
    r = np.outer(v, v.conj())
    SAB, SA, SB = S(r), S(ptrace_B(r)), S(ptrace_A(r))
    assert abs(SAB) < 1e-10 and abs(SA - 1) < 1e-10 and abs(SB - 1) < 1e-10
    assert abs((SAB - SB) + 1) < 1e-10 and abs((SA + SB - SAB) - 2) < 1e-10
# ρ_cl
rcl = 0.5 * (np.outer(np.kron(k0, k0), np.kron(k0, k0)) + np.outer(np.kron(k1, k1), np.kron(k1, k1)))
assert abs(S(rcl) - 1) < tol and abs(S(ptrace_A(rcl)) - 1) < tol
assert abs(S(rcl) - S(ptrace_A(rcl))) < tol  # S(A|B) = 0
# 部分的なエンタングルメント cos α|00> + sin α|11>
for al in (0, np.pi / 12, np.pi / 8, np.pi / 6, np.pi / 4):
    v = np.cos(al) * np.kron(k0, k0) + np.sin(al) * np.kron(k1, k1)
    r = np.outer(v, v)
    assert abs(S(ptrace_B(r)) - h2(np.cos(al) ** 2)) < 1e-10
assert abs(h2(np.cos(np.pi / 8) ** 2) - 0.6009) < 1e-4
# 分離可能な状態では S(A|B) >= 0 （ランダムに確認）
for _ in range(300):
    K = rng.integers(1, 5)
    p = rng.random(K); p /= p.sum()
    rho = np.zeros((4, 4), complex)
    for pk in p:
        a = rng.normal(size=2) + 1j * rng.normal(size=2); a /= np.linalg.norm(a)
        b = rng.normal(size=2) + 1j * rng.normal(size=2); b /= np.linalg.norm(b)
        rho += pk * np.kron(np.outer(a, a.conj()), np.outer(b, b.conj()))
    assert S(rho) - S(ptrace_A(rho)) >= -1e-9
# モノガミー：3 量子ビット純粋状態で AB が |Φ+> なら ρ_ABC = |Φ+><Φ+| ⊗ ρ_C
c = rng.normal(size=2) + 1j * rng.normal(size=2); c /= np.linalg.norm(c)
psi = np.kron(bell["Phi+"], c)
# ρ_AC を直接計算
R = np.outer(psi, psi.conj()).reshape(2, 2, 2, 2, 2, 2)  # (a b c, a' b' c')
rho_AC = np.einsum("abcdbf->acdf", R).reshape(4, 4)
rA = np.trace(rho_AC.reshape(2, 2, 2, 2), axis1=1, axis2=3)
rC = np.trace(rho_AC.reshape(2, 2, 2, 2), axis1=0, axis2=2)
assert np.allclose(rho_AC, np.kron(rA, rC))  # A と C は無相関
print(f"[6] S(ρ_c) = {Sc:.3f} < H(1/3,2/3) = 0.918, S(|0>/|+>) = {S0p:.4f}, ベル状態で S(A|B) = -1, I = 2")

# ---------------------------------------------------------------- 7. GPT
# 正方形：状態 (p1, p2) = (測定 1 で 0 の確率, 測定 2 で 0 の確率)
corners = {(1, 1): "00", (1, 0): "01", (0, 1): "10", (0, 0): "11"}
cA = 0.5 * np.array([1, 1]) + 0.5 * np.array([0, 0])
cB = 0.5 * np.array([1, 0]) + 0.5 * np.array([0, 1])
assert np.allclose(cA, cB) and np.allclose(cA, [0.5, 0.5])
# 仮に同時測定（結果 (a,b)、周辺が測定 1,2 を再現）があれば、純粋状態（頂点）では
# 結果は確定（周辺が 0/1 なので）。同時確率は混合について線形なので
# 分解 A では Pr(a=b) = 1、分解 B では Pr(a=b) = 0。同じ状態なのに異なる → 矛盾
pr_same_A = 0.5 * 1 + 0.5 * 1
pr_same_B = 0.5 * 0 + 0.5 * 0
assert pr_same_A != pr_same_B
# PR 箱：Pr(a,b|x,y) = 1/2 if a⊕b = xy
def PR(a, b, x, y):
    return 0.5 if (a ^ b) == (x * y) else 0.0


Ssum = 0
for x, y in itertools.product((0, 1), repeat=2):
    E = sum(PR(a, b, x, y) * (1 if a == b else -1) for a, b in itertools.product((0, 1), repeat=2))
    Ssum += E if (x, y) != (1, 1) else -E
assert Ssum == 4
for x, y, a in itertools.product((0, 1), (0, 1), (0, 1)):
    assert sum(PR(a, b, x, y) for b in (0, 1)) == 0.5  # アリスの周辺はボブの設定によらない
assert abs(2 * np.sqrt(2) - 2.828) < 1e-3
print("[7] 正方形の中心の 2 通りの分解と同時測定の矛盾、PR 箱 S = 4 と信号不可能性 OK")

# ---------------------------------------------------------------- 8. 改稿で加えた数値
# 偏ったコイン p(裏)=0.1：裏の間隔（幾何分布）のエントロピーは h(0.1)/0.1 ≈ 4.69 ビット。
# 裏は約 100 回なので 100 × 4.69 = 1000 × h(0.9) ≈ 469 ビット
gaps = np.arange(1, 2000)
pg = 0.1 * 0.9 ** (gaps - 1)
assert abs(H(pg) - h2(0.1) / 0.1) < 1e-9 and abs(H(pg) - 4.690) < 1e-3
assert abs(100 * H(pg) - 1000 * h2(0.9)) < 1e-6
# 0.854 が二度現れる理由：等確率混合の固有値 (1 ± |<0|+>|)/2 と
# ヘルストロム限界 (1 + sqrt(1 - |<0|+>|^2))/2 は、|<0|+>| = 1/√2 のときだけ一致
for ov in np.linspace(0, 1, 101):   # 1/√2 は格子点に含まれないので、どこでも一致しない
    assert abs(0.5 * (1 + ov) - helstrom(ov)) > 1e-6
assert abs(0.5 * (1 + 1 / np.sqrt(2)) - helstrom(1 / np.sqrt(2))) < 1e-12
# 最適な方向：z と x の二等分線では 0.5、差 (z - x) の方向で 0.854
def succ_m(m):
    m = np.asarray(m, float) / np.linalg.norm(m)
    return 0.5 * (1 + 0.5 * np.dot(np.array([0, 0, 1]) - np.array([1, 0, 0]), m))
assert abs(succ_m([1, 0, 1]) - 0.5) < 1e-12 and abs(succ_m([-1, 0, 1]) - P0p) < 1e-12
# 複製できたら信号が送れる：ボブの系を 2 個に複製して両方を z で測ると、
# アリスが z を選んだとき（ボブは |0> か |1>）結果は必ず一致、x を選んだとき（|+> か |->）は一致の確率 1/2
def same_prob(ensemble):
    tot = 0
    for v in ensemble:
        pz = abs(v) ** 2
        tot += 0.5 * (pz[0] ** 2 + pz[1] ** 2)
    return tot
assert abs(same_prob([k0, k1]) - 1) < tol and abs(same_prob([kp, km]) - 0.5) < tol
# 複製しなければ、ボブの 1 個の系の z の統計はどちらの選択でも 1/2（信号不可能性）
assert abs(0.5 * (abs(k0[0]) ** 2 + abs(k1[0]) ** 2) - 0.5 * (abs(kp[0]) ** 2 + abs(km[0]) ** 2)) < tol
# 超高密度符号：量子ビットが届く前のボブの縮約状態は、4 通りの操作のどれでも I/2
for U in (I2, sx, sz, sz @ sx):
    v = np.kron(U, I2) @ phi_p
    assert np.allclose(ptrace_A(np.outer(v, v.conj())), I2 / 2)
# 測定して作り直す方法（z で測り、結果どおりの状態を作る）の平均忠実度は 2/3
F = []
for _ in range(200000 // 100):
    th = np.arccos(rng.uniform(-1, 1)); ph = rng.uniform(0, 2 * np.pi)
    v = ket_n(th, ph); pz = abs(v) ** 2
    F.append(pz[0] ** 2 + pz[1] ** 2)
# 球面上の一様平均は厳密に ∫ (cos^4(θ/2) + sin^4(θ/2)) dΩ/4π = 2/3
from scipy import integrate as _int
Fexact = _int.quad(lambda t: (np.cos(t / 2) ** 4 + np.sin(t / 2) ** 4) * np.sin(t) / 2, 0, np.pi)[0]
assert abs(Fexact - 2 / 3) < 1e-10 and abs(np.mean(F) - 2 / 3) < 0.02
# 局所トモグラフィーの数え上げ
paulis = [I2, sx, sy, sz]
ops = [np.kron(a, b) for a in paulis for b in paulis]
M = np.array([o.flatten() for o in ops])
assert np.linalg.matrix_rank(M) == 16          # 15 個（恒等演算子を除く）で 2 量子ビットの密度演算子が決まる
assert 4 ** 2 - 1 == 3 + 3 + 9
# 実数の理論：1 個の系の実対称な物理量は I, σx, σz（σy は虚数成分を持つ）。状態のパラメータは 2 個
# 2 個の系の実対称 4×4 行列は 10 次元（規格化を除いて 9）。局所測定の積で得られるのは
# {I,σx,σz}⊗{I,σx,σz} の 9 次元（規格化を除いて 2+2+4 = 8）
def sym_dim(n):
    return n * (n + 1) // 2
assert sym_dim(2) - 1 == 2 and sym_dim(4) - 1 == 9 and 2 + 2 + 4 == 8
real_local = [np.kron(a, b) for a in (I2, sx, sz) for b in (I2, sx, sz)]
R = np.array([o.real.flatten() for o in real_local])
assert np.linalg.matrix_rank(R) == 9
yy = np.kron(sy, sy)
assert np.allclose(yy.imag, 0)                  # σy⊗σy は実対称行列
# σy⊗σy は局所の実の積と直交する（トレース内積 0）＝局所測定では見えない
assert all(abs(np.trace(yy @ o)) < 1e-12 for o in real_local)
rho_p = (np.eye(4) + yy.real) / 4; rho_m = (np.eye(4) - yy.real) / 4
for r in (rho_p, rho_m):
    assert np.all(np.linalg.eigvalsh(r) > -1e-12) and abs(np.trace(r) - 1) < tol
for o in real_local:                            # 局所的な実の測定の統計は完全に一致
    assert abs(np.trace(rho_p @ o) - np.trace(rho_m @ o)) < 1e-12
# 複素数の量子力学では σy を各自が測れば区別できる：<σy⊗σy> = +1 と -1
assert abs(np.trace(rho_p @ yy).real - 1) < 1e-12 and abs(np.trace(rho_m @ yy).real + 1) < 1e-12
# ρ+ = (|Φ->〈Φ-| + |Ψ+〉〈Ψ+|)/2、ρ- = (|Φ+〉〈Φ+| + |Ψ-〉〈Ψ-|)/2
pr = lambda v: np.outer(v, v.conj())
assert np.allclose(rho_p, 0.5 * (pr(bell["Phi-"]) + pr(bell["Psi+"])))
assert np.allclose(rho_m, 0.5 * (pr(bell["Phi+"]) + pr(bell["Psi-"])))
# 情報因果律の破れ：PR 箱（A⊕B = xy）と 1 ビットの通信で、ボブは a0, a1 のどちらでも知れる
for a0, a1, y in itertools.product((0, 1), repeat=3):
    x = a0 ^ a1
    for A in (0, 1):            # PR 箱：A は一様、B = A ⊕ xy
        B = A ^ (x * y)
        assert (a0 ^ A) ^ B == (a0, a1)[y]
print("[8] 間隔符号 4.69 ビット×100、最適方向、複製→信号、忠実度 2/3、局所トモグラフィー 15=3+3+9 / 実数 9≠8 OK")
print("ch10: all checks passed")
