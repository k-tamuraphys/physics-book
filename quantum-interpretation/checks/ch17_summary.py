"""第17章「総括 — 合意と論争の地図」の検算。

実行: python3 checks/ch17_summary.py

第17章は新しい計算を導入しない。本章に再掲する数値が、各章の値と一致することを確かめる。

1. CHSH：局所的な隠れた変数の上限 2（16 通りの数え上げ）、一重項状態の 2√2、
   3 方向での 2.5、CHSH ゲームの勝率 75% と 85.4%（sec:17-consensus, sec:17-explain）
2. ボルンの規則と識別：cos²(π/8)=0.854、|0> と |+> の最適な識別（sec:17-explain）
3. 一重項状態：相関 -cosΘ、縮約状態 I/2、信号不可能性（sec:17-explain）
4. 重ね合わせと混合：x 測定で 1 と 1/2（sec:17-explain）
5. 魔方陣：非文脈的な割り当ての上限 4、量子力学の 6（sec:17-frontier）
6. 経路の記録と明瞭度：V=|<M0|M1>|、D²+V²=1（sec:17-explain）
7. ウィグナーの友人：1/2 と 1、一般に |α|⁴+|β|⁴（sec:17-table）
8. 局所的友好性：友人の測定を元に戻すと |S|=2√2（sec:17-frontier）
9. CSL の上限と GRW の原案の開き（Majorana 実験で約 1.7 桁・約 3.2 桁。二つの仮定の上限の比は約 35 倍）
14. 干渉計：道の長さをそろえると D0 だけが鳴り、片方の道を塞ぐと D0・D1 が 1/4 ずつ（sec:17-explain）
15. 比較表のデータ：局所的友好性の列で (A) が 4 行、(L)・(I)・普遍的適用が 1 行ずつ、残り 3 行、
    予言が「異なる」のは 1 行だけ（fig-17-table のキャプション）
10. 意識調査：Nature 2025 の人数から割合を計算し直す（sec:17-surveys）
11. 実験の数値：光が 1280 m を進む時間、5 標準偏差の p 値、空洞の D² と T_d、
    170,000 Da の質量（sec:17-frontier）
12. 多世界解釈の分岐の数え上げ（sec:17-controversy）
13. テレポーテーション：古典通信の前のボブの状態は I/2、BB84 の誤り 25%
"""
import itertools
from math import comb

import numpy as np

k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)


def proj(v):
    return np.outer(v, np.conj(v))


def spin(theta):
    """x–z 平面内で z 軸から角 theta の方向のスピン成分。"""
    return np.cos(theta) * Z + np.sin(theta) * X


singlet = (np.kron(k0, k1) - np.kron(k1, k0)) / np.sqrt(2)
rho_s = proj(singlet)


def E(a, b):
    return np.real(np.trace(rho_s @ np.kron(spin(a), spin(b))))


# ---- 1. CHSH -------------------------------------------------------------------
best = max(abs(A0 * B0 + A0 * B1 + A1 * B0 - A1 * B1)
           for A0, A1, B0, B1 in itertools.product([1, -1], repeat=4))
assert best == 2
a0, a1, b0, b1 = 0.0, np.pi / 2, np.pi / 4, -np.pi / 4
S_q = E(a0, b0) + E(a0, b1) + E(a1, b0) - E(a1, b1)
assert abs(abs(S_q) - 2 * np.sqrt(2)) < 1e-12
for th in np.linspace(0, np.pi, 7):
    assert abs(E(0.0, th) + np.cos(th)) < 1e-12
# 角度を細かく走査しても 2√2 を超えない（ツィレルソン限界）
grid = np.linspace(0, 2 * np.pi, 25)
Smax = max(abs(E(x0, y0) + E(x0, y1) + E(x1, y0) - E(x1, y1))
           for x0 in grid[:7] for x1 in grid for y0 in grid for y1 in grid)
assert Smax <= 2 * np.sqrt(2) + 1e-9
# 3 方向（アリス 0, 2θ、ボブ θ を共有）での最大値 2.5（第7章）
th3 = np.linspace(0, np.pi, 20001)
S3 = np.max(np.abs(2 * np.cos(th3) - np.cos(2 * th3) + 1))
assert abs(S3 - 2.5) < 1e-6
# CHSH ゲームの勝率
assert abs((1 + 1 / np.sqrt(2)) / 2 - 0.8536) < 1e-4
assert abs(0.5 + 2 / 8 - 0.75) < 1e-12  # 古典の上限 (S≤2 → 勝率 ≤ 1/2 + S/8)

