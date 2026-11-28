"""第5章「混合状態と密度演算子」の検算。

実行: python3 checks/ch05_density.py
"""
import numpy as np

rng = np.random.default_rng(5)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
kpi = (k0 + 1j * k1) / np.sqrt(2)
kmi = (k0 - 1j * k1) / np.sqrt(2)


def proj(v):
    return np.outer(v, v.conj())


def up(theta, phi):
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])


def bloch(rho):
    return np.real([np.trace(rho @ s) for s in (sx, sy, sz)])


def rho_of(r):
    return 0.5 * (I2 + r[0] * sx + r[1] * sy + r[2] * sz)


def close(a, b, tol=1e-12):
    return np.allclose(a, b, atol=tol)


# --- トレースの定義と性質（sec:05-density） ---
A = np.array([[1, 2j], [3, 4]], dtype=complex)
B = np.array([[0, 1], [5, -1j]], dtype=complex)
assert np.trace(A) == 5
assert close(np.trace(A @ B), np.trace(B @ A))
# 本文の 2x2 の例: AB と BA は違うがトレースは同じ
AB, BA = A @ B, B @ A
assert not close(AB, BA)
print("Tr(AB) =", np.trace(AB), " Tr(BA) =", np.trace(BA))
assert close(np.trace(AB), 3 + 6j)
# 本文に載せる実数の例
A0 = np.array([[1, 2], [3, 4]]); B0 = np.array([[0, 1], [1, 0]])
assert (A0 @ B0 == np.array([[2, 1], [4, 3]])).all() and (B0 @ A0 == np.array([[3, 4], [1, 2]])).all()
assert np.trace(A0 @ B0) == np.trace(B0 @ A0) == 5
C = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
assert close(np.trace(A @ B @ C), np.trace(C @ A @ B))
assert close(np.trace(A @ B @ C), np.trace(B @ C @ A))
# Tr(|psi><phi|) = <phi|psi>
psi = rng.normal(size=2) + 1j * rng.normal(size=2)
phi = rng.normal(size=2) + 1j * rng.normal(size=2)
assert close(np.trace(np.outer(psi, phi.conj())), np.vdot(phi, psi))
# <psi|A|psi> = Tr(A |psi><psi|)
assert close(np.vdot(psi, A @ psi), np.trace(A @ proj(psi)))
# 基底によらない: Tr(U A U^dag) = Tr A
H = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
U = np.linalg.qr(H)[0]
assert close(np.trace(U @ A @ U.conj().T), np.trace(A))

# --- 例 (a)(b) の密度行列 ---
rho_a = proj(kp)
rho_b = 0.5 * proj(k0) + 0.5 * proj(k1)
assert close(rho_a, 0.5 * np.array([[1, 1], [1, 1]]))
assert close(rho_b, 0.5 * I2)
P0, P1, Pp, Pm = proj(k0), proj(k1), proj(kp), proj(km)
# z 測定ではどちらも 1/2
for r in (rho_a, rho_b):
    assert close(np.trace(r @ P0), 0.5)
# x 測定: (a) は 1, (b) は 1/2
assert close(np.trace(rho_a @ Pp), 1.0)
assert close(np.trace(rho_b @ Pp), 0.5)
# 期待値
assert close(np.trace(rho_a @ sx), 1) and close(np.trace(rho_b @ sx), 0)
# 純粋度
assert close(np.trace(rho_a @ rho_a), 1) and close(np.trace(rho_b @ rho_b), 0.5)
assert close(rho_a @ rho_a, rho_a) and not close(rho_b @ rho_b, rho_b)

# 本文の例: p=1/3 で |0>, 2/3 で |+>
rho_c = (1 / 3) * proj(k0) + (2 / 3) * proj(kp)
assert close(rho_c, np.array([[2 / 3, 1 / 3], [1 / 3, 1 / 3]]))
assert close(np.trace(rho_c), 1)
ev = np.linalg.eigvalsh(rho_c)
print("rho_c eigenvalues", ev, " (3±sqrt5)/6 =", (3 - np.sqrt(5)) / 6, (3 + np.sqrt(5)) / 6)
assert close(np.sort(ev), [(3 - np.sqrt(5)) / 6, (3 + np.sqrt(5)) / 6])
assert close(np.trace(rho_c @ rho_c), 2 / 3 * 2 / 3 + 2 * (1 / 3) ** 2 + 1 / 9)
assert close(np.trace(rho_c @ rho_c), 7 / 9)
assert close(np.trace(rho_c @ Pp), 2 / 3 + 1 / 6)  # = 5/6
print("rho_c: Pr(+x) =", np.real(np.trace(rho_c @ Pp)))
assert close(bloch(rho_c), [2 / 3, 0, 1 / 3])

