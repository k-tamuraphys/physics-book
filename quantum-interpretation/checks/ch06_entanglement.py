"""第6章「複合系とエンタングルメント」の検算。

実行: python3 checks/ch06_entanglement.py
基底の順序は |00>, |01>, |10>, |11>（A が左、B が右。クロネッカー積 np.kron(A, B)）。
"""
import numpy as np

rng = np.random.default_rng(6)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
kron = np.kron


def proj(v):
    return np.outer(v, v.conj())


def close(a, b, tol=1e-12):
    return np.allclose(a, b, atol=tol)


def up(theta, phi):
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])


def down(theta, phi):
    return np.array([np.sin(theta / 2), -np.exp(1j * phi) * np.cos(theta / 2)])


def nvec(theta, phi):
    return np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])


def sig(n):
    return n[0] * sx + n[1] * sy + n[2] * sz


def ptrace_B(rho):
    """Tr_B: 4x4 を 2x2 ブロックに分け、各ブロックのトレースをとる。"""
    R = rho.reshape(2, 2, 2, 2)  # (j, k, j', k')
    return np.einsum("jkmk->jm", R)


def ptrace_A(rho):
    """Tr_A: 対角ブロックの和。"""
    R = rho.reshape(2, 2, 2, 2)
    return np.einsum("jkjm->km", R)


# --- テンソル積の成分（sec:06-tensor） ---
a = np.array([2, 3j]) / np.sqrt(13)
b = np.array([1, -1]) / np.sqrt(2)
assert close(kron(a, b), np.array([2, -2, 3j, -3j]) / np.sqrt(26))
assert close(kron(k0, k1), [0, 1, 0, 0]) and close(kron(k1, k0), [0, 0, 1, 0])
# 内積の積
c = rng.normal(size=2) + 1j * rng.normal(size=2)
d = rng.normal(size=2) + 1j * rng.normal(size=2)
assert close(np.vdot(kron(a, b), kron(c, d)), np.vdot(a, c) * np.vdot(b, d))
# 確率の積: 独立に準備した 2 系
assert close(abs(np.vdot(kron(kp, k0), kron(a, b))) ** 2, abs(np.vdot(kp, a)) ** 2 * abs(np.vdot(k0, b)) ** 2)
# 演算子のクロネッカー積
assert close(kron(sz, I2), np.diag([1, 1, -1, -1]))
assert close(kron(I2, sx), np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]))
assert close(kron(sx, sx), np.fliplr(np.eye(4)))
assert close(kron(sz, sz), np.diag([1, -1, -1, 1]))
# (A⊗B)(a⊗b) = Aa ⊗ Bb
assert close(kron(sx, sz) @ kron(a, b), kron(sx @ a, sz @ b))
# (A⊗B)(C⊗D) = AC⊗BD
assert close(kron(sx, sz) @ kron(sy, sx), kron(sx @ sy, sz @ sx))
# 次元とパラメータ数
for n in range(1, 11):
    assert 2 ** (n + 1) - 2 == 2 * 2 ** n - 2
print("n=10 qubits: real params of pure state =", 2 ** 11 - 2, "; classical 10 particles:", 60)
print("n=50 qubits: complex amplitudes =", 2 ** 50, f"{2**50:.3e}")
print("n=300 qubits: 2^300 = %.3e" % (2.0 ** 300))

# --- ベル状態（sec:06-entanglement） ---
Phip = (kron(k0, k0) + kron(k1, k1)) / np.sqrt(2)
Phim = (kron(k0, k0) - kron(k1, k1)) / np.sqrt(2)
Psip = (kron(k0, k1) + kron(k1, k0)) / np.sqrt(2)
Psim = (kron(k0, k1) - kron(k1, k0)) / np.sqrt(2)
bell = [Phip, Phim, Psip, Psim]
G = np.array([[np.vdot(u, v) for v in bell] for u in bell])
assert close(G, np.eye(4))


def is_product(v):
    C = v.reshape(2, 2)
    return abs(C[0, 0] * C[1, 1] - C[0, 1] * C[1, 0]) < 1e-12


for v in bell:
    assert not is_product(v)
