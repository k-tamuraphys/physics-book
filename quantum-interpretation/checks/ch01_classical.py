"""第1章「古典力学における状態・物理量・測定・確率」の検算。

実行: python3 checks/ch01_classical.py

確かめること
1. 調和振動子：正準方程式の解が楕円軌道 H = 一定 を描くこと、{q,p}=1、dA/dt={A,H}。
2. 角運動量のポアソン括弧 {L_x, L_y} = L_z（数値微分で）。
3. リウヴィルの定理：調和振動子の流れは相空間の面積を保つ（ヤコビアン = 1）。
4. 統計的状態の期待値の例（本文の例 1.x）。
5. 単体（3 状態系）の点は頂点の凸結合として一意に分解できること。
6. 手袋の例：同時分布・周辺分布・条件付き確率。
7. 光の圧力による擾乱の見積もり（F = P/c）。
"""
import numpy as np

rng = np.random.default_rng(1)

# ---------------------------------------------------------------- 1. 調和振動子
m, omega = 1.0, 2.0


def H(q, p):
    return p**2 / (2 * m) + 0.5 * m * omega**2 * q**2


def flow(q0, p0, t):
    """正準方程式 dq/dt = p/m, dp/dt = -m ω^2 q の厳密解。"""
    q = q0 * np.cos(omega * t) + p0 / (m * omega) * np.sin(omega * t)
    p = p0 * np.cos(omega * t) - m * omega * q0 * np.sin(omega * t)
    return q, p


t = np.linspace(0, 10, 2001)
q, p = flow(1.0, 0.0, t)
assert np.allclose(H(q, p), H(1.0, 0.0)), "エネルギーが保存されない"
# 正準方程式を数値微分で確認
dt = t[1] - t[0]
dq = np.gradient(q, dt)
dp = np.gradient(p, dt)
assert np.allclose(dq[5:-5], p[5:-5] / m, atol=1e-3)
assert np.allclose(dp[5:-5], -m * omega**2 * q[5:-5], atol=1e-3)
# 楕円の半軸：q 方向 sqrt(2E/(m ω^2))、p 方向 sqrt(2 m E)
E = H(1.0, 0.0)
assert np.isclose(q.max(), np.sqrt(2 * E / (m * omega**2)), atol=1e-6)
assert np.isclose(p.max(), np.sqrt(2 * m * E), atol=1e-4)
# 周期 2π/ω
assert np.allclose(flow(0.3, 0.7, 2 * np.pi / omega), (0.3, 0.7))


def poisson(A, B, q, p, h=1e-5):
    """{A,B} = ∂A/∂q ∂B/∂p - ∂A/∂p ∂B/∂q（1 自由度）"""
    dAq = (A(q + h, p) - A(q - h, p)) / (2 * h)
    dAp = (A(q, p + h) - A(q, p - h)) / (2 * h)
    dBq = (B(q + h, p) - B(q - h, p)) / (2 * h)
    dBp = (B(q, p + h) - B(q, p - h)) / (2 * h)
    return dAq * dBp - dAp * dBq


Q = lambda q, p: q  # noqa: E731
P = lambda q, p: p  # noqa: E731
for q0, p0 in rng.normal(size=(5, 2)):
    assert np.isclose(poisson(Q, P, q0, p0), 1.0)
    # dq/dt = {q,H} = p/m, dp/dt = {p,H} = -m ω^2 q
    assert np.isclose(poisson(Q, H, q0, p0), p0 / m)
    assert np.isclose(poisson(P, H, q0, p0), -m * omega**2 * q0, atol=1e-6)
    # {H,H} = 0（エネルギー保存）
    assert np.isclose(poisson(H, H, q0, p0), 0.0, atol=1e-6)

# ---------------------------------------------------------------- 2. 角運動量
def poisson3(A, B, x, pv, h=1e-5):
    s = 0.0
    for k in range(3):
        e = np.zeros(3)
        e[k] = h
        dAq = (A(x + e, pv) - A(x - e, pv)) / (2 * h)
        dAp = (A(x, pv + e) - A(x, pv - e)) / (2 * h)
        dBq = (B(x + e, pv) - B(x - e, pv)) / (2 * h)
        dBp = (B(x, pv + e) - B(x, pv - e)) / (2 * h)
        s += dAq * dBp - dAp * dBq
    return s