# ランダムな混合で一般的性質（エルミート、半正定値、トレース 1、純粋度<=1）
for _ in range(200):
    n = rng.integers(1, 5)
    ps = rng.random(n)
    ps /= ps.sum()
    rho = np.zeros((2, 2), dtype=complex)
    for p in ps:
        v = rng.normal(size=2) + 1j * rng.normal(size=2)
        v /= np.linalg.norm(v)
        rho += p * proj(v)
    assert close(rho, rho.conj().T)
    assert np.linalg.eigvalsh(rho).min() > -1e-12
    assert close(np.trace(rho), 1)
    pur = np.real(np.trace(rho @ rho))
    assert pur <= 1 + 1e-12 and pur >= 0.5 - 1e-12
    r = bloch(rho)
    assert np.linalg.norm(r) <= 1 + 1e-12
    assert close(rho, rho_of(r))
    assert close(pur, (1 + r @ r) / 2)
    # 確率の公式 Pr(+1|n) = (1 + r.n)/2
    th, ph = rng.random() * np.pi, rng.random() * 2 * np.pi
    nvec = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
    assert close(np.trace(rho @ proj(up(th, ph))), (1 + r @ nvec) / 2)
    # 固有値 (1 ± |r|)/2
    assert close(np.sort(np.linalg.eigvalsh(rho)), [(1 - np.linalg.norm(r)) / 2, (1 + np.linalg.norm(r)) / 2])

# ブロッホ球: 表面 = 純粋状態, |up_n><up_n| = (I + n.sigma)/2
for _ in range(50):
    th, ph = rng.random() * np.pi, rng.random() * 2 * np.pi
    nvec = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
    assert close(proj(up(th, ph)), rho_of(nvec))
# 成分による確認: (1/2)(I + r.sigma) の成分
r = np.array([0.3, -0.2, 0.5])
M = rho_of(r)
assert close(M, 0.5 * np.array([[1 + r[2], r[0] - 1j * r[1]], [r[0] + 1j * r[1], 1 - r[2]]]))

# --- 分解の非一意性（sec:05-nonunique） ---
assert close(0.5 * (P0 + P1), 0.5 * (Pp + Pm))
assert close(0.5 * (P0 + P1), 0.5 * (proj(kpi) + proj(kmi)))
# 3 方向（120 度ずつ、x-z 面内）の等重み混合も I/2
tri = [up(t, 0) for t in (0, 2 * np.pi / 3)] + [up(2 * np.pi / 3, np.pi)]
assert close(sum(proj(v) for v in tri) / 3, 0.5 * I2)
# 任意の対蹠点の組
for _ in range(20):
    th, ph = rng.random() * np.pi, rng.random() * 2 * np.pi
    assert close(0.5 * (proj(up(th, ph)) + proj(up(np.pi - th, ph + np.pi))), 0.5 * I2)
# r = (0,0,1/2) の 2 通りの分解: 3/4 |0><0| + 1/4 |1><1| = 1/2 |n+><n+| + 1/2 |n-><n-|
rho_h = 0.75 * P0 + 0.25 * P1
assert close(bloch(rho_h), [0, 0, 0.5])
na = up(np.pi / 3, 0)  # 極角 60 度, x>0
nb = up(np.pi / 3, np.pi)  # 極角 60 度, x<0
assert close(0.5 * proj(na) + 0.5 * proj(nb), rho_h)
assert close(bloch(proj(na)), [np.sqrt(3) / 2, 0, 0.5])
print("cos(pi/6)^2 =", np.cos(np.pi / 6) ** 2, " sin(pi/6)^2 =", np.sin(np.pi / 6) ** 2)
# 3 番目の分解（重み 2/3, 1/3）: r = 2/3 r1 + 1/3 r2 で r1, r2 が単位ベクトル
# 例: r1 = (x1, 0, z1), r2 = -(2 r1 - 3 r)/1 ... 本文では使わないが存在を確認
# 2/3 r1 + 1/3 r2 = (0,0,1/2), |r1|=|r2|=1 → r2 = 3r - 2 r1, |3r - 2r1|^2 = 1
# 9/4 - 6 z1 + 4 = 1 → z1 = 21/24 = 7/8
z1 = 7 / 8
r1 = np.array([np.sqrt(1 - z1 ** 2), 0, z1])
r2 = 3 * np.array([0, 0, 0.5]) - 2 * r1
assert close(np.linalg.norm(r2), 1)
assert close(2 / 3 * rho_of(r1) + 1 / 3 * rho_of(r2), rho_h)
# どの分解でも、任意の測定の確率は同じ（ρ だけで決まる）
for _ in range(50):
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    Pv = proj(v / np.linalg.norm(v))
    a = 0.75 * np.trace(P0 @ Pv) + 0.25 * np.trace(P1 @ Pv)
    b = 0.5 * np.trace(proj(na) @ Pv) + 0.5 * np.trace(proj(nb) @ Pv)
    assert close(a, b)