assert is_product(kron(a, b))
assert is_product(np.array([1, 1, 1, 1]) / 2)
assert close(np.array([1, 1, 1, 1]) / 2, kron(kp, kp))
w = np.array([1, 1, 1, -1]) / 2
assert not is_product(w)
Cw = w.reshape(2, 2)
assert close(Cw[0, 0] * Cw[1, 1] - Cw[0, 1] * Cw[1, 0], -0.5)
# w = (|0>|+> + |1>|->)/sqrt2 （シュミット形）
assert close(w, (kron(k0, kp) + kron(k1, km)) / np.sqrt(2))
# Φ+ = (|++> + |-->)/sqrt2
assert close(Phip, (kron(kp, kp) + kron(km, km)) / np.sqrt(2))
# Ψ- = -(|+-> - |-+>)/sqrt2
assert close(Psim, -(kron(kp, km) - kron(km, kp)) / np.sqrt(2))
# Φ- = (|+-> + |-+>)/sqrt2 , Ψ+ = (|++> - |-->)/sqrt2
assert close(Phim, (kron(kp, km) + kron(km, kp)) / np.sqrt(2))
assert close(Psip, (kron(kp, kp) - kron(km, km)) / np.sqrt(2))

# --- 部分系の測定と相関（sec:06-local-measurement） ---
P0, P1, Pp, Pm = proj(k0), proj(k1), proj(kp), proj(km)


def joint(rho, PA, PB):
    return np.real(np.trace(rho @ kron(PA, PB)))


rho_Phi = proj(Phip)
rho_cl = 0.5 * (proj(kron(k0, k0)) + proj(kron(k1, k1)))
table = {}
for name, rho in (("Phi+", rho_Phi), ("classical", rho_cl)):
    zz = [[joint(rho, PA, PB) for PB in (P0, P1)] for PA in (P0, P1)]
    xx = [[joint(rho, PA, PB) for PB in (Pp, Pm)] for PA in (Pp, Pm)]
    table[name] = (np.array(zz), np.array(xx))
    print(name, "zz:", np.round(zz, 3).tolist(), " xx:", np.round(xx, 3).tolist())
assert close(table["Phi+"][0], [[0.5, 0], [0, 0.5]])
assert close(table["Phi+"][1], [[0.5, 0], [0, 0.5]])
assert close(table["classical"][0], [[0.5, 0], [0, 0.5]])
assert close(table["classical"][1], [[0.25, 0.25], [0.25, 0.25]])
E = lambda rho, A, B: np.real(np.trace(rho @ kron(A, B)))
assert close(E(rho_Phi, sz, sz), 1) and close(E(rho_Phi, sx, sx), 1) and close(E(rho_Phi, sy, sy), -1)
assert close(E(rho_cl, sz, sz), 1) and close(E(rho_cl, sx, sx), 0)
# A だけの測定: P_j ⊗ I
assert close(np.real(np.vdot(Phip, kron(P0, I2) @ Phip)), 0.5)
post = kron(P0, I2) @ Phip / np.sqrt(0.5)
assert close(post, kron(k0, k0))
post = kron(Pm, I2) @ Phip / np.sqrt(0.5)
assert close(post, kron(km, km))

# 定理: 積状態の混合（分離可能な状態）では E_xx + E_zz <= 1
for _ in range(2000):
    n = rng.integers(1, 4)
    ps = rng.random(n)
    ps /= ps.sum()
    rho = np.zeros((4, 4), dtype=complex)
    for p in ps:
        u = rng.normal(size=2) + 1j * rng.normal(size=2)
        v = rng.normal(size=2) + 1j * rng.normal(size=2)
        rho += p * proj(kron(u / np.linalg.norm(u), v / np.linalg.norm(v)))
    assert E(rho, sx, sx) + E(rho, sz, sz) <= 1 + 1e-12
    assert abs(E(rho, sx, sx)) + abs(E(rho, sz, sz)) <= 1 + 1e-12
# 等号: |00> などで E_zz = 1, E_xx = 0。|0>|0> も古典混合も 1。
assert close(E(proj(kron(k0, k0)), sx, sx) + E(proj(kron(k0, k0)), sz, sz), 1)
assert close(E(rho_Phi, sx, sx) + E(rho_Phi, sz, sz), 2)
# 斜め方向 (x+z)/sqrt2 の積状態: E_xx = E_zz = 1/2
v45 = up(np.pi / 4, 0)
r45 = proj(kron(v45, v45))
assert close(E(r45, sx, sx), 0.5) and close(E(r45, sz, sz), 0.5)

