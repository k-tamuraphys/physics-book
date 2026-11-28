"""第9章「量子状態は実在か知識か — PBR 定理」の検算。

実行: python3 checks/ch09_psi_ontology.py

内容
 1. 直交しない状態 |0>, |+> の区別（射影測定で確実には区別できない／z 測定で推測すると 3/4）
 2. スペッケンズのトイモデル（6 状態の列挙、重なり、測定と擾乱、分解の非一意性、
    複製不可能性の確率論的証明、2 系の相関状態とステアリング・信号不可能性）
 3. コッヘン–シュペッカー模型（半球分布の規格化、cos^2(Θ/2) の再現を数値積分と面積公式で）
 4. PBR 定理の測定基底（正規直交性、4 通りの準備との直交、確率の表）
 5. |0> と |+> を最もよく区別する測定の方向（z 軸と x 軸の二等分線の方向では 0.5、
    ブロッホベクトルの差 n0 - n+ の方向で 0.854）
 6. 干渉を再現する古典的な場の模型（Catani ら 2023 の toy field theory。ビームスプリッターの規則を原論文の式 (13) と照合）で、
    マッハ–ツェンダー干渉計の暗い出口と、経路検出器による干渉の消失を確かめる
 7. KS 模型の分布の重なりの大きさ ω = ∫min(μ0, μ+) が、量子的な重なり 1 - sqrt(1 - |<0|+>|^2)
    = 0.293 と一致すること（識別不可能性が重なりだけで説明される）
"""
import itertools
import warnings
warnings.filterwarnings("ignore", message=".*maximum number of subdivisions.*")
import numpy as np
from scipy import integrate

rng = np.random.default_rng(9)
tol = 1e-12

k0 = np.array([1, 0], complex)
k1 = np.array([0, 1], complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
kpi = (k0 + 1j * k1) / np.sqrt(2)
kmi = (k0 - 1j * k1) / np.sqrt(2)


def prob(e, psi):
    return abs(np.vdot(e, psi)) ** 2


# ---------------------------------------------------------------- 1. |0> と |+>
assert abs(abs(np.vdot(k0, kp)) - 1 / np.sqrt(2)) < tol
# z 測定で「+1 なら |0>、-1 なら |+>」と推測したときの成功確率
p_succ_z = 0.5 * prob(k0, k0) + 0.5 * prob(k1, kp)
assert abs(p_succ_z - 0.75) < tol
# 任意の射影測定（ブロッホ球の方向 n）で確実に区別できないこと：成功確率の最大は 0.854 < 1
best = 0
for th in np.linspace(0, np.pi, 721):
    for ph in np.linspace(0, 2 * np.pi, 73):
        e0 = np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])
        e1 = np.array([np.sin(th / 2), -np.exp(1j * ph) * np.cos(th / 2)])
        best = max(best, 0.5 * prob(e0, k0) + 0.5 * prob(e1, kp))
assert abs(best - np.cos(np.pi / 8) ** 2) < 1e-5 and best < 1
print(f"[1] |<0|+>|^2 = 0.5, z 測定での推測の成功確率 = {p_succ_z}, 射影測定での最大 = {best:.4f}")

# ---------------------------------------------------------------- 2. トイモデル
ONTIC = (1, 2, 3, 4)
pairs = [frozenset(p) for p in itertools.combinations(ONTIC, 2)]
assert len(pairs) == 6
toy = {  # Spekkens 2007 の対応（規約）
    "0": frozenset({1, 2}), "1": frozenset({3, 4}),
    "+": frozenset({1, 3}), "-": frozenset({2, 4}),
    "+i": frozenset({2, 3}), "-i": frozenset({1, 4}),
}
assert set(toy.values()) == set(pairs)
qstate = {"0": k0, "1": k1, "+": kp, "-": km, "+i": kpi, "-i": kmi}
measurements = {"z": ("0", "1"), "x": ("+", "-"), "y": ("+i", "-i")}


def toy_prob(prep, outcome):
    """一様分布 prep（集合）で、結果 outcome（集合）が出る確率。"""
    return len(prep & outcome) / len(prep)


# 量子の 6 状態どうしの確率（0, 1/2, 1）とトイモデルの確率が一致する
for a, b in itertools.product(toy, toy):
    assert abs(toy_prob(toy[a], toy[b]) - prob(qstate[b], qstate[a])) < tol
