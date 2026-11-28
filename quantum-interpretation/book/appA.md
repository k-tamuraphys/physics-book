# 数学の準備 {#ch:A}

::: {.roadmap}
**ここまでに学んだこと**　本文は、複素数、内積、演算子、トレース、テンソル積を、必要になった章でその都度導入した。

**浮上した問題**　そのため、定義と証明が章をまたいで散らばっている。また、スペクトル分解（定理\ref{thm:04-spectral}）は量子ビットの場合しか証明しておらず、可換な演算子の同時固有基底（定理\ref{thm:04-commuting}）は、固有値に縮退がある場合の証明を方針だけにとどめた。

**この章で行うこと**　本文で使う数学を、定義、命題と短い証明、小さな数値例の順にまとめる。上の二つの証明を一般の次元で与え、最後の節にパウリ行列の公式を集める。

**結論の先取り**　本書の数学のほとんどは、有限次元の複素ベクトル空間の線形代数である。その中心はスペクトル分解であり、測定値と確率、演算子の関数、密度演算子の性質、シュミット分解は、どれもそこから導かれる。
:::

この付録は参照用であり、前から順に読む必要はない。記号は本文と同じである。本文にない内容を含む節を、表\ref{tbl:A-overview}に示す。有限次元の線形代数をさらに学ぶには、ニールセン（M. A. Nielsen）とチャン（I. L. Chuang）の教科書\cite{nielsen2010}の第 2 章が、本書と同じ記法で書かれている。

