"""第2章「素朴な古典的説明が行き詰まる実験」の検算。

実行: python3 checks/ch02_experiments.py

本章は量子力学の形式を使わないので、ここで確かめるのは
(1) 素朴な古典的説明が予言する値（本文の計算）、
(2) 実験事実として本文に書く値（量子力学の予言と一致することを、念のため行列計算で確認する。
    この計算そのものは第3章で導入する）、
(3) 外村らの実験と SG 実験の数値の見積もり、
である。
"""
import numpy as np

rng = np.random.default_rng(2)

# ====================================================================
# (1) シュテルン–ゲルラッハ：素朴な説明 A（各原子が z 成分と x 成分の値をともに持つ）
# 原子の型を (z, x) ∈ {±1}^2 とする。実験 2 の事実から、z=+1 の原子のうち
# x=+1 と x=-1 は半分ずつ。装置は値を読んで選り分けるだけで値を変えない。
N = 200_000
z = rng.choice([1, -1], size=N)
x = rng.choice([1, -1], size=N)
# 実験 1：SGz の + 出口 → SGz
sel = z == 1
assert np.mean(z[sel] == 1) == 1.0  # 100% が +（事実と一致）
# 実験 2：SGz の + 出口 → SGx
frac_x_plus = np.mean(x[sel] == 1)
assert abs(frac_x_plus - 0.5) < 0.01  # 50%（事実と一致：そうなるように型の割合を選んだ）
# 実験 3：SGz+ → SGx+ → SGz
sel3 = (z == 1) & (x == 1)
assert np.mean(z[sel3] == 1) == 1.0  # 説明 A の予言は 100% が +。事実は 50% → 矛盾

# 説明 B：SGx を通ると z の値がランダムに置き換わる（確率 1/2 ずつ）
z_after = np.where(sel3, rng.choice([1, -1], size=N), z)
assert abs(np.mean(z_after[sel3] == 1) - 0.5) < 0.01  # 50%（事実と一致）
# 実験 4：SGx を通過させるが出口を区別せずに再合流 → SGz
# 説明 B の予言：SGx を通っただけで z は乱されるので 50%。事実は 100%。
z_after4 = np.where(sel, rng.choice([1, -1], size=N), z)
assert abs(np.mean(z_after4[sel] == 1) - 0.5) < 0.01

# 古典的な磁気モーメント：向きが等方的にばらつくと μ_z/μ = cosθ は [-1,1] で一様
u = rng.normal(size=(N, 3))
u /= np.linalg.norm(u, axis=1, keepdims=True)
hist, _ = np.histogram(u[:, 2], bins=10, range=(-1, 1), density=True)
assert np.allclose(hist, 0.5, atol=0.02)  # 一様分布の密度 1/2 → スクリーン上に連続な帯

# ====================================================================
# (2) 実験事実を量子力学で確認（第3章の計算の先取り。本文では使わない）
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
pr = lambda e, psi: abs(np.vdot(e, psi)) ** 2  # noqa: E731
assert np.isclose(pr(k0, k0), 1.0)  # 実験 1
assert np.isclose(pr(kp, k0), 0.5)  # 実験 2
assert np.isclose(pr(k0, kp), 0.5) and np.isclose(pr(k1, kp), 0.5)  # 実験 3
# 実験 4：理想的な再合流は恒等変換と同じ → k0 のまま → 100% +
psi4 = kp * np.vdot(kp, k0) + km * np.vdot(km, k0)
assert np.isclose(pr(k0, psi4), 1.0)

# マッハ–ツェンダー：BS = (1/√2)[[1, i],[i, 1]]、位相板は下の経路に e^{iφ}
BS = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)


def mz(phi, block_lower=False):
    psi = BS @ np.array([1, 0], dtype=complex)  # 成分 0 = 上の経路, 1 = 下の経路
    psi = np.diag([1, np.exp(1j * phi)]) @ psi
    lost = 0.0
    if block_lower:
        lost = abs(psi[1]) ** 2
        psi = np.array([psi[0], 0])
    out = BS @ psi
    # 出力ポートの番号付け：位相 0 のとき全部が来る側を D0 と呼ぶ
    return abs(out[1]) ** 2, abs(out[0]) ** 2, lost


d0, d1, _ = mz(0.0)
assert np.isclose(d0, 1.0) and np.isclose(d1, 0.0)  # 100% が D0
for phi in np.linspace(0, 2 * np.pi, 13):
    d0, d1, _ = mz(phi)
    assert np.isclose(d0, np.cos(phi / 2) ** 2)
    assert np.isclose(d0 + d1, 1.0)
d0, d1, lost = mz(0.0, block_lower=True)
assert np.isclose(d0, 0.25) and np.isclose(d1, 0.25) and np.isclose(lost, 0.5)
# 本文の数値例
assert np.isclose(np.cos(np.pi / 4) ** 2, 0.5)  # φ = π/2
assert np.isclose(np.cos(np.pi / 3) ** 2, 0.25)  # φ = 2π/3
assert np.isclose(np.cos(np.pi / 2) ** 2, 0.0)  # φ = π