# 古典の単体: 分解は一意（3 状態系の重心座標）
V = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
pt = np.array([0.5, 0.3])
Mtx = np.vstack([V.T, np.ones(3)])
w = np.linalg.solve(Mtx, np.append(pt, 1))
assert close(w @ V, pt) and np.all(w >= 0)
print("simplex barycentric", w)

# --- MZ 干渉計（sec:05-density の例） ---
# 規約は第3章の注（BS: 透過 1/√2、反射 i/√2。位相板は BS1 で透過した下の経路＝経路 A）。
# 基底: |0> = 経路 A、|1> = i × 経路 B。
t, rr = 1 / np.sqrt(2), 1j / np.sqrt(2)
phis = np.linspace(0, 2 * np.pi, 13)
for ph in phis:
    aA, aB = t * np.exp(1j * ph), rr          # BS1 と位相板の後の経路 A, B の振幅
    # 第3章の基底（|0>=A, |1>=B）での状態 (e^{iφ}|0> + i|1>)/√2
    assert close(np.array([aA, aB]), (np.exp(1j * ph) * k0 + 1j * k1) / np.sqrt(2))
    c0, c1 = aA, aB / 1j                     # |1> = i|B> なので B の振幅 = i c1
    assert close(np.array([c0, c1]), (np.exp(1j * ph) * k0 + k1) / np.sqrt(2))
    psi_mz = (k0 + np.exp(-1j * ph) * k1) / np.sqrt(2)   # 全体の位相 e^{iφ} を省いたもの
    assert close(np.array([c0, c1]), np.exp(1j * ph) * psi_mz)
    amp_D0 = aA * rr + aB * t                # 下（A）から来て BS2 で反射 + 上（B）から来て透過
    amp_D1 = aA * t + aB * rr
    assert close(amp_D0, 1j / np.sqrt(2) * (c0 + c1))
    assert close(amp_D0, 1j * np.vdot(kp, [c0, c1]))
    assert close(amp_D1, np.vdot(km, [c0, c1]))
    assert close(abs(amp_D0) ** 2, np.cos(ph / 2) ** 2)
    rho_pure = proj(psi_mz)
    assert close(rho_pure[0, 1], 0.5 * np.exp(1j * ph))
    assert close(np.trace(rho_pure @ Pp), 0.5 + rho_pure[0, 1].real)
    assert close(np.trace(rho_pure @ Pp), np.cos(ph / 2) ** 2)
    rho_mix = 0.5 * I2
    assert close(np.trace(rho_mix @ Pp), 0.5)
    # 部分的な混合（式 eq:05-mix-rho）: Pr(D0) = (1 + V cos φ)/2、明瞭度 = V = 2|ρ01|
    for Vv in (1.0, 0.5, 0.0):
        rho_part = Vv * rho_pure + (1 - Vv) * rho_mix
        assert close(rho_part[0, 1], Vv * 0.5 * np.exp(1j * ph))
        assert close(np.trace(rho_part @ Pp), (1 + Vv * np.cos(ph)) / 2)
for Vv in (1.0, 0.5, 0.0):
    pr = (1 + Vv * np.cos(np.linspace(0, 2 * np.pi, 2001))) / 2
    assert close((pr.max() - pr.min()) / (pr.max() + pr.min()), Vv)
# 一般の密度行列 [[1/2, c/2],[c*/2, 1/2]]: Pr(+) = (1 + Re c)/2
c = 0.4 * np.exp(1j * 0.7)
rho_g = np.array([[0.5, c / 2], [np.conj(c) / 2, 0.5]])
assert close(np.trace(rho_g @ Pp), (1 + c.real) / 2)