Lx = lambda x, pv: x[1] * pv[2] - x[2] * pv[1]  # noqa: E731
Ly = lambda x, pv: x[2] * pv[0] - x[0] * pv[2]  # noqa: E731
Lz = lambda x, pv: x[0] * pv[1] - x[1] * pv[0]  # noqa: E731
for _ in range(5):
    x, pv = rng.normal(size=3), rng.normal(size=3)
    assert np.isclose(poisson3(Lx, Ly, x, pv), Lz(x, pv), atol=1e-6)

# ---------------------------------------------------------------- 3. リウヴィル
for tt in (0.1, 0.7, 2.3):
    h = 1e-6
    q1, p1 = flow(0.4 + h, 0.2, tt)
    q2, p2 = flow(0.4 - h, 0.2, tt)
    q3, p3 = flow(0.4, 0.2 + h, tt)
    q4, p4 = flow(0.4, 0.2 - h, tt)
    J = np.array([[(q1 - q2) / (2 * h), (q3 - q4) / (2 * h)], [(p1 - p2) / (2 * h), (p3 - p4) / (2 * h)]])
    assert np.isclose(np.linalg.det(J), 1.0)

# ---------------------------------------------------------------- 4. 期待値の例
# 本文の例：球の初速が確率 1/2 ずつで v1 = 1 m/s, v2 = 3 m/s（質量 2 kg）。
# 運動エネルギーの期待値 = 1/2 (1/2·2·1^2) + 1/2 (1/2·2·3^2) = 1/2 (1 + 9) = 5 J
mass = 2.0
KE = [0.5 * mass * v**2 for v in (1.0, 3.0)]
assert KE == [1.0, 9.0]
assert np.isclose(0.5 * KE[0] + 0.5 * KE[1], 5.0)
# 速度の期待値 2 m/s から計算したエネルギー 4 J とは一致しない（期待値の関数 ≠ 関数の期待値）
assert np.isclose(0.5 * mass * 2.0**2, 4.0)

# ---------------------------------------------------------------- 5. 単体の一意分解
V = np.eye(3)  # 頂点 = 純粋状態（確定状態）
for _ in range(100):
    w = rng.dirichlet(np.ones(3))
    # 凸結合の係数を解く：sum_k c_k V_k = w, sum c_k = 1
    A = np.vstack([V.T, np.ones(3)])
    c, *_ = np.linalg.lstsq(A, np.append(w, 1.0), rcond=None)
    assert np.allclose(c, w)  # 分解の係数は分布そのもの。他の解はない
    assert np.linalg.matrix_rank(A) == 3  # 解が一意であることの根拠

# 本文の例：Pr = (0.5, 0.3, 0.2) は 0.5 e1 + 0.3 e2 + 0.2 e3 と一意に書ける
w = np.array([0.5, 0.3, 0.2])
assert np.allclose(0.5 * V[0] + 0.3 * V[1] + 0.2 * V[2], w)

# ---------------------------------------------------------------- 6. 手袋
# 同時分布 Pr(a,b)：a は箱 A の中身、b は箱 B の中身（L/R）
joint = {("L", "R"): 0.5, ("R", "L"): 0.5, ("L", "L"): 0.0, ("R", "R"): 0.0}
assert np.isclose(sum(joint.values()), 1.0)
PrA = {a: sum(v for (x, y), v in joint.items() if x == a) for a in "LR"}
PrB = {b: sum(v for (x, y), v in joint.items() if y == b) for b in "LR"}
assert PrA == {"L": 0.5, "R": 0.5} and PrB == {"L": 0.5, "R": 0.5}
cond = joint[("L", "R")] / PrA["L"]  # Pr(b=R | a=L)
assert np.isclose(cond, 1.0)
# 相関がある：同時分布 ≠ 周辺分布の積
assert not np.isclose(joint[("L", "R")], PrA["L"] * PrB["R"])
# 箱 A を開けても B の周辺分布は変わらない（B を開けた人の統計は同じ）
# = 条件付き確率を A の結果で平均すると周辺分布に戻る
for b in "LR":
    avg = sum(PrA[a] * joint[(a, b)] / PrA[a] for a in "LR")
    assert np.isclose(avg, PrB[b])

