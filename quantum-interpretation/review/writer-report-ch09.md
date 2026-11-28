# 執筆報告：第9章「量子状態は実在か知識か — PBR 定理」（`book/ch09.md`、ラベル `ch:09`）

## 0. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/ch09.md`（地の文 約 2.8 万字。数式・図・参照を除き空白を除いた文字数。目安 20,000 字を超えたが、トイモデル・KS 模型の積分・PBR の証明を省略しないことを優先した） |
| 文献 | `book/refs/ch09.yaml`（17 件。すべて Crossref／arXiv API で書誌を照合） |
| 図 | `figures/src/fig_09_{ontic_epistemic,toy,ks_model,pbr}.py` → `figures/fig-09-{ontic-epistemic,toy,ks-model,pbr}.{svg,pdf,png}`（4 枚。すべて png を目視確認） |
| 検算 | `checks/ch09_psi_ontology.py`（全 assert 通過） |

`build/build.py html` で ch09 に関する警告は 0 件（第8章の `sec:08-*` ラベルは第8章原稿の進行により解決済み）。

## 1. 設計メモ（節ごと）

| 節 | ミナトが知っていること | 新たに定義するもの | 例・図・式 | 想定した素朴な疑問 |
|---|---|---|---|---|
| two-views | 相空間の点と統計的状態（第1章）、手袋、要請3、分解の非一意性、ステアリング | 存在的状態／認識的状態 | 例 $\ket0$/$\ket+$ の識別不可能性（成功確率 3/4）、干渉 | 「哲学の問題では？」（question） |
| toy | ビット、SG 逐次測定の説明 A/B（第2章） | トイモデル、知識均衡原理、$a\vee b$ | 図 toy、実験 3 の再現、複製不可能性の証明（定理）、相関状態 $(1,1)\vee\cdots$、表 toy | （本文で処理） |
| ontological | 第7章の $\lambda,\mu$、(I) | 存在論的モデル、応答関数、重なり、ψ存在的／ψ認識的、ψ完全／ψ補完 | 古典力学・LHV・トイモデル・値の割り当てを例として、例 trivial、図 ontic-epistemic | — |
| ks-model | ブロッホ球、$\cos^2(\Theta/2)$、ベルの模型（第7章） | コッヘン–シュペッカー模型 | 定理 ks（射影座標による省略なしの積分）、図 ks-model、数値例 | — |
| pbr | ベル状態、テンソル積の内積、積状態の判定 | (O), (PI)、PBR の測定 $\ket{\eta_k}$ | 定理 pbr、5 ステップの証明、直交性・内積の全確認、確率の表、図 pbr、一般化の概略 | 「KS 模型は ψ認識的だったのに矛盾しないのか」（question） |
| implications | (L)(I)、表 tbl:07-exits | 「認識的」の意味 1・意味 2 | 排除される／されない (a)〜(d)、関連結果、表 interpretations | — |
| summary | — | — | 3 定理の総括表、C1・C3・C5、到達目標 3 | — |

## 2. 各節の要旨（後続章の執筆者向け）

