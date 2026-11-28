"""付録A「数学の準備」の検算。

実行: python3 checks/appA_math.py

付録の各節（複素数、ベクトルと内積、演算子、トレースとテンソル積、確率、
無限次元、パウリ行列の公式集）に現れる式と数値例を、数値で確かめる。
複合系の基底の順序は |00>, |01>, |10>, |11>（A が左、B が右。np.kron(A, B)）。
"""
from fractions import Fraction as F
from itertools import product
from math import factorial

import numpy as np

rng = np.random.default_rng(2026)
I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = [sx, sy, sz]
k0 = np.array([1, 0], dtype=complex)
k1 = np.array([0, 1], dtype=complex)
kp = (k0 + k1) / np.sqrt(2)
km = (k0 - k1) / np.sqrt(2)
kpi = (k0 + 1j * k1) / np.sqrt(2)
kmi = (k0 - 1j * k1) / np.sqrt(2)
kron = np.kron
N_OK = 0


def ok(cond, msg):
    """条件を確かめ、通った数を数える。"""
    global N_OK
    assert cond, "FAILED: " + msg
    N_OK += 1


def close(a, b, tol=1e-10):
    return np.allclose(a, b, atol=tol)


def dag(m):
    return np.asarray(m).conj().T


def proj(v):
    return np.outer(v, v.conj())


def rand_c(*shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def rand_herm(d):
    m = rand_c(d, d)
    return (m + dag(m)) / 2


def rand_unitary(d):
    q, _ = np.linalg.qr(rand_c(d, d))
    return q


def expm_herm(h, c):
    """エルミート行列 h に対して exp(c h) をスペクトル分解で計算する。"""
    w, v = np.linalg.eigh(h)
    return v @ np.diag(np.exp(c * w)) @ dag(v)


def expm_series(m, n=60):
    """べき級数による行列の指数関数。"""
    out = np.eye(m.shape[0], dtype=complex)
    term = np.eye(m.shape[0], dtype=complex)
    for k in range(1, n):
        term = term @ m / k
        out = out + term
    return out


def unit(theta, phi):
    return np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])


def sig(n):
    return n[0] * sx + n[1] * sy + n[2] * sz


def up(theta, phi):
    return np.array([np.cos(theta / 2), np.exp(1j * phi) * np.sin(theta / 2)])


def down(theta, phi):
    return np.array([np.sin(theta / 2), -np.exp(1j * phi) * np.cos(theta / 2)])


# ---------------------------------------------------------------- A.1 複素数
def check_complex():
    for _ in range(20):
        z, w = rand_c(), rand_c()
        ok(close((z * w).conjugate(), z.conjugate() * w.conjugate()), "(zw)^* = z^* w^*")
        ok(close((z + w).conjugate(), z.conjugate() + w.conjugate()), "(z+w)^*")
        ok(close(abs(z) ** 2, (z.conjugate() * z).real), "|z|^2 = z^* z")
        ok(abs((z.conjugate() * z).imag) < 1e-14, "z^* z は実数")
        ok(close(abs(z * w), abs(z) * abs(w)), "|zw| = |z||w|")
        ok(close(1 / z, z.conjugate() / abs(z) ** 2), "1/z = z^*/|z|^2")
        ok(close(z + z.conjugate(), 2 * z.real), "z + z^* = 2 Re z")
        ok(close(z - z.conjugate(), 2j * z.imag), "z - z^* = 2i Im z")
        ok(close(abs(z + w) ** 2, abs(z) ** 2 + abs(w) ** 2 + 2 * (z.conjugate() * w).real), "|z+w|^2 の展開")
        ok(abs(z + w) <= abs(z) + abs(w) + 1e-12, "三角不等式")
        g, g2 = rng.uniform(-np.pi, np.pi, 2)
        ok(close(np.exp(1j * g), np.cos(g) + 1j * np.sin(g)), "オイラーの公式")
        ok(close(abs(np.exp(1j * g)), 1), "|e^{ig}| = 1")
        ok(close(np.exp(1j * g) * np.exp(1j * g2), np.exp(1j * (g + g2))), "指数法則")
        ok(close(np.exp(1j * g).conjugate(), np.exp(-1j * g)), "(e^{ig})^* = e^{-ig}")
        ok(close(np.cos(g), (np.exp(1j * g) + np.exp(-1j * g)) / 2), "cos を指数関数で")
        ok(close(np.sin(g), (np.exp(1j * g) - np.exp(-1j * g)) / 2j), "sin を指数関数で")
        ok(close(z, abs(z) * np.exp(1j * np.angle(z))), "極形式")
    # オイラーの公式：べき級数の部分和
    g = 0.7
    s = sum((1j * g) ** n / factorial(n) for n in range(30))
    ok(close(s, np.cos(g) + 1j * np.sin(g)), "べき級数とオイラーの公式")
    ok(close(np.exp(1j * np.pi), -1) and close(np.exp(1j * np.pi / 2), 1j), "e^{i pi} = -1, e^{i pi/2} = i")
    # 例：z = 1 + i
    z = 1 + 1j
    ok(close(abs(z), np.sqrt(2)) and close(np.angle(z), np.pi / 4), "1+i の絶対値と偏角")
    ok(close(z, np.sqrt(2) * np.exp(1j * np.pi / 4)), "1+i の極形式")
    ok(close(z ** 2, 2j) and close((np.sqrt(2)) ** 2 * np.exp(1j * np.pi / 2), 2j), "(1+i)^2 = 2i")
    ok(close(1 / z, (1 - 1j) / 2), "1/(1+i) = (1-i)/2")
    ok(close(z.conjugate() * z, 2), "z^* z = 2")
    # 例：干渉項
    for ph in np.linspace(0, 2 * np.pi, 13):
        ok(close(abs(1 / np.sqrt(2) + np.exp(1j * ph) / np.sqrt(2)) ** 2, 1 + np.cos(ph)), "|z+w|^2 = 1 + cos(phi)")


# ------------------------------------------------------ A.2 ベクトルと内積
def check_vector():
    u = np.array([1, 1j])
    v = np.array([1 + 1j, 2])
    ok(close(np.vdot(u, v), 1 - 1j), "<u|v> = 1 - i")
    ok(close(np.vdot(v, u), 1 + 1j), "<v|u> = 1 + i")
    ok(close(np.vdot(u, u), 2) and close(np.vdot(v, v), 6), "ノルムの 2 乗 2, 6")
    ok(close(abs(np.vdot(u, v)) ** 2, 2) and 2 <= 12, "コーシー–シュワルツの例")
    # 規格化
    ok(close(np.linalg.norm(u / np.sqrt(2)), 1), "u の規格化")
    # 基底 |+>, |-> での展開
    cp, cm = np.vdot(kp, u), np.vdot(km, u)
    ok(close(cp, (1 + 1j) / np.sqrt(2)) and close(cm, (1 - 1j) / np.sqrt(2)), "展開係数")
    ok(close(cp * kp + cm * km, u), "展開の復元")
    ok(close(abs(cp) ** 2 + abs(cm) ** 2, 2), "パーセバルの等式")
    # 外積
    ok(close(np.outer(u, v.conj()), np.array([[1 - 1j, 2], [1 + 1j, 2j]])), "外積 |u><v| の行列")
    w = rand_c(2)
    ok(close(np.outer(u, v.conj()) @ w, u * np.vdot(v, w)), "(|u><v|)|w> = |u><v|w>")
    ok(close(proj(kp) + proj(km), I2), "完全性関係（|+>, |->）")
    ok(close(proj(kpi) + proj(kmi), I2), "完全性関係（|+i>, |-i>）")
    # 一般の性質
    for d in (2, 3, 5):
        for _ in range(10):
            a, b, c = rand_c(d), rand_c(d), rand_c(d)
            z = rand_c()
            ok(close(np.vdot(a, z * b + c), z * np.vdot(a, b) + np.vdot(a, c)), "第 2 引数について線形")
            ok(close(np.vdot(z * a + c, b), z.conjugate() * np.vdot(a, b) + np.vdot(c, b)), "第 1 引数について反線形")
            ok(close(np.vdot(b, a), np.vdot(a, b).conjugate()), "<v|u> = <u|v>^*")
            ok(np.vdot(a, a).real >= 0 and abs(np.vdot(a, a).imag) < 1e-12, "<u|u> >= 0")
            ok(abs(np.vdot(a, b)) ** 2 <= (np.vdot(a, a) * np.vdot(b, b)).real + 1e-12, "コーシー–シュワルツ")
            ok(np.linalg.norm(a + b) <= np.linalg.norm(a) + np.linalg.norm(b) + 1e-12, "三角不等式")
            # 証明で使うベクトル w = v - (<u|v>/<u|u>) u は u に直交する
            wv = b - np.vdot(a, b) / np.vdot(a, a) * a
            ok(close(np.vdot(a, wv), 0), "証明のベクトル w は u に直交")
            ok(close(np.vdot(wv, wv), np.vdot(b, b) - abs(np.vdot(a, b)) ** 2 / np.vdot(a, a)), "<w|w> の式")
            # 等号成立：平行なとき
            ok(close(abs(np.vdot(a, z * a)) ** 2, np.vdot(a, a) * np.vdot(z * a, z * a)), "等号成立")
            # 正規直交基底での完全性とパーセバル
            q = rand_unitary(d)
            ok(close(sum(proj(q[:, j]) for j in range(d)), np.eye(d)), "完全性関係")
            ok(close(sum(abs(np.vdot(q[:, j], a)) ** 2 for j in range(d)), np.vdot(a, a)), "パーセバル")
            ok(close(np.vdot(a, b), sum(np.vdot(a, q[:, j]) * np.vdot(q[:, j], b) for j in range(d))), "完全性の挿入")
    # グラム–シュミットの直交化
    d = 4
    vs = [rand_c(d) for _ in range(d)]
    es = []
    for x in vs:
        y = x - sum(np.vdot(e, x) * e for e in es)
        es.append(y / np.linalg.norm(y))
    g = np.array([[np.vdot(a, b) for b in es] for a in es])
    ok(close(g, np.eye(d)), "グラム–シュミットで正規直交系が得られる")
    # 例：(1,1,0), (1,0,1) の直交化
    x1, x2 = np.array([1, 1, 0.0]), np.array([1, 0, 1.0])
    e1 = x1 / np.linalg.norm(x1)
    y2 = x2 - np.vdot(e1, x2) * e1
    ok(close(y2, np.array([0.5, -0.5, 1])), "グラム–シュミットの例：v2' = (1/2, -1/2, 1)")
    ok(close(y2 / np.linalg.norm(y2), np.array([1, -1, 2]) / np.sqrt(6)), "グラム–シュミットの例：e2")


