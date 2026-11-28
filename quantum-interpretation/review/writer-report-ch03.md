# 執筆報告：第3章「量子状態と測定の規則 — 量子ビット」（ch:03）

- 本文：`book/ch03.md`（本文の地の文 約 3.2 万字。数式・図を除き空白を除いた文字数。目安 12,000〜20,000 字を超えたが、要請1〜4 の導入に必要な数学（複素ベクトル、内積、ブラケット、ユニタリ）の定義と、すべての要請の「なぜこの形か」の説明を省かないことを優先した）
- 文献：`book/refs/ch03.yaml`（7 件）
- 図：`figures/src/fig_03_{amplitudes,bloch,cos2,superposition,precession}.py` → `figures/fig-03-*.{svg,pdf,png}`（5 枚。すべて png を目視確認）
- 検算：`checks/ch03_states_measurement.py`（全 assert 通過）

## 0. 後続の章への最重要事項：ビームスプリッターの規約

**本書の BS の規約（本章で確定）**

- 透過振幅 $t=1/\sqrt2$、反射振幅 $r=i/\sqrt2$。行列 $\hat{B}=\tfrac{1}{\sqrt2}\begin{pmatrix}1&i\\i&1\end{pmatrix}$（式 `eq:03-bs`）。
- 配置は第2章（`fig:02-mz`）と同じ：BS1 で**反射**された光子が**上の経路**、**透過**した光子が**下の経路**を進む。位相板 $\varphi$ は**下の経路**に置く。遮蔽板・経路検出器は上の経路に置く例を使った。
- 行列計算では、光子の進行方向を量子ビットとみなす：$\ket{0}$＝水平（右向き）、$\ket{1}$＝鉛直（上向き）。初期状態 $\ket{0}$。鏡は $\hat{X}=\begin{pmatrix}0&1\\1&0\end{pmatrix}$（両経路に 1 枚ずつで共通位相は無視）、位相板は $\hat{\Phi}(\varphi)=\mathrm{diag}(e^{i\varphi},1)$。全体は $\hat{B}\hat{X}\hat{\Phi}(\varphi)\hat{B}$。BS2 の後、水平に出る光子が D0、鉛直に出る光子が D1。
- 結果：BS1＋位相板の後の状態は $\tfrac{1}{\sqrt2}(e^{i\varphi}\ket{0}+i\ket{1})$。出力は $\tfrac{i}{2}(1+e^{i\varphi})\ket{0}+\tfrac12(e^{i\varphi}-1)\ket{1}$。$\Pr(\mathrm{D0})=\cos^2(\varphi/2)$、$\varphi=0$ で 100% D0。上の経路を塞ぐと 25%/25%（吸収 50%）。
- 道筋の言葉では：D0 へは「透過 1 回＋反射 1 回」の 2 道筋（振幅 $i/2$ ずつ、和 $i$）、D1 へは「透過 2 回」「反射 2 回」（$\tfrac12-\tfrac12=0$）。
- **BS2＋検出器を BS1 直後の経路基底での測定として見ると**、D0 は $\tfrac{1}{\sqrt2}(\ket{0}+i\ket{1})$、D1 は $\tfrac{1}{\sqrt2}(\ket{0}-i\ket{1})$ への射影である（$(\hat{B}\hat{X})^\dagger\ket{0}$）。第5章（`sec:05-density`）の「BS1 と位相の後 $(\ket0+e^{i\varphi}\ket1)/\sqrt2$、BS2＋検出器は $\{\ket\pm\}$ 測定」という簡略化は、経路基底の位相の付け替え（$\ket{1}\to i\ket{1}$ と $\varphi\to-\varphi$）で本規約と等価であり、確率はすべて一致する。第5章の注記（「規約によっては相対位相のずれた基底が現れる」）で整合は取れているが、気になるなら第5章側で本規約に合わせることを提案する。
- 本文中の「本書のビームスプリッターの規約」note（`sec:03-unitary` 内）にも同じ内容を書いた。
- $\pm1/\sqrt2$ の実数流儀については、同等であることだけ述べ、採用していない。

## 1. 各節の要旨

