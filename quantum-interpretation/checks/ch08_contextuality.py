"""第8章「文脈依存性 — コッヘン–シュペッカーの定理」の検算。

実行: python3 checks/ch08_contextuality.py
基底の順序は |00>, |01>, |10>, |11>（左が量子ビット A、右が B。np.kron(A, B)）。
"""
import itertools

import numpy as np

rng = np.random.default_rng(8)
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
kron = np.kron


def close(a, b, tol=1e-12):
    return np.allclose(a, b, atol=tol)


def comm(A, B):
    return A @ B - B @ A


# ---------------------------------------------------------------
# パウリ行列の積（本文で使う）
# ---------------------------------------------------------------
assert close(X @ Y, 1j * Z) and close(Y @ X, -1j * Z)
assert close(Y @ Z, 1j * X) and close(Z @ X, 1j * Y)
assert close(X @ Y @ Z, 1j * I) and close(Y @ X @ Z, -1j * I)
for P in (X, Y, Z):
    assert close(P @ P, I)

# ---------------------------------------------------------------
# sec:08-question  可換だが互いに非可換な相手を持つ例
# ---------------------------------------------------------------
XA = kron(X, I)
assert close(comm(XA, kron(I, X)), 0) and close(comm(XA, kron(I, Y)), 0)
assert not close(comm(kron(I, X), kron(I, Y)), 0)
# 関数関係 (V2) は同時測定の結果で成り立つ: 同時固有基底での固有値の積
A = kron(X, I); B = kron(I, X); C = A @ B
w, V = np.linalg.eigh(C + 0.1 * A + 0.01 * B)  # 同時固有基底（縮退を解く）
for k in range(4):
    v = V[:, k]
    a = np.real(v.conj() @ A @ v); b = np.real(v.conj() @ B @ v); c = np.real(v.conj() @ C @ v)
    assert close(A @ v, a * v) and close(B @ v, b * v) and close(C @ v, c * v)
    assert close(c, a * b) and abs(abs(a) - 1) < 1e-12

# ---------------------------------------------------------------
# sec:08-von-neumann  σx+σz の固有値は ±√2（第4章）
# ---------------------------------------------------------------
assert close(np.sort(np.linalg.eigvalsh(X + Z)), [-np.sqrt(2), np.sqrt(2)])

# ---------------------------------------------------------------
# sec:08-mermin-square  魔方陣
# ---------------------------------------------------------------
names = [["X⊗I", "I⊗X", "X⊗X"],
         ["I⊗Y", "Y⊗I", "Y⊗Y"],
         ["X⊗Y", "Y⊗X", "Z⊗Z"]]
M = [[kron(X, I), kron(I, X), kron(X, X)],
     [kron(I, Y), kron(Y, I), kron(Y, Y)],
     [kron(X, Y), kron(Y, X), kron(Z, Z)]]
I4 = np.eye(4)
for r in range(3):
    for c in range(3):
        O = M[r][c]
        assert close(O, O.conj().T) and close(O @ O, I4)  # エルミートで固有値 ±1
        assert close(np.sort(np.linalg.eigvalsh(O)), [-1, -1, 1, 1])
# 各行・各列の 3 つは互いに可換
lines = {f"row{r+1}": [M[r][c] for c in range(3)] for r in range(3)}
lines.update({f"col{c+1}": [M[r][c] for r in range(3)] for c in range(3)})
for name, ops in lines.items():
    for P, Q in itertools.combinations(ops, 2):
        assert close(comm(P, Q), 0), name
# 異なる行・列にあって同じ行にも列にもない組の一部は非可換（例: X⊗I と I⊗Y は可換, X⊗I と Y⊗I は非可換）
assert not close(comm(M[0][0], M[1][1]), 0)
# 積の符号（順序は可換なので任意。ここでは左から順に掛ける）
signs = {}
for name, ops in lines.items():
    prod = ops[0] @ ops[1] @ ops[2]
    if close(prod, I4):
        signs[name] = 1
    elif close(prod, -I4):
        signs[name] = -1
    else:
        raise AssertionError(name)
    # 順序を変えても同じ
    for perm in itertools.permutations(ops):
        assert close(perm[0] @ perm[1] @ perm[2], signs[name] * I4)