# 重なり：同じ測定の 2 結果は重ならない（直交）、それ以外は 1 つ共有（直交しない）
for a, b in itertools.combinations(toy, 2):
    same_meas = any({a, b} == set(v) for v in measurements.values())
    assert len(toy[a] & toy[b]) == (0 if same_meas else 1)
# 測定と擾乱：1∨3（|+>）に z 測定→結果 1∨2 なら、存在的状態は 1 か 2 に一様に再分配
#   続けて x 測定すると 1/2 ずつ（第2章の実験 3 と同じ）
p = {1: 0.5, 3: 0.5}  # 1∨3
out12 = sum(p.get(l, 0) for l in (1, 2))
assert abs(out12 - 0.5) < tol
post = {1: 0.5, 2: 0.5}  # 撹乱後（恒等か 1↔2 の入れ替えを 1/2 ずつ）
px = sum(post.get(l, 0) for l in (1, 3))
assert abs(px - 0.5) < tol
# 擾乱がないと：1∨3 に z（結果 1∨2）→ 存在的状態は 1 と確定 → 知識均衡原理に反する
assert toy["+"] & toy["0"] == {1}
# 分解の非一意性：完全な無知 1∨2∨3∨4 は 3 通りの等確率混合で書ける
for m in measurements.values():
    dist = np.zeros(4)
    for s in m:
        for l in toy[s]:
            dist[l - 1] += 0.5 / 2
    assert np.allclose(dist, 0.25)
# トイモデルでの |0>/|+> の推測：z 測定で 3/4（量子の z 測定と同じ、最適値 0.854 には届かない）
succ = 0.5 * toy_prob(toy["0"], toy["0"]) + 0.5 * toy_prob(toy["+"], toy["1"])
assert abs(succ - 0.75) < tol

# 複製不可能性：存在的状態 l ごとに出力分布 D_l（2 系の存在的状態 16 個の上の確率分布）を出す
# どんな装置でも、1∨2 と 1∨3 の両方を複製することはできない。
# 条件：(D_1 + D_2)/2 = 一様({1,2}^2)、(D_1 + D_3)/2 = 一様({1,3}^2)、D_l >= 0
def uniform(S):
    v = np.zeros((4, 4))
    for i, j in itertools.product(S, S):
        v[i - 1, j - 1] = 1 / len(S) ** 2
    return v


U12, U13 = uniform({1, 2}), uniform({1, 3})
# D_1 の台は {1,2}^2 と {1,3}^2 の共通部分 = {(1,1)} に限られる → D_1 = δ_(1,1)
supp = (U12 > 0) & (U13 > 0)
assert supp.sum() == 1 and supp[0, 0]
D1 = np.zeros((4, 4)); D1[0, 0] = 1
D2 = 2 * U12 - D1
assert D2[0, 0] < 0  # = 2*(1/4) - 1 = -1/2 : 確率が負になり矛盾
assert abs(D2[0, 0] + 0.5) < tol
# 線形計画でも実行不可能であることを確認
from scipy.optimize import linprog
nvar = 4 * 16  # D_l (l=1..4) の 16 成分
A_eq, b_eq = [], []
for target, (la, lb) in ((U12, (1, 2)), (U13, (1, 3))):
    for idx in range(16):
        row = np.zeros(nvar)
        row[(la - 1) * 16 + idx] = 0.5
        row[(lb - 1) * 16 + idx] = 0.5
        A_eq.append(row); b_eq.append(target.flatten()[idx])
for l in range(4):
    row = np.zeros(nvar); row[l * 16:(l + 1) * 16] = 1
    A_eq.append(row); b_eq.append(1)
res = linprog(np.zeros(nvar), A_eq=np.array(A_eq), b_eq=np.array(b_eq), bounds=[(0, None)] * nvar)
assert res.status == 2  # infeasible
# 一方、直交する 1∨2 と 3∨4 は複製できる（D_l = l を含む組の一様分布）
U34 = uniform({3, 4})
D = {1: 2 * U12 / 2, 2: U12, 3: U34, 4: U34}
assert np.allclose((D[1] + D[2]) / 2, U12) and np.allclose((D[3] + D[4]) / 2, U34)

