# 執筆報告：第1章「古典力学における状態・物理量・測定・確率」（ch:01）

- 本文：`book/ch01.md`（本文 約 17,400 字。数式・図・記号を除いた概算）
- 文献：`book/refs/ch01.yaml`（5 件）
- 図：`fig-01-experiment`、`fig-01-phase-space`、`fig-01-simplex`、`fig-01-gloves`（各 svg/pdf/png。スクリプトは `figures/src/fig_01_*.py`）
- 検算：`checks/ch01_classical.py`（全 assert 通過）。調和振動子の解・楕円の半径・周期、ポアソン括弧 {q,p}=1・{L_x,L_y}=L_z・dA/dt={A,H}、リウヴィルの定理（ヤコビアン 1）、期待値の例（5 J と 4 J）、単体の一意分解、手袋の同時分布・周辺分布・条件付き確率・全確率、光の圧力の見積もり（1 mW → 3.3×10⁻¹² N、1 g・1 s → 3.3×10⁻⁹ m/s）、斜面を転がる球（h=0.10 m → 1.18 m/s）、古典的な指針模型（H_int = gAP、数値積分）。

## 1. 設計メモ（執筆前）

| 節 | ミナトが知っていること | 新しく定義する語・記号 | 例・図 | 素朴な疑問 |
|---|---|---|---|---|
| sec:01-operational | 実験の経験 | 系、準備、測定、測定結果、測定値、確率（頻度）、状態（操作的）、操作的な定義 | 斜面の球、コイン、fig-01-experiment | 確率は「知らないだけ」か |
| sec:01-state | 解析力学 | 相空間 Γ、状態=点、物理量=関数、決定論的・可逆、ポアソン括弧 | 調和振動子、fig-01-phase-space | — |
| sec:01-measurement | — | C1、C2 | 光の圧力の数値、古典的指針模型 | 装置も物理系なのに特別扱いしてよいのか |
| sec:01-probability | 確率の初歩 | 加法・乗法の規則、条件付き確率、全確率の公式、統計的状態 μ、期待値、リウヴィル方程式、純粋/混合状態、デルタ関数、古典ビット、単体、C3 | 初速 2 通りの球、古典ビット・3 状態系、fig-01-simplex | カオスの確率は無知か |
| sec:01-composite | — | 複合系、部分系、直積、同時分布、周辺分布、独立、相関、ベイズの定理、C4、C5 | 手袋、fig-01-gloves | 箱を開けると遠方が変わるのか |
| sec:01-information | — | 古典ビット（再定義）、ビット | 複製、共有 | 確率分布も複製できるか |
| sec:01-summary-table | — | C1〜C5 の表（NOTATION §3.1 の文言そのまま） | 表 tbl:01-classical | — |

## 2. 各節の要旨（後続章の執筆者向け）

- **sec:01-operational**：系・準備・測定・測定結果・測定値を「手続き」として定義（定義 def:01-operational）。確率は同じ手続きの繰り返しの頻度の極限（確率の意味の別の考え方は第16章へ予告）。状態は「準備の手続きを要約し、以後に行いうるあらゆる測定について各結果の確率を定めるもの」（def:01-state）。同じ確率を与える準備は同じ状態とみなす。状態が何を表すかは保留（第9章・第V部へ）。例：斜面を転がる球（1.18 m/s を確率 1）とコイン（1/2、初期条件の無知）。
- **sec:01-state**：状態=相空間の点、物理量=相空間上の実数値関数、正準方程式（eq:01-hamilton）、決定論的・可逆。ポアソン括弧（eq:01-poisson）、dA/dt={A,H}（eq:01-dAdt）、{q_j,p_l}=δ、{L_x,L_y}=L_z を計算。例：調和振動子と fig-01-phase-space。
- **sec:01-measurement**：測定=値の読み取り。C1 と C2 を定式化。光の圧力の数値例。例 ex:01-pointer（H_int = gA(q,p)P）で、古典力学では測定を相互作用として記述でき、指針の運動量を P=0 に準備すれば擾乱は 0 になることを示した（第11章の間接測定模型の古典版として使える）。
- **sec:01-probability**：加法・乗法の規則、条件付き確率（eq:01-conditional）、全確率の公式（eq:01-total-prob）。統計的状態 μ、期待値（eq:01-expectation）、リウヴィル方程式 ∂μ/∂t = −{μ,H} = {H,μ}（eq:01-liouville。第5章の記法と一致）。純粋状態（1 点に集中、デルタ関数）と混合状態。古典ビット（線分）と 3 状態系（三角形＝単体）で混合の分解が一意であることを示し、C3 を定式化。question：カオス・熱ゆらぎの確率も古典力学では無知。
- **sec:01-composite**：複合系の相空間は直積（次元は和）。C4。同時分布・周辺分布（eq:01-marginal）・独立・相関（def:01-joint）、ベイズの定理（eq:01-bayes）。相関は混合状態にだけ現れる。手袋の例（表 tbl:01-gloves、図 fig-01-gloves）で、条件付き確率は変わるがボブの周辺分布は変わらないことを全確率の公式で示した（第6章の信号不可能性の伏線）。C5。C4 と C5 の区別（Howard 1985）。
- **sec:01-information**：古典ビットとビット（def:01-bit）。古典的情報は乱さず読め、複製でき、共有できる。ただし複製できるのは個々の値であって確率分布ではない（Barrett 2007。第10章で複製不可能定理を扱うときの注意）。
- **sec:01-summary-table**：C1〜C5 の表（tbl:01-classical、NOTATION §3.1 の文言どおり）。特徴どうしの依存関係（C2・C3 前半は C1 を前提）。各特徴を問い直す章の見通し。「形式が採用していない」ことと「どんな理論でも保てない」ことの区別（第II部と第III部）。key ボックス 1 個。
- summary（到達目標 4・5 への古典力学の答えを含む）、次章への接続、文献案内（sec:01-reading）。

