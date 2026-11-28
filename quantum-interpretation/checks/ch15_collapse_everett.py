"""第15章「実在論的な解釈」の検算（2）：多世界解釈の確率の例と、GRW 理論。

実行: python3 checks/ch15_collapse_everett.py
"""
import numpy as np
from math import comb, log10

# ---------------------------------------------------------------------------
# 1. 多世界解釈：分岐の数え上げとボルンの規則
# ---------------------------------------------------------------------------
pa, pb = 1 / 3, 2 / 3
assert np.isclose(pa + pb, 1)
# N 回くり返すと分岐は 2^N 本。結果 0 が k 回の分岐は C(N,k) 本、各重み pa^k pb^(N-k)
N = 100
counts = np.array([comb(N, k) for k in range(N + 1)], dtype=float)
weights = np.array([comb(N, k) * pa**k * pb ** (N - k) for k in range(N + 1)])
assert np.isclose(weights.sum(), 1.0)
assert np.isclose(counts.sum(), 2.0**N)
k = np.arange(N + 1)
near_third = (k >= 29) & (k <= 38)  # 頻度 0.29〜0.38（整数で範囲を指定し、浮動小数点の端の誤差を避ける）
near_half = (k >= 45) & (k <= 55)  # 頻度 0.45〜0.55
frac_branches_third = counts[near_third].sum() / 2.0**N
weight_third = weights[near_third].sum()
frac_branches_half = counts[near_half].sum() / 2.0**N
weight_half = weights[near_half].sum()
print(f"N=100: 頻度 1/3±0.05 の分岐の本数の割合 {frac_branches_third:.2e}, 重みの合計 {weight_third:.3f}")
print(f"N=100: 頻度 1/2±0.05 の分岐の本数の割合 {frac_branches_half:.3f}, 重みの合計 {weight_half:.2e}")
# 本文に書く値（丸め）：本数では約 1%、重みでは約 71%。頻度 1/2 付近は本数で約 73%、重みで約 1%
assert abs(frac_branches_third - 0.0105) < 0.0005, frac_branches_third
assert abs(weight_third - 0.711) < 0.001, weight_third
assert abs(frac_branches_half - 0.729) < 0.001, frac_branches_half
assert abs(weight_half - 0.0100) < 0.0005, weight_half
assert near_third.sum() == 10 and k[near_third][0] == 29 and k[near_third][-1] == 38

# ---------------------------------------------------------------------------
# 2. GRW の時間スケール
# ---------------------------------------------------------------------------
lam = 1e-16  # s^-1（GRW の原案）
rC = 1e-7  # m
year = 365.25 * 24 * 3600
t1 = 1 / lam
print(f"1 粒子の平均待ち時間 {t1:.1e} s = {t1/year:.2e} 年")
assert np.isclose(t1 / year, 3.17e8, rtol=0.01)
for Nn, label in [(1, "1 個"), (720, "C60"), (2.5e4, "25 kDa"), (1.7e5, "170 kDa"), (1e23, "指針")]:
    print(f"  N={Nn:.1e} ({label}): 平均待ち時間 {1/(Nn*lam):.2e} s")
assert np.isclose(1 / (1e23 * lam), 1e-7)
assert np.isclose(1 / (720 * lam) / year, 4.4e5, rtol=0.01)
assert np.isclose(1 / (1.7e5 * lam) / year, 1.9e3, rtol=0.05)
# 時間 t の間に一度も局在化が起きない確率 exp(-N lam t)
assert np.isclose(np.exp(-1e23 * lam * 1e-6), np.exp(-10))
assert np.exp(-1e23 * lam * 1e-6) < 5e-5
# 1 個の粒子が 1 秒の干渉実験の間に局在化する確率 ~ 1e-16
assert np.isclose(1 - np.exp(-lam * 1.0), 1e-16, rtol=1e-6)
# 170 kDa が 10 ms の間に局在化する確率
assert np.isclose(1 - np.exp(-1.7e5 * lam * 1e-2), 1.7e-13, rtol=1e-3)