# 2 系の相関状態 (1·1)∨(2·2)∨(3·3)∨(4·4)（|Φ+> の類似物）
joint = np.eye(4) / 4
assert np.allclose(joint.sum(1), 0.25) and np.allclose(joint.sum(0), 0.25)  # 部分は完全な無知
for name, (s, t) in measurements.items():
    # アリスの結果 s が出たときのボブの条件付き分布
    for res_ in (s, t):
        pa = sum(joint[l - 1, :].sum() for l in toy[res_])
        cond = sum(joint[l - 1, :] for l in toy[res_]) / pa
        assert abs(pa - 0.5) < tol
        assert np.allclose(cond, [0.5 if (l + 1) in toy[res_] else 0 for l in range(4)])  # ボブも同じ対
    # 結果を問わない平均はボブの周辺分布に戻る（信号不可能性）
    avg = sum(sum(joint[l - 1, :] for l in toy[r]) for r in (s, t))
    assert np.allclose(avg, 0.25)
print("[2] トイモデル：6 状態の確率・重なり・擾乱・分解・複製不可能性（LP 実行不可能）・相関状態 OK")

# ---------------------------------------------------------------- 3. KS 模型
def ks_prob(Theta):
    """n = z, m = (sinΘ, 0, cosΘ)。射影座標 (x, y) で (1/π)∫ Θ(m·λ) dx dy。"""
    st, ct = np.sin(Theta), np.cos(Theta)

    def inner(y):
        r = np.sqrt(max(1 - y * y, 0))
        # 被積分関数は x の範囲 [-r, r] で m·λ > 0 となる部分の長さ
        if ct >= 0:
            lo = -ct * r  # x > -cosΘ√(1-y^2)
            return r - lo
        else:
            lo = abs(ct) * r  # x > |cosΘ|√(1-y^2)
            return r - lo

    val, _ = integrate.quad(inner, -1, 1)
    return val / np.pi


def ks_prob_mc(n, m, N=2000000):
    """球面上の一様サンプルで (1/π)∫ (n·λ)Θ(n·λ)Θ(m·λ) dΩ を評価。"""
    v = rng.normal(size=(N, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    w = (v @ n) * (v @ n > 0) * (v @ m > 0)
    return 4 * np.pi * w.mean() / np.pi


def ks_prob_sph(Theta):
    """球座標での 2 重積分（被積分関数は (1/π) cosθ sinθ）。"""
    m = np.array([np.sin(Theta), 0, np.cos(Theta)])
    f = lambda ph, th: (np.cos(th) * np.sin(th) / np.pi) * (
        (m @ np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])) > 0)
    val, _ = integrate.dblquad(f, 0, np.pi / 2, 0, 2 * np.pi, epsabs=1e-7)
    return val


# 規格化
norm, _ = integrate.dblquad(lambda ph, th: np.cos(th) * np.sin(th) / np.pi, 0, np.pi / 2, 0, 2 * np.pi)
assert abs(norm - 1) < 1e-10
for deg in (0, 30, 45, 60, 90, 120, 135, 150, 180):
    T = np.radians(deg)
    exact = np.cos(T / 2) ** 2
    assert abs(ks_prob(T) - exact) < 1e-9, deg
    assert abs(ks_prob_sph(T) - exact) < 2e-3, deg
    n = np.array([0, 0, 1.0]); m = np.array([np.sin(T), 0, np.cos(T)])
    mc = ks_prob_mc(n, m); assert abs(mc - exact) < 4e-3, (deg, mc)
# 除外領域の面積 (π/2)(1 - |cosΘ|)
for deg in (20, 70, 110, 160):
    T = np.radians(deg)
    area, _ = integrate.quad(lambda y: (1 - abs(np.cos(T))) * np.sqrt(1 - y * y), -1, 1)
    assert abs(area - np.pi / 2 * (1 - abs(np.cos(T)))) < 1e-10
# |0>（n=z）と |+>（n=x）の重なり領域（z>0 かつ x>0）の重み：どちらの分布でも 1/2
w0 = ks_prob(np.pi / 2)
assert abs(w0 - 0.5) < 1e-9
print("[3] KS 模型：規格化 1、Pr(+1) = cos^2(Θ/2)（3 通りの積分で一致）、重なりの重み 1/2")

# ---------------------------------------------------------------- 4. PBR
def kron(a, b):
    return np.kron(a, b)