# ---- 2. ボルンの規則と識別 -----------------------------------------------------
assert abs(np.cos(np.pi / 8) ** 2 - 0.8536) < 1e-4
ov = abs(np.vdot(k0, kp)) ** 2
P_succ = 0.5 * (1 + np.sqrt(1 - ov))
assert abs(P_succ - 0.8536) < 1e-4 and abs((1 - P_succ) - 0.146) < 1e-3

# ---- 3. 一重項状態：縮約状態と信号不可能性 ------------------------------------
rho_B = np.einsum("ijik->jk", rho_s.reshape(2, 2, 2, 2))
assert np.allclose(rho_B, I2 / 2)
for basis in ([k0, k1], [kp, km]):
    avg = sum(np.einsum("ijik->jk", (np.kron(proj(v), I2) @ rho_s @ np.kron(proj(v), I2)).reshape(2, 2, 2, 2))
              for v in basis)
    assert np.allclose(avg, I2 / 2)

# ---- 4. 重ね合わせと混合 ------------------------------------------------------
assert abs(np.real(np.trace(proj(kp) @ proj(kp))) - 1) < 1e-12
assert abs(np.real(np.trace((I2 / 2) @ proj(kp))) - 0.5) < 1e-12
assert abs(np.real(np.trace(0.5 * (proj(k0) + proj(k1)) @ proj(kp))) - 0.5) < 1e-12

# ---- 5. 魔方陣 ----------------------------------------------------------------
sq = [[np.kron(X, I2), np.kron(I2, X), np.kron(X, X)],
      [np.kron(I2, Y), np.kron(Y, I2), np.kron(Y, Y)],
      [np.kron(X, Y), np.kron(Y, X), np.kron(Z, Z)]]
I4 = np.eye(4)
for r in range(3):
    assert np.allclose(sq[r][0] @ sq[r][1] @ sq[r][2], I4)
for c, sgn in zip(range(3), (1, 1, -1)):
    assert np.allclose(sq[0][c] @ sq[1][c] @ sq[2][c], sgn * I4)
chi_max = -99
for v in itertools.product([1, -1], repeat=9):
    m = np.array(v).reshape(3, 3)
    chi = sum(np.prod(m[r]) for r in range(3)) + np.prod(m[:, 0]) + np.prod(m[:, 1]) - np.prod(m[:, 2])
    chi_max = max(chi_max, chi)
assert chi_max == 4  # 量子力学では 1+1+1+1+1-(-1)=6（どの状態でも）
# 行の積がすべて +1、列の積が (+1, +1, -1) になる ±1 の書き込みは 512 通りのうち一つもない
n_ok = sum(1 for v in itertools.product([1, -1], repeat=9)
           if all(np.prod(np.array(v).reshape(3, 3)[r]) == 1 for r in range(3))
           and [np.prod(np.array(v).reshape(3, 3)[:, c]) for c in range(3)] == [1, 1, -1])
assert n_ok == 0

# ---- 6. 経路の記録と明瞭度 ----------------------------------------------------
for t in np.linspace(0, np.pi / 2, 7):
    M0 = np.array([1, 0], dtype=complex)
    M1 = np.array([np.cos(t), np.sin(t)], dtype=complex)
    V = abs(np.vdot(M0, M1))
    D = np.sqrt(1 - V ** 2)  # 純粋な記録状態では D = sqrt(1-|<M0|M1>|^2)
    assert abs(D ** 2 + V ** 2 - 1) < 1e-12
    # 干渉縞：検出確率 (1 + V cos φ)/2 の振幅が V
    phis = np.linspace(0, 2 * np.pi, 9)
    P = [0.5 * (1 + np.real(np.exp(1j * ph) * np.vdot(M1, M0))) for ph in phis]
    assert abs((max(P) - min(P)) / (max(P) + min(P)) - V) < 1e-9