# --- 一重項の回転不変性と相関 ---
for _ in range(100):
    th, ph = rng.random() * np.pi, rng.random() * 2 * np.pi
    s = (kron(up(th, ph), down(th, ph)) - kron(down(th, ph), up(th, ph)))
    assert close(s, -np.exp(1j * ph) * np.sqrt(2) * Psim)
    # |down_n> = |up_{-n}>
    assert close(down(th, ph), up(np.pi - th, ph + np.pi))
# <Ψ-|σi⊗σj|Ψ-> = -δij
S = [sx, sy, sz]
M = np.array([[np.real(np.vdot(Psim, kron(Si, Sj) @ Psim)) for Sj in S] for Si in S])
assert close(M, -np.eye(3))
assert close(kron(sz, sz) @ Psim, -Psim) and close(kron(sx, sx) @ Psim, -Psim) and close(kron(sy, sy) @ Psim, -Psim)
assert close(np.vdot(Psim, kron(sx, sz) @ Psim), 0)
for _ in range(300):
    ta, pa, tb, pb = rng.random() * np.pi, rng.random() * 2 * np.pi, rng.random() * np.pi, rng.random() * 2 * np.pi
    na, nb = nvec(ta, pa), nvec(tb, pb)
    Th = np.arccos(np.clip(na @ nb, -1, 1))
    pr = {}
    for sa, va in (("+", up(ta, pa)), ("-", down(ta, pa))):
        for sb, vb in (("+", up(tb, pb)), ("-", down(tb, pb))):
            pr[sa + sb] = abs(np.vdot(kron(va, vb), Psim)) ** 2
    assert close(pr["++"], 0.5 * np.sin(Th / 2) ** 2) and close(pr["--"], 0.5 * np.sin(Th / 2) ** 2)
    assert close(pr["+-"], 0.5 * np.cos(Th / 2) ** 2) and close(pr["-+"], 0.5 * np.cos(Th / 2) ** 2)
    assert close(pr["++"] + pr["--"], np.sin(Th / 2) ** 2)
    Ecorr = pr["++"] + pr["--"] - pr["+-"] - pr["-+"]
    assert close(Ecorr, -np.cos(Th))
    assert close(np.real(np.vdot(Psim, kron(sig(na), sig(nb)) @ Psim)), -np.cos(Th))
for deg in (0, 45, 60, 90, 120, 180):
    Th = np.radians(deg)
    print(f"Theta={deg:3d}: Pr(same)={np.sin(Th/2)**2:.4f}  E={-np.cos(Th):+.4f}")
assert close(np.sin(np.radians(60) / 2) ** 2, 0.25)
assert close(np.sin(np.radians(45) / 2) ** 2, (2 - np.sqrt(2)) / 4)

# --- 縮約密度演算子（sec:06-reduced） ---
assert close(ptrace_B(rho_Phi), 0.5 * I2) and close(ptrace_A(rho_Phi), 0.5 * I2)
for v in bell:
    assert close(ptrace_B(proj(v)), 0.5 * I2)
assert close(rho_Phi, 0.5 * np.array([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]]))
# 積状態: 縮約は純粋
assert close(ptrace_B(proj(kron(a, b))), proj(a)) and close(ptrace_A(proj(kron(a, b))), proj(b))
# 定義の要請: Tr(ρ (X⊗I)) = Tr(ρ_A X) が任意の X で成り立つ
for _ in range(100):
    v = rng.normal(size=4) + 1j * rng.normal(size=4)
    v /= np.linalg.norm(v)
    rho = proj(v)
    X = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    assert close(np.trace(rho @ kron(X, I2)), np.trace(ptrace_B(rho) @ X))
    assert close(np.trace(rho @ kron(I2, X)), np.trace(ptrace_A(rho) @ X))
    # 係数行列 C による公式: ρ_A = C C†, ρ_B = (C† C)^T
    C = v.reshape(2, 2)
    assert close(ptrace_B(rho), C @ C.conj().T)
    assert close(ptrace_A(rho), (C.conj().T @ C).T)
    # ρ_A と ρ_B の固有値は等しい（シュミット）
    assert close(np.linalg.eigvalsh(ptrace_B(rho)), np.linalg.eigvalsh(ptrace_A(rho)))
    # シュミット分解を構成して元に戻る
    lam, Uv = np.linalg.eigh(ptrace_B(rho))
    recon = np.zeros(4, dtype=complex)
    for i in range(2):
        if lam[i] < 1e-14:
            continue
        u_i = Uv[:, i]
        wt = kron(u_i.conj(), I2) @ v  # (<u_i| ⊗ I)|Ψ>
        assert close(np.vdot(wt, wt), lam[i])
        recon += kron(u_i, wt)
    assert close(recon, v)
    # 積状態 ⇔ ρ_A が純粋
    purA = np.real(np.trace(ptrace_B(rho) @ ptrace_B(rho)))
    assert (abs(purA - 1) < 1e-10) == is_product(v)