# ------------------------------------------------------------- A.3 演算子
def check_operator():
    # 行列要素と外積による展開
    for d in (2, 3, 4):
        a, b = rand_c(d, d), rand_c(d, d)
        q = rand_unitary(d)
        elems = np.array([[np.vdot(q[:, j], a @ q[:, k]) for k in range(d)] for j in range(d)])
        rebuilt = sum(elems[j, k] * np.outer(q[:, j], q[:, k].conj()) for j in range(d) for k in range(d))
        ok(close(rebuilt, a), "A = sum A_jk |e_j><e_k|")
        prod_elems = np.array([[np.vdot(q[:, j], a @ b @ q[:, k]) for k in range(d)] for j in range(d)])
        belems = np.array([[np.vdot(q[:, j], b @ q[:, k]) for k in range(d)] for j in range(d)])
        ok(close(prod_elems, elems @ belems), "積の行列要素は行列の積")
        # エルミート共役
        u, v = rand_c(d), rand_c(d)
        ok(close(np.vdot(u, dag(a) @ v), np.vdot(v, a @ u).conjugate()), "<u|A^dag|v> = <v|A|u>^*")
        ok(close(dag(a @ b), dag(b) @ dag(a)), "(AB)^dag = B^dag A^dag")
        ok(close(dag(dag(a)), a), "(A^dag)^dag = A")
        z = rand_c()
        ok(close(dag(z * a), z.conjugate() * dag(a)), "(cA)^dag = c^* A^dag")
        ok(close(dag(np.outer(u, v.conj())), np.outer(v, u.conj())), "(|u><v|)^dag = |v><u|")
        ok(close((a @ u).conj(), u.conj() @ dag(a)), "A|u> のブラは <u|A^dag")
        # エルミート演算子：期待値が実数
        h = rand_herm(d)
        ok(abs(np.vdot(u, h @ u).imag) < 1e-12, "エルミートなら <u|A|u> は実数")
        # A = H + iK の分解
        hh, kk = (a + dag(a)) / 2, (a - dag(a)) / 2j
        ok(close(hh, dag(hh)) and close(kk, dag(kk)) and close(hh + 1j * kk, a), "A = H + iK（H, K はエルミート）")
        # ユニタリ：内積の保存、列が正規直交、固有値の絶対値 1
        uu = rand_unitary(d)
        ok(close(dag(uu) @ uu, np.eye(d)) and close(uu @ dag(uu), np.eye(d)), "U^dag U = U U^dag = I")
        ok(close(np.vdot(uu @ u, uu @ v), np.vdot(u, v)), "ユニタリは内積を保つ")
        ok(close(abs(np.linalg.eigvals(uu)), 1), "ユニタリの固有値の絶対値は 1")
        # B^dag B は半正定値
        m = dag(b) @ b
        ok(np.vdot(u, m @ u).real >= -1e-12 and close(np.vdot(u, m @ u), np.linalg.norm(b @ u) ** 2), "<u|B^dag B|u> = ||Bu||^2")
        ok(np.all(np.linalg.eigvalsh(m) >= -1e-12), "B^dag B の固有値は非負")
        # 射影演算子：部分空間の正規直交基底から
        r = max(1, d - 1)
        p = sum(proj(q[:, j]) for j in range(r))
        ok(close(p @ p, p) and close(dag(p), p), "P^2 = P = P^dag")
        ev = np.sort(np.linalg.eigvalsh(p))
        ok(close(ev, np.array([0] * (d - r) + [1] * r)), "射影演算子の固有値は 0 か 1")
        pc = np.eye(d) - p
        ok(close(pc @ pc, pc) and close(p @ pc, np.zeros((d, d))), "I - P も射影で P(I-P) = 0")
        ok(close(np.vdot(u, p @ u), np.linalg.norm(p @ u) ** 2), "<u|P|u> = ||Pu||^2 >= 0")
    # 2x2 の例
    a = np.array([[2, 1 - 1j], [1 + 1j, 3]])
    ok(close(a, dag(a)), "例のエルミート行列")
    w, vv = np.linalg.eigh(a)
    ok(close(w, [1, 4]), "固有値 1, 4")
    e4 = np.array([1 - 1j, 2]) / np.sqrt(6)
    e1 = np.array([-2, 1 + 1j]) / np.sqrt(6)
    ok(close(a @ e4, 4 * e4) and close(a @ e1, 1 * e1), "固有ベクトル")
    ok(close(np.vdot(e4, e1), 0) and close(np.vdot(e4, e4), 1) and close(np.vdot(e1, e1), 1), "固有ベクトルは正規直交")
    ok(close(4 * proj(e4) + 1 * proj(e1), a), "スペクトル分解の復元")
    ok(close(proj(e4), np.array([[2, 2 - 2j], [2 + 2j, 4]]) / 6), "P_4 の行列")
    ok(close(proj(e1), np.array([[4, -2 + 2j], [-2 - 2j, 2]]) / 6), "P_1 の行列")
    # 特性方程式 lambda^2 - 5 lambda + 4 = 0
    ok(close(np.trace(a), 5) and close(np.linalg.det(a), 4), "トレース 5、行列式 4")
    ok(close(np.roots([1, -5, 4]), [4, 1]), "特性方程式の根")
    had = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    ok(close(dag(had) @ had, I2), "例のユニタリ行列")
    ok(close(had @ k0, kp) and close(had @ k1, km), "例のユニタリ行列は |0>,|1> を |+>,|-> に写す")
    ok(close(np.linalg.eigvalsh(had), [-1, 1]), "その固有値は ±1")
    ph = np.diag([np.exp(-0.3j), np.exp(0.3j)])
    ok(close(dag(ph) @ ph, I2) and not close(ph, dag(ph)), "位相の対角行列はユニタリだがエルミートでない")
    pp = proj(kp)
    ok(close(pp, np.array([[1, 1], [1, 1]]) / 2) and close(pp @ pp, pp), "射影 |+><+|")
    ok(close(pp @ np.array([1, 0]), np.array([0.5, 0.5])), "|+><+| を |0> に作用")
    m = np.array([[2, 1], [1, 1]], dtype=complex)
    ok(np.all(np.linalg.eigvalsh(m) > 0), "例の半正定値行列")
    ok(close(np.linalg.eigvalsh(m), [(3 - np.sqrt(5)) / 2, (3 + np.sqrt(5)) / 2]), "その固有値 (3 ± sqrt5)/2")
    ok(np.vdot(k1, sz @ k1).real < 0, "sigma_z は半正定値でない")
    # 実の回転行列は実の固有ベクトルを持たない（固有値 ±i）
    rot = np.array([[0, -1], [1, 0]], dtype=complex)
    ok(close(sorted(np.linalg.eigvals(rot), key=lambda z: z.imag), [-1j, 1j]), "90 度回転の固有値は ±i")
    ok(close(rot @ kpi, -1j * kpi) and close(rot @ kmi, 1j * kmi), "その固有ベクトル")
    # エルミート演算子：固有値は実数、異なる固有値の固有ベクトルは直交
    for d in (2, 3, 5):
        h = rand_herm(d)
        ev, evec = np.linalg.eig(h)  # エルミート性を使わない一般の解法
        ok(close(ev.imag, 0), "エルミート行列の固有値は実数")
        for j in range(d):
            for k in range(j + 1, d):
                ok(abs(np.vdot(evec[:, j], evec[:, k])) < 1e-8, "異なる固有値の固有ベクトルは直交")
        # 帰納法の鍵：固有ベクトルの直交補空間は不変
        w, v = np.linalg.eigh(h)
        e1 = v[:, 0]
        x = rand_c(d)
        x = x - np.vdot(e1, x) * e1
        ok(close(np.vdot(e1, h @ x), 0), "直交補空間は A で不変")
        # 直交補空間に制限した行列はエルミート
        basis = v[:, 1:] @ rand_unitary(d - 1)
        restricted = dag(basis) @ h @ basis
        ok(close(restricted, dag(restricted)), "制限した行列はエルミート")
        ok(close(np.sort(np.linalg.eigvalsh(restricted)), np.sort(w[1:])), "制限した行列の固有値は残りの固有値")
        # スペクトル分解
        ok(close(sum(w[j] * proj(v[:, j]) for j in range(d)), h), "A = sum lambda_k |e_k><e_k|")
        ok(close(h, v @ np.diag(w) @ dag(v)), "A = V D V^dag")
    # 縮退のある 3x3 の例
    a3 = np.array([[1, 1, 0], [1, 1, 0], [0, 0, 2]], dtype=complex)
    ok(close(np.linalg.eigvalsh(a3), [0, 2, 2]), "固有値 0, 2, 2")
    ok(close(np.poly(a3), [1, -4, 4, 0]), "特性多項式 lambda^3 - 4 lambda^2 + 4 lambda = lambda (lambda - 2)^2")
    f0 = np.array([1, -1, 0]) / np.sqrt(2)
    f1 = np.array([1, 1, 0]) / np.sqrt(2)
    f2 = np.array([0, 0, 1.0])
    p0 = proj(f0)
    p2 = proj(f1) + proj(f2)
    ok(close(p0, np.array([[1, -1, 0], [-1, 1, 0], [0, 0, 0]]) / 2), "P_0 の行列")
    ok(close(p2, np.array([[1, 1, 0], [1, 1, 0], [0, 0, 2]]) / 2), "P_2 の行列")
    ok(close(0 * p0 + 2 * p2, a3) and close(p0 + p2, np.eye(3)) and close(p0 @ p2, np.zeros((3, 3))), "A = 0 P_0 + 2 P_2")
    # 固有空間の別の正規直交基底でも同じ射影
    g1 = np.array([1, 1, np.sqrt(2)]) / 2
    g2 = np.array([1, 1, -np.sqrt(2)]) / 2
    ok(close(a3 @ g1, 2 * g1) and close(a3 @ g2, 2 * g2) and close(np.vdot(g1, g2), 0), "別の基底も固有値 2 の固有ベクトル")
    ok(close(proj(g1) + proj(g2), p2), "射影は固有空間の基底の選び方によらない")
    # 射影の公式 P_j = prod_{k != j} (A - a_k)/(a_j - a_k)
    ok(close((a3 - 0 * np.eye(3)) / (2 - 0), p2) and close((a3 - 2 * np.eye(3)) / (0 - 2), p0), "射影の多項式による表示")
    for d in (3, 4):
        h = rand_herm(d)
        w, v = np.linalg.eigh(h)
        for j in range(d):
            pj = np.eye(d, dtype=complex)
            for k in range(d):
                if k != j:
                    pj = pj @ (h - w[k] * np.eye(d)) / (w[j] - w[k])
            ok(close(pj, proj(v[:, j]), 1e-8), "射影の多項式による表示（一般）")
    # <u|K|u> = 0 がすべての u で成り立つエルミート K は 0（対偶：K != 0 なら固有ベクトルで非零）
    k = rand_herm(3)
    w, v = np.linalg.eigh(k)
    ok(max(abs(np.vdot(v[:, j], k @ v[:, j])) for j in range(3)) > 1e-6, "K != 0 なら <e|K|e> が 0 でない固有ベクトルがある")
    # 半正定値 ⇔ 固有値が非負（エルミートの場合）
    for _ in range(5):
        b = rand_c(3, 3)
        m = dag(b) @ b
        ok(np.all(np.linalg.eigvalsh(m) >= -1e-12), "半正定値の固有値は非負")
    # 同時対角化
    b3 = np.diag([1, 1, -1]).astype(complex)
    ok(close(a3 @ b3, b3 @ a3), "例の A と B は可換")
    for vec, ea, eb in ((f0, 0, 1), (f1, 2, 1), (f2, 2, -1)):
        ok(close(a3 @ vec, ea * vec) and close(b3 @ vec, eb * vec), "同時固有ベクトル")
    ok(close(b3 @ g1, g2) and not close(b3 @ g1, g1) and not close(b3 @ g1, -g1), "g1 は A の固有ベクトルだが B の固有ベクトルではない")
    # 一般：可換なエルミート行列を、証明の手順どおりに同時対角化する
    for d, degs in ((4, [2, 2]), (5, [3, 1, 1]), (6, [3, 2, 1])):
        q = rand_unitary(d)
        avals = np.repeat(np.arange(len(degs)) * 1.5 - 1, degs)
        a = q @ np.diag(avals) @ dag(q)
        blocks = np.zeros((d, d), dtype=complex)
        pos = 0
        for m in degs:
            blocks[pos:pos + m, pos:pos + m] = rand_herm(m)
            pos += m
        b = q @ blocks @ dag(q)
        ok(close(a @ b, b @ a), "A と B は可換")
        w, v = np.linalg.eigh(a)
        common = []
        pos = 0
        for m in degs:
            vj = v[:, pos:pos + m]  # A の固有空間の正規直交基底
            # B は固有空間を不変にする
            leak = b @ vj - vj @ (dag(vj) @ b @ vj)
            ok(close(leak, 0, 1e-8), "B は A の固有空間を固有空間に写す")
            bj = dag(vj) @ b @ vj
            ok(close(bj, dag(bj)), "制限した B はエルミート")
            wb, vb = np.linalg.eigh(bj)
            common.append(vj @ vb)
            pos += m
        c = np.hstack(common)
        ok(close(dag(c) @ c, np.eye(d), 1e-8), "同時固有ベクトルは正規直交基底")
        da, db = dag(c) @ a @ c, dag(c) @ b @ c
        ok(close(da, np.diag(np.diag(da)), 1e-8) and close(db, np.diag(np.diag(db)), 1e-8), "A も B も対角になる")
    # 逆：共通の固有基底を持てば可換
    q = rand_unitary(4)
    a = q @ np.diag(rng.normal(size=4)) @ dag(q)
    b = q @ np.diag(rng.normal(size=4)) @ dag(q)
    ok(close(a @ b, b @ a), "共通の固有基底を持てば可換")
    # 非可換の例
    ok(not close(sx @ sz, sz @ sx), "sigma_x と sigma_z は非可換")
    # 演算子の関数
    for d in (2, 3, 4):
        h = rand_herm(d)
        w, v = np.linalg.eigh(h)
        for n in (2, 3, 5):
            ok(close(np.linalg.matrix_power(h, n), v @ np.diag(w ** n) @ dag(v), 1e-8), "A^n = sum a^n P")
        t = 0.83
        u = expm_herm(h, -1j * t)
        ok(close(u, expm_series(-1j * t * h), 1e-8), "スペクトル分解による定義とべき級数の一致")
        ok(close(dag(u) @ u, np.eye(d)), "e^{-iHt} はユニタリ")
        ok(close(expm_herm(h, -1j * 0.4) @ expm_herm(h, -1j * 0.6), expm_herm(h, -1j * 1.0)), "U(t1)U(t2) = U(t1+t2)")
        # 微分 dU/dt = -iHU
        eps = 1e-6
        du = (expm_herm(h, -1j * (t + eps)) - expm_herm(h, -1j * (t - eps))) / (2 * eps)
        ok(close(du, -1j * h @ u, 1e-6), "dU/dt = -iHU")
    # S^2 = I のとき e^{-i theta S/2} = cos(theta/2) I - i sin(theta/2) S
    for _ in range(10):
        th, ph, ang = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi), rng.uniform(-7, 7)
        s = sig(unit(th, ph))
        ok(close(s @ s, I2), "(sigma.n)^2 = I")
        formula = np.cos(ang / 2) * I2 - 1j * np.sin(ang / 2) * s
        ok(close(expm_herm(s, -1j * ang / 2), formula) and close(expm_series(-1j * ang / 2 * s), formula), "回転の指数関数の公式")
        pplus, pminus = (I2 + s) / 2, (I2 - s) / 2
        ok(close(np.exp(-1j * ang / 2) * pplus + np.exp(1j * ang / 2) * pminus, formula), "射影による表示")
    th = 0.9
    ok(close(expm_series(-1j * th / 2 * sz), np.diag([np.exp(-1j * th / 2), np.exp(1j * th / 2)])), "e^{-i theta sigma_z/2}")
    ok(close(expm_series(-1j * th / 2 * sy), np.array([[np.cos(th / 2), -np.sin(th / 2)], [np.sin(th / 2), np.cos(th / 2)]])), "e^{-i theta sigma_y/2}")
    ok(close(expm_series(-1j * th / 2 * sx), np.array([[np.cos(th / 2), -1j * np.sin(th / 2)], [-1j * np.sin(th / 2), np.cos(th / 2)]])), "e^{-i theta sigma_x/2}")
    uy = expm_series(-1j * (np.pi / 2) / 2 * sy)
    ok(close(uy, np.array([[1, -1], [1, 1]]) / np.sqrt(2)), "theta = pi/2 の y 軸まわりの回転")
    ok(close(uy @ k0, kp) and close(uy @ k1, -km), "それは |0> を |+> に、|1> を -|-> に写す")
    ok(close(expm_series(-1j * np.pi * sy), -I2), "theta = 2 pi で -I")