- **sec:09-two-views**：古典力学の 2 種類の状態（相空間の点／確率分布）から存在的状態・認識的状態を定義。$\ket\psi$ を認識的と見たい理由 (a) 収縮＝ベイズ更新、(b) 直交しない状態の識別不可能性（例\ref{ex:09-zero-plus}：射影測定で確実に区別できない証明、$z$ 測定で 3/4）、(c) 分解の非一意性とステアリング。存在的と見たい理由は干渉とシュレーディンガー方程式。問いを「模型の存在」の問題に書き直す（question）。
- **sec:09-toy**：スペッケンズのトイモデル。4 存在的状態、知識均衡原理、6 状態と量子ビットの対応（式 `eq:09-toy-states`、Spekkens の規約）、測定と擾乱（第2章の実験 3 を再現。存在的状態を $(s_z,s_x)$ と読めば第2章の説明 B そのもの）、識別不可能性（3/4 は再現、0.854 は再現しない）、分解の非一意性、**複製不可能性の証明（定理 `thm:09-toy-no-cloning`、任意の確率的装置について）**、2 系の相関状態とステアリング・信号不可能性、再現できないこと（ベル、文脈依存性、連続性）。表 `tbl:09-toy`、key。
- **sec:09-ontological**：存在論的モデルの定義（`def:09-ontological-model`、再現条件 `eq:09-reproduce`）。測定の独立性が枠組みに含まれることを明記。古典力学・LHV・トイモデル・値の割り当てが例。重なりの定義、ψ存在的／ψ認識的（`def:09-psi-ontic`）、直交する状態は重ならないこと、自明な例 $\lambda=\ket\psi$（例 `ex:09-trivial`）、ψ完全／ψ補完（ボーム力学）、重なりが識別不可能性を説明すること。
- **sec:09-ks-model**：KS 模型（例 `ex:09-ks`、式 `eq:09-ks-mu`, `eq:09-ks-xi`）。規格化、定理 `thm:09-ks`（$\cos^2(\Theta/2)$ の再現）を射影座標 $(x,y)$ への変数変換（ヤコビアン $\cos\theta\sin\theta$）と半楕円の面積で省略なく証明。$\ket0$ と $\ket+$ の重なりの重み 1/2。測定後の再分配（擾乱）。3 次元以上では決定論的・非文脈的には拡張できないが、ψ認識的モデル自体は作れる（Lewis 2012, Aaronson 2013）。
- **sec:09-pbr**：仮定 (O)・(PI)（局所性・決定論は仮定しないことを明記）、定理 `thm:09-pbr`。$\ket0$/$\ket+$ の証明を 5 ステップで（重なり $\Delta$、$\Delta\times\Delta$ の正の確率、PBR 基底 `eq:09-pbr-basis` の成分表示と 6 つの内積、4 つの直交性 `eq:09-pbr-zero`、応答関数の和が 0 になる矛盾）。$\ket{\eta_1}=\ket{\Psi^+}$, $\ket{\eta_4}=\ket{\Phi^-}$。一般の 2 状態は $n$ 系で $2^{1/n}-1\le\tan(\theta/2)$（概略）。雑音への頑健性と実験（イオン、光子、2025 年の超伝導プレプリント）。
- **sec:09-implications**：排除されるもの（(O)・(PI) のもとでの ψ認識的モデル）。「認識的」の意味 1（$\lambda$ についての知識：PBR の対象）と意味 2（測定結果についての知識：対象外）を key で区別。排除されない道 (a) (O) を捨てる、(b) (PI) を捨てる、(c) 測定の独立性を捨てる（逆向き因果）、(d) ψ存在的を受け入れる。関連結果（Hardy 2013、Colbeck–Renner 2012 とその仮定の強さ、Barrett ら 2014 の重なりの上限）。解釈の分類表 `tbl:09-interpretations`。
- **sec:09-summary**：3 定理の総括表 `tbl:09-three-theorems`、古典的な説明に残る道（非局所的・文脈依存的・ψ存在的＝ボーム力学、または $\lambda$ を立てない）、C1・C3・C5 の現状、summary（到達目標 3 の更新）、次章への接続。**sec:09-reading**：文献案内。

## 3. 定義した用語・記号

| 用語・記号 | 定義箇所 |
|---|---|
| 存在的状態／認識的状態 | 定義 `def:09-ontic-epistemic`（sec:09-two-views） |
| トイモデル、知識均衡原理、$a\vee b$（「$a$ か $b$ のどちらか」の認識的状態） | sec:09-toy、定義 `def:09-knowledge-balance` |
| 存在論的モデル、存在的状態の集合 $\Lambda$、$\mu_\psi(\lambda)$、応答関数 $\xi(k\mid\lambda,M)$、「量子力学の予言を再現する」 | 定義 `def:09-ontological-model` |
| 分布の重なり | sec:09-ontological（定義 psi-ontic の直前） |
| ψ存在的／ψ認識的 | 定義 `def:09-psi-ontic` |
| ψ完全／ψ補完 | sec:09-ontological（例 trivial の後） |
| コッヘン–シュペッカー模型 | 例 `ex:09-ks` |
| (O) 存在論的モデルの枠組み、(PI) 準備の独立性 | sec:09-pbr、式 `eq:09-pi` |
| PBR の測定の基底 $\ket{\eta_1},\dots,\ket{\eta_4}$ | 式 `eq:09-pbr-basis`（応答関数 $\xi$ との衝突を避けて $\eta$ にした） |
| 「認識的」の意味 1／意味 2 | sec:09-implications |
| $\Delta$（重なりの集合） | sec:09-pbr の証明内のみ |