# --- 密度演算子を確率で混ぜる規則（eq:05-mix-rho） ---
ens1 = [(0.3, up(0.4, 1.0)), (0.7, up(2.0, -0.5))]
ens2 = [(0.5, kp), (0.5, k1)]
q1, q2 = 0.25, 0.75
rho1 = sum(p * proj(v) for p, v in ens1)
rho2_ = sum(p * proj(v) for p, v in ens2)
big = sum(q1 * p * proj(v) for p, v in ens1) + sum(q2 * p * proj(v) for p, v in ens2)
assert close(big, q1 * rho1 + q2 * rho2_)

# --- 非対角成分は基底に依存する、純粋度は依存しない ---
Ux = np.column_stack([kp, km])   # 基底 {|+>,|->}
assert close(Ux.conj().T @ proj(kp) @ Ux, np.diag([1, 0]))
for _ in range(20):
    r = rng.normal(size=3); r *= rng.random() / np.linalg.norm(r)
    rho = 0.5 * (I2 + r[0] * sx + r[1] * sy + r[2] * sz)
    U = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]
    assert close(np.trace(rho @ rho), np.trace((U.conj().T @ rho @ U) @ (U.conj().T @ rho @ U)))

# --- 純粋度の下限 1/d（d = 3, 4, 5） ---
for d in (3, 4, 5):
    for _ in range(50):
        lam = rng.random(d); lam /= lam.sum()
        assert np.sum((lam - 1 / d) ** 2) >= -1e-12
        assert close(np.sum((lam - 1 / d) ** 2), np.sum(lam ** 2) - 1 / d)

# --- 3 本目の弦（sec:05-nonunique）: n1=(√15/8,0,7/8), n2=(-√15/4,0,-1/4)、重み 2/3, 1/3 ---
n1 = np.array([np.sqrt(15) / 8, 0, 7 / 8]); n2 = np.array([-np.sqrt(15) / 4, 0, -1 / 4])
assert close(np.linalg.norm(n1), 1) and close(np.linalg.norm(n2), 1)
assert close(2 / 3 * n1 + 1 / 3 * n2, [0, 0, 0.5])
rho_target = np.diag([0.75, 0.25])
def rho_of_n(n):
    return 0.5 * (I2 + n[0] * sx + n[1] * sy + n[2] * sz)
assert close(2 / 3 * rho_of_n(n1) + 1 / 3 * rho_of_n(n2), rho_target)
# 一様に散らばった向きの純粋状態の混合は I/2（炉の原子の二つの読み方）
th_, ph_ = np.meshgrid(np.linspace(0, np.pi, 181), np.linspace(0, 2 * np.pi, 361), indexing="ij")
w = np.sin(th_)
avg = sum(w[i, j] * proj(up(th_[i, j], ph_[i, j])) for i in range(0, 181, 5) for j in range(0, 361, 10))
avg /= sum(w[i, j] for i in range(0, 181, 5) for j in range(0, 361, 10))
assert np.allclose(avg, I2 / 2, atol=2e-2)

# --- 3 次元以上の混合状態の別の分解（2 つの固有ベクトルの張る部分で量子ビットの議論） ---
lam = np.array([0.5, 0.3, 0.2])
e = np.eye(3, dtype=complex)
rho3 = sum(l * np.outer(e[k], e[k]) for k, l in enumerate(lam))
s12 = lam[0] + lam[1]
z = (lam[0] - lam[1]) / s12          # 2 項の部分のブロッホベクトル (0,0,z)
x = np.sqrt(1 - z ** 2)
a_ = np.sqrt((1 + z) / 2) * e[0] + np.sqrt((1 - z) / 2) * e[1]
b_ = np.sqrt((1 + z) / 2) * e[0] - np.sqrt((1 - z) / 2) * e[1]
alt = s12 / 2 * (np.outer(a_, a_) + np.outer(b_, b_)) + lam[2] * np.outer(e[2], e[2])
assert close(alt, rho3)

# --- ユニタリ発展の成分 (U ρ U†)_01 = U00 ρ01 (U11)* ---
om_t = 0.9
U = np.diag([np.exp(-1j * om_t / 2), np.exp(1j * om_t / 2)])
rho = rho_of_n(np.array([0.3, -0.2, 0.5]))
out = U @ rho @ U.conj().T
assert close(out[0, 1], U[0, 0] * rho[0, 1] * np.conj(U[1, 1]))
assert close(out[0, 1], np.exp(-1j * om_t) * rho[0, 1])