# ------------------------------------------- A.4 トレース・テンソル積・部分トレース・シュミット分解
def ptrace_B(rho, dA, dB):
    return np.einsum("jkmk->jm", rho.reshape(dA, dB, dA, dB))


def ptrace_A(rho, dA, dB):
    return np.einsum("jkjm->km", rho.reshape(dA, dB, dA, dB))


def check_trace_tensor():
    for d in (2, 3, 4):
        a, b, c = rand_c(d, d), rand_c(d, d), rand_c(d, d)
        ok(close(np.trace(a @ b), np.trace(b @ a)), "Tr(AB) = Tr(BA)")
        ok(close(np.trace(a @ b @ c), np.trace(c @ a @ b)) and close(np.trace(a @ b @ c), np.trace(b @ c @ a)), "巡回性")
        ok(close(np.trace(a + 2j * b), np.trace(a) + 2j * np.trace(b)), "線形性")
        ok(close(np.trace(dag(a)), np.trace(a).conjugate()), "Tr(A^dag) = (Tr A)^*")
        q = rand_unitary(d)
        ok(close(sum(np.vdot(q[:, j], a @ q[:, j]) for j in range(d)), np.trace(a)), "トレースは基底によらない")
        ok(close(np.trace(dag(q) @ a @ q), np.trace(a)), "Tr(V^dag A V) = Tr A")
        u, v = rand_c(d), rand_c(d)
        ok(close(np.trace(np.outer(u, v.conj())), np.vdot(v, u)), "Tr(|psi><phi|) = <phi|psi>")
        ok(close(np.trace(a @ np.outer(u, v.conj())), np.vdot(v, a @ u)), "Tr(A|psi><phi|) = <phi|A|psi>")
        h = rand_herm(d)
        ok(close(np.trace(h), np.sum(np.linalg.eigvalsh(h))), "エルミート行列のトレースは固有値の和")
        ok(close(np.trace(a @ b - b @ a), 0), "交換子のトレースは 0")
    ok(close(np.trace(sx @ sy @ sz), 2j) and close(np.trace(sy @ sx @ sz), -2j), "巡回でない入れ替えでは変わる例")
    ok(close(np.trace(np.array([[2, 1 - 1j], [1 + 1j, 3]])), 5), "例：トレース 5 = 4 + 1")
    # テンソル積
    a = np.array([1, 2j])
    b = np.array([3, 1 - 1j])
    ok(close(kron(a, b), np.array([3, 1 - 1j, 6j, 2 + 2j])), "ベクトルのクロネッカー積の例")
    ok(close(kron(k0, k1), [0, 1, 0, 0]) and close(kron(k1, k0), [0, 0, 1, 0]), "|01>, |10>")
    xz = kron(sx, sz)
    ok(close(xz, np.array([[0, 0, 1, 0], [0, 0, 0, -1], [1, 0, 0, 0], [0, -1, 0, 0]])), "sigma_x ⊗ sigma_z の行列")
    ok(close(xz @ kron(k0, k1), -kron(k1, k1)), "(sigma_x ⊗ sigma_z)|01> = -|11>")
    ok(not close(kron(sx, sz), kron(sz, sx)), "A ⊗ B と B ⊗ A は一般に異なる")
    for dA, dB in ((2, 2), (2, 3), (3, 2)):
        A, B, C, D = rand_c(dA, dA), rand_c(dB, dB), rand_c(dA, dA), rand_c(dB, dB)
        p, q, r, s = rand_c(dA), rand_c(dB), rand_c(dA), rand_c(dB)
        ok(close(kron(A, B) @ kron(p, q), kron(A @ p, B @ q)), "(A⊗B)(psi⊗phi) = A psi ⊗ B phi")
        ok(close(kron(A, B) @ kron(C, D), kron(A @ C, B @ D)), "(A⊗B)(C⊗D) = AC ⊗ BD")
        ok(close(dag(kron(A, B)), kron(dag(A), dag(B))), "(A⊗B)^dag = A^dag ⊗ B^dag")
        ok(close(np.trace(kron(A, B)), np.trace(A) * np.trace(B)), "Tr(A⊗B) = Tr A Tr B")
        ok(close(np.vdot(kron(p, q), kron(r, s)), np.vdot(p, r) * np.vdot(q, s)), "テンソル積の内積")
        z = rand_c()
        ok(close(kron(z * p + r, q), z * kron(p, q) + kron(r, q)), "双線形性")
        ok(close(kron(np.eye(dA), B) @ kron(A, np.eye(dB)), kron(A, B)), "(I⊗B)(A⊗I) = A⊗B")
        ok(close(kron(A, np.eye(dB)) @ kron(np.eye(dA), B), kron(np.eye(dA), B) @ kron(A, np.eye(dB))), "A⊗I と I⊗B は可換")
        # 部分トレース
        rho = rand_c(dA * dB, dA * dB)
        ok(close(ptrace_B(kron(A, B), dA, dB), A * np.trace(B)), "Tr_B(A⊗B) = A Tr B")
        ok(close(ptrace_A(kron(A, B), dA, dB), B * np.trace(A)), "Tr_A(A⊗B) = B Tr A")
        ok(close(np.trace(kron(A, np.eye(dB)) @ rho), np.trace(A @ ptrace_B(rho, dA, dB))), "Tr[(X⊗I)rho] = Tr(X rho_A)")
        ok(close(np.trace(kron(np.eye(dA), B) @ rho), np.trace(B @ ptrace_A(rho, dA, dB))), "Tr[(I⊗Y)rho] = Tr(Y rho_B)")
        ok(close(np.trace(ptrace_B(rho, dA, dB)), np.trace(rho)), "部分トレースはトレースを保つ")
        ok(close(ptrace_B(np.outer(kron(p, q), kron(r, s).conj()), dA, dB), np.outer(p, r.conj()) * np.vdot(s, q)), "Tr_B(|a><a'|⊗|b><b'|) = |a><a'| <b'|b>")
        # 成分表示
        comp = np.array([[sum(rho[j * dB + k, jp * dB + k] for k in range(dB)) for jp in range(dA)] for j in range(dA)])
        ok(close(comp, ptrace_B(rho, dA, dB)), "部分トレースの成分表示")
    # ベル状態
    k = {"00": kron(k0, k0), "01": kron(k0, k1), "10": kron(k1, k0), "11": kron(k1, k1)}
    bell = {
        "Phi+": (k["00"] + k["11"]) / np.sqrt(2),
        "Phi-": (k["00"] - k["11"]) / np.sqrt(2),
        "Psi+": (k["01"] + k["10"]) / np.sqrt(2),
        "Psi-": (k["01"] - k["10"]) / np.sqrt(2),
    }
    rho = proj(bell["Phi+"])
    ok(close(rho, np.array([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]]) / 2), "|Phi+><Phi+| の行列")
    for name, vec in bell.items():
        ok(close(ptrace_B(proj(vec), 2, 2), I2 / 2) and close(ptrace_A(proj(vec), 2, 2), I2 / 2), f"{name} の縮約密度演算子は I/2")
    # 積状態
    p, q = rand_c(2), rand_c(2)
    p, q = p / np.linalg.norm(p), q / np.linalg.norm(q)
    ok(close(ptrace_B(proj(kron(p, q)), 2, 2), proj(p)), "積状態の縮約は |psi><psi|")
    # ブロックの規則
    r4 = rand_c(4, 4)
    blk = [[r4[0:2, 0:2], r4[0:2, 2:4]], [r4[2:4, 0:2], r4[2:4, 2:4]]]
    ok(close(ptrace_B(r4, 2, 2), np.array([[np.trace(blk[0][0]), np.trace(blk[0][1])], [np.trace(blk[1][0]), np.trace(blk[1][1])]])), "Tr_B は各ブロックのトレース")
    ok(close(ptrace_A(r4, 2, 2), blk[0][0] + blk[1][1]), "Tr_A は対角ブロックの和")
    # 特異値分解とシュミット分解
    for dA, dB in ((2, 2), (2, 3), (3, 2), (3, 3)):
        C = rand_c(dA, dB)
        C = C / np.linalg.norm(C)
        psi = C.reshape(-1)  # |Psi> = sum C_jk |j>|k>
        # 証明の手順：C^dag C のスペクトル分解から作る
        lam, V = np.linalg.eigh(dag(C) @ C)
        order = np.argsort(lam)[::-1]
        lam, V = lam[order], V[:, order]
        r = int(np.sum(lam > 1e-12))
        ok(r == min(dA, dB), "ランク")
        s = np.sqrt(lam[:r])
        U = np.stack([C @ V[:, k] / s[k] for k in range(r)], axis=1)
        ok(close(dag(U) @ U, np.eye(r), 1e-8), "|u_k> = C|v_k>/s_k は正規直交")
        ok(close(sum(s[k] * np.outer(U[:, k], V[:, k].conj()) for k in range(r)), C, 1e-8), "C = sum s_k |u_k><v_k|")
        ok(close(np.sort(s), np.sort(np.linalg.svd(C, compute_uv=False)[:r])), "特異値は numpy の SVD と一致")
        # シュミット分解：B 側のベクトルは v_k の成分の複素共役
        rebuilt = sum(s[k] * kron(U[:, k], V[:, k].conj()) for k in range(r))
        ok(close(rebuilt, psi, 1e-8), "シュミット分解の復元")
        ok(close(np.sum(s ** 2), 1), "シュミット係数の 2 乗和は 1")
        rhoA, rhoB = ptrace_B(proj(psi), dA, dB), ptrace_A(proj(psi), dA, dB)
        ok(close(rhoA, C @ dag(C)), "rho_A = C C^dag")
        ok(close(rhoB, (dag(C) @ C).T), "rho_B = (C^dag C)^T")
        ok(close(np.sort(np.linalg.eigvalsh(rhoA))[::-1][:r], lam[:r], 1e-8), "rho_A の固有値は s_k^2")
        ok(close(np.sort(np.linalg.eigvalsh(rhoB))[::-1][:r], lam[:r], 1e-8), "rho_B の固有値は s_k^2")
        ok(close(rhoA, sum(lam[k] * proj(U[:, k]) for k in range(r)), 1e-8), "rho_A = sum s_k^2 |u_k><u_k|")
        ok(close(rhoB, sum(lam[k] * proj(V[:, k].conj()) for k in range(r)), 1e-8), "rho_B = sum s_k^2 |v_k~><v_k~|")
    # 2x2 の例：C = (1/sqrt10) [[2,1],[1,2]]
    C = np.array([[2, 1], [1, 2]]) / np.sqrt(10)
    psi = C.reshape(-1).astype(complex)
    ok(close(np.vdot(psi, psi), 1), "例の状態は規格化されている")
    ok(close(dag(C) @ C, np.array([[5, 4], [4, 5]]) / 10), "C^dag C = (1/10)[[5,4],[4,5]]")
    ok(close(np.linalg.eigvalsh(dag(C) @ C), [0.1, 0.9]), "固有値 9/10, 1/10")
    ok(close(dag(C) @ C @ kp, 0.9 * kp) and close(dag(C) @ C @ km, 0.1 * km), "固有ベクトル |+>, |->")
    ok(close(C @ kp / (3 / np.sqrt(10)), kp) and close(C @ km / (1 / np.sqrt(10)), km), "u_1 = |+>, u_2 = |->")
    ok(close(3 / np.sqrt(10) * kron(kp, kp) + 1 / np.sqrt(10) * kron(km, km), psi), "例のシュミット分解")
    ok(close(ptrace_B(proj(psi), 2, 2), np.array([[5, 4], [4, 5]]) / 10), "例の rho_A")
    ok(close(np.linalg.svd(C, compute_uv=False), [3 / np.sqrt(10), 1 / np.sqrt(10)]), "例の特異値")
    # 積状態の判定：det C = 0 ⇔ シュミット係数が 1 個
    ok(abs(np.linalg.det(C)) > 1e-6, "例の状態はエンタングルしている")
    ok(close(np.linalg.det(C), 3 / 10), "det C = s_1 s_2 = 3/10")
    # 第6章の |w>：C = (1/2)[[1,1],[1,-1]] は特異値が等しい
    Cw = np.array([[1, 1], [1, -1]]) / 2
    ok(close(np.linalg.svd(Cw, compute_uv=False), [1 / np.sqrt(2)] * 2), "|w> のシュミット係数は 1/sqrt2 ずつ")
    # ベル状態 Phi+ は C = I/sqrt2
    ok(close(np.linalg.svd(np.eye(2) / np.sqrt(2), compute_uv=False), [1 / np.sqrt(2)] * 2), "Phi+ のシュミット係数")
    return bell


