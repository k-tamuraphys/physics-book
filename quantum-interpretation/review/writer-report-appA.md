# 執筆報告：付録A「数学の準備」（`book/appA.md`、ラベル `ch:A`）

## 0. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/appA.md`（字数は §6） |
| 文献 | `book/refs/appA.yaml`（3 件：`nielsen2010`, `fine1982`, `vonneumann1932`。書誌項目は既存の `book/refs/ch03.yaml`, `ch07.yaml` と同じ） |
| 図 | `figures/fig-A-complex-plane.{svg,pdf,png}`（スクリプトは `figures/src/fig_A_complex_plane.py`） |
| 検算 | `checks/appA_math.py`（2122 項目すべて通過。`PYTHONPATH=/workspace/tools/pylib python3 checks/appA_math.py`） |

- `build/build.sh lint book/appA.md`：error 0、warning 0、style 0。
- `build/build.sh html`：`dist/html/appA.html` を生成。未定義参照（`??`）0、KaTeX エラー 0。ビルド全体の警告 3 件は付録A と無関係（ch17・付録B が未執筆、`despagnat1976` の ch13.yaml と appC.yaml の食い違い）。
- PDF（LuaLaTeX）のビルドは実行していない。
- 本文は検算スクリプトに言及していない（言及は任意だったため）。

## 1. 節の要旨

| 節 | ラベル | 要旨 |
|---|---|---|
| A.1 複素数 | `sec:A-complex` | 定義、複素共役と絶対値の性質、$\abs{z+w}^2$ の干渉項（`eq:A-interference`）、極形式、オイラーの公式（加法定理による確認）、位相因子。図 1 枚（複素平面）。 |
| A.2 複素ベクトル空間と内積 | `sec:A-vector` | $\mathbb{C}^d$、線形独立・基底・次元、内積（第 2 引数について線形）、コーシー–シュワルツの不等式と三角不等式、ブラ・ケット・外積、正規直交基底、完全性関係、グラム–シュミットの方法、直交補空間。 |
| A.3 線形演算子 | `sec:A-operator` | 行列要素、エルミート共役、四種類の演算子（エルミート・ユニタリ・射影・半正定値）、固有値、**一般の次元でのスペクトル分解の証明**（帰納法、5 段）、縮退と固有空間への射影演算子の一意性、**縮退がある場合を含む同時対角化の証明**、演算子の関数と指数関数、$\hat{S}^2=\hat{I}$ の場合の公式。 |
| A.4 トレース・テンソル積・部分トレース | `sec:A-trace` | トレースの巡回性と基底非依存性、テンソル積（クロネッカー積）の成分による定義と性質、部分トレースと `eq:A-ptrace-expval`、特異値分解、一般の次元のシュミット分解。 |
| A.5 確率 | `sec:A-probability` | 有限の標本空間、確率変数、同時分布・周辺分布・条件付き確率・独立、期待値と分散。さいころの例。最後に、コルモゴロフの確率論と量子力学の確率の関係を 2 段落で述べる（両立する物理量の組ごとには通常の確率、全体をまとめる同時分布は一般にはない）。 |
| A.6 無限次元の場合 | `sec:A-infinite` | 波動関数、正準交換関係が有限次元で成り立たないこと（トレースによる証明）、離散化の例、連続スペクトルとデルタ関数、有限次元との対応表、本書の扱いの水準（3 点の注意）。 |
| A.7 パウリ行列の公式集 | `sec:A-pauli` | 積の公式、$(\vb{a}\cdot\hat{\vb{\sigma}})(\vb{b}\cdot\hat{\vb{\sigma}})$、パウリ行列による展開、固有状態と射影演算子、期待値と重なりの公式、ブロッホベクトルの回転、ベル状態の表、一重項状態の相関 $-\vb{a}\cdot\vb{b}$ の導出。 |

第4章が付録A に委ねた 2 つの証明（`review/EDITOR-TODO.md` 69 行目）は、`thm:A-spectral`（`sec:A-spectral`）と `thm:A-simultaneous`（`sec:A-simultaneous`）に書いた。

## 2. 記法についての判断