## 3. この章で定義した用語・記号

| 用語・記号 | 定義した場所 |
|---|---|
| 系、準備、測定、測定結果、測定値 | def:01-operational（sec:01-operational） |
| 確率（頻度の極限として） | sec:01-operational |
| 状態（操作的な定義）、操作的な定義 | def:01-state（sec:01-operational） |
| 相空間 $\Gamma$、古典力学の状態 | def:01-classical-state（sec:01-state） |
| 物理量（古典） | def:01-classical-observable |
| 正準方程式、決定論的、可逆 | sec:01-state、eq:01-hamilton |
| ポアソン括弧 $\{A,B\}$ | def:01-poisson、eq:01-poisson |
| C1、C2 | sec:01-measurement |
| 加法の規則、乗法の規則、条件付き確率 $\Pr(E\mid F)$、全確率の公式 | sec:01-probability、eq:01-conditional、eq:01-total-prob |
| 確率密度、統計的状態 $\mu(q,p)$、期待値 $\expval{A}$ | def:01-statistical-state、eq:01-expectation |
| リウヴィル方程式（リウヴィルの定理） | eq:01-liouville |
| 純粋状態・混合状態（古典） | def:01-pure-mixed |
| ディラックのデルタ関数 | sec:01-probability |
| 古典ビット、単体 | ex:01-simplex、sec:01-probability（古典ビットは def:01-bit でも再定義） |
| C3 | sec:01-probability |
| 複合系、部分系、直積 | sec:01-composite |
| 同時分布、周辺分布、独立、相関 | def:01-joint、eq:01-marginal |
| ベイズの定理 | eq:01-bayes |
| C4、C5 | sec:01-composite |
| ビット | def:01-bit（sec:01-information） |
| カオス的な系 | sec:01-probability の question |

## 4. ラベル一覧（他章から参照されうるもの）

- 節：sec:01-operational, sec:01-state, sec:01-measurement, sec:01-probability, sec:01-composite, sec:01-information, sec:01-summary-table, sec:01-reading（追加）
- 定義：def:01-operational, def:01-state, def:01-classical-state, def:01-classical-observable, def:01-poisson, def:01-statistical-state, def:01-pure-mixed, def:01-joint, def:01-bit
- 例：ex:01-slope, ex:01-coin, ex:01-oscillator, ex:01-pointer, ex:01-two-speeds, ex:01-simplex, ex:01-gloves
- 式：eq:01-hamilton, eq:01-poisson, eq:01-dAdt, eq:01-conditional, eq:01-total-prob, eq:01-expectation, eq:01-liouville, eq:01-marginal, eq:01-bayes
- 図：fig:01-experiment, fig:01-phase-space, fig:01-simplex, fig:01-gloves
- 表：tbl:01-gloves, tbl:01-classical（C1〜C5 の表。他章から「表\ref{tbl:01-classical}」で参照してよい）

## 5. NOTATION への追加提案・OUTLINE からの変更