# ------------------------------------------------------------- A.5 確率
def check_probability():
    omega = range(1, 7)
    pr = {w: F(1, 6) for w in omega}
    parity = lambda w: "偶" if w % 2 == 0 else "奇"
    size = lambda w: "大" if w >= 4 else "小"
    group = lambda w: (w - 1) // 2  # {1,2}, {3,4}, {5,6}

    def joint(f, g):
        out = {}
        for w in omega:
            out[(f(w), g(w))] = out.get((f(w), g(w)), 0) + pr[w]
        return out

    def marg(j, idx):
        out = {}
        for key, val in j.items():
            out[key[idx]] = out.get(key[idx], 0) + val
        return out

    j = joint(parity, size)
    ok(j == {("偶", "大"): F(1, 3), ("偶", "小"): F(1, 6), ("奇", "大"): F(1, 6), ("奇", "小"): F(1, 3)}, "同時分布の表")
    ok(sum(j.values()) == 1, "同時分布の和は 1")
    ma, mb = marg(j, 0), marg(j, 1)
    ok(ma == {"偶": F(1, 2), "奇": F(1, 2)} and mb == {"大": F(1, 2), "小": F(1, 2)}, "周辺分布")
    cond = j[("偶", "大")] / mb["大"]
    ok(cond == F(2, 3), "Pr(偶 | 大) = 2/3")
    ok(j[("偶", "小")] / mb["小"] == F(1, 3), "Pr(偶 | 小) = 1/3")
    bayes = cond * mb["大"] / ma["偶"]
    ok(bayes == F(2, 3) and bayes == j[("偶", "大")] / ma["偶"], "ベイズの定理：Pr(大 | 偶) = 2/3")
    ok(j[("偶", "大")] != ma["偶"] * mb["大"], "偶奇と大小は独立でない（1/3 と 1/4）")
    ok(ma["偶"] * mb["大"] == F(1, 4), "周辺分布の積は 1/4")
    # 全確率の公式
    ok(sum(j[("偶", s)] / mb[s] * mb[s] for s in ("大", "小")) == F(1, 2), "全確率の公式")
    # 偶奇と組 {1,2},{3,4},{5,6} は独立
    j2 = joint(parity, group)
    m2a, m2b = marg(j2, 0), marg(j2, 1)
    ok(all(j2[(a, b)] == m2a[a] * m2b[b] == F(1, 6) for a in m2a for b in m2b), "偶奇と組は独立")
    # 期待値と分散
    ex = sum(w * pr[w] for w in omega)
    ok(ex == F(7, 2), "期待値 7/2")
    ex2 = sum(w * w * pr[w] for w in omega)
    ok(ex2 == F(91, 6) and ex2 - ex ** 2 == F(35, 12), "分散 35/12")
    ok(sum(w * pr[w] for w in omega if w % 2 == 0) / ma["偶"] == 4, "偶数という条件のもとでの期待値 4")
    # ±1 の値をとる確率変数 s(偶奇), t(大小) の相関
    s = lambda w: 1 if w % 2 == 0 else -1
    t = lambda w: 1 if w >= 4 else -1
    ok(sum(s(w) * pr[w] for w in omega) == 0 and sum(t(w) * pr[w] for w in omega) == 0, "X, Y の期待値は 0")
    ok(sum(s(w) * t(w) * pr[w] for w in omega) == F(1, 3), "積の期待値 1/3")
    # 手袋の例
    g = {("L", "R"): F(1, 2), ("R", "L"): F(1, 2), ("L", "L"): F(0), ("R", "R"): F(0)}
    ok(marg(g, 0)["L"] == F(1, 2) and g[("L", "R")] / marg(g, 0)["L"] == 1, "手袋：Pr(b=R | a=L) = 1")
    # 一つの確率空間上の 4 つの ±1 の確率変数は |S| <= 2 を満たす
    best = 0
    for a0, a1, b0, b1 in product((1, -1), repeat=4):
        best = max(best, abs(a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1))
    ok(best == 2, "決定論的な割り当てでは |S| <= 2")
    for _ in range(200):
        w = rng.dirichlet(np.ones(16))
        sval = sum(wk * (a0 * b0 + a0 * b1 + a1 * b0 - a1 * b1) for wk, (a0, a1, b0, b1) in zip(w, product((1, -1), repeat=4)))
        ok(abs(sval) <= 2 + 1e-12, "同時分布があれば |S| <= 2")
    # 量子力学：一重項状態で 2 sqrt 2
    psi = (kron(k0, k1) - kron(k1, k0)) / np.sqrt(2)
    A = [sz, sx]
    B = [-(sz + sx) / np.sqrt(2), (-sz + sx) / np.sqrt(2)]
    E = lambda x, y: np.vdot(psi, kron(A[x], B[y]) @ psi).real
    ok(close(E(0, 0) + E(0, 1) + E(1, 0) - E(1, 1), 2 * np.sqrt(2)), "量子力学では S = 2 sqrt 2")
    # 一つの測定の結果の確率は通常の確率分布
    v = rand_c(3)
    v = v / np.linalg.norm(v)
    q = rand_unitary(3)
    probs = [abs(np.vdot(q[:, j], v)) ** 2 for j in range(3)]
    ok(close(sum(probs), 1) and min(probs) >= 0, "ボルンの規則の確率は非負で和が 1")
    # 可換な射影の組は同時分布を与える
    pa = [np.diag([1, 1, 0]).astype(complex), np.diag([0, 0, 1]).astype(complex)]
    f0 = np.array([1, -1, 0]) / np.sqrt(2)
    pb = [proj(f0), np.eye(3) - proj(f0)]
    jq = np.array([[np.vdot(v, pj @ qk @ v).real for qk in pb] for pj in pa])
    ok(close(pa[0] @ pb[0], pb[0] @ pa[0]) and np.all(jq >= -1e-12) and close(jq.sum(), 1), "可換な射影は同時分布を与える")
    ok(close(jq.sum(axis=1), [np.vdot(v, pj @ v).real for pj in pa]), "その周辺分布はそれぞれのボルンの規則")
    ok(close(jq.sum(axis=0), [np.vdot(v, qk @ v).real for qk in pb]), "もう一方の周辺分布もボルンの規則")