- 記号は本文に合わせた（虚数単位 $i$、添字 $j,k,l,m$、部分系 $\mathrm{A}$, $\mathrm{B}$、期待値 $\expval{X}$、分散 $(\Delta X)^2$、マクロは `\ket` などの既定のもののみ）。
- 内積の語順：方向は $\hat{\vb{\sigma}}\cdot\vb{n}$（第4章）、ブロッホベクトルは $\vb{r}\cdot\hat{\vb{\sigma}}$（第5章）と、本文どおりに両方を使い、`sec:A-pauli-def` に「どちらも同じもの」と書いた。
- 反交換子の括弧記号は導入していない（ポアソン括弧 $\{\,,\}$ と衝突するため、$\hat{\sigma}_j\hat{\sigma}_k+\hat{\sigma}_k\hat{\sigma}_j$ と書き下した）。
- 格子間隔と長方形の幅は $\epsilon$ とした。第4章の区間の幅 $\delta$ にあたるが、デルタ関数と紛れるためである（対応を本文に明記）。
- シュミット分解は $\ket{u_m}\otimes\ket{v_m}$、係数 $\sqrt{\lambda_m}$（第6章と同じ）。特異値分解では $C^\dagger C$ の固有ベクトルを $\ket{t_m}$ とし、$\ket{v_m}$ は $\ket{t_m}$ の成分を複素共役にしたケットである。
- 「事象」は第1章に合わせて「出来事（事象）」と書いた。

## 3. 定義した用語・記号（定義箇所）

| 用語・記号 | 箇所 |
|---|---|
| 虚数単位、複素数、実部、虚部、複素共役 $z^*$、絶対値 $\abs{z}$ | `def:A-complex` |
| 偏角 $\gamma$、位相、位相因子 $e^{i\gamma}$ | `sec:A-euler`（`eq:A-polar`, `eq:A-phase-factor`） |
| ケット、線形結合、線形独立、部分空間、基底、次元 | `def:A-vector-space` |
| 内積 $\braket{u}{v}$、ノルム $\norm{u}$、規格化、直交 | `def:A-inner` |
| ブラ、外積 $\ketbra{u}{v}$ | `sec:A-braket` |
| 正規直交系、クロネッカーのデルタ $\delta_{jk}$、正規直交基底 | `def:A-onb` |
| 完全性関係 | `thm:A-completeness` |
| 直交補空間 $W^\perp$ | `sec:A-onb` の末尾 |
| 線形演算子、行列要素 $A_{jk}$、交換子、可換 | `def:A-linear`, `sec:A-linear` |
| エルミート共役 $\hat{A}^\dagger$ | `def:A-dagger` |
| エルミート演算子、ユニタリ演算子、射影演算子、半正定値（$\hat{M}\ge0$） | `def:A-special` |
| 固有値、固有ベクトル、特性方程式 | `def:A-eigen`, `sec:A-eigen` |
| 縮退、固有空間 $V_j$、固有空間への射影演算子 $\hat{P}_j$ | `sec:A-spectral`, `thm:A-eigenspace` |
| 同時固有基底、両立する | `thm:A-simultaneous`, `sec:A-simultaneous` |
| 演算子の関数 $f(\hat{A})$ | `def:A-function` |
| トレース $\Tr$ | `def:A-trace` |
| テンソル積 $\otimes$、$\ket{jk}$ | `def:A-tensor` |
| 部分トレース $\Tr_{\mathrm{B}}$ | `def:A-partial-trace` |
| 特異値分解（$s_m$, $\ket{t_m}$）、シュミット係数 | `thm:A-svd`, `thm:A-schmidt` |
| 標本空間 $\Omega$、出来事（事象）、確率変数、同時分布、周辺分布、条件付き確率、独立、期待値、分散、標準偏差 | `def:A-probability` |
| 連続スペクトル、ディラックのデルタ関数、$\ket{x}$, $\ket{p}$ | `sec:A-delta`, `def:A-delta` |
| $\varepsilon_{jkl}$、$\vb{a}\cdot\hat{\vb{\sigma}}$ | `sec:A-pauli-def` |
| 回転の演算子 $\hat{U}_{\vb{n}}(\theta)$、$\hat{U}_y$, $\hat{U}_z$ | `eq:A-rotation-op`, `sec:A-pauli-rotation` |

## 4. ラベル一覧