# ---- 7. ウィグナーの友人 ------------------------------------------------------
F0, F1 = k0, k1
Psi = (np.kron(k0, F0) + np.kron(k1, F1)) / np.sqrt(2)
Pi = proj(Psi)
assert abs(np.real(np.vdot(Psi, Pi @ Psi)) - 1) < 1e-12
rho_mix = 0.5 * (proj(np.kron(k0, F0)) + proj(np.kron(k1, F1)))
assert abs(np.real(np.trace(rho_mix @ Pi)) - 0.5) < 1e-12
for al in (0.3, 0.6, 0.9):
    be = np.sqrt(1 - al ** 2)
    Ps = al * np.kron(k0, F0) + be * np.kron(k1, F1)
    rm = al ** 2 * proj(np.kron(k0, F0)) + be ** 2 * proj(np.kron(k1, F1))
    assert abs(np.real(np.trace(rm @ proj(Ps))) - (al ** 4 + be ** 4)) < 1e-12

# ---- 8. 局所的友好性（友人の測定を元に戻す場合、量子力学は CHSH と同じ値） ---
# 元に戻した後の粒子どうしの測定は一重項の測定と同じ統計を与える（第16章）。
assert abs(abs(S_q) - 2.828) < 1e-3

# ---- 9. CSL の上限（第15章の表 tbl:15-csl-bounds と同じ値） --------------------
grw = 1e-16
majorana_coh = 0.494 * (1e-7) ** 2      # λ/r_C^2 < 0.494 s^-1 m^-2（原子核の可干渉な放射を含める）
majorana_e = 17.4 * (1e-7) ** 2         # 17.4 s^-1 m^-2（ほぼ自由な電子だけ）
assert abs(majorana_coh - 4.9e-15) < 0.05e-15 and abs(majorana_e - 1.7e-13) < 0.05e-13
assert abs(np.log10(majorana_coh / grw) - 1.7) < 0.05 and abs(majorana_coh / grw - 50) < 1
assert abs(np.log10(majorana_e / grw) - 3.2) < 0.05
assert abs(majorana_e / majorana_coh - 35) < 0.5   # 二つの仮定で上限は約 35 倍違う
assert grw < majorana_coh                          # GRW の原案の値はまだ排除されていない
adler = 4e-8
assert adler > majorana_e  # アドラーの提案はどちらの仮定の上限よりも大きい（排除）

# ---- 10. 意識調査（Nature 2025、公開データの人数） ----------------------------
q1 = {"コペンハーゲン": 397, "認識論的・情報論的": 183, "多世界・無矛盾歴史": 165, "その他": 112,
      "ボーム": 73, "自発的収縮": 41, "どれでもない": 41, "関係的": 39, "解釈不要": 18,
      "超決定論": 16, "逆向きの因果": 10, "QBism": 6}
N = 1101
assert sum(q1.values()) == N
pct = {k: round(100 * v / N, 1) for k, v in q1.items()}
expect = {"コペンハーゲン": 36.1, "認識論的・情報論的": 16.6, "多世界・無矛盾歴史": 15.0, "その他": 10.2,
          "ボーム": 6.6, "自発的収縮": 3.7, "どれでもない": 3.7, "関係的": 3.5, "解釈不要": 1.6,
          "超決定論": 1.5, "逆向きの因果": 0.9, "QBism": 0.5}
assert pct == expect, pct
conf = {"確信している": 267, "かなり確信している": 362, "確信はない": 472}
assert sum(conf.values()) == N
assert [round(100 * v / N, 1) for v in conf.values()] == [24.3, 32.9, 42.9]
cop = {"確信している": 56, "かなり確信している": 143, "確信はない": 198}
assert sum(cop.values()) == 397
assert round(100 * 198 / 397, 1) == 49.9 and round(100 * 56 / 397, 1) == 14.1
assert round(100 * 76 / 381, 1) == 19.9 and round(100 * 321 / 720, 1) == 44.6
assert 381 + 720 == N
q4 = {"ない": 458, "あるが明確ではない": 403, "わからない": 103, "あり、明確": 54}
assert sum(q4.values()) == 1018 and round(100 * 458 / 1018, 1) == 45.0 and round(100 * 54 / 1018, 1) == 5.3
q7 = {"必要だが意識は関係ない": 555, "不要": 275, "意識をもつ観測者が必要": 86, "わからない": 80}
assert sum(q7.values()) == 996 and round(100 * 86 / 996, 1) == 8.6
assert round(100 * 1101 / 15582, 1) == 7.1  # 回答率（約 7%）