# ----------------------------------------------------------- A.6 無限次元
def check_infinite():
    hbar = 1.0
    # 有限次元では [X, P] = i hbar I は不可能（トレース）
    for d in (2, 3, 6):
        x, p = rand_herm(d), rand_herm(d)
        ok(close(np.trace(x @ p - p @ x), 0) and not close(np.trace(1j * hbar * np.eye(d)), 0), "Tr[X,P] = 0 だが Tr(i hbar I) = i hbar d")
    # 離散化の例：X = diag(x_k), P = 中心差分
    for n, delta in ((8, 0.5), (200, 0.05)):
        xk = (np.arange(n) - n / 2) * delta
        X = np.diag(xk).astype(complex)
        P = np.zeros((n, n), dtype=complex)
        for k in range(n):
            if k + 1 < n:
                P[k, k + 1] = -1j * hbar / (2 * delta)
            if k - 1 >= 0:
                P[k, k - 1] = 1j * hbar / (2 * delta)
        ok(close(P, dag(P)), "差分の P はエルミート")
        comm = X @ P - P @ X
        expect = np.zeros((n, n), dtype=complex)
        for k in range(n):
            if k + 1 < n:
                expect[k, k + 1] = 1j * hbar / 2
            if k - 1 >= 0:
                expect[k, k - 1] = 1j * hbar / 2
        ok(close(comm, expect), "[X,P] は i hbar (psi_{k+1} + psi_{k-1})/2 を与える")
        ok(close(np.diag(comm), 0) and close(np.trace(comm), 0), "その対角成分は 0（トレース 0）")
    # 滑らかなベクトルに対しては i hbar psi に近い
    n, delta = 2000, 0.01
    xk = (np.arange(n) - n / 2) * delta
    psi = np.exp(-xk ** 2 / 2) * np.exp(1j * 1.3 * xk)
    avg = np.zeros(n, dtype=complex)
    avg[1:-1] = (psi[2:] + psi[:-2]) / 2
    err = np.max(np.abs(avg[1:-1] - psi[1:-1]))
    ok(err < 5e-4, "滑らかな psi では (psi_{k+1}+psi_{k-1})/2 は psi_k に近い")
    # 滑らかでないベクトル（1 点だけ 1）では i hbar psi にならない
    spike = np.zeros(9)
    spike[4] = 1
    ok((spike[5] + spike[3]) / 2 == 0 and spike[4] == 1, "1 点に集中したベクトルでは一致しない")
    # p のエルミート性（部分積分）：<phi|p psi> = <p phi|psi>
    x = np.linspace(-12, 12, 48001)
    dx = x[1] - x[0]
    phi = np.exp(-(x - 0.5) ** 2) * (1 + 0.3j * x)
    psi = np.exp(-x ** 2 / 2) * np.exp(0.7j * x)
    integ = lambda f: np.sum(f) * dx
    ppsi = -1j * hbar * np.gradient(psi, dx)
    pphi = -1j * hbar * np.gradient(phi, dx)
    ok(abs(integ(phi.conj() * ppsi) - integ(pphi.conj() * psi)) < 1e-6, "p のエルミート性")
    # [x, p] psi = i hbar psi
    comm = x * ppsi - (-1j * hbar * np.gradient(x * psi, dx))
    ok(np.max(np.abs(comm - 1j * hbar * psi)) < 1e-5, "[x,p] psi = i hbar psi")
    # 平面波は p の固有関数
    pw = np.exp(1j * 2.0 * x / hbar)
    ok(np.max(np.abs((-1j * hbar * np.gradient(pw, dx) - 2.0 * pw)[5:-5])) < 1e-4, "平面波は p の固有関数")
    ok(close(np.abs(pw) ** 2, 1), "平面波の絶対値の 2 乗は 1（規格化できない）")
    # デルタ関数の近似：幅 eps の矩形と f(x) = x^2
    x0 = 1.5
    for eps in (0.5, 0.1, 0.01):
        exact = ((x0 + eps / 2) ** 3 - (x0 - eps / 2) ** 3) / (3 * eps)
        ok(close(exact, x0 ** 2 + eps ** 2 / 12), "矩形近似の積分は x0^2 + eps^2/12")
    ok(close(1.5 ** 2 + 0.1 ** 2 / 12, 2.25 + 0.000833333333), "eps = 0.1 のとき 2.2508")
    # ガウス型の近似でも同じ極限
    for eps in (0.05, 0.01):
        g = np.exp(-(x - x0) ** 2 / (2 * eps ** 2)) / np.sqrt(2 * np.pi * eps ** 2)
        ok(abs(integ(g) - 1) < 1e-6 and abs(integ(g * x ** 2) - (x0 ** 2 + eps ** 2)) < 1e-6, "ガウス型の近似")
    # 離散化：psi_k = psi(x_k) sqrt(delta) とすると sum |psi_k|^2 が積分に近づく
    psi_n = np.exp(-x ** 2 / 2) / np.pi ** 0.25
    ok(abs(np.sum(np.abs(psi_n * np.sqrt(dx)) ** 2) - 1) < 1e-8, "離散化した成分の 2 乗和は 1")
    # 運動量表示：ガウス波束のフーリエ変換は規格化を保つ
    ps = np.linspace(-8, 8, 801)
    dp = ps[1] - ps[0]
    tilde = np.array([integ(np.exp(-1j * pp * x / hbar) * psi_n) for pp in ps]) / np.sqrt(2 * np.pi * hbar)
    ok(abs(np.sum(np.abs(tilde) ** 2) * dp - 1) < 1e-6, "運動量表示でも規格化されている")
    ok(np.max(np.abs(tilde - np.exp(-ps ** 2 / 2) / np.pi ** 0.25)) < 1e-6, "ガウス関数のフーリエ変換")


# ------------------------------------------------------- A.7 パウリ行列の公式集
def eps(j, k, l):
    return (j - k) * (k - l) * (l - j) / 2


def rodrigues(n, theta, r):
    return r * np.cos(theta) + np.cross(n, r) * np.sin(theta) + n * np.dot(n, r) * (1 - np.cos(theta))