# ---------------------------------------------------------------------------
# 3. 局在化演算子と 1 粒子・2 粒子の計算（1 次元、単位 r_C = 1）
#    L_c(x) = (pi r^2)^(-1/4) exp(-(x-c)^2/(2 r^2)),  ∫ L_c(x)^2 dc = 1
# ---------------------------------------------------------------------------
r = 1.0
x = np.linspace(-30, 30, 6001)
dx = x[1] - x[0]
L = lambda xx, c: (np.pi * r**2) ** -0.25 * np.exp(-(xx - c) ** 2 / (2 * r**2))
cs = np.linspace(-30, 30, 6001)
dc = cs[1] - cs[0]
# ∫ L_c(x)^2 dc = 1（どの x でも）
for xv in [-3.0, 0.0, 2.2]:
    assert np.isclose(np.sum(L(xv, cs) ** 2) * dc, 1.0, atol=1e-8)

w, D = 0.2, 10.0  # 波束の幅 w << r_C << 間隔 D
a, b = -D / 2, D / 2
phi = lambda xx, c: (2 * np.pi * w**2) ** -0.25 * np.exp(-(xx - c) ** 2 / (4 * w**2))
al, be = np.sqrt(0.7), np.sqrt(0.3)
psi1 = al * phi(x, a) + be * phi(x, b)
assert np.isclose(np.sum(abs(psi1) ** 2) * dx, 1.0, atol=1e-8)
# 中心 c の確率密度 p(c) = ||L_c psi||^2 ≈ |alpha|^2 G(c-a) + |beta|^2 G(c-b)
pc = np.array([np.sum(abs(L(x, c) * psi1) ** 2) * dx for c in cs])
assert np.isclose(np.sum(pc) * dc, 1.0, atol=1e-6)
assert np.isclose(np.sum(pc[cs < 0]) * dc, 0.7, atol=1e-6)
# 幅つきの正確な形：G は分散 (r^2 + 2 w^2)/2 の正規分布（w→0 で r^2/2）
var = (r**2 + 2 * w**2) / 2
G = lambda u: np.exp(-u**2 / (2 * var)) / np.sqrt(2 * np.pi * var)
assert np.allclose(pc, 0.7 * G(cs - a) + 0.3 * G(cs - b), atol=1e-6)
# c = a で局在化した後、b の成分の振幅比
c = a
after = L(x, c) * psi1
amp_b = np.sum(after[x > 0] * phi(x[x > 0], b)) * dx
amp_a = np.sum(after[x < 0] * phi(x[x < 0], a)) * dx
ratio = amp_b / amp_a
approx = (be / al) * np.exp(-D**2 / (2 * r**2))  # w → 0 の近似
exact_factor = np.exp(-(D**2) / (2 * (r**2 + 2 * w**2)))  # 幅を含めた正確な因子
assert np.isclose(ratio, (be / al) * exact_factor, rtol=1e-3)
assert ratio < 1e-9 and approx < 1e-10
print(f"D=10 r_C: 局在化後の振幅比 {ratio:.2e}（近似 e^(-D^2/2r^2) β/α = {approx:.2e}）")
# 本文：D = 10 r_C で e^{-50} ≈ 2e-22
assert np.isclose(np.exp(-50), 1.9e-22, rtol=0.02)

# 2 粒子：Psi = alpha phi_a(x1)phi_a(x2) + beta phi_b(x1)phi_b(x2)
X1, X2 = np.meshgrid(x[::5], x[::5], indexing="ij")
dx2 = (x[5] - x[0]) ** 2
Psi = al * phi(X1, a) * phi(X2, a) + be * phi(X1, b) * phi(X2, b)
assert np.isclose(np.sum(abs(Psi) ** 2) * dx2, 1.0, atol=1e-4)
after2 = L(X1, a) * Psi  # 粒子 1 だけが c=a で局在化
after2 /= np.sqrt(np.sum(abs(after2) ** 2) * dx2)
# 粒子 2 の周辺分布が a の近くに集中する（粒子 2 は叩かれていない）
p2 = np.sum(abs(after2) ** 2, axis=0) * (x[5] - x[0])
assert np.sum(p2[x[::5] > 0]) * (x[5] - x[0]) < 1e-12
# 積状態（粒子 1 だけが重ね合わせ、粒子 2 は a に局在）では、粒子 2 を叩いても粒子 1 は変わらない
Psi_prod = (al * phi(X1, a) + be * phi(X1, b)) * phi(X2, a)
after_p = L(X2, a) * Psi_prod
after_p /= np.sqrt(np.sum(abs(after_p) ** 2) * dx2)
p1 = np.sum(abs(after_p) ** 2, axis=1) * (x[5] - x[0])
assert np.isclose(np.sum(p1[x[::5] > 0]) * (x[5] - x[0]), 0.3, atol=1e-4)