assert signs == {"row1": 1, "row2": 1, "row3": 1, "col1": 1, "col2": 1, "col3": -1}, signs
print("魔方陣の積の符号:", signs)
# 本文の計算: 3 行目 (X⊗Y)(Y⊗X)(Z⊗Z) = XYZ⊗YXZ = (i)(-i) I = I
assert close(kron(X @ Y @ Z, Y @ X @ Z), I4)
# 3 列目 (X⊗X)(Y⊗Y)(Z⊗Z) = XYZ⊗XYZ = (i)(i) I = -I
assert close(kron(X @ Y @ Z, X @ Y @ Z), -I4)

# 2^9 通りの割り当てがすべて失敗すること
target = signs
n_ok = 0
max_sat = 0
sat_hist = {}
for vals in itertools.product((1, -1), repeat=9):
    v = np.array(vals).reshape(3, 3)
    sat = 0
    for r in range(3):
        sat += (v[r].prod() == target[f"row{r+1}"])
    for c in range(3):
        sat += (v[:, c].prod() == target[f"col{c+1}"])
    sat_hist[sat] = sat_hist.get(sat, 0) + 1
    max_sat = max(max_sat, sat)
    if sat == 6:
        n_ok += 1
assert n_ok == 0
assert max_sat == 5
print(f"2^9 = {2**9} 通りの割り当て: 6 条件をすべて満たすもの {n_ok} 個、満たせる条件数の分布 {dict(sorted(sat_hist.items()))}")
# 満たした条件の数は必ず奇数（6 条件の積が -1 になる）
assert all(k % 2 == 1 for k in sat_hist)

# 状態に依らない: 任意の状態で、行の積の期待値 = 1, 3 列目 = -1
for _ in range(100):
    psi = rng.normal(size=4) + 1j * rng.normal(size=4)
    psi /= np.linalg.norm(psi)
    for name, ops in lines.items():
        val = np.real(psi.conj() @ (ops[0] @ ops[1] @ ops[2]) @ psi)
        assert close(val, signs[name])

# 3 列目の同時固有基底はベル基底
k0 = np.array([1, 0], dtype=complex); k1 = np.array([0, 1], dtype=complex)
bell = {
    "Phi+": (kron(k0, k0) + kron(k1, k1)) / np.sqrt(2),
    "Phi-": (kron(k0, k0) - kron(k1, k1)) / np.sqrt(2),
    "Psi+": (kron(k0, k1) + kron(k1, k0)) / np.sqrt(2),
    "Psi-": (kron(k0, k1) - kron(k1, k0)) / np.sqrt(2),
}
bell_vals = {}
for nm, v in bell.items():
    ev = []
    for O in (kron(X, X), kron(Y, Y), kron(Z, Z)):
        lam = np.real(v.conj() @ O @ v)
        assert close(O @ v, lam * v)
        ev.append(int(round(lam)))
    assert np.prod(ev) == -1
    bell_vals[nm] = ev
assert bell_vals == {"Phi+": [1, -1, 1], "Phi-": [-1, 1, 1], "Psi+": [1, 1, -1], "Psi-": [-1, -1, -1]}
print("ベル基底での (XX, YY, ZZ) の値:", bell_vals)

# 非文脈性の不等式（Cabello 2008 型）: <R1>+<R2>+<R3>+<C1>+<C2>-<C3> <= 4（非文脈的）, 量子力学 = 6
best_nc = -99
for vals in itertools.product((1, -1), repeat=9):
    v = np.array(vals).reshape(3, 3)
    val = v[0].prod() + v[1].prod() + v[2].prod() + v[:, 0].prod() + v[:, 1].prod() - v[:, 2].prod()
    best_nc = max(best_nc, val)
assert best_nc == 4
for _ in range(50):
    psi = rng.normal(size=4) + 1j * rng.normal(size=4)
    psi /= np.linalg.norm(psi)
    tot = 0
    for name, ops in lines.items():
        s = -1 if name == "col3" else 1
        tot += s * np.real(psi.conj() @ (ops[0] @ ops[1] @ ops[2]) @ psi)
    assert close(tot, 6)