def check_pauli(bell):
    for s in PAULI:
        ok(close(s, dag(s)) and close(s @ s, I2) and close(dag(s) @ s, I2), "エルミート・ユニタリ・2 乗が I")
        ok(close(np.trace(s), 0) and close(np.linalg.det(s), -1), "トレース 0、行列式 -1")
        ok(close(np.linalg.eigvalsh(s), [-1, 1]), "固有値 ±1")
    # 積の公式
    for j in range(3):
        for k in range(3):
            rhs = (1 if j == k else 0) * I2 + 1j * sum(eps(j, k, l) * PAULI[l] for l in range(3))
            ok(close(PAULI[j] @ PAULI[k], rhs), "sigma_j sigma_k = delta_jk I + i eps_jkl sigma_l")
            ok(close(PAULI[j] @ PAULI[k] - PAULI[k] @ PAULI[j], 2j * sum(eps(j, k, l) * PAULI[l] for l in range(3))), "交換関係")
            ok(close(PAULI[j] @ PAULI[k] + PAULI[k] @ PAULI[j], 2 * (1 if j == k else 0) * I2), "反交換関係")
            ok(close(np.trace(PAULI[j] @ PAULI[k]), 2 * (1 if j == k else 0)), "Tr(sigma_j sigma_k) = 2 delta_jk")
    ok(eps(0, 1, 2) == 1 and eps(1, 2, 0) == 1 and eps(2, 0, 1) == 1 and eps(1, 0, 2) == -1 and eps(0, 0, 1) == 0, "eps の値")
    ok(close(sx @ sy, 1j * sz) and close(sy @ sz, 1j * sx) and close(sz @ sx, 1j * sy), "sigma_x sigma_y = i sigma_z（巡回）")
    ok(close(sy @ sx, -1j * sz) and close(sz @ sy, -1j * sx) and close(sx @ sz, -1j * sy), "逆順は符号が反対")
    ok(close(sx @ sy @ sz, 1j * I2), "sigma_x sigma_y sigma_z = i I")
    # 基底への作用
    ok(close(sx @ k0, k1) and close(sx @ k1, k0), "sigma_x の作用")
    ok(close(sy @ k0, 1j * k1) and close(sy @ k1, -1j * k0), "sigma_y の作用")
    ok(close(sz @ k0, k0) and close(sz @ k1, -k1), "sigma_z の作用")
    # 固有ベクトル
    for s, vp, vm in ((sz, k0, k1), (sx, kp, km), (sy, kpi, kmi)):
        ok(close(s @ vp, vp) and close(s @ vm, -vm) and close(np.vdot(vp, vm), 0), "固有ベクトルの表")
        ok(close(proj(vp), (I2 + s) / 2) and close(proj(vm), (I2 - s) / 2), "射影 (I ± sigma)/2")
        ok(close(proj(vp) - proj(vm), s), "スペクトル分解")
    # (a.sigma)(b.sigma)
    for _ in range(20):
        a, b = rng.normal(size=3), rng.normal(size=3)
        ok(close(sig(a) @ sig(b), np.dot(a, b) * I2 + 1j * sig(np.cross(a, b))), "(a.sigma)(b.sigma) の公式")
        ok(close(sig(a) @ sig(b) - sig(b) @ sig(a), 2j * sig(np.cross(a, b))), "[a.sigma, b.sigma] = 2i (a×b).sigma")
        ok(close(sig(a) @ sig(b) + sig(b) @ sig(a), 2 * np.dot(a, b) * I2), "反交換子 = 2 a.b I")
        ok(close(np.trace(sig(a) @ sig(b)), 2 * np.dot(a, b)), "Tr[(a.sigma)(b.sigma)] = 2 a.b")
        # 2x2 行列の展開
        m = rand_c(2, 2)
        rebuilt = (np.trace(m) * I2 + sum(np.trace(m @ s) * s for s in PAULI)) / 2
        ok(close(rebuilt, m), "2x2 行列のパウリ行列による展開")
        h = rand_herm(2)
        coef = [np.trace(h) / 2] + [np.trace(h @ s) / 2 for s in PAULI]
        ok(close(np.imag(coef), 0), "エルミート行列の展開係数は実数")
        a0, av = coef[0].real, np.real(coef[1:])
        ok(close(np.linalg.eigvalsh(h), [a0 - np.linalg.norm(av), a0 + np.linalg.norm(av)]), "固有値 a0 ± |a|")
        # n 方向
        th, ph = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
        n = unit(th, ph)
        sn = sig(n)
        ok(close(sn, np.array([[np.cos(th), np.exp(-1j * ph) * np.sin(th)], [np.exp(1j * ph) * np.sin(th), -np.cos(th)]])), "sigma.n の行列")
        ok(close(sn @ sn, I2), "(sigma.n)^2 = I")
        u, dn = up(th, ph), down(th, ph)
        ok(close(sn @ u, u) and close(sn @ dn, -dn), "n 方向の固有状態")
        ok(close(np.vdot(u, dn), 0) and close(np.vdot(u, u), 1) and close(np.vdot(dn, dn), 1), "正規直交")
        ok(close(proj(u), (I2 + sn) / 2) and close(proj(dn), (I2 - sn) / 2), "射影 (I ± sigma.n)/2")
        ok(close([np.vdot(u, s @ u).real for s in PAULI], n), "<sigma> = n")
        th2, ph2 = rng.uniform(0, np.pi), rng.uniform(0, 2 * np.pi)
        m_ = unit(th2, ph2)
        ok(close(np.vdot(u, sig(m_) @ u), np.dot(n, m_)), "<up_n| sigma.m |up_n> = n.m")
        ok(close(abs(np.vdot(up(th2, ph2), u)) ** 2, (1 + np.dot(n, m_)) / 2), "|<up_m|up_n>|^2 = (1 + n.m)/2")
        ok(close(abs(np.vdot(down(th2, ph2), u)) ** 2, (1 - np.dot(n, m_)) / 2), "|<down_m|up_n>|^2 = (1 - n.m)/2")
        # 密度演算子
        r = rng.normal(size=3)
        r = r / np.linalg.norm(r) * rng.uniform(0, 1)
        rho = (I2 + sig(r)) / 2
        ok(close([np.trace(rho @ s).real for s in PAULI], r) and close(np.trace(rho), 1), "Tr(rho sigma_j) = r_j")
        ok(close(np.linalg.eigvalsh(rho), [(1 - np.linalg.norm(r)) / 2, (1 + np.linalg.norm(r)) / 2]), "rho の固有値 (1 ± |r|)/2")
        ok(close(np.trace(rho @ rho), (1 + np.dot(r, r)) / 2), "Tr rho^2 = (1 + |r|^2)/2")
        # 回転
        ang = rng.uniform(-2 * np.pi, 2 * np.pi)
        U = np.cos(ang / 2) * I2 - 1j * np.sin(ang / 2) * sn
        ok(close(U, expm_series(-1j * ang / 2 * sn)), "U_n(theta) = exp(-i theta sigma.n/2)")
        ok(close(dag(U) @ U, I2) and close(np.linalg.det(U), 1), "U はユニタリで行列式 1")
        ok(close(U @ sig(r) @ dag(U), sig(rodrigues(n, ang, r))), "U (r.sigma) U^dag = (R r).sigma（ロドリゲスの回転公式）")
        ok(close(U @ rho @ dag(U), (I2 + sig(rodrigues(n, ang, r))) / 2), "密度演算子のブロッホベクトルが回転する")
        ok(close(np.linalg.norm(rodrigues(n, ang, r)), np.linalg.norm(r)) and close(rodrigues(n, ang, n), n), "回転は長さを保ち、軸を動かさない")
        # 一重項状態
        psi = bell["Psi-"]
        ok(close(np.vdot(psi, kron(sig(n), sig(m_)) @ psi), -np.dot(n, m_)), "一重項の相関 -a.b")
        ok(close(kron(U, U) @ psi, psi), "(U⊗U)|Psi-> = |Psi->")
        ok(close(kron(I2, U) @ psi, kron(dag(U), I2) @ psi), "(I⊗U)|Psi-> = (U^dag⊗I)|Psi->")
        rot = (kron(u, dn) - kron(dn, u)) / np.sqrt(2)
        ok(close(psi, -np.exp(-1j * ph) * rot), "一重項状態の回転不変性の式")
        ok(close(np.vdot(bell["Phi+"], kron(sig(n), sig(m_)) @ bell["Phi+"]), n[0] * m_[0] - n[1] * m_[1] + n[2] * m_[2]), "Phi+ の相関")
        vg = rand_unitary(2)
        ok(close(kron(vg, vg) @ psi, np.linalg.det(vg) * psi), "(V⊗V)|Psi-> = det(V)|Psi->")
    # z 軸まわりの回転
    th = 0.77
    Uz = np.diag([np.exp(-1j * th / 2), np.exp(1j * th / 2)])
    ok(close(Uz @ sx @ dag(Uz), np.cos(th) * sx + np.sin(th) * sy), "z 軸まわり：sigma_x → cos sigma_x + sin sigma_y")
    ok(close(Uz @ sy @ dag(Uz), -np.sin(th) * sx + np.cos(th) * sy), "z 軸まわり：sigma_y → -sin sigma_x + cos sigma_y")
    ok(close(Uz @ sz @ dag(Uz), sz), "z 軸まわり：sigma_z は不変")
    ok(close(rodrigues(np.array([0, 0, 1.0]), th, np.array([1.0, 0, 0])), [np.cos(th), np.sin(th), 0]), "ロドリゲスの公式（z 軸）")
    # 状態の回転：|up_n(theta, phi)> → 方位角が phi + 回転角（全体の位相を除く）
    a, b = 1.1, 0.4
    ok(close(Uz @ up(a, b), np.exp(-1j * th / 2) * up(a, b + th)), "z 軸まわりの回転で方位角が増える")
    # y 軸まわりの回転で |0> から |up_n(theta, 0)>
    Uy = np.cos(a / 2) * I2 - 1j * np.sin(a / 2) * sy
    ok(close(Uy @ k0, up(a, 0)), "y 軸まわりに theta 回すと |0> が (theta, 0) 方向の上向きになる")
    ok(close(Uz_phi(b) @ Uy @ k0, np.exp(-1j * b / 2) * up(a, b)), "U_z(phi) U_y(theta)|0> = e^{-i phi/2}|up_n>")
    ok(close(np.cos(np.pi) * I2 - 1j * np.sin(np.pi) * sz, -I2), "2 pi 回転は -I")
    # ベル状態の表
    XX, YY, ZZ = kron(sx, sx), kron(sy, sy), kron(sz, sz)
    table = {"Phi+": (+1, -1, +1), "Phi-": (-1, +1, +1), "Psi+": (+1, +1, -1), "Psi-": (-1, -1, -1)}
    for name, (ex, ey, ez) in table.items():
        v = bell[name]
        ok(close(XX @ v, ex * v) and close(YY @ v, ey * v) and close(ZZ @ v, ez * v), f"{name} の固有値")
        ok(ex * ey * ez == -1, "3 つの固有値の積は -1")
    ok(close(XX @ YY, -ZZ), "(sx⊗sx)(sy⊗sy) = -sz⊗sz")
    ok(close(XX @ ZZ, ZZ @ XX) and close(XX @ YY, YY @ XX) and close(YY @ ZZ, ZZ @ YY), "3 つは互いに可換")
    names = list(bell)
    gram = np.array([[np.vdot(bell[a_], bell[b_]) for b_ in names] for a_ in names])
    ok(close(gram, np.eye(4)), "ベル状態は正規直交基底")
    ok(close(sum(proj(bell[a_]) for a_ in names), np.eye(4)), "ベル状態の完全性")
    ok(close(kron(sz, I2) @ bell["Phi+"], bell["Phi-"]), "(sz⊗I)|Phi+> = |Phi->")
    ok(close(kron(sx, I2) @ bell["Phi+"], bell["Psi+"]), "(sx⊗I)|Phi+> = |Psi+>")
    ok(close(kron(sy, I2) @ bell["Phi+"], -1j * bell["Psi-"]), "(sy⊗I)|Phi+> = -i|Psi->")
    ok(close(kron(sx @ sz, I2) @ bell["Phi+"], -bell["Psi-"]), "(sx sz⊗I)|Phi+> = -|Psi->")
    ok(close(kron(sz @ sx, I2) @ bell["Phi+"], bell["Psi-"]), "(sz sx⊗I)|Phi+> = |Psi->")
    # |Phi+> を |±> で書く
    ok(close(bell["Phi+"], (kron(kp, kp) + kron(km, km)) / np.sqrt(2)), "|Phi+> = (|++> + |-->)/sqrt2")
    ok(close(bell["Psi-"], -(kron(kp, km) - kron(km, kp)) / np.sqrt(2)), "|Psi-> = -(|+-> - |-+>)/sqrt2")
    # (A⊗I)|Phi+> = (I⊗A^T)|Phi+>
    m = rand_c(2, 2)
    ok(close(kron(m, I2) @ bell["Phi+"], kron(I2, m.T) @ bell["Phi+"]), "(A⊗I)|Phi+> = (I⊗A^T)|Phi+>")