# ---- 11. 実験の数値 ------------------------------------------------------------
c = 299792458.0
assert abs(1280 / c * 1e6 - 4.27) < 0.01
from scipy.stats import norm  # noqa: E402

assert abs(norm.sf(5) - 2.87e-7) < 0.01e-7  # 5 標準偏差 ≈ 3×10^-7
D2a = 4 * 3.3 * np.sin(0.13 * np.pi) ** 2
D2b = 4 * 3.3 * np.sin(0.31 * np.pi) ** 2
assert abs(D2a - 2.1) < 0.05 and abs(D2b - 9.0) < 0.05 and abs(D2b / D2a - 4.3) < 0.1
D2c = 4 * 3.5 * np.sin(0.37 * np.pi) ** 2
assert abs(D2c - 11.8) < 0.05 and abs(2 * 0.13 / D2c * 1e3 - 22) < 0.5
Da = 1.66053906660e-27
assert abs(720 * Da - 1.2e-24) < 0.01e-24
assert abs(170000 * Da - 2.8e-22) < 0.05e-22

# ---- 12. 多世界解釈の分岐の数え上げ（第15章の例） -------------------------------
p0 = 1 / 3
cnt = lambda ks: sum(comb(100, k) for k in ks) / 2 ** 100  # noqa: E731
wt = lambda ks: sum(comb(100, k) * p0 ** k * (1 - p0) ** (100 - k) for k in ks)  # noqa: E731
assert abs(cnt(range(29, 39)) - 0.010) < 0.002 and abs(wt(range(29, 39)) - 0.71) < 0.01
assert abs(cnt(range(45, 56)) - 0.73) < 0.01 and abs(wt(range(45, 56)) - 0.010) < 0.002

# ---- 13. テレポーテーションと BB84 ---------------------------------------------
chi = np.array([0.6, 0.8j])
phi_plus = (np.kron(k0, k0) + np.kron(k1, k1)) / np.sqrt(2)
state = np.kron(chi, phi_plus)  # 順序：χ, A, B
rho = proj(state).reshape(2, 2, 2, 2, 2, 2)
rho_bob = np.einsum("abiabj->ij", rho)
assert np.allclose(rho_bob, I2 / 2)
assert abs(0.5 * 0.5 - 0.25) < 1e-12  # イブが基底を誤る確率 1/2 × そのときの誤り 1/2

# ---- 14. 干渉計（目標 3 の 3 分の説明） ------------------------------------------
BS = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)  # 半透鏡（入口の道 → 二つの道）
out = BS @ BS @ k0
assert abs(abs(out[0]) ** 2 - 1) < 1e-12 and abs(out[1]) < 1e-12   # D0 だけが鳴る
mid = BS @ k0
blocked = BS @ np.array([mid[0], 0])                                 # 下の道を塞ぐ
assert abs(abs(blocked[0]) ** 2 - 0.25) < 1e-12 and abs(abs(blocked[1]) ** 2 - 0.25) < 1e-12

# ---- 15. 比較表のデータ（figures/src/fig_17_table_data.json） ---------------------
import json
import os
import re
_here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_here, "..", "figures", "src", "fig_17_table_data.json"), encoding="utf-8") as f:
    T = json.load(f)
lf = [T["cells"][r["id"]]["lf"]["short"] for r in T["rows"]]
n_A = sum(1 for x in lf if re.match(r"[(（]A[)）]", x))
n_L = sum(1 for x in lf if re.fullmatch(r"[(（]L[)）]", x))
n_I = sum(1 for x in lf if re.fullmatch(r"[(（]I[)）]", x))
n_U = sum(1 for x in lf if "普遍的" in x)
assert (n_A, n_L, n_I, n_U, len(lf) - n_A - n_L - n_I - n_U) == (4, 1, 1, 1, 3)
assert sum(1 for r in T["rows"] if T["cells"][r["id"]]["prediction"]["short"].startswith("異なる")) == 1

print("ch17: all checks passed")
print(f"  CHSH: classical max = {best}, singlet S = {S_q:.4f}, 3 directions = {S3:.4f}")
print(f"  CSL bound / GRW = {majorana_coh / grw:.0f} (10^{np.log10(majorana_coh / grw):.2f})")
print("  Nature 2025 Q1 (%):", pct)
