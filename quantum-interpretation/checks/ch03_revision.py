"""第3章の改稿で追加した記述の検算。

実行: python3 checks/ch03_revision.py
"""
import numpy as np

rng = np.random.default_rng(31)
s2 = np.sqrt(2.0)
t, r = 1 / s2, 1j / s2
ket0 = np.array([1, 0], dtype=complex)
ket1 = np.array([0, 1], dtype=complex)
plus, minus = (ket0 + ket1) / s2, (ket0 - ket1) / s2

# --- 要請2 の動機: BS2 直前の状態 (下の経路の振幅, 上の経路の振幅) に対し、
#     D0 での振幅 = r*psi_L + t*psi_U = <e1|psi>, D1 = t*psi_L + r*psi_U = <e2|psi>
e1 = np.array([np.conj(r), np.conj(t)])   # (-i/√2, 1/√2)
e2 = np.array([np.conj(t), np.conj(r)])   # (1/√2, -i/√2)
assert np.allclose(e1, [-1j / s2, 1 / s2]) and np.allclose(e2, [1 / s2, -1j / s2])
assert np.isclose(np.vdot(e1, e1), 1) and np.isclose(np.vdot(e2, e2), 1)
assert np.isclose(np.vdot(e1, e2), 0)
for _ in range(20):
    psi = rng.normal(size=2) + 1j * rng.normal(size=2)
    psi /= np.linalg.norm(psi)
    assert np.isclose(np.vdot(e1, psi), r * psi[0] + t * psi[1])
    assert np.isclose(np.vdot(e2, psi), t * psi[0] + r * psi[1])
    assert np.isclose(abs(np.vdot(e1, psi)) ** 2 + abs(np.vdot(e2, psi)) ** 2, 1)
# 位相板つき: BS1 と位相板の後の状態 (e^{iφ} t, r) で D0 の確率 cos^2(φ/2)
for phi in np.linspace(0, 2 * np.pi, 13):
    psi = np.array([np.exp(1j * phi) * t, r])
    assert np.isclose(abs(np.vdot(e1, psi)) ** 2, np.cos(phi / 2) ** 2)
# e1, e2 は第3.7節の note の (BX)^† |0>, (BX)^† |1> に全体の位相を除いて一致
B = np.array([[1, 1j], [1j, 1]]) / s2
X = np.array([[0, 1], [1, 0]], dtype=complex)
f0 = (B @ X).conj().T @ ket0
f1 = (B @ X).conj().T @ ket1
assert np.isclose(abs(np.vdot(e1, f0)), 1) and np.isclose(abs(np.vdot(e2, f1)), 1)
assert np.allclose(f0, e1) and np.allclose(f1, e2)

# --- 実験1 + 要請2: |<0|psi>|^2 = 1 なら psi は |0> の位相因子倍
psi = np.exp(0.7j) * ket0
assert np.isclose(abs(np.vdot(ket0, psi)) ** 2, 1) and np.isclose(abs(np.vdot(ket1, psi)), 0)

# --- y 方向: cos^2(δ'/2) = (1+cos δ')/2
for d in np.linspace(0, 2 * np.pi, 9):
    assert np.isclose(abs((1 + np.exp(1j * d)) / 2) ** 2, (1 + np.cos(d)) / 2)

# --- なぜ半角か: 3 点 (Θ=0,90°,180° で 1, 1/2, 0) だけでは確率の関数形は決まらない
T = np.linspace(0, np.pi, 181)
P_lin = 1 - T / np.pi
P_q = np.cos(T / 2) ** 2
for k in (0, 90, 180):
    assert np.isclose(P_lin[k], P_q[k])
assert np.max(abs(P_lin - P_q)) > 0.05
# 仮定「測定値の平均 = cos Θ」から Pr(+1) = (1+cosΘ)/2 = cos^2(Θ/2)
assert np.allclose((1 + np.cos(T)) / 2, P_q)
# 線形の P では平均 2P-1 は cos Θ にならない
assert not np.allclose(2 * P_lin - 1, np.cos(T))
# |<0|up_n>| = cos(θ/2): 状態ベクトルの「角」は空間の角の半分
for th in np.linspace(0, np.pi, 7):
    up = np.array([np.cos(th / 2), np.exp(0.3j) * np.sin(th / 2)])
    assert np.isclose(abs(np.vdot(ket0, up)), np.cos(th / 2))

# --- 要請3 は線形でない: ψ ↦ <e|ψ>|e>/|<e|ψ>| は和を保たない
e = ket0


def collapse(psi):
    a = np.vdot(e, psi)
    return a * e / abs(a)


p1 = np.array([1, 1], dtype=complex) / s2
p2 = np.array([1j, 1], dtype=complex) / s2
# 線形写像なら f(ψ1+ψ2) = f(ψ1)+f(ψ2)、f(2ψ) = 2f(ψ) のはずだが成り立たない
assert not np.allclose(collapse(p1 + p2), collapse(p1) + collapse(p2))
assert not np.allclose(collapse(2 * p1), 2 * collapse(p1))