| 節 | 本文にない内容 |
|---|---|
| 第\ref{sec:A-vector}節 | 直交化の手順、直交補空間 |
| 第\ref{sec:A-operator}節 | 一般の次元でのスペクトル分解と同時固有基底の証明、固有空間への射影演算子の一意性 |
| 第\ref{sec:A-probability}節 | 第\ref{ch:07}・\ref{ch:08}章の結論の、確率の言葉でのまとめ |
| 第\ref{sec:A-infinite}節 | 正準交換関係が有限次元では成り立たないこと、厳密な理論との違い |
| 第\ref{sec:A-pauli}節 | ブロッホベクトルの回転の公式の証明 |
: 本文にない内容を含む節。ほかの節は本文の復習である。 {#tbl:A-overview}

## 複素数 {#sec:A-complex}

複素数は、確率振幅（第\ref{sec:03-amplitude}節）として現れる。干渉の計算で必要になるのは、絶対値の 2 乗と位相因子の扱いである。

### 定義と四則 {#sec:A-complex-def}

::: {.definition #def:A-complex title="複素数・複素共役・絶対値"}
2 乗すると $-1$ になる数 $i$ を**虚数単位**という。実数 $a$, $b$ を使って $z=a+ib$ と書ける数を**複素数**（complex number）という。$a$ を $z$ の**実部**、$b$ を**虚部**といい、$a=\mathrm{Re}\,z$、$b=\mathrm{Im}\,z$ と書く。虚部の符号を変えた数 $z^*=a-ib$ を $z$ の**複素共役**（complex conjugate）、0 以上の実数 $\abs{z}=\sqrt{a^2+b^2}$ を $z$ の**絶対値**という。
:::

複素数の和と積は、$i$ を文字とみなして実数と同じ規則で計算し、$i^2$ が現れたら $-1$ に置き換える。$z=a+ib$、$w=c+id$（$a,b,c,d$ は実数）なら

$$
z+w=(a+c)+i(b+d),
\qquad
zw=(ac-bd)+i(ad+bc)
\label{eq:A-product}
$$

である。複素数 $z=a+ib$ は、横軸に実部、縦軸に虚部をとった平面（複素平面）の点 $(a,b)$ で表せる（図\ref{fig:A-complex-plane}）。絶対値は原点からの距離であり、複素共役は実軸についての折り返しである。

![複素平面。複素数 $z=a+ib$ を点 $(a,b)$ で表す。$\gamma$ は $z$ の位相である。位相因子 $e^{i\gamma}$ は、原点を中心とする半径 1 の円（単位円）の上にある。](../figures/fig-A-complex-plane.svg){#fig:A-complex-plane width=55%}

複素共役と絶対値について、次が成り立つ（$z$, $w$ は複素数）。

1. $(z+w)^*=z^*+w^*$、$(zw)^*=z^*w^*$、$(z^*)^*=z$。
2. $z^*z=\abs{z}^2$。とくに $z^*z$ は 0 以上の実数であり、0 になるのは $z=0$ のときに限る。
3. $\abs{zw}=\abs{z}\,\abs{w}$。
4. $z+z^*=2\,\mathrm{Re}\,z$、$z-z^*=2i\,\mathrm{Im}\,z$。したがって、$z$ が実数であることと $z^*=z$ とは同値である。
5. $z\neq0$ のとき $1/z=z^*/\abs{z}^2$。

どれも、$z=a+ib$、$w=c+id$ とおいて計算すれば確かめられる。

本文で繰り返し使うのは、和の絶対値の 2 乗である。性質 2 と 1 から

$$
\abs{z+w}^2=(z^*+w^*)(z+w)=\abs{z}^2+\abs{w}^2+z^*w+w^*z=\abs{z}^2+\abs{w}^2+2\,\mathrm{Re}(z^*w)
\label{eq:A-interference}
$$

となる。最後の等号では、$w^*z=(z^*w)^*$ と性質 4 を使った。右辺の第 3 項が、確率振幅を足してから 2 乗するときに現れる干渉項である。

### 極形式とオイラーの公式 {#sec:A-euler}

図\ref{fig:A-complex-plane}のように、原点と点 $z$ を結ぶ線分が実軸の正の向きとなす角を $\gamma$ とすると、$a=\abs{z}\cos\gamma$、$b=\abs{z}\sin\gamma$ であるから

$$
z=\abs{z}\,(\cos\gamma+i\sin\gamma)
\label{eq:A-polar}
$$

と書ける。角 $\gamma$ を、数学では $z$ の偏角という。本文と同じく、この付録ではこれを $z$ の**位相**（phase）と呼ぶ。位相は $2\pi$ の整数倍だけ変えても同じ $z$ を与える。実数 $\gamma$ について、オイラー（L. Euler）の公式

$$
e^{i\gamma}=\cos\gamma+i\sin\gamma
\label{eq:A-euler}
$$

が成り立つ。複素数 $w$ の指数関数は、べき級数 $e^{w}=\sum_{n=0}^{\infty}w^n/n!$ で定義する。この級数はどの $w$ でも収束し、項を並べ替えてよい。$w=i\gamma$ とおいて偶数次の項と奇数次の項に分けると、$\cos\gamma$ と $i\sin\gamma$ のテイラー展開になる。この公式を使うと、極形式は

$$
z=\abs{z}\,e^{i\gamma}
\label{eq:A-polar-exp}
$$

と短く書ける。絶対値が 1 の複素数 $e^{i\gamma}$ を**位相因子**（phase factor）という。位相因子は次の性質を持つ。

$$
\abs{e^{i\gamma}}=1,
\qquad
\bigl(e^{i\gamma}\bigr)^*=e^{-i\gamma},
\qquad
e^{i\gamma}e^{i\gamma'}=e^{i(\gamma+\gamma')}
\label{eq:A-phase-factor}
$$

第 1 式は $\cos^2\gamma+\sin^2\gamma=1$、第 2 式は三角関数の偶奇性、第 3 式は加法定理による。したがって、複素数の積では絶対値が掛け算され、位相が足し算される。位相因子を掛けることは、複素平面での原点のまわりの回転にあたる。

オイラーの公式と、その $\gamma$ を $-\gamma$ に変えた式を足し引きすると

$$
\cos\gamma=\frac{e^{i\gamma}+e^{-i\gamma}}{2},
\qquad
\sin\gamma=\frac{e^{i\gamma}-e^{-i\gamma}}{2i}
\label{eq:A-cos-sin}
$$

が得られる。

::: {.example #ex:A-complex title="複素数の計算"}
$z=1+i$ では、$\abs{z}=\sqrt2$、位相は $\pi/4$ であり、$z=\sqrt2\,e^{i\pi/4}$ と書ける。

干渉の式\eqref{eq:A-interference}を確かめる。$z=1/\sqrt2$、$w=e^{i\varphi}/\sqrt2$ とすると、$\abs{z}^2=\abs{w}^2=1/2$、$z^*w=e^{i\varphi}/2$ であるから

$$
\abs{z+w}^2=\frac12+\frac12+2\cdot\frac{\cos\varphi}{2}=1+\cos\varphi
$$

となる。$\varphi=0$ なら 2（強め合い）、$\varphi=\pi$ なら 0（打ち消し合い）である。
:::

## 複素ベクトル空間と内積 {#sec:A-vector}

状態ベクトル（第\ref{sec:03-state-vector}節）は、内積を持つ複素ベクトル空間の元である。

### 複素ベクトル空間 {#sec:A-vector-space}

::: {.definition #def:A-vector-space title="複素ベクトル空間"}
$d$ 個の複素数を縦に並べた列ベクトルの全体を $\mathbb{C}^d$ と書く。$\mathbb{C}^d$ の元を**ケット**と呼び、$\ket{u}$ のように書く。ケット $\ket{u}$ の上から $j$ 番目の複素数 $u_j$ を、$\ket{u}$ の第 $j$ 成分という。和 $\ket{u}+\ket{v}$ と、複素数 $c$ による定数倍 $c\ket{u}$ を、成分ごとの和と定数倍で定める。
:::

実数の線形代数の次の用語と事実は、係数を複素数に読み替えて、そのまま使う。

- $c_1\ket{v_1}+\dots+c_m\ket{v_m}$（$c_1,\dots,c_m$ は複素数）の形のケットを、$\ket{v_1},\dots,\ket{v_m}$ の**線形結合**という（量子力学では重ね合わせと呼ぶ）。これが 0 になるのが係数がすべて 0 のときに限るなら、$\ket{v_1},\dots,\ket{v_m}$ は**線形独立**であるという。
- 和と定数倍について閉じた部分集合を**部分空間**という。部分空間 $W$ の線形独立なケットの組で、$W$ のどの元もその線形結合で書けるものを、$W$ の**基底**という。基底をなすケットの個数は選び方によらず、これを $W$ の**次元**という。次元が $m$ なら、線形独立な $m$ 個のケットは必ず基底になる。$\mathbb{C}^d$ の次元は $d$ である。

本書のヒルベルト空間 $\mathcal{H}$ は、位置と運動量を扱う箇所（第\ref{sec:A-infinite}節）を除いて、次に定義する内積を備えた $\mathbb{C}^d$ である。

### 内積とノルム {#sec:A-inner}

::: {.definition #def:A-inner title="内積・ノルム・直交"}
ケット $\ket{u}$, $\ket{v}$ の**内積**（inner product）を

$$
\braket{u}{v}=\sum_{j=1}^{d}u_j^*v_j
\label{eq:A-inner}
$$

で定める。$\norm{u}=\sqrt{\braket{u}{u}}$ を $\ket{u}$ の**ノルム**（長さ）という。ノルムが 1 のケットは**規格化されている**という。$\braket{u}{v}=0$ のとき、$\ket{u}$ と $\ket{v}$ は**直交する**という。
:::

左側のケットの成分に複素共役を付けることに注意する。定義から、次の性質が確かめられる。

1. 右側について線形である。すなわち、$\ket{w}=c_1\ket{v_1}+c_2\ket{v_2}$ なら $\braket{u}{w}=c_1\braket{u}{v_1}+c_2\braket{u}{v_2}$。
2. 順序を入れ替えると複素共役になる。すなわち $\braket{v}{u}=\braket{u}{v}^*$。
3. $\braket{u}{u}=\sum_j\abs{u_j}^2\ge0$ であり、等号は $\ket{u}=0$ のときに限る。

性質 1 と 2 から、左側については係数に複素共役が付く。すなわち、$c_1\ket{u_1}+c_2\ket{u_2}$ と $\ket{v}$ の内積は $c_1^*\braket{u_1}{v}+c_2^*\braket{u_2}{v}$ である。数学の教科書には、逆に左側について線形とするものが多い。本書は、物理学の慣習に従って右側について線形とする。0 でないケット $\ket{u}$ は、$\ket{u}/\norm{u}$ とすれば規格化できる。

任意のケット $\ket{u}$, $\ket{v}$ について、コーシー–シュワルツの不等式

$$
\abs{\braket{u}{v}}^2\le\braket{u}{u}\,\braket{v}{v}
\label{eq:A-cs}
$$

が成り立つ。等号は、一方が他方の定数倍のときに限る。証明は定理\ref{thm:04-cauchy-schwarz}で与えた。

### ブラ・ケット記法 {#sec:A-braket}

ケット $\ket{u}$ の成分の複素共役を横に並べた行ベクトルを**ブラ**といい、$\bra{u}$ と書く。

$$
\ket{u}=\begin{pmatrix} u_1\\ \vdots\\ u_d \end{pmatrix},
\qquad
\bra{u}=\begin{pmatrix} u_1^* & \cdots & u_d^* \end{pmatrix}
\label{eq:A-bra-ket}
$$

内積は、行ベクトル $\bra{u}$ と列ベクトル $\ket{v}$ の行列としての積である。$c\ket{u}$ に対応するブラは $c^*\bra{u}$ である。

順序を逆にして、列ベクトル $\ket{u}$ と行ベクトル $\bra{v}$ を掛けると、$(j,k)$ 成分が $u_jv_k^*$ の $d\times d$ 行列ができる。これを**外積**といい、$\ketbra{u}{v}$ と書く。外積をケット $\ket{w}$ に掛けると

$$
\bigl(\ketbra{u}{v}\bigr)\ket{w}=\ket{u}\braket{v}{w}
\label{eq:A-outer-action}
$$

となる。右辺は、ケット $\ket{u}$ に複素数 $\braket{v}{w}$ を掛けたものである。

### 正規直交基底と完全性関係 {#sec:A-onb}

::: {.definition #def:A-onb title="正規直交基底"}
ケットの組 $\ket{e_1},\dots,\ket{e_m}$ が

$$
\braket{e_j}{e_k}=\delta_{jk}
\label{eq:A-onb}
$$

を満たすとき、**正規直交系**であるという。ここで $\delta_{jk}$ は**クロネッカーのデルタ**で、$j=k$ のとき 1、$j\neq k$ のとき 0 である。部分空間 $W$ の基底であって正規直交系でもあるものを、$W$ の**正規直交基底**（orthonormal basis）という。
:::

正規直交系は線形独立である。実際、$\sum_kc_k\ket{e_k}=0$ の両辺と $\ket{e_j}$ の内積をとると $c_j=0$ となる。$\mathbb{C}^d$ の次元は $d$ なので、$d$ 個のケットからなる正規直交系は、$\mathbb{C}^d$ の正規直交基底である。

::: {.theorem #thm:A-completeness title="展開係数と完全性関係"}
$\{\ket{e_1},\dots,\ket{e_d}\}$ を $\mathbb{C}^d$ の正規直交基底とする。

1. 任意のケット $\ket{u}$ は $\ket{u}=\sum_jc_j\ket{e_j}$ と一通りに展開でき、係数は $c_j=\braket{e_j}{u}$ である。
2. どのケットも変えない演算子（行列としては単位行列）を**恒等演算子**といい、$\hat{I}$ と書く（演算子の一般的な定義は第\ref{sec:A-linear}節）。このとき

$$
\sum_{j=1}^{d}\ketbra{e_j}{e_j}=\hat{I}
\label{eq:A-completeness}
$$

が成り立つ。これを**完全性関係**という（本文では単に完全性と呼ぶ）。

3. $\braket{u}{v}=\sum_j\braket{u}{e_j}\braket{e_j}{v}$。とくに $\norm{u}^2=\sum_j\abs{\braket{e_j}{u}}^2$。
:::

::: {.proof}
(1) 基底なので $\ket{u}=\sum_kc_k\ket{e_k}$ と書ける。両辺と $\ket{e_j}$ の内積をとると、正規直交性により $\braket{e_j}{u}=\sum_kc_k\braket{e_j}{e_k}=c_j$ である。係数がこの式で決まるので、展開は一通りである。

(2) (1) から、任意の $\ket{u}$ について $\ket{u}=\sum_j\ket{e_j}\braket{e_j}{u}=\bigl(\sum_j\ketbra{e_j}{e_j}\bigr)\ket{u}$ である。すべてのケットを変えない行列は単位行列である。

(3) $\braket{u}{v}=\bra{u}\hat{I}\ket{v}$ の $\hat{I}$ に完全性関係を代入する。$\ket{v}=\ket{u}$ とおき、$\braket{u}{e_j}=\braket{e_j}{u}^*$ を使えば第 2 の式になる。
:::

(3) の第 2 式は、ボルンの規則で確率の和が 1 になること（定理\ref{thm:03-sum}）の根拠である。完全性関係を式の途中に挟む計算を「完全性を挿入する」という。部分空間 $W$ の正規直交基底についても、$W$ のケットに限れば、(1) と同じ展開が同じ理由でできる。

::: {.theorem #thm:A-gram-schmidt title="正規直交基底の存在"}
$\mathbb{C}^d$ の部分空間 $W$（0 だけからなるものを除く）は、正規直交基底を持つ。また、$W$ の中の正規直交系は、ケットを付け加えて $W$ の正規直交基底にできる。
:::

::: {.proof}
$W$ の基底 $\ket{v_1},\dots,\ket{v_m}$ から、次の手順で作る（グラム–シュミットの直交化）。まず $\ket{e_1}=\ket{v_1}/\norm{v_1}$ とする。$\ket{e_1},\dots,\ket{e_{k-1}}$ ができたら

$$
\ket{v_k'}=\ket{v_k}-\sum_{j=1}^{k-1}\ket{e_j}\braket{e_j}{v_k}
\label{eq:A-gram-schmidt}
$$

を作り、$\ket{e_k}=\ket{v_k'}/\norm{v_k'}$ とする。$\ket{v_k'}$ は、$\ket{v_k}$ から $\ket{e_1},\dots,\ket{e_{k-1}}$ に平行な成分を取り除いたものであり、$l<k$ について $\braket{e_l}{v_k'}=\braket{e_l}{v_k}-\braket{e_l}{v_k}=0$ である。作り方から、各 $\ket{e_j}$ は $\ket{v_1},\dots,\ket{v_j}$ の線形結合である。したがって $\ket{v_k'}\neq0$ である。もし 0 なら、$\ket{v_k}$ が $\ket{e_1},\dots,\ket{e_{k-1}}$ の線形結合、すなわち $\ket{v_1},\dots,\ket{v_{k-1}}$ の線形結合になり、線形独立性に反する。得られた $m$ 個のケットは正規直交系なので線形独立であり、個数が $W$ の次元に等しいので、$W$ の基底である。

後半を示す。与えられた正規直交系の後ろに $W$ の基底 $\ket{v_1},\dots,\ket{v_m}$ を並べ、同じ手順を続ける。ただし、$\ket{v_k'}=0$ となった $\ket{v_k}$ は捨てる。式\eqref{eq:A-gram-schmidt}により、$\ket{v_k}$ は、捨てた場合も捨てなかった場合も、最後に得られた正規直交系の線形結合である。$W$ のケットは $\ket{v_1},\dots,\ket{v_m}$ の線形結合なので、やはりそう書ける。ゆえに、この正規直交系は $W$ の正規直交基底である。
:::

部分空間 $W$ のすべてのケットと直交するケットの全体を、$W$ の**直交補空間**といい、$W^\perp$ と書く。上の定理により、$W$ の正規直交基底 $\ket{e_1},\dots,\ket{e_m}$ を $\mathbb{C}^d$ の正規直交基底 $\ket{e_1},\dots,\ket{e_d}$ に延長できる。ケット $\ket{u}$ が $W^\perp$ に属するのは、$j\le m$ の展開係数 $\braket{e_j}{u}$ がすべて 0 のときである。したがって $W^\perp$ は、$\ket{e_{m+1}},\dots,\ket{e_d}$ を正規直交基底とする $d-m$ 次元の部分空間である。任意のケットは、展開を $j\le m$ の部分と $j>m$ の部分に分ければ、$W$ のケットと $W^\perp$ のケットの和に書ける。この分け方は一通りである。二通りあれば、$W$ の成分どうしの差は $W$ にも $W^\perp$ にも属するので、自分自身と直交し、0 だからである。

::: {.example #ex:A-vector title="内積と直交化の計算"}
$\mathbb{C}^2$ のケット $\ket{u}$, $\ket{v}$ を、成分が上から $(1,\ i)$ と $(1+i,\ 2)$ のものとする（成分を横に並べて書いた。以下の例でも同様）。ブラは $\bra{u}=\begin{pmatrix} 1 & -i \end{pmatrix}$、$\bra{v}=\begin{pmatrix} 1-i & 2 \end{pmatrix}$ である。内積は

$$
\braket{u}{v}=1\cdot(1+i)+(-i)\cdot2=1-i,
\qquad
\braket{v}{u}=(1-i)\cdot1+2\cdot i=1+i
$$

であり、互いに複素共役である。ノルムの 2 乗は $\braket{u}{u}=2$、$\braket{v}{v}=\abs{1+i}^2+4=6$ であり、コーシー–シュワルツの不等式は $\abs{1-i}^2=2\le12$ となって成り立っている。

次に、$\mathbb{C}^3$ の $\ket{v_1}=(1,1,0)$、$\ket{v_2}=(1,0,1)$ を直交化する。$\ket{e_1}=(1,1,0)/\sqrt2$ であり、$\braket{e_1}{v_2}=1/\sqrt2$ なので、$\ket{v_2'}=(1,0,1)-\tfrac12(1,1,0)=(\tfrac12,-\tfrac12,1)$ となる。規格化すると $\ket{e_2}=(1,-1,2)/\sqrt6$ であり、$\ket{e_1}$ と直交している。
:::

## 線形演算子 {#sec:A-operator}

量子力学では、物理量はエルミート演算子で、時間発展はユニタリ演算子で、測定後の状態は射影演算子で表され、密度演算子は半正定値演算子である。この節では、これらの演算子の性質をまとめ、スペクトル分解（定理\ref{thm:04-spectral}）と同時固有基底（定理\ref{thm:04-commuting}）を一般の次元で証明する。

### 線形演算子と行列 {#sec:A-linear}

::: {.definition #def:A-linear title="線形演算子と行列要素"}
ケットにケットを対応させる規則 $\hat{A}$ が、任意のケット $\ket{u_1}$, $\ket{u_2}$ と複素数 $c_1$, $c_2$ について

$$
\hat{A}\bigl(c_1\ket{u_1}+c_2\ket{u_2}\bigr)=c_1\hat{A}\ket{u_1}+c_2\hat{A}\ket{u_2}
$$

を満たすとき、$\hat{A}$ を**線形演算子**（linear operator）という。正規直交基底 $\{\ket{e_j}\}$ に対して、複素数

$$
A_{jk}=\bra{e_j}\hat{A}\ket{e_k}
\label{eq:A-matrix-element}
$$

を $\hat{A}$ の**行列要素**という。
:::

任意のケットは基底の線形結合なので、線形演算子は、基底のケットの行き先で完全に決まる。したがって、基底のケットへの作用が一致する二つの線形演算子は等しい。

行列要素を使うと、演算子を外積の和に書ける。$\hat{A}=\hat{I}\hat{A}\hat{I}$ の二つの $\hat{I}$ に完全性関係\eqref{eq:A-completeness}を代入すると

$$
\hat{A}=\sum_{j,k}\ket{e_j}\bra{e_j}\hat{A}\ket{e_k}\bra{e_k}=\sum_{j,k}A_{jk}\ketbra{e_j}{e_k}
\label{eq:A-op-expansion}
$$

である。$\ket{v}=\hat{A}\ket{u}$ の展開係数は $\braket{e_j}{v}=\sum_kA_{jk}\braket{e_k}{u}$ となり、行列と列ベクトルの積で計算できる。基底として、第 $j$ 成分だけが 1 で他が 0 のケットの組（標準基底）をとれば、$(A_{jk})$ は $\hat{A}$ を表す $d\times d$ 行列そのものである。本書では、演算子と、標準基底でのその行列とを区別しない。

積 $\hat{A}\hat{B}$ は、まず $\hat{B}$ を、次に $\hat{A}$ を作用させる演算子である。その行列要素は、間に完全性を挿入すると $\sum_lA_{jl}B_{lk}$ となり、行列の積に一致する。$\hat{A}\hat{B}$ と $\hat{B}\hat{A}$ は一般には等しくない。差 $[\hat{A},\hat{B}]=\hat{A}\hat{B}-\hat{B}\hat{A}$ が交換子であり、これが 0 のとき $\hat{A}$ と $\hat{B}$ は可換であるという。

### エルミート共役 {#sec:A-dagger}

::: {.definition #def:A-dagger title="エルミート共役"}
行列 $\hat{A}$ の行と列を入れ替え、各成分を複素共役にした行列を、$\hat{A}$ の**エルミート共役**（Hermitian conjugate）といい、$\hat{A}^\dagger$ と書く。成分で書くと

$$
(A^\dagger)_{jk}=A_{kj}^*
\label{eq:A-dagger-comp}
$$

である。
:::

ブラは、ケットを $d\times1$ 行列と見たときのエルミート共役である。

::: {.theorem #thm:A-dagger title="エルミート共役の性質"}
1. 任意のケット $\ket{u}$, $\ket{v}$ について

$$
\bra{u}\hat{A}^\dagger\ket{v}=\bigl(\bra{v}\hat{A}\ket{u}\bigr)^*
\label{eq:A-dagger}
$$

が成り立つ。

2. $(\hat{A}^\dagger)^\dagger=\hat{A}$、$(c\hat{A})^\dagger=c^*\hat{A}^\dagger$、$(\hat{A}+\hat{B})^\dagger=\hat{A}^\dagger+\hat{B}^\dagger$、$(\hat{A}\hat{B})^\dagger=\hat{B}^\dagger\hat{A}^\dagger$。
3. $\bigl(\ketbra{u}{v}\bigr)^\dagger=\ketbra{v}{u}$。
4. ケット $\hat{A}\ket{u}$ に対応するブラは $\bra{u}\hat{A}^\dagger$ である。
:::

::: {.proof}
(1) 成分で書くと、両辺とも $\sum_{j,k}u_j^*A_{kj}^*v_k$ になる。

(2) はじめの三つは定義から出る。積については $\bigl((AB)^\dagger\bigr)_{jk}=(AB)_{kj}^*=\sum_lA_{kl}^*B_{lj}^*=\sum_l(B^\dagger)_{jl}(A^\dagger)_{lk}$ である。積の順序が入れ替わることに注意する。

(3) と (4) も、両辺の成分を比べれば分かる。
:::

式\eqref{eq:A-dagger}（本文の式\eqref{eq:04-dagger}）をすべての $\ket{u}$, $\ket{v}$ について満たす演算子は一つしかない。$\ket{u}$, $\ket{v}$ に正規直交基底のケットを入れると、行列要素が $\bra{e_j}\hat{A}^\dagger\ket{e_k}=\bigl(\bra{e_k}\hat{A}\ket{e_j}\bigr)^*$ とすべて決まるからである。したがって、どの正規直交基底の行列要素で行と列の入れ替えと複素共役を行っても、同じ演算子になる。エルミート共役は基底の選び方によらない。

### 四種類の演算子 {#sec:A-special}

::: {.definition #def:A-special title="エルミート・ユニタリ・射影・半正定値"}
線形演算子について、次のように定める。

- $\hat{A}^\dagger=\hat{A}$ を満たす $\hat{A}$ を**エルミート演算子**（Hermitian operator）という。
- $\hat{U}^\dagger\hat{U}=\hat{I}$ を満たす $\hat{U}$ を**ユニタリ演算子**（unitary operator）という。
- $\hat{P}^\dagger=\hat{P}$ かつ $\hat{P}^2=\hat{P}$ を満たす $\hat{P}$ を**射影演算子**（projection operator）という。
- すべてのケット $\ket{u}$ について $\bra{u}\hat{M}\ket{u}\ge0$ を満たす $\hat{M}$ は**半正定値**（positive semidefinite）であるといい、$\hat{M}\ge0$ と書く。
:::

::: {.theorem #thm:A-special title="四種類の演算子の基本的な性質"}
1. $\hat{A}$ がエルミートなら、すべてのケット $\ket{u}$ について $\bra{u}\hat{A}\ket{u}$ は実数である。
2. $\hat{U}$ がユニタリなら、$\hat{U}\ket{u}$ と $\hat{U}\ket{v}$ の内積は $\braket{u}{v}$ に等しい。とくに、$\hat{U}$ はノルムを変えず、正規直交基底を正規直交基底に移す。また $\hat{U}\hat{U}^\dagger=\hat{I}$ も成り立つ。
3. 部分空間 $W$ の正規直交基底を $\ket{e_1},\dots,\ket{e_m}$ とすると

$$
\hat{P}_W=\sum_{k=1}^{m}\ketbra{e_k}{e_k}
\label{eq:A-projector}
$$

は射影演算子である。$\hat{P}_W$ は、$W$ のケットを変えず、直交補空間 $W^\perp$ のケットを 0 に移す。$\hat{P}_W$ は $W$ だけで決まり、$W$ の正規直交基底の選び方によらない。

4. 任意の線形演算子 $\hat{B}$ について $\hat{B}^\dagger\hat{B}\ge0$ である。とくに射影演算子は半正定値である。
:::

::: {.proof}
(1) 式\eqref{eq:A-dagger}で $\ket{v}=\ket{u}$ とおき、$\hat{A}^\dagger=\hat{A}$ を使うと、$\bra{u}\hat{A}\ket{u}=\bigl(\bra{u}\hat{A}\ket{u}\bigr)^*$ である。複素共役が自分自身に等しい数は実数である。

(2) $\hat{U}\ket{u}$ のブラは $\bra{u}\hat{U}^\dagger$ なので、内積は $\bra{u}\hat{U}^\dagger\hat{U}\ket{v}=\braket{u}{v}$ である。$\ket{v}=\ket{u}$ とすればノルムが、基底のケットを入れれば正規直交性が保たれる。$\hat{U}^\dagger\hat{U}=\hat{I}$ は $\hat{U}^\dagger$ が正方行列 $\hat{U}$ の逆行列であることを意味し、逆行列は右から掛けても単位行列を与えるので、$\hat{U}\hat{U}^\dagger=\hat{I}$ である。

(3) 定理\ref{thm:A-dagger}の 3 より $\hat{P}_W^\dagger=\hat{P}_W$ である。2 乗は、正規直交性から $\hat{P}_W^2=\sum_{k,l}\ket{e_k}\braket{e_k}{e_l}\bra{e_l}=\hat{P}_W$ となる。$W$ のケット $\ket{w}$ については $\hat{P}_W\ket{w}=\sum_k\ket{e_k}\braket{e_k}{w}=\ket{w}$ である。$W^\perp$ のケットは、すべての $\ket{e_k}$（$k\le m$）と直交するので、0 に移る。どのケットも $W$ のケットと $W^\perp$ のケットの和に一通りに書けるので（第\ref{sec:A-onb}節）、この二つの性質で $\hat{P}_W$ の作用は決まる。したがって、$W$ の別の正規直交基底から作っても同じ演算子になる。

(4) $\ket{w}=\hat{B}\ket{u}$ とおくと、そのブラは $\bra{u}\hat{B}^\dagger$ であるから、$\bra{u}\hat{B}^\dagger\hat{B}\ket{u}=\braket{w}{w}\ge0$ である。射影演算子は $\hat{P}=\hat{P}^2=\hat{P}^\dagger\hat{P}$ と書けるので、半正定値である。
:::

性質 1 により、エルミート演算子で表した物理量の期待値 $\bra{\psi}\hat{A}\ket{\psi}$（式\eqref{eq:04-expval}）は実数になる。性質 2 は、ユニタリな時間発展が確率の和を 1 に保つこと（定理\ref{thm:03-norm-unitary}）の根拠である。性質 3 の $\hat{P}_W\ket{u}$ は、$\ket{u}$ の「$W$ に沿った成分」であり、射影仮説（式\eqref{eq:04-projection}）に現れる。

::: {.example #ex:A-special title="2×2 行列での例"}
エルミート行列の例として、例\ref{ex:04-spectral}の行列

$$
\hat{A}=\begin{pmatrix} 2 & 1-i\\ 1+i & 3 \end{pmatrix}
\label{eq:A-example-herm}
$$

をとる。対角成分は実数で、右上と左下は互いに複素共役であるから、$\hat{A}^\dagger=\hat{A}$ である。$\ket{u}=(1,i)$ では、$\hat{A}\ket{u}$ の成分が $(3+i,\ 1+4i)$ なので、$\bra{u}\hat{A}\ket{u}=(3+i)+(-i)(1+4i)=7$ となり、実数である。

ユニタリ行列の例は、ビームスプリッターの行列 $\hat{B}$（式\eqref{eq:03-bs}）である。

$$
\hat{B}=\frac{1}{\sqrt2}\begin{pmatrix} 1 & i\\ i & 1 \end{pmatrix},
\qquad
\hat{B}^\dagger\hat{B}=\frac12\begin{pmatrix} 1 & -i\\ -i & 1 \end{pmatrix}\begin{pmatrix} 1 & i\\ i & 1 \end{pmatrix}=\frac12\begin{pmatrix} 2 & 0\\ 0 & 2 \end{pmatrix}=\hat{I}
$$

$\hat{B}^\dagger\neq\hat{B}$ なので、この行列はエルミートではない。

射影演算子の例は $\hat{P}=\ketbra{+}{+}$ である。

$$
\hat{P}=\frac12\begin{pmatrix} 1 & 1\\ 1 & 1 \end{pmatrix},
\qquad
\hat{P}^2=\frac14\begin{pmatrix} 2 & 2\\ 2 & 2 \end{pmatrix}=\hat{P}
$$

$\hat{\sigma}_z$ はエルミートだが半正定値ではない。$\bra{1}\hat{\sigma}_z\ket{1}=-1<0$ だからである。
:::

### 固有値と固有ベクトル {#sec:A-eigen}

::: {.definition #def:A-eigen title="固有値と固有ベクトル"}
0 でないケット $\ket{v}$ と複素数 $\lambda$ が

$$
\hat{A}\ket{v}=\lambda\ket{v}
\label{eq:A-eigen}
$$

を満たすとき、$\lambda$ を $\hat{A}$ の**固有値**（eigenvalue）、$\ket{v}$ を固有値 $\lambda$ に属する**固有ベクトル**（eigenvector）という。
:::

式\eqref{eq:A-eigen}は $(\hat{A}-\lambda\hat{I})\ket{v}=0$ と書き直せる。行列式と連立 1 次方程式の理論は、成分が複素数でも、実数の場合と同じ形で成り立つ。したがって、この方程式が 0 でない解 $\ket{v}$ を持つのは、行列式が 0 になるとき、すなわち

$$
\det(\hat{A}-\lambda\hat{I})=0
\label{eq:A-characteristic}
$$

のときである。これを**特性方程式**という。左辺は $\lambda$ の $d$ 次の多項式である。複素数の範囲では、1 次以上の多項式は必ず根を持つ。この事実は代数学の基本定理と呼ばれ、本書では証明せずに使う。したがって、**$\mathbb{C}^d$ 上の線形演算子は、少なくとも一つの固有値と固有ベクトルを持つ。**

::: {.theorem #thm:A-hermitian-eigen title="エルミート演算子の固有値と固有ベクトル"}
$\hat{A}$ をエルミート演算子とする。

1. $\hat{A}$ の固有値は実数である。
2. $\hat{A}$ の異なる固有値に属する固有ベクトルは、互いに直交する。
:::

証明は、定理\ref{thm:04-spectral}の証明の (1) と (2) で与えた。そこでの議論は次元によらない。

他の種類の演算子の固有値にも制限がつく。$\hat{A}\ket{v}=\lambda\ket{v}$、$\ket{v}\neq0$ とする。$\hat{A}$ がユニタリなら、ノルムが保たれるので $\abs{\lambda}\norm{v}=\norm{v}$、すなわち $\abs{\lambda}=1$ である。$\hat{A}$ が射影演算子なら、$\hat{A}^2=\hat{A}$ から $\lambda^2=\lambda$、すなわち $\lambda$ は 0 か 1 である。$\hat{A}$ が半正定値なら、$\bra{v}\hat{A}\ket{v}=\lambda\braket{v}{v}\ge0$ から $\lambda\ge0$ である。

### スペクトル分解 {#sec:A-spectral}

次の定理は、定理\ref{thm:04-spectral}の主張 3 である。証明は、次元 $d$ についての数学的帰納法による。固有ベクトルを一つ見つけ、それに直交するケットの空間（次元が 1 だけ小さい）に問題を移す。

::: {.theorem #thm:A-spectral title="スペクトル分解（一般の次元）"}
$\hat{A}$ を $\mathbb{C}^d$ 上のエルミート演算子とする。このとき、$\hat{A}$ の固有ベクトルからなる $\mathbb{C}^d$ の正規直交基底 $\{\ket{e_1},\dots,\ket{e_d}\}$ が存在する。$\ket{e_k}$ の固有値を $\lambda_k$ とすると、$\lambda_k$ は実数であり

$$
\hat{A}=\sum_{k=1}^{d}\lambda_k\ketbra{e_k}{e_k}
\label{eq:A-spectral}
$$

が成り立つ。
:::

::: {.proof}
$d=1$ のとき、$\hat{A}$ は $1\times1$ のエルミート行列、すなわち一つの実数である。$\ket{e_1}$ として成分が 1 のケットをとればよい。

$d\ge2$ とし、$d-1$ 次元では定理が成り立つと仮定する。

第 1 段（固有ベクトルを一つとる）。$\hat{A}$ は少なくとも一つの固有ベクトルを持つ。それを規格化したものを $\ket{e_1}$、その固有値を $\lambda_1$ とする。定理\ref{thm:A-hermitian-eigen}により $\lambda_1$ は実数である。

第 2 段（直交補空間は $\hat{A}$ で保たれる）。$\ket{e_1}$ と直交するケットの全体を $W$ とする。$W$ は、$\ket{e_1}$ の定数倍の全体の直交補空間であり、次元は $d-1$ である。$\ket{w}$ が $W$ に属するなら、$\hat{A}\ket{w}$ も $W$ に属する。実際、式\eqref{eq:A-dagger}と $\hat{A}^\dagger=\hat{A}$ から

$$
\bra{e_1}\hat{A}\ket{w}=\bigl(\bra{w}\hat{A}\ket{e_1}\bigr)^*=\bigl(\lambda_1\braket{w}{e_1}\bigr)^*=0
\label{eq:A-invariant}
$$

である。

第 3 段（$W$ の中の問題に直す）。$W$ の正規直交基底 $\ket{f_1},\dots,\ket{f_{d-1}}$ をとる（定理\ref{thm:A-gram-schmidt}）。$(d-1)\times(d-1)$ 行列 $A'$ を $A'_{jk}=\bra{f_j}\hat{A}\ket{f_k}$ で定める。式\eqref{eq:A-dagger}から $(A'_{kj})^*=\bra{f_j}\hat{A}^\dagger\ket{f_k}=A'_{jk}$ なので、$A'$ はエルミート行列である。帰納法の仮定により、$A'$ の固有ベクトルからなる $\mathbb{C}^{d-1}$ の正規直交基底がある。それらを $m=2,\dots,d$ で番号づけし、$m$ 番目の固有ベクトルの第 $k$ 成分を $c^{(m)}_k$、固有値を $\lambda_m$（実数）と書く。すなわち

$$
\sum_{k}A'_{jk}c^{(m)}_k=\lambda_mc^{(m)}_j,
\qquad
\sum_k\bigl(c^{(m)}_k\bigr)^*c^{(n)}_k=\delta_{mn}
$$

である。

第 4 段（$\mathbb{C}^d$ に戻す）。$\ket{e_m}=\sum_kc^{(m)}_k\ket{f_k}$（$m=2,\dots,d$）とおく。第 2 段により $\hat{A}\ket{f_k}$ は $W$ に属するので、$W$ の正規直交基底で $\hat{A}\ket{f_k}=\sum_j\ket{f_j}\bra{f_j}\hat{A}\ket{f_k}=\sum_jA'_{jk}\ket{f_j}$ と展開できる（定理\ref{thm:A-completeness}の後の注意）。したがって

$$
\hat{A}\ket{e_m}=\sum_kc^{(m)}_k\hat{A}\ket{f_k}=\sum_j\Bigl(\sum_kA'_{jk}c^{(m)}_k\Bigr)\ket{f_j}=\lambda_m\sum_jc^{(m)}_j\ket{f_j}=\lambda_m\ket{e_m}
$$

であり、$\ket{e_m}$ は $\hat{A}$ の固有ベクトルである。また $\braket{e_m}{e_n}=\sum_k\bigl(c^{(m)}_k\bigr)^*c^{(n)}_k=\delta_{mn}$ である。$\ket{e_2},\dots,\ket{e_d}$ は $W$ に属するので $\ket{e_1}$ と直交する。こうして $d$ 個のケットからなる正規直交系 $\ket{e_1},\dots,\ket{e_d}$ が得られた。これは $\mathbb{C}^d$ の正規直交基底である。

第 5 段（式\eqref{eq:A-spectral}）。完全性関係を使うと、$\hat{A}=\hat{A}\hat{I}=\sum_k\hat{A}\ketbra{e_k}{e_k}=\sum_k\lambda_k\ketbra{e_k}{e_k}$ である。
:::

![スペクトル分解の証明の第 2 段の模式図（$d=3$）。$\ket{e_1}$ に直交するケットの全体 $W$ は平面であり、$\hat{A}$ は $W$ のケットを $W$ の中に移す。](../figures/fig-A-spectral-step.svg){#fig:A-spectral-step width=55%}

証明の要点は第 2 段である（図\ref{fig:A-spectral-step}）。エルミート性があるので、固有ベクトルを一つ取り除いた残りの空間の中で話が閉じる。エルミートでない行列では、これが成り立たないことがある。たとえば

$$
\begin{pmatrix} 0 & 1\\ 0 & 0 \end{pmatrix}
$$

の固有値は 0 だけであり、固有ベクトルは $(1,0)$ の定数倍しかない。固有ベクトルからなる基底は存在しない。この行列では第 2 段が破れている。固有ベクトル $(1,0)$ に直交するケット $(0,1)$ は、この行列によって $(1,0)$ に移り、$W$ の外に出る。

**縮退がある場合。**　固有値 $\lambda_1,\dots,\lambda_d$ の中には、等しいものがあってもよい。同じ固有値が 2 回以上現れるとき、その固有値は縮退しているという。相異なる固有値を $a_1,\dots,a_r$（$r\le d$）とし、同じ固有値を持つ項をまとめて

$$
\hat{P}_j=\sum_{k\,(\lambda_k=a_j)}\ketbra{e_k}{e_k}
\label{eq:A-eigenprojection}
$$

とおく（和は $\lambda_k=a_j$ となる $k$ についてとる）。すると式\eqref{eq:A-spectral}と完全性関係は

$$
\hat{A}=\sum_{j=1}^{r}a_j\hat{P}_j,
\qquad
\hat{P}_j\hat{P}_k=\delta_{jk}\hat{P}_j,
\qquad
\sum_{j=1}^{r}\hat{P}_j=\hat{I}
\label{eq:A-spectral-proj}
$$

と書ける。第 2 式は正規直交性から出る。本文の式\eqref{eq:04-spectral}は、縮退がある場合にはこの形で使う（第\ref{sec:04-general-postulates}節）。

::: {.theorem #thm:A-eigenspace title="固有空間と、その射影演算子の一意性"}
式\eqref{eq:A-eigenprojection}の記号のもとで、次が成り立つ。

1. $\hat{A}\ket{v}=a_j\ket{v}$ を満たすケット $\ket{v}$ の全体 $V_j$ は、$\lambda_k=a_j$ となる $\ket{e_k}$ たちを正規直交基底とする部分空間である。$V_j$ を固有値 $a_j$ の**固有空間**という。$\hat{P}_j$ は $V_j$ についての射影演算子\eqref{eq:A-projector}である。
2. $\hat{P}_j$ は、$\hat{A}$ の多項式として

$$
\hat{P}_j=\prod_{k\neq j}\frac{\hat{A}-a_k\hat{I}}{a_j-a_k}
\label{eq:A-proj-formula}
$$

と書ける（積は $j$ 以外のすべての $k$ についてとる。$r=1$ のときは $\hat{P}_1=\hat{I}$）。したがって $\hat{P}_j$ は、固有空間の中での正規直交基底の選び方によらず、$\hat{A}$ だけで決まる。
:::

::: {.proof}
(1) $\ket{v}=\sum_kc_k\ket{e_k}$ と展開すると、$\hat{A}\ket{v}-a_j\ket{v}=\sum_k(\lambda_k-a_j)c_k\ket{e_k}$ である。これが 0 になるのは、$\lambda_k\neq a_j$ であるすべての $k$ について $c_k=0$ のときである。すなわち、$\ket{v}$ が $\lambda_k=a_j$ となる $\ket{e_k}$ たちの線形結合のときである。

(2) 右辺を、固有値 $a_l$ の固有ベクトル $\ket{e_m}$ に作用させる。各因子の $\hat{A}$ は $a_l$ に置き換わるので、結果は $\prod_{k\neq j}\frac{a_l-a_k}{a_j-a_k}\ket{e_m}$ である。$l=j$ なら係数は 1 である。$l\neq j$ なら、$k=l$ の因子が 0 なので係数は 0 である。これは $\hat{P}_j$ の作用と同じである。基底のケットへの作用が一致するので、両辺は等しい。
:::

ボルンの規則と射影仮説は $\hat{P}_j$ だけで書かれているので、縮退した固有空間の中で基底をどう選んでも、予言は変わらない。

::: {.example #ex:A-degenerate title="縮退のあるスペクトル分解"}
$3\times3$ のエルミート行列

$$
\hat{A}=\begin{pmatrix} 1 & 1 & 0\\ 1 & 1 & 0\\ 0 & 0 & 2 \end{pmatrix}
\label{eq:A-example-deg}
$$

を考える。特性方程式は $\bigl((1-\lambda)^2-1\bigr)(2-\lambda)=-\lambda(\lambda-2)^2=0$ であり、固有値は $a_1=0$ と $a_2=2$ である。$a_2=2$ は縮退している。固有ベクトルは

$$
\ket{e_1}=\frac{1}{\sqrt2}\begin{pmatrix} 1\\ -1\\ 0 \end{pmatrix},
\qquad
\ket{e_2}=\frac{1}{\sqrt2}\begin{pmatrix} 1\\ 1\\ 0 \end{pmatrix},
\qquad
\ket{e_3}=\begin{pmatrix} 0\\ 0\\ 1 \end{pmatrix}
$$

ととれる（固有値は順に 0, 2, 2）。射影演算子は

$$
\hat{P}_1=\ketbra{e_1}{e_1}=\frac12\begin{pmatrix} 1 & -1 & 0\\ -1 & 1 & 0\\ 0 & 0 & 0 \end{pmatrix},
\qquad
\hat{P}_2=\ketbra{e_2}{e_2}+\ketbra{e_3}{e_3}=\frac12\begin{pmatrix} 1 & 1 & 0\\ 1 & 1 & 0\\ 0 & 0 & 2 \end{pmatrix}
$$

であり、$0\cdot\hat{P}_1+2\hat{P}_2=\hat{A}$、$\hat{P}_1+\hat{P}_2=\hat{I}$ が確かめられる。式\eqref{eq:A-proj-formula}は $\hat{P}_2=(\hat{A}-0\cdot\hat{I})/(2-0)=\hat{A}/2$ を与え、上の行列と一致する。

固有値 2 の固有空間の基底として、$\ket{e_2}$, $\ket{e_3}$ の代わりに

$$
\ket{g_2}=\frac12\begin{pmatrix} 1\\ 1\\ \sqrt2 \end{pmatrix},
\qquad
\ket{g_3}=\frac12\begin{pmatrix} 1\\ 1\\ -\sqrt2 \end{pmatrix}
$$

をとることもできる。これらも固有値 2 の固有ベクトルで、互いに直交する。$\ketbra{g_2}{g_2}+\ketbra{g_3}{g_3}$ を計算すると、同じ $\hat{P}_2$ になる。
:::

スペクトル分解から、次のことが分かる。

::: {.theorem #thm:A-spectral-cor title="スペクトル分解からの帰結"}
$\hat{A}$ をエルミート演算子とし、式\eqref{eq:A-spectral}のように分解する。

1. 固有ベクトル $\ket{e_1},\dots,\ket{e_d}$ を列に並べた行列 $\hat{V}$ はユニタリであり、$\hat{A}=\hat{V}D\hat{V}^\dagger$ と書ける。ここで $D$ は $\lambda_1,\dots,\lambda_d$ を対角成分とする対角行列である。
2. 任意のケット $\ket{u}$ について

$$
\bra{u}\hat{A}\ket{u}=\sum_{k}\lambda_k\abs{\braket{e_k}{u}}^2
\label{eq:A-quadratic}
$$

である。したがって、$\hat{A}$ が半正定値であることと、すべての固有値が 0 以上であることは同値である。

3. 線形演算子 $\hat{M}$ について、すべてのケット $\ket{u}$ で $\bra{u}\hat{M}\ket{u}$ が実数なら、$\hat{M}$ はエルミートである。とくに、半正定値の演算子はエルミートである。
:::

::: {.proof}
(1) $\hat{V}^\dagger\hat{V}$ の $(j,k)$ 成分は $\braket{e_j}{e_k}=\delta_{jk}$ である。標準基底の $k$ 番目のケットを $\ket{k}$ と書くと、$\hat{V}=\sum_k\ketbra{e_k}{k}$、$D=\sum_k\lambda_k\ketbra{k}{k}$ であるから、$\hat{V}D\hat{V}^\dagger=\sum_k\lambda_k\ketbra{e_k}{e_k}=\hat{A}$ である。

(2) スペクトル分解を $\bra{u}$ と $\ket{u}$ で挟む。すべての $\lambda_k\ge0$ なら右辺は 0 以上である。逆は第\ref{sec:A-eigen}節の末尾で示した。

(3) $\hat{H}=(\hat{M}+\hat{M}^\dagger)/2$、$\hat{K}=(\hat{M}-\hat{M}^\dagger)/(2i)$ とおくと、どちらもエルミートで、$\hat{M}=\hat{H}+i\hat{K}$ である。$\bra{u}\hat{M}\ket{u}=\bra{u}\hat{H}\ket{u}+i\bra{u}\hat{K}\ket{u}$ が実数なので、すべての $\ket{u}$ について $\bra{u}\hat{K}\ket{u}=0$ である。$\ket{u}$ として $\hat{K}$ の固有ベクトルをとると、$\hat{K}$ の固有値はすべて 0 と分かる。スペクトル分解により $\hat{K}=0$ であり、$\hat{M}=\hat{H}$ はエルミートである。
:::

主張 1 を、ユニタリ行列による対角化という。主張 3 により、密度演算子の条件「半正定値」（定義\ref{def:05-positive}）は、エルミート性を含んでいる。

### 可換な演算子の同時対角化 {#sec:A-simultaneous}

次の定理は、定理\ref{thm:04-commuting}である。ここでは、縮退の有無によらない証明を与える。

::: {.theorem #thm:A-simultaneous title="可換なエルミート演算子の同時固有基底（一般の次元）"}
$\mathbb{C}^d$ 上のエルミート演算子 $\hat{A}$, $\hat{B}$ について、次の二つは同値である。

1. $[\hat{A},\hat{B}]=0$。
2. $\hat{A}$ の固有ベクトルでも $\hat{B}$ の固有ベクトルでもあるケットからなる、$\mathbb{C}^d$ の正規直交基底（同時固有基底）が存在する。
:::

::: {.proof}
(2 ⇒ 1) 同時固有基底を $\{\ket{e_k}\}$ とし、$\hat{A}\ket{e_k}=\alpha_k\ket{e_k}$、$\hat{B}\ket{e_k}=\beta_k\ket{e_k}$ とする。$\hat{A}\hat{B}\ket{e_k}=\alpha_k\beta_k\ket{e_k}=\hat{B}\hat{A}\ket{e_k}$ である。基底のケットへの作用が一致するので、$\hat{A}\hat{B}=\hat{B}\hat{A}$ である。

(1 ⇒ 2) $\hat{A}$ の相異なる固有値を $a_1,\dots,a_r$、固有空間を $V_1,\dots,V_r$ とする（定理\ref{thm:A-eigenspace}）。

第 1 段（$\hat{B}$ は $\hat{A}$ の固有空間を保つ）。$\ket{v}$ が $V_j$ に属するとする。$\hat{A}\hat{B}=\hat{B}\hat{A}$ を使うと

$$
\hat{A}\bigl(\hat{B}\ket{v}\bigr)=\hat{B}\hat{A}\ket{v}=a_j\bigl(\hat{B}\ket{v}\bigr)
\label{eq:A-commute-invariant}
$$

である。すなわち $\hat{B}\ket{v}$ も $V_j$ に属する。

第 2 段（各固有空間の中で $\hat{B}$ を対角化する）。$V_j$ の次元を $m$ とし、$V_j$ の正規直交基底 $\ket{f_1},\dots,\ket{f_m}$ をとる。$m\times m$ 行列 $B'$ を $B'_{kl}=\bra{f_k}\hat{B}\ket{f_l}$ で定めると、$\hat{B}$ がエルミートなので $B'$ もエルミートである。スペクトル分解により、$B'$ の固有ベクトルからなる $\mathbb{C}^m$ の正規直交基底がある。その $n$ 番目の固有ベクトルの成分を $c^{(n)}_l$、固有値を $b_n$ とし、$\ket{g_n}=\sum_lc^{(n)}_l\ket{f_l}$ とおく。第 1 段により $\hat{B}\ket{f_l}$ は $V_j$ に属するので、定理\ref{thm:A-spectral}の証明の第 4 段と同じ計算ができて、$\hat{B}\ket{g_n}=b_n\ket{g_n}$ かつ $\braket{g_n}{g_{n'}}=\delta_{nn'}$ となる。$\ket{g_n}$ は $V_j$ に属するので、$\hat{A}\ket{g_n}=a_j\ket{g_n}$ でもある。こうして、$V_j$ の正規直交基底で、$\hat{A}$ と $\hat{B}$ の両方の固有ベクトルからなるものが得られた。

第 3 段（全体をまとめる）。第 2 段を $j=1,\dots,r$ のすべてについて行い、得られたケットを集める。異なる固有空間に属するケットは直交する（定理\ref{thm:A-hermitian-eigen}の 2）。また、定理\ref{thm:A-eigenspace}の 1 により、$V_j$ の次元は $\lambda_k=a_j$ となる $k$ の個数であり、その和は $d$ である。したがって、集めたケットは $d$ 個の正規直交系、すなわち $\mathbb{C}^d$ の正規直交基底であり、同時固有基底である。
:::

$\hat{A}$ に縮退がなければ、どの固有空間も 1 次元であり、第 2 段はすることがない。

三つの演算子 $\hat{A}$, $\hat{B}$, $\hat{C}$ が互いに可換な場合も、同じ手順ですべてに共通の固有基底が得られる。$\hat{C}$ は $\hat{A}$ とも $\hat{B}$ とも可換なので、$\hat{A}$ の固有値が $a_j$ で $\hat{B}$ の固有値が $b_n$ であるケットの全体を保つ（第 1 段と同じ計算）。その中で $\hat{C}$ について第 2 段を行えばよい。第\ref{ch:08}章では、これを互いに可換な三つの物理量の組に使う。

物理の言葉では、可換なエルミート演算子で表される物理量は**両立する**（第\ref{sec:04-commutator}節）。同時固有基底で測定すれば、両方の値が一度に得られる。

::: {.example #ex:A-simultaneous title="同時固有基底の例"}
例\ref{ex:A-degenerate}の $\hat{A}$ と、対角行列

$$
\hat{B}=\begin{pmatrix} 1 & 0 & 0\\ 0 & 1 & 0\\ 0 & 0 & -1 \end{pmatrix}
$$

を考える。$\hat{A}\hat{B}=\hat{B}\hat{A}$ である。そこでの $\ket{e_1}$, $\ket{e_2}$, $\ket{e_3}$ は同時固有基底であり、固有値の組 $(a,b)$ は順に $(0,1)$, $(2,1)$, $(2,-1)$ である。$\hat{A}$ の固有値 2 は縮退しているが、$\hat{B}$ の固有値 $\pm1$ が $\ket{e_2}$ と $\ket{e_3}$ を区別する。

一方、$\ket{g_2}$ は $\hat{A}$ の固有ベクトルだが、$\hat{B}\ket{g_2}=\ket{g_3}$ となるので、$\hat{B}$ の固有ベクトルではない。同時固有基底を得るには、固有値 2 の固有空間の中で、基底を $\ket{g_2}$, $\ket{g_3}$ から $\ket{e_2}$, $\ket{e_3}$ に選び直さなければならない。
:::

### 演算子の関数 {#sec:A-function}

::: {.definition #def:A-function title="エルミート演算子の関数"}
エルミート演算子 $\hat{A}=\sum_ja_j\hat{P}_j$（式\eqref{eq:A-spectral-proj}）と、実数 $a$ の関数 $f(a)$（値は複素数でよい）に対して

$$
f(\hat{A})=\sum_{j}f(a_j)\hat{P}_j
\label{eq:A-function}
$$

と定める。
:::

$f(\hat{A})$ は、$\hat{A}$ の固有値 $a_j$ を $f(a_j)$ に置き換えた演算子である。この定義は、多項式については通常の意味と一致する。$\hat{P}_j\hat{P}_k=\delta_{jk}\hat{P}_j$ を使うと $\hat{A}^2=\sum_{j,k}a_ja_k\hat{P}_j\hat{P}_k=\sum_ja_j^2\hat{P}_j$ であり、同様に $\hat{A}^n=\sum_ja_j^n\hat{P}_j$ となるからである。べき級数で表される関数についても同じである（各 $a_j$ で級数が収束するなら、$\hat{P}_j$ の係数ごとに和をとればよい）。とくに指数関数は

$$
e^{c\hat{A}}=\sum_{n=0}^{\infty}\frac{(c\hat{A})^n}{n!}=\sum_j\Bigl(\sum_{n=0}^{\infty}\frac{(ca_j)^n}{n!}\Bigr)\hat{P}_j=\sum_je^{ca_j}\hat{P}_j
\label{eq:A-exp}
$$

となり（$c$ は複素数）、べき級数による定義と一致する。

$f$ の値が実数なら、$f(\hat{A})$ はエルミートである。$\hat{P}_j$ がエルミートで、係数 $f(a_j)$ が実数だからである。$f$ の値の絶対値が 1 なら、$f(\hat{A})$ はユニタリである。$f(\hat{A})^\dagger f(\hat{A})=\sum_{j,k}f(a_j)^*f(a_k)\hat{P}_j\hat{P}_k=\sum_j\abs{f(a_j)}^2\hat{P}_j=\hat{I}$ となるからである。時間発展の演算子 $\hat{U}(t)=e^{-i\hat{H}t/\hbar}$（式\eqref{eq:03-unitary-exp}）が、この場合にあたる。本文では、半正定値演算子の対数（第\ref{ch:10}章のフォン・ノイマンエントロピー）にもこの定義を使う。

2 乗が恒等演算子になる演算子については、指数関数が簡単な形になる。

::: {.theorem #thm:A-exp-involution title="2 乗が恒等演算子になる演算子の指数関数"}
エルミート演算子 $\hat{S}$ が $\hat{S}^2=\hat{I}$ を満たすとき、実数 $\theta$ について

$$
e^{-i\theta\hat{S}/2}=\cos\frac{\theta}{2}\,\hat{I}-i\sin\frac{\theta}{2}\,\hat{S}
\label{eq:A-exp-involution}
$$

が成り立つ。
:::

::: {.proof}
$\hat{S}$ の固有値 $\lambda$ は $\lambda^2=1$ を満たすので、$+1$ か $-1$ である。固有値 $\pm1$ の固有空間への射影演算子を $\hat{P}_\pm$ とすると（一方の固有値しか現れないときは、他方の射影演算子を 0 とする）、$\hat{S}=\hat{P}_+-\hat{P}_-$、$\hat{I}=\hat{P}_++\hat{P}_-$ である。これを解くと $\hat{P}_\pm=(\hat{I}\pm\hat{S})/2$ となる。式\eqref{eq:A-exp}で $c=-i\theta/2$ とすると

$$
e^{-i\theta\hat{S}/2}=e^{-i\theta/2}\hat{P}_++e^{i\theta/2}\hat{P}_-=\frac{e^{-i\theta/2}+e^{i\theta/2}}{2}\,\hat{I}+\frac{e^{-i\theta/2}-e^{i\theta/2}}{2}\,\hat{S}
$$

である。式\eqref{eq:A-cos-sin}により、$\hat{I}$ の係数は $\cos(\theta/2)$、$\hat{S}$ の係数は $-i\sin(\theta/2)$ である。
:::

::: {.example #ex:A-rotation title="パウリ行列の指数関数"}
パウリ行列（式\eqref{eq:A-pauli}）はエルミートで、2 乗が $\hat{I}$ である。上の定理から

$$
\begin{aligned}
e^{-i\theta\hat{\sigma}_z/2}&=\begin{pmatrix} e^{-i\theta/2} & 0\\ 0 & e^{i\theta/2} \end{pmatrix},\\
e^{-i\theta\hat{\sigma}_x/2}&=\begin{pmatrix} \cos\frac{\theta}{2} & -i\sin\frac{\theta}{2}\\ -i\sin\frac{\theta}{2} & \cos\frac{\theta}{2} \end{pmatrix},\\
e^{-i\theta\hat{\sigma}_y/2}&=\begin{pmatrix} \cos\frac{\theta}{2} & -\sin\frac{\theta}{2}\\ \sin\frac{\theta}{2} & \cos\frac{\theta}{2} \end{pmatrix}
\end{aligned}
\label{eq:A-exp-pauli}
$$

である。第 1 式は、$\theta=\omega t$ とすると、磁場中のスピン（式\eqref{eq:03-H-spin}）の時間発展の演算子である。

$\theta=2\pi$ を入れると、どの式も $\hat{I}$ ではなく $-\hat{I}$ になる。しかし $-1=e^{i\pi}$ は全体の位相因子であり、$-\hat{I}$ を作用させても状態は変わらない（第\ref{sec:03-state-vector}節）。ブロッホ球の上では、360 度の回転で元の点に戻る。
:::

## トレース・テンソル積・部分トレース {#sec:A-trace}

トレースは、密度演算子による確率と期待値の公式（第\ref{sec:05-density}節）で使う。テンソル積は複合系の状態空間を作り（第\ref{sec:06-tensor}節）、部分トレースとシュミット分解は、複合系の一部分の状態を求めるのに使う（第\ref{sec:06-reduced}節）。

### トレース {#sec:A-trace-def}

::: {.definition #def:A-trace title="トレース"}
$d\times d$ 行列 $\hat{A}$ の対角成分の和 $\Tr\hat{A}=\sum_{j}A_{jj}$ を、$\hat{A}$ の**トレース**（trace）という。
:::

::: {.theorem #thm:A-trace title="トレースの性質"}
1. 線形性：$\Tr(c_1\hat{A}+c_2\hat{B})=c_1\Tr\hat{A}+c_2\Tr\hat{B}$。
2. 巡回性：$\Tr(\hat{A}\hat{B})=\Tr(\hat{B}\hat{A})$。三つの積では $\Tr(\hat{A}\hat{B}\hat{C})=\Tr(\hat{B}\hat{C}\hat{A})=\Tr(\hat{C}\hat{A}\hat{B})$。
3. 基底によらないこと：任意の正規直交基底 $\{\ket{e_k}\}$ について $\Tr\hat{A}=\sum_k\bra{e_k}\hat{A}\ket{e_k}$。
4. 外積のトレース：$\Tr\bigl(\ketbra{u}{v}\bigr)=\braket{v}{u}$。したがって $\Tr\bigl(\hat{A}\ketbra{u}{u}\bigr)=\bra{u}\hat{A}\ket{u}$。
5. エルミート演算子のトレースは、固有値の和（縮退した固有値は、固有空間の次元の回数だけ数える）に等しい。
:::

::: {.proof}
(1) 定義から明らかである。

(2) $\Tr(\hat{A}\hat{B})=\sum_{j,k}A_{jk}B_{kj}$ であり、$\Tr(\hat{B}\hat{A})=\sum_{j,k}B_{kj}A_{jk}$ はこれと同じ和である。三つの積では、$\hat{B}\hat{C}$ を一つの行列と見ればよい。

(3) 定理\ref{thm:A-spectral-cor}の証明の (1) と同じく $\hat{V}=\sum_k\ketbra{e_k}{k}$ とおくと、$\hat{V}$ はユニタリで、$\ket{e_k}=\hat{V}\ket{k}$ なので、$\sum_k\bra{e_k}\hat{A}\ket{e_k}=\Tr(\hat{V}^\dagger\hat{A}\hat{V})$ である。巡回性により、これは $\Tr(\hat{A}\hat{V}\hat{V}^\dagger)=\Tr\hat{A}$ に等しい。

(4) $\ketbra{u}{v}$ の $(j,j)$ 成分は $u_jv_j^*$ なので、和は $\braket{v}{u}$ である。後半は、$\ket{u}$ の代わりに $\hat{A}\ket{u}$ を入れればよい。

(5) (3) の基底として $\hat{A}$ の固有ベクトルからなる正規直交基底をとると、$\bra{e_k}\hat{A}\ket{e_k}=\lambda_k$ である。
:::

巡回性で許されるのは、先頭の因子を末尾に回す入れ替えだけである。隣どうしを入れ替えることはできない。たとえば $\Tr(\hat{\sigma}_x\hat{\sigma}_y\hat{\sigma}_z)=2i$ だが、$\Tr(\hat{\sigma}_y\hat{\sigma}_x\hat{\sigma}_z)=-2i$ である。性質 4 が、密度演算子の公式の元になっている。純粋状態の密度演算子 $\hat{\rho}=\ketbra{\psi}{\psi}$ では $\Tr(\hat{\rho}\hat{A})=\bra{\psi}\hat{A}\ket{\psi}$ となり、期待値の公式\eqref{eq:04-expval}に一致する。

### テンソル積 {#sec:A-tensor}

::: {.definition #def:A-tensor title="テンソル積（クロネッカー積）"}
$\mathbb{C}^{d_{\mathrm{A}}}$ の標準基底を $\ket{j}$、$\mathbb{C}^{d_{\mathrm{B}}}$ の標準基底を $\ket{k}$ とする。添字の組 $(j,k)$ で成分を番号づけした $d_{\mathrm{A}}d_{\mathrm{B}}$ 次元の複素ベクトル空間を $\mathbb{C}^{d_{\mathrm{A}}}\otimes\mathbb{C}^{d_{\mathrm{B}}}$ と書き、その標準基底を $\ket{jk}$ と書く。成分は、$j$ の小さい順に、同じ $j$ の中では $k$ の小さい順に並べる（2 量子ビットなら 00, 01, 10, 11）。

- ケット $\ket{a}$ と $\ket{b}$ の**テンソル積** $\ket{a}\otimes\ket{b}$ を、$(j,k)$ 成分が $a_jb_k$ のケットと定める。とくに $\ket{j}\otimes\ket{k}=\ket{jk}$ である。
- 演算子 $\hat{X}$ と $\hat{Y}$ のテンソル積 $\hat{X}\otimes\hat{Y}$ を、行 $(j,k)$・列 $(j',k')$ の成分が $X_{jj'}Y_{kk'}$ の行列と定める。
:::

行列として書くと、$\hat{X}\otimes\hat{Y}$ は、$\hat{X}$ の各成分 $X_{jj'}$ を、ブロック $X_{jj'}\hat{Y}$ に置き換えたものである。$\ket{a}\otimes\ket{b}$ の形に書けないケットが、エンタングルした状態である（第\ref{sec:06-entanglement}節）。

::: {.theorem #thm:A-tensor title="テンソル積の性質"}
1. テンソル積は、それぞれの因子について線形である。たとえば $(c_1\ket{a_1}+c_2\ket{a_2})\otimes\ket{b}=c_1\ket{a_1}\otimes\ket{b}+c_2\ket{a_2}\otimes\ket{b}$。
2. $(\hat{X}\otimes\hat{Y})(\ket{a}\otimes\ket{b})=\hat{X}\ket{a}\otimes\hat{Y}\ket{b}$。
3. $(\hat{X}\otimes\hat{Y})(\hat{X}'\otimes\hat{Y}')=\hat{X}\hat{X}'\otimes\hat{Y}\hat{Y}'$。
4. $\ket{a}\otimes\ket{b}$ と $\ket{a'}\otimes\ket{b'}$ の内積は $\braket{a}{a'}\braket{b}{b'}$ である。
5. $(\hat{X}\otimes\hat{Y})^\dagger=\hat{X}^\dagger\otimes\hat{Y}^\dagger$、$\Tr(\hat{X}\otimes\hat{Y})=\Tr\hat{X}\,\Tr\hat{Y}$。
:::

どれも成分で確かめられる。たとえば 2 の左辺の $(j,k)$ 成分は $\sum_{j',k'}X_{jj'}Y_{kk'}a_{j'}b_{k'}=\bigl(\sum_{j'}X_{jj'}a_{j'}\bigr)\bigl(\sum_{k'}Y_{kk'}b_{k'}\bigr)$ であり、右辺の $(j,k)$ 成分に等しい。ほかの性質でも、$j$ についての和と $k$ についての和が同じように分かれる。

性質 3 と 5 から、エルミート演算子どうしのテンソル積はエルミートであり、ユニタリ演算子どうしのテンソル積はユニタリである。また、性質 3 から $(\hat{X}\otimes\hat{I})(\hat{I}\otimes\hat{Y})=\hat{X}\otimes\hat{Y}=(\hat{I}\otimes\hat{Y})(\hat{X}\otimes\hat{I})$ である。別々の部分系の物理量は必ず可換であり、両立する。

::: {.example #ex:A-tensor title="テンソル積の計算"}
成分が $(1,2i)$ のケットと $(3,1-i)$ のケットのテンソル積の成分は、順に $(3,\ 1-i,\ 6i,\ 2+2i)$ である。演算子の例は

$$
\hat{\sigma}_x\otimes\hat{\sigma}_z=\begin{pmatrix} 0\cdot\hat{\sigma}_z & 1\cdot\hat{\sigma}_z\\ 1\cdot\hat{\sigma}_z & 0\cdot\hat{\sigma}_z \end{pmatrix}=\begin{pmatrix} 0&0&1&0\\ 0&0&0&-1\\ 1&0&0&0\\ 0&-1&0&0 \end{pmatrix}
$$

である。これを $\ket{01}$（成分 $(0,1,0,0)$）に作用させると、第 2 列が取り出されて $-\ket{11}$ になる。性質 2 を使えば、$\hat{\sigma}_x\ket{0}\otimes\hat{\sigma}_z\ket{1}=\ket{1}\otimes(-\ket{1})$ として同じ結果が得られる。
:::

### 部分トレース {#sec:A-partial-trace}

::: {.definition #def:A-partial-trace title="部分トレース"}
$\mathbb{C}^{d_{\mathrm{A}}}\otimes\mathbb{C}^{d_{\mathrm{B}}}$ 上の演算子 $\hat{O}$ の成分を $O_{jk,j'k'}=\bra{jk}\hat{O}\ket{j'k'}$ と書く。$\mathbb{C}^{d_{\mathrm{A}}}$ 上の演算子 $\Tr_{\mathrm{B}}\hat{O}$ を

$$
\bigl(\Tr_{\mathrm{B}}\hat{O}\bigr)_{jj'}=\sum_{k}O_{jk,j'k}
\label{eq:A-ptrace}
$$

で定め、$\mathrm{B}$ についての**部分トレース**（partial trace）という。$\mathrm{A}$ についての部分トレース $\Tr_{\mathrm{A}}\hat{O}$ も、同様に $\bigl(\Tr_{\mathrm{A}}\hat{O}\bigr)_{kk'}=\sum_jO_{jk,jk'}$ で定める。
:::

::: {.theorem #thm:A-partial-trace title="部分トレースの性質"}
1. $\Tr_{\mathrm{B}}(\hat{X}\otimes\hat{Y})=\hat{X}\,\Tr\hat{Y}$。
2. $\mathbb{C}^{d_{\mathrm{A}}}$ 上の任意の演算子 $\hat{X}$ について

$$
\Tr\bigl[(\hat{X}\otimes\hat{I})\hat{O}\bigr]=\Tr\bigl[\hat{X}\,\Tr_{\mathrm{B}}\hat{O}\bigr]
\label{eq:A-ptrace-expval}
$$

が成り立つ。

3. $\Tr\bigl(\Tr_{\mathrm{B}}\hat{O}\bigr)=\Tr\hat{O}$。また、$\hat{O}$ が半正定値なら $\Tr_{\mathrm{B}}\hat{O}$ も半正定値である。
:::

::: {.proof}
(1) $(j,j')$ 成分は $\sum_kX_{jj'}Y_{kk}=X_{jj'}\Tr\hat{Y}$ である。

(2) $\hat{X}\otimes\hat{I}$ の成分は $X_{jj'}\delta_{kk'}$ なので、左辺は $\sum_{j,j',k}X_{jj'}O_{j'k,jk}=\sum_{j,j'}X_{jj'}\bigl(\Tr_{\mathrm{B}}\hat{O}\bigr)_{j'j}$ であり、右辺に等しい。

(3) 前半は (2) で $\hat{X}=\hat{I}$ とおけばよい。後半は、$\mathbb{C}^{d_{\mathrm{A}}}$ の任意のケット $\ket{u}$ について、式\eqref{eq:A-ptrace}から $\bra{u}\bigl(\Tr_{\mathrm{B}}\hat{O}\bigr)\ket{u}=\sum_k\bigl(\bra{u}\otimes\bra{k}\bigr)\hat{O}\bigl(\ket{u}\otimes\ket{k}\bigr)\ge0$ となることから分かる。
:::

性質 2 が部分トレースの意味を表している。複合系の状態が $\hat{\rho}$ のとき、部分系 $\mathrm{A}$ だけの物理量 $\hat{X}\otimes\hat{I}$ の期待値は、$\hat{\rho}_{\mathrm{A}}=\Tr_{\mathrm{B}}\hat{\rho}$ だけで計算できる。性質 3 により、$\hat{\rho}_{\mathrm{A}}$ はトレースが 1 で半正定値であり、密度演算子である。これが縮約密度演算子である（定義\ref{def:06-partial-trace}）。

部分トレースは、$\mathrm{B}$ の基底の選び方によらない。$\mathrm{B}$ の別の正規直交基底で式\eqref{eq:A-ptrace}と同じように定義した演算子も、(2) と同じ計算で式\eqref{eq:A-ptrace-expval}を満たす（左辺のトレースは基底によらないからである）。そして、この式をすべての $\hat{X}$ について満たす演算子は一つしかない（第\ref{sec:06-reduced}節）。したがって、二つは一致する。

::: {.example #ex:A-partial-trace title="ベル状態の部分トレース"}
ベル状態 $\ket{\Phi^+}=\tfrac{1}{\sqrt2}(\ket{00}+\ket{11})$ の密度演算子は

$$
\hat{\rho}=\ketbra{\Phi^+}{\Phi^+}=\frac12\begin{pmatrix} 1&0&0&1\\ 0&0&0&0\\ 0&0&0&0\\ 1&0&0&1 \end{pmatrix}
$$

である。これを $2\times2$ のブロック四つに分ける。行と列の順序は 00, 01, 10, 11 なので、ブロックの位置が $(j,j')$、ブロックの中の位置が $(k,k')$ にあたる。部分トレースは、各ブロックのトレースをとる操作である。左上と右下のブロックのトレースは $\tfrac12$、右上と左下は 0 なので

$$
\hat{\rho}_{\mathrm{A}}=\Tr_{\mathrm{B}}\hat{\rho}=\frac12\begin{pmatrix} 1&0\\ 0&1 \end{pmatrix}=\frac{\hat{I}}{2}
$$

を得る。全体は純粋状態なのに、部分は完全混合状態である。これに対して、積状態 $\hat{\rho}=\ketbra{a}{a}\otimes\ketbra{b}{b}$ では、性質 1 により $\hat{\rho}_{\mathrm{A}}=\ketbra{a}{a}$ であり、部分も純粋状態である。
:::

### シュミット分解 {#sec:A-schmidt}

::: {.theorem #thm:A-schmidt title="シュミット分解（一般の次元）"}
$\mathbb{C}^{d_{\mathrm{A}}}\otimes\mathbb{C}^{d_{\mathrm{B}}}$ の規格化されたケット $\ket{\Psi}=\sum_{j,k}c_{jk}\ket{jk}$ は、$\mathbb{C}^{d_{\mathrm{A}}}$ の正規直交系 $\ket{u_1},\dots,\ket{u_r}$、$\mathbb{C}^{d_{\mathrm{B}}}$ の正規直交系 $\ket{v_1},\dots,\ket{v_r}$、和が 1 の正の実数 $\lambda_1,\dots,\lambda_r$ を使って

$$
\ket{\Psi}=\sum_{m=1}^{r}\sqrt{\lambda_m}\,\ket{u_m}\otimes\ket{v_m}
\label{eq:A-schmidt}
$$

と書ける。$\lambda_1,\dots,\lambda_r$ は、$\hat{\rho}_{\mathrm{A}}$ の 0 でない固有値であり、$\hat{\rho}_{\mathrm{B}}$ の 0 でない固有値でもある。
:::

定理\ref{thm:06-schmidt}は、これを 2 量子ビットについて、係数が 0 の項も含めて正規直交基底で書いたものである。そこでの証明は、次元によらず成り立つ。$\hat{\rho}_{\mathrm{A}}$ の固有ベクトル $\ket{u_m}$（固有値 $\lambda_m$）で $\ket{\Psi}=\sum_m\ket{u_m}\otimes\ket{\tilde{w}_m}$ と展開すると、$\braket{\tilde{w}_{m'}}{\tilde{w}_m}=\lambda_m\delta_{mm'}$ となる。そこで、$\lambda_m>0$ の項だけを残し、$\ket{v_m}=\ket{\tilde{w}_m}/\sqrt{\lambda_m}$ とおけばよい。

$\sqrt{\lambda_m}$ がシュミット係数である。項の数 $r$ が 1 なら $\ket{\Psi}$ は積状態であり、2 以上ならエンタングルしている。

::: {.example #ex:A-schmidt title="シュミット分解の計算"}
2 量子ビットの状態 $\ket{\Psi}=\tfrac{1}{\sqrt{10}}\bigl(2\ket{00}+\ket{01}+\ket{10}+2\ket{11}\bigr)$ を考える。係数 $c_{jk}$ を並べた行列を $C$ とすると、$\hat{\rho}_{\mathrm{A}}=CC^\dagger$（式\eqref{eq:06-reduced-C}）であるから

$$
C=\frac{1}{\sqrt{10}}\begin{pmatrix} 2&1\\ 1&2 \end{pmatrix},
\qquad
\hat{\rho}_{\mathrm{A}}=\frac{1}{10}\begin{pmatrix} 5&4\\ 4&5 \end{pmatrix}
$$

である。$\hat{\rho}_{\mathrm{A}}$ の固有ベクトルは $\ket{+}$ と $\ket{-}$ で、固有値は $\tfrac{9}{10}$ と $\tfrac{1}{10}$ である。$\ket{\Psi}$ の $\mathrm{A}$ の部分と $\ket{\pm}$ の内積をとると、$\ket{\tilde{w}_1}=\tfrac{3}{\sqrt{10}}\ket{+}$、$\ket{\tilde{w}_2}=\tfrac{1}{\sqrt{10}}\ket{-}$ となる。したがって

$$
\ket{\Psi}=\frac{3}{\sqrt{10}}\ket{+}\otimes\ket{+}+\frac{1}{\sqrt{10}}\ket{-}\otimes\ket{-}
$$

である。検算として $\ket{00}$ の係数を見ると、$\tfrac{3}{\sqrt{10}}\cdot\tfrac12+\tfrac{1}{\sqrt{10}}\cdot\tfrac12=\tfrac{2}{\sqrt{10}}$ で、元の式と合う。項が二つあるので、この状態はエンタングルしている。ただし $\Tr\hat{\rho}_{\mathrm{A}}^2=0.82$ であり、ベル状態の 0.5 よりも、純粋状態の 1 に近い。
:::

式\eqref{eq:A-schmidt}を係数行列の言葉で書くと

$$
C=\sum_{m=1}^{r}\sqrt{\lambda_m}\,\ketbra{u_m}{t_m}
\label{eq:A-svd}
$$

となる。ここで $\ket{t_m}$ は、$\ket{v_m}$ の成分を複素共役にしたケットである。行列をこの形に書くことを、線形代数では特異値分解という。

## 確率 {#sec:A-probability}

確率の規則は、第\ref{sec:01-probability}節と第\ref{sec:01-composite}節で導入した。この節では用語をまとめ、最後に、通常の確率論と量子力学の確率との関係を、第\ref{ch:07}・\ref{ch:08}章の結論に即して述べる。

### 確率空間と確率変数 {#sec:A-prob-space}

::: {.definition #def:A-probability title="標本空間・確率変数・同時分布"}
起こりうる結果を一つ残らず、重複なく並べた集合 $\Omega$ を**標本空間**（sample space）という。この節では、$\Omega$ が有限集合の場合で説明する。連続な場合（第\ref{ch:01}章の相空間など）は、和を積分に、$p(\omega)$ を確率密度に置き換える。$\Omega$ の各要素 $\omega$ に、0 以上で総和が 1 の数 $p(\omega)$ を割り当てたものを**確率分布**という。

- $\Omega$ の部分集合 $E$ を**出来事**（事象）といい、その確率を $\Pr(E)=\sum_{\omega\in E}p(\omega)$ と定める。
- $\Omega$ の各要素に数を対応させる関数 $X(\omega)$ を**確率変数**（random variable）という。$X$ が値 $x$ をとる確率は、$X(\omega)=x$ となる $\omega$ についての $p(\omega)$ の和である。
- 二つの確率変数 $X$, $Y$ について、$\Pr(x,y)=\Pr(X=x\ \text{かつ}\ Y=y)$ を**同時分布**という。$\Pr(x)=\sum_y\Pr(x,y)$ が**周辺分布**、$\Pr(x\mid y)=\Pr(x,y)/\Pr(y)$ が**条件付き確率**である。すべての $x$, $y$ で $\Pr(x,y)=\Pr(x)\Pr(y)$ のとき、$X$ と $Y$ は**独立**であるという。
- $\expval{X}=\sum_\omega X(\omega)p(\omega)=\sum_xx\Pr(X=x)$ を $X$ の**期待値**、$(\Delta X)^2=\expval{(X-\expval{X})^2}$ を**分散**、その平方根 $\Delta X$ を**標準偏差**という。
:::

第\ref{ch:10}章では、確率変数を「確率的に値をとる量」と述べた。$\omega$ が確率 $p(\omega)$ で選ばれ、そのとき値 $X(\omega)$ をとる、と読めば同じものである。

::: {.theorem #thm:A-probability title="期待値と分散の性質"}
1. 任意の確率変数 $X$, $Y$ と実数 $c$ について、$\expval{X+Y}=\expval{X}+\expval{Y}$、$\expval{cX}=c\expval{X}$。
2. $(\Delta X)^2=\expval{X^2}-\expval{X}^2$。
3. $X$ と $Y$ が独立なら $\expval{XY}=\expval{X}\expval{Y}$。
4. ベイズの定理：$\Pr(x\mid y)=\Pr(y\mid x)\Pr(x)/\Pr(y)$。
:::

どれも定義から直接確かめられる。1 は、$X$ と $Y$ が独立でなくても成り立つ。

::: {.example #ex:A-dice title="さいころ"}
偏りのないさいころを 1 回振る。$\Omega=\{1,2,3,4,5,6\}$、$p(\omega)=\tfrac16$ である。出た目 $N(\omega)=\omega$ については、$\expval{N}=\tfrac72$、$(\Delta N)^2=\tfrac{91}{6}-\tfrac{49}{4}=\tfrac{35}{12}$ である。

次に、$X$ は目が偶数なら $+1$、奇数なら $-1$ とし、$Y$ は目が 4 以上（大）なら $+1$、3 以下（小）なら $-1$ とする。同時分布は表\ref{tbl:A-dice}のとおりである。条件付き確率は $\Pr(\text{偶}\mid\text{大})=\tfrac13\big/\tfrac12=\tfrac23$ であり、大きい目だと知らされると、偶数である確率は $\tfrac12$ から $\tfrac23$ に上がる。$\Pr(\text{偶},\text{大})=\tfrac13$ は $\Pr(\text{偶})\Pr(\text{大})=\tfrac14$ と異なるので、$X$ と $Y$ は独立ではない。実際、$\expval{X}=\expval{Y}=0$ だが、$\expval{XY}=\tfrac23-\tfrac13=\tfrac13$ である。

独立な例もある。目を $\{1,2\}$, $\{3,4\}$, $\{5,6\}$ の三つの組に分け、どの組に入るかを $Z$ とする。どの組にも偶数と奇数が一つずつあるので、$\Pr(X=x,Z=z)=\tfrac16=\tfrac12\cdot\tfrac13$ であり、$X$ と $Z$ は独立である。
:::

| | $Y=+1$（大） | $Y=-1$（小） | 周辺分布 $\Pr(x)$ |
|---|---|---|---|
| $X=+1$（偶） | 1/3 | 1/6 | 1/2 |
| $X=-1$（奇） | 1/6 | 1/3 | 1/2 |
| 周辺分布 $\Pr(y)$ | 1/2 | 1/2 | 1 |
: さいころの目の偶奇 $X$ と大小 $Y$ の同時分布。 {#tbl:A-dice}

### 量子力学の確率との関係 {#sec:A-prob-quantum}

上の枠組みは、コルモゴロフ（A. N. Kolmogorov）が定式化した通常の確率論である。そこでは、すべての確率変数が同じ $\Omega$ の上の関数なので、どんな確率変数の組にも同時分布がある。古典力学の統計的状態（第\ref{sec:01-probability}節）はこの形をしている。$\Omega$ が相空間、確率分布が $\mu$、物理量が相空間上の関数である。

量子力学でも、一つの測定に限れば同じである。物理量 $\hat{A}=\sum_ja_j\hat{P}^A_j$ の測定結果の確率 $\Pr(a_j)=\bra{\psi}\hat{P}^A_j\ket{\psi}$ は、0 以上で総和が 1 であり、測定結果の集合を $\Omega$ とする確率分布である。

両立する物理量 $\hat{A}$ と $\hat{B}=\sum_kb_k\hat{P}^B_k$ を一緒に測る場合も同じである。$\hat{P}^A_j$ と $\hat{P}^B_k$ は可換なので（第\ref{sec:04-commutator}節）、積 $\hat{P}^A_j\hat{P}^B_k$ は、エルミート共役をとっても 2 乗しても変わらず、射影演算子である。したがって $\Pr(a_j,b_k)=\bra{\psi}\hat{P}^A_j\hat{P}^B_k\ket{\psi}$ は 0 以上で、$k$ について和をとれば $\Pr(a_j)$ に戻る。これは、結果の組の集合を $\Omega$ とする同時分布である。

違いが現れるのは、両立しない物理量を合わせて考えるときである。両立しない物理量は一緒には測れず、量子力学はその同時分布を与えない。それでも、測らなかった物理量にも値があると考えて、すべての物理量を一つの $\Omega$ の上の確率変数で表せないだろうか。第\ref{ch:07}章の結論は、次の二つの条件を課すとそれができない、というものである。CHSH の設定（第\ref{sec:07-chsh}節）で、アリスの設定 $x$ とボブの設定 $y$（どちらも 0 か 1）での結果を、値 $\pm1$ をとる確率変数 $A_x(\omega)$, $B_y(\omega)$ で表すとする。

1. $A_x(\omega)$ はボブの設定 $y$ によらず、$B_y(\omega)$ はアリスの設定 $x$ によらない。これは、結果が $\omega$ で確定する場合の局所性 (L)（式\eqref{eq:07-L}）である。
2. 確率分布 $p(\omega)$ は、どの設定の組 $(x,y)$ を測るかによらない。これは測定の独立性 (I)（式\eqref{eq:07-I}）である。

このとき、どの $\omega$ でも $A_0(B_0+B_1)+A_1(B_0-B_1)=\pm2$ であるから（式\eqref{eq:07-det-identity}）、共通の $p(\omega)$ で期待値をとった $S$ は $\abs{S}\le2$ を満たす（定理\ref{thm:07-chsh}）。ところが量子力学は $\abs{S}=2\sqrt2$ となる状態と測定を与え（第\ref{sec:07-quantum}節）、実験もそれを支持する。したがって、二つの条件を満たす表し方では、量子力学の予言を再現できない。結果が $\omega$ から確率的に決まるとしても、(L) と (I) のもとで結論は同じである。ファイン（A. Fine）は、この設定では、(L) と (I) を満たす模型が存在することと、四つの確率変数 $A_0,A_1,B_0,B_1$ の同時分布で四つの設定の組の統計をすべて再現できることとが同値であることを示した\cite{fine1982}。

条件を外せば、すべての物理量に値を持たせることはできる。条件 1 を外すと、値は相手の設定にも依存する（ボーム力学、第\ref{sec:15-bohm}節）。条件 2 を外すと、$p(\omega)$ が設定の組ごとに違ってよい。測らなかった物理量に値を与えない立場もある（表\ref{tbl:07-exits}）。

コッヘン–シュペッカーの定理（定理\ref{thm:08-ks}）は、確率分布を考える前の段階の主張である。3 次元以上の系では、一緒に測る相手（文脈）によらない値を、両立する物理量どうしの関数関係を保ったまま、すべての物理量に割り当てることができない。ここでも、値が文脈に依存することを認めれば、割り当ては可能である（第\ref{sec:08-meaning}節）。

まとめると、量子力学の確率は、一緒に測れる物理量の組ごとには通常の確率である。しかし、異なる組の確率を、条件 1 と 2 を満たす確率変数として一つの $\Omega$ の上にまとめることはできない（表\ref{tbl:A-one-omega}）。

| 場合 | 一つの $\Omega$ の上の確率変数で表せるか |
|---|---|
| 古典力学の統計的状態 | 表せる（$\Omega$ は相空間） |
| 量子力学の一つの測定 | 表せる（$\Omega$ は測定結果の集合） |
| 両立する物理量の測定 | 表せる（$\Omega$ は結果の組の集合） |
| 両立しない物理量を合わせた場合（CHSH の四つの設定の組） | 条件 1 と 2 を課すと表せない。どちらかを外せば表せる |
: 確率を一つの標本空間の上にまとめられるかどうか。 {#tbl:A-one-omega}

## 無限次元の場合 {#sec:A-infinite}

位置と運動量を扱う第\ref{sec:04-position-momentum}節では、状態空間が無限次元になる。この節では、有限次元との対応と違いをまとめ、本書が無限次元をどの水準で扱うかを述べる。

### 波動関数と正準交換関係 {#sec:A-wavefunction}

直線上の粒子の状態は、波動関数 $\psi(x)$ で表される。$\psi(x)$ は、$\int\abs{\psi(x)}^2\dd x=1$ を満たす複素数値の関数である（積分は直線全体でとる）。成分の番号 $k$ が連続な変数 $x$ に、和が積分に置き換わる。内積は $\braket{\phi}{\psi}=\int\phi(x)^*\psi(x)\,\dd x$、位置の演算子は $(\hat{x}\psi)(x)=x\psi(x)$、運動量の演算子は $(\hat{p}\psi)(x)=-i\hbar\,\partial\psi/\partial x$ であり、正準交換関係 $[\hat{x},\hat{p}]=i\hbar\hat{I}$（式\eqref{eq:04-xp}）が成り立つ。この関係は、有限次元では実現できない。

::: {.theorem #thm:A-no-finite-ccr title="正準交換関係は有限次元では成り立たない"}
$[\hat{X},\hat{P}]=i\hbar\hat{I}$ を満たす $d\times d$ 行列 $\hat{X}$, $\hat{P}$ は存在しない。
:::

::: {.proof}
両辺のトレースをとる。左辺は、トレースの巡回性により $\Tr(\hat{X}\hat{P})-\Tr(\hat{P}\hat{X})=0$ である。右辺は $i\hbar\Tr\hat{I}=i\hbar d$ であり、0 ではない。
:::

無限次元では、$\hat{x}\hat{p}$ のトレースにあたる和が収束しないので、この論法は使えない。したがって、正準交換関係を厳密に満たす位置と運動量を持つ系の状態空間は、無限次元でなければならない。

::: {.example #ex:A-discretized title="離散化した位置と運動量"}
直線上に間隔 $\epsilon$ で $N$ 個の点 $x_k=k\epsilon$（$k=1,\dots,N$）をとり、波動関数をその点での値 $\psi_k$ で代表させる。範囲の外では $\psi_0=\psi_{N+1}=0$ とする。位置を対角行列 $(\hat{X}\psi)_k=x_k\psi_k$ で、運動量を差分 $(\hat{P}\psi)_k=-i\hbar(\psi_{k+1}-\psi_{k-1})/(2\epsilon)$ で近似する。交換子を計算すると

$$
\bigl([\hat{X},\hat{P}]\psi\bigr)_k=-\frac{i\hbar}{2\epsilon}\bigl[(x_k-x_{k+1})\psi_{k+1}-(x_k-x_{k-1})\psi_{k-1}\bigr]=i\hbar\,\frac{\psi_{k+1}+\psi_{k-1}}{2}
$$

である。端の点 $k=1$, $N$ でも、外側の値を 0 として同じ式が成り立つ。右辺は $i\hbar\psi_k$ ではなく、両隣の平均である。$N\times N$ 行列 $[\hat{X},\hat{P}]$ の対角成分はすべて 0 であり、トレースは 0 で、定理と合っている。$\psi_k$ が隣どうしでほとんど変わらない滑らかな状態に対してだけ、右辺は $i\hbar\psi_k$ に近い。有限個の点では、交換関係は近似的にしか成り立たない。
:::

### 連続スペクトルとデルタ関数 {#sec:A-delta}

有限次元では、物理量の測定値は固有値であり、固有ベクトルが正規直交基底をなした。$\hat{x}$ と $\hat{p}$ では、これがそのままの形では成り立たない。$\hat{x}$ の固有値方程式 $x\psi(x)=x_0\psi(x)$ を満たす関数は、$x\neq x_0$ で 0 でなければならず、$\int\abs{\psi}^2\dd x=1$ を満たせない。$\hat{p}$ の固有関数である平面波 $e^{ipx/\hbar}$ も、規格化できない。それでも位置と運動量の測定値は、実数の全体にわたる。このような測定値の集合を**連続スペクトル**という。これを有限次元と同じ形の式で扱う道具が、デルタ関数である。

::: {.definition #def:A-delta title="ディラックのデルタ関数"}
連続な関数 $f(x)$ のすべてについて

$$
\int f(x)\,\delta(x-x_0)\,\dd x=f(x_0)
\label{eq:A-delta}
$$

となるものとして扱う記号 $\delta(x-x_0)$ を、**ディラックのデルタ関数**という（第\ref{sec:01-probability}節）。
:::

デルタ関数は通常の関数ではない。$x_0$ を中心とする幅 $\epsilon$、高さ $1/\epsilon$ の長方形の関数で $\epsilon\to0$ としたときの、積分の中での働きを表す記号である。たとえば $f(x)=x^2$ では、長方形の関数を掛けた積分は $x_0^2+\epsilon^2/12$ であり、$\epsilon\to0$ で $f(x_0)$ に収束する。式\eqref{eq:A-delta}は、和の中でのクロネッカーのデルタの働き $\sum_kf_k\delta_{kj}=f_j$ の連続版である。

デルタ関数を使うと、位置が $x$ に確定した状態を表す記号 $\ket{x}$ と、運動量が $p$ に確定した状態を表す記号 $\ket{p}$ について、有限次元の式に対応する式が書ける（表\ref{tbl:A-discrete-continuous}）。$\ket{x}$ と $\ket{p}$ の関係は

$$
\braket{x}{p}=\frac{1}{\sqrt{2\pi\hbar}}\,e^{ipx/\hbar},
\qquad
\braket{p}{p'}=\int\braket{p}{x}\braket{x}{p'}\,\dd x=\frac{1}{2\pi\hbar}\int e^{i(p'-p)x/\hbar}\,\dd x=\delta(p-p')
\label{eq:A-xp-overlap}
$$

である。第 2 式では、完全性 $\int\ketbra{x}{x}\,\dd x=\hat{I}$ を挿入した。最後の等号は、フーリエ変換の反転公式にあたる事実で、ここでは証明しない。運動量の波動関数は $\tilde{\psi}(p)=\braket{p}{\psi}=\int\braket{p}{x}\braket{x}{\psi}\,\dd x$ であり、式\eqref{eq:04-momentum-wf}に一致する。

| | 有限次元 | 位置（連続） |
|---|---|---|
| 状態の成分 | $\psi_k=\braket{e_k}{\psi}$ | $\psi(x)=\braket{x}{\psi}$ |
| 正規直交性 | $\braket{e_j}{e_k}=\delta_{jk}$ | $\braket{x}{x'}=\delta(x-x')$ |
| 完全性 | $\sum_k\ketbra{e_k}{e_k}=\hat{I}$ | $\int\ketbra{x}{x}\,\dd x=\hat{I}$ |
| 内積 | $\braket{\phi}{\psi}=\sum_k\phi_k^*\psi_k$ | $\braket{\phi}{\psi}=\int\phi(x)^*\psi(x)\,\dd x$ |
| 測定結果の確率 | $\Pr(k)=\abs{\psi_k}^2$ | 区間 $[a,b]$ で見つかる確率 $\int_a^b\abs{\psi(x)}^2\dd x$ |
| 物理量 | $\sum_ka_k\ketbra{e_k}{e_k}$ | $\hat{x}=\int x\ketbra{x}{x}\,\dd x$ |
: 有限次元の式と、位置についての式の対応。運動量についても、$x$ を $p$ に、$\psi(x)$ を $\tilde{\psi}(p)$ に置き換えた式が成り立つ。 {#tbl:A-discrete-continuous}

### 本書の扱いの水準 {#sec:A-rigor}

本書は、無限次元の場合を「有限次元の式で、和を積分に、クロネッカーのデルタをデルタ関数に置き換えたもの」として扱う。数学的に厳密な理論では、次の点に注意が必要である。

- $\ket{x}$ や平面波は規格化できないので、状態空間の元ではない。厳密な理論では、固有ベクトルの代わりに、$[a,b]$ の外で波動関数を 0 にする射影演算子 $\hat{P}_{[a,b]}$ を使う。位置が区間 $[a,b]$ で見つかる確率は $\bra{\psi}\hat{P}_{[a,b]}\ket{\psi}=\int_a^b\abs{\psi(x)}^2\dd x$ となり、ボルンの規則\eqref{eq:04-born}と同じ形になる。スペクトル分解も、このような射影演算子で定式化される。
- $\hat{x}$ や $\hat{p}$ は、すべての状態に作用させられるわけではない。$x\psi(x)$ の絶対値の 2 乗が積分できない $\psi$ や、微分できない $\psi$ があるからである。そこで、演算子ごとに、作用させてよい状態の範囲（定義域）を指定する。その結果、有限次元では一つだったエルミート性の条件が、定義域の扱いによって弱い条件と強い条件に分かれる。スペクトル分解が成り立つのは、強いほうの条件（自己共役という）を満たす演算子である。本書では、この区別に立ち入らない。
- トレースや無限個の項の和は、収束するとは限らない。

本書で位置を持つ粒子が現れるのは、二重スリットの干渉（第\ref{ch:02}章）、位置と運動量の不確定性関係（第\ref{ch:04}章）、デコヒーレンスの見積もり（第\ref{ch:13}章）、ボーム力学と客観的収縮理論（第\ref{ch:15}章）である。そこで行う計算は、どれも上の扱いで足りる。無限次元の厳密な定式化は、フォン・ノイマンが与えた\cite{vonneumann1932}（付録\ref{ch:C}の第\ref{sec:C-textbooks}節）。定義域と自己共役性を含めて厳密に述べた現代の教科書には、ホール（B. C. Hall）のもの\cite{hall2013}がある。

## パウリ行列の公式集 {#sec:A-pauli}

パウリ行列（第\ref{sec:04-pauli}節）の公式を、導出の要点とともにまとめる。

### 定義と積の公式 {#sec:A-pauli-def}

パウリ行列は

$$
\hat{\sigma}_x=\begin{pmatrix} 0&1\\ 1&0 \end{pmatrix},
\qquad
\hat{\sigma}_y=\begin{pmatrix} 0&-i\\ i&0 \end{pmatrix},
\qquad
\hat{\sigma}_z=\begin{pmatrix} 1&0\\ 0&-1 \end{pmatrix}
\label{eq:A-pauli}
$$

である。三つともエルミートかつユニタリで、トレースは 0、固有値は $\pm1$ である。基底 $\ket{0}$, $\ket{1}$ への作用は

$$
\begin{aligned}
\hat{\sigma}_x\ket{0}&=\ket{1}, & \hat{\sigma}_y\ket{0}&=i\ket{1}, & \hat{\sigma}_z\ket{0}&=\ket{0},\\
\hat{\sigma}_x\ket{1}&=\ket{0}, & \hat{\sigma}_y\ket{1}&=-i\ket{0}, & \hat{\sigma}_z\ket{1}&=-\ket{1}
\end{aligned}
\label{eq:A-pauli-action}
$$

である。以下、添字 $j,k,l$ は $x,y,z$ のどれかを表す。実数のベクトル $\vb{a}$ に対して $\vb{a}\cdot\hat{\vb{\sigma}}=a_x\hat{\sigma}_x+a_y\hat{\sigma}_y+a_z\hat{\sigma}_z$ と書く（$\hat{\vb{\sigma}}\cdot\vb{a}$ とも書く）。記号 $\varepsilon_{jkl}$ を、$(j,k,l)$ が $(x,y,z)$, $(y,z,x)$, $(z,x,y)$ のとき $+1$、$(y,x,z)$, $(x,z,y)$, $(z,y,x)$ のとき $-1$、それ以外は 0 と定める。ベクトル積の成分は $(\vb{a}\times\vb{b})_l=\sum_{j,k}\varepsilon_{jkl}a_jb_k$ である。

::: {.theorem #thm:A-pauli-product title="パウリ行列の積"}
1. 積の公式：

$$
\hat{\sigma}_j\hat{\sigma}_k=\delta_{jk}\hat{I}+i\sum_{l}\varepsilon_{jkl}\hat{\sigma}_l
\label{eq:A-pauli-product}
$$

すなわち $\hat{\sigma}_j^2=\hat{I}$ であり、$\hat{\sigma}_x\hat{\sigma}_y=i\hat{\sigma}_z$, $\hat{\sigma}_y\hat{\sigma}_z=i\hat{\sigma}_x$, $\hat{\sigma}_z\hat{\sigma}_x=i\hat{\sigma}_y$ で、順序を逆にすると符号が変わる。

2. 交換子は $[\hat{\sigma}_j,\hat{\sigma}_k]=2i\sum_l\varepsilon_{jkl}\hat{\sigma}_l$ である。また $\hat{\sigma}_j\hat{\sigma}_k+\hat{\sigma}_k\hat{\sigma}_j=2\delta_{jk}\hat{I}$ である。
3. $\Tr\hat{\sigma}_j=0$、$\Tr(\hat{\sigma}_j\hat{\sigma}_k)=2\delta_{jk}$。
4. 実数のベクトル $\vb{a}$, $\vb{b}$ について

$$
(\vb{a}\cdot\hat{\vb{\sigma}})(\vb{b}\cdot\hat{\vb{\sigma}})=(\vb{a}\cdot\vb{b})\hat{I}+i(\vb{a}\times\vb{b})\cdot\hat{\vb{\sigma}}
\label{eq:A-pauli-ab}
$$

が成り立つ。とくに、単位ベクトル $\vb{n}$ について $(\hat{\vb{\sigma}}\cdot\vb{n})^2=\hat{I}$ である。
:::

::: {.proof}
(1) は行列の積を計算すればよい。たとえば $\hat{\sigma}_x\hat{\sigma}_y$ は対角成分が $i$, $-i$ の対角行列、すなわち $i\hat{\sigma}_z$ であり、エルミート共役をとると $\hat{\sigma}_y\hat{\sigma}_x=-i\hat{\sigma}_z$ である。(2) は、(1) の式と、$j$ と $k$ を入れ替えた式との差と和である。(3) の後半は (1) のトレースである。(4) は、(1) に $a_jb_k$ を掛けて $j$, $k$ について和をとったものである。
:::

::: {.theorem #thm:A-pauli-expansion title="パウリ行列による展開"}
任意の $2\times2$ 行列 $\hat{M}$ は

$$
\hat{M}=\frac12\Bigl[(\Tr\hat{M})\,\hat{I}+\sum_{j}\Tr(\hat{M}\hat{\sigma}_j)\,\hat{\sigma}_j\Bigr]
\label{eq:A-pauli-expansion}
$$

と一通りに書ける。$\hat{M}$ がエルミートであることと、係数がすべて実数であることは同値である。実数 $a_0$ と実数のベクトル $\vb{a}$ について、$a_0\hat{I}+\vb{a}\cdot\hat{\vb{\sigma}}$ の固有値は $a_0\pm\abs{\vb{a}}$ である。
:::

::: {.proof}
$\hat{M}=c_0\hat{I}+\sum_jc_j\hat{\sigma}_j$ とおくと、成分は $M_{00}=c_0+c_z$, $M_{11}=c_0-c_z$, $M_{01}=c_x-ic_y$, $M_{10}=c_x+ic_y$ であり、四つの係数について一通りに解ける。両辺のトレースをとると $\Tr\hat{M}=2c_0$、$\hat{\sigma}_j$ を掛けてからトレースをとると $\Tr(\hat{M}\hat{\sigma}_j)=2c_j$ である。$\hat{M}^\dagger=c_0^*\hat{I}+\sum_jc_j^*\hat{\sigma}_j$ なので、展開が一通りであることから、$\hat{M}^\dagger=\hat{M}$ と係数が実数であることは同値である。固有値については、$(\vb{a}\cdot\hat{\vb{\sigma}})^2=\abs{\vb{a}}^2\hat{I}$ とトレースが 0 であることから、$\vb{a}\cdot\hat{\vb{\sigma}}$ の固有値は $+\abs{\vb{a}}$ と $-\abs{\vb{a}}$ である。
:::

密度演算子に使うと、$\Tr\hat{\rho}=1$ から

$$
\hat{\rho}=\frac12\bigl(\hat{I}+\vb{r}\cdot\hat{\vb{\sigma}}\bigr),
\qquad
r_j=\Tr(\hat{\rho}\hat{\sigma}_j)
\label{eq:A-bloch-rho}
$$

となる（式\eqref{eq:05-bloch-rho}）。固有値は $(1\pm\abs{\vb{r}})/2$ であり、半正定値の条件は $\abs{\vb{r}}\le1$ である。

### 固有状態と射影演算子 {#sec:A-pauli-eigen}

| 演算子 | 固有値 $+1$ | 固有値 $-1$ |
|---|---|---|
| $\hat{\sigma}_z$ | $\ket{0}$ | $\ket{1}$ |
| $\hat{\sigma}_x$ | $\ket{+}=\tfrac{1}{\sqrt2}(\ket{0}+\ket{1})$ | $\ket{-}=\tfrac{1}{\sqrt2}(\ket{0}-\ket{1})$ |
| $\hat{\sigma}_y$ | $\ket{{+i}}=\tfrac{1}{\sqrt2}(\ket{0}+i\ket{1})$ | $\ket{{-i}}=\tfrac{1}{\sqrt2}(\ket{0}-i\ket{1})$ |
: パウリ行列の固有状態。 {#tbl:A-pauli-eigen}

極角 $\theta$、方位角 $\varphi$ の単位ベクトル $\vb{n}=(\sin\theta\cos\varphi,\ \sin\theta\sin\varphi,\ \cos\theta)$ の方向については

$$
\hat{\vb{\sigma}}\cdot\vb{n}=\begin{pmatrix} \cos\theta & e^{-i\varphi}\sin\theta\\ e^{i\varphi}\sin\theta & -\cos\theta \end{pmatrix}
\label{eq:A-sigma-n}
$$

であり、固有値 $+1$ と $-1$ の固有状態は

$$
\ket{\uparrow_{\vb{n}}}=\cos\frac{\theta}{2}\ket{0}+e^{i\varphi}\sin\frac{\theta}{2}\ket{1},
\qquad
\ket{\downarrow_{\vb{n}}}=\sin\frac{\theta}{2}\ket{0}-e^{i\varphi}\cos\frac{\theta}{2}\ket{1}
\label{eq:A-updown}
$$

である（式\eqref{eq:03-bloch-state}）。固有空間への射影演算子は

$$
\ketbra{\uparrow_{\vb{n}}}{\uparrow_{\vb{n}}}=\frac12\bigl(\hat{I}+\hat{\vb{\sigma}}\cdot\vb{n}\bigr),
\qquad
\ketbra{\downarrow_{\vb{n}}}{\downarrow_{\vb{n}}}=\frac12\bigl(\hat{I}-\hat{\vb{\sigma}}\cdot\vb{n}\bigr)
\label{eq:A-pauli-projector}
$$

である。これと積の公式\eqref{eq:A-pauli-ab}から、単位ベクトル $\vb{n}$, $\vb{m}$ について

$$
\bra{\uparrow_{\vb{n}}}\hat{\vb{\sigma}}\cdot\vb{m}\ket{\uparrow_{\vb{n}}}=\Tr\Bigl[\frac12\bigl(\hat{I}+\hat{\vb{\sigma}}\cdot\vb{n}\bigr)\,\hat{\vb{\sigma}}\cdot\vb{m}\Bigr]=\vb{n}\cdot\vb{m}
\label{eq:A-pauli-expval}
$$

$$
\abs{\braket{\uparrow_{\vb{m}}}{\uparrow_{\vb{n}}}}^2=\Tr\Bigl[\frac12\bigl(\hat{I}+\hat{\vb{\sigma}}\cdot\vb{n}\bigr)\,\frac12\bigl(\hat{I}+\hat{\vb{\sigma}}\cdot\vb{m}\bigr)\Bigr]=\frac{1+\vb{n}\cdot\vb{m}}{2}
\label{eq:A-pauli-overlap}
$$

が出る（式\eqref{eq:04-bloch-expval}、式\eqref{eq:03-cos2}）。どちらの計算でも、トレースに残るのは $\hat{I}$ に比例する項だけである。混合状態では、同じ計算で $\Tr(\hat{\rho}\,\hat{\vb{\sigma}}\cdot\vb{m})=\vb{r}\cdot\vb{m}$ となる。

### 回転 {#sec:A-pauli-rotation}

単位ベクトル $\vb{n}$ と実数 $\theta$ に対して、ユニタリ演算子

$$
\hat{U}_{\vb{n}}(\theta)=e^{-i\theta\,\hat{\vb{\sigma}}\cdot\vb{n}/2}=\cos\frac{\theta}{2}\,\hat{I}-i\sin\frac{\theta}{2}\,\hat{\vb{\sigma}}\cdot\vb{n}
\label{eq:A-rotation-op}
$$

を考える（第 2 の等号は式\eqref{eq:A-exp-involution}）。

::: {.theorem #thm:A-pauli-rotation title="ブロッホベクトルの回転"}
実数のベクトル $\vb{r}$ について

$$
\hat{U}_{\vb{n}}(\theta)\,(\vb{r}\cdot\hat{\vb{\sigma}})\,\hat{U}_{\vb{n}}(\theta)^\dagger=\vb{r}'\cdot\hat{\vb{\sigma}},
\qquad
\vb{r}'=\vb{r}\cos\theta+(\vb{n}\times\vb{r})\sin\theta+\vb{n}\,(\vb{n}\cdot\vb{r})(1-\cos\theta)
\label{eq:A-rotation}
$$

が成り立つ。$\vb{r}'$ は、$\vb{r}$ を $\vb{n}$ のまわりに角度 $\theta$ だけ（右ねじの向きに）回転させたベクトルである。
:::

::: {.proof}
$c=\cos(\theta/2)$, $s=\sin(\theta/2)$, $\hat{N}=\hat{\vb{\sigma}}\cdot\vb{n}$, $\hat{R}=\vb{r}\cdot\hat{\vb{\sigma}}$ と略記すると、左辺は $c^2\hat{R}+ics(\hat{R}\hat{N}-\hat{N}\hat{R})+s^2\hat{N}\hat{R}\hat{N}$ である。式\eqref{eq:A-pauli-ab}から、$\hat{R}\hat{N}-\hat{N}\hat{R}=2i(\vb{r}\times\vb{n})\cdot\hat{\vb{\sigma}}$、$\hat{N}\hat{R}\hat{N}=2(\vb{n}\cdot\vb{r})\hat{N}-\hat{R}$ となる。これを代入して $c^2-s^2=\cos\theta$, $2cs=\sin\theta$, $2s^2=1-\cos\theta$ を使えば、$\vb{r}'$ の式が出る。これは回転である。$\vb{r}$ が $\vb{n}$ に平行なら $\vb{r}'=\vb{r}$ である。垂直なら $\vb{r}'=\vb{r}\cos\theta+(\vb{n}\times\vb{r})\sin\theta$ であり、$\vb{n}\times\vb{r}$ は $\vb{r}$ を $\vb{n}$ のまわりに 90 度回したベクトルである。
:::

したがって、状態 $\hat{\rho}=\tfrac12(\hat{I}+\vb{r}\cdot\hat{\vb{\sigma}})$ に $\hat{U}_{\vb{n}}(\theta)$ を作用させた状態 $\hat{U}\hat{\rho}\hat{U}^\dagger$ のブロッホベクトルは $\vb{r}'$ である。量子ビットのユニタリな時間発展は、ブロッホ球の回転として見える。

- ハミルトニアン $\hat{H}=\tfrac{\hbar\omega}{2}\hat{\sigma}_z$ による時間発展 $e^{-i\omega t\hat{\sigma}_z/2}$ は、ブロッホベクトルを $z$ 軸のまわりに角速度 $\omega$ で回す（第\ref{sec:03-unitary}節）。
- $y$ 軸、$z$ 軸のまわりの回転を $\hat{U}_y(\theta)$, $\hat{U}_z(\theta)$ と書くと、$\hat{U}_z(\varphi)\hat{U}_y(\theta)\ket{0}=e^{-i\varphi/2}\ket{\uparrow_{\vb{n}}}$ である。
- $\theta=2\pi$ では、$\vb{r}'=\vb{r}$ だが $\hat{U}_{\vb{n}}(2\pi)=-\hat{I}$ である。この符号は全体の位相因子であり、状態は変わらない（例\ref{ex:A-rotation}）。

### 2 量子ビットとベル状態 {#sec:A-pauli-bell}

| 状態 | 定義 | $\hat{\sigma}_x\otimes\hat{\sigma}_x$ | $\hat{\sigma}_y\otimes\hat{\sigma}_y$ | $\hat{\sigma}_z\otimes\hat{\sigma}_z$ | $\ket{\Phi^+}$ からの作り方 |
|---|---|---|---|---|---|
| $\ket{\Phi^+}$ | $\tfrac{1}{\sqrt2}(\ket{00}+\ket{11})$ | $+1$ | $-1$ | $+1$ | — |
| $\ket{\Phi^-}$ | $\tfrac{1}{\sqrt2}(\ket{00}-\ket{11})$ | $-1$ | $+1$ | $+1$ | $(\hat{\sigma}_z\otimes\hat{I})\ket{\Phi^+}$ |
| $\ket{\Psi^+}$ | $\tfrac{1}{\sqrt2}(\ket{01}+\ket{10})$ | $+1$ | $+1$ | $-1$ | $(\hat{\sigma}_x\otimes\hat{I})\ket{\Phi^+}$ |
| $\ket{\Psi^-}$ | $\tfrac{1}{\sqrt2}(\ket{01}-\ket{10})$ | $-1$ | $-1$ | $-1$ | $i(\hat{\sigma}_y\otimes\hat{I})\ket{\Phi^+}$ |
: ベル状態（式\eqref{eq:06-bell-states}）。中央の三つの列は、演算子 $\hat{\sigma}_j\otimes\hat{\sigma}_j$ の固有値である。 {#tbl:A-bell}

表\ref{tbl:A-bell}の固有値は、式\eqref{eq:A-pauli-action}から確かめられる。ほかに次のことが成り立つ。

- 三つの演算子 $\hat{\sigma}_j\otimes\hat{\sigma}_j$ は互いに可換であり、ベル状態はその同時固有基底である。$(\hat{\sigma}_x\otimes\hat{\sigma}_x)(\hat{\sigma}_y\otimes\hat{\sigma}_y)=(i\hat{\sigma}_z)\otimes(i\hat{\sigma}_z)=-\hat{\sigma}_z\otimes\hat{\sigma}_z$ なので、どの行でも三つの固有値の積は $-1$ である（表\ref{tbl:08-bell-values}）。
- どのベル状態でも、縮約密度演算子は $\hat{\rho}_{\mathrm{A}}=\hat{\rho}_{\mathrm{B}}=\hat{I}/2$ である。
- 一重項状態 $\ket{\Psi^-}$ は、$j=x,y,z$ のすべてについて $(\hat{\sigma}_j\otimes\hat{I}+\hat{I}\otimes\hat{\sigma}_j)\ket{\Psi^-}=0$ を満たす。
- $\ket{\Psi^-}$ は、二つの量子ビットに同じ回転 $\hat{U}=\hat{U}_{\vb{n}}(\theta)$ を施しても変わらない。三つ目の性質は $\hat{\sigma}_j$ について線形なので、$\hat{\vb{\sigma}}\cdot\vb{n}$ についても成り立つ。したがって $(\hat{I}\otimes\hat{U})\ket{\Psi^-}=\bigl[\bigl(\cos\tfrac{\theta}{2}\,\hat{I}+i\sin\tfrac{\theta}{2}\,\hat{\vb{\sigma}}\cdot\vb{n}\bigr)\otimes\hat{I}\bigr]\ket{\Psi^-}=(\hat{U}^\dagger\otimes\hat{I})\ket{\Psi^-}$ であり、これに $\hat{U}\otimes\hat{I}$ を掛けると $(\hat{U}\otimes\hat{U})\ket{\Psi^-}=\ket{\Psi^-}$ となる（式\eqref{eq:06-singlet-rot}）。

一重項状態での相関の公式（式\eqref{eq:06-singlet-corr}）も、三つ目の性質から出る。単位ベクトル $\vb{a}$, $\vb{b}$ について、$(\hat{I}\otimes\hat{\vb{\sigma}}\cdot\vb{b})\ket{\Psi^-}=-(\hat{\vb{\sigma}}\cdot\vb{b}\otimes\hat{I})\ket{\Psi^-}$ であるから

$$
\bra{\Psi^-}(\hat{\vb{\sigma}}\cdot\vb{a})\otimes(\hat{\vb{\sigma}}\cdot\vb{b})\ket{\Psi^-}
=-\bra{\Psi^-}\bigl[(\hat{\vb{\sigma}}\cdot\vb{a})(\hat{\vb{\sigma}}\cdot\vb{b})\bigr]\otimes\hat{I}\,\ket{\Psi^-}
=-\Tr\Bigl[\frac{\hat{I}}{2}\,(\hat{\vb{\sigma}}\cdot\vb{a})(\hat{\vb{\sigma}}\cdot\vb{b})\Bigr]
=-\vb{a}\cdot\vb{b}
\label{eq:A-singlet-corr}
$$

である。2 番目の等号では式\eqref{eq:A-ptrace-expval}と $\hat{\rho}_{\mathrm{A}}=\hat{I}/2$ を、3 番目の等号では積の公式を使った。この式が、CHSH 不等式の破れの計算（式\eqref{eq:07-E-quantum}）の出発点である。

::: {.summary}
- 絶対値 1 の複素数 $e^{i\gamma}$ を位相因子という。和の絶対値の 2 乗には、位相の差で決まる干渉項が現れる。
- 内積 $\braket{u}{v}$ は右側について線形である。正規直交基底については完全性関係 $\sum_k\ketbra{e_k}{e_k}=\hat{I}$ が成り立つ。
- エルミート演算子には、固有ベクトルからなる正規直交基底がある（スペクトル分解）。縮退があっても、固有空間への射影演算子は一通りに決まる。可換なエルミート演算子には同時固有基底がある。演算子の関数は、固有値を関数の値に置き換えて定める。
- トレースは巡回性を持ち、基底によらない。部分トレースは、複合系の一部分の状態を与える。
- 量子力学の確率は、一緒に測れる物理量の組ごとには通常の確率である。しかし、異なる組の確率を、相手の設定によらない値と、測る組によらない確率分布とを持つ確率変数として一つにまとめることはできない（ベルの定理）。3 次元以上では、文脈によらない値の割り当てそのものが作れない（コッヘン–シュペッカーの定理）。
- 正準交換関係 $[\hat{x},\hat{p}]=i\hbar\hat{I}$ は有限次元では実現できない。本書は、無限次元を、和を積分に、クロネッカーのデルタをデルタ関数に置き換えた形で扱う。
- パウリ行列の積の公式 $(\vb{a}\cdot\hat{\vb{\sigma}})(\vb{b}\cdot\hat{\vb{\sigma}})=(\vb{a}\cdot\vb{b})\hat{I}+i(\vb{a}\times\vb{b})\cdot\hat{\vb{\sigma}}$ から、量子ビットの期待値、確率、回転、一重項状態の相関の公式が導ける。
:::