print("非文脈的な上限 4、量子力学 6（任意の状態）")
# 魔方陣ゲーム（古典の最大勝率 8/9）: 行 r と列 c を一様に選び、交点が一致し積の条件を満たせば勝ち
# 決定論的戦略は「行ごとの 3 値」「列ごとの 3 値」。最大勝率を全探索
row_choices = [t for t in itertools.product((1, -1), repeat=3) if np.prod(t) == 1]
col_choices_p = row_choices
col_choices_m = [t for t in itertools.product((1, -1), repeat=3) if np.prod(t) == -1]
best_game = 0
for R in itertools.product(row_choices, repeat=3):
    for C1 in col_choices_p:
        for C2 in col_choices_p:
            for C3 in col_choices_m:
                Cs = (C1, C2, C3)
                wins = sum(R[r][c] == Cs[c][r] for r in range(3) for c in range(3))
                best_game = max(best_game, wins)
assert best_game == 8
print("魔方陣ゲームの古典的な最大勝率: 8/9")

# ---------------------------------------------------------------
# sec:08-ks-gleason  2 次元での非文脈的な値の割り当て
# v(σ·n) = sign(n·λ)（同点は λ に直交する固定ベクトル e で決める）
# ---------------------------------------------------------------


def v_spin(n, lam, e):
    t = n @ lam
    if abs(t) > 1e-12:
        return np.sign(t)
    t2 = n @ e
    if abs(t2) > 1e-12:
        return np.sign(t2)
    f = np.cross(lam, e)
    return np.sign(n @ f)


for _ in range(2000):
    lam = rng.normal(size=3); lam /= np.linalg.norm(lam)
    e = np.cross(lam, rng.normal(size=3)); e /= np.linalg.norm(e)
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    if rng.random() < 0.1:  # 同点の場合も試す
        n = np.cross(lam, rng.normal(size=3)); n /= np.linalg.norm(n)
    v1, v2 = v_spin(n, lam, e), v_spin(-n, lam, e)
    assert v1 in (1, -1) and v1 == -v2
# 一般の物理量 A = a0 I + a·σ = a0 I + |a| σ·â の値 a0 + |a| v(σ·â) は固有値の一つ
for _ in range(200):
    a0 = rng.normal(); av = rng.normal(size=3)
    Aop = a0 * I + av[0] * X + av[1] * Y + av[2] * Z
    ev = np.linalg.eigvalsh(Aop)
    lam = rng.normal(size=3); lam /= np.linalg.norm(lam)
    e = np.cross(lam, [1, 0, 0]); e /= np.linalg.norm(e)
    val = a0 + np.linalg.norm(av) * v_spin(av / np.linalg.norm(av), lam, e)
    assert np.min(np.abs(ev - val)) < 1e-10

# 2 次元では、各射影は一つの基底にしか属さない: |n↑> に直交する単位ベクトルは |n↓> だけ（位相を除く）
# → 3 次元の例: 1 本のベクトルが 2 つの基底に属する
u = np.array([1, 0, 0.0])
B1 = [u, np.array([0, 1, 0.0]), np.array([0, 0, 1.0])]
B2 = [u, np.array([0, 1, 1.0]) / np.sqrt(2), np.array([0, 1, -1.0]) / np.sqrt(2)]
for Bs in (B1, B2):
    G = np.array([[p @ q for q in Bs] for p in Bs])
    assert close(G, np.eye(3))

# ---------------------------------------------------------------
# Cabello–Estebaranz–García-Alcaine の 18 ベクトル・9 基底（4 次元）
# ---------------------------------------------------------------
bases = [
    [(0, 0, 0, 1), (0, 0, 1, 0), (1, 1, 0, 0), (1, -1, 0, 0)],
    [(0, 0, 0, 1), (0, 1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0)],
    [(1, -1, 1, -1), (1, -1, -1, 1), (1, 1, 0, 0), (0, 0, 1, 1)],
    [(1, -1, 1, -1), (1, 1, 1, 1), (1, 0, -1, 0), (0, 1, 0, -1)],
    [(0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 0, 0, -1)],
    [(1, -1, -1, 1), (1, 1, 1, 1), (1, 0, 0, -1), (0, 1, -1, 0)],
    [(1, 1, -1, 1), (1, 1, 1, -1), (1, -1, 0, 0), (0, 0, 1, 1)],
    [(1, 1, -1, 1), (-1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, -1)],
    [(1, 1, 1, -1), (-1, 1, 1, 1), (1, 0, 0, 1), (0, 1, -1, 0)],
]
vecs = sorted({v for b in bases for v in b})
assert len(vecs) == 18
for b in bases:
    for p, q in itertools.combinations(b, 2):
        assert np.dot(p, q) == 0, (p, q)