xi = [
    (kron(k0, k1) + kron(k1, k0)) / np.sqrt(2),
    (kron(k0, km) + kron(k1, kp)) / np.sqrt(2),
    (kron(kp, k1) + kron(km, k0)) / np.sqrt(2),
    (kron(kp, km) + kron(km, kp)) / np.sqrt(2),
]
# 成分表示
expect = [np.array([0, 1, 1, 0]) / np.sqrt(2), np.array([1, -1, 1, 1]) / 2,
          np.array([1, 1, -1, 1]) / 2, np.array([1, 0, 0, -1]) / np.sqrt(2)]
for v, e in zip(xi, expect):
    assert np.allclose(v, e)
G = np.array([[np.vdot(a, b) for b in xi] for a in xi])
assert np.allclose(G, np.eye(4))  # 正規直交基底
preps = [kron(k0, k0), kron(k0, kp), kron(kp, k0), kron(kp, kp)]
P = np.array([[prob(x, p) for x in xi] for p in preps])
assert np.allclose(np.diag(P), 0)  # 準備 j では結果 j の確率が 0
assert np.allclose(P.sum(1), 1)
print("[4] PBR 基底は正規直交。確率の表（行：準備 00,0+,+0,++／列：結果 1..4）")
print(np.round(P, 4))
# 各基底ベクトルは最大にエンタングルしている（縮約が I/2）
for v in xi:
    C = v.reshape(2, 2)
    assert np.allclose(C @ C.conj().T, np.eye(2) / 2)
# 重なりの確率 q を仮定すると、4 通りの準備すべてで (λ1, λ2) が重なり領域に入る確率 q^2 > 0
q = 0.5  # 例：KS 模型の値
assert q * q > 0
# 一般の場合の条件 2^(1/n) - 1 <= tan(θ/2)：|<ψ0|ψ1>| = cos θ
for n_sys, theta_min in ((1, 2 * np.arctan(1)), (2, 2 * np.arctan(2 ** 0.5 - 1))):
    assert abs(theta_min - (np.pi / 2 if n_sys == 1 else np.pi / 4)) < 1e-12
# n = 2 で扱えるのは θ >= π/4、すなわち |<ψ0|ψ1>| = cos θ <= 1/√2（|0>, |+> がちょうど境界）
assert abs(np.cos(np.pi / 4) - abs(np.vdot(k0, kp))) < tol
print("[4] 一般の場合：n = 2 で |<ψ0|ψ1>| <= 1/√2 の組を扱える（|0>,|+> は境界）")

# ---------------------------------------------------------------- 5. 最適な測定の方向
def succ_dir(m):
    """方向 m のスピンを測り、+1 なら |0>、-1 なら |+> と答えるときの成功確率。
    P = 1/2 (1 + (n0 - n+)·m / 2)（第10章の式）を、ベクトルを直接使って計算する。"""
    m = np.asarray(m, float); m = m / np.linalg.norm(m)
    th = np.arccos(np.clip(m[2], -1, 1)); ph = np.arctan2(m[1], m[0])
    up = np.array([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)])
    dn = np.array([np.sin(th / 2), -np.exp(1j * ph) * np.cos(th / 2)])
    return 0.5 * prob(up, k0) + 0.5 * prob(dn, kp)


n0 = np.array([0, 0, 1.]); npl = np.array([1., 0, 0])
assert abs(succ_dir(n0) - 0.75) < tol                       # z 測定
assert abs(succ_dir(n0 + npl) - 0.5) < 1e-12               # z と x の二等分線：区別に役立たない
assert abs(succ_dir(n0 - npl) - np.cos(np.pi / 8) ** 2) < 1e-12   # 差の方向：0.854
for m in rng.normal(size=(2000, 3)):
    assert succ_dir(m) <= np.cos(np.pi / 8) ** 2 + 1e-12
    assert abs(succ_dir(m) - 0.5 * (1 + 0.5 * np.dot(n0 - npl, m / np.linalg.norm(m)))) < 1e-12
print(f"[5] 方向 (z+x)/√2 で {succ_dir(n0 + npl):.3f}、方向 (z-x)/√2 で {succ_dir(n0 - npl):.4f}")

# ---------------------------------------------------------------- 6. 干渉の古典的な模型
# 経路 L, R の各モードが、占有数 N ∈ {0,1} と位相 Φ ∈ {0,1}（1 は π のずれ）を常に持つ。
# 存在的状態 = (N_L, Φ_L, N_R, Φ_R)。入射直後は N_L = 1, N_R = 0 が分かっていて、位相は一様。
# ビームスプリッター：N_L と (Φ_L ⊕ Φ_R) を入れ替え、Φ_R と N_L ⊕ N_R は保つ（Catani ら 2023）。
def bs(st):
    NL, FL, NR, FR = st
    a, b, c, d = NL, FL ^ FR, FR, NL ^ NR
    a, b = b, a
    NL2 = a; FR2 = c; FL2 = b ^ c; NR2 = d ^ a
    return (NL2, FL2, NR2, FR2)