# ---------------------------------------------------------------------------
# 4. 実験的制約（r_C = 1e-7 m での白色雑音・質量比例の CSL の λ の上限）
#    Majorana 実験（Arnquist et al. 2022）：λ/r_C^2 < 0.494（原子核の可干渉な放射を含める）、
#    < 17.4 s^-1 m^-2（ほぼ自由な電子だけ）。残りは Carlesso et al. 2022 の本文と表 1。
# ---------------------------------------------------------------------------
rC = 1e-7
maj_nuc, maj_el = 0.494 * rC**2, 17.4 * rC**2
assert np.isclose(maj_nuc, 4.94e-15) and np.isclose(maj_el, 1.74e-13)
bounds = {"X線（Majorana、原子核）": maj_nuc, "X線（Majorana、電子）": maj_el, "X線（グランサッソ）": 5.2e-13,
          "固体の加熱": 3.3e-11, "海王星": 6.6e-11, "カンチレバー": 2.0e-10,
          "LISA Pathfinder": 3.8e-9, "冷却原子": 5.1e-8, "中性子星": 9.4e-7, "物質波干渉": 1e-7}
best = min(bounds.values())
assert best == maj_nuc
print(f"最も強い上限 {best:.1e}、GRW の原案との比 {best/lam:.1e}（{log10(best/lam):.1f} 桁）")
assert 1.6 < log10(best / lam) < 1.8  # 約 1.7 桁（約 50 倍）
assert 45 < best / lam < 55
assert 3.1 < log10(maj_el / lam) < 3.3  # 電子だけの仮定では約 3.2 桁
# Majorana と同じ仮定（原子核を含める）での以前の最良値 5.2e-13 からの改善は約 105 倍（論文の記述と整合）
assert 100 < 5.2e-13 / maj_nuc < 110
adler = 4e-8
assert adler > 2.0e-10  # Adler の値はカンチレバーの上限だけでも排除
# Majorana の DP 模型の下限 R0 > 2.54e-10 m（Donadi 2021 の 0.54e-10 m を更新）
assert 2.54e-10 > 0.54e-10
# Donadi 2021：R0 > 0.54e-10 m、Penrose の自然な値 0.05e-10 m は排除
assert 0.05e-10 < 0.54e-10


# 図 fig-15-grw の数値：r_C=1, w=0.25, D=6, 重み 0.7/0.3。左で局在化した後の右/左の確率比
ratio_fig = (0.3 / 0.7) * np.exp(-36 / (1 + 2 * 0.25**2))
assert np.isclose(ratio_fig, 5.4e-15, rtol=0.01), ratio_fig
print("図の確率比:", ratio_fig)

# 局在化を中心 c について平均したときの密度行列の因子 exp(-(x-x')^2/(4 r^2))
for xv, xpv in [(0.0, 0.5), (-1.0, 2.0), (3.0, -4.0)]:
    val = np.sum(L(xv, cs) * L(xpv, cs)) * dc
    assert np.isclose(val, np.exp(-(xv - xpv) ** 2 / (4 * r**2)), atol=1e-8)
# 16 μg 振動子：Δx = 1e-18 m（r_C = 1e-7 m）での 1 回の局在化による変化 (Δx/r_C)^2/4
assert np.isclose((1e-18 / 1e-7) ** 2 / 4, 2.5e-23)
# 170 kDa の平均待ち時間 約 2,000 年
assert 1800 < 1 / (1.7e5 * lam) / year < 2000
# アドラー 4e-8 は GRW 1e-16 の 4e8 倍（8〜9 桁）
assert 8 < log10(4e-8 / 1e-16) < 9



# T3（収縮理論）：一般の alpha, beta で、混合に対する Π=|Ψ><Ψ| の「はい」の確率 |α|^4+|β|^4
for a2 in [0.5, 0.7, 0.9]:
    al_, be_ = np.sqrt(a2), np.sqrt(1 - a2)
    Psi4 = np.array([al_, 0, 0, be_])
    Pi = np.outer(Psi4, Psi4)
    rho_mix = np.diag([a2, 0, 0, 1 - a2])
    assert np.isclose(np.trace(rho_mix @ Pi), a2**2 + (1 - a2) ** 2)