count = {v: sum(v in b for b in bases) for v in vecs}
assert all(c == 2 for c in count.values())
# 各基底でちょうど 1 本に 1 を割り当てる方法は存在しない（全探索 2^18）
idx = {v: k for k, v in enumerate(vecs)}
basis_masks = [sum(1 << idx[v] for v in b) for b in bases]
found = False
for m in range(1 << 18):
    if all(bin(m & bm).count("1") == 1 for bm in basis_masks):
        found = True
        break
assert not found
print("18 ベクトル・9 基底: 直交性、各ベクトルが 2 基底に属すること、割り当て不可能を確認")

# グリーソンの系の論法: 3 次元の任意の密度演算子で <u|ρ|u> は u について連続、基底で和 1
for _ in range(20):
    G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    rho = G @ G.conj().T; rho /= np.trace(rho)
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
    assert close(sum(np.real(Q[:, k].conj() @ rho @ Q[:, k]) for k in range(3)), 1)

# ---------------------------------------------------------------
# sec:08-ghz  GHZ 状態
# ---------------------------------------------------------------


def k3(*ops):
    return kron(kron(ops[0], ops[1]), ops[2])


ghz = np.zeros(8, dtype=complex); ghz[0] = ghz[7] = 1 / np.sqrt(2)
obs = {"XXX": k3(X, X, X), "XYY": k3(X, Y, Y), "YXY": k3(Y, X, Y), "YYX": k3(Y, Y, X)}
eig = {}
for nm, O in obs.items():
    val = np.real(ghz.conj() @ O @ ghz)
    assert close(O @ ghz, val * ghz)
    eig[nm] = int(round(val))
assert eig == {"XXX": 1, "XYY": -1, "YXY": -1, "YYX": -1}
print("GHZ の固有値:", eig)
# 本文の計算: XYY|000> = -|111>, XYY|111> = -|000>
e000 = np.zeros(8); e000[0] = 1
e111 = np.zeros(8); e111[7] = 1
assert close(obs["XYY"] @ e000, -e111) and close(obs["XYY"] @ e111, -e000)
assert close(obs["XXX"] @ e000, e111)
# 4 つは互いに可換
for P, Q in itertools.combinations(obs.values(), 2):
    assert close(comm(P, Q), 0)
# (XYY)(YXY)(YYX) = -XXX
assert close(obs["XYY"] @ obs["YXY"] @ obs["YYX"], -obs["XXX"])
# 局所的な値 x_i, y_i = ±1 の 64 通りすべてで矛盾
for xs in itertools.product((1, -1), repeat=3):
    for ys in itertools.product((1, -1), repeat=3):
        ok = (xs[0] * ys[1] * ys[2] == -1 and ys[0] * xs[1] * ys[2] == -1
              and ys[0] * ys[1] * xs[2] == -1 and xs[0] * xs[1] * xs[2] == 1)
        assert not ok
# 各粒子の局所的な結果は 1/2 ずつ（信号は送れない）
for O1 in (X, Y):
    for s in (1, -1):
        P = k3((I + s * O1) / 2, I, I)
        assert close(np.real(ghz.conj() @ P @ ghz), 0.5)

print("ch08: all checks passed")

# ---------------------------------------------------------------
# 改稿で追加：2 次元の模型（sec:08-ks-gleason）と、加法性の例（sec:08-von-neumann）
# ---------------------------------------------------------------
_rng = np.random.default_rng(8)