# ---------------------------------------------------------------- 7. 光の圧力
c_light = 2.998e8
for Pw, Fexp in ((1e-3, 3.3e-12), (1e-9, 3.3e-18)):
    F = Pw / c_light  # 完全吸収の場合
    assert np.isclose(F, Fexp, rtol=0.02)
# 1 g の球に 1 mW の光を 1 s 当てたときの速度変化
dv = (1e-3 / c_light) * 1.0 / 1e-3
assert np.isclose(dv, 3.3e-9, rtol=0.02)


# ---------------------------------------------------------------- 8. 斜面を転がる球（図 fig-01-experiment の例）
# 一様な球が滑らずに転がると、mgh = (1/2) m v^2 + (1/2)(2/5) m r^2 (v/r)^2 = (7/10) m v^2
g = 9.8
h_slope = 0.10
v_roll = np.sqrt(10 * g * h_slope / 7)
assert abs(v_roll - 1.18) < 0.005

# ---------------------------------------------------------------- 9. 古典的な測定の模型（例：指針との相互作用）
# 系：調和振動子 (q, p)。指針：自由粒子 (Q, P)。測る物理量 A = q。
# 相互作用 H_int = g A(q,p) P を時間 T だけ働かせる（その間、系自身の運動は無視できるほど短いとする）。
# 正準方程式：dQ/dt = g A, dP/dt = -g P ∂A/∂Q = 0, dq/dt = g P ∂A/∂p, dp/dt = -g P ∂A/∂q
from scipy.integrate import solve_ivp


def rhs(t, y, gc):
    q_, p_, Q_, P_ = y
    A, dAdq, dAdp = q_, 1.0, 0.0
    return [gc * P_ * dAdp, -gc * P_ * dAdq, gc * A, 0.0]


gc, T = 2.0, 0.5
for P0 in (0.0, 0.3):
    sol = solve_ivp(rhs, (0, T), [0.7, -0.4, 0.0, P0], args=(gc,), rtol=1e-10, atol=1e-12)
    qT, pT, QT, PT = sol.y[:, -1]
    assert np.isclose(qT, 0.7)  # 測る量 A=q は変わらない
    assert np.isclose(QT, gc * 0.7 * T)  # 指針の位置 = g A T（値の記録）
    assert np.isclose(pT, -0.4 - gc * P0 * T)  # 共役な量 p の変化は -g P0 T（本文の符号）
    if P0 == 0.0:
        assert np.isclose(pT, -0.4)  # 指針の運動量を厳密に 0 に準備すれば擾乱は 0

# 数値例（本文）：g=1, T=0.5, A=2 なら Q(T)=1、目盛りを gT=0.5 で割って A=2
assert np.isclose(1.0 * 2.0 * 0.5, 1.0) and np.isclose(1.0 / (1.0 * 0.5), 2.0)

# リウヴィル方程式の符号：μ が流れに乗って運ばれる（μ(q,p,t)=μ0(φ_{-t}(q,p))）とき、
# 固定点での ∂μ/∂t = -{μ,H} = {H,μ}、流れに沿った dμ/dt = 0（調和振動子で数値微分）
m_, w_ = 1.0, 0.7
def back(q, p, t):  # 時間 t だけ逆にたどった点
    return q * np.cos(w_ * t) - p / (m_ * w_) * np.sin(w_ * t), p * np.cos(w_ * t) + m_ * w_ * q * np.sin(w_ * t)
mu0 = lambda q, p: np.exp(-((q - 1.3) ** 2) / 0.3 - (p + 0.2) ** 2 / 0.5)
mu = lambda q, p, t: mu0(*back(q, p, t))
q0_, p0_, t0_, h = 0.4, -0.9, 0.8, 1e-5
dmu_dt = (mu(q0_, p0_, t0_ + h) - mu(q0_, p0_, t0_ - h)) / (2 * h)
dmu_dq = (mu(q0_ + h, p0_, t0_) - mu(q0_ - h, p0_, t0_)) / (2 * h)
dmu_dp = (mu(q0_, p0_ + h, t0_) - mu(q0_, p0_ - h, t0_)) / (2 * h)
dH_dq, dH_dp = m_ * w_**2 * q0_, p0_ / m_
pb_mu_H = dmu_dq * dH_dp - dmu_dp * dH_dq
assert np.isclose(dmu_dt, -pb_mu_H, atol=1e-6)

print("ch01: all checks passed")