**節**：`sec:A-complex`（`sec:A-complex-def`, `sec:A-euler`）／`sec:A-vector`（`sec:A-vector-space`, `sec:A-inner`, `sec:A-braket`, `sec:A-onb`）／`sec:A-operator`（`sec:A-linear`, `sec:A-dagger`, `sec:A-special`, `sec:A-eigen`, `sec:A-spectral`, `sec:A-simultaneous`, `sec:A-function`）／`sec:A-trace`（`sec:A-trace-def`, `sec:A-tensor`, `sec:A-partial-trace`, `sec:A-schmidt`）／`sec:A-probability`（`sec:A-prob-space`, `sec:A-prob-quantum`）／`sec:A-infinite`（`sec:A-wavefunction`, `sec:A-delta`, `sec:A-rigor`）／`sec:A-pauli`（`sec:A-pauli-def`, `sec:A-pauli-eigen`, `sec:A-pauli-rotation`, `sec:A-pauli-bell`）

**定義**：`def:A-complex`, `def:A-vector-space`, `def:A-inner`, `def:A-onb`, `def:A-linear`, `def:A-dagger`, `def:A-special`, `def:A-eigen`, `def:A-function`, `def:A-trace`, `def:A-tensor`, `def:A-partial-trace`, `def:A-probability`, `def:A-delta`

**定理**：`thm:A-conj`, `thm:A-euler`, `thm:A-cauchy-schwarz`, `thm:A-completeness`, `thm:A-gram-schmidt`, `thm:A-dagger`, `thm:A-special`, `thm:A-hermitian-eigen`, `thm:A-spectral`, `thm:A-eigenspace`, `thm:A-spectral-cor`, `thm:A-simultaneous`, `thm:A-exp-involution`, `thm:A-trace`, `thm:A-tensor`, `thm:A-partial-trace`, `thm:A-svd`, `thm:A-schmidt`, `thm:A-probability`, `thm:A-no-finite-ccr`, `thm:A-pauli-product`, `thm:A-pauli-expansion`, `thm:A-pauli-rotation`

**例**：`ex:A-complex`, `ex:A-vector`, `ex:A-special`, `ex:A-degenerate`, `ex:A-simultaneous`, `ex:A-rotation`, `ex:A-tensor`, `ex:A-partial-trace`, `ex:A-schmidt`, `ex:A-dice`, `ex:A-discretized`

**図・表**：`fig:A-complex-plane`, `tbl:A-dice`, `tbl:A-discrete-continuous`, `tbl:A-pauli-eigen`, `tbl:A-bell`

**式**（本文から参照されそうなものを太字）：`eq:A-product`, **`eq:A-interference`**, `eq:A-polar`, **`eq:A-euler`**, `eq:A-polar-exp`, `eq:A-phase-factor`, `eq:A-cos-sin`, `eq:A-inner`, **`eq:A-cs`**, `eq:A-triangle`, `eq:A-bra-ket`, `eq:A-outer`, `eq:A-outer-action`, `eq:A-onb`, **`eq:A-completeness`**, `eq:A-gram-schmidt`, `eq:A-matrix-element`, `eq:A-op-expansion`, `eq:A-dagger-comp`, **`eq:A-dagger`**, **`eq:A-projector`**, `eq:A-example-herm`, `eq:A-eigen`, `eq:A-characteristic`, **`eq:A-spectral`**, `eq:A-invariant`, `eq:A-eigenprojection`, **`eq:A-spectral-proj`**, **`eq:A-proj-formula`**, `eq:A-example-deg`, `eq:A-quadratic`, `eq:A-commute-invariant`, **`eq:A-function`**, `eq:A-exp`, `eq:A-exp-hamiltonian`, **`eq:A-exp-involution`**, `eq:A-exp-pauli`, **`eq:A-ptrace`**, **`eq:A-ptrace-expval`**, `eq:A-svd`, **`eq:A-schmidt`**, `eq:A-delta`, `eq:A-xp-overlap`, `eq:A-pauli`, `eq:A-pauli-action`, **`eq:A-pauli-product`**, **`eq:A-pauli-ab`**, `eq:A-pauli-expansion`, `eq:A-bloch-rho`, `eq:A-sigma-n`, `eq:A-updown`, **`eq:A-pauli-projector`**, `eq:A-pauli-expval`, `eq:A-pauli-overlap`, `eq:A-rotation-op`, **`eq:A-rotation`**, `eq:A-singlet-corr`