def check_text_extras(bell):
    """本文の例・証明に現れる個別の等式で、上の関数に含まれていないもの。"""
    I2 = np.eye(2)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]])
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    k0 = np.array([1, 0], dtype=complex)
    k1 = np.array([0, 1], dtype=complex)
    kp = (k0 + k1) / np.sqrt(2)
    km = (k0 - k1) / np.sqrt(2)
    kron = np.kron
    # 例 ex:A-special
    a = np.array([[2, 1 - 1j], [1 + 1j, 3]])
    u = np.array([1, 1j])
    ok(close(a @ u, [3 + 1j, 1 + 4j]), "A|u> = (3+i, 1+4i)")
    ok(close(np.vdot(u, a @ u), 7), "<u|A|u> = 7")
    bs = np.array([[1, 1j], [1j, 1]]) / np.sqrt(2)
    ok(close(dag(bs) @ bs, I2) and close(bs @ dag(bs), I2) and not close(bs, dag(bs)), "ビームスプリッターの行列はユニタリでエルミートでない")
    ok(close(np.outer(kp, kp.conj()) @ k0, kp / np.sqrt(2)), "|+><+|0> = |+>/sqrt2")
    m = np.array([[2, 1], [1, 1]], dtype=complex)
    for _ in range(20):
        w = rand_c(2)
        ok(close(np.vdot(w, m @ w), abs(w[0]) ** 2 + abs(w[0] + w[1]) ** 2), "<u|M|u> = |u1|^2 + |u1+u2|^2")
    # 対角化できない行列
    nil = np.array([[0, 1], [0, 0]], dtype=complex)
    ok(close(np.linalg.eigvals(nil), [0, 0]) and np.linalg.matrix_rank(nil) == 1, "[[0,1],[0,0]] の固有値は 0 だけで固有空間は 1 次元")
    # 例 ex:A-degenerate, ex:A-simultaneous
    a3 = np.array([[1, 1, 0], [1, 1, 0], [0, 0, 2]], dtype=complex)
    b3 = np.diag([1, 1, -1]).astype(complex)
    g2 = np.array([1, 1, np.sqrt(2)]) / 2
    g3 = np.array([1, 1, -np.sqrt(2)]) / 2
    ok(close(a3 / 2, np.outer(g2, g2) + np.outer(g3, g3)), "P_2 = A/2 = |g2><g2| + |g3><g3|")
    ok(close(b3 @ g2, g3), "B|g2> = |g3>")
    e = [np.array([1, -1, 0]) / np.sqrt(2), np.array([1, 1, 0]) / np.sqrt(2), np.array([0, 0, 1.0])]
    pairs = [(0, 1), (2, 1), (2, -1)]
    ok(all(close(a3 @ v, x * v) and close(b3 @ v, y * v) for v, (x, y) in zip(e, pairs)), "同時固有値の組 (0,1), (2,1), (2,-1)")
    # 定理 thm:A-spectral-cor の 1 と 3
    h = rand_herm(4)
    lam, v = np.linalg.eigh(h)
    ok(close(dag(v) @ v, np.eye(4)) and close(v @ np.diag(lam) @ dag(v), h), "A = V D V^dag")
    w = rand_c(4)
    w = w / np.linalg.norm(w)
    q = np.vdot(w, h @ w).real
    ok(lam[0] - 1e-12 <= q <= lam[-1] + 1e-12 and close(q, sum(lam[k] * abs(np.vdot(v[:, k], w)) ** 2 for k in range(4))), "期待値は固有値の重み付き平均")
    mm = rand_c(3, 3)
    hh, kk = (mm + dag(mm)) / 2, (mm - dag(mm)) / 2j
    ok(close(hh, dag(hh)) and close(kk, dag(kk)) and close(hh + 1j * kk, mm), "M = H + iK（H, K はエルミート）")
    # 時間発展：i hbar dU/dt = H U
    hbar, t, dt = 1.0, 0.7, 1e-6
    U = lambda tt: expm_herm(h, -1j * tt / hbar)
    ok(np.max(np.abs(1j * hbar * (U(t + dt) - U(t - dt)) / (2 * dt) - h @ U(t))) < 1e-6, "i hbar dU/dt = H U")
    ok(close(U(0.3) @ U(0.4), U(0.7)) and close(dag(U(t)) @ U(t), np.eye(4)), "U(t) はユニタリで U(t1)U(t2) = U(t1+t2)")
    # 部分トレースの性質 2, 3
    dA, dB = 2, 3
    O = rand_c(dA * dB, dA * dB)
    X = rand_c(dA, dA)
    ok(close(np.trace(kron(X, np.eye(dB)) @ O), np.trace(X @ ptrace_B(O, dA, dB))), "Tr[(X⊗I)O] = Tr[X Tr_B O]")
    P = dag(O) @ O
    ok(np.min(np.linalg.eigvalsh(ptrace_B(P, dA, dB))) > -1e-10, "半正定値の部分トレースは半正定値")
    ua = rand_c(dA)
    val = sum(np.vdot(kron(ua, np.eye(dB)[k]), P @ kron(ua, np.eye(dB)[k])) for k in range(dB))
    ok(close(np.vdot(ua, ptrace_B(P, dA, dB) @ ua), val), "<u|Tr_B O|u> = sum_k <u,k|O|u,k>")
    # シュミット分解（一般の次元）：C^dag C の固有ベクトル t_m、u_m = C t_m / s_m、v_m = t_m の複素共役
    C = rand_c(dA, dB)
    C = C / np.linalg.norm(C)
    mu, tvec = np.linalg.eigh(dag(C) @ C)
    idx = [k for k in range(dB) if mu[k] > 1e-12]
    psi = C.reshape(-1)
    rec = np.zeros(dA * dB, dtype=complex)
    us = []
    for k in idx:
        s_ = np.sqrt(mu[k])
        u_ = C @ tvec[:, k] / s_
        us.append(u_)
        rec += s_ * kron(u_, tvec[:, k].conj())
    ok(close(rec, psi), "シュミット分解の復元（v_m は t_m の複素共役）")
    ok(close(np.array([[np.vdot(x, y) for y in us] for x in us]), np.eye(len(us))), "u_m は自動的に正規直交")
    ok(close(sum(mu[k] for k in idx), 1), "lambda_m の和は 1")
    ok(close(ptrace_B(np.outer(psi, psi.conj()), dA, dB), sum(mu[k] * np.outer(us[i], us[i].conj()) for i, k in enumerate(idx))), "rho_A = sum lambda_m |u_m><u_m|")
    Cex = np.array([[2, 1], [1, 2]]) / np.sqrt(10)
    ok(close(Cex @ kp, 3 / np.sqrt(10) * kp) and close(Cex @ km, 1 / np.sqrt(10) * km), "C|+> = (3/sqrt10)|+>, C|-> = (1/sqrt10)|->")
    ok(close(3 / np.sqrt(10) / 2 + 1 / np.sqrt(10) / 2, 2 / np.sqrt(10)), "|00> の係数の検算")
    # 可換な物理量の射影の積は射影
    lamA, vA = np.linalg.eigh(a3)
    PA = [sum(np.outer(vA[:, k], vA[:, k].conj()) for k in range(3) if abs(lamA[k] - x) < 1e-9) for x in (0, 2)]
    QB = [np.diag([1, 1, 0]).astype(complex), np.diag([0, 0, 1]).astype(complex)]
    for Pj in PA:
        for Qk in QB:
            R = Pj @ Qk
            ok(close(R, Qk @ Pj) and close(R @ R, R) and close(R, dag(R)), "可換な物理量の射影の積は射影")
    # 離散化した交換子の行列：対角成分 0、トレース 0
    n, e_, hb = 12, 0.1, 1.0
    Xm = np.diag(np.arange(n) * e_).astype(complex)
    Pm = np.zeros((n, n), dtype=complex)
    for k in range(n):
        if k + 1 < n:
            Pm[k, k + 1] = -1j * hb / (2 * e_)
        if k - 1 >= 0:
            Pm[k, k - 1] = 1j * hb / (2 * e_)
    comm = Xm @ Pm - Pm @ Xm
    ok(close(np.diag(comm), np.zeros(n)) and close(np.trace(comm), 0), "離散化した [X,P] の対角成分とトレースは 0")
    psi_d = rand_c(n)
    ext = np.concatenate([[0], psi_d, [0]])
    ok(close(comm @ psi_d, 1j * hb * (ext[2:] + ext[:-2]) / 2), "([X,P]psi)_k = i hbar (psi_{k+1}+psi_{k-1})/2")
    ok(close(Pm, dag(Pm)), "差分による運動量の行列はエルミート")
    # パウリ行列による展開、射影、期待値、重なり
    M = rand_c(2, 2)
    ok(close(M, (np.trace(M) * I2 + sum(np.trace(M @ s_) * s_ for s_ in (sx, sy, sz))) / 2), "2×2 行列のパウリ展開")
    H2 = rand_herm(2)
    ok(all(abs(np.trace(H2 @ s_).imag) < 1e-12 for s_ in (sx, sy, sz)) and abs(np.trace(H2).imag) < 1e-12, "エルミートなら係数は実数")
    th1, ph1, th2, ph2 = 0.7, 1.9, 2.1, 0.4
    n1, n2 = unit(th1, ph1), unit(th2, ph2)
    ok(close(sig(n1), np.array([[np.cos(th1), np.exp(-1j * ph1) * np.sin(th1)], [np.exp(1j * ph1) * np.sin(th1), -np.cos(th1)]])), "sigma·n の行列")
    ok(close(np.outer(up(th1, ph1), up(th1, ph1).conj()), (I2 + sig(n1)) / 2) and close(np.outer(down(th1, ph1), down(th1, ph1).conj()), (I2 - sig(n1)) / 2), "射影 (I ± sigma·n)/2")
    ok(close(np.vdot(up(th1, ph1), sig(n2) @ up(th1, ph1)), n1 @ n2), "<up_n|sigma·m|up_n> = n·m")
    ok(close(abs(np.vdot(up(th2, ph2), up(th1, ph1))) ** 2, (1 + n1 @ n2) / 2), "|<up_m|up_n>|^2 = (1+n·m)/2")
    ok(close(abs(np.vdot(down(th1, ph1), up(np.pi - th1, ph1 + np.pi))), 1), "|down_n> は位相を除いて |up_{-n}>")
    r = np.array([0.3, -0.2, 0.5])
    rho = (I2 + r[0] * sx + r[1] * sy + r[2] * sz) / 2
    ok(close(np.trace(rho @ sig(n2)), r @ n2), "Tr(rho sigma·m) = r·m")
    ok(close(np.linalg.eigvalsh(rho), [(1 - np.linalg.norm(r)) / 2, (1 + np.linalg.norm(r)) / 2]), "rho の固有値 (1 ± |r|)/2")
    # 回転：U rho U^dag のブロッホベクトルはロドリゲスの公式
    th = 1.3
    Un = np.cos(th / 2) * I2 - 1j * np.sin(th / 2) * sig(n1)
    rp = rodrigues(n1, th, r)
    ok(close(Un @ rho @ dag(Un), (I2 + rp[0] * sx + rp[1] * sy + rp[2] * sz) / 2), "U rho U^dag のブロッホベクトルは回転した r")
    A_, N_ = r[0] * sx + r[1] * sy + r[2] * sz, sig(n1)
    ok(close(N_ @ A_ @ N_, 2 * (n1 @ r) * N_ - A_), "N R N = 2(n·r)N - R")
    # ベル状態と一重項
    ok(close(1j * kron(sy, I2) @ bell["Phi+"], bell["Psi-"]), "i(sy⊗I)|Phi+> = |Psi->")
    for s_ in (sx, sy, sz):
        ok(close((kron(s_, I2) + kron(I2, s_)) @ bell["Psi-"], np.zeros(4)), "(sigma_j⊗I + I⊗sigma_j)|Psi-> = 0")
    ok(close(kron(Un, Un) @ bell["Psi-"], bell["Psi-"]), "(U⊗U)|Psi-> = |Psi->")
    ok(close(np.vdot(bell["Psi-"], kron(sig(n1), sig(n2)) @ bell["Psi-"]), -(n1 @ n2)), "一重項の相関 -a·b")
    ok(close(np.vdot(bell["Psi-"], kron(sig(n1) @ sig(n2), I2) @ bell["Psi-"]), np.trace(sig(n1) @ sig(n2)) / 2), "<Psi-|(X⊗I)|Psi-> = Tr(X)/2")
    eig_table = {"Phi+": (1, -1, 1), "Phi-": (-1, 1, 1), "Psi+": (1, 1, -1), "Psi-": (-1, -1, -1)}
    for name, vals in eig_table.items():
        for s_, val in zip((sx, sy, sz), vals):
            ok(close(kron(s_, s_) @ bell[name], val * bell[name]), "ベル状態の表の固有値")
        ok(vals[0] * vals[1] * vals[2] == -1, "三つの固有値の積は -1")