# 素朴な説明（各光子はどちらか一方の経路を通る）：
# どの経路を通った光子も、2 枚目の BS で 50/50 に分かれる（BS 1 枚の実験事実）。
# 上を通る割合を w とすると Pr(D0) = w·1/2 + (1-w)·1/2 = 1/2 で、w にも φ にもよらない。
for w in np.linspace(0, 1, 11):
    assert np.isclose(w * 0.5 + (1 - w) * 0.5, 0.5)
# 片方を塞ぐと：半分が吸収され、残り半分が 2 枚目の BS で 50/50 → 25%, 25%
assert np.isclose(0.5 * 0.5, 0.25)

# 経路検出器を置いた場合（経路情報が残る）：確率の和になる → 50/50
psi = BS @ np.array([1, 0], dtype=complex)
p_up, p_low = abs(psi) ** 2
d0_which = p_up * abs((BS @ [1, 0])[1]) ** 2 + p_low * abs((BS @ [0, 1])[1]) ** 2
assert np.isclose(d0_which, 0.5)

# ====================================================================
# (3) 外村らの実験の見積もり（数値の出典：日立製作所の解説ページ）
me_c2 = 510.999e3  # eV
V = 50e3  # 加速電圧 50 kV
gamma = 1 + V / me_c2
beta = np.sqrt(1 - 1 / gamma**2)
assert abs(beta - 0.413) < 0.002  # 光速の約 40%（解説の「約40%」「毎秒12万km」と整合）
c = 2.998e8
v = beta * c
assert abs(v - 1.24e8) < 0.01e8
L = 1.0  # 装置の長さ 1 m
t_transit = L / v
assert 7.5e-9 < t_transit < 8.5e-9  # 約 1 億分の 1 秒
rate = 10.0  # 毎秒 10 個
mean_in_apparatus = rate * t_transit
assert mean_in_apparatus < 1e-7  # 装置内の平均個数はおよそ 10^-7 個
spacing = v / rate
assert abs(spacing - 1.24e7) < 0.01e7  # 平均の間隔 約 1.2×10^4 km
# 20 分で到着する電子の数の目安
assert np.isclose(rate * 20 * 60, 12000)

# 蓄積のシミュレーション（図 fig-02-buildup と同じ分布）：
# 強度 I(x) ∝ cos^2(π x / s) × 包絡線。点の数 N = 10,100,1000,10000
def intensity(xx, s=1.0, w=4.0):
    return np.cos(np.pi * xx / s) ** 2 * np.exp(-(xx / w) ** 2)


xs = np.linspace(-8, 8, 4001)
I = intensity(xs)
I /= np.trapezoid(I, xs) if hasattr(np, "trapezoid") else np.trapz(I, xs)
# 縞の明るい所と暗い所の比：暗い所（x = ±0.5）では強度 0
assert intensity(0.5) < 1e-12 and np.isclose(intensity(0.0), 1.0)

# ディラック定数
h = 6.62607015e-34
hbar = h / (2 * np.pi)
assert np.isclose(hbar, 1.054571817e-34)

# 原子質量単位（ダルトン）
Da = 1.66053906660e-27
assert np.isclose(720 * Da, 1.196e-24, rtol=1e-3)  # C60
assert np.isclose(25000 * Da, 4.15e-23, rtol=1e-3)

# ---- 改稿で追加した本文の数値
# 毎秒 1,000 個（外村 2003 の上限）でも、装置内に 2 個目が入る確率は約 1e-5
assert abs(1000 * 8.1e-9 - 8.1e-6) < 1e-7
# 実数の振幅 ±1/2 による MZ の数字：100/0、25/25、50/50
a = 0.5
assert np.isclose((a + a) ** 2, 1) and np.isclose((a - a) ** 2, 0)
assert np.isclose(a**2, 0.25) and np.isclose(a**2 + a**2, 0.5)
# 位相を入れると |1/2 + e^{iφ}/2|^2 = cos^2(φ/2)（次章の結果）
for ph in np.linspace(0, 2 * np.pi, 13):
    assert np.isclose(abs(0.5 + 0.5 * np.exp(1j * ph)) ** 2, np.cos(ph / 2) ** 2)
# SG の対照実験：SGz+ → SGx の − を塞ぐ → 逆向きの磁石（スピンは変えない）→ SGz で 50%
ket0 = np.array([1, 0], complex)
ketp = np.array([1, 1], complex) / np.sqrt(2)
amp_p = np.vdot(ketp, ket0)                         # + 出口に行く振幅
state = amp_p * ketp / abs(amp_p)                    # + 出口から出た原子のスピン
assert np.isclose(abs(np.vdot(ket0, state)) ** 2, 0.5)
# 実験 4（両方を通して記録を残さず合流）：恒等変換なので SGz で 100%
assert np.isclose(abs(np.vdot(ket0, ket0)) ** 2, 1.0)
# 図 fig-02-slit-sum：片側の分布 P_L, P_R（中心 ±1、幅 3）、暗い縞 y=0.5
PL = np.exp(-((0.5 + 1) / 3) ** 2)
PR = np.exp(-((0.5 - 1) / 3) ** 2)
naive = (PL + PR) / 2
both = (PL + PR + 2 * np.sqrt(PL * PR) * np.cos(2 * np.pi * 0.5)) / 2
assert naive > 0.8 and both < 0.01

print("ch02: all checks passed")