# 部分トレースの 2x2 ブロック規則の例: cos α |00> + sin α |11>
al = 0.4
v = np.cos(al) * kron(k0, k0) + np.sin(al) * kron(k1, k1)
assert close(ptrace_B(proj(v)), np.diag([np.cos(al) ** 2, np.sin(al) ** 2]))
assert close(np.trace(ptrace_B(proj(v)) @ ptrace_B(proj(v))), np.cos(al) ** 4 + np.sin(al) ** 4)
assert close(np.cos(al) ** 4 + np.sin(al) ** 4, 1 - 0.5 * np.sin(2 * al) ** 2)
# w の縮約も I/2
assert close(ptrace_B(proj(w)), 0.5 * I2)
# 純粋化: ρ = 3/4|0><0| + 1/4|1><1|
pur = np.sqrt(0.75) * kron(k0, k0) + np.sqrt(0.25) * kron(k1, k1)
assert close(ptrace_B(proj(pur)), np.diag([0.75, 0.25]))
# 第5章の例 ρ_c = 1/3|0><0| + 2/3|+><+| の純粋化（ブロック形 |0>|0> + |+>|1>）
pc = np.sqrt(1 / 3) * kron(k0, k0) + np.sqrt(2 / 3) * kron(kp, k1)
assert close(ptrace_B(proj(pc)), (1 / 3) * P0 + (2 / 3) * Pp)
# ボブ側で x を測ると、アリス側に別の分解が現れる（ステアリング）: 純粋化 √(3/4)|00>+√(1/4)|11>
for PB in (Pp, Pm):
    prb = np.real(np.trace(proj(pur) @ kron(I2, PB)))
    assert close(prb, 0.5)
    condA = ptrace_A(kron(I2, PB) @ proj(pur) @ kron(I2, PB)) if False else None
    condA = ptrace_B(kron(I2, PB) @ proj(pur) @ kron(I2, PB)) / prb
    assert close(np.trace(condA @ condA), 1)
    print("Bob x -> Alice cond Bloch:", np.round([np.real(np.trace(condA @ s)) for s in S], 4))
# 条件付き状態の Bloch ベクトルは (±√3/2, 0, 1/2) ＝ 第5章の分解
cA = [ptrace_B(kron(I2, PB) @ proj(pur) @ kron(I2, PB)) / 0.5 for PB in (Pp, Pm)]
assert close(sorted([np.real(np.trace(c_ @ sx)) for c_ in cA]), [-np.sqrt(3) / 2, np.sqrt(3) / 2])
assert all(close(np.real(np.trace(c_ @ sz)), 0.5) for c_ in cA)

# --- 見かけの混合（sec:06-improper） ---
# ρ_A = I/2 を z の真の混合と読むと全体は rho_cl → E_xx = 0 ≠ 1
assert close(ptrace_B(rho_cl), ptrace_B(rho_Phi))
assert close(ptrace_A(rho_cl), ptrace_A(rho_Phi))
assert not close(rho_cl, rho_Phi)

# --- 信号不可能性（sec:06-no-signaling） ---
for PA in ((P0, P1), (Pp, Pm)):
    rhoB = np.zeros((2, 2), dtype=complex)
    for Pj in PA:
        prj = np.real(np.trace(rho_Phi @ kron(Pj, I2)))
        assert close(prj, 0.5)
        condB = ptrace_A(kron(Pj, I2) @ rho_Phi @ kron(Pj, I2)) / prj
        assert close(np.trace(condB @ condB), 1)
        rhoB += prj * condB
    assert close(rhoB, 0.5 * I2)
# 条件付き状態は |0>,|1> / |+>,|->
assert close(ptrace_A(kron(P0, I2) @ rho_Phi @ kron(P0, I2)) / 0.5, P0)
assert close(ptrace_A(kron(Pm, I2) @ rho_Phi @ kron(Pm, I2)) / 0.5, Pm)
# 部分トレースの巡回性 Tr_A[(X⊗I) Y] = Tr_A[Y (X⊗I)]
for _ in range(50):
    X = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Y = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    assert close(ptrace_A(kron(X, I2) @ Y), ptrace_A(Y @ kron(X, I2)))
    Z = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    # Tr_A[(I⊗Z) Y] = Z Tr_A[Y]
    assert close(ptrace_A(kron(I2, Z) @ Y), Z @ ptrace_A(Y))