## 4. ラベル一覧

- 節：`sec:09-two-views`, `sec:09-toy`, `sec:09-ontological`, `sec:09-ks-model`, `sec:09-pbr`, `sec:09-implications`, `sec:09-summary`, `sec:09-reading`
- 定義：`def:09-ontic-epistemic`, `def:09-knowledge-balance`, `def:09-ontological-model`, `def:09-psi-ontic`
- 定理：`thm:09-toy-no-cloning`, `thm:09-ks`, `thm:09-pbr`
- 例：`ex:09-zero-plus`（$\ket0$/$\ket+$ の識別不可能性）, `ex:09-trivial`, `ex:09-ks`
- 式：`eq:09-toy-states`, `eq:09-toy-correlated`, `eq:09-reproduce`, `eq:09-ks-mu`, `eq:09-ks-xi`, `eq:09-ks-born`, `eq:09-ks-area`, `eq:09-pi`, `eq:09-pbr-basis`, `eq:09-pbr-zero`
- 図：`fig:09-ontic-epistemic`, `fig:09-toy`, `fig:09-ks-model`, `fig:09-pbr`
- 表：`tbl:09-toy`（トイモデルが再現する／しない現象）, `tbl:09-interpretations`（量子状態の地位による解釈の分類）, `tbl:09-three-theorems`（3 定理の総括）

## 5. NOTATION への追加提案・OUTLINE からの変更

- 追加提案：$a\vee b$（トイモデルの認識的状態）、$\ket{\eta_k}$（PBR の基底。章内のみ）、ψ完全／ψ補完（ψ-complete / ψ-supplemented）、「分布の重なり」、知識均衡原理。
- 「存在的状態の集合 $\Lambda$」「$\mu_\psi(\lambda)$」「$\xi(k\mid\lambda,M)$」は NOTATION どおり。積分は第7章に合わせて $\int_\Lambda\dd\lambda\,\mu(\lambda)\cdots$ の順で書いた。KS 模型の $\lambda$ は第7章のベルの模型と同じく単位ベクトルを太字にせず $\lambda$ と書いた。
- OUTLINE からの変更・追加：
  - トイモデルの複製不可能性を、任意の確率的装置について成り立つ小さな定理として証明した（OUTLINE は「再現できること」の列挙のみ）。PBR の証明と同じ「重なり」の論法の予行になるため。
  - トイモデルの存在的状態が第2章の説明 B の $(s_z,s_x)$ と同じであることを指摘し、実験 3 を手順どおりに再現した。
  - 存在論的モデルの例として第8章の値の割り当てを加えた。ψ完全／ψ補完の区別を加えた（第V部の分類表で使うため）。
  - KS 模型の積分は、球座標ではなく「上半球を真上から見た射影座標」への変数変換で行った（密度 $\cos\theta/\pi$ がちょうどヤコビアンを打ち消し、面積計算に帰着するため、省略なしでも短く追える）。検算は極座標の二重積分・射影座標の積分・モンテカルロの 3 通り。
  - 「関連する結果」に、Barrett ら 2014 の重なりの上限（(PI) なし、3 次元以上）を加えた。
  - 解釈の分類表には、OUTLINE の 3 区分に ψ完全と ψ補完の区別を加えて 4 行にした。統計的解釈（アンサンブル解釈）の位置づけは第V部に送った（OUTLINE part5 の注意に従い、ここでは断定しない）。
  - `sec:09-reading`（文献案内）を追加。

## 6. 確認できたこと・できなかったこと、他章への注意