assert np.isclose(0.5**2 + 0.5**2, 0.5)
print("T3 general ok")

# ---------------------------------------------------------------------------
# 5. 改稿で追加した検算
# ---------------------------------------------------------------------------
# (a) 図 fig-15-grw (c)：格子上で数値的に局在化を実行し、有限幅 w の確率比が
#     (|β|²/|α|²) exp(-D²/(r²+2w²)) ≈ 5.4e-15 になること、細い波束の極限 w→0 では
#     (|β|²/|α|²) exp(-D²/r²) ≈ 9.9e-17 になること（本文・キャプションの値）
def grw_ratio_numeric(D, w, r=1.0, a2=0.7):
    a, b = -D / 2, D / 2
    xs = np.linspace(-D - 8 * max(w, r), D + 8 * max(w, r), 400001)
    dx = xs[1] - xs[0]
    phi = lambda c: (2 * np.pi * w**2) ** -0.25 * np.exp(-(xs - c) ** 2 / (4 * w**2))
    Lc = (np.pi * r**2) ** -0.25 * np.exp(-(xs - a) ** 2 / (2 * r**2))
    pa = a2 * np.sum((Lc * phi(a)) ** 2) * dx
    pb = (1 - a2) * np.sum((Lc * phi(b)) ** 2) * dx
    return pb / pa
num_fig = grw_ratio_numeric(6.0, 0.25)
assert np.isclose(num_fig, (0.3 / 0.7) * np.exp(-36 / 1.125), rtol=1e-6), num_fig
assert 5.0e-15 < num_fig < 5.5e-15
narrow = (0.3 / 0.7) * np.exp(-36)
assert np.isclose(narrow, 9.9e-17, rtol=0.01), narrow
assert np.isclose(grw_ratio_numeric(6.0, 0.01), narrow, rtol=0.01)
print(f"図の条件 D=6, w=0.25 の確率比 {num_fig:.2e}、細い波束の極限 {narrow:.2e}")
# 振幅比の 2 乗が確率比：D=10 で振幅因子 e^-50、確率因子 e^-100
assert np.isclose(np.exp(-50) ** 2, np.exp(-100))

# (b) CSL の上限：カルレッソらの総説の時点の最強値 5.2e-13 と GRW 1e-16 の差は 3.7 桁。
#     Majorana 実験では 4.9e-15（1.7 桁）または 1.7e-13（3.2 桁）。
assert np.isclose(log10(5.2e-13 / 1e-16), 3.72, atol=0.01)
assert np.isclose(log10(4.94e-15 / 1e-16), 1.69, atol=0.01)
assert np.isclose(log10(1.74e-13 / 1e-16), 3.24, atol=0.01)

# (c) 多世界解釈の T2：二人の記録を含めた一重項状態の各項の重みが、
#     同時確率 Pr(a,b) = (1 - a b cos θ)/4（式 eq:06-singlet-joint）に一致する
def spin_basis(theta):
    up = np.array([np.cos(theta / 2), np.sin(theta / 2)])
    dn = np.array([-np.sin(theta / 2), np.cos(theta / 2)])
    return {+1: up, -1: dn}
singlet = (np.kron([1, 0], [0, 1]) - np.kron([0, 1], [1, 0])) / np.sqrt(2)
for th in [0.0, np.pi / 3, np.pi / 2, 2.0]:
    A, B = spin_basis(0.0), spin_basis(th)
    for aa in (+1, -1):
        for bb in (+1, -1):
            amp = np.kron(A[aa], B[bb]) @ singlet
            assert np.isclose(abs(amp) ** 2, (1 - aa * bb * np.cos(th)) / 4)
# 同じ向き（θ=0）では A+ と B+ の項の重みは 0（「+1 を見たアリス」と同じ項には「-1 を見たボブ」だけ）
assert np.isclose(abs(np.kron(spin_basis(0)[+1], spin_basis(0)[+1]) @ singlet), 0)
print("MWI T2 weights ok")

print("ch15 collapse_everett: all checks passed")