def phase_L(st):  # 経路 L に π の位相板
    NL, FL, NR, FR = st
    return (NL, FL ^ 1, NR, FR)


def detect_R(st):  # 経路 R の経路検出器：N_R を読み、Φ_R を確率 1/2 で反転（2 通りを返す）
    NL, FL, NR, FR = st
    return [(NL, FL, NR, FR), (NL, FL, NR, FR ^ 1)]


# 「入れ替え規則」から作った bs が、Catani ら 2023 の式 (13) の明示的な形
#   N_L' = Φ_L ⊕ Φ_R, N_R' = N_L ⊕ N_R ⊕ Φ_L ⊕ Φ_R, Φ_L' = N_L ⊕ Φ_R, Φ_R' = Φ_R
# と 16 通りすべてで一致することを確かめる（言い換えの誤りがないことの独立な確認）
for NL, FL, NR, FR in itertools.product((0, 1), repeat=4):
    assert bs((NL, FL, NR, FR)) == (FL ^ FR, NL ^ FR, NL ^ NR ^ FL ^ FR, FR)

init = [(1, fl, 0, fr) for fl in (0, 1) for fr in (0, 1)]   # 4 通りが 1/4 ずつ
# 状態の対応が 1 対 1（ビームスプリッターは可逆）
assert len({bs(s) for s in itertools.product((0, 1), repeat=4)}) == 16


def run(shift=False, detector=False):
    dist = {}
    for s in init:
        branches = [(bs(s), 0.25)]
        if shift:
            branches = [(phase_L(t), w) for t, w in branches]
        if detector:
            branches = [(u, w / 2) for t, w in branches for u in detect_R(t)]
        for t, w in branches:
            out = bs(t)
            dist[out[0]] = dist.get(out[0], 0) + w   # 出力モード L に光子があるか
    return dist.get(1, 0)


# 最初のビームスプリッターの後：どちらの経路にあるかは 1/2 ずつ、相対位相は確実に 1
after1 = [bs(s) for s in init]
assert sum(t[0] for t in after1) == 2 and all(t[1] ^ t[3] == 1 for t in after1)
assert run() == 1.0                    # 位相 0：光子は必ず一方の出口（他方は暗い）
assert run(shift=True) == 0.0          # 位相 π：暗い出口が入れ替わる
assert run(detector=True) == 0.5       # 経路検出器：干渉が消えて 1/2 ずつ
# 暗い出口が決まるのは相対位相 Φ_L ⊕ Φ_R による。光子のいない経路の位相も効いている
print("[6] 古典的な場の模型：位相 0 で出口 L に確率 1、位相 π で 0、経路検出器ありで 1/2")

# ---------------------------------------------------------------- 7. KS 模型の重なりの大きさ
# 球面の極座標で ∫ min(μ_n, μ_n') dλ を数値積分し、1 - sqrt(1 - cos^2(Θ/2)) = 1 - sin(Θ/2) と比べる
def ks_overlap(Theta):
    n2 = np.array([np.sin(Theta), 0, np.cos(Theta)])
    def f(ph, th):
        l = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
        return min(max(l[2], 0), max(l @ n2, 0)) / np.pi * np.sin(th)
    return integrate.dblquad(f, 0, np.pi / 2, 0, 2 * np.pi, epsabs=1e-7)[0]


for Th in (np.pi / 2, np.pi / 3):
    w = ks_overlap(Th)
    assert abs(w - (1 - np.sin(Th / 2))) < 1e-4
w0p = ks_overlap(np.pi / 2)
assert abs(w0p - (1 - 1 / np.sqrt(2))) < 1e-4 and abs(w0p / 2 - (1 - np.cos(np.pi / 8) ** 2)) < 1e-4
print(f"[7] KS 模型の重なり ω(|0>,|+>) = {w0p:.4f} = 1 - 1/√2、失敗確率 ω/2 = {w0p/2:.4f} = 1 - 0.854")
print("ch09: all checks passed")