- **Web 検索ツールはこの環境で使えた**（他の執筆者の報告とは異なる）。PBR 原論文の内容（基底 $\xi_1\dots\xi_4$、一般化の条件 $2^{1/n}-1\le\tan(\theta/2)$ と $\ket{\psi_{0,1}}$ のパラメータ化、仮定の文言、局所性・決定論を仮定しないこと、雑音への頑健性 $D\ge1-2\sqrt[n]{\epsilon}$、Lewis ら 2012 への言及）は ar5iv の本文で確認した。
- スペッケンズのトイモデルの 6 状態と量子ビットの対応、測定後の擾乱の規則（「そのまま」か「入れ替え」を等確率）、相関状態 $(1\cdot1)\vee(2\cdot2)\vee(3\cdot3)\vee(4\cdot4)$ が最大エンタングル状態の類似物であること、再現する現象の一覧は ar5iv の本文（要旨・III 節・IV 節）で確認した。トイモデルの複製不可能性の証明（定理 `thm:09-toy-no-cloning`）は本章独自の簡単な証明であり、Spekkens の論文の証明とは異なる可能性がある（論文の IV E 節は取得できた範囲では読めなかった）。
- KS 模型が Kochen–Specker 1967 の論文に含まれることは、Aaronson ら 2013 の要旨（"Kochen and Specker ... constructed an elegant psi-epistemic theory for Hilbert space dimension d=2"）で確認した。分布の形 $\tfrac1\pi\vb n\cdot\lambda$（半球上）は Harrigan–Spekkens 2010 の提示による（原論文の記法は未照合）。
- Barrett ら 2014 の結果の要約（3 次元以上で「量子の重なり＝古典の重なり」となるモデルは不可能、重なりの上限）は arXiv 要旨に基づく。「次元が大きくなるにつれて重なりはいくらでも小さく」は研究ノート A・Leifer 総説の要約に基づく記述であり、原論文の定理の正確な形（次元依存性）は未照合。
- Colbeck–Renner の仮定の強さについての評価は研究ノート A（Leifer 総説の要約）に基づく。
- Yang–Yuan–Barnes 2025（arXiv:2510.11213）は査読誌掲載を確認していない（本文・yaml に明記）。
- **第7章の執筆者へ**：`sec:07-lhv` の「$\lambda$ を一重項状態そのものとすれば量子力学もこの記述の一つ」を例 `ex:09-trivial` で引用した。`tbl:07-exits`、`thm:07-chsh`、`eq:07-I`, `eq:07-lhv`、`ex:07-bell-model` を参照している。
- **第8章の執筆者へ**：`sec:08-mermin-square`、`sec:08-meaning`、`sec:08-ks-gleason`（2 次元では非文脈的な値の割り当てが可能、の記述）を参照している。KS 模型（本章）が「2 次元での非文脈的な値の割り当て」の確率的な版であることを書いたので、第8章の 2 次元の構成と矛盾しないか確認してほしい。
- **第10章（本執筆者）との接続**：トイモデルの表 `tbl:09-toy` は第10章の比較表 `tbl:10-comparison` に取り込んだ。例 `ex:09-zero-plus` の 0.75 と、第10章のヘルストロム限界 0.854 を対にしている。
- **第11章の執筆者へ**：第9章では測定は射影測定だけを使い、POVM は使っていない。PBR の測定は「2 量子ビットにまたがる射影測定」として扱った。
- **第14〜16章の執筆者へ**：「認識的」の意味 1／意味 2 の区別を key に置いた。QBism などの $\lambda$ を立てない立場を「(O) を受け入れないので PBR の対象外」と書いた。コペンハーゲン解釈には特定の主張を帰さず、「いわゆるコペンハーゲン解釈（第14章）の系譜に連なる操作的・認識論的な立場」とだけ書いた。統計的解釈と PBR の関係は第14章に委ねた。ボーム力学＝ψ補完、多世界・収縮理論＝ψ完全と分類した（表 `tbl:09-interpretations`）。**第15章の `sec:15-overview` が「3 つとも ψ存在的」と書く予定と整合する**。
- 3 定理の総括表 `tbl:09-three-theorems` で、ベルの定理の「捨てる候補」に「結果が一つに定まること」（多世界）を含めた（第7章の表 `tbl:07-exits` と整合）。

## 7. ペルソナ（ミナト）による通読で見つけた問題と対応

（下に記載）