# ランダムな状態と測定・ユニタリで定理を確認
for _ in range(300):
    v = rng.normal(size=4) + 1j * rng.normal(size=4)
    v /= np.linalg.norm(v)
    rho = proj(v)
    if rng.random() < 0.5:  # 混合状態も
        u = rng.normal(size=4) + 1j * rng.normal(size=4)
        u /= np.linalg.norm(u)
        q = rng.random()
        rho = q * rho + (1 - q) * proj(u)
    H = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Ua = np.linalg.qr(H)[0]
    Pj = [proj(Ua[:, 0]), proj(Ua[:, 1])]
    after = sum(kron(P, I2) @ rho @ kron(P, I2) for P in Pj)
    assert close(ptrace_A(after), ptrace_A(rho))
    assert close(ptrace_A(kron(Ua, I2) @ rho @ kron(Ua, I2).conj().T), ptrace_A(rho))
    # 確率の形: Σ_a Pr(a,b|x,y) が x によらない
    Hb = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Ub = np.linalg.qr(Hb)[0]
    Qk = [proj(Ub[:, 0]), proj(Ub[:, 1])]
    margB_x = [sum(np.real(np.trace(rho @ kron(P, Q))) for P in Pj) for Q in Qk]
    margB_z = [sum(np.real(np.trace(rho @ kron(P, Q))) for P in (P0, P1)) for Q in Qk]
    assert close(margB_x, margB_z)
    # 測定の順序によらない（P⊗I と I⊗Q は可換）
    for P in Pj:
        for Q in Qk:
            assert close(kron(P, I2) @ kron(I2, Q), kron(I2, Q) @ kron(P, I2))
# 数値例: Φ+ でアリス x, ボブ z
for PA in (Pp, Pm):
    for PB in (P0, P1):
        assert close(joint(rho_Phi, PA, PB), 0.25)


# ===== 改稿で追加した検算 =====
def proj(v):
    return np.outer(v, v.conj())
def ptrace_B(rho):
    return np.einsum("jkmk->jm", rho.reshape(2, 2, 2, 2))
def ptrace_A(rho):
    return np.einsum("jkjm->km", rho.reshape(2, 2, 2, 2))
def rand_ket(d=2):
    v = rng.normal(size=d) + 1j * rng.normal(size=d)
    return v / np.linalg.norm(v)
singlet = (kron(k0, k1) - kron(k1, k0)) / np.sqrt(2)
phip = (kron(k0, k0) + kron(k1, k1)) / np.sqrt(2)

# 一重項状態と全スピン：S_x, S_z は非可換だが、一重項では両方 0
Sx = kron(sx, I2) + kron(I2, sx)
Sy = kron(sy, I2) + kron(I2, sy)
Sz = kron(sz, I2) + kron(I2, sz)
comm = Sx @ Sz - Sz @ Sx
assert close(comm, -2j * Sy) and not close(comm, 0)
for S in (Sx, Sy, Sz):
    assert close(S @ singlet, 0)
assert close(kron(sx, I2) @ singlet, (kron(k1, k1) - kron(k0, k0)) / np.sqrt(2))
assert close(kron(I2, sx) @ singlet, (kron(k0, k0) - kron(k1, k1)) / np.sqrt(2))
v00 = kron(k0, k0)
assert close(Sz @ v00, 2 * v00)
assert not close(abs(np.vdot(v00, Sx @ v00)) ** 2, np.vdot(Sx @ v00, Sx @ v00).real)  # |00> は S_x の固有状態でない
# 一重項状態は全スピン 0 の唯一の状態（S^2 の固有値 0 の固有空間が 1 次元）
S2 = Sx @ Sx + Sy @ Sy + Sz @ Sz
w = np.linalg.eigvalsh(S2)
assert np.sum(abs(w) < 1e-9) == 1

# 外積とテンソル積 (|a>⊗|b>)(<a'|⊗<b'|) = |a><a'| ⊗ |b><b'|
for _ in range(20):
    a, b, a2, b2 = (rand_ket() for _ in range(4))
    assert close(np.outer(kron(a, b), kron(a2, b2).conj()), kron(np.outer(a, a2.conj()), np.outer(b, b2.conj())))