def sample_model(m, n_samp=2_000_000, weighted=True):
    """λ を m·λ>0 の半球に、密度 ∝ m·λ（weighted）または一様に分布させる。"""
    v = _rng.normal(size=(n_samp, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    v[v @ m < 0] *= -1  # 半球に折り返す（一様分布のまま）
    if weighted:  # 受理・棄却法で密度を m·λ に比例させる
        keep = _rng.random(n_samp) < v @ m
        v = v[keep]
    return v


m = np.array([0.0, 0.0, 1.0])  # 準備：|0>（ブロッホベクトル z）
lam_w = sample_model(m)
lam_u = sample_model(m, weighted=False)
for Th in np.radians([0, 30, 60, 90, 120, 150, 180]):
    n = np.array([np.sin(Th), 0.0, np.cos(Th)])
    pw = np.mean(lam_w @ n > 0)
    pu = np.mean(lam_u @ n > 0)
    assert abs(pw - np.cos(Th / 2) ** 2) < 3e-3, (Th, pw)
    assert abs(pu - (1 - Th / np.pi)) < 3e-3, (Th, pu)
print("2 次元の模型：密度 ∝ m·λ で cos^2(Θ/2)、一様では 1-Θ/π（ベルの模型と同じ直線）")

# 加法性：どの λ でも v(σx+σz) = √2 sign(n45·λ) は v(σx)+v(σz) ∈ {0, ±2} と異なるが、平均は一致する
n45 = np.array([1.0, 0.0, 1.0]) / np.sqrt(2)
vx = np.sign(lam_w @ np.array([1.0, 0, 0]))
vz = np.sign(lam_w @ np.array([0, 0, 1.0]))
vsum = np.sqrt(2) * np.sign(lam_w @ n45)
assert np.all(np.abs(vsum - (vx + vz)) > 0.4)
assert abs(vz.mean() - 1) < 1e-12 and abs(vx.mean()) < 3e-3 and abs(vsum.mean() - 1) < 4e-3
print(f"加法性の例（状態 |0>）：<v(σx)>={vx.mean():.3f}, <v(σz)>={vz.mean():.3f}, <v(σx+σz)>={vsum.mean():.3f}")

# (V2) の具体例：A=σz, B=I+2σz, AB=2I+σz。v(A)=±1 のとき v(B)=1+2v(A), v(AB)=2+v(A)=v(A)v(B)
for vA in (1, -1):
    vB = 1 + 2 * vA
    vAB = 2 + vA
    assert vAB == vA * vB
sz = np.diag([1.0, -1.0]); I2 = np.eye(2)
assert np.allclose(sz @ (I2 + 2 * sz), 2 * I2 + sz)

# GHZ：(XYY)(YXY)(YYX) = -XXX（演算子として）
X = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]])
k3 = lambda a, b, c: np.kron(np.kron(a, b), c)
assert np.allclose(k3(X, Y, Y) @ k3(Y, X, Y) @ k3(Y, Y, X), -k3(X, X, X))
# 2 乗が I のエルミート行列の固有値は ±1
for M in (k3(X, Y, Y), np.kron(X, Y)):
    ev = np.linalg.eigvalsh(M)
    assert np.allclose(np.abs(ev), 1)
# 文脈依存的な割り当ての例：行の文脈ではすべて +1、列の文脈では 3 列目の Z⊗Z だけ -1
rows_ctx = np.ones((3, 3)); cols_ctx = np.ones((3, 3)); cols_ctx[2, 2] = -1
assert all(np.prod(rows_ctx[r, :]) == 1 for r in range(3))
assert [np.prod(cols_ctx[:, c]) for c in range(3)] == [1, 1, -1]
print("ch08: added checks passed")

# ---------------------------------------------------------------
# 技術査読で追加：量子ビット 1 個の模型で続けて測る場合（sec:08-ks-gleason の限定）
# z を測って +1 → x を測って +1 → z を測る（第2章の実験 3）。量子力学では最後の z は ±1 が 1/2 ずつ。
# ---------------------------------------------------------------
ez, ex = np.array([0, 0, 1.0]), np.array([1.0, 0, 0])
lam0 = sample_model(ez, n_samp=400_000)  # 最初の z で +1 を得た試行（λ は z 側の半球）
# (i) 測定が λ を乱さない（値を読み出すだけ）とすると
sel = lam0[(lam0 @ ex) > 0]            # x でも +1 だった試行
p_noreset = np.mean(sel @ ez > 0)
assert p_noreset == 1.0                 # 最後の z は必ず +1：実験 3 と合わない
# (ii) 測定のたびに、得た結果に対応する状態の分布から λ を選び直すと
lam_after_x = sample_model(ex, n_samp=400_000)
p_reset = np.mean(lam_after_x @ ez > 0)
assert abs(p_reset - 0.5) < 3e-3         # 実験 3 の 1/2 を再現
print(f"続けて測る場合：λ を乱さないと {p_noreset:.3f}、選び直すと {p_reset:.3f}（量子力学は 0.5）")