# --- e^{-iHt/ħ} が解であること（対角の場合、数値微分）
hbar, E0, E1 = 1.0, 0.8, -0.3
U = lambda tt: np.diag([np.exp(-1j * E0 * tt / hbar), np.exp(-1j * E1 * tt / hbar)])
H = np.diag([E0, E1])
tt, h = 0.37, 1e-6
dU = (U(tt + h) - U(tt - h)) / (2 * h)
assert np.allclose(1j * hbar * dU, H @ U(tt), atol=1e-8)

# --- 実験 4: スピンとビームを合わせた状態で計算する
# 基底: |+>|b+>, |->|b->, |±>|b0> を 4 次元の標準基底の一部として表す
# 分ける: |±>|b0> -> |±>|b±>、合流: |+>|b+> -> |+>|b0>, |->|b-> -> e^{iχ}|->|b0>
for chi in np.linspace(0, 2 * np.pi, 9):
    c_plus, c_minus = np.vdot(plus, ket0), np.vdot(minus, ket0)   # |0> = (|+>+|->)/√2
    assert np.isclose(c_plus, 1 / s2) and np.isclose(c_minus, 1 / s2)
    spin_after = c_plus * plus + c_minus * np.exp(1j * chi) * minus
    p_up = abs(np.vdot(ket0, spin_after)) ** 2
    assert np.isclose(p_up, np.cos(chi / 2) ** 2)
    if np.isclose(chi, 0):
        assert np.isclose(p_up, 1)
# 出口を記録した場合は 1/2
assert np.isclose(0.5 * abs(np.vdot(ket0, plus)) ** 2 + 0.5 * abs(np.vdot(ket0, minus)) ** 2, 0.5)

# --- 「1/2」: スピン成分の測定値 ±ħ/2 の大きさを ħ で割ると 1/2
assert np.isclose((1.054571817e-34 / 2) / 1.054571817e-34, 0.5)

# --- 歳差運動の周波数: ħω = 2 μ_B B → ω/2π = 2 μ_B B / h ≈ 28 GHz（B = 1 T）
muB, hP = 9.2740100783e-24, 6.62607015e-34
assert 27.9e9 < 2 * muB * 1.0 / hP < 28.1e9
# エネルギーの原点をずらしても全体の位相が掛かるだけ
Ec = 0.42
assert np.allclose(np.diag(np.exp(-1j * (np.array([E0, E1]) + Ec) * tt / hbar)), np.exp(-1j * Ec * tt / hbar) * U(tt))
# 実験 4 (2) の写像は直交する組を直交する組に移す（ユニタリに拡張できる）
for chi in (0.0, 1.1):
    a = np.kron(plus, [1, 0, 0]); b = np.kron(minus, [0, 1, 0])          # |+>|b+>, |->|b->
    a2 = np.kron(plus, [0, 0, 1]); b2 = np.exp(1j * chi) * np.kron(minus, [0, 0, 1])
    assert np.isclose(np.vdot(a, b), 0) and np.isclose(np.vdot(a2, b2), 0)

# --- 技術査読で追加：中性子のスピン回転の 4π 周期性（sec:03-bloch「半角が実験に現れる例」）
# z 軸まわりの角度 alpha の歳差：U = diag(e^{-i alpha/2}, e^{i alpha/2})。alpha = 2π で U = -I。
def U_rot(alpha):
    return np.diag([np.exp(-1j * alpha / 2), np.exp(1j * alpha / 2)])
assert np.allclose(U_rot(2 * np.pi), -np.eye(2))
assert np.allclose(U_rot(4 * np.pi), np.eye(2))
# 干渉計：一方の経路でだけスピンを回転させ、2 本を重ねたときの強度 ∝ ||psi + U psi||^2 / 4。
# 任意のスピン状態について 4π 周期、2π では打ち消し合い側に反転する。
rng_n = np.random.default_rng(5)
for _ in range(20):
    psi = rng_n.normal(size=2) + 1j * rng_n.normal(size=2); psi /= np.linalg.norm(psi)
    I = lambda a: np.linalg.norm(psi + U_rot(a) @ psi) ** 2 / 4
    assert np.isclose(I(0), 1) and np.isclose(I(2 * np.pi), 0) and np.isclose(I(4 * np.pi), 1)
    for a in np.linspace(0, 4 * np.pi, 9):
        assert np.isclose(I(a), I(a + 4 * np.pi))
# 例：|+> では強度は (1 + cos(alpha/2)) / 2 で、alpha について 720° の周期を持つ。
psi = np.array([1, 1]) / np.sqrt(2)
I = lambda a: np.linalg.norm(psi + U_rot(a) @ psi) ** 2 / 4
assert np.isclose(I(np.pi / 2), (1 + np.cos(np.pi / 4)) / 2)

print("ch03 revision: all checks passed")