assert close(np.outer(kron(k0, k0), kron(k1, k1)), kron(np.outer(k0, k1), np.outer(k0, k1)))

# 部分トレースの二つの形が一致
for _ in range(20):
    M = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    rho = M @ M.conj().T; rho /= np.trace(rho)
    alt = sum(rho[2 * j + k, 2 * jj + kk] * np.outer(np.eye(2)[j], np.eye(2)[jj]) * (k == kk)
              for j in range(2) for k in range(2) for jj in range(2) for kk in range(2))
    assert close(alt, ptrace_B(rho))

# 測定の順序によらない同時確率
for _ in range(20):
    Psi = rand_ket(4)
    P = proj(rand_ket()); Q = proj(rand_ket())
    PA, QB = kron(P, I2), kron(I2, Q)
    pa = np.vdot(Psi, PA @ Psi).real
    post = PA @ Psi / np.sqrt(pa)
    first_A = pa * np.vdot(post, QB @ post).real
    qb = np.vdot(Psi, QB @ Psi).real
    postb = QB @ Psi / np.sqrt(qb)
    first_B = qb * np.vdot(postb, PA @ postb).real
    assert close(first_A, first_B) and close(first_A, np.vdot(Psi, kron(P, Q) @ Psi).real)

# 3 量子ビット (|00>+|11>)_12 |0>_3：(12)|3 は積、1|(23) はエンタングル
psi3 = kron(phip, k0)
C_12_3 = psi3.reshape(4, 2)
C_1_23 = psi3.reshape(2, 4)
assert np.linalg.matrix_rank(C_12_3, tol=1e-12) == 1
assert np.linalg.matrix_rank(C_1_23, tol=1e-12) == 2

# 縮約が純粋なら全体は |psi><psi| ⊗ rho_B（全体が混合状態でも）
psiA = rand_ket()
phis = [rand_ket() for _ in range(3)]
qs = np.array([0.2, 0.5, 0.3])
rhoAB = sum(q * proj(kron(psiA, ph)) for q, ph in zip(qs, phis))
assert close(ptrace_B(rhoAB), proj(psiA))
assert close(rhoAB, kron(proj(psiA), sum(q * proj(ph) for q, ph in zip(qs, phis))))
# 逆に、縮約が純粋でない成分を混ぜると縮約は純粋でない
rho_bad = 0.9 * rhoAB + 0.1 * proj(phip)
r = ptrace_B(rho_bad)
assert np.trace(r @ r).real < 1 - 1e-6

# ρ_cl のアリスの側も I/2（真の混合の例）、純粋度 1/2
rho_cl = 0.5 * (proj(kron(k0, k0)) + proj(kron(k1, k1)))
assert close(ptrace_B(rho_cl), I2 / 2)
assert close(np.trace(rho_cl @ rho_cl), 0.5) and close(np.trace(proj(phip) @ proj(phip)), 1)

# Φ+ にアリスの z の非選択的測定を施すと ρ_cl。ボブの縮約は I/2 のまま。x でも I/2
Pz = [kron(proj(k0), I2), kron(proj(k1), I2)]
Px = [kron(proj(kp), I2), kron(proj(km), I2)]
after_z = sum(P @ proj(phip) @ P for P in Pz)
after_x = sum(P @ proj(phip) @ P for P in Px)
assert close(after_z, rho_cl)
assert close(ptrace_A(after_z), I2 / 2) and close(ptrace_A(after_x), I2 / 2)
assert not close(after_z, after_x)   # 全体としては異なる（相関の測定で区別できる）
XX = kron(sx, sx)
assert close(np.trace(after_z @ XX), 0) and close(np.trace(after_x @ XX), 1)

# 独立な準備 ρ_A ⊗ ρ_B は積状態の混合（式 eq:05-mix-rho と eq:06-outer-tensor）
ea = [(0.3, rand_ket()), (0.7, rand_ket())]
eb = [(0.6, rand_ket()), (0.4, rand_ket())]
mixed = sum(p * q * kron(proj(a), proj(b)) for p, a in ea for q, b in eb)
assert close(mixed, kron(sum(p * proj(a) for p, a in ea), sum(q * proj(b) for q, b in eb)))

# d×d エルミート行列のパラメータ数 d^2（トレース 1 で d^2-1）
for d in (2, 4, 8):
    assert d + 2 * (d * (d - 1) // 2) == d * d

print("ch06: all checks passed")