- `sec:03-amplitude` 確率振幅という考え方：MZ 干渉計の 5 つの事実（BS1 枚で 50/50、両経路で 100% D0、片側遮蔽で 25/25、位相板で $\cos^2(\varphi/2)$、経路検出で 50/50）を、「道筋ごとに複素振幅（素子の振幅の積）、区別できない道筋は振幅を足す、絶対値の 2 乗が確率、区別できるなら確率を足す（規則 3'）」で再現する。複素数・複素共役・絶対値・位相を復習。$r$ を実数にすると確率の和が 2 になることから $r=\pm i/\sqrt2$ を導く。規則 3' の物理的根拠は第6・11・13章に予告。
- `sec:03-state-vector` 状態ベクトル：$\mathbb{C}^2$、複素内積（共役が必要な理由）、ノルム、直交、正規直交基底、ケット・ブラ・共役転置、ヒルベルト空間、要請1（ノルム 1、全体位相の同一視）、量子ビット、標準基底、確率振幅、重ね合わせ、$\ket{\pm}$, $\ket{\pm i}$ の定義。状態ベクトルの存在論的地位は第9章・第V部へ保留。
- `sec:03-born` 測定とボルンの規則：測定装置を「基底を指定すると結果を出す箱」として扱い、箱を開けるのは第11章（ハイゼンベルク切断も予告）と明示（note）。要請2（基底による測定）、確率の和が 1 の定理、展開 $\ket\psi=\sum_j\braket{e_j}{\psi}\ket{e_j}$。SG$x$ の基底を実験 2 から決め、$y$ 方向を加えると実数振幅では足りないことを示す。$\abs{\cdot}^2$ 以外が駄目な理由、グリーソンの定理への言及（第8章で文脈依存性の仮定に注意）。素朴な疑問「確率は無知では？」→第III部。
- `sec:03-projection` 測定後の状態：要請3（射影仮説）、「状態の収縮」（別名「波束の収縮」「波動関数の崩壊」を一度だけ紹介）。根拠は実験 1 の再現性。「測定は状態を変えない」では再現性と矛盾。実験 1〜3 を計算で再現（例）。説明 B（隠れた値＋擾乱）は排除されないことを明記。素朴な疑問「収縮は物理的に何か」→第12・14〜16章。
- `sec:03-bloch` ブロッホ球：任意状態を $\cos(\theta/2)\ket0+e^{i\varphi}\sin(\theta/2)\ket1$ に一意に書けることの導出、6 点の整合、$\ket{\downarrow_{\vb n}}$、半角の理由、$\cos^2(\Theta/2)=(1+\vb n\cdot\vb m)/2$ の省略なしの導出、数値例（0.854 を含む）、全体位相と相対位相、ブロッホ球の読み方の注意（正反対＝直交、$\vb n$ は矢印ではない）。インタラクティブ図 `bloch-sphere`。
- `sec:03-superposition`（核心）：$\ket{+}$ と「確率 1/2 ずつで $\ket0$ か $\ket1$」を $z$ と $x$ で比較、重みを変えても $x$ で 1/2 にしかならない、`key` ボックス。「両方の状態に同時にある」という言い方の不正確さと基底依存性。示されていないこと（隠れた変数、Bell 1966 の単一スピン模型）を明記し第III部へ。混合状態は第5章。
- `sec:03-unitary` 時間発展：線形演算子、エルミート共役、ユニタリ、内積の保存、要請4（シュレーディンガー方程式、$\hat H^\dagger=\hat H$）。線形性の根拠と限界（客観的収縮理論）、ノルム保存⇒ユニタリの証明。MZ を行列の積で再計算、本書の BS 規約 note。無限小ユニタリから $\hat H$ のエルミート性とシュレーディンガー方程式。行列の指数関数（対角化で定義）。歳差運動の例（電子 1 T で約 28 GHz）。要請3 と要請4 の対比表（観測問題の伏線）。
- `sec:03-summary`：要請1〜4 の表、実験 4 の計算（区別しない再合流＝恒等変換）、C1〜C3 の現状、summary（到達目標 3・4 への現時点の答え）、次章への接続。
- `sec:03-reading`：文献案内。

## 2. 定義した用語・記号（定義した節）

| 用語・記号 | 節 |
|---|---|
| 確率振幅（振幅）、複素共役 $z^*$、絶対値、位相 | `sec:03-amplitude` |
| 複素ベクトル、$\mathbb{C}^2$、内積（定義式 `eq:03-inner`）、ノルム $\norm{\cdot}$、直交、正規直交基底 | `sec:03-state-vector` |
| ケット $\ket{\cdot}$、ブラ $\bra{\cdot}$、共役転置、内積 $\braket{\phi}{\psi}$ | `sec:03-state-vector` |
| ヒルベルト空間 $\mathcal H$、次元 $d$ | `sec:03-state-vector` |
| 状態ベクトル（要請1）、量子ビット、$\ket0,\ket1$（$=\ket{\uparrow_z},\ket{\downarrow_z}$）、重ね合わせ、$\ket\pm$, $\ket{\pm i}$ | `sec:03-state-vector` |
| ボルンの規則（要請2）、測定装置を箱として扱う方針 | `sec:03-born` |
| 射影仮説（要請3）、状態の収縮、再現性 | `sec:03-projection` |
| ブロッホ球、$\ket{\uparrow_{\vb n}}$, $\ket{\downarrow_{\vb n}}$, $\vb n$, $(\theta,\varphi)$ | `sec:03-bloch` |
| 線形演算子、恒等演算子 $\hat I$、エルミート共役 $\hat A^\dagger$、ユニタリ演算子 $\hat U$、ユニタリ時間発展（要請4）、ハミルトニアン $\hat H$、シュレーディンガー方程式、行列の指数関数、可逆 | `sec:03-unitary` |
| エルミート演算子（$\hat H^\dagger=\hat H$ という条件として名前だけ。正式な性質は `sec:04-observable`） | `sec:03-unitary` |

## 3. ラベル一覧（他章から参照されうるもの）