# --- 実験 4 と非選択的測定（sec:05-dynamics） ---
for chi in np.linspace(0, 2 * np.pi, 9):
    spin = (kp + np.exp(1j * chi) * km) / np.sqrt(2)
    assert close(abs(np.vdot(k0, spin)) ** 2, np.cos(chi / 2) ** 2)
rho_rec = proj(kp) @ proj(k0) @ proj(kp) + proj(km) @ proj(k0) @ proj(km)
assert close(rho_rec, I2 / 2)
assert close(np.trace(rho_rec @ proj(k0)), 0.5)

# --- 結果を見た人と見ていない人の予言の整合 ---
rho = proj(kp)
Ps = [proj(k0), proj(k1)]
prs = [np.trace(rho @ P).real for P in Ps]
rhoj = [P @ rho @ P / pr for P, pr in zip(Ps, prs)]
for Q in (proj(kp), proj(up(1.1, 0.4)), proj(kmi)):
    assert close(sum(pr * np.trace(rj @ Q) for pr, rj in zip(prs, rhoj)),
                 np.trace(sum(P @ rho @ P for P in Ps) @ Q))
    # 測定後は、見た人にとっても x 測定は 1/2
for rj in rhoj:
    assert close(np.trace(rj @ proj(kp)), 0.5)

# --- 時間発展と測定（sec:05-dynamics） ---
for _ in range(50):
    H = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    U = np.linalg.qr(H)[0]
    r = rng.normal(size=3)
    r *= rng.random() / np.linalg.norm(r)
    rho = rho_of(r)
    rho2 = U @ rho @ U.conj().T
    assert close(np.trace(rho2 @ rho2), np.trace(rho @ rho))
    assert close(np.linalg.norm(bloch(rho2)), np.linalg.norm(r))
# 歳差: U = exp(-i ω t σz /2) で r が z 軸まわりに角度 ωt 回転
wt = 0.9
U = np.diag([np.exp(-1j * wt / 2), np.exp(1j * wt / 2)])
r = np.array([0.6, 0.0, 0.3])
r2 = bloch(U @ rho_of(r) @ U.conj().T)
assert close(r2, [0.6 * np.cos(wt), 0.6 * np.sin(wt), 0.3])
# 選択的測定: ベイズ更新と P rho P / Pr の一致
ps = [0.3, 0.7]
vs = [kp, up(1.0, 0.4)]
rho = sum(p * proj(v) for p, v in zip(ps, vs))
for Pj in (P0, P1):
    prj = np.real(np.trace(rho @ Pj))
    post = Pj @ rho @ Pj / prj
    # アンサンブルの各成分を更新してから混ぜ直す
    bayes = np.zeros((2, 2), dtype=complex)
    for p, v in zip(ps, vs):
        pjk = np.real(np.vdot(v, Pj @ v))
        w_post = p * pjk / prj
        vpost = Pj @ v / np.sqrt(pjk)
        bayes += w_post * proj(vpost)
    assert close(post, bayes)
# 非選択的測定: |+> の z 測定 → I/2
rho_ns = P0 @ rho_a @ P0 + P1 @ rho_a @ P1
assert close(rho_ns, 0.5 * I2)
# 一般の r に対して: z の非選択的測定は (0,0,r_z) へ
r = np.array([0.4, -0.3, 0.5])
assert close(bloch(P0 @ rho_of(r) @ P0 + P1 @ rho_of(r) @ P1), [0, 0, 0.5])
# 非選択的測定で純粋度は増えない
for _ in range(50):
    r = rng.normal(size=3)
    r *= rng.random() / np.linalg.norm(r)
    rho = rho_of(r)
    ns = P0 @ rho @ P0 + P1 @ rho @ P1
    assert np.trace(ns @ ns).real <= np.trace(rho @ rho).real + 1e-12

# トモグラフィーの数値例: 各 1000 回の測定
counts = {"x": 912, "y": 497, "z": 655}  # +1 の回数
r_est = np.array([2 * counts[k] / 1000 - 1 for k in "xyz"])
print("tomography r_est =", r_est, "|r| =", np.linalg.norm(r_est))
assert close(r_est, [0.824, -0.006, 0.31])
assert np.linalg.norm(r_est) < 1
print("|r| =", round(np.linalg.norm(r_est), 3), " purity =", round((1 + r_est @ r_est) / 2, 3))

print("ch05: all checks passed")