付録A から本文へ張った参照は 79 個のラベル（第1・3〜8・10・13章と付録C）で、HTML ビルドですべて解決している。第3・4章のラベル（`eq:03-*`, `eq:04-*`, `thm:04-*`, `ex:04-spectral` など 35 個ほど）に依存しているので、改稿でラベルが消えた場合は lint が検出する。

## 5. 本文との不一致で気づいた点

`review/EDITOR-TODO.md` の末尾に 5 行追記した（85〜89 行目）。要点は次のとおり。

1. **第4章 → 付録A の参照**：第4章は「付録A（数学の準備）」とだけ書いている。`sec:A-spectral`（`thm:A-spectral`）、`sec:A-simultaneous`（`thm:A-simultaneous`）への参照に置き換えられる。
2. **内積の語順**：第4章は $\hat{\vb{\sigma}}\cdot\vb{n}$、第5章は $\vb{r}\cdot\hat{\vb{\sigma}}$。付録A は両方を使い、同じものだと明記した。
3. **「位相」と「偏角」**：第3章は複素数の角度を「位相」とだけ呼ぶ。付録A は「偏角」を定義し、対応を書いた。
4. **「完全性」と「完全性関係」**：第4章は「完全性」。付録A は「完全性関係」と定義し、「本文では単に完全性と呼ぶ」と添えた。
5. **シュミット数**：第6章は項の数に名前をつけていない。付録A も「項の数 $r$」と書いた。
6. **シュミット分解の証明の道筋**：第6章は $\hat{\rho}_{\mathrm{A}}=CC^\dagger$ のスペクトル分解から、付録A は $C^\dagger C$ のスペクトル分解（特異値分解）から出発する。結果は同じで、付録A にその旨を 1 文書いた。
7. **デルタ関数の初出**：デルタ関数は第4章ではなく第1章（`sec:01-probability`）で導入されている。`def:A-delta` は第1章を参照した。
8. **第4章の区間の幅 $\delta$**：付録A は $\epsilon$ を使った（§2）。
9. **節の参照の書き方**：本書の章は `第\ref{sec:..}節` と書いているので、付録A もそれに合わせた。
10. 第7章・第8章の本文に検算スクリプトのファイル名（`checks/ch07_bell.py` など）が残っている。これは第7・8章の改稿で処理される件と理解し、EDITOR-TODO には追記していない。

## 6. 字数

| 数え方 | 字数 |
|---|---|
| ファイル全体（数式・マークアップ・空白を含む） | 約 74,700 字 |
| 数式（`$…$`, `$$…$$`）と空白を除いた字数（他の章の報告と同じ数え方） | 約 29,800 字 |
| さらに箱の開始行・ラベル・`\ref`/`\eqref`/`\cite` の命令を除いた地の文 | 約 21,200 字 |

目安（1.5〜2.5 万字）に対して、地の文は範囲内、マークアップ込みの数え方では約 2 割超過である。節ごとの内訳（数式と空白を除く）は、A.1 約 2,100、A.2 約 3,800、A.3 約 10,100、A.4 約 3,900、A.5 約 2,600、A.6 約 2,500、A.7 約 4,100。A.3 が全体の 3 分の 1 を占めるのは、第4章から委ねられた 2 つの証明（スペクトル分解、同時対角化）を省略なしで書いたためである。削るなら、`thm:A-spectral-cor`（帰結 4 項目）と `ex:A-rotation` が候補になる。

## 7. ペルソナ通読（初学者の立場での自己査読）の指摘と対応

独立した査読者ではなく、執筆者自身が初学者の立場で全文を通読した。見つけた点と対応は次のとおり。

