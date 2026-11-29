# 記号表と用語集 {#ch:B}

::: {.roadmap}
**ここまでに学んだこと**　本文は、記号、番号を付けた主張（C1〜C5、要請1〜5、M1〜M3 など）、用語を、必要になった章でその都度導入した。

**浮上した問題**　そのため、後の章で記号や番号に出会ったとき、その意味と定義の場所をすぐには思い出せないことがある。また、同じ文字が、章によって別の意味で使われている場合がある。

**この章で行うこと**　記号、番号を付けた主張、用語、人名を一覧にし、それぞれに定義の場所を添える。記号は第\ref{sec:B-notation}節、C1 などの番号は第\ref{sec:B-labels}節（文字順の早見表は表\ref{tbl:B-labels-quick}）、言葉は第\ref{sec:B-glossary}節、人名は第\ref{sec:B-names}節で引く。

**結論の先取り**　この付録に新しい内容はない。どの項目も、本文の定義を 1〜2 行に縮めたものである。正確な定義とその理由は、各項目に添えた参照先で確かめてほしい。
:::

この付録は参照用であり、前から順に読む必要はない。調べたいものに応じて、表\ref{tbl:B-howto}の場所を引く。

| 調べたいもの | 引く場所 |
|---|---|
| 記号（$\hat\rho$, $\Tr$, $\ket{\Psi^-}$ など） | 第\ref{sec:B-notation}節の表。その記号を見た章に対応する表を引く（章と表の対応は同節の冒頭） |
| 章によって意味が違う記号（$\lambda$, $S$ など） | 表\ref{tbl:B-multi} |
| 番号や文字を付けた主張（C1, 要請3, M1, (L) など） | 第\ref{sec:B-labels}節。まず文字順の早見表（表\ref{tbl:B-labels-quick}）を引く |
| 同じ番号や文字で内容が違うもの（(i)〜(iv), (L)(I) など） | 第\ref{sec:B-labels-collision}節 |
| 言葉の意味、英語、別名 | 第\ref{sec:B-glossary}節（五十音順。冒頭に各行への案内がある） |
| 人名の綴り、主に登場する章 | 第\ref{sec:B-names}節 |
: この付録の引き方。 {#tbl:B-howto}

各項目の右端または末尾に、定義の場所を示す。「第…節」とあるときは、その節の中に定義がある。節が長く、定義が途中の小節やコラムにあるときは、その見出しや式の番号を添えた。参照先を二つ以上並べたときは、本文に現れる順に並べてある。後のものは、より一般的な形の定義や、詳しい説明の場所である。数学の用語については、付録\ref{ch:A}の対応する節も併せて示すことがある。

## 記号表 {#sec:B-notation}

記号を分野ごとの表にまとめる。分野の区分は、章の区分にほぼ対応している。記号をどの章で見たかが分かれば、次の対応で表を選べる。

- 状態と空間（表\ref{tbl:B-state}）：主に第\ref{ch:03}〜\ref{ch:05}章の記号。
- 演算子と物理量（表\ref{tbl:B-operator}）：主に第\ref{ch:03}・\ref{ch:04}章の記号。古典力学（第\ref{ch:01}章）の $(q,p)$, $H(q,p)$ もここに置く。
- 確率と情報（表\ref{tbl:B-probability}）：確率の記号（第\ref{ch:01}・\ref{ch:04}・\ref{ch:05}章）と、情報の記号（第\ref{ch:10}章）。
- 複合系と相関（表\ref{tbl:B-composite}）：第\ref{ch:06}〜\ref{ch:09}章の記号。
- 測定過程（表\ref{tbl:B-measurement}）：第\ref{ch:11}〜\ref{ch:13}章の記号。
- 特定の章だけで使う記号（表\ref{tbl:B-chapters}）：第\ref{ch:01}・\ref{ch:02}章の装置などの記号と、第\ref{ch:15}・\ref{ch:16}章の記号。

どの表でも、右の列（導入箇所）は、本文がその記号を、意味を述べて最初に使った箇所である。記号の呼び名を定めた箇所がそれと別にあるときは、括弧で添えた。書体と飾りの約束は表\ref{tbl:B-conventions}に、章によって意味が違う記号は表\ref{tbl:B-multi}にまとめる。

### 書き方の約束 {#sec:B-notation-conventions}

本書は、文字の書体と飾りで、ものの種類を区別している（表\ref{tbl:B-conventions}）。同じ文字 M でも、立体の M は装置の名前、$\ket{M_0}$ は装置の状態、$\hat M_m$ は演算子である。

| 書き方 | 表すもの | 導入箇所 |
|---|---|---|
| $\ket{\psi}$（ケット） | ベクトル。括弧の中は、ベクトルを区別するための名前 | 第\ref{sec:03-state-vector}節 |
| $\hat A$（ハット付き） | 演算子 | 第\ref{sec:03-unitary}節 |
| $\vb u$, $\vb n$（太字） | 成分を並べた数ベクトル、空間の方向 | 第\ref{sec:03-state-vector}節 |
| $\mathrm A$, $\mathrm B$, S, M, E（立体） | 系、装置、環境、実験者の名前 | 第\ref{sec:06-tensor}節、第\ref{sec:11-open-box}節 |
| $\vb a$, $\vb b$（太字）と $a$, $b$（細字） | 太字は測定の方向、細字は測定の結果（$\pm1$） | 第\ref{sec:06-local-measurement}節 |
| $\ket{M_{\mathrm r}}$ の添字 r | 測定前の準備完了状態（ready） | 第\ref{sec:11-von-neumann}節 |
: 書体と飾りの約束。 {#tbl:B-conventions}

### 状態と空間 {#sec:B-notation-state}

| 記号 | 読み方・意味 | 導入箇所 |
|---|---|---|
| $i$ | 虚数単位（$i^2=-1$） | 第\ref{sec:03-amplitude}節 |
| $z^*$ | 複素数 $z=x+iy$（$x$, $y$ は実数）の複素共役 $x-iy$ | 第\ref{sec:03-amplitude}節 |
| $\abs{z}$ | 複素数 $z=x+iy$ の絶対値 $\sqrt{x^2+y^2}$ | 第\ref{sec:03-amplitude}節 |
| $e^{i\gamma}$ | 位相因子。$\gamma$ は位相 | 第\ref{sec:03-amplitude}節（「位相因子」という呼び名は第\ref{sec:03-state-vector}節） |
| $\mathbb{C}^2$, $\mathbb{C}^d$ | 複素数を 2 個（$d$ 個）並べた数ベクトルの全体 | 第\ref{sec:03-state-vector}節、第\ref{sec:A-vector-space}節 |
| $\mathcal{H}$ | ヒルベルト空間。状態ベクトルの属する空間 | 第\ref{sec:03-state-vector}節 |
| $d$ | ヒルベルト空間の次元（基底をなすベクトルの個数） | 第\ref{sec:03-state-vector}節 |
| $\ket{\psi}$ | ケット。系の状態を表す状態ベクトル | 要請\ref{post:1} |
| $\bra{\psi}$ | ブラ。$\ket\psi$ の成分の複素共役を横に並べたもの | 第\ref{sec:03-state-vector}節 |
| $\braket{\phi}{\psi}$ | $\ket\phi$ と $\ket\psi$ の内積 | 式\eqref{eq:03-inner} |
| $\norm{\psi}$ | ノルム（ベクトルの長さ） | 第\ref{sec:03-state-vector}節 |
| $\ket0$, $\ket1$ | 量子ビットの標準基底。$\ket{\uparrow_z}$, $\ket{\downarrow_z}$ とも書く | 第\ref{sec:03-state-vector}節 |
| $\alpha$, $\beta$ | 量子ビットの状態 $\alpha\ket0+\beta\ket1$ の成分（確率振幅） | 第\ref{sec:03-state-vector}節 |
| $\ket{+}$, $\ket{-}$ | $(\ket0\pm\ket1)/\sqrt2$。$x$ 方向の上向きと下向き | 第\ref{sec:03-state-vector}節 |
| $\ket{{+i}}$, $\ket{{-i}}$ | $(\ket0\pm i\ket1)/\sqrt2$。$y$ 方向の上向きと下向き | 第\ref{sec:03-state-vector}節 |
| $\ket{\uparrow_{\vb n}}$, $\ket{\downarrow_{\vb n}}$ | 方向 $\vb n$ の上向きと下向きの状態 | 式\eqref{eq:03-bloch-state} |
| $\vb n$ | 空間の方向を表す単位ベクトル | 第\ref{sec:03-born}節 |
| $\theta$, $\varphi$ | ブロッホ球上の点の極角と方位角 | 第\ref{sec:03-bloch}節 |
| $\delta_{jk}$ | クロネッカーのデルタ。$j=k$ なら 1、そうでなければ 0 | 第\ref{sec:03-born}節（呼び名は定義\ref{def:A-onb}） |
| $\hat\rho$ | 密度演算子（密度行列） | 定義\ref{def:05-density} |
| $\vb r$ | ブロッホベクトル。$\abs{\vb r}\le1$ | 式\eqref{eq:05-bloch-rho} |
| $\psi(x)$ | 波動関数。位置についての確率振幅 | 第\ref{sec:04-position-momentum}節 |
| $\tilde\psi(p)$ | 運動量についての確率振幅 | 第\ref{sec:04-position-momentum}節 |
: 状態と空間の記号。 {#tbl:B-state}

### 演算子と物理量 {#sec:B-notation-operator}

| 記号 | 読み方・意味 | 導入箇所 |
|---|---|---|
| $\hat A$, $\hat B$ | 演算子。多くは物理量を表すエルミート演算子 | 第\ref{sec:03-unitary}節、第\ref{sec:04-observable}節 |
| $\hat I$ | 恒等演算子（どのベクトルも変えない演算子） | 第\ref{sec:03-unitary}節 |
| $\bra{u}\hat A\ket{v}$ | $\ket v$ に $\hat A$ を作用させてから、$\ket u$ との内積をとった数。正規直交基底のベクトルで挟んだ $\bra{e_j}\hat A\ket{e_k}$ を、$\hat A$ の行列要素という | 第\ref{sec:03-unitary}節 |
| $\hat A^\dagger$ | $\hat A$ のエルミート共役（ダガー）。共役転置ともいう | 第\ref{sec:03-unitary}節 |
| $\hat U$, $\hat U(t)$ | ユニタリ演算子、時間発展の演算子 | 第\ref{sec:03-unitary}節 |
| $\hat H$ | ハミルトニアン（エネルギーを表す演算子） | 第\ref{sec:03-unitary}節 |
| $\hbar$ | ディラック定数（エイチバーと読む）。プランク定数 $h$ を $2\pi$ で割った定数 | 第\ref{sec:02-sg}節 |
| $\ketbra{\phi}{\psi}$ | ケットとブラをこの順に並べて作る演算子 | 第\ref{sec:04-observable}節 |
| $a_j$, $\ket{a_j}$ | 物理量 $\hat A$ の固有値（測定値）と固有ベクトル | 第\ref{sec:04-observable}節 |
| $\hat P_j$ | 射影演算子。固有値 $a_j$ の固有空間への射影 | 第\ref{sec:04-observable}節 |
| $\hat\Pi$ | 射影演算子（特定の物理量に結び付けないとき） | 第\ref{sec:06-local-measurement}節 |
| $\hat\sigma_x$, $\hat\sigma_y$, $\hat\sigma_z$ | パウリ行列 | 式\eqref{eq:04-pauli} |
| $\hat{\vb\sigma}\cdot\vb n$ | $\vb n$ 方向のスピン成分（$\hbar/2$ を単位とする） | 第\ref{sec:04-pauli}節 |
| $\varepsilon_{jkl}$ | $(j,k,l)$ が $(x,y,z)$ を順に回した並びなら $+1$、逆順なら $-1$、それ以外は 0 と定めた記号 | 第\ref{sec:A-pauli-def}節 |
| $[\hat A,\hat B]$ | 交換子 $\hat A\hat B-\hat B\hat A$ | 式\eqref{eq:04-commutator} |
| $\hat x$, $\hat p$ | 位置と運動量の演算子 | 式\eqref{eq:04-xp} |
| $\Tr$ | トレース（対角成分の和） | 式\eqref{eq:05-trace} |
| $\det$ | 行列式 | 第\ref{sec:A-eigen}節 |
| $\hat U_{\vb n}(\theta)$ | $\vb n$ 軸のまわりの角度 $\theta$ の回転 | 第\ref{sec:A-pauli-rotation}節 |
| $\hat U_{\mathrm{CNOT}}$ | 制御 NOT | 第\ref{sec:10-no-cloning}節 |
| $(q,p)$ | 古典力学の状態（位置と運動量の組） | 第\ref{sec:01-state}節 |
| $H(q,p)$ | 古典力学のハミルトニアン | 第\ref{sec:01-state}節 |
| $\{A,B\}$ | ポアソン括弧 | 定義\ref{def:01-poisson} |
: 演算子と物理量の記号。 {#tbl:B-operator}

### 確率と情報 {#sec:B-notation-probability}

| 記号 | 読み方・意味 | 導入箇所 |
|---|---|---|
| $\Pr(a)$ | 結果 $a$ が得られる確率 | 第\ref{sec:01-probability}節 |
| $\Pr(a\mid b)$ | $b$ を条件とする $a$ の条件付き確率 | 第\ref{sec:01-probability}節 |
| $\expval{A}$ | 古典力学での物理量 $A$ の期待値 | 第\ref{sec:01-probability}節 |
| $\expval{\hat A}$, $\expval{\hat A}_\psi$ | 状態 $\ket\psi$ での物理量 $\hat A$ の期待値 | 式\eqref{eq:04-expval} |
| $\Delta A$ | 標準偏差。$(\Delta A)^2$ は分散 | 式\eqref{eq:04-variance} |
| $\mu(q,p)$ | 相空間上の確率密度（統計的状態） | 第\ref{sec:01-probability}節 |
| $\delta(x)$ | ディラックのデルタ関数。$x\neq0$ では 0 で、$\int f(x)\,\delta(x-x_0)\,\dd x=f(x_0)$ を満たす | 第\ref{sec:01-probability}節 |
| $\Omega$ | 標本空間（起こりうる場合の全体） | 定義\ref{def:A-probability} |
| $p_k$ | 状態 $\ket{\psi_k}$ が準備される確率（混合の重み） | 第\ref{sec:05-density}節 |
| $V$ | 干渉縞の明瞭度 | 第\ref{sec:05-density}節 |
| $P^{\max}_{\text{成功}}$ | 二つの状態を言い当てる確率の最大値 | 第\ref{sec:10-qubit-vs-bit}節 |
| $D$ | 経路の識別可能性。$D=2P^{\max}_{\text{成功}}-1$ | 式\eqref{eq:14-d} |
| $\log$ | 底 2 の対数 | 第\ref{sec:10-classical-info}節 |
| $H(X)$ | シャノンエントロピー | 第\ref{sec:10-classical-info}節 |
| $h(p)$ | 2 値エントロピー（確率 $p$ と $1-p$ で二つの値をとる確率変数のシャノンエントロピー） | 式\eqref{eq:10-binary-entropy} |
| $H(X\mid Y)$ | 条件付きエントロピー | 第\ref{sec:10-classical-info}節 |
| $I(X:Y)$ | 相互情報量 | 第\ref{sec:10-classical-info}節 |
| $S(\hat\rho)$ | フォン・ノイマンエントロピー | 第\ref{sec:10-entropy}節 |
| $S(\mathrm A\mid\mathrm B)$ | 量子条件付きエントロピー | 第\ref{sec:10-entropy}節 |
: 確率と情報の記号。 {#tbl:B-probability}

### 複合系と相関 {#sec:B-notation-composite}

| 記号 | 読み方・意味 | 導入箇所 |
|---|---|---|
| $\mathrm A$, $\mathrm B$ | 部分系の名前。アリスの系とボブの系 | 第\ref{sec:06-tensor}節 |
| $\otimes$ | テンソル積 | 第\ref{sec:06-tensor}節 |
| $\mathcal H_{\mathrm A}\otimes\mathcal H_{\mathrm B}$ | 複合系のヒルベルト空間 | 要請\ref{post:5} |
| $d_{\mathrm A}$, $d_{\mathrm B}$ | 部分系のヒルベルト空間の次元 | 第\ref{sec:06-tensor}節 |
| $\ket{00}$, $\ket{01}$ など | $\ket0\otimes\ket0$, $\ket0\otimes\ket1$ などの略記 | 第\ref{sec:06-tensor}節 |
| $\ket{\Phi^\pm}$, $\ket{\Psi^\pm}$ | ベル状態 | 式\eqref{eq:06-bell-states} |
| $\ket{\Psi^-}$ | 一重項状態 | 第\ref{sec:06-entanglement}節 |
| $\hat\rho_{\mathrm A}$ | 部分系 $\mathrm A$ の縮約密度演算子 | 第\ref{sec:06-reduced}節 |
| $\Tr_{\mathrm B}$ | 部分系 $\mathrm B$ についての部分トレース | 定義\ref{def:06-partial-trace} |
| $\sqrt{\lambda_i}$ | シュミット係数 | 式\eqref{eq:06-schmidt} |
| $E(\vb a,\vb b)$ | 相関。二人の結果の積の期待値 | 式\eqref{eq:06-corr-def} |
| $x$, $y$ | アリスとボブの測定の設定（0 か 1） | 第\ref{sec:07-lhv}節 |
| $a$, $b$ | アリスとボブの測定の結果（$\pm1$） | 第\ref{sec:07-lhv}節 |
| $\hat A_x$, $\hat B_y$ | 設定 $x$, $y$ に対応する物理量。測定方向は $\vb a_x$, $\vb b_y$ | 第\ref{sec:07-lhv}節 |
| $\lambda$, $\Lambda$ | 源で決まる対の性質をまとめた変数と、その値の全体 | 第\ref{sec:07-lhv}節 |
| $\mu(\lambda)$ | $\lambda$ の確率分布 | 第\ref{sec:07-lhv}節 |
| $S$ | CHSH 不等式に現れる相関の組合せ | 式\eqref{eq:07-S} |
| $v(\hat A)$ | 物理量 $\hat A$ に割り当てる値 | 第\ref{sec:08-question}節 |
| $\mu_\psi(\lambda)$ | 状態 $\ket\psi$ の準備に対する、存在的状態 $\lambda$ の確率密度 | 第\ref{sec:09-ontological}節 |
| $\xi(k\mid\lambda,M)$ | 応答関数。存在的状態が $\lambda$ のとき、測定 $M$ が結果 $k$ を出す確率 | 第\ref{sec:09-ontological}節 |
: 複合系と相関の記号。 {#tbl:B-composite}

### 測定過程 {#sec:B-notation-measurement}

| 記号 | 読み方・意味 | 導入箇所 |
|---|---|---|
| S, M | 測定される系と、測定装置 | 第\ref{sec:11-open-box}節 |
| $\ket{M_{\mathrm r}}$ | 装置の準備完了状態（測定の前に装置を置いておく状態） | 第\ref{sec:11-von-neumann}節 |
| $\ket{M_0}$, $\ket{M_1}$ | 装置の指針状態（結果 0, 1 を示している状態） | 第\ref{sec:11-von-neumann}節 |
| M′, O | 第二の装置と、観測者 | 第\ref{sec:11-chain}節 |
| $\hat M_m$ | 測定演算子（結果 $m$ に対応する） | 第\ref{sec:11-general}節 |
| $\hat E_m$ | POVM の要素。$\Pr(m)=\Tr(\hat\rho\hat E_m)$ | 定義\ref{def:11-povm} |
| $\epsilon(A)$, $\eta(B)$ | $\hat A$ の測定の誤差と、$\hat B$ が受ける擾乱 | 第\ref{sec:11-error-disturbance}節 |
| F, W | ウィグナーの友人と、ウィグナー | 第\ref{sec:12-cat-friend}節 |
| $\ket{F_{\mathrm r}}$, $\ket{F_0}$, $\ket{F_1}$ | 友人の記憶の状態（測定前、結果 0, 1 を見た後） | 第\ref{sec:12-cat-friend}節 |
| E | 環境 | 第\ref{sec:13-idea}節 |
| $\ket{E_{\mathrm r}}$, $\ket{E_0(t)}$, $\ket{E_1(t)}$ | 環境の状態（はじめの状態、系が $\ket0$, $\ket1$ のときの状態） | 第\ref{sec:13-model}節 |
| $r(t)$ | デコヒーレンス因子 $\braket{E_1(t)}{E_0(t)}$ | 式\eqref{eq:13-r} |
| $\Gamma$, $\tau_{\mathrm D}$ | ガウス型の減衰の率と、デコヒーレンス時間 $1/\Gamma$ | 式\eqref{eq:13-gauss} |
| $\Gamma_{\mathrm{sc}}$ | 単位時間あたりの散乱の回数（散乱率） | 第\ref{sec:13-timescales}節 |
| $\Lambda$ | 散乱定数（局在化率ともいう）。散乱による位置のデコヒーレンスの強さを表す定数。GRW 理論の局在化の率 $\lambda_{\mathrm{GRW}}$ とは別の量 | 式\eqref{eq:13-scattering} |
| $\lambda_{\mathrm{dB}}$ | 熱的ド・ブロイ波長（温度 $T$ の熱運動の運動量に対応する波長） | 第\ref{sec:13-timescales}節 |
| $T_2$ | 量子ビットのコヒーレンス時間 | 第\ref{sec:13-experiments}節 |
| $\hat Z_{\mathrm M}$, $\hat X_{\mathrm M}$ | 装置の指針を $\{\ket{M_0},\ket{M_1}\}$ で読む物理量と、$\{\ket{M_+},\ket{M_-}\}$ で読む物理量 | 第\ref{sec:13-pointer}節 |
| $Q_1$, $Q_2$, $Q_3$ | 三つの時刻での巨視的な量の値（$\pm1$） | 第\ref{sec:13-macrorealism}節 |
| $C_{ij}$, $K$ | 時刻 $i$, $j$ の間の相関と、レゲット–ガーグ不等式に現れる組合せ | 第\ref{sec:13-macrorealism}節 |
: 測定過程の記号。 {#tbl:B-measurement}

### 特定の章だけで使う記号 {#sec:B-notation-chapters}

| 記号 | 読み方・意味 | 導入箇所 |
|---|---|---|
| $\Gamma$ | 相空間（第\ref{ch:01}章） | 第\ref{sec:01-state}節 |
| $\omega$ | 角振動数（第\ref{ch:01}・\ref{ch:03}章） | 第\ref{sec:01-state}節 |
| $\vb\mu$, $\vb B$ | 磁気モーメントと磁場 | 第\ref{sec:02-sg}節 |
| SG$z$, SG$x$ | $z$ 方向、$x$ 方向のスピン成分を測るシュテルン–ゲルラッハ装置 | 第\ref{sec:02-sg}節 |
| BS1, BS2 | マッハ–ツェンダー干渉計の 1 枚目、2 枚目のビームスプリッター | 第\ref{sec:02-mz}節 |
| D0, D1 | 干渉計の出口の二つの検出器 | 第\ref{sec:02-mz}節 |
| 経路 A, 経路 B | 干渉計の下の経路と上の経路 | 第\ref{sec:02-mz}節 |
| $\varphi$ | 位相板が加える位相 | 第\ref{sec:02-mz}節 |
| $Q(t)$ | ボーム力学で、粒子が実際にいる位置 | 第\ref{sec:15-bohm}節 |
| $v(x,t)$ | 誘導方程式が定める速度の場 | 式\eqref{eq:15-guidance} |
| $j(x,t)$ | 確率の流れ | 第\ref{sec:15-guidance}節 |
| $R$, $S$ | 波動関数を $\psi=Re^{iS/\hbar}$ と書いたときの大きさと位相 | 第\ref{sec:15-bohm}節のコラム「量子ポテンシャル」 |
| $\lambda_{\mathrm{GRW}}$, $r_{\mathrm C}$ | GRW 理論の二つの定数（局在化の率と幅） | 第\ref{sec:15-collapse}節 |
| $L_c$, $p(c)$ | 局在化関数と、局在の中心 $c$ の確率密度 | 第\ref{sec:15-collapse}節 |
| $\lambda_{\mathrm{CSL}}$ | CSL 模型の、核子（陽子と中性子）1 個あたりの収縮率 | 第\ref{sec:15-collapse}節の小節「(a) 連続的な版と、重力に関係づける版」 |
| $q(E)$ | 出来事 $E$ についての信念の度合い | 第\ref{sec:16-qbism}節 |
| $\hat C_{jk}$, $D(\cdot,\cdot)$ | 歴史に対応する射影の積と、二つの歴史の重なり | 第\ref{sec:16-others}節 |
| $\bar{\mathrm L}$, $\bar{\mathrm F}$, $\bar{\mathrm W}$, R | フラウヒガー–レナーの思考実験の、もう一つの実験室、友人、ウィグナーと、量子的なコイン | 第\ref{sec:16-fr}節 |
| $c$, $d$ | 友人（チャーリーとデビー）の測定の結果 | 第\ref{sec:16-lf}節 |
| $\ket{C_{\mathrm r}}$, $\ket{C_\pm}$ | チャーリーの記憶の状態 | 第\ref{sec:16-lf}節 |
: 特定の章だけで使う記号。 {#tbl:B-chapters}

### 章によって意味が違う記号 {#sec:B-notation-multi}

文字の数には限りがあるので、同じ文字を章によって別の意味で使っている場合がある。表\ref{tbl:B-multi}に、取り違えやすいものを挙げる。どの意味かは、その章での定義と、書体（表\ref{tbl:B-conventions}）で判断する。

| 記号 | 意味と、それを使う場所 |
|---|---|
| $\lambda$ | 一般の固有値（第\ref{sec:04-observable}節、$\hat\rho$ の固有値 $\lambda_k$ は第\ref{sec:10-entropy}節）／ド・ブロイ波長（第\ref{sec:04-position-momentum}節、$\lambda_{\mathrm{dB}}$ は第\ref{sec:13-timescales}節）／シュミット係数の 2 乗 $\lambda_i$（第\ref{sec:06-reduced}節）／源で決まる変数、隠れた変数（第\ref{ch:07}・\ref{ch:08}章）／存在的状態（第\ref{ch:09}章）／局在化の率 $\lambda_{\mathrm{GRW}}$, $\lambda_{\mathrm{CSL}}$（第\ref{ch:15}章） |
| $\Lambda$ | $\lambda$ のとりうる値の全体（第\ref{ch:07}・\ref{ch:09}章）／散乱定数（第\ref{sec:13-timescales}節） |
| $\Gamma$ | 相空間（第\ref{ch:01}章）／デコヒーレンスの率（第\ref{sec:13-model}節）。散乱率 $\Gamma_{\mathrm{sc}}$ はどちらとも別の量 |
| $\mu$ | 相空間上の確率密度 $\mu(q,p)$（第\ref{ch:01}章）／磁気モーメント $\vb\mu$（第\ref{ch:02}章）／$\lambda$ の確率分布 $\mu(\lambda)$, $\mu_\psi(\lambda)$（第\ref{ch:07}・\ref{ch:09}章）／粒子の位置の分布 $\mu(x,t)$（第\ref{sec:15-guidance}節） |
| $H$ | ハミルトニアン $H(q,p)$, $\hat H$／シャノンエントロピー $H(X)$（第\ref{ch:10}章）。$\mathcal H$ はヒルベルト空間 |
| $S$ | CHSH 不等式の組合せ（第\ref{ch:07}章）／フォン・ノイマンエントロピー $S(\hat\rho)$（第\ref{ch:10}章）／測定される系 S（立体、第\ref{ch:11}章以降）／波動関数の位相（第\ref{sec:15-bohm}節のコラム「量子ポテンシャル」）／仮定 (S)（第\ref{sec:16-fr}節） |
| $E$ | 相関 $E(\vb a,\vb b)$（第\ref{ch:06}・\ref{ch:07}章）／POVM の要素 $\hat E_m$（第\ref{ch:11}章）／環境 E（立体、第\ref{ch:13}章以降）／出来事 $E$（第\ref{sec:16-qbism}節） |
| $M$ | 測定の種類 $M$（第\ref{ch:09}章）／装置 M（立体）、装置の状態 $\ket{M_j}$、測定演算子 $\hat M_m$（第\ref{ch:11}章）／主張 M1〜M3（第\ref{ch:12}章） |
| $D$ | 検出器 D0, D1（第\ref{ch:02}章）／識別可能性（第\ref{sec:14-bohr}節）／二つの波束の間隔（第\ref{sec:15-collapse}節）／歴史の重なり $D(\cdot,\cdot)$（第\ref{sec:16-others}節） |
| $V$ | ポテンシャル $V(x,y,z)$（第\ref{ch:01}章）／干渉縞の明瞭度（第\ref{ch:05}・\ref{ch:11}・\ref{ch:14}章）／条件 (V1)〜(V3)（第\ref{ch:08}章） |
| $Q$ | 問い (Q1)(Q2)（第\ref{sec:06-summary}節）／S+M 全体を測る装置 Q（第\ref{sec:11-chain}節）／巨視的な量の値 $Q_1,Q_2,Q_3$（第\ref{sec:13-macrorealism}節）／粒子の位置 $Q(t)$（第\ref{ch:15}章）／仮定 (Q)（第\ref{sec:16-fr}節） |
| $r$ | ブロッホベクトル $\vb r$（第\ref{ch:05}章）／デコヒーレンス因子 $r(t)$（第\ref{ch:13}章）／局在化の幅 $r_{\mathrm C}$（第\ref{ch:15}章）／添字の r は準備完了状態 |
| $w$ | 上の経路を通る確率（第\ref{sec:02-mz}節）／波束の幅（第\ref{sec:15-collapse}節）／一重項状態の重み（第\ref{sec:16-lf}節） |
| $\omega$ | 角振動数（第\ref{ch:01}・\ref{ch:03}章）／量子状態に加える変数（第\ref{sec:09-ontological}節）／二つの分布の重なりの大きさ（第\ref{sec:09-implications}節） |
| $\gamma$ | 複素数の位相（第\ref{sec:03-amplitude}節）／再合流後の二つの位置の状態の重なり（第\ref{sec:14-cut}節） |
| $\chi$ | 2 本のビームの間の相対位相（第\ref{sec:03-summary}節）／位置の状態 $\chi_\pm$（第\ref{sec:14-cut}節） |
| $\varphi$ | 位相板が加える位相（第\ref{ch:02}・\ref{ch:03}章）／ブロッホ球の方位角（第\ref{sec:03-bloch}節） |
| $\delta$ | クロネッカーのデルタ $\delta_{jk}$／デルタ関数 $\delta(x)$／区間の幅（第\ref{sec:04-position-momentum}節） |
| $\epsilon$ | 測定の誤差 $\epsilon(A)$（第\ref{sec:11-error-disturbance}節）／小さな量（第\ref{sec:13-timescales}節）／点の間隔（第\ref{sec:A-wavefunction}節）。$\varepsilon_{jkl}$（第\ref{sec:A-pauli-def}節）は別の記号 |
| $A$, $B$ | 物理量 $\hat A$, $\hat B$／部分系 $\mathrm A$, $\mathrm B$（立体）／干渉計の経路 A, B と説明 A, B（第\ref{ch:02}章）／手続き (A)(B)（第\ref{sec:11-chain}節）／仮定 (A)（第\ref{sec:16-lf}節） |
| $a$, $b$ | 固有値 $a_j$／測定の結果 $a$, $b$（細字）／測定の方向 $\vb a$, $\vb b$（太字） |
| $C$ | 特徴 C1〜C5（第\ref{ch:01}章）／相関 $C_{ij}$（第\ref{ch:13}章）／$\hat C_{jk}$、チャーリーの状態 $\ket{C_\pm}$、仮定 (C)（第\ref{ch:16}章） |
| $K$ | レゲット–ガーグ不等式の組合せ（第\ref{sec:13-macrorealism}節）／立場 K1〜K3（第\ref{sec:14-what}節） |
| $R$ | 意味 R1〜R3（第\ref{sec:07-implications}節）／波動関数の大きさ（第\ref{sec:15-bohm}節のコラム「量子ポテンシャル」）／量子的なコイン R（第\ref{sec:16-fr}節） |
: 章によって意味が違う記号。意味を「／」で区切って並べる。 {#tbl:B-multi}

## 通し記号の一覧 {#sec:B-labels}

本書は、後で繰り返し参照する主張や場合分けに、C1, 要請3, M1, (L) のような番号や文字を付けている。本節では、まず文字順の早見表（表\ref{tbl:B-labels-quick}）で、それぞれが何を指し、どの章で導入されたかを示す。続いて、導入した章の順に並べた部ごとの表で、内容を 1〜2 行で示す。文面は本文のものを縮めてあるので、正確な文面は各表の右の列の参照先で確かめてほしい。

部ごとの表は、序章と第I部（第\ref{sec:B-labels-part1}節）、第II部（第\ref{sec:B-labels-part2}節）、第III部（第\ref{sec:B-labels-part3}節）、第IV部（第\ref{sec:B-labels-part4}節）、第V部（第\ref{sec:B-labels-part5}節）の順に並ぶ。同じ番号や文字が別の内容に使われている場合は、第\ref{sec:B-labels-collision}節に並べて示す。

番号や文字には、全巻を通じて使うものと、一つの章や節の中だけで使うものがある。全巻を通じて使うのは、主張の地位 (a)〜(d)（表\ref{tbl:B-labels-part1}）、C1〜C5（表\ref{tbl:B-classical}）、要請1〜5（表\ref{tbl:B-postulates}）、(L) と (I)（表\ref{tbl:B-labels-part3}、表\ref{tbl:B-li}）、M1〜M3 と P1〜P3（表\ref{tbl:B-labels-part4}）、K1〜K3 と T1〜T3（表\ref{tbl:B-labels-part5}）、項目 (a)〜(h)（表\ref{tbl:B-ah}）である。

| 記号 | 何を指すか | 導入した章 | 内容を載せた表 |
|---|---|---|---|
| (A) | 観測された事象の絶対性（局所的友好性の定理の仮定） | 第\ref{ch:16}章 | 表\ref{tbl:B-labels-part5}、表\ref{tbl:B-li} |
| (A), (B) | 装置 Q を加えたときの二つの手続き（「手続き (A)」のように書く） | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| (A1), (A2) | レゲット–ガーグ不等式の二つの仮定 | 第\ref{ch:13}章 | 表\ref{tbl:B-labels-part4} |
| (C) | 整合性（フラウヒガー–レナーの議論の仮定） | 第\ref{ch:16}章 | 表\ref{tbl:B-labels-part5} |
| C1〜C5 | 古典的世界観の 5 つの特徴 | 第\ref{ch:01}章 | 表\ref{tbl:B-classical} |
| (I) | 測定の独立性（ベルの定理と、局所的友好性の定理の仮定） | 第\ref{ch:07}・\ref{ch:16}章 | 表\ref{tbl:B-labels-part3}、表\ref{tbl:B-li} |
| K1〜K3 | 「コペンハーゲン解釈」という語が指してきた三つの立場 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| (L) | 局所性（ベルの定理と、局所的友好性の定理の仮定。内容は二つの章で違う） | 第\ref{ch:07}・\ref{ch:16}章 | 表\ref{tbl:B-labels-part3}、表\ref{tbl:B-li} |
| M1〜M3 | 観測問題の三つ組 | 第\ref{ch:12}章 | 表\ref{tbl:B-labels-part4} |
| (O) | 存在論的モデルの枠組み（PBR 定理の仮定） | 第\ref{ch:09}章 | 表\ref{tbl:B-labels-part3} |
| P1〜P3 | 観測問題の三つの部分問題 | 第\ref{ch:12}章 | 表\ref{tbl:B-labels-part4} |
| (PI) | 準備の独立性（PBR 定理の仮定） | 第\ref{ch:09}章 | 表\ref{tbl:B-labels-part3} |
| (Q) | 量子力学の普遍的な適用（フラウヒガー–レナーの議論の仮定） | 第\ref{ch:16}章 | 表\ref{tbl:B-labels-part5} |
| (Q1), (Q2) | 第II部の終わりに残った二つの問い | 第\ref{ch:06}章 | 表\ref{tbl:B-labels-part2} |
| R1〜R3 | 「実在論」という語の三つの意味 | 第\ref{ch:07}章 | 表\ref{tbl:B-labels-part3} |
| (S) | 単一の結果（フラウヒガー–レナーの議論の仮定） | 第\ref{ch:16}章 | 表\ref{tbl:B-labels-part5} |
| T1〜T3 | すべての解釈に説明させる三つの試金石 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| (V1)〜(V3) | 値の割り当てに課す三つの条件 | 第\ref{ch:08}章 | 表\ref{tbl:B-labels-part3} |
| 意味 1, 意味 2 | 「状態ベクトルは知識を表す」の二つの意味 | 第\ref{ch:09}章 | 表\ref{tbl:B-labels-part3} |
| 応答 1〜6 | 観測問題を解決したことにならない六つの応答 | 第\ref{ch:12}章 | 表\ref{tbl:B-labels-part4} |
| 仮定 A, B, C | ボルンの規則の形を導く定理の三つの仮定 | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| 過程 1, 過程 2 | フォン・ノイマンの呼び名。要請3 と要請4 による変化 | 第\ref{ch:12}章 | 表\ref{tbl:B-labels-part4} |
| 規則 1〜4, 規則 3' | 確率振幅の規則（GRW 理論の規則 1〜3 は表\ref{tbl:B-collision}） | 第\ref{ch:03}章 | 表\ref{tbl:B-labels-part2} |
| 共通の核 (i)〜(v) | 本書が「コペンハーゲン解釈」と呼ぶものの内容 | 第\ref{ch:14}章 | 表\ref{tbl:B-core} |
| 共通の事実 (i)〜(iii) | 第\ref{ch:02}章の実験に共通する三つの事実 | 第\ref{ch:02}章 | 表\ref{tbl:B-labels-part2} |
| 項目 (a)〜(h) | すべての解釈に共通して尋ねる 8 つの項目 | 第\ref{ch:14}章 | 表\ref{tbl:B-ah} |
| 誤解 1〜4 | ハイゼンベルク切断についての四つの誤解 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| 事実 1〜3 | シュテルン–ゲルラッハの実験の三つの事実（要点の節） | 序章 | 表\ref{tbl:B-labels-part1} |
| 事実 1〜5 | マッハ–ツェンダー干渉計についての五つの実験事実 | 第\ref{ch:03}章 | 表\ref{tbl:B-labels-part2} |
| 事実 1, 事実 2 | マーミンの装置の二つの事実 | 第\ref{ch:07}章 | 表\ref{tbl:B-labels-part3} |
| 実験 1〜4 | シュテルン–ゲルラッハ装置を続けて通す四つの実験 | 第\ref{ch:02}章 | 表\ref{tbl:B-labels-part2} |
| 主張 1〜5 | 情報理論的なコペンハーゲン解釈の五つの主張 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| 主張の地位 (a)〜(d) | 実験事実、形式、合意されている理解、論争のある解釈の区別 | 序章 | 表\ref{tbl:B-labels-part1} |
| 準備 I, 準備 II | 重ね合わせと混合を比べる二つの準備 | 第\ref{ch:03}章 | 表\ref{tbl:B-labels-part2} |
| 状況 1, 状況 2 | 同じ密度演算子 $\hat I/2$ を与える二つの状況 | 第\ref{ch:06}章 | 表\ref{tbl:B-labels-part2} |
| 推論 1〜3 | フラウヒガー–レナーの思考実験での三つの推論 | 第\ref{ch:16}章 | 表\ref{tbl:B-labels-part5} |
| 切断 (1)(2)(3) | SG 装置の測定の連鎖での三つの切断の位置 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| 説明 A, 説明 B | 実験 1〜4 に対する二つの古典的な説明 | 第\ref{ch:02}章 | 表\ref{tbl:B-labels-part2} |
| 装置 (a)(b)(c) | 状態を準備する三つの装置 | 第\ref{ch:05}章 | 表\ref{tbl:B-labels-part2} |
| 測定の要素 (1)(2)(3) | 測定に含まれる三つの要素 | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| 第1層〜第3層 | 「量子力学に特有の構造」の三層の整理 | 第\ref{ch:10}章 | 表\ref{tbl:B-labels-part3} |
| 立場 1, 立場 2 | ベルの不等式の破れが何を否定したかについての二つの立場 | 第\ref{ch:07}章 | 表\ref{tbl:B-labels-part3} |
| 段階 1〜6 | EPR の議論の六つの段階 | 第\ref{ch:07}章 | 表\ref{tbl:B-labels-part3} |
| 段階 1, 段階 2 | デコヒーレンスが P1 を解決しない理由を述べる二つの段階 | 第\ref{ch:13}章 | 表\ref{tbl:B-labels-part4} |
| 違い 1, 違い 2 | 状態が表す情報と、古典的な情報との二つの違い | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| 適用箇所 (a)(b)(c) | 要請2・3 を適用する三つの場所 | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| 出口 (i)〜(iv) | ベルの定理への応答の分類 | 第\ref{ch:07}章 | 表\ref{tbl:B-labels-part3} |
| 出口 1〜4 | PBR 定理の結論を避ける四つの道 | 第\ref{ch:09}章 | 表\ref{tbl:B-labels-part3} |
| 手続き (A), (B) | 装置 Q を加えたときの二つの手続き | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| 問い 1〜3 | 測定装置を量子系として扱うときの三つの問い | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| 到達目標 1〜7 | 本書を読み終えたときに説明できるようになるべき 7 つの問い | 序章 | 表\ref{tbl:B-goals} |
| 批判 A〜D | 情報理論的なコペンハーゲン解釈への四つの批判 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| 不確定性 (a)(b)(c) | 「不確定性」の三つの意味 | 第\ref{ch:11}章 | 表\ref{tbl:B-labels-part4} |
| 三つ組の出口 | M1〜M3 のどれを捨てるか（問い直すか）の四つの道 | 第\ref{ch:12}章 | 表\ref{tbl:B-labels-part4} |
| 三つの層 | 形式、操作的な予言、解釈 | 序章 | 表\ref{tbl:B-labels-part1} |
| 役割 1, 役割 2 | 射影仮説が果たしている二つの役割 | 第\ref{ch:13}章 | 表\ref{tbl:B-labels-part4} |
| 要請1〜5 | 量子力学の 5 つの要請 | 第\ref{ch:03}・\ref{ch:04}・\ref{ch:06}章 | 表\ref{tbl:B-postulates} |
| 読み方 I, 読み方 II | 要請3（状態の収縮）の二つの読み方 | 第\ref{ch:14}章 | 表\ref{tbl:B-labels-part5} |
| 理由 1〜3 | 状態ベクトルを知識の表現と見る考え方の三つの魅力 | 第\ref{ch:09}章 | 表\ref{tbl:B-labels-part3} |
: 通し記号の早見表。前半は英字の順（括弧は無視する）、後半は語の五十音順に並べる。 {#tbl:B-labels-quick}

### 序章と第I部 {#sec:B-labels-part1}

| 記号 | 内容 | 定義箇所 |
|---|---|---|
| 三つの層 | 理論を、形式（状態、物理量、時間発展、測定を数学的に表し、計算する規則）、操作的な予言（この手順で準備し、この装置で測ると、この結果がこの確率で出る、という主張）、解釈（予言は同じまま、形式が世界について何を述べているかについての主張）に分けたもの | 第\ref{sec:00-three-layers}節 |
| 到達目標 1〜7 | 本書を読み終えたときに説明できるようになるべき 7 つの問い（表\ref{tbl:B-goals}） | 第\ref{sec:00-goals}節 |
| 主張の地位 (a)〜(d) | (a) 実験事実、(b) 量子力学の形式（規則から数学的に証明できること）、(c) 研究者のあいだで広く合意されている理解、(d) 論争のある解釈 | 第\ref{sec:00-howto}節 |
| 事実 1〜3 | 要点を述べるために使う、シュテルン–ゲルラッハの実験の三つの事実。1：縦向きの装置で＋が出た原子を、もう一度縦向きの装置に通すと、必ず＋が出る。2：横向きの装置に通すと、＋と−が半分ずつ出る。3：横向きの装置を通ったあとで縦向きの装置に通すと、＋と−が半分ずつ出る | 第\ref{sec:00-essence}節 |
| C1〜C5 | 古典力学が暗黙に前提している世界観の 5 つの特徴（表\ref{tbl:B-classical}） | 表\ref{tbl:01-classical} |
: 序章と第I部の通し記号。 {#tbl:B-labels-part1}

| 番号 | 問い |
|---|---|
| 1 | 観測問題とは何か |
| 2 | 量子情報は、古典的な情報と何が違うのか |
| 3 | 量子力学に特有の構造は何か |
| 4 | 測定（観測とも呼ばれる）とは何か |
| 5 | 物理量とは何か |
| 6 | コペンハーゲン解釈とは何か |
| 7 | ハイゼンベルク切断とは何か |
: 到達目標 1〜7（第\ref{sec:00-goals}節）。答えは第\ref{sec:17-explain}節にまとめてある。 {#tbl:B-goals}

| 記号 | 名前 | 内容 |
|---|---|---|
| C1 | 値の確定性 | 系の状態（相空間の点）は、あらゆる物理量の値を同時に定めている |
| C2 | 測定の非侵襲性 | 測定は、すでに定まっている値を読み取る操作である。系への擾乱は原理的にいくらでも小さくできる |
| C3 | 確率＝無知 | 確率が現れるのは、状態を完全には知らないときだけである。確率分布は、純粋状態（相空間の点）への一意的な混合として理解できる |
| C4 | 分離可能性 | 複合系の純粋状態は、各部分系の純粋状態の組である。全体を完全に知っていれば、各部分も完全に知っている |
| C5 | 局所性 | ある場所での操作の影響は、光速以下でしか伝わらない |
: 古典的世界観の特徴 C1〜C5（表\ref{tbl:01-classical}）。その後の章で分かったことは、表\ref{tbl:06-c1c5}と表\ref{tbl:10-c1c5}にまとめてある。 {#tbl:B-classical}

### 第II部 {#sec:B-labels-part2}

| 記号 | 内容 | 定義箇所 |
|---|---|---|
| 実験 1〜4 | シュテルン–ゲルラッハ装置を続けて通す四つの実験。実験 1：SG$z$ の $+$ を再び SG$z$ に入れると 100% が $+$（再現性）。実験 2：SG$z$ の $+$ を SG$x$ に入れると 50% ずつ。実験 3：SG$z$ の $+$、SG$x$ の $+$ と選んだ後の SG$z$ では 50% ずつ。実験 4：SG$x$ で分かれた 2 本を合流させてから SG$z$ に入れると 100% が $+$ | 第\ref{sec:02-sg-sequence}節 |
| 説明 A, 説明 B | 実験 1〜4 に対する二つの古典的な説明。説明 A：原子は $s_z$ と $s_x$ の値を両方持ち、装置は選り分けるだけで値を変えない。説明 B：値を両方持つが、SG$x$ は $s_z$ を、SG$z$ は $s_x$ を乱す。どちらも実験と合わない | 第\ref{sec:02-sg-sequence}節 |
| 共通の事実 (i)〜(iii) | 第\ref{ch:02}章の実験に共通する三つの事実。(i) 同じ準備を繰り返しても個々の結果はばらつき、再現するのは割合（確率）だけである。(ii) 確率は、経路ごとの確率の和にならない（干渉）。(iii) 「どちらを通ったか」を区別できる状況では、干渉が消える | 第\ref{sec:02-lessons}節 |
| 事実 1〜5 | マッハ–ツェンダー干渉計についての五つの実験事実。1：BS 1 枚なら 50% ずつ。2：干渉計で経路の長さを揃えると 100% が D0。3：片方の経路を塞ぐと D0 と D1 に 25% ずつ。4：位相板を入れると D0 の確率は $\cos^2(\varphi/2)$。5：経路を記録すると 50% ずつ | 第\ref{sec:03-amplitude}節 |
| 規則 1〜4, 規則 3' | 確率振幅の規則。1：道筋の一つ一つに複素数（確率振幅）を割り当てる。2：道筋の振幅は、各素子の複素数の積。3：道筋を区別する手段がないときは振幅を足す。4：確率は振幅の絶対値の 2 乗。3'：区別する手段があるときは、確率を足す | 第\ref{sec:03-amplitude}節 |
| 準備 I, 準備 II | 重ね合わせと混合を比べる二つの準備。準備 I：毎回 $\ket+$ を準備する。準備 II：毎回コインを投げ、表なら $\ket0$、裏なら $\ket1$ を準備する | 第\ref{sec:03-superposition}節 |
| 装置 (a)(b)(c) | 準備 I, II を装置として言い直したものが (a), (b)。(b) ではコインの結果を記録しない。(c) は確率 1/3 で $\ket0$、確率 2/3 で $\ket+$ を準備する | 第\ref{sec:05-motivation}節、第\ref{sec:05-density}節 |
| 要請1〜5 | 量子力学の 5 つの要請（表\ref{tbl:B-postulates}） | 表\ref{tbl:06-postulates} |
| 状況 1, 状況 2 | 同じ密度演算子 $\hat I/2$ を与える二つの状況。状況 1：コインを投げて $\ket0$ か $\ket1$ を準備した（装置 (b)）。状況 2：全体が純粋状態 $\ket{\Phi^+}$ にあるときのアリスの側 | 第\ref{sec:06-improper}節 |
| (Q1), (Q2) | 第II部の終わりに残った二つの問い。(Q1) それでも、背後に古典的な変数があるのではないか（第III部へ）。(Q2) 測定装置という箱の中では何が起きているのか（第IV部へ） | 第\ref{sec:06-summary}節 |
: 第II部の通し記号。 {#tbl:B-labels-part2}

| 要請 | 名前 | 内容（純粋状態の場合） | 導入した節 |
|---|---|---|---|
| 要請1 | 状態 | 系の状態は、ヒルベルト空間の長さ 1 のベクトル $\ket\psi$ で表される（全体の位相は区別しない） | 第\ref{sec:03-state-vector}節 |
| 要請2 | ボルンの規則 | 物理量 $\hat A=\sum_ja_j\hat P_j$ の測定で結果 $a_j$ を得る確率は $\bra\psi\hat P_j\ket\psi$ | 第\ref{sec:03-born}節、第\ref{sec:04-general-postulates}節 |
| 要請3 | 射影仮説 | 結果 $a_j$ を得た直後の状態は $\hat P_j\ket\psi/\sqrt{\Pr(a_j)}$ | 第\ref{sec:03-projection}節、第\ref{sec:04-general-postulates}節 |
| 要請4 | ユニタリ発展 | 測定の間の時間発展は $\ket\psi\to\hat U\ket\psi$、$\hat U=e^{-i\hat Ht/\hbar}$ | 第\ref{sec:03-unitary}節 |
| 要請5 | 複合系 | 複合系の状態空間は $\mathcal H_{\mathrm A}\otimes\mathcal H_{\mathrm B}$。無関係に準備した系の状態は $\ket\psi\otimes\ket\phi$ | 第\ref{sec:06-tensor}節 |
: 量子力学の要請1〜5。密度演算子による形は表\ref{tbl:06-postulates}にある。 {#tbl:B-postulates}

### 第III部 {#sec:B-labels-part3}

| 記号 | 内容 | 定義箇所 |
|---|---|---|
| 段階 1〜6 | EPR の議論の六つの段階。1：完全な反相関。2：局所性（仮定）。3：ボブの結果は前もって決まっていた。4：すべての方向の値が決まっていた。5：量子力学の状態はその値を含まない。6：結論として、量子力学の記述は不完全である | 第\ref{sec:07-epr}節 |
| (L) | 局所性。$\lambda$ を与えると、結果の同時確率は各自の確率の積に分かれ、アリスの結果の確率はアリス自身の設定 $x$ だけに、ボブの結果の確率はボブ自身の設定 $y$ だけによる | 式\eqref{eq:07-L} |
| (I) | 測定の独立性。$\lambda$ の分布は設定によらない | 式\eqref{eq:07-I} |
| 事実 1, 事実 2 | マーミンの装置の二つの事実。事実 1：左右の設定が同じなら、左右のランプは必ず同じ色に光る。事実 2：設定を無関係にランダムに選ぶと、同じ色に光るのはちょうど半分である | 第\ref{sec:07-game}節 |
| R1〜R3 | 「実在論」という語の三つの意味。(R1) 測定結果は測定の前から決まっていた。(R2) 結果の確率を決めている系の実在の状態 $\lambda$ があり、行わなかった測定も含めて、すべての設定の結果（の確率）が定まっている。(R3) 各測定は、誰にとっても同じ一つの確定した結果を持つ | 第\ref{sec:07-implications}節 |
| 立場 1, 立場 2 | ベルの不等式の破れが何を否定したかについての二つの立場。立場 1：否定されたのは局所性である。立場 2：否定されたのは、$\lambda$ による記述と局所性の組合せである | 第\ref{sec:07-implications}節 |
| 出口 (i)〜(iv) | ベルの定理への応答の分類。捨てるものは、(i) (L) 局所性、(ii) $\lambda$ による記述そのもの、(iii) 結果が一つに定まること、(iv) (I) 測定の独立性 | 表\ref{tbl:07-exits} |
| (V1)〜(V3) | 値の割り当てに課す三つの条件。(V1) 値 $v(\hat A)$ は $\hat A$ の固有値の一つである。(V2) 互いに可換な物理量の間に成り立つ関数関係は、値の間でも成り立つ。(V3) 非文脈性：$v(\hat A)$ は、$\hat A$ をどの文脈で測るか（どの両立する物理量と一緒に測るか）によらない | 第\ref{sec:08-question}節 |
| 理由 1〜3 | 状態ベクトルを知識の表現と見る考え方の魅力。1：状態の収縮が、知識の更新として理解できる。2：直交しない状態は、1 回の測定で確実には区別できない。3：混合の分解の非一意性と、遠方の状態の「変化」も、知識の問題として理解できる | 第\ref{sec:09-two-views}節 |
| (O) | 存在論的モデルの枠組み。系は存在的状態 $\lambda$ を持ち、測定結果の確率は、測定の時点での $\lambda$ と測定の種類だけで決まる | 第\ref{sec:09-pbr}節 |
| (PI) | 準備の独立性。2 つの系を互いに無関係な装置で準備したとき、(i) 全体の存在的状態は各系の存在的状態の組で表され、(ii) その組は独立に分布する | 第\ref{sec:09-pbr}節 |
| 意味 1, 意味 2 | 「状態ベクトルは知識を表す」の二つの意味。意味 1：実在の状態 $\lambda$ についての知識（PBR 定理が排除する）。意味 2：測定結果についての知識（$\lambda$ を立てないので、PBR 定理は適用されない） | 第\ref{sec:09-implications}節 |
| 出口 1〜4 | PBR 定理の結論を避ける道。1：(O) を捨てる。2：(PI) を捨てる。3：測定の独立性を捨てる。4：ψ存在的なモデルを受け入れる | 第\ref{sec:09-implications}節 |
| 性質 (i)〜(iv) | 古典的な情報の四つの性質。(i) 完全に読み取れる。(ii) 読み取っても変わらない。(iii) 複製できる。(iv) 全体の不確かさは部分の不確かさ以上である | 表\ref{tbl:10-classical-properties} |
| 第1層〜第3層 | 「量子力学に特有の構造」の三層の整理。第1層：非古典的な理論に広く共通する性質。第2層：局所的で非文脈的な古典的変数による説明を許さない性質。第3層：量子力学を他の非古典的な理論から区別する性質 | 第\ref{sec:10-what-is-quantum}節 |
: 第III部の通し記号。 {#tbl:B-labels-part3}

### 第IV部 {#sec:B-labels-part4}

| 記号 | 内容 | 定義箇所 |
|---|---|---|
| 問い 1〜3 | 測定装置を量子系として扱うときの三つの問い。1：相互作用の後の S+M は「装置が一つの結果を示している状態」になるか。2：要請2・3 を S に適用した計算と、S+M を発展させた後で装置に適用した計算は、同じ予言を与えるか。3：要請2・3 は要請4 から導けるか | 第\ref{sec:11-open-box}節 |
| 適用箇所 (a)(b)(c) | 要請2・3 を適用する三つの場所。(a) S に直接適用する。(b) S+M を要請4 で発展させた後、M に適用する。(c) 第二の装置 M′ が M の指針を読むとして、M′ に適用する | 第\ref{sec:11-chain}節 |
| 手続き (A), (B) | S+M 全体についての測定を行う装置 Q を加えたときの二つの手続き。(A) M の記録を、Q が測り終えるまで確定したものとして扱わない。(B) 前測定の直後に、M の記録を確定したものとして扱う。二つの予言は異なる | 第\ref{sec:11-chain}節 |
| 仮定 A, B, C | ボルンの規則の形を導く定理（定理\ref{thm:11-busch}）の三つの仮定。A：測定の結果は効果で表される。B：結果の確率は、その結果を表す効果だけで決まり、どの測定の一部として現れたかによらない。C：どの測定でも、すべての結果の確率の和は 1 である | 第\ref{sec:11-born-derivation}節 |
| 測定の要素 (1)(2)(3) | 測定に含まれる三つの要素。(1) 相関を作る相互作用（前測定）。(2) 増幅と記録。(3) 一つの結果が得られること | 第\ref{sec:11-what-is-measurement}節 |
| 不確定性 (a)(b)(c) | 「不確定性」の三つの意味。(a) 準備の不確定性。(b) 測定の誤差と擾乱。(c) 同時測定の不確定性 | 第\ref{sec:11-error-disturbance}節 |
| 過程 1, 過程 2 | フォン・ノイマンの呼び名。過程 1 は測定による変化（要請3）、過程 2 はシュレーディンガー方程式による変化（要請4）を指す。本書では、要請3、要請4 と呼ぶ | 第\ref{sec:12-two-laws}節 |
| M1〜M3 | 観測問題の三つ組。M1：状態ベクトルによる記述は完全である。M2：状態ベクトルは常に要請4（線形なユニタリ発展）に従う。測定装置や観測者を含む系についても例外はない。M3：測定は、ただ一つの確定した結果をもたらす。三つは同時には成り立たない（定理\ref{thm:12-trilemma}） | 第\ref{sec:12-statement}節 |
| 応答 1〜6 | 観測問題を解決したことにならない六つの応答。1：最終状態は無知を表しているだけだ。2：装置は巨視的で複雑だ。3：測定が系を乱しただけだ。4：人間が見たときに結果が決まる。5：環境との相互作用で重ね合わせは壊れる。6：実用上困らない | 第\ref{sec:12-non-solutions}節 |
| P1〜P3 | 観測問題の三つの部分問題。P1 結果の確定の問題：なぜ、各回の測定でただ一つの確定した結果が得られるのか。P2 選好基底の問題：なぜ装置は特定の基底で結果を示すのか。P3 干渉が見えない問題：なぜ巨視的な重ね合わせの干渉は観測されないのか | 第\ref{sec:12-three-problems}節 |
| 三つ組の出口 | M1 を捨てる（変数を加える）、M1 の前提を問い直す、M2 を捨てる、M3 を捨てる、の四つの道 | 表\ref{tbl:12-exits} |
| 段階 1, 段階 2 | デコヒーレンスが P1 を解決しない理由を述べる二つの段階。段階 1：全体の状態は依然として重ね合わせである。段階 2：部分系の状態は、真の混合と同じ形をしている（が、見かけの混合である） | 第\ref{sec:13-solves}節 |
| 役割 1, 役割 2 | 射影仮説が果たしている二つの役割（清水明による区別）。役割 1：異なる測定値に対応する状態の間の干渉をなくすこと。役割 2：干渉のなくなった状態のうち、どれか一つを抜き出すこと | 第\ref{sec:13-solves}節 |
| (A1), (A2) | レゲット–ガーグ不等式の二つの仮定。(A1) 巨視的実在論：巨視的に区別できる二つの状態をとりうる系は、どの時刻にも、そのどちらか一方の状態にある。(A2) 非侵襲的な測定可能性：どちらの状態にあるかを、その後の運動を乱さずに知ることができる | 第\ref{sec:13-macrorealism}節 |
: 第IV部の通し記号。 {#tbl:B-labels-part4}

### 第V部 {#sec:B-labels-part5}

| 記号 | 内容 | 定義箇所 |
|---|---|---|
| K1〜K3 | 「コペンハーゲン解釈」という語が指してきた三つの立場。K1：ボーアの相補性。K2：ハイゼンベルクの立場。K3：教科書的な定式化（ディラック–フォン・ノイマン流） | 第\ref{sec:14-what}節 |
| 共通の核 (i)〜(v) | 本書が「コペンハーゲン解釈」と呼ぶものの内容（表\ref{tbl:B-core}） | 定義\ref{def:14-copenhagen} |
| 切断 (1)(2)(3) | SG 装置の測定の連鎖での三つの切断の位置。(1) スピンの直後。(2) 原子の位置の後。(3) 検出器の後。予言はどれも同じである | 例\ref{ex:14-sg-cuts} |
| 誤解 1〜4 | ハイゼンベルク切断についての四つの誤解。1：切断はミクロとマクロの境界である。2：切断は物理過程の不連続を意味する。3：切断は意識と物質の境界である。4：ボーア、ハイゼンベルク、フォン・ノイマンの「切断」は同一の概念である | 第\ref{sec:14-cut}節 |
| 主張 1〜5 | 情報理論的なコペンハーゲン解釈の五つの主張。1：状態は、観測者が持つ情報である。2：状態の収縮は、情報の更新である。3：量子力学は、どの系にも適用できる。4：記述する側と記述される側を分けなければならない。5：確率は、測定結果の確率である | 第\ref{sec:14-info}節 |
| 違い 1, 違い 2 | 状態が表す情報と、古典的な情報との二つの違い。1：知りうることをすべて知っても、確率が残る。2：その情報は、「系がすでに持っている値」についての情報としては読めない | 第\ref{sec:14-info}節 |
| 批判 A〜D | 情報理論的なコペンハーゲン解釈への四つの批判。A：何についての情報か。B：観測者が定義されていない。C：観測者によらない記述がない。D：結果まで観測者ごとになるなら、客観性はどうなるのか | 第\ref{sec:14-info}節 |
| 読み方 I, 読み方 II | 要請3（状態の収縮）の二つの読み方。読み方 I：物理過程と読む。読み方 II：記述の更新と読む | 第\ref{sec:14-collapse}節 |
| 項目 (a)〜(h) | すべての解釈に共通して尋ねる 8 つの項目（表\ref{tbl:B-ah}） | 表\ref{tbl:14-tools} |
| T1〜T3 | すべての解釈に説明させる三つの試金石。T1：第\ref{ch:11}章の測定模型で、前測定の後に何が起きたと述べるか。T2：一重項状態の対で、アリスの測定の後、ボブの側について何を述べるか。T3：ウィグナーの友人で、友人とウィグナーの記述の食い違いをどう処理するか | 表\ref{tbl:14-tools} |
| (Q), (C), (S) | フラウヒガー–レナーの議論の三つの仮定。(Q) 量子力学の普遍的な適用：どの行為者も、他の行為者を含む任意の系に量子力学を適用してよい。(C) 整合性：他の行為者が同じ理論を使って確実だと結論したことを、自分も確実だと結論してよい。(S) 単一の結果：各測定には一つの結果しかない | 第\ref{sec:16-fr}節 |
| 推論 1〜3 | フラウヒガー–レナーの思考実験で、$\bar{\mathrm F}$, F, $\bar{\mathrm W}$ がそれぞれ行う推論。三つをつなぐと矛盾が生じる | 表\ref{tbl:16-fr-chain} |
| (A), (L), (I) | 局所的友好性の定理の三つの仮定（表\ref{tbl:B-li}）。(A) 観測された事象の絶対性：行われた測定の結果は、誰にとっても共通の、ただ一つの確定した値を持つ | 定義\ref{def:16-lf-assumptions} |
: 第V部の通し記号。 {#tbl:B-labels-part5}

| 記号 | 内容 |
|---|---|
| (i) | 量子力学は、測定結果の確率を与える理論である。状態ベクトルは、測定の前から系が持っている値の一覧表ではない |
| (ii) | 測定結果は、装置の記録として与えられる。記録は一つの確定した値をとるものとして、古典的な言葉で記述される |
| (iii) | 量子的に記述する対象と、古典的に記述する装置との間に、境界（ハイゼンベルク切断）を置く |
| (iv) | 両立しない物理量の測定には、互いに排他的な実験配置が必要である（相補性） |
| (v) | 量子力学は、予言の上で完全である。それより精密な予言を与える変数（隠れた変数）を補う必要はない |
: コペンハーゲン解釈の共通の核 (i)〜(v)（定義\ref{def:14-copenhagen}）。 {#tbl:B-core}

| 記号 | 尋ねること |
|---|---|
| (a) | 主張 |
| (b) | 動機 |
| (c) | 観測問題の三つ組 M1〜M3 のどれを捨てるか（あるいは、問いの立て方をどう変えるか） |
| (d) | ベル、コッヘン–シュペッカー、PBR の各定理にどう応じるか |
| (e) | ハイゼンベルク切断をどう扱うか |
| (f) | デコヒーレンスの役割 |
| (g) | 標準的な批判と未解決の課題 |
| (h) | 支持者による応答 |
: 解釈を比べるための項目 (a)〜(h)（表\ref{tbl:14-tools}）。第\ref{ch:15}・\ref{ch:16}章では、小節の見出しにこの文字を付けている。コペンハーゲン解釈についての答えは表\ref{tbl:14-ah}に、全解釈の比較は第\ref{sec:17-table}節にある。 {#tbl:B-ah}

### 同じ番号や文字で内容が違うもの {#sec:B-labels-collision}

同じ番号や文字が、章によって別の内容を指す場合がある。本文では、離れた章のものを指すときには「第\ref{ch:07}章の (L)」「主張の地位 (c)」のように章や名前を添えている。取り違えやすいものを、表\ref{tbl:B-li}と表\ref{tbl:B-collision}に並べる。

とくに注意が要るのは、第\ref{ch:07}章と第\ref{ch:16}章の (L) と (I) である。名前は同じ「局所性」「測定の独立性」であるが、条件として与えるものが違う（表\ref{tbl:B-li}）。第\ref{ch:07}章の仮定を認めれば第\ref{ch:16}章の (A)(L)(I) は成り立つが、逆は成り立たない。すなわち、第\ref{ch:16}章の仮定のほうが弱い（図\ref{fig:16-bell-vs-lf}）。

| 記号 | 第\ref{ch:07}章（ベルの定理） | 第\ref{ch:16}章（局所的友好性の定理） |
|---|---|---|
| (L) 局所性 | 変数 $\lambda$ を与えると、同時確率が各自の確率の積に分かれる（式\eqref{eq:07-L}）。パラメータ独立性と結果独立性の両方を含む | 友人の結果 $c$, $d$ を与えたとき、アリスの結果の確率はボブの設定によらず、ボブの結果の確率はアリスの設定によらない（式\eqref{eq:16-lf-locality}）。パラメータ独立性にあたる内容だけである |
| (I) 測定の独立性 | $\lambda$ の分布は設定によらない（式\eqref{eq:07-I}） | 友人の結果の分布は、アリスとボブの設定の選び方によらない |
| (A) | 記号はない。証明で暗黙に使った「各試行で一つの確定した結果が出る」（R3）にあたる | 観測された事象の絶対性。暗黙の仮定を明示し、後で記憶が消される友人の結果にまで広げたもの |
: 第\ref{ch:07}章と第\ref{ch:16}章の (L)(I) の違い。 {#tbl:B-li}

| 番号・文字 | 指すもの |
|---|---|
| (i), (ii), … | 第\ref{ch:02}章の共通の事実 (i)〜(iii)（第\ref{sec:02-lessons}節）／ベルの定理からの出口 (i)〜(iv)（表\ref{tbl:07-exits}）／(PI) の二つの内容 (i)(ii)（第\ref{sec:09-pbr}節）／古典的な情報の性質 (i)〜(iv)（表\ref{tbl:10-classical-properties}）／切断の内側 (i) と外側 (ii)（定義\ref{def:11-cut}）／コペンハーゲン解釈の共通の核 (i)〜(v)（定義\ref{def:14-copenhagen}） |
| (a), (b), … | 主張の地位 (a)〜(d)（第\ref{sec:00-howto}節）／準備の装置 (a)(b)(c)（第\ref{ch:05}章）／要請2・3 の適用箇所 (a)(b)(c)（第\ref{sec:11-chain}節）／不確定性の三つの意味 (a)(b)(c)（第\ref{sec:11-error-disturbance}節）／解釈を比べる項目 (a)〜(h)（表\ref{tbl:14-tools}） |
| (1), (2), (3) | 測定の三つの要素（第\ref{sec:11-what-is-measurement}節）／SG 装置の連鎖での切断の位置（例\ref{ex:14-sg-cuts}） |
| (A) | 手続き (A)（第\ref{sec:11-chain}節）／仮定 (A1)(A2)（第\ref{sec:13-macrorealism}節）／観測された事象の絶対性 (A)（定義\ref{def:16-lf-assumptions}）。立体の $\mathrm A$ は部分系の名前である |
| (C), (S), (Q) | 第\ref{sec:16-fr}節の仮定。C1〜C5（古典的世界観の特徴）、系 S、問い (Q1)(Q2) とは別のものである |
| 出口 | ベルの定理からの出口 (i)〜(iv)（表\ref{tbl:07-exits}）／PBR 定理からの出口 1〜4（第\ref{sec:09-implications}節）／観測問題の三つ組の出口（表\ref{tbl:12-exits}）。各解釈がどの出口をとるかは、第\ref{sec:17-table}節にまとめてある |
| 事実 | シュテルン–ゲルラッハの実験の事実 1〜3（第\ref{sec:00-essence}節）／マッハ–ツェンダー干渉計の事実 1〜5（第\ref{sec:03-amplitude}節）／マーミンの装置の事実 1, 2（第\ref{sec:07-game}節） |
| 段階 | EPR の議論の段階 1〜6（第\ref{sec:07-epr}節）／定理\ref{thm:11-busch}の証明の段階 0〜6（第\ref{sec:11-born-derivation}節）／デコヒーレンスの段階 1, 2（第\ref{sec:13-solves}節） |
| 規則 | 確率振幅の規則 1〜4 と 3'（第\ref{sec:03-amplitude}節）／GRW 理論の規則 1〜3（第\ref{sec:15-collapse}節） |
| 批判, 応答 | 観測問題を解決したことにならない応答 1〜6（第\ref{sec:12-non-solutions}節）／各解釈の項目 (g) の批判 1, 2, … と、項目 (h) の「批判 1 への応答」など（第\ref{ch:14}〜\ref{ch:16}章。番号は解釈ごとに付け直している）／情報理論的なコペンハーゲン解釈への批判 A〜D（第\ref{sec:14-info}節） |
| 意味 1, 意味 2 | 「知識を表す」の二つの意味（第\ref{sec:09-implications}節）。「実在論」の三つの意味は R1〜R3 と呼ぶ |
| 層 | 理論の三つの層（形式、操作的な予言、解釈。第\ref{sec:00-three-layers}節）／量子力学に特有の構造の第1層〜第3層（第\ref{sec:10-what-is-quantum}節） |
| 立場 | ベルの定理についての立場 1, 2（第\ref{sec:07-implications}節）／コペンハーゲン解釈の三つの立場 K1〜K3（第\ref{sec:14-what}節） |
: 同じ番号や文字が指すもの。「／」で区切って、導入した章の順に並べる。 {#tbl:B-collision}

## 用語集 {#sec:B-glossary}

本文で定義した用語を、読みの五十音順に並べる。次の案内から、各行の先頭へ進める。

あ行（第\ref{sec:B-glossary-a}節）／か行（第\ref{sec:B-glossary-ka}節）／さ行（第\ref{sec:B-glossary-sa}節）／た行（第\ref{sec:B-glossary-ta}節）／な行（第\ref{sec:B-glossary-na}節）／は行（第\ref{sec:B-glossary-ha}節）／ま行（第\ref{sec:B-glossary-ma}節）／や行（第\ref{sec:B-glossary-ya}節）／ら行（第\ref{sec:B-glossary-ra}節）／英字とギリシャ文字（第\ref{sec:B-glossary-latin}節）

各項目は、次の形をしている。

- 見出し語を太字で示し、続く括弧の中に、読み（読みにくい語だけ）と英語を示す。英語は、本文が示していない語についても、文献でふつうに使われるものを添えた。
- 定義は、本文の定義を 1〜2 文に縮めたものである。
- 末尾の「→」の後は、定義のある場所である。「→ 位相。」のように語だけを示したときは、この用語集のその項目を見てほしい。

並べ方の約束は、次のとおりである。濁点と半濁点は無視する（「デコヒーレンス」は「てこひいれんす」の位置にある）。長音「ー」は、直前の音の母音として扱う。「非局所性」「非可換」のように「非」の付いた語は、「ひ」の位置に置く。英字とギリシャ文字で始まる語（CHSH 不等式、POVM、ψ存在的など）は、最後の第\ref{sec:B-glossary-latin}節にまとめる。

本書は、他の本では別の名前で呼ばれているものを、内容が分かる言葉で呼んでいる場合がある。「見かけの混合」と「真の混合」、「切断の内側」と「切断の外側」、「測定」（他の本では「観測」とも呼ぶ）がその例である。このような語には、定義の中か括弧の中に、一般の呼び名や英語を示した。「他の本では…とも呼ばれる」と書いた呼び名は、本書の本文には現れないものである。逆に、他の本で出会うことの多い別名（可観測量、量子もつれ、測定問題、波束の収縮など）は、見出し語にも立てて、本書の呼び名へ送ってある。

次のものは、見出し語にしていない。複素数と線形代数の基本的な語（複素数、複素共役、線形結合、線形独立など）は、付録\ref{ch:A}の第\ref{sec:A-complex}節と第\ref{sec:A-vector}節で定義している。確率の基本的な語（条件付き確率、ベイズの定理など）は、第\ref{ch:01}章と第\ref{sec:A-probability}節で定義している。記号とともに覚える語（恒等演算子 $\hat I$、ディラック定数 $\hbar$、クロネッカーのデルタ $\delta_{jk}$ など）は、記号表（第\ref{sec:B-notation}節）にある。C1 や M1 のような番号の付いた主張は、第\ref{sec:B-labels}節にある。

### あ行 {#sec:B-glossary-a}

- **値の割り当て**（value assignment）　測定の前から各物理量が値を持っていると考えて、各物理量 $\hat{A}$ に値 $v(\hat{A})$ を割り当てること。→ 第\ref{sec:08-question}節。
- **アンサンブル**（ensemble）　「確率 $p_k$ で状態 $\ket{\psi_k}$ を準備する」という準備を、状態の組と確率の組 $\{p_k,\ket{\psi_k}\}$ で表したもの。→ 第\ref{sec:05-density}節。
- **位相**（phase）　波については、波の山と谷の位置のずれを角度で表した量。確率振幅については、複素数 $z=\abs{z}e^{i\gamma}$ の角度 $\gamma$。数学では $\gamma$ を偏角という。$e^{i\gamma}$ の形の因子を位相因子という。→ 第\ref{sec:02-mz}節の「位相板を入れる」、第\ref{sec:03-amplitude}節、第\ref{sec:A-euler}節。
- **位相因子**（phase factor）　絶対値が 1 の複素数 $e^{i\gamma}$。状態ベクトルの全体に掛かる位相因子（全体の位相）は、どの測定の確率も変えない。→ 第\ref{sec:03-state-vector}節、第\ref{sec:A-euler}節。
- **位相板**（phase plate）　経路に入れて、光の位相をずらすための板。→ 第\ref{sec:02-mz}節。
- **一重項状態**（いちじゅうこうじょうたい、singlet state）　ベル状態 $\ket{\Psi^-}=(\ket{01}-\ket{10})/\sqrt2$。どの方向に測っても二つの結果が必ず逆になる（完全な反相関）。→ 第\ref{sec:06-entanglement}節、第\ref{sec:06-local-measurement}節。
- **一般確率論**（generalized probabilistic theories, GPT）　古典論と量子力学を特別な場合として含む、確率を予言する理論の広い枠組み。状態の集合は凸集合で、その端点を純粋状態と呼ぶ。→ 第\ref{sec:10-gpt}節。
- **因子分解可能性**（factorizability）　ベルの定理の仮定 (L) 局所性の、文献での呼び名。同時確率が積の形に因子分解できることを指す。→ 局所性。
- **ウィグナーの友人**（Wigner's friend）　実験室の中で友人 F が系を測定し、外にいるウィグナー W が実験室全体を一つの量子系として記述する思考実験。切断を S と F の間に置くか、実験室と W の間に置くかで、W が実験室全体に行う測定の予言が分かれる。→ 第\ref{sec:12-cat-friend}節、例\ref{ex:12-wigner}。
- **エヴェレット解釈**（Everett interpretation）　多世界解釈の別名。→ 多世界解釈。
- **エルミート演算子**（Hermitian operator）　$\hat{A}^\dagger=\hat{A}$ を満たす演算子。固有値は実数で、固有ベクトルから正規直交基底を作れる。→ 第\ref{sec:04-observable}節。
- **エルミート共役**（Hermitian conjugate）　行列の転置をとり、さらに各成分の複素共役をとったもの。共役転置ともいう。$\hat{A}^\dagger$ と書き、$\dagger$ は「ダガー」と読む。→ 第\ref{sec:03-unitary}節。
- **エンタングルした状態**（entangled state）　積状態でない純粋状態。混合状態も含めて言うときは、分離可能でない複合系の状態。→ 定義\ref{def:06-entangled}、定義\ref{def:06-separable}。
- **エンタングルメント**（entanglement）　エンタングルした状態が持つ性質。全体は純粋状態なのに、各部分系は混合状態になる。「量子もつれ」とも呼ばれる。→ 定義\ref{def:06-entangled}。
- **応答関数**（response function）　系が存在的状態 $\lambda$ にあるとき、測定 $M$ が結果 $k$ を出す確率 $\xi(k\mid\lambda,M)$。→ 定義\ref{def:09-ontological-model}。
- **重み（項の）**（weight）　重ね合わせの各項の係数の絶対値の 2 乗。多世界解釈では、分岐の本数ではなく重みが確率の役割を果たすことを示さなければならない。→ 第\ref{sec:15-everett}節。

### か行 {#sec:B-glossary-ka}

- **解釈**（interpretation）　理論の予言は同じまま、その形式が世界について何を述べているかについての主張。予言を変えずに形式に何かを付け加える場合も含める。答え方の違いを「量子力学の解釈の違い」という。→ 第\ref{sec:00-three-layers}節。
- **解釈問題**　量子力学の規則に合意があっても、その規則が世界について何を述べているかは別に考えなければならない、という問題。本書全体の主題である。→ 第\ref{sec:00-question}節。
- **外積**（outer product）　ケット $\ket{a}$ とブラ $\bra{b}$ を、列ベクトルと行ベクトルの順に掛けて作る演算子 $\ketbra{a}{b}$。→ 第\ref{sec:04-observable}節。
- **ガウス波束**（Gaussian wave packet）　$\abs{\psi(x)}^2$ が正規分布になる波動関数。位置と運動量の不確定性関係の等号を満たす。→ 式\eqref{eq:04-gaussian}。
- **可換**（commuting）　二つの演算子の交換子が 0 であること。0 でないとき非可換（noncommuting）という。演算子についての言葉であり、物理量については「両立する／両立しない」を使う。→ 第\ref{sec:04-commutator}節。
- **可観測量**　物理量の別名（英語 observable の訳）。「オブザーバブル」「観測量」とも書かれる。本書では「物理量」に統一する。→ 物理量。
- **可逆**（reversible）　時間発展を逆向きにたどって元の状態に戻れること。→ 第\ref{sec:01-state}節、第\ref{sec:03-unitary}節。
- **拡張されたウィグナーの友人**（extended Wigner's friend）　ウィグナーの友人の思考実験を、友人とその実験室を二組に増やして拡張した設定。また、その設定を使う議論の呼び名。本書ではフラウヒガー–レナーの議論と局所的友好性の定理を扱う。→ フラウヒガー–レナーの議論、局所的友好性の定理。
- **確率**（probability）　同じ準備と同じ測定を多数回繰り返したとき、ある結果が出る割合（頻度）が近づいていく値。個々の試行ではなく、多数回の繰り返しの統計についての量である。記号は $\Pr(\cdot)$。確率をこのように読むことを、確率の頻度による解釈という。これと対比されるのが主観的確率である。→ 第\ref{sec:01-operational}節、第\ref{sec:16-qbism}節。
- **確率振幅**（probability amplitude）　道筋（あるいは測定結果）の一つ一つに割り当てる複素数。区別できない道筋については足し合わせ、その絶対値の 2 乗が確率を与える。単に振幅ともいう。→ 第\ref{sec:02-lessons}節、第\ref{sec:03-amplitude}節。
- **確率の流れ**（probability current）　確率密度 $\abs\psi^2$ の時間変化を、流れの出入りとして表す量 $j$。→ 第\ref{sec:15-guidance}節、式\eqref{eq:15-current}。
- **確率変数**（random variable）　確率的に値をとる量。大文字 $X$, $Y$ で表し、とりうる値を小文字で表す。→ 第\ref{sec:10-classical-info}節。
- **隠れた変数**（hidden variable）　各試行について、測定結果の確率に影響しうる性質をすべてまとめて表した変数 $\lambda$。量子力学の状態には現れない値という意味でこう呼ばれる。第\ref{ch:09}章の存在的状態と同じ役割を持つ。→ 定義\ref{def:07-hidden}。
- **重なり（分布の）**（overlap）　存在論的モデルで、二つの状態の分布 $\mu_\psi$ と $\mu_\phi$ が重なるとは、$\mu_\psi(\lambda)>0$ かつ $\mu_\phi(\lambda)>0$ となる $\lambda$ の集合が、どちらの分布のもとでも正の確率を持つことをいう。重なりの部分にある $\lambda$ は、どちらの準備からも生じうる。重なりの大きさは $\omega=\int\dd\lambda\,\min(\mu_\psi(\lambda),\mu_\phi(\lambda))$ で測る。→ 第\ref{sec:09-ontological}節（定義\ref{def:09-psi-ontic}の直前）、第\ref{sec:09-implications}節。ψ存在的、ψ認識的の項も見よ。
- **重ね合わせ**（superposition）　$\ket{\psi}=\alpha\ket{0}+\beta\ket{1}$ で $\alpha$ と $\beta$ がともに 0 でないとき、$\ket{\psi}$ を $\ket{0}$ と $\ket{1}$ の重ね合わせという。どの基底について言っているかに依存する。混合状態との違いは第\ref{sec:03-superposition}節。→ 第\ref{sec:03-state-vector}節。
- **空の波**（empty wave）　ボーム力学で、粒子の入っていない波束。→ 第\ref{sec:15-bohm-measurement}節。
- **環境**（environment）　注目している系 S 以外の自由度で、S と相互作用するが、私たちが測定も制御もしないものの全体。E と書く。→ 第\ref{sec:13-idea}節。
- **環境誘起超選択**（environment-induced superselection、einselection）　環境との相互作用が、系の状態のうち安定に保たれるもの（指針状態）を選び出し、それらの間の重ね合わせのコヒーレンスを失わせる仕組み。ズーレクによる名前である。→ 第\ref{sec:13-pointer}節。
- **関係的量子力学**（relational quantum mechanics、RQM）　物理量の値は、系が別の系と相互作用するときに、その相手の系に対して定まる、とする立場。量子状態は、ある系が別の系について持つ情報の帳簿とみなす。ロヴェッリが提案した。→ 第\ref{sec:16-rqm}節。
- **干渉**（interference）　二つ以上の経路がありうるときの確率が、それぞれの経路の確率の和からずれる現象。確率振幅を足し合わせてから絶対値の 2 乗をとることで生じる。→ 第\ref{sec:02-mz}節、第\ref{sec:03-amplitude}節。
- **干渉縞**（interference fringes）　二重スリットなどの実験で、スクリーン上に現れる明暗の縞模様。粒子を 1 個ずつ送っても、多数の検出点の分布として現れる。→ 第\ref{sec:02-double-slit}節。
- **間接測定模型**（indirect measurement model）　系をプローブ（補助の系。装置の一部である）とユニタリに相互作用させ、そのあとでプローブを基底で測定する、という手続きで測定を表す模型。→ 第\ref{sec:11-general}節、定理\ref{thm:11-indirect}。
- **完全混合状態**（maximally mixed state）　$d$ 次元の系で $\hat{\rho}=\hat{I}/d$ である状態。どの基底で測っても、すべての結果が等しい確率で出る。→ 定義\ref{def:05-pure-mixed}。
- **完全性（基底の）**（completeness）　正規直交基底の性質 $\sum_j\ketbra{e_j}{e_j}=\hat{I}$。付録\ref{ch:A}では完全性関係と呼ぶ。理論の記述の完全性（次項）とは別の語である。→ 第\ref{sec:04-observable}節、定理\ref{thm:A-completeness}。
- **完全性（理論の記述の）**（completeness）　理論が実在を余さず記述していること。本書では三つの意味を区別する。EPR の定義（物理的実在のすべての要素が理論の中に対応するものを持つ）、M1（状態ベクトルが系の物理的性質をすべて指定する）、予言の上での完全性である。基底や射影演算子の完全性とは別の語である。→ 第\ref{sec:07-epr}節、第\ref{sec:12-statement}節、第\ref{sec:14-core}節。
- **観測**（observation）　本書では「測定」と同じ意味。「観測問題」と「観測者」という定着した言い方に限って使い、それ以外は「測定」と書く。→ 第\ref{sec:00-howto}節。
- **観測された事象の絶対性**（absoluteness of observed events）　行われた測定の結果は、誰にとっても共通の、ただ一つの確定した値を持つ、という仮定。局所的友好性の定理の仮定 (A) である。→ 定義\ref{def:16-lf-assumptions}。
- **観測者**（observer）　測定の結果を見て記憶する者。本書が「観測」という語を使う二つの慣用句の一つである（もう一つは観測問題）。人間の意識の関与は前提にしない。観測者を量子系として記述するときは、記号 O（ウィグナーの友人の議論では友人 F とウィグナー W）を使う。→ 第\ref{sec:00-howto}節、第\ref{sec:11-chain}節、第\ref{sec:12-cat-friend}節。
- **観測問題**（measurement problem）　状態ベクトルによる記述の完全性（M1）、すべての系についてのユニタリ時間発展（M2）、測定がただ一つの確定した結果をもたらすこと（M3）の三つが、同時には成り立たないこと。測定問題とも呼ばれる。→ 定義\ref{def:12-measurement-problem}、定理\ref{thm:12-trilemma}。
- **規格化**（normalization）　ベクトルのノルムを 1 にすること。ノルムが 1 のベクトルは規格化されているという。状態ベクトルは規格化されており、これは確率の合計が 1 であることに対応する。→ 第\ref{sec:03-state-vector}節の「なぜノルムが 1 なのか」、定義\ref{def:A-inner}。
- **期待値**（expectation value）　多数回の測定で得られる測定値の平均。量子力学では $\expval{\hat{A}}=\bra{\psi}\hat{A}\ket{\psi}$、密度演算子では $\Tr(\hat{\rho}\hat{A})$。→ 第\ref{sec:01-probability}節、式\eqref{eq:04-expval}、式\eqref{eq:05-expval-rho}。
- **基底**（basis）　線形独立なベクトルの組で、空間のどのベクトルもその線形結合で書けるもの。本書で基底と言えば、とくに断らないかぎり正規直交基底を指す。→ 第\ref{sec:03-state-vector}節、第\ref{sec:A-vector-space}節。
- **逆向きの因果**（retrocausality）　未来の測定の設定が、過去の隠れた変数 $\lambda$ に影響する、という考え。測定の独立性 (I) を捨てる道の一つである。→ 表\ref{tbl:07-exits}、第\ref{sec:16-others}節。
- **客観的収縮理論**（objective collapse theory）　状態ベクトルの時間発展の規則を変更し、ユニタリ発展に加えて、確率的で非線形な「自発的な収縮」の過程を含める理論の総称。標準的な量子力学と異なる予言を与えるので、解釈ではなく別の理論である。力学的収縮理論とも呼ばれる。GRW 理論と CSL のほかに、収縮を重力に結びつけるディオシ–ペンローズ模型がある。→ 第\ref{sec:15-collapse}節。
- **教科書的な定式化**　ディラックとフォン・ノイマンが公理の形にまとめた量子力学。本書の要請1〜5 に、「状態ベクトルは系の完全な記述である」という読み方を加えたものにあたる。通し記号は K3。→ 第\ref{sec:14-what}節。
- **局在化**（localization）　GRW 理論で、波動関数に、ある点を中心とする幅 $r_{\mathrm C}$ のガウス関数（局在化関数）を掛けて規格化し直す、自発的な変化。→ 定義\ref{def:15-grw}、式\eqref{eq:15-grw-loc}。
- **局所因果性**（local causality）　ベルが後の論文で立てた原理。ある時空の領域の出来事の確率は、その過去にある実在の状態を完全に指定すれば、空間的に離れた場所の出来事にはよらない、というもの。$\lambda$ をその完全な指定と読むと (L) の形が導かれるので、(L) 自体が局所因果性と呼ばれることも多い。→ 局所性、第\ref{sec:07-lhv}節。
- **局所実在論**（local realism）　ベルの定理が否定したものを指す通称。「実在論」が何を指すか（R1〜R3）が一定しないので、本書では「局所的な隠れた変数理論」と言う。→ 第\ref{sec:07-implications}節。
- **局所性**（locality）　(1) C5：ある場所での操作の影響は、光速以下でしか伝わらない（第\ref{sec:01-composite}節）。(2) ベルの定理の仮定 (L)：$\lambda$ を与えると、結果の同時確率は各自の確率の積に分かれ、各自の結果の確率は自分の設定だけによる。文献では因子分解可能性と呼ばれ、局所因果性と呼ばれることも多い（定義\ref{def:07-lhv}）。(3) 局所的友好性の定理の仮定 (L)：(2) より弱い条件（定義\ref{def:16-lf-assumptions}）。信号不可能性はこれらのどれとも別の、観測される統計についての条件である。
- **局所的な隠れた変数理論**（local hidden-variable theory）　隠れた変数 $\lambda$ による記述のうち、(L) 局所性と (I) 測定の独立性を満たすもの。→ 定義\ref{def:07-lhv}。
- **局所的友好性の定理**（Local Friendliness theorem）　(A) 観測された事象の絶対性、(L) 局所性、(I) 測定の独立性の三つを仮定すると、拡張されたウィグナーの友人の実験でアリスとボブの結果の相関が満たさなければならない不等式があり、友人の測定を元に戻せるなら量子力学の予言はそれを破る、という定理。仮定はベルの定理より弱い。→ 定義\ref{def:16-lf-assumptions}、定理\ref{thm:16-lf}。
- **局所トモグラフィー**（local tomography）　複合系の状態が、各部分系の測定の結果の同時確率（相関）だけで完全に決まる、という性質。→ 第\ref{sec:10-what-is-quantum}節。
- **巨視的実在論**（macrorealism）　巨視的に区別できる二つの状態をとりうる系は、どの時刻にも、そのどちらか一方の状態にある、という仮定 (A1)。非侵襲的な測定可能性 (A2) と合わせると、一つの系を異なる時刻に測った結果の相関についての不等式（レゲット–ガーグ不等式、Leggett–Garg inequality）が導かれる。→ 第\ref{sec:13-macrorealism}節。
- **記録**（record）　粒子が二つの経路のどちらを通ったかによって、粒子自身の他の性質か、周囲の何か（装置、光、他の粒子）の状態に残った違い。→ 定義\ref{def:02-distinguishable}。
- **空間的に離れている**（spacelike separated）　二つの出来事の間を、光の速さで進む信号でも一方から他方へ届かないこと。→ 第\ref{sec:07-epr}節。
- **区別できる（経路を）**（distinguishable）　経路の記録がどこかに残っている状況をいう。記録がどこにも残っていないとき、経路を区別できないという。区別できないときにだけ干渉が起こる。→ 定義\ref{def:02-distinguishable}。
- **グリーソンの定理**（Gleason's theorem）　3 次元以上のヒルベルト空間で、射影演算子への確率の割り当てが自然な条件を満たすなら、それは密度演算子を使った $\Tr(\hat{\rho}\hat{P})$ の形に限られる、という定理。→ 定理\ref{thm:08-gleason}。
- **系**（system）　調べる対象。→ 定義\ref{def:01-operational}。
- **形式**（formalism）　系の状態、物理量、時間発展、測定を数学的にどう表し、どう計算するかを定めた規則の集まり。三つの層の第一。→ 第\ref{sec:00-three-layers}節。
- **経路検出器**（which-path detector）　光子を吸収せず、進む向きもエネルギーも変えずに、光子がその経路を通ったかどうかの記録を残す装置。→ 第\ref{sec:02-mz}節、第\ref{sec:11-which-path}節。
- **結果独立性**（outcome independence）　$\lambda$ と両方の設定を与えたとき、アリスの結果の確率がボブの結果によらないこと。→ 第\ref{sec:07-implications}節。
- **決定理論による導出**（decision-theoretic derivation）　多世界解釈でボルンの規則を導こうとする提案の一つ。分岐が起きることを知っている合理的な行為者の賭けの評価から、各分岐の重み $\abs{c_j}^2$ を確率として扱わなければならないことを導こうとする。ドイッチュが提案し、ウォレスが精密化した。同じ目的の提案に、自己位置の不確かさによるもの（ヴァイドマンら）と、エンバリアンス（envariance。エンタングルした状態が持つ対称性）によるもの（ズーレク）がある。→ 第\ref{sec:15-everett}節の「(h) 支持者による応答」。
- **決定論的**（deterministic）　ある時刻の状態を決めれば、その後の状態（あるいは測定結果）が一通りに決まること。古典力学の時間発展と、量子力学のユニタリ時間発展は決定論的である。→ 第\ref{sec:01-state}節、第\ref{sec:03-unitary}節。
- **ケット**（ket）　ベクトルを表す記号 $\ket{\cdots}$。括弧の中にはベクトルを区別するための名前を書く。→ 第\ref{sec:03-state-vector}節。
- **現象（ボーアの）**（phenomenon）　ボーアの用語で、量子的な対象を、それを含む実験配置の全体とともに捉えたもの。ボーアは、対象について語れるのは実験配置の全体を指定したときだけだと論じた。→ 第\ref{sec:14-what}節。
- **行為者**（agent）　測定という行為を選んで実行し、その結果を経験する者。量子力学を使って予測を立て、測定を行う人、と言ってもよい。QBism とフラウヒガー–レナーの議論で使う。→ 第\ref{sec:16-qbism}節（最初に現れるのは第\ref{sec:09-implications}節）。
- **効果**（effect）　$0\le\hat E\le\hat I$ を満たすエルミート演算子 $\hat E$。POVM の要素になりうる演算子であり、測定の一つの結果を表す。→ 定義\ref{def:11-effect}。
- **交換子**（commutator）　$[\hat{A},\hat{B}]=\hat{A}\hat{B}-\hat{B}\hat{A}$。→ 式\eqref{eq:04-commutator}。
- **光子**（photon）　弱い光を検出器で受けたときに、一回一回の反応として数えられる光の単位。→ 第\ref{sec:02-mz}節。
- **コーシー–シュワルツの不等式**（Cauchy–Schwarz inequality）　二つのベクトルの内積の絶対値は、ノルムの積以下である、という不等式 $\abs{\braket uv}\le\norm u\,\norm v$。→ 定理\ref{thm:04-cauchy-schwarz}、式\eqref{eq:A-cs}。
- **誤差と擾乱（測定の）**（error and disturbance）　物理量 $\hat A$ の測定の誤差 $\epsilon(A)$ は、装置の指針が示す値と、測定前の系の $\hat A$ の値との食い違いの大きさ。擾乱 $\eta(B)$ は、測定の前後での、別の物理量 $\hat B$ の値の変化の大きさ。準備の不確定性（ロバートソンの不等式）とは別の内容である。→ 第\ref{sec:11-error-disturbance}節。
- **コッヘン–シュペッカーの定理**（Kochen–Specker theorem）　3 次元以上のヒルベルト空間の物理量の全体には、非文脈的な値の割り当ては存在しない、という定理。→ 定理\ref{thm:08-ks}。
- **コッヘン–シュペッカー模型**（Kochen–Specker model）　量子ビット 1 個の射影測定の統計を再現する、ψ認識的な存在論的モデル。→ 例\ref{ex:09-ks}、定理\ref{thm:09-ks}。
- **古典ビット**（classical bit）　区別できる二つの状態のどちらかをとる系。→ 定義\ref{def:01-bit}。
- **コヒーレンス**（coherence、可干渉性）　密度行列の、ある基底での非対角成分。重ね合わせの二つの項が干渉する能力を表す。→ 第\ref{sec:13-idea}節。
- **コヒーレンス時間**（coherence time）　量子ビットの縮約密度行列の非対角成分が、環境との相互作用によって失われていく時間。慣例で $T_2$ と書く。→ 第\ref{sec:13-experiments}節。
- **コペンハーゲン解釈**（Copenhagen interpretation）　本書では、ボーアの相補性（K1）、ハイゼンベルクの立場（K2）、教科書的な定式化（K3）に共通する核 (i)〜(v) を主張する立場を指す。収縮は物理過程である、意識が収縮を起こす、といった主張は核に含まれない。他の文献では別の内容を指すことがある。→ 定義\ref{def:14-copenhagen}、第\ref{sec:14-what}節。
- **コペンハーゲン風の解釈**（Copenhagenish interpretation）　隠れた変数を補わず、量子力学を測定装置や観測者も含めて普遍的に適用し、状態や測定結果を誰か（何か）に相対的なものとみなす立場の総称。QBism や関係的量子力学のように測定結果を観測者に相対的とみなす立場と、結果は絶対的だとしつつ、異なる視点の記述を一つの推論に組み合わせることを禁じる立場がある。シュミット、イン、ライファーによる呼び名である。→ 第\ref{sec:16-overview}節（最初に現れるのは第\ref{sec:14-variants}節）。
- **固有空間**（eigenspace）　ある固有値に属する固有ベクトルの全体が張る部分空間。→ 第\ref{sec:04-general-postulates}節。
- **固有状態**（eigenstate）　状態ベクトルが物理量 $\hat{A}$ の固有ベクトルであるとき、その状態を $\hat{A}$ の固有状態という。固有状態では $\hat{A}$ の測定結果が確実に決まる。→ 第\ref{sec:04-observable}節、定理\ref{thm:04-eigen-certain}。
- **固有値**（eigenvalue）　$\hat{A}\ket{a}=a\ket{a}$ を満たす数 $a$。このときの $\ket{a}$（零ベクトルでないもの）を固有ベクトルという。物理量を表す演算子の固有値は、測定で得られうる値である。→ 第\ref{sec:04-observable}節、第\ref{sec:A-spectral}節。
- **固有値・固有状態リンク**（eigenvalue–eigenstate link）　「系が物理量 $\hat{A}$ について確定した値 $a_j$ を持つのは、系の状態が $\hat{A}$ の固有値 $a_j$ の固有ベクトルであるとき、かつそのときに限る」という読み方。形式そのものではなく、解釈に属する主張である。→ 第\ref{sec:04-values}節。
- **固有ベクトル**（eigenvector）　$\hat A\ket v=\lambda\ket v$ を満たす、0 でないベクトル $\ket v$。状態ベクトルが物理量の固有ベクトルであるとき、その状態を固有状態という（→ 固有状態）。→ 第\ref{sec:04-observable}節、定義\ref{def:A-eigen}。
- **混合状態**（mixed state）　純粋状態でない状態。古典力学では相空間の 1 点に集中していない統計的状態、量子力学では $\ketbra{\psi}{\psi}$ の形に書けない密度演算子。→ 定義\ref{def:01-pure-mixed}、定義\ref{def:05-pure-mixed}。

### さ行 {#sec:B-glossary-sa}

- **再現性**（repeatability）　同じ測定を続けてもう一度行うと、同じ結果が確実に得られるという性質。射影仮説（要請3）がこれを保証する。→ 第\ref{sec:02-sg-sequence}節、第\ref{sec:03-projection}節。
- **最大にエンタングルした状態**（maximally entangled state）　シュミット係数がすべて等しい状態。各部分系の縮約密度演算子が完全混合状態になる。→ 第\ref{sec:06-reduced}節。
- **時間発展**（time evolution）　準備から測定までの間に系が変化すること。量子力学では要請4（ユニタリ時間発展）が定める。→ 定義\ref{def:01-operational}、要請\ref{post:4}。
- **識別可能性（経路の）**（distinguishability）　経路の記録を最善の方法で測定して経路を言い当てる確率 $P^{\max}_{\text{成功}}$ から作った量 $D=2P^{\max}_{\text{成功}}-1$。0 は経路について何も分からないこと、1 は確実に分かることを表す。干渉縞の明瞭度 $V$ との間に $V^2+D^2\le1$ が成り立つ。→ 定義\ref{def:14-distinguishability}、式\eqref{eq:14-dv}。
- **磁気モーメント**（magnetic moment）　小さな磁石の強さと向きを表すベクトル $\vb{\mu}$。→ 第\ref{sec:02-sg}節。
- **試金石**　第V部ですべての解釈に同じように説明させる三つの状況 T1〜T3。→ 第\ref{sec:14-responses}節、表\ref{tbl:14-tools}。
- **指示書**（instruction set）　各粒子が測定の前から持っている、「この設定ならこの結果を出す」という答えの一覧。決定論的な隠れた変数の最も簡単な形である。→ 第\ref{sec:07-epr}節。
- **指針**（pointer）　装置のうち結果を示す部分。針の位置、スクリーン上の点の位置、計数器の表示などがこれにあたる。→ 第\ref{sec:11-von-neumann}節。
- **指針基底**（pointer basis）　指針状態が系の正規直交基底をなすときの、その基底。環境との相互作用の形で決まる。観測問題の部分問題 P2 でいう選好基底にあたる。→ 定義\ref{def:13-pointer}、定理\ref{thm:13-pointer}。
- **指針状態**（pointer state）　第\ref{ch:11}章では、装置が結果を示している状態 $\ket{M_j}$ を指す。第\ref{ch:13}章では、環境との相互作用のもとで環境とエンタングルせずに保たれる状態、という一般的な定義を与える。指針状態からなる基底を指針基底（選好基底）という。→ 第\ref{sec:11-von-neumann}節、定義\ref{def:13-pointer}。
- **実効的な収縮**（effective collapse）　ボーム力学で、測定の後、粒子の入っていない波束（空の波）が配位空間で再び重なることは実際上ありえないので、以後の予言には粒子の入った波束だけを使ってよいこと。全体の波動関数 $\Psi(x,y)$ に、残りの系の実際の位置 $Y$ を代入した $\Psi(x,Y)$ を系の条件付き波動関数（conditional wave function）といい、実効的な収縮はこれを使って式で表される。→ 第\ref{sec:15-bohm-measurement}節。
- **実在論的な立場**　理論は、観測者と無関係に何が存在し、それがどう振る舞うかを述べる、という立場。多世界解釈、ボーム力学、客観的収縮理論に共通する。→ 第\ref{sec:15-overview}節。
- **実存的解釈**（じつぞんてきかいしゃく、existential interpretation）　収縮のない量子力学をそのまま受け入れたうえで、環境によって選ばれる頑健な状態（指針状態）に「相対的に客観的な存在」を認め、観測者の記録の状態が状態ベクトルの枝を区別することによって、確定した結果が知覚されることを説明しようとする、ズーレクの提案。第\ref{ch:09}章の「存在的状態」（ontic state）の「存在的」とは別の語である。→ 第\ref{sec:13-solves}節。
- **視点間のリンク**（cross-perspective links）　関係的量子力学に、アドラムとロヴェッリが加えた公準。ある観測者に対して定まった値は、その観測者に後で尋ねた別の観測者にも同じ値として伝わる、とする。→ 第\ref{sec:16-rqm}節。
- **射影演算子**（projection operator）　ノルム 1 のベクトル $\ket{e}$ について $\hat{P}=\ketbra{e}{e}$ を $\ket{e}$ への射影演算子という。一般には、ある部分空間（固有空間）の成分だけを取り出す演算子で、$\hat{P}^2=\hat{P}=\hat{P}^\dagger$ を満たす。→ 第\ref{sec:04-observable}節、第\ref{sec:04-general-postulates}節。
- **射影仮説**（projection postulate）　測定で結果が得られた直後の状態は、その結果に対応する固有空間への射影を規格化したものになる、という規則（要請3）。→ 要請\ref{post:3}、要請\ref{post:3-general}。
- **射影測定**（projective measurement）　射影演算子の組 $\{\hat P_j\}$（物理量の固有空間への射影）で表される測定。要請2・3 がそのまま当てはまる。測定演算子で表される一般の測定の特別な場合である。→ 第\ref{sec:05-nonunique}節、第\ref{sec:11-general}節。
- **シャノンエントロピー**（Shannon entropy）　確率変数 $X$ の不確かさ（結果を知ったときに得る情報の量の平均）を表す量 $H(X)=-\sum_x\Pr(x)\log\Pr(x)$。単位はビット。→ 定義\ref{def:10-shannon}。
- **収縮**（collapse）　状態の収縮を略した言い方。→ 状態の収縮。ボーム力学での使い方は「実効的な収縮」の項、収縮を物理過程とする理論は「客観的収縮理論」の項にある。
- **周辺分布**（marginal distribution）　同時分布を片方の結果について足し上げて得られる、もう片方の結果だけの分布。→ 定義\ref{def:01-joint}。
- **主観的確率**（subjective probability）　「出来事 $E$ が起きたら 1 円を受け取れる券」を買うのにも売るのにも応じる値段を、その人の $E$ についての信念の度合いという。相手がどのように券の売買を組んでも必ず損をする組合せ（ダッチブック、Dutch book）が存在しないとき、信念の度合いの付け方は整合的であるという。整合的な信念の度合いが主観的確率であり、ベイズ的確率ともいう。一回限りの出来事にも定義できる。→ 定義\ref{def:16-subjective}。
- **縮退**（degeneracy）　エルミート演算子の固有値が重複すること。このとき、同じ固有値を持つ互いに直交する固有ベクトルが 2 個以上ある。→ 第\ref{sec:04-general-postulates}節。
- **縮約密度演算子**（しゅくやく、reduced density operator）　複合系の状態 $\hat{\rho}$ から部分トレースで得られる、部分系の密度演算子 $\hat{\rho}_{\mathrm{A}}=\Tr_{\mathrm{B}}\hat{\rho}$。部分系だけに対するあらゆる測定の確率を与える。→ 定義\ref{def:06-partial-trace}。
- **シュテルン–ゲルラッハ実験**（Stern–Gerlach experiment）　不均一な磁場に原子のビームを通し、磁気モーメントの成分の値に応じてビームが分かれるのを見る実験。銀原子のビームは 2 本に分かれる。本書では SG 実験と略し、磁場の向きが $z$, $x$ の装置を SG$z$, SG$x$ と書く。→ 第\ref{sec:02-sg}節。
- **シュミット分解**（Schmidt decomposition）　2 つの系の純粋状態を、両方の系の正規直交基底を使って $\ket{\Psi}=\sum_i\sqrt{\lambda_i}\ket{u_i}_{\mathrm{A}}\ket{v_i}_{\mathrm{B}}$ と表すこと。$\sqrt{\lambda_i}$ をシュミット係数という。→ 定理\ref{thm:06-schmidt}。
- **シュレーディンガーの猫**（Schrödinger's cat）　放射性物質の崩壊という微視的な出来事を、増幅の連鎖によって猫の生死という巨視的な違いに結びつけた思考実験。M1 と M2 を認めると、箱の中の状態は巨視的に異なる状態の重ね合わせになる。→ 第\ref{sec:12-cat-friend}節。
- **シュレーディンガー方程式**（Schrödinger equation）　孤立した系の状態ベクトルの時間変化を定める方程式 $i\hbar\,\dd\ket{\psi}/\dd t=\hat{H}\ket{\psi}$。→ 要請\ref{post:4}、式\eqref{eq:03-schrodinger}。
- **純粋化**（purification）　混合状態 $\hat{\rho}_{\mathrm{A}}$ を、より大きな系の純粋状態 $\ket{\Psi}$ の縮約密度演算子として表すこと。また、その $\ket{\Psi}$。→ 定理\ref{thm:06-purification}。
- **純粋状態**（pure state）　古典力学では、確率が相空間の 1 点に集中している統計的状態。量子力学では、一つの状態ベクトルで表せる状態（密度演算子が $\ketbra{\psi}{\psi}$ の形に書ける状態）。→ 定義\ref{def:01-pure-mixed}、定義\ref{def:05-pure-mixed}。
- **純粋度**（purity）　$\Tr\hat{\rho}^2$。1 のとき純粋状態、1 より小さいとき混合状態である。→ 第\ref{sec:05-density}節（定理\ref{thm:05-purity}の直後）。
- **準備**（preparation）　系を決められた手続きで用意すること。→ 定義\ref{def:01-operational}。
- **準備の独立性**（preparation independence）　2 つの系を互いに無関係な装置で準備したとき、全体の存在的状態は各系の存在的状態の組で表され、その組は独立に分布する、という仮定。PBR 定理の仮定 (PI)。→ 第\ref{sec:09-pbr}節。
- **条件付きエントロピー**（conditional entropy）　$Y$ を知ったうえでの $X$ の不確かさ $H(X\mid Y)=H(X,Y)-H(Y)$。古典では負にならない。量子の場合 $S(\mathrm{A}\mid\mathrm{B})$ は負になりうる。→ 定義\ref{def:10-conditional}、式\eqref{eq:10-quantum-conditional}。
- **条件付き状態**（conditional state）　アリスの測定の種類と結果を知った人が、ボブの系に割り当てる状態。これに対し、結果を知らない人が割り当てる状態（縮約密度演算子）を無条件の状態という。→ 式\eqref{eq:06-conditional}、第\ref{sec:06-no-signaling}節。
- **状態**（state）　準備の手続きを要約し、以後に行いうるあらゆる測定について、各測定結果の確率を定めるもの。古典力学では相空間の点（または統計的状態）、量子力学では状態ベクトル（一般には密度演算子）で表す。→ 定義\ref{def:01-state}、要請\ref{post:1}、定義\ref{def:05-density}。
- **状態によらない（証明が）**（state-independent）　不可能性の証明に量子状態が現れず、演算子の代数的な関係だけを使っていること。→ 第\ref{sec:08-mermin-square}節。
- **状態の収縮**（collapse, state reduction）　測定の前の状態が、測定によって、得られた結果に対応する状態に置き換わること。単に「収縮」ともいう。「波束の収縮」「波動関数の崩壊」とも呼ばれる。→ 第\ref{sec:03-projection}節。
- **状態ベクトル**（state vector）　系の状態を表す、ヒルベルト空間のノルム 1 のベクトル $\ket{\psi}$。全体に位相因子が掛かっただけの二つのベクトルは同じ状態を表す。→ 要請\ref{post:1}。
- **情報理論的なコペンハーゲン解釈**　本書での呼び名。状態を、観測者が持つ情報（将来の測定結果の確率の一覧）とみなし、状態の収縮をその情報の更新とみなす立場を指す。量子力学は装置や他の観測者にも適用できるとし、状態は観測者ごとに違ってよいとする。堀田昌寛は「現代的コペンハーゲン解釈」「認識論的なコペンハーゲン解釈」と呼んでいる。→ 第\ref{sec:14-info}節。
- **擾乱**（じょうらん、disturbance）　二つの使い方がある。(1) 一般には、測定が系の状態を変えてしまうこと（第\ref{sec:01-measurement}節）。(2) 測定の誤差と擾乱の関係では、$\hat A$ の測定の前後での、別の物理量 $\hat B$ の値の変化の大きさ $\eta(B)$ を指す（第\ref{sec:11-error-disturbance}節）。→ 誤差と擾乱（測定の）。
- **信号不可能性**（no-signaling）　一方の系に何を行っても、結果を問わずに平均したもう一方の系の状態（手元の統計）は変わらないこと。したがって、エンタングルメントを使って信号を送ることはできない。他の本では「無信号条件」「非通信定理」とも呼ばれる。→ 定理\ref{thm:06-no-signaling}。
- **真の混合**（proper mixture）　系が実際にアンサンブルのどれか一つの状態にあり、どれであるかを知らないために密度演算子で表される場合の混合状態。→ 定義\ref{def:06-improper}。
- **ステアリング**（steering）　遠方の系の状態がどのアンサンブルに分かれるかを、手元の測定の選び方で選べること。信号の伝達にはならない。→ 第\ref{sec:06-reduced}節。
- **スピン**（spin）　電子などの粒子そのものが持つ内部的な角運動量。→ 第\ref{sec:02-sg}節。
- **スピン 1/2**（spin 1/2）　スピンの成分の測定値が $\pm\hbar/2$ の 2 通りだけであること。本書ではこの値を単位 $\hbar/2$ で測り、測定値を $\pm1$ と書く。→ 第\ref{sec:03-state-vector}節（最初に現れるのは第\ref{sec:02-sg}節）。
- **スペクトル分解**（spectral decomposition）　エルミート演算子を、固有値 $a_j$ と固有空間への射影演算子 $\hat{P}_j$ を使って $\hat{A}=\sum_ja_j\hat{P}_j$ と表すこと。→ 定理\ref{thm:04-spectral}。
- **正規直交基底**（orthonormal basis）　ノルムが 1 で互いに直交するベクトルの組で、任意のベクトルをその線形結合として表せるもの。ノルムが 1 で互いに直交するベクトルの組を、基底になっているかどうかを問わずに、正規直交系という。→ 第\ref{sec:03-state-vector}節、定義\ref{def:A-onb}。
- **制御 NOT**（controlled-NOT, CNOT）　2 量子ビットのユニタリ演算子 $\hat{U}_{\mathrm{CNOT}}$。1 個目（制御）が $\ket{1}$ のときだけ、2 個目（標的）の $\ket{0}$ と $\ket{1}$ を入れ替える。測定の模型として使う。→ 第\ref{sec:10-no-cloning}節、式\eqref{eq:11-cnot}。
- **正準交換関係**（canonical commutation relation）　位置と運動量の演算子が満たす関係 $[\hat{x},\hat{p}]=i\hbar\hat{I}$。→ 式\eqref{eq:04-xp}。
- **世界（多世界解釈の）**（world）　多世界解釈での、分岐の呼び名。→ 分岐。
- **積状態**（product state）　複合系の純粋状態で、$\ket{\Psi}=\ket{\psi}_{\mathrm{A}}\otimes\ket{\phi}_{\mathrm{B}}$ の形に書けるもの。→ 定義\ref{def:06-entangled}。
- **切断の移動可能性**　フォン・ノイマン連鎖の上で切断を観測者の側へどれだけ動かしても、後で干渉させる自由度の記録を干渉より前に確定したものとして扱わないかぎり、結果の確率と、結果を条件とした系の状態の予言は変わらないこと。ただし切断をなくすことはできない。→ 定理\ref{thm:11-cut}。
- **切断の内側・外側**　内側は、状態ベクトル（あるいは密度演算子）で記述し、要請4・5 に従って発展させる側。外側は、結果を出力するもの（測定装置・観測者）として扱う側。「切断を X と Y の間に置く」とは、X までを内側に、Y から先を外側にすることである。→ 定義\ref{def:11-cut}。
- **設定**（setting）　アリスやボブが選ぶ測定の種類（測定方向など）。アリスの設定を $x$、ボブの設定を $y$ と書く。→ 第\ref{sec:07-lhv}節。
- **全確率の公式**（law of total probability）　場合分けをして確率を計算するときの基本の式。干渉があると、経路についての場合分けにこの式が使えなくなる。→ 式\eqref{eq:01-total-prob}。
- **線形演算子**（linear operator）　ベクトルをベクトルに移す写像で、線形結合を保つもの。単に演算子ともいう。本書では演算子にハットを付けて $\hat{A}$ と書く。→ 第\ref{sec:03-unitary}節。
- **選好基底**（preferred basis）　前測定の後の状態を展開できる多くの基底のうち、現実の装置が結果を示す特定の基底。なぜその基底が選ばれるのかが、部分問題 P2 である。第\ref{ch:13}章で、環境との相互作用が選ぶ指針基底として説明される。→ 第\ref{sec:12-three-problems}節、第\ref{sec:13-pointer}節。
- **全体の位相**（global phase）　状態ベクトルの全体に掛かる位相因子の位相。全体の位相だけが違う二つの状態ベクトルは、同じ状態を表す。→ 第\ref{sec:03-state-vector}節。
- **選択的測定**（selective measurement）　測定の結果を確認したうえで、その結果に応じて状態を更新する扱い。→ 式\eqref{eq:05-selective}。
- **相関**（correlation）　二つの測定結果が独立でないこと。第\ref{ch:06}章以降では、結果が $\pm1$ の二つの測定について、積の期待値 $E$ を相関の大きさを表す量として使う。→ 定義\ref{def:01-joint}、式\eqref{eq:06-corr-def}。
- **相空間**（phase space）　一般化座標と運動量の組 $(q,p)$ 全体の集合。記号は $\Gamma$。古典力学の（純粋）状態は相空間の 1 点である。→ 第\ref{sec:01-state}節。
- **相互情報量**（mutual information）　$X$ と $Y$ の相関の強さを表す量 $I(X:Y)=H(X)+H(Y)-H(X,Y)$。→ 定義\ref{def:10-conditional}。
- **操作的な定義**（operational definition）　実験の手続き（操作）だけを使った定義。→ 第\ref{sec:01-operational}節。
- **操作的な予言**（operational predictions）　形式を使って計算した「この手順で準備し、この装置で測定すると、この結果がこの確率で出る」という主張。三つの層の第二。→ 第\ref{sec:00-three-layers}節。
- **相対位相**（relative phase）　重ね合わせの二つの項の確率振幅の位相の差。全体の位相と違い、測定結果の確率（干渉）に現れる。→ 第\ref{sec:03-state-vector}節の「なぜ全体の位相因子を無視してよいのか」、第\ref{sec:03-bloch}節。
- **相対状態**（relative state）　全体の状態が $\sum_jc_j\ket{\phi_j}\ket{O_j}$ の形に書けるとき、観測者の記憶の状態 $\ket{O_j}$ に対する、残りの系の状態 $\ket{\phi_j}$。エヴェレットの用語である。→ 第\ref{sec:15-everett}節。
- **相補性**（complementarity）　二つの実験配置で得られる知識が、どちらも対象の理解に欠かせず、しかも二つの配置が互いに排他的で一つの実験で同時には実現できない、という関係。→ 定義\ref{def:14-complementarity}。
- **測定**（measurement）　準備された系に装置を作用させ、あらかじめ決められた候補のうちの一つを得る手続き（操作的な定義）。量子力学の形式では要請2・3 で扱い（基底での測定、物理量の測定）、第IV部では測定装置を量子力学で記述して調べる。一般の文献で「観測」と呼ばれるものと同じである。→ 定義\ref{def:01-operational}、第\ref{sec:03-born}節、第\ref{sec:11-von-neumann}節。
- **測定演算子**（measurement operator）　完全性 $\sum_m\hat M_m^\dagger\hat M_m=\hat I$ を満たす線形演算子の組 $\{\hat M_m\}$。結果 $m$ の確率と測定後の状態の両方を与える。クラウス演算子とも呼ばれる。→ 定義\ref{def:11-povm}。
- **測定結果**（outcome）　測定で、あらかじめ決められた候補のうち、実際に得られた一つ。数値である場合は測定値という。→ 定義\ref{def:01-operational}。
- **測定装置**（measuring apparatus）　系に作用して測定結果を出力する装置。単に「装置」ともいう。第\ref{ch:10}章までは、結果を一つ出力する箱として扱い、第\ref{ch:11}章で量子系として記述する。本書では「測定器」とは書かない。→ 第\ref{sec:01-operational}節、第\ref{sec:11-open-box}節。
- **測定の独立性**（measurement independence）　隠れた変数 $\lambda$ の分布が、測定の設定によらないこと。ベルの定理の仮定 (I)。→ 定義\ref{def:07-lhv}。
- **測定問題**　観測問題の別名。英語はどちらも measurement problem である。→ 観測問題。
- **存在的状態**（ontic state）　系そのものの物理的なあり方を完全に指定するもの。記号は $\lambda$。第\ref{ch:07}章の隠れた変数にあたる。→ 定義\ref{def:09-ontic-epistemic}。
- **存在論的モデル**（ontological model）　存在的状態の集合 $\Lambda$、各準備に対する確率分布 $\mu_\psi(\lambda)$、各測定に対する応答関数 $\xi(k\mid\lambda,M)$ の 3 つを指定したもの。→ 定義\ref{def:09-ontological-model}。

### た行 {#sec:B-glossary-ta}

- **多世界解釈**（many-worlds interpretation）　要請1・4・5 だけを基本法則とし、測定装置と観測者を含む宇宙全体の状態ベクトルが、例外なく要請4 に従うとする立場。要請3 は置かず、要請2 は導かれるべきものとする。エヴェレット解釈ともいう。→ 定義\ref{def:15-everett}。
- **黙って計算せよ**（Shut up and calculate!）　コペンハーゲン解釈の標語として紹介されることの多い言葉。ファインマンの言葉として広まっているが、書いたのはマーミンである。要請1〜5 で計算し、それが何を意味するかを問うこと自体を控える態度を指す。コペンハーゲン解釈の共通の核は積極的な主張 (i)〜(v) を含むので、この態度と同じではない。→ 第\ref{sec:14-variants}節の「「黙って計算せよ」」。
- **単体**（simplex）　頂点の混合として内部の点を表す方法がつねに一通りである図形（線分、三角形、四面体など）。古典的な確率分布の全体は単体をなす。→ 第\ref{sec:01-probability}節、例\ref{ex:01-simplex}。
- **逐次測定**（sequential measurement）　ある測定の特定の出口から出た系を次の測定に入れる、という測定の並べ方。→ 第\ref{sec:02-sg-sequence}節。
- **知識均衡原理**（knowledge balance principle）　系についての知識が最大のとき、知っている情報の量と、知らない情報の量は等しい、というトイモデルの原理。→ 定義\ref{def:09-knowledge-balance}。
- **超決定論**（superdeterminism）　測定の設定の選択と隠れた変数 $\lambda$ が相関している、として (I) 測定の独立性を捨てる立場。→ 表\ref{tbl:07-exits}、第\ref{sec:16-others}節。
- **超高密度符号**（superdense coding）　あらかじめ共有したエンタングルメントを使って、量子ビット 1 個を送ることで古典 2 ビットを伝える方法。→ 第\ref{sec:10-entanglement-resource}節。
- **直交**（orthogonal）　二つのベクトルの内積が 0 であること。→ 第\ref{sec:03-state-vector}節。
- **ツィレルソン限界**（Tsirelson bound）　量子力学で実現できる CHSH 量の上限 $\abs{S}\le2\sqrt2$。→ 定理\ref{thm:07-tsirelson}。
- **デコヒーレンス**（decoherence）　系が環境と相互作用してエンタングルすることによって、系の縮約密度演算子の、ある特定の基底でのコヒーレンス（非対角成分）が、実際上 0 とみなせるほど小さくなる過程。「ディコヒーレンス」と書く文献もある。→ 定義\ref{def:13-decoherence}。
- **デコヒーレンス因子**（decoherence factor）　系の二つの状態に対応する環境の状態の内積 $r(t)=\braket{E_1(t)}{E_0(t)}$。系の縮約密度行列の非対角成分に掛かり、その絶対値が 0 に近いほどコヒーレンスが失われている。→ 第\ref{sec:13-model}節、式\eqref{eq:13-r}。
- **デコヒーレンス時間**（decoherence time）　コヒーレンスが目に見えて減るまでの時間の目安。$\tau_{\mathrm D}$ と書く。→ 第\ref{sec:13-model}節、第\ref{sec:13-timescales}節。
- **テンソル積**（tensor product）　二つのベクトル（または演算子、ヒルベルト空間）から、複合系のベクトル（演算子、ヒルベルト空間）を作る演算 $\otimes$。次元は積になる。成分で書いたものをクロネッカー積（Kronecker product）という。→ 第\ref{sec:06-tensor}節、要請\ref{post:5}、定義\ref{def:A-tensor}。
- **トイモデル**（toy model）　スペッケンズの模型。4 つの存在的状態を持つ系に知識均衡原理を課すと、量子ビットの多くの性質（混合の非一意性、複製不可能性、干渉に似た現象など）が再現される。ベルの不等式の破れと文脈依存性は再現できない。→ 第\ref{sec:09-toy}節。
- **統計的状態**（statistical state）　古典力学で、系の状態を相空間上の確率密度 $\mu(q,p)$ で表したもの。→ 定義\ref{def:01-statistical-state}。
- **同時固有状態**（simultaneous eigenstate）　二つの物理量の両方の固有状態である状態。→ 第\ref{sec:04-observable}節、定理\ref{thm:04-commuting}。
- **同時分布**（joint distribution）　二つの測定結果の組 $(a,b)$ が出る確率 $\Pr(a,b)$。→ 定義\ref{def:01-joint}。
- **同変性**（equivariance）　ボーム力学で、粒子の位置の分布がある時刻に $\abs\psi^2$ であれば、その後のすべての時刻でも $\abs\psi^2$ である、という性質。→ 定理\ref{thm:15-equivariance}。
- **独立**（independent）　すべての $a$, $b$ について $\Pr(a,b)=\Pr(a)\Pr(b)$ が成り立つこと。→ 定義\ref{def:01-joint}。
- **凸集合**（convex set）　集合の任意の二点の重み付き平均が、また集合に入っているような集合。他の二つの異なる点の重み付き平均として書けない点を端点（extreme point）という。→ 第\ref{sec:10-gpt}節。
- **ド・ブロイ波長**（de Broglie wavelength）　運動量 $p$ の粒子に対応する波長 $\lambda=h/p$。→ 式\eqref{eq:04-de-broglie}、例\ref{ex:04-de-broglie}。
- **トレース**（trace）　行列の対角成分の和 $\Tr A$。基底の選び方によらない。→ 式\eqref{eq:05-trace}、第\ref{sec:05-density}節。

### な行 {#sec:B-glossary-na}

- **内積**（inner product）　二つの複素ベクトルから一つの複素数を作る演算。ブラとケットを使って $\braket{\phi}{\psi}$ と書く。→ 式\eqref{eq:03-inner}、定義\ref{def:A-inner}。
- **二重スリット**（double slit）　2 本の細いすき間（スリット）を開けた板。波や粒子を当てると、その先のスクリーンに干渉縞が現れる。→ 干渉縞、第\ref{sec:02-double-slit}節。
- **認識的状態**（epistemic state）　ある準備のもとで系がどの存在的状態にあるかについての知識を表す、存在的状態の上の確率分布。→ 定義\ref{def:09-ontic-epistemic}。
- **抜け穴**（loophole）　ベル実験が理想からずれることによって、局所的な隠れた変数理論でも不等式の破れを再現できてしまう可能性。検出の抜け穴、局所性の抜け穴、選択の自由の抜け穴、記憶の抜け穴がある。→ 表\ref{tbl:07-loopholes}。
- **ノルム**（norm）　ベクトルの長さ $\norm{\psi}=\sqrt{\braket{\psi}{\psi}}$。成分を並べた数ベクトル $\vb u$ については $\norm{\vb u}=\sqrt{(\vb u,\vb u)}$ と書く（$(\vb u,\vb v)$ は数ベクトルの内積）。→ 第\ref{sec:03-state-vector}節。

### は行 {#sec:B-glossary-ha}

- **配位空間**（configuration space）　すべての粒子の位置の組 $(\vb x_1,\ldots,\vb x_N)$ の空間。$N$ 個の粒子の波動関数は、3 次元空間ではなく、$3N$ 次元の配位空間の上の関数である。→ 第\ref{sec:15-bohm}節の「多粒子への一般化」（式\eqref{eq:15-guidance-n}の前）。
- **ハイゼンベルク切断**（Heisenberg cut）　系・装置・観測者からなる連鎖を、状態ベクトルで記述して要請4・5 に従って発展させる部分と、結果を出力するものとして扱い要請2・3 を適用する部分とに分けたときの、二つの部分の境界。単に「切断」ともいう。他の本では「ハイゼンベルクカット」とも呼ばれる。→ 定義\ref{def:11-cut}、第\ref{sec:14-cut}節。
- **パイロット波理論**（pilot-wave theory）　ボーム力学の別名。ド・ブロイ–ボーム理論ともいう。→ ボーム力学。
- **パウリ行列**（Pauli matrices）　量子ビットの 3 つのエルミート行列 $\hat{\sigma}_x$, $\hat{\sigma}_y$, $\hat{\sigma}_z$。スピン 1/2 のスピンの各成分を単位 $\hbar/2$ で表す。→ 式\eqref{eq:04-pauli}。
- **波束の収縮**　状態の収縮の別名。「波動関数の崩壊」ともいう。本書では「状態の収縮」を使う。→ 状態の収縮。
- **波動関数**（wave function）　状態 $\ket{\psi}$ を位置の固有状態で展開したときの成分 $\psi(x)$。$\abs{\psi(x)}^2$ が位置の確率密度を与える。→ 第\ref{sec:04-position-momentum}節。
- **ハミルトニアン**（Hamiltonian）　古典力学では、正準方程式に現れる関数 $H(q,p)$。量子力学では、エネルギーを表すエルミート演算子 $\hat{H}$ で、シュレーディンガー方程式に現れる。→ 第\ref{sec:01-state}節、要請\ref{post:4}。
- **パラメータ独立性**（parameter independence）　$\lambda$ と両方の設定を与えたとき、アリスの結果の確率がボブの設定によらないこと。(L) はこれと結果独立性に分けられる。→ 第\ref{sec:07-implications}節。
- **反可換**（anticommuting）　二つの演算子の積の順序を入れ替えると符号が変わること（$\hat{A}\hat{B}=-\hat{B}\hat{A}$）。異なるパウリ行列は反可換である。→ 第\ref{sec:08-mermin-square}節。
- **半正定値**（positive semidefinite）　エルミート演算子 $\hat{M}$ が、すべてのベクトル $\ket{v}$ について $\bra{v}\hat{M}\ket{v}\ge0$ を満たすこと。$\hat{M}\ge0$ と書く。→ 定義\ref{def:05-positive}。
- **ビームスプリッター**（beam splitter）　光の一部を透過させ、残りを反射する鏡。BS と略す。本書では透過と反射の割合が 1:1 のものを使う。→ 第\ref{sec:02-mz}節。
- **非可換**（noncommuting）　二つの演算子の交換子が 0 でないこと。→ 可換。
- **非局所性**（nonlocality）　本書では二つの使い方がある。(1) 相関の性質。本書はこれを必ず「ベル非局所性」と書く（→ ベル非局所性）。(2) 理論の性質。局所性 (L) を満たさないこと、すなわち、手元の結果（またはその確率）が、遠方の設定や結果に依存することをいう。ボーム力学では、エンタングルした状態にある粒子 1 の速度が、どれほど遠く離れていても、粒子 2 のその瞬間の実際の位置に依存する。客観的収縮理論では、収縮が遠方の系の状態を瞬時に変える。どちらの理論でも、信号は送れない。→ 局所性、第\ref{sec:15-bohm}節と第\ref{sec:15-collapse}節の「(d) 不可能性定理への応じ方」。
- **非選択的測定**（nonselective measurement）　測定は行うが結果を見ない（結果で選り分けない）場合の状態の更新。測定した基底についての非対角成分が消える。→ 式\eqref{eq:05-nonselective}。
- **ビット**（bit）　情報の量の単位。「二つの候補のどちらであるか」という問いの答えに相当する情報の量が 1 ビットである。→ 定義\ref{def:01-bit}。
- **非文脈性**（noncontextuality）　物理量に割り当てる値が、その物理量をどの文脈で測るかによらないこと。値の割り当ての条件 (V3) である。→ 非文脈的な値の割り当て、文脈依存性。
- **非文脈的な値の割り当て**（noncontextual value assignment）　条件 (V1)〜(V3) を満たす値の割り当て。(V3) の非文脈性（noncontextuality）は、割り当てる値が、その物理量をどの文脈で測るかによらないことをいう。→ 第\ref{sec:08-question}節。
- **標準基底**（standard basis）　量子ビットの基底 $\{\ket0,\ket1\}$。スピン 1/2 では $z$ 方向の上向きと下向きの状態にあたる。→ 第\ref{sec:03-state-vector}節。
- **標準的な量子力学の予言**　要請1〜5 を使い、切断を、問題の測定に関わる系をすべて含むところまで観測者の側に置いて計算した予言。→ 第\ref{sec:14-responses}節。
- **標準偏差**（standard deviation）　測定値のばらつきの幅を表す量 $\Delta A$。分散 $(\Delta A)^2=\expval{\hat{A}^2}-\expval{\hat{A}}^2$ の平方根である。→ 第\ref{sec:04-general-postulates}節、式\eqref{eq:04-variance}。
- **ヒルベルト空間**（Hilbert space）　内積が定義された複素ベクトル空間。記号は $\mathcal{H}$、次元は $d$。本書ではほぼ有限次元の場合を扱う。→ 第\ref{sec:03-state-vector}節。
- **フォン・ノイマンエントロピー**（von Neumann entropy）　密度演算子 $\hat{\rho}$ の混ざり具合を表す量 $S(\hat{\rho})=-\Tr(\hat{\rho}\log\hat{\rho})$。純粋状態で 0 になる。→ 定義\ref{def:10-von-neumann}。
- **フォン・ノイマン連鎖**（von Neumann chain）　系から装置へ、装置から次の装置へと、前測定によって相関が順に写されていく列。単に「連鎖」ともいう。→ 第\ref{sec:11-chain}節。
- **不確定性関係**（uncertainty relation）　両立しない物理量の標準偏差の積（など）に下限があることを表す不等式。同じ状態を多数準備して別々に測ったときのばらつきについての主張であり、準備の不確定性関係とも呼ぶ。歴史的名称は「不確定性原理」。測定の誤差と擾乱の関係は別の主張である（第\ref{sec:11-error-disturbance}節）。→ 定理\ref{thm:04-robertson}、第\ref{sec:04-uncertainty}節。
- **不確定性原理**（uncertainty principle）　ハイゼンベルクが 1927 年に、思考実験に基づく半定量的な議論として提出した主張の歴史的な名前。本書では、証明できる不等式を不確定性関係と呼ぶ。→ 不確定性関係、第\ref{sec:04-uncertainty}節。
- **不可能性定理**（no-go theorem）　ある種の「古典的な説明」が量子力学の予言を再現できないことを示す定理。ベルの定理、コッヘン–シュペッカーの定理、PBR 定理など。→ 第\ref{sec:00-map}節。
- **ブッシュの定理**（Busch's theorem）　効果に確率を割り当てる関数が、非負性、規格化、加法性を満たすなら、その関数はある密度演算子 $\hat\rho$ を使って $\Tr(\hat\rho\hat E)$ と書ける、という定理。グリーソンの定理と違い、2 次元でも成り立つ。→ 定理\ref{thm:11-busch}。
- **複合系**（composite system）　二つ以上の系を合わせて一つの系とみなしたもの。量子力学では、ヒルベルト空間は各部分系のヒルベルト空間のテンソル積になる（要請5）。→ 第\ref{sec:01-composite}節、要請\ref{post:5}。
- **複製不可能定理**（no-cloning theorem）　未知の量子状態を、元の系を残したままもう一つ作る装置（複製装置）は存在しない、という定理。直交しない異なる状態を両方とも複製することはできない。→ 定理\ref{thm:10-no-cloning}。
- **物理量**（physical quantity, observable）　古典力学では、相空間上の実数値関数 $A(q,p)$。量子力学では、エルミート演算子 $\hat{A}$ で表され、固有値が測定値の候補、固有ベクトルが「その値が確実に得られる状態」を与える。「可観測量」「オブザーバブル」「観測量」とも呼ばれるが、本書では使わない。→ 定義\ref{def:01-classical-observable}、定義\ref{def:04-observable}。
- **部分空間**（subspace）　線形結合をとってもその中から出ないベクトルの集まり。→ 第\ref{sec:11-von-neumann}節、第\ref{sec:A-vector-space}節。
- **部分系**（subsystem）　複合系を構成するそれぞれの系。→ 第\ref{sec:01-composite}節。
- **部分トレース**（partial trace）　複合系の演算子から、部分系 $\mathrm{B}$ の添字についてだけトレースをとって、$\mathrm{A}$ の演算子を作る操作 $\Tr_{\mathrm{B}}$。→ 定義\ref{def:06-partial-trace}。
- **ブラ**（bra）　ケット $\ket{u}$ の各成分の複素共役をとって横に並べた行ベクトル $\bra{u}$。→ 第\ref{sec:03-state-vector}節。
- **フラウヒガー–レナーの議論**（Frauchiger–Renner argument）　ウィグナーの友人を二組に拡張した思考実験で、(Q) 量子力学の普遍的な適用、(C) 整合性、(S) 単一の結果の三つの仮定から矛盾を導く議論。→ 第\ref{sec:16-fr}節。
- **ブロッホ球**（Bloch sphere）　量子ビットの純粋状態を、単位ベクトル $\vb{n}$ の指す点として表す球面。混合状態は球の内部の点（ブロッホベクトル $\vb{r}$）で表される。→ 第\ref{sec:03-bloch}節、第\ref{sec:05-bloch-ball}節。
- **ブロッホベクトル**（Bloch vector）　量子ビットの密度演算子を $\hat{\rho}=\tfrac12(\hat{I}+\vb{r}\cdot\hat{\vb{\sigma}})$ と書いたときの実ベクトル $\vb{r}$。$\abs{\vb{r}}=1$ が純粋状態、$\abs{\vb{r}}<1$ が混合状態である。→ 式\eqref{eq:05-bloch-rho}。
- **分岐**（branch）　宇宙全体の状態ベクトルを、デコヒーレンスによって互いに干渉しなくなった成分の和に分解したときの、一つ一つの成分。世界ともいう。基本法則から導かれる近似的な（創発的な）構造である。→ 第\ref{sec:15-everett-world}節。
- **文脈**（context）　互いに可換な物理量の組で、一回の測定で一緒に測られるもの。ある物理量 $\hat A$ の文脈とは、$\hat A$ を含むそのような組のことである。→ 定義\ref{def:08-context}。
- **文脈依存性**（contextuality）　物理量の測定結果を、その物理量の文脈によらない値の開示として説明することができない、という量子力学の性質。「状況依存性」とも呼ばれる。スペッケンズは、「操作的に区別できない手続きは、隠れた変数の模型でも同じように表される」という形で非文脈性を定義し直し、準備の手続きにも適用できるようにした。これを一般化された文脈依存性という。→ 定義\ref{def:08-contextuality}、第\ref{sec:08-experiments}節のコラム「有限精度の問題と一般化された文脈依存性」。
- **分離可能な状態**（separable state）　積状態の密度演算子の、確率による混合として書ける複合系の状態。古典的な相関しか持たない。C4 の「分離可能性」とは別の概念である。→ 定義\ref{def:06-separable}。
- **別の理論**　予言そのものが標準的な量子力学と異なる理論。本書の定義では解釈に含めない。客観的収縮理論がその例である。→ 第\ref{sec:00-three-layers}節、第\ref{sec:15-overview}節。
- **ベル実験**（Bell test）　ベルの不等式を検証する実験。→ 第\ref{sec:07-experiments}節。
- **ベル状態**（Bell states）　2 量子ビットの 4 つの状態 $\ket{\Phi^\pm}=(\ket{00}\pm\ket{11})/\sqrt2$, $\ket{\Psi^\pm}=(\ket{01}\pm\ket{10})/\sqrt2$。最大にエンタングルした状態であり、2 量子ビットの正規直交基底（ベル基底）をなす。→ 式\eqref{eq:06-bell-states}。
- **ヘルストロム限界**（Helstrom bound）　二つの状態のどちらが準備されたかを 1 回の測定で当てるときの、正答率の上限。→ 第\ref{sec:10-qubit-vs-bit}節。
- **ベルの定理**（Bell's theorem）　(L) と (I) を満たすいかなる理論も、量子力学の予言（一重項状態の相関）を再現できない、という定理。→ 定理\ref{thm:07-chsh}（不等式）、第\ref{sec:07-quantum}節（量子力学の予言による破れ）。仮定と結論は第\ref{sec:07-summary}節の表にまとめてある。
- **ベルの不等式**（Bell inequality）　二つの使い方がある。(1) 局所的な隠れた変数理論が満たさなければならない、相関についての不等式の総称。本書では、その一つである CHSH 不等式を使う（定理\ref{thm:07-chsh}）。(2) ベルが 1964 年に示した、3 つの方向で書かれた元の不等式。同じ方向での完全な反相関を前提にして、CHSH 不等式の一方の向きを書き直したものにあたる（第\ref{sec:07-quantum}節の末尾）。
- **ベル非局所性**（Bell nonlocality）　(L) と (I) を満たす隠れた変数による形（式\eqref{eq:07-lhv}）に書けない相関（ベル非局所的な相関）の性質。CHSH 不等式を破る相関はベル非局所的である。その相関がどんな仕組みで生じるかについては何も述べない語であり、信号を送れることも意味しない。単に「非局所性」と言うと「遠方に信号や影響が伝わる」という意味にも読めるので、本書では、相関の性質を指すときは必ず「ベル非局所性」と書く。→ 第\ref{sec:07-implications}節。非局所性の項も見よ。
- **偏光**（polarization）　光の波が進行方向に垂直な面内で振動する、その振動の向き。→ 第\ref{sec:02-mz}節。
- **ボーム力学**（Bohmian mechanics）　状態ベクトル（波動関数）に加えて、粒子がいつも確定した位置を持つとし、その位置が波動関数から決まる速度で動くとする立場。標準的な量子力学と同じ予言を与える。パイロット波理論、ド・ブロイ–ボーム理論とも呼ばれる。→ 定義\ref{def:15-bohm}。
- **ボックスワールド**（boxworld）　正方形の系（gbit）を複数合わせた理論。2 つの gbit の結合系として、PR 箱に相当する状態が許される。→ 第\ref{sec:10-gpt}節の「ボックスワールドと PR 箱」。gbit の項（英字）も見よ。
- **ボルンの規則**（Born rule）　測定結果の確率を、状態ベクトルの成分（確率振幅）の絶対値の 2 乗で与える規則（要請2）。他の本では「ボルン則」とも呼ばれる。→ 要請\ref{post:2}、要請\ref{post:2-general}。
- **ホレボ限界**（Holevo bound）　一般の測定（第\ref{ch:11}章の POVM。結果の候補が 3 つ以上あってもよい）を許しても、$n$ 個の量子ビットから取り出せる古典的な情報は $n$ ビットを超えない、という限界。量子ビット 1 個なら 1 ビット以下である。→ 第\ref{sec:10-qubit-vs-bit}節。

### ま行 {#sec:B-glossary-ma}

- **マーミン–ペレスの魔方陣**（Mermin–Peres magic square）　2 量子ビットの 9 つの物理量を 3 行 3 列に並べた配置。各行・各列の 3 つは互いに可換だが、非文脈的な値を割り当てると矛盾する。→ 定理\ref{thm:08-square}。
- **前測定**（premeasurement）　系の状態と装置の指針の状態の間に相関を作るユニタリな相互作用。結果が一つ得られる段階をまだ含まない。→ 第\ref{sec:11-von-neumann}節、式\eqref{eq:11-premeasurement}。
- **マッハ–ツェンダー干渉計**（Mach–Zehnder interferometer）　1 枚目のビームスプリッターで分けた 2 本の経路を、2 枚目のビームスプリッターで再び出会わせる装置。MZ 干渉計と略す。→ 第\ref{sec:02-mz}節。
- **見かけの混合**（improper mixture）　全体が純粋状態にあり、系が他の系とエンタングルしていて、全体の状態の部分トレースとして密度演算子が得られる場合の混合状態。真の混合と密度演算子は同じでありうるが、「本当はどれか一つの状態にある」とは読めない。→ 定義\ref{def:06-improper}。
- **三つ組（観測問題の）**　観測問題を構成する三つの主張 M1・M2・M3 のこと。モードリンによる定式化に基づく。どれを捨てるか、あるいは問い直すかで解釈を分類する。→ 第\ref{sec:12-statement}節、表\ref{tbl:12-exits}。
- **密度演算子**（density operator）　アンサンブル $\{p_k,\ket{\psi_k}\}$ に対して $\hat{\rho}=\sum_kp_k\ketbra{\psi_k}{\psi_k}$ で定義される演算子。あらゆる測定の結果の確率を $\Tr(\hat{\rho}\hat{P})$ の形で与える。エルミートで、トレースが 1 で、半正定値である。行列表示を密度行列（density matrix）という。→ 定義\ref{def:05-density}。
- **無矛盾歴史**（consistent histories）　測定に特別な役割を与えず、系の性質が時刻を追ってどう移り変わったかという「歴史」の族に確率を割り当てる方法。異なる歴史の間の干渉が 0 であるという整合条件を満たす族（無矛盾な族）にだけ、確率を割り当てる。→ 第\ref{sec:16-others}節。
- **明瞭度**（visibility）　干渉縞の見えやすさを表す量。（最大値－最小値）/（最大値＋最小値）で定義する。量子ビットの密度行列の非対角成分 $\rho_{01}$ を使うと $V=2\abs{\rho_{01}}$ に等しい。→ 第\ref{sec:05-density}節、式\eqref{eq:11-visibility}。
- **モノガミー（エンタングルメントの）**（monogamy）　A と B が最大にエンタングルしていると、どちらも第三の系 C とはエンタングルできない、という性質。→ 第\ref{sec:10-entropy}節。

### や行 {#sec:B-glossary-ya}

- **誘導方程式**（guiding equation）　ボーム力学で、粒子の実際の位置 $Q(t)$ の速度を波動関数から定める方程式。→ 定義\ref{def:15-bohm}、式\eqref{eq:15-guidance}（導出は第\ref{sec:15-guidance}節）。
- **ユニタリ演算子**（unitary operator）　$\hat{U}^\dagger\hat{U}=\hat{I}$ を満たす演算子 $\hat{U}$。内積とノルムを保つ。→ 第\ref{sec:03-unitary}節。
- **ユニタリ時間発展**（unitary evolution）　孤立した系の状態ベクトルが、ユニタリ演算子によって $\ket{\psi}\to\hat{U}\ket{\psi}$ と変化すること（要請4）。線形・決定論的・可逆である。→ 要請\ref{post:4}。
- **要請**（postulate）　量子力学の基本的な規則。本書では 5 つを導入する（一覧は第\ref{sec:B-labels}節）。→ 第\ref{sec:00-three-layers}節、要請\ref{post:1}。
- **予言の上での完全性**　同じ状態ベクトルに準備された系の集まりについて、それより精密な予言を与える変数を立てる必要はない、という意味の完全性。EPR の意味の完全性や M1 より弱い。→ 第\ref{sec:14-core}節。
- **弱い測定**（weak measurement）　指針状態どうしの重なりが大きく、1 回では結果からわずかな情報しか得られない代わりに、系の状態をわずかしか変えない測定。→ 第\ref{sec:11-general}節、例\ref{ex:11-weak}。

### ら行 {#sec:B-glossary-ra}

- **リウヴィル方程式**（Liouville equation）　古典力学の統計的状態 $\mu(q,p,t)$ の時間発展を定める方程式。→ 第\ref{sec:01-probability}節。
- **理想的な測定相互作用**　系の基底 $\{\ket{a_j}\}$ の各状態を保ったまま、装置を準備完了状態 $\ket{M_{\mathrm r}}$ から対応する指針状態 $\ket{M_j}$ へ移す、系と装置のユニタリ演算子。→ 定義\ref{def:11-good-measurement}。
- **量子鍵配送**（quantum key distribution）　離れた二人が、盗聴されていないことを物理法則で保証しながら、秘密の乱数列（鍵）を共有する方法。→ 第\ref{sec:07-experiments}節、第\ref{sec:10-no-cloning}節。
- **量子消去**（quantum eraser）　経路の記録を、経路の情報が得られない基底で読み、その結果で回を選り分けることによって、干渉縞を条件付きで取り戻す操作。記録を物理的に消し去るわけではない。→ 第\ref{sec:02-mz}節、第\ref{sec:11-which-path}節。
- **量子状態**（quantum state）　量子力学での系の状態。純粋状態は状態ベクトル $\ket\psi$ で、混合状態を含む一般の状態は密度演算子 $\hat\rho$ で表す。第\ref{ch:09}章で「量子状態は実在か知識か」と問うときは、純粋状態 $\ket\psi$ を指す。→ 状態、状態ベクトル、密度演算子。
- **量子ダーウィニズム**（quantum Darwinism）　環境が系の情報（指針状態についての情報）を多数の断片に重複して記録することによって、多くの観測者が系を乱さずに同じ答えを得られる、という考え。古典的な世界の「客観性」を説明しようとする。→ 第\ref{sec:13-darwinism}節。
- **量子テレポーテーション**（quantum teleportation）　あらかじめ共有したエンタングルメントと古典 2 ビットの通信を使って、量子ビット 1 個の状態を送る方法。→ 第\ref{sec:10-entanglement-resource}節。
- **量子ビット**（qubit）　ヒルベルト空間の次元が 2 の系。干渉計の中の光子の経路や、スピン 1/2 がその例である。他の本では「キュービット」とも書かれる。→ 第\ref{sec:03-state-vector}節。
- **量子平衡仮説**（quantum equilibrium hypothesis）　ボーム力学で、同じように準備された多数の系の粒子の初期位置が、確率密度 $\abs{\psi}^2$ に従って分布している、という仮説。→ 定義\ref{def:15-bohm}、第\ref{sec:15-equivariance}節。
- **量子ベイズ主義**　QBism の日本語名。→ QBism（英字の項）。
- **量子ポテンシャル**（quantum potential）　誘導方程式を 2 階の運動方程式の形に書き直したとき、通常のポテンシャルに加わる、波動関数の絶対値 $R$ から決まる項 $-(\hbar^2/2m)\,\partial_x^2R/R$。ボームによる名前である。→ 第\ref{sec:15-bohm}節のコラム「量子ポテンシャル」。
- **量子もつれ**　エンタングルメントの別名。本書では「エンタングルメント」を使う。→ エンタングルメント。
- **両立する（物理量が）**（compatible）　同時に測定でき、測定値の同時確率分布が順序によらずに定まる物理量の組をいう。対応する演算子が可換であることと同値である。そうでない組を両立しない（incompatible）物理量という。→ 第\ref{sec:04-commutator}節。
- **連鎖**（chain）　フォン・ノイマン連鎖を略した言い方。→ フォン・ノイマン連鎖。
- **連続の方程式**（continuity equation）　確率密度の時間変化が、確率の流れの出入りに等しいことを表す式。確率の合計が保たれることを局所的に述べる。→ 第\ref{sec:15-guidance}節、式\eqref{eq:15-continuity}。

### 英字・ギリシャ文字で始まる語 {#sec:B-glossary-latin}

- **BB84**（BB84）　ベネットとブラサールが 1984 年に提案した量子鍵配送の方式。→ 第\ref{sec:10-no-cloning}節。
- **CHSH ゲーム**（CHSH game）　連絡をとれない二人が、それぞれ受け取った問題（0 か 1）に答え、決められた条件を満たせば勝ちとするゲーム。勝率は、古典的な作戦では 75% 以下、エンタングルメントを使うと約 85.4% まで上がる。→ 第\ref{sec:07-game}節。
- **CHSH 不等式**（CHSH inequality）　局所的な隠れた変数理論が必ず満たす不等式 $\abs{S}\le2$。$S$ は 4 通りの設定の組の相関から作る CHSH 量である。ベルの不等式の一つの形。→ 定理\ref{thm:07-chsh}。
- **CHSH 量**（CHSH quantity）　設定の 4 つの組合せについての相関から作る量 $S=E(0,0)+E(0,1)+E(1,0)-E(1,1)$。→ 式\eqref{eq:07-S}、CHSH 不等式。
- **CSL**（シーエスエル、continuous spontaneous localization、連続的な自発的局在化）　GRW 理論の不連続な局在化を連続的な確率過程に置き換え、同種粒子にも適用できるようにした客観的収縮理論の模型。→ 第\ref{sec:15-collapse}節の「(a) 連続的な版と、重力に関係づける版」。
- **EPR の議論**（EPR argument）　アインシュタイン、ポドルスキー、ローゼンが 1935 年に提出した、「完全な反相関と局所性を認めるなら、量子力学による記述は不完全である」という論証。EPR は、系をまったく乱すことなく、ある物理量の値を確実に（確率 1 で）予言できるならば、その物理量に対応する物理的実在の要素（element of physical reality）が存在する、という基準を使った。実在の要素とは、測定の前から系の側に備わっていて、測定結果を決めている何かのことである。→ 第\ref{sec:07-epr}節。
- **gbit**（ジービット、gbit）　状態の集合が正方形になる架空の系（一般化されたビット）。→ 第\ref{sec:10-gpt}節。ボックスワールドの項も見よ。
- **GHZ 状態**（GHZ state）　3 量子ビットの状態 $(\ket{000}+\ket{111})/\sqrt2$。局所的な値の割り当てとの矛盾が、不等式（統計）ではなく、確率 1 の予言どうしの矛盾として現れる。→ 式\eqref{eq:08-ghz}、第\ref{sec:08-ghz}節。
- **GRW 理論**（ジーアールダブリュー、GRW theory）　ギラルディ、リミニ、ウェーバーが提案した客観的収縮理論。各粒子が、過去の経緯に関係なく、短い時間 $\dd t$ の間に確率 $\lambda_{\mathrm{GRW}}\,\dd t$ で、幅 $r_{\mathrm C}$ のガウス関数を波動関数に掛ける局在化を受ける（率 $\lambda_{\mathrm{GRW}}$ のポアソン過程）。→ 定義\ref{def:15-grw}。
- **PBR 定理**（PBR theorem）　仮定 (O) と (PI) を満たす存在論的モデルが量子力学の予言を再現するならば、そのモデルは ψ存在的である、という定理。ピュージー、バレット、ルドルフによる。→ 定理\ref{thm:09-pbr}。
- **POVM**（ピーオーブイエム、positive operator-valued measure、正作用素値測度）　測定演算子から作った半正定値の演算子 $\hat E_m=\hat M_m^\dagger\hat M_m$ の組。合計が $\hat I$ になり、確率 $\Pr(m)=\Tr(\hat\rho\hat E_m)$ を与える。測定後の状態は与えない。→ 定義\ref{def:11-povm}。
- **PR 箱**（PR box）　信号不可能性を満たしながら CHSH 量が最大値 4 に達する、仮想的な装置。量子力学では実現できない。→ 式\eqref{eq:07-pr}、第\ref{sec:07-beyond}節。
- **QBism**（キュービズム）　量子状態は行為者の信念を表し、確率はすべて主観的確率であり、測定結果はその行為者の経験である、とする立場。フックス、シャック、マーミンらが発展させた。名前は Quantum Bayesianism（量子ベイズ主義）に由来する。→ 第\ref{sec:16-qbism}節。
- **ψ存在的**（ψ-ontic）　存在論的モデルで、異なる純粋状態の分布がどの組についても重ならないこと。存在的状態が決まれば量子状態が一つに決まる。ψ存在的なモデルは、ψ完全と ψ補完の二つの型に分かれる（→ ψ完全・ψ補完）。→ 定義\ref{def:09-psi-ontic}。
- **ψ完全・ψ補完**（ψ-complete, ψ-supplemented）　ψ存在的なモデルの二つの型。存在的状態が量子状態そのものであり、それ以外に何もないモデルを ψ完全という。存在的状態が量子状態に加えて別の変数を含むモデルを ψ補完という（代表例はボーム力学）。→ 第\ref{sec:09-ontological}節。
- **ψ認識的**（ψ-epistemic）　存在論的モデルで、分布が重なる異なる純粋状態の組が少なくとも一つあること（狭い意味）。「量子状態は知識・信念・情報を表す」という立場全般を指す広い意味でも使われる。→ 定義\ref{def:09-psi-ontic}、第\ref{sec:09-implications}節。

## 人名の表記 {#sec:B-names}

本文に現れる人名を、カタカナ表記の五十音順に並べ、原綴と、その人名が主に登場する章を示す。原綴は、本文がその人名に添えているものである。並べ方の約束は用語集（第\ref{sec:B-glossary}節）と同じで、「ヴ」は「ウ」の位置に置く。「主に登場する章」には、登場する回数の多い章を 3 つまで挙げる。ベルの不等式、ボルンの規則のように、人名を含む用語として現れる場合も数えている。日本人の著者は、本文で漢字で書いているので、ここには挙げない。

### 人名の一覧 {#sec:B-names-list}

人名は、ア行（表\ref{tbl:B-names-a}）、カ行（表\ref{tbl:B-names-ka}）、サ行（表\ref{tbl:B-names-sa}）、タ行とナ行（表\ref{tbl:B-names-ta}）、ハ行（表\ref{tbl:B-names-ha}）、マ行とヤ行（表\ref{tbl:B-names-ma}）、ラ行とワ行（表\ref{tbl:B-names-ra}）の表に分けてある。

同じカタカナ表記で別の人物を指す場合が六つある。表では、原綴の名の頭文字で区別する。頭文字も同じバレットだけは、名を書いて区別する。

- ゴールドスタイン：第\ref{ch:01}章のゴールドスタイン（H. Goldstein）は解析力学の教科書の著者、第\ref{ch:07}・\ref{ch:15}章のゴールドスタイン（S. Goldstein）はボーム力学の研究者である。
- シュミット：第\ref{ch:09}・\ref{ch:14}・\ref{ch:16}章のシュミット（D. Schmid）は現代の研究者である。シュミット分解のシュミット（E. Schmidt）は別の人物である（表\ref{tbl:B-names-eponyms}）。
- デュル：第\ref{ch:14}章のデュル（S. Dürr）は原子干渉計の実験を行った人物、第\ref{ch:15}章のデュル（D. Dürr）はボーム力学の研究者である。
- バレット：第\ref{ch:01}・\ref{ch:09}・\ref{ch:10}章のバレット（J. Barrett）は、PBR 定理の著者の一人で、一般確率論の研究者でもあるジョナサン・バレット（Jonathan Barrett）である。第\ref{ch:15}章の文献案内のバレット（J. A. Barrett）は、エヴェレットの定式化についての事典項目の著者ジェフリー・バレット（Jeffrey A. Barrett）である。
- ハワード：第\ref{ch:08}章のハワード（M. Howard）は文脈依存性と量子計算の関係を示した人物、第\ref{ch:01}・\ref{ch:14}章のハワード（D. Howard）は歴史家である。
- ホロデツキ：第\ref{ch:06}章のホロデツキ（R. Horodecki）と第\ref{ch:10}章のホロデツキ（M. Horodecki）は別の人物である。

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| アイヴァノヴィッチ | I. D. Ivanovic | 第\ref{ch:11}章 |
| アインシュタイン | A. Einstein | 第\ref{ch:06}・\ref{ch:07}・\ref{ch:09}章 |
| アスペ | A. Aspect | 第\ref{ch:07}章 |
| アドラー | S. L. Adler | 第\ref{ch:13}・\ref{ch:15}章 |
| アドラム | E. Adlam | 第\ref{ch:16}章 |
| アナンサスワーミー | A. Ananthaswamy | 付録\ref{ch:C} |
| アハラノフ | Y. Aharonov | 第\ref{ch:07}章 |
| アルバート | D. Z. Albert | 第\ref{ch:15}章 |
| アルント | M. Arndt | 第\ref{ch:02}・\ref{ch:04}章 |
| アロシュ | S. Haroche | 第\ref{ch:13}章 |
| アンダーソン | P. W. Anderson | 第\ref{ch:13}章 |
| イン | Y. Yīng | 第\ref{ch:14}・\ref{ch:16}章 |
| ヴァイス | G. Weihs | 第\ref{ch:07}章 |
| ヴァイドマン | L. Vaidman | 第\ref{ch:15}章 |
| ヴァレンティーニ | A. Valentini | 第\ref{ch:15}章 |
| ウィグナー | E. P. Wigner | 第\ref{ch:12}・\ref{ch:14}・\ref{ch:16}章 |
| ウィンター | A. Winter | 第\ref{ch:10}章 |
| ウーレンベック | G. E. Uhlenbeck | 第\ref{ch:02}章 |
| ウェーバー | T. Weber | 第\ref{ch:06}・\ref{ch:15}章 |
| ヴェルナー | R. F. Werner | 第\ref{ch:07}・\ref{ch:11}章 |
| ウォレス | D. Wallace | 第\ref{ch:11}・\ref{ch:15}章 |
| ウッズ | M. P. Woods | 第\ref{ch:10}章 |
| ウッターズ | W. K. Wootters | 第\ref{ch:05}・\ref{ch:10}・\ref{ch:14}章 |
| エヴェレット | H. Everett III | 第\ref{ch:15}章 |
| エステバランス | J. M. Estebaranz | 第\ref{ch:08}章 |
| エスフェルト | M. Esfeld | 第\ref{ch:12}・\ref{ch:14}章 |
| エマリー | C. Emary | 第\ref{ch:13}章 |
| エリツァー | A. C. Elitzur | 第\ref{ch:09}章 |
| エングラート | B.-G. Englert | 第\ref{ch:14}章 |
| オイラー | L. Euler | 第\ref{ch:03}章、付録\ref{ch:A} |
| オッペンハイム | J. Oppenheim | 第\ref{ch:10}章 |
| オムネス | R. Omnès | 第\ref{ch:16}章 |
: 人名の表記（ア行）。 {#tbl:B-names-a}

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| ガーグ | A. Garg | 第\ref{ch:13}章 |
| カヴァルカンティ | E. G. Cavalcanti | 第\ref{ch:16}章 |
| カターニ | L. Catani | 第\ref{ch:09}章 |
| カベロ | A. Cabello | 第\ref{ch:08}章 |
| カミレリ | K. Camilleri | 第\ref{ch:11}・\ref{ch:14}章 |
| ガルシア＝アルカイネ | G. García-Alcaine | 第\ref{ch:08}章 |
| カルレッソ | M. Carlesso | 第\ref{ch:15}章 |
| キャロル | S. M. Carroll | 第\ref{ch:15}章 |
| ギラルディ | G. C. Ghirardi | 第\ref{ch:15}章 |
| キリベッラ | G. Chiribella | 第\ref{ch:10}章 |
| キルヒマイア | G. Kirchmair | 第\ref{ch:08}章 |
| クウィアト | P. G. Kwiat | 第\ref{ch:06}章 |
| クラーク | J. Clarke | 第\ref{ch:13}章 |
| クラウザー | J. F. Clauser | 第\ref{ch:07}章 |
| グリーソン | A. M. Gleason | 第\ref{ch:08}・\ref{ch:11}章 |
| グリーンバーガー | D. M. Greenberger | 第\ref{ch:08}章 |
| グリフィス | R. B. Griffiths | 第\ref{ch:16}章 |
| クリフトン | R. Clifton | 第\ref{ch:08}章 |
| グレアム | N. Graham | 付録\ref{ch:C} |
| グレーネヴォルト | H. J. Groenewold | 第\ref{ch:04}章 |
| ケイヴス | C. M. Caves | 第\ref{ch:11}・\ref{ch:16}章 |
| ケナード | E. H. Kennard | 第\ref{ch:04}章 |
| ゲルマン | M. Gell-Mann | 第\ref{ch:16}章 |
| ゲルラッハ | W. Gerlach | 第\ref{ch:02}・\ref{ch:05}章 |
| ケント | A. Kent | 第\ref{ch:08}・\ref{ch:15}章 |
| ゴールドスタイン | H. Goldstein | 第\ref{ch:01}章 |
| ゴールドスタイン | S. Goldstein | 第\ref{ch:07}・\ref{ch:15}章 |
| コッヘン | S. Kochen | 第\ref{ch:08}・\ref{ch:09}章 |
| コルベック | R. Colbeck | 第\ref{ch:09}章 |
| コルモゴロフ | A. N. Kolmogorov | 付録\ref{ch:A} |
: 人名の表記（カ行）。 {#tbl:B-names-ka}

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| サイプ | J. E. Sipe | 第\ref{ch:13}章 |
| サクライ | J. J. Sakurai | 第\ref{ch:02}章 |
| ザンギ | N. Zanghì | 第\ref{ch:15}章 |
| シーベンス | C. T. Sebens | 第\ref{ch:15}章 |
| ジェイムズ | D. F. V. James | 第\ref{ch:05}章 |
| ジェニングス | D. Jennings | 第\ref{ch:09}章 |
| シモニー | A. Shimony | 第\ref{ch:07}・\ref{ch:08}・\ref{ch:15}章 |
| シャック | R. Schack | 第\ref{ch:16}章 |
| シャノン | C. E. Shannon | 第\ref{ch:10}章 |
| シャルム | L. K. Shalm | 第\ref{ch:07}章 |
| ジャレット | J. P. Jarrett | 第\ref{ch:07}章 |
| シューマッハ | B. Schumacher | 第\ref{ch:10}章 |
| ジュコフスキ | M. Żukowski | 第\ref{ch:07}・\ref{ch:16}章 |
| ジュスティーナ | M. Giustina | 第\ref{ch:07}章 |
| シュテルン | O. Stern | 第\ref{ch:02}・\ref{ch:05}章 |
| シュトルツ | S. Storz | 第\ref{ch:07}章 |
| シュペッカー | E. Specker | 第\ref{ch:08}・\ref{ch:09}章 |
| シュミット | D. Schmid | 第\ref{ch:09}・\ref{ch:14}・\ref{ch:16}章 |
| シュレーディンガー | E. Schrödinger | 第\ref{ch:03}・\ref{ch:12}・\ref{ch:15}章 |
| シュロスハウアー | M. Schlosshauer | 第\ref{ch:13}・\ref{ch:14}章 |
| ジョザ | R. Jozsa | 第\ref{ch:05}章 |
| ジンケルナーゲル | H. Zinkernagel | 第\ref{ch:14}章 |
| ズーレク | W. H. Zurek | 第\ref{ch:13}章 |
| スカラーニ | V. Scarani | 付録\ref{ch:C} |
| スペッケンズ | R. W. Spekkens | 第\ref{ch:08}・\ref{ch:09}・\ref{ch:10}章 |
| スメルラク | M. Smerlak | 第\ref{ch:16}章 |
: 人名の表記（サ行）。 {#tbl:B-names-sa}

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| ダウカー | F. Dowker | 付録\ref{ch:C} |
| ダキッチ | B. Dakić | 第\ref{ch:10}章 |
| ダリアーノ | G. M. D'Ariano | 第\ref{ch:10}章 |
| チャン | I. L. Chuang | 第\ref{ch:03}・\ref{ch:05}・\ref{ch:10}章 |
| ツァイリンガー | A. Zeilinger | 第\ref{ch:07}・\ref{ch:08}章、第\ref{ch:14}・\ref{ch:16}章 |
| ツィレルソン | B. S. Tsirelson | 第\ref{ch:07}章 |
| ツェー | H. D. Zeh | 第\ref{ch:13}章 |
| ディークス | D. Dieks | 第\ref{ch:08}・\ref{ch:10}・\ref{ch:11}章 |
| ディオシ | L. Diósi | 第\ref{ch:15}章 |
| ディ・ビアジョ | A. Di Biagio | 第\ref{ch:16}章 |
| ディラック | P. A. M. Dirac | 第\ref{ch:03}・\ref{ch:14}章、付録\ref{ch:A} |
| ティンプソン | C. G. Timpson | 第\ref{ch:16}章 |
| デーリンガー | D. Dehlinger | 付録\ref{ch:C} |
| デスパーニャ | B. d'Espagnat | 第\ref{ch:06}・\ref{ch:13}章 |
| デブロタ | J. B. DeBrota | 第\ref{ch:16}章 |
| デュードニー | C. Dewdney | 第\ref{ch:15}章 |
| デュル | D. Dürr | 第\ref{ch:15}章 |
| デュル | S. Dürr | 第\ref{ch:14}章 |
| ドイッチュ | D. Deutsch | 第\ref{ch:11}・\ref{ch:15}章 |
| トイフェル | S. Teufel | 第\ref{ch:15}章 |
| ドウィット | B. S. DeWitt | 第\ref{ch:15}章 |
| ドゥヴォレ | M. H. Devoret | 第\ref{ch:13}章 |
| ドナーディ | S. Donadi | 第\ref{ch:15}章 |
| ド・ブロイ | L. de Broglie | 第\ref{ch:04}・\ref{ch:13}・\ref{ch:15}章 |
| ナイマルク | M. A. Naimark | 第\ref{ch:11}章 |
| ナポリターノ | J. Napolitano | 付録\ref{ch:C} |
| ニールセン | M. A. Nielsen | 第\ref{ch:03}・\ref{ch:05}・\ref{ch:10}章 |
| ヌルガリエヴァ | N. Nurgalieva | 第\ref{ch:16}章 |
| ノーセン | T. Norsen | 第\ref{ch:07}章 |
: 人名の表記（タ行・ナ行）。 {#tbl:B-names-ta}

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| ハーシュバック | D. Herschbach | 第\ref{ch:02}章 |
| ハーディ | L. Hardy | 第\ref{ch:09}・\ref{ch:10}章 |
| ハートル | J. B. Hartle | 第\ref{ch:16}章 |
| ハーバート | N. Herbert | 第\ref{ch:10}章 |
| パーマー | T. Palmer | 付録\ref{ch:C} |
| パール | P. Pearle | 第\ref{ch:15}章 |
| ハイゼンベルク | W. Heisenberg | 第\ref{ch:11}・\ref{ch:14}章 |
| ハイリー | B. J. Hiley | 第\ref{ch:15}章 |
| ハウトスミット | S. Goudsmit | 第\ref{ch:02}章 |
| パウリ | W. Pauli | 第\ref{ch:04}・\ref{ch:08}章、付録\ref{ch:A} |
| ハッカーミュラー | L. Hackermüller | 第\ref{ch:13}章 |
| バッシ | A. Bassi | 第\ref{ch:15}章 |
| バッチャガルッピ | G. Bacciagaluppi | 付録\ref{ch:C} |
| バブ | J. Bub | 第\ref{ch:08}章 |
| ハリガン | N. Harrigan | 第\ref{ch:09}章 |
| バレット | J. A. Barrett（Jeffrey A. Barrett） | 第\ref{ch:15}章 |
| バレット | J. Barrett（Jonathan Barrett） | 第\ref{ch:01}・\ref{ch:09}・\ref{ch:10}章 |
| バレンタイン | L. E. Ballentine | 第\ref{ch:14}章 |
| ハワード | D. Howard | 第\ref{ch:01}・\ref{ch:14}章 |
| ハワード | M. Howard | 第\ref{ch:08}章 |
| ハンス | J. R. Hance | 第\ref{ch:09}章 |
| ピーナール | J. Pienaar | 第\ref{ch:16}章 |
| ヒーリー | R. Healey | 第\ref{ch:16}章 |
| ピュージー | M. F. Pusey | 第\ref{ch:09}章 |
| ヒューストン | L. P. Hughston | 第\ref{ch:05}章 |
| ファイ | J. Faye | 第\ref{ch:14}章 |
| ファイン | A. Fine | 第\ref{ch:07}・\ref{ch:12}章、付録\ref{ch:A} |
| ファインマン | R. P. Feynman | 第\ref{ch:02}・\ref{ch:14}章 |
| ファノ | U. Fano | 第\ref{ch:05}章 |
| ファン・フラーセン | B. C. van Fraassen | 第\ref{ch:16}章 |
| フィリッピディス | C. Philippidis | 第\ref{ch:15}章 |
| フーベルト | M. Hubert | 第\ref{ch:16}章 |
| フォン・ノイマン | J. von Neumann | 第\ref{ch:08}・\ref{ch:11}・\ref{ch:14}章 |
| フォン・ベイヤー | H. C. von Baeyer | 付録\ref{ch:C} |
| フックス | C. A. Fuchs | 第\ref{ch:11}・\ref{ch:14}・\ref{ch:16}章 |
| ブッシュ | P. Busch | 第\ref{ch:04}・\ref{ch:11}・\ref{ch:12}章 |
| ブドローニ | C. Budroni | 第\ref{ch:08}章 |
| プラヴァラ | M. Plávala | 第\ref{ch:10}章 |
| フラウヒガー | D. Frauchiger | 第\ref{ch:16}章 |
| ブラサール | G. Brassard | 第\ref{ch:10}章 |
| フリードマン | S. J. Freedman | 第\ref{ch:07}章 |
| フリードリッヒ | B. Friedrich | 第\ref{ch:02}章 |
| ブルクナー | Č. Brukner | 第\ref{ch:07}・\ref{ch:14}・\ref{ch:16}章 |
| ブルナー | N. Brunner | 第\ref{ch:07}章 |
| プレスキル | J. Preskill | 第\ref{ch:05}・\ref{ch:06}・\ref{ch:10}章 |
| プロイエッティ | M. Proietti | 第\ref{ch:16}章 |
| ブンゲ | M. Bunge | 第\ref{ch:14}章 |
| ペダリーノ | S. Pedalino | 第\ref{ch:13}章 |
| ベネット | C. H. Bennett | 第\ref{ch:10}章 |
| ペリノッティ | P. Perinotti | 第\ref{ch:10}章 |
| ベル | J. S. Bell | 第\ref{ch:07}・\ref{ch:08}・\ref{ch:10}章 |
| ヘルマン | G. Hermann | 第\ref{ch:08}章 |
| ペレス | A. Peres | 第\ref{ch:08}・\ref{ch:11}・\ref{ch:14}章 |
| ヘンセン | B. Hensen | 第\ref{ch:07}章 |
| ペンローズ | R. Penrose | 第\ref{ch:15}章 |
| ホイーラー | J. A. Wheeler | 第\ref{ch:09}章 |
| ボーア | N. Bohr | 第\ref{ch:07}・\ref{ch:11}・\ref{ch:14}章 |
| ボーム | D. Bohm | 第\ref{ch:07}・\ref{ch:15}章 |
| ホール | B. C. Hall | 付録\ref{ch:A} |
| ホーン | M. A. Horne | 第\ref{ch:07}・\ref{ch:08}章 |
| ホーンバーガー | K. Hornberger | 第\ref{ch:02}・\ref{ch:13}章 |
| ホッセンフェルダー | S. Hossenfelder | 第\ref{ch:09}章 |
| ポドルスキー | B. Podolsky | 第\ref{ch:06}・\ref{ch:07}章 |
| ポパー | K. Popper | 第\ref{ch:14}章 |
| ホフルーモン | T. Hoffreumon | 第\ref{ch:10}章 |
| ポペスク | S. Popescu | 第\ref{ch:07}・\ref{ch:10}章 |
| ホランド | P. R. Holland | 第\ref{ch:15}章 |
| ボリンジャー | J. J. Bollinger | 第\ref{ch:03}章 |
| ホルト | R. A. Holt | 第\ref{ch:07}章 |
| ボルン | M. Born | 第\ref{ch:03}・\ref{ch:15}・\ref{ch:16}章 |
| ホレボ | A. S. Holevo | 第\ref{ch:10}章 |
| ホロデツキ | M. Horodecki | 第\ref{ch:10}章 |
| ホロデツキ | R. Horodecki | 第\ref{ch:06}章 |
| ボング | K.-W. Bong | 第\ref{ch:16}章 |
: 人名の表記（ハ行）。 {#tbl:B-names-ha}

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| マーミン | N. D. Mermin | 第\ref{ch:07}・\ref{ch:08}・\ref{ch:14}章 |
| マイヴォルド | W. Myrvold | 第\ref{ch:12}・\ref{ch:15}章 |
| マイヤー | D. A. Meyer | 第\ref{ch:08}章 |
| マサネス | Ll. Masanes | 第\ref{ch:10}章 |
| マッコーネ | L. Maccone | 付録\ref{ch:C} |
| マルキェヴィチ | M. Markiewicz | 第\ref{ch:16}章 |
| マルティニス | J. M. Martinis | 第\ref{ch:13}章 |
| ミッチェル | M. W. Mitchell | 付録\ref{ch:C} |
| ミッテルシュテット | P. Mittelstaedt | 付録\ref{ch:C} |
| ミュラー | M. P. Müller | 第\ref{ch:10}章 |
| メルリ | P. G. Merli | 第\ref{ch:02}章 |
| モードリン | T. Maudlin | 第\ref{ch:07}・\ref{ch:12}章 |
| ヤンソン | L. Jansson | 第\ref{ch:16}章 |
| ヤンマー | M. Jammer | 付録\ref{ch:C} |
| ヨース | E. Joos | 第\ref{ch:13}章 |
| ヨンソン | C. Jönsson | 第\ref{ch:02}章 |
: 人名の表記（マ行・ヤ行）。 {#tbl:B-names-ma}

| カタカナ表記 | 原綴 | 主に登場する章 |
|---|---|---|
| ラーション | J.-Å. Larsson | 第\ref{ch:07}章 |
| ライファー | M. Leifer | 第\ref{ch:09}・\ref{ch:16}章 |
| ラザロヴィチ | D. Lazarovici | 第\ref{ch:16}章 |
| ラハティ | P. Lahti | 第\ref{ch:11}章 |
| ランズマン | N. P. Landsman | 第\ref{ch:14}章 |
| リーデル | C. J. Riedel | 第\ref{ch:13}章 |
| リーフェル | E. G. Rieffel | 第\ref{ch:16}章 |
| リミニ | A. Rimini | 第\ref{ch:06}・\ref{ch:15}章 |
| リューダース | G. Lüders | 第\ref{ch:04}章 |
| ルドルフ | T. Rudolph | 第\ref{ch:09}章 |
| ルヌー | M.-O. Renou | 第\ref{ch:10}章 |
| レゲット | A. J. Leggett | 第\ref{ch:13}章 |
| レナー | R. Renner | 第\ref{ch:16}章 |
| ロウ | M. A. Rowe | 第\ref{ch:07}章 |
| ロヴェッリ | C. Rovelli | 第\ref{ch:16}章 |
| ローゼン | N. Rosen | 第\ref{ch:06}・\ref{ch:07}章 |
| ローゼンフェルト | W. Rosenfeld | 第\ref{ch:07}章 |
| ローリッヒ | D. Rohrlich | 第\ref{ch:07}・\ref{ch:10}章 |
| ローレンス | J. Lawrence | 第\ref{ch:12}・\ref{ch:14}・\ref{ch:16}章 |
| ロバートソン | H. P. Robertson | 第\ref{ch:04}章 |
| ロマーノ | R. Romano | 第\ref{ch:09}章 |
| ワイズマン | H. M. Wiseman | 第\ref{ch:07}・\ref{ch:16}章 |
| ワイルド | M. M. Wilde | 付録\ref{ch:C} |
| ワインバーグ | S. Weinberg | 第\ref{ch:03}章 |
: 人名の表記（ラ行・ワ行）。 {#tbl:B-names-ra}

### 人名の頭文字から作った略語 {#sec:B-names-abbr}

本書で使う略語のうち、人名の頭文字を並べて作ったものを表\ref{tbl:B-names-abbr}に挙げる。

| 略語 | もとの人名 | 使う場所 |
|---|---|---|
| SG | シュテルン、ゲルラッハ | SG 装置（第\ref{sec:02-sg}節） |
| MZ | マッハ、ツェンダー | MZ 干渉計（第\ref{sec:02-mz}節） |
| EPR | アインシュタイン、ポドルスキー、ローゼン | EPR の議論（第\ref{sec:07-epr}節） |
| CHSH | クラウザー、ホーン、シモニー、ホルト | CHSH 不等式（第\ref{sec:07-chsh}節） |
| PR | ポペスク、ローリッヒ | PR 箱（第\ref{sec:07-beyond}節） |
| GHZ | グリーンバーガー、ホーン、ツァイリンガー | GHZ 状態（第\ref{sec:08-ghz}節） |
| PBR | ピュージー、バレット、ルドルフ | PBR 定理（第\ref{sec:09-pbr}節） |
| BB84 | ベネット、ブラサール（84 は提案の年 1984） | 量子鍵配送の方式（第\ref{sec:10-no-cloning}節） |
| GRW | ギラルディ、リミニ、ウェーバー | GRW 理論（第\ref{sec:15-collapse}節） |
: 人名の頭文字から作った略語。 {#tbl:B-names-abbr}

### 原綴を添えていない人名 {#sec:B-names-eponyms}

定理、方程式、装置などの名前の一部としてだけ現れる人名には、本文で原綴を添えていない。これらを表\ref{tbl:B-names-eponyms}にまとめ、文献でふつうに使われる原綴を補う。

| カタカナ表記 | 原綴 | 現れる形と主な章 |
|---|---|---|
| エーレンフェスト | P. Ehrenfest | エーレンフェストの定理（第\ref{ch:04}章） |
| エルミート | C. Hermite | エルミート演算子、エルミート共役（第\ref{ch:03}・\ref{ch:04}章、付録\ref{ch:A}） |
| ガウス | C. F. Gauss | ガウス波束（第\ref{ch:04}・\ref{ch:15}章） |
| グラム | J. P. Gram | グラム–シュミットの直交化（付録\ref{ch:A}） |
| クラウス | K. Kraus | クラウス演算子（第\ref{ch:11}章） |
| クロネッカー | L. Kronecker | クロネッカーのデルタ（第\ref{ch:05}章、付録\ref{ch:A}） |
| コーシー | A.-L. Cauchy | コーシー–シュワルツの不等式（第\ref{ch:04}章、付録\ref{ch:A}） |
| シュミット | E. Schmidt | シュミット分解（第\ref{ch:06}章）、グラム–シュミットの直交化（付録\ref{ch:A}） |
| シュワルツ | H. A. Schwarz | コーシー–シュワルツの不等式（第\ref{ch:04}章、付録\ref{ch:A}） |
| ツェンダー | L. Zehnder | マッハ–ツェンダー干渉計（第\ref{ch:02}・\ref{ch:03}章） |
| ニュートン | I. Newton | ニュートンの運動方程式（第\ref{ch:01}章） |
| ハミルトン | W. R. Hamilton | ハミルトニアン、ハミルトンの運動方程式（第\ref{ch:01}章） |
| ヒルベルト | D. Hilbert | ヒルベルト空間（第\ref{ch:03}章） |
| フーリエ | J. Fourier | フーリエ変換（第\ref{ch:04}章） |
| プランク | M. Planck | プランク定数（第\ref{ch:02}章） |
| ブロッホ | F. Bloch | ブロッホ球（第\ref{ch:03}章）、ブロッホベクトル（第\ref{ch:05}章） |
| ベイズ | T. Bayes | ベイズの定理（第\ref{ch:01}章）、ベイズ主義（第\ref{ch:16}章） |
| ヘルストロム | C. W. Helstrom | ヘルストロム限界（第\ref{ch:10}章） |
| ポアソン | S. D. Poisson | ポアソン括弧（第\ref{ch:01}章）、ポアソン過程（第\ref{ch:15}章） |
| マッハ | L. Mach | マッハ–ツェンダー干渉計（第\ref{ch:02}・\ref{ch:03}章） |
| ヤング | T. Young | ヤングの実験（第\ref{ch:02}章） |
| リウヴィル | J. Liouville | リウヴィル方程式、リウヴィルの定理（第\ref{ch:01}章） |
: 原綴を添えていない人名。原綴は、この付録で補ったものである。 {#tbl:B-names-eponyms}

::: {.summary}
- 記号は第\ref{sec:B-notation}節の分野別の表で引く。章によって意味が違う記号（$\lambda$, $S$, $E$ など）は、表\ref{tbl:B-multi}にまとめてある。
- C1〜C5、要請1〜5、M1〜M3、P1〜P3、K1〜K3、T1〜T3 などの番号の付いた主張は、第\ref{sec:B-labels}節に、導入した章の順に並べてある。どの章で導入されたかを覚えていないときは、節の冒頭の文字順の早見表（表\ref{tbl:B-labels-quick}）から引く。
- 同じ番号や文字が別の内容を指す場合は、第\ref{sec:B-labels-collision}節で区別する。とくに、第\ref{ch:07}章と第\ref{ch:16}章の (L)(I) は、名前が同じで内容が違う（表\ref{tbl:B-li}）。
- 用語は第\ref{sec:B-glossary}節に五十音順に並べ、英語、別名、定義の場所を添えてある。節の冒頭に、各行への案内がある。
- 人名のカタカナ表記と原綴は、第\ref{sec:B-names}節にある。
- どの項目も本文の定義を縮めたものなので、正確な内容は、添えた参照先の本文で確かめてほしい。
:::