# ------------------------------------------------- 改稿で加えた記述の検算
def check_revision(bell):
    """改稿で本文に加えた説明（基底によらないこと、三つの演算子、条件 (L)・(I) など）。"""
    # エルミート共役は正規直交基底の選び方によらない
    for d in (2, 3, 4):
        a, v = rand_c(d, d), rand_unitary(d)
        elem = dag(v) @ a @ v  # <e_j|A|e_k>
        ok(close(v @ dag(elem) @ dag(v), dag(a)), "別の基底で行と列の入れ替えと複素共役を行っても A^dag")
    # P_W は W の正規直交基底の選び方によらない。W のケットを変えず、直交補空間のケットを 0 に移す
    for d, m in ((3, 2), (4, 2), (5, 3)):
        q = rand_unitary(d)
        e, rest = q[:, :m], q[:, m:]
        g = e @ rand_unitary(m)
        pw = e @ dag(e)
        ok(close(pw, g @ dag(g)), "P_W は基底の選び方によらない")
        w = e @ rand_c(m)
        ok(close(pw @ w, w) and close(pw @ rest, 0), "P_W は W を変えず、直交補空間を 0 に移す")
    # エルミートでない行列では、固有ベクトルに直交するケットが外に出る
    nil = np.array([[0, 1], [0, 0]], dtype=complex)
    ok(close(nil @ k0, 0) and close(nil @ k1, k0), "反例の行列は (0,1) を (1,0) に移す")
    ok(close(np.linalg.eigvals(nil), 0), "反例の行列の固有値は 0 だけ")

    # 互いに可換な三つのエルミート演算子：固有空間を順に細かく分ける手順
    d = 6
    v = rand_unitary(d)
    al = np.array([1, 1, 1, 1, 2, 2])
    be = np.array([0, 0, 3, 3, 3, 3])
    ga = np.array([5, 7, 5, 5, 7, 7])
    a3, b3, c3 = (v @ np.diag(x) @ dag(v) for x in (al, be, ga))
    ok(close(a3 @ b3, b3 @ a3) and close(b3 @ c3, c3 @ b3) and close(c3 @ a3, a3 @ c3), "三つは互いに可換")

    def refine(blocks, op):
        out = []
        for blk in blocks:  # blk: 部分空間の正規直交基底を列に並べた行列
            small = dag(blk) @ op @ blk
            ok(close(small, dag(small)), "制限した行列はエルミート")
            ok(close(op @ blk, blk @ small), "演算子はその部分空間を保つ")
            vals, vecs = np.linalg.eigh(small)
            for val in np.unique(np.round(vals, 8)):
                out.append(blk @ vecs[:, np.abs(vals - val) < 1e-6])
        return out

    blocks = refine(refine(refine([np.eye(d, dtype=complex)], a3), b3), c3)
    basis = np.hstack(blocks)
    ok(basis.shape == (d, d) and close(dag(basis) @ basis, np.eye(d)), "集めたケットは正規直交基底")
    for op in (a3, b3, c3):
        m_ = dag(basis) @ op @ basis
        ok(close(m_, np.diag(np.diag(m_))), "三つとも対角になる")

    # 部分トレースは B の基底の選び方によらない
    dA, dB = 2, 3
    o = rand_c(dA * dB, dA * dB)
    f = rand_unitary(dB)
    alt = sum(kron(np.eye(dA), f[:, k].conj().reshape(1, dB)) @ o @ kron(np.eye(dA), f[:, k].reshape(dB, 1)) for k in range(dB))
    ok(close(alt, ptrace_B(o, dA, dB)), "別の基底で定義した部分トレースも同じ")

    # シュミット分解：rho_A の固有ベクトルで展開した残りのケット
    dA, dB = 3, 4
    c = rand_c(dA, dB)
    c /= np.linalg.norm(c)
    lam, u = np.linalg.eigh(c @ dag(c))
    wt = dag(u) @ c  # 行 m が |w~_m> の成分： (<u_m|⊗I)|Psi>
    ok(close(wt.conj() @ wt.T, np.diag(lam)), "<w~_m'|w~_m> = lambda_m delta")
    vv = wt / np.sqrt(lam)[:, None]
    ok(close(sum(np.sqrt(lam[m]) * np.outer(u[:, m], vv[m]) for m in range(dA)), c), "シュミット分解の復元（3×4）")
    tt = vv.conj()  # |t_m> は |v_m> の成分を複素共役にしたケット
    ok(close(sum(np.sqrt(lam[m]) * np.outer(u[:, m], tt[m].conj()) for m in range(dA)), c), "C = sum sqrt(lambda) |u><t|, t は v の複素共役")
    ok(close(tt.conj() @ tt.T, np.eye(dA)), "|t_m> は正規直交")
    lam_b = np.linalg.eigvalsh(c.T @ c.conj())
    ok(close(np.sort(lam_b)[-dA:], np.sort(lam)) and close(np.sort(lam_b)[: dB - dA], 0), "rho_A と rho_B の 0 でない固有値は等しい")
    # 例の状態
    cex = np.array([[2, 1], [1, 2]], dtype=complex) / np.sqrt(10)
    ok(close(kp.conj() @ cex, 3 / np.sqrt(10) * kp) and close(km.conj() @ cex, 1 / np.sqrt(10) * km), "例の |w~_1>, |w~_2>")
    rho_a = cex @ dag(cex)
    ok(close(np.trace(rho_a @ rho_a), 0.82), "例の Tr rho_A^2 = 0.82")
    ok(close(3 / np.sqrt(10) / 2 + 1 / np.sqrt(10) / 2, 2 / np.sqrt(10)), "|00> の係数の検算")
    rb = ptrace_B(proj(bell["Phi+"]), 2, 2)
    ok(close(np.trace(rb @ rb), 0.5), "ベル状態の Tr rho_A^2 = 0.5")

    # CHSH：条件 (L) と (I) のもとでの恒等式と、条件を外した場合
    for a0, a1, b0, b1 in product((1, -1), repeat=4):
        ok(abs(a0 * (b0 + b1) + a1 * (b0 - b1)) == 2, "A0(B0+B1)+A1(B0-B1) = ±2")
    assign = list(product((1, -1), repeat=4))
    for _ in range(20):
        pr = rng.random(16)
        pr /= pr.sum()
        s = sum(p_ * (a0 * (b0 + b1) + a1 * (b0 - b1)) for p_, (a0, a1, b0, b1) in zip(pr, assign))
        ok(abs(s) <= 2 + 1e-12, "共通の p(omega) で平均すると |S| <= 2")
    # (I) を外す：設定の組ごとに別の omega を選べば S = 4
    pick = {(0, 0): (1, 1, 1, 1), (0, 1): (1, 1, 1, 1), (1, 0): (1, 1, 1, 1), (1, 1): (1, 1, 1, -1)}
    e_ = {xy: (om[0], om[1])[xy[0]] * (om[2], om[3])[xy[1]] for xy, om in pick.items()}
    ok(e_[0, 0] + e_[0, 1] + e_[1, 0] - e_[1, 1] == 4, "p(omega) が設定の組によってよければ S = 4 にできる")
    # (L) を外す：A の値がボブの設定 y にもよってよければ S = 4
    a_xy = {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): -1}
    ok(sum(a_xy[x, y] * 1 * (-1 if (x, y) == (1, 1) else 1) for x in (0, 1) for y in (0, 1)) == 4, "A が y にもよってよければ S = 4 にできる")

    # 両立する物理量：可換な射影演算子の積は射影演算子
    a = np.array([[1, 1, 0], [1, 1, 0], [0, 0, 2]], dtype=complex)
    b = np.diag([1, 1, -1]).astype(complex)
    e1 = np.array([1, -1, 0]) / np.sqrt(2)
    pa = [proj(e1), np.eye(3) - proj(e1)]
    pb = [np.diag([1, 1, 0]).astype(complex), np.diag([0, 0, 1]).astype(complex)]
    ok(close(a, 0 * pa[0] + 2 * pa[1]) and close(b, pb[0] - pb[1]), "例の A, B のスペクトル分解")
    psi = rand_c(3)
    psi /= np.linalg.norm(psi)
    for j in range(2):
        for k in range(2):
            pp = pa[j] @ pb[k]
            ok(close(pp, pb[k] @ pa[j]) and close(pp, dag(pp)) and close(pp @ pp, pp), "P^A_j P^B_k は射影演算子")
            ok(np.vdot(psi, pp @ psi).real >= -1e-12, "同時分布は 0 以上")
        ok(close(sum(np.vdot(psi, pa[j] @ pb[k] @ psi) for k in range(2)), np.vdot(psi, pa[j] @ psi)), "k について和をとると Pr(a_j)")

    # 離散化した位置と運動量：N 個の点、端の外側の値は 0
    hbar, eps_, n = 1.0, 0.1, 8
    x = np.diag(eps_ * np.arange(1, n + 1)).astype(complex)
    pm = np.zeros((n, n), dtype=complex)
    for k in range(n - 1):
        pm[k, k + 1] = -1j * hbar / (2 * eps_)
        pm[k + 1, k] = 1j * hbar / (2 * eps_)
    ok(close(pm, dag(pm)), "差分の P はエルミート（N 個の点）")
    comm = x @ pm - pm @ x
    psi = rand_c(n)
    ext = np.concatenate([[0], psi, [0]])
    ok(close(comm @ psi, 1j * hbar * (ext[2:] + ext[:-2]) / 2), "端の点でも [X,P]psi = i hbar (psi_{k+1}+psi_{k-1})/2")
    ok(close(np.diag(comm), 0) and close(np.trace(comm), 0), "対角成分はすべて 0、トレースは 0")

    # パウリ行列：展開係数とエルミート共役、回転公式の証明の途中式
    m_ = rand_c(2, 2)
    c0 = np.trace(m_) / 2
    cj = [np.trace(m_ @ s_) / 2 for s_ in PAULI]
    ok(close(dag(m_), np.conj(c0) * I2 + sum(np.conj(cj[i]) * PAULI[i] for i in range(3))), "M^dag の展開係数は複素共役")
    nvec = unit(0.7, 1.9)
    r = rng.normal(size=3)
    nn, rr = sig(nvec), sum(r[i] * PAULI[i] for i in range(3))
    cr = np.cross(r, nvec)
    ok(close(rr @ nn - nn @ rr, 2j * sum(cr[i] * PAULI[i] for i in range(3))), "RN - NR = 2i (r×n).sigma")
    ok(close(nn @ rr @ nn, 2 * (nvec @ r) * nn - rr), "NRN = 2(n.r)N - R")
    # 一重項：三つ目の性質と回転不変性の途中式
    for s_ in PAULI:
        ok(close((kron(s_, I2) + kron(I2, s_)) @ bell["Psi-"], 0), "(sigma_j⊗I + I⊗sigma_j)|Psi-> = 0")
    th = 1.3
    un = np.cos(th / 2) * I2 - 1j * np.sin(th / 2) * nn
    ok(close(kron(I2, un) @ bell["Psi-"], kron(dag(un), I2) @ bell["Psi-"]), "(I⊗U)|Psi-> = (U^dag⊗I)|Psi->")
    ok(close(kron(sx, sx) @ kron(sy, sy), -kron(sz, sz)), "(sx⊗sx)(sy⊗sy) = -sz⊗sz")


def Uz_phi(phi):
    return np.diag([np.exp(-1j * phi / 2), np.exp(1j * phi / 2)])


if __name__ == "__main__":
    check_complex()
    print("A.1 複素数: OK")
    check_vector()
    print("A.2 ベクトルと内積: OK")
    check_operator()
    print("A.3 演算子: OK")
    bell_states = check_trace_tensor()
    print("A.4 トレース・テンソル積・部分トレース・シュミット分解: OK")
    check_probability()
    print("A.5 確率: OK")
    check_infinite()
    print("A.6 無限次元: OK")
    check_pauli(bell_states)
    print("A.7 パウリ行列の公式集: OK")
    check_text_extras(bell_states)
    print("本文の例と証明の個別の等式: OK")
    check_revision(bell_states)
    print("改稿で加えた記述: OK")
    print(f"appA: all checks passed（{N_OK} 項目）")