- 記号 $Q, P$（例 ex:01-pointer の古典的な指針の位置と運動量）と $g$（結合定数）、$H_{\mathrm{int}}$ を章内で定義して使った。第11章で量子版の指針を扱うときは NOTATION の $\ket{M_j}$ が基本だが、連続な指針を使うなら記号を揃えるとよい。
- 確率の規則の名前「加法の規則」「乗法の規則」「全確率の公式」を本章で導入した（第5章が「確率の乗法と加法の規則（第\ref{sec:01-probability}節）」と参照しているのに合わせた）。
- 「古典ビット」は ex:01-simplex で初出、def:01-bit で情報の単位としての「ビット」とともに再定義した（第3章が sec:01-information を古典ビットの参照先にしているため）。
- 節 sec:01-reading（文献案内）を追加。OUTLINE の節ラベルはすべてそのまま使った。
- 確率の頻度による理解を本文で採り、主観確率の考え方は第16章へ予告した（QBism の章で参照されたい）。

## 6. 確認できなかった事実・他章への注意

- 光の圧力 F=P/c は古典電磁気学の標準的結果として出典なしで使った。
- Goldstein の該当章（第 8〜9 章）は版による章構成の記憶に基づく。第 3 版の目次での確認を推奨。
- 第4章の執筆者へ：本章で {q,p}=1、{L_x,L_y}=L_z を計算済み。交換子との対比でそのまま参照できる。
- 第5章の執筆者へ：リウヴィル方程式は eq:01-liouville（∂μ/∂t = −{μ,H} = {H,μ}）、単体の一意分解は ex:01-simplex と fig:01-simplex。
- 第6章の執筆者へ：手袋の例（ex:01-gloves、tbl:01-gloves）で「条件付き確率は変わるが周辺分布は変わらない」を全確率の公式で示してある。
- 第10章の執筆者へ：sec:01-information で「複製できるのは個々の値であり確率分布ではない」と注意し、Barrett 2007 を引いた。
- 第11章の執筆者へ：ex:01-pointer の古典的な測定模型（H_int=gA P、P=0 なら擾乱 0）は、量子版との対比に使える。
- 文献 peres1993 の venue が ch03.yaml（"Kluwer Academic Publishers, Dordrecht"）と ch01/ch05.yaml（"Kluwer Academic Publishers"）で食い違い、ビルドで警告が出る。統一が必要（私は ch05 に合わせた）。

## 7. ペルソナ通読で見つけた問題と対応

| # | 箇所 | ミナトの反応 | 対応 |
|---|---|---|---|
| 1 | sec:01-operational 確率の定義 | 確率は頻度の極限でよいのか。ほかの考え方は？ | 主観的な確信の度合いとしての確率もあることを述べ、第16章を予告 |
| 2 | sec:01-state {H,H}=0 「定義から」 | なぜ 0 になるのか一瞬止まる | 二つの項が同じものの差になること、反対称性 {B,A}=−{A,B} を明記 |
| 3 | ex:01-oscillator 楕円の半径 | どうして楕円で半径がそれなのか、式変形がない | H=E を E で割った標準形の式を追加 |
| 4 | 同「時計回り」 | なぜ時計回りか | 「p>0 の上半分で dq/dt>0 なので右へ進む」と軸の取り方を含めて説明 |
| 5 | ex:01-pointer {A,gAP}=gP{A,A} | P をポアソン括弧の外に出してよい理由が分からない | 全相空間でのポアソン括弧であること、A が Q,P を含まないので針の項は 0、系の微分では P が定数であることを段階的に書いた |
| 6 | 同 dB/dt | B の式はどこから来たのか | 「同じ計算により」と明示 |
| 7 | def:01-statistical-state の ∫ dq dp | 多自由度の積分記号の意味 | 2n 次元の体積要素の略であると明記 |
| 8 | sec:01-probability デルタ関数 | ディラックのデルタ関数を知らない | 性質 ∫f(x)δ(x−x₀)dx=f(x₀) と直観的な描像（面積 1 の鋭いピークの極限）で定義 |
| 9 | sec:01-composite C4/C5 の歴史の一文 | 文の構造が二重で読みにくい | 二文に分けて書き直した |
| 10 | fig-01-phase-space | 調和振動子なのに円に見える（m=ω=1） | ω=0.7 にして楕円を明瞭にし、右図の時刻ラベルを ω に合わせて修正 |
| 11 | fig-01-experiment の測定値 | 斜面の例で 1.40 m/s（滑る物体の値）と本文の転がる球が合わない | 転がる球の値 1.18 m/s に統一し検算を追加 |
| 12 | fig-01-gloves | 「箱 B は右と分かる」は誰が分かるのか | 「開けなくても、アリスには中身が右と分かる」に修正 |
| 13 | fig-01-simplex | ラベルどうしが重なって読めない | 配置を変更し再確認 |