| # | 箇所 | 指摘 | 対応 |
|---|---|---|---|
| 1 | `def:A-linear` | 「写像」という語が未定義 | 「ケットにケットを対応させる規則」に言い換えた |
| 2 | `ex:A-vector` | $\ket{0}$, $\ket{1}$, $\ket{\pm}$ の成分が示されていない。成分の番号が 1, 2 と 0, 1 で混在 | 成分を明記し、量子ビットでは番号を 0, 1 と書くことがあると説明した |
| 3 | `thm:A-spectral-cor` の証明 (4) | $\hat{P}_1$, $\hat{P}_0$ が `eq:A-eigenprojection` の番号づけと紛らわしい | 固有値 1 の固有空間 $W$ と $\hat{P}_W$ で書き直した |
| 4 | `sec:A-trace-def` | 密度演算子が説明なしに現れる | `def:05-density` への参照を足した |
| 5 | `eq:A-xp-overlap` | 第 2 式の変形の理由がない | 完全性の挿入と $\braket{p}{x}=\braket{x}{p}^*$ を明記した |
| 6 | `tbl:A-bell` | キャプションの「その状態が各演算子の固有状態であるときの」が曖昧 | 「四つの状態はどれも三つの演算子の固有状態」と言い切った |
| 7 | `sec:A-pauli-bell` | 一重項状態の回転不変性が理由なしに述べられている | 導出を 2 文で足し、中間の等式を検算に加えた |
| 8 | `sec:A-schmidt` | 「シュミット数」が本文で未定義 | 使わず、「項の数 $r$」と書いた |
| 9 | `sec:A-simultaneous` | 「本文の証明の場合 (i)」は、第4章の改稿で番号が変わりうる | 「縮退がない場合の部分」と文言で指した |
| 10 | `ex:A-partial-trace` | 「完全に混合した状態」が第5章の用語と違う | 「完全混合状態 $\hat{I}/2$」にした |
| 11 | `sec:A-prob-quantum` | 「積 $\hat{P}_j\hat{Q}_k$ は射影演算子になる」「0 以上」の理由がない | エルミート性と冪等性の計算、`thm:A-special` の 4 への参照を足した |
| 12 | `ex:A-discretized` | 括弧書き「…の区間の幅 $\delta$ にあたる」の主語がない | 文を分け、主語（間隔 $\epsilon$）を書いた |
| 13 | `sec:A-pauli-rotation` | $\hat{U}_y(\theta)$, $\hat{U}_z(\varphi)$ が未定義 | 定義の 1 文を足した |
| 14 | `sec:A-onb` | 「完全性関係」と本文の「完全性」の対応がない | 「本文では単に完全性と呼ぶ」を足した |
| 15 | `sec:A-special` ほか | 「要請1」の手書き番号、定理と証明の間に解説段落（lint の指摘） | `要請\ref{post:1}` に直し、解説を定理の前に移した |

対応していない点：

- `sec:A-prob-quantum` の第 2 段落は約 750 字と長い。依頼の「1〜2 段落」に合わせて分割しなかった。読みにくければ「CHSH の設定（…）で、」の前で段落を分けられる。
- 冒頭の `.roadmap` の見出し（「ここまでに学んだこと」など）は章と同じ形式である。付録としては大げさに見えるかもしれない。

## 8. 未確認事項

- `nielsen2010` の note に「第 2 章に、量子力学に必要な線形代数のまとめがある」と書いた。書誌項目は `ch03.yaml` と同一だが、この内容の記述は原書で確認していない（`ch03.yaml` の note は「第 2 章で量子ビットを題材に量子力学の要請を導入する」）。本文（冒頭の段落）は章番号を書かず「該当する章」とした。
- コルモゴロフは人名のみを挙げ、文献は登録していない（書誌を確認できる既存の yaml がないため、年も書いていない）。
- `fine1982` の引用（四つの組の同時分布を周辺分布として再現する四変数の同時分布が存在しないことと CHSH 型不等式の関係）は、`ch07.yaml` の note の記述に基づく。原論文は読んでいない。
- 「実験もそれを支持する」（`sec:A-prob-quantum`）は第7章の記述に依拠し、付録A では文献を挙げていない。
- 無限次元の注意（定義域、エルミートと自己共役の区別、射影演算子によるスペクトル分解）は標準的な内容を定性的に述べたもので、定理としては述べていない。付録A の本文は「この本（フォン・ノイマン）を含め、先へ進むための文献は付録C にまとめてある」とだけ書いた。執筆中の `book/appC.md` には `vonneumann1932` と `busch1996` が載っているが、関数解析の教科書は見当たらない。無限次元の厳密な扱いの入門書を付録C に 1 冊加えるかどうかは、付録C の担当と編集者の判断に委ねる。
- PDF ビルドは未実施（HTML のみ確認）。
- `checks/appA_math.py` は有限次元の等式を数値で確かめる。フーリエ反転（$\braket{p}{p'}=\delta(p-p')$）は検算の対象外で、本文でも「証明しない」と明記した。