- 節：`sec:03-amplitude`, `sec:03-state-vector`, `sec:03-born`, `sec:03-projection`, `sec:03-bloch`, `sec:03-superposition`, `sec:03-unitary`, `sec:03-summary`, `sec:03-reading`
- 要請：`post:1`（状態）, `post:2`（ボルンの規則・基底による測定）, `post:3`（射影仮説・基底による測定）, `post:4`（時間発展）
- 定理：`thm:03-sum`（確率の和は 1）, `thm:03-norm-unitary`（ノルムを保つ線形演算子はユニタリ）
- 例：`ex:03-inner`, `ex:03-born`, `ex:03-sg-sequence`（実験 1〜3 の計算）, `ex:03-cos2`
- 図：`fig:03-amplitudes`, `fig:03-bloch`（interactive="bloch-sphere"）, `fig:03-cos2`, `fig:03-superposition`, `fig:03-precession`
- 表：`tbl:03-two-evolutions`（要請3 と要請4 の対比）, `tbl:03-postulates`（要請1〜4 一覧）
- 式：`eq:03-mz-d1`, `eq:03-mz-phase`（$\cos^2(\varphi/2)$）, `eq:03-inner`, `eq:03-braket-props`, `eq:03-qubit`, `eq:03-pm`（$\ket\pm,\ket{\pm i}$）, `eq:03-born`（ボルンの規則）, `eq:03-expansion`（基底展開）, `eq:03-bloch-state`, `eq:03-n`, `eq:03-bloch-down`, `eq:03-cos2`（$\cos^2(\Theta/2)=(1+\vb n\cdot\vb m)/2$）, `eq:03-mixture-x`, `eq:03-unitary-inner`, `eq:03-unitary-evolution`, `eq:03-schrodinger`, `eq:03-bs`（BS 行列）, `eq:03-mz-matrix`, `eq:03-unitary-exp`, `eq:03-H-spin`

## 4. NOTATION への追加提案・OUTLINE からの変更

- 追加記号（本章で定義）：$\hat B$（ビームスプリッター）, $\hat X$（鏡。第4章で $\hat\sigma_x$ と同じ行列であることを注意）, $\hat\Phi(\varphi)$（位相板）, $t, r$（透過・反射振幅）, $\mathbb{C}^2$, $\mathrm{diag}(\cdot)$。NOTATION §2.1 への追加を提案する。
- $\ket{e_j}$ を一般の正規直交基底の記号として使った（NOTATION にない）。
- 「上の経路／下の経路」：第2章の呼び方に合わせた（当初「経路 A/B」としたが改めた）。
- 要請2・3 の一般形（第4章）は、ラベル `post:2-general`, `post:3-general`（`number="2"`, `"3"`）とした。FORMAT の例は `post:1` 形式のみなので、ビルド担当の確認を求める。
- OUTLINE からの変更：
  - `sec:03-superposition` の比較図として `fig-03-superposition`（棒グラフ）を追加。OUTLINE の `fig-03-two-evolutions` は表 `tbl:03-two-evolutions` で代替した（OUTLINE で表でよいと明記）。
  - `sec:03-reading`（文献案内）節を追加（STYLE §6.3）。
  - 規則 3'（区別できるときは確率を足す）を `sec:03-amplitude` に明示的に置いた。正当化は第6・11・13章に予告。

## 5. 確認できなかった事実・他章への注意

- Web 検索はこの環境では使えなかった（ノート A〜C と同じ）。書誌はすべて Crossref API（DOI 指定）で照合した。SEP 2 項目は WebFetch で本文を確認した（第4章報告参照）。
- 電子スピンの歳差周波数「1 T で約 28 GHz」は $g_e\mu_B B/h$ を CODATA 値で計算した（検算スクリプト）。
- `sec:03-born` の「$y$ 方向と複素数」は、$z,x,y$ の対称性（直交する 2 方向の間では 50% ずつ）を仮定した議論である。実験事実としての出典は付けていない。
- `sec:03-bloch` の「$\ket{\uparrow_{\vb n}}$ は $\vb n$ 方向の SG 装置で確実に $+1$」は、6 点の整合と第4章の $\hat{\vb\sigma}\cdot\vb n$ の固有ベクトルで支える形にし、形式の一部として受け入れると明記した。
- 第5章への注意：本章 `sec:03-superposition` で「準備 (b)」（コインで $\ket0/\ket1$）を使った。第5章冒頭の装置 (b) と同じものである。
- 第6章への注意：`sec:03-amplitude` の規則 3'（経路を区別できると確率を足す）と、`sec:03-unitary` の遮蔽板の扱い（ユニタリでは表せない）を、第6・11章で回収してほしい。
- 第8章への注意：`sec:03-born` でグリーソンの定理に触れ、「文脈によらない」仮定が含まれることを予告した。
- 第10章への注意：「量子力学に複素数は不可欠か」は第10章のコラムで触れると予告した（OUTLINE どおり）。
- 第11章への注意：`sec:03-born` の note で「量子力学で記述する部分と箱として扱う部分の境界は第11章でハイゼンベルク切断と呼ばれる」と予告した。

## 6. ペルソナ通読で見つけた問題と対応

（下に記載）
