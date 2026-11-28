# 執筆報告：第5章「混合状態と密度演算子」（`book/ch05.md`、ラベル `ch:05`）

## 0. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/ch05.md`（全体 約 44,600 字、数式・図・参照を除いた地の文 約 17,700 字） |
| 文献 | `book/refs/ch05.yaml`（7 件） |
| 図 | `figures/fig-05-two-sources`、`fig-05-mz-mixed`、`fig-05-bloch-ball`（`interactive="bloch-sphere"`）、`fig-05-simplex-vs-ball`（各 svg/pdf/png。スクリプトは `figures/src/fig_05_*.py`） |
| 検算 | `checks/ch05_density.py`（全 assert 通過） |

`build/build.py html` で ch05 に関する警告は 0 件（文献の label を ch03.yaml に合わせた後）。

## 1. 設計メモ（節ごと）

| 節 | ミナトが知っていること | 新たに定義するもの | 例・図・式 | 想定した素朴な疑問 |
|---|---|---|---|---|
| motivation | 状態ベクトル、ボルンの規則、$\ket\pm$、古典の混合状態 | （なし） | 装置 (a)(b)、図 two-sources | 「(b) は本当は $\ket0$ か $\ket1$ なのだから状態ベクトルでよいのでは」（question） |
| density | 外積、射影、スペクトル分解、完全性 | トレース、巡回性、アンサンブル、密度演算子／密度行列、半正定値、純粋状態／混合状態／完全混合状態、純粋度、明瞭度 | (a)(b)(c) の行列、MZ 干渉計（第3章の BS 規約）、図 mz-mixed | 非対角成分の意味 |
| bloch-ball | パウリ行列、ブロッホ球の表面 | ブロッホベクトル（NOTATION の $\vb r$）、状態トモグラフィー | 表 examples、炉から出た銀原子、トモグラフィーの数値例、図 bloch-ball | （本文で処理） |
| nonunique | 単体（第1章） | （なし。HJW の分類を note で紹介） | $\hat I/2$ の諸分解、$\vb r=(0,0,1/2)$ の 3 通りの分解、図 simplex-vs-ball | 「準備の経緯で本当の状態が違うなら密度演算子は不完全では」（question） |
| dynamics | 要請3・4、シュレーディンガー方程式、ベイズの定理、リウヴィル方程式 | フォン・ノイマン方程式、選択的測定、非選択的測定 | 歳差運動、$\hat\rho_{\mathrm c}$ の測定、$\ket+\to\hat I/2$、表 postulates | 「非対角成分はどこへ消えたのか」（question） |
| summary | — | — | 表 superposition-vs-mixture、C1〜C5、到達目標 2・3 | — |

## 2. 各節の要旨（後続章の執筆者向け）

- **sec:05-motivation**：毎回 $\ket+$ を準備する装置 (a) と、コインで $\ket0$/$\ket1$ を準備する装置 (b) を比べ、量子力学に 2 種類の確率（準備についての無知／ボルンの規則）があることを示す。両方を扱う状態の記述が必要になる。
- **sec:05-density**：トレースとその巡回性・基底非依存性を定義・証明し、アンサンブルから密度演算子 $\hat\rho=\sum_kp_k\ketbra{\psi_k}{\psi_k}$ を導く。$\Pr(a_j)=\Tr(\hat\rho\hat P_j)$、$\expval{\hat A}=\Tr(\hat\rho\hat A)$。エルミート・半正定値・トレース 1 の特徴づけ（逆も成立）、純粋度 $\Tr\hat\rho^2$ による純粋状態の判定。MZ 干渉計で、非対角成分が干渉縞の明瞭度 $V=2\abs{\rho_{01}}$ を決めることを計算する。
- **sec:05-bloch-ball**：$\hat\rho=\tfrac12(\hat I+\vb r\cdot\hat{\vb\sigma})$、$\abs{\vb r}\le1$。$r_k=\expval{\hat\sigma_k}$、固有値 $(1\pm\abs{\vb r})/2$、純粋度 $(1+\abs{\vb r}^2)/2$、$\Pr(\pm1\mid\vb n)=\tfrac12(1\pm\vb r\cdot\vb n)$。混合はブロッホベクトルの重心。炉から出た銀原子は $\hat I/2$。トモグラフィーの数値例。
- **sec:05-nonunique**：同じ $\hat\rho$ を与えるアンサンブルが無数にあり、測定で区別できないこと（key）。古典の単体との対比。状態＝準備手続きの同値類。C3 の後半が破れる。
- **sec:05-dynamics**：$\hat\rho\to\hat U\hat\rho\hat U^\dagger$（フォン・ノイマン方程式、純粋度保存）、選択的測定 $\hat P_j\hat\rho\hat P_j/\Pr(a_j)$ をベイズ更新から導出、非選択的測定 $\sum_j\hat P_j\hat\rho\hat P_j$（非対角成分が消え、ユニタリでは書けない）。要請の密度演算子版の表。
- **sec:05-summary**：重ね合わせと混合の対照表、C1〜C5 の現状、到達目標 2・3 の暫定的な答え、第6章への接続。**sec:05-reading**：文献案内。

## 3. この章で定義した用語・記号

| 用語・記号 | 定義箇所 |
|---|---|
| トレース $\Tr$、巡回性 | sec:05-density、式 eq:05-trace、定理 thm:05-trace-cyclic |
| アンサンブル $\{p_k,\ket{\psi_k}\}$ | sec:05-density |
| 密度演算子 $\hat\rho$／密度行列 | 定義 def:05-density |
| 半正定値 $\hat M\ge0$ | 定義 def:05-positive |
| 純粋状態／混合状態／完全混合状態 | 定義 def:05-pure-mixed |
| 純粋度 $\Tr\hat\rho^2$ | sec:05-density（定理 thm:05-purity の後） |
| クロネッカーのデルタ $\delta_{kl}$ | 定理 thm:05-purity の証明 |
| 行列成分 $\rho_{jk}=\bra j\hat\rho\ket k$ | sec:05-density（例の小節） |
| 干渉縞の明瞭度（visibility） | sec:05-density（干渉計の例） |
| ブロッホベクトル $\vb r$、ブロッホ球（内部を含む） | sec:05-bloch-ball、式 eq:05-bloch-rho |
| 状態トモグラフィー | sec:05-bloch-ball |
| フォン・ノイマン方程式 | sec:05-dynamics、式 eq:05-von-neumann |
| 選択的測定／非選択的測定 | sec:05-dynamics、式 eq:05-selective／eq:05-nonselective |

## 4. ラベル一覧（他章から参照されうるもの）

- 節：`sec:05-motivation`, `sec:05-density`, `sec:05-bloch-ball`, `sec:05-nonunique`, `sec:05-dynamics`, `sec:05-summary`, `sec:05-reading`
- 定義：`def:05-density`, `def:05-positive`, `def:05-pure-mixed`
- 定理：`thm:05-trace-cyclic`, `thm:05-converse`（3 性質による特徴づけ）, `thm:05-purity`（純粋状態の判定）
- 式（主なもの）：`eq:05-density`（密度演算子）, `eq:05-prob-rho`（$\Pr=\Tr\hat\rho\hat P$）, `eq:05-expval-rho`, `eq:05-trace-outer`, `eq:05-expval-trace`, `eq:05-bloch-rho`, `eq:05-bloch-expval`, `eq:05-bloch-prob`（$\tfrac12(1\pm\vb r\cdot\vb n)$）, `eq:05-bloch-purity`, `eq:05-bloch-mix`, `eq:05-nonunique`（$\hat I/2$ の 2 通りの分解）, `eq:05-unitary`, `eq:05-von-neumann`, `eq:05-selective`, `eq:05-nonselective`（非選択的測定）, `eq:05-mz-prob`
- その他の式：`eq:05-trace`, `eq:05-cyclic`, `eq:05-trace-basis`, `eq:05-rho-a`, `eq:05-rho-b`, `eq:05-rho-c`, `eq:05-prob-plus`, `eq:05-pauli-trace`, `eq:05-bloch-eigen`, `eq:05-pure-bloch`
- 図：`fig:05-two-sources`, `fig:05-mz-mixed`, `fig:05-bloch-ball`, `fig:05-simplex-vs-ball`
- 表：`tbl:05-examples`, `tbl:05-postulates`（要請1〜4 の密度演算子版）, `tbl:05-superposition-vs-mixture`

## 5. NOTATION.md への追加提案

- **純粋度** $\Tr\hat\rho^2$（purity）。第10章のエントロピーと並べて使われる可能性がある。
- **選択的測定／非選択的測定**（selective / nonselective measurement）と式 $\sum_j\hat P_j\hat\rho\hat P_j$。第11・13章で使われるはず。
- **アンサンブル** $\{p_k,\ket{\psi_k}\}$。
- **明瞭度**（visibility）。第11・13章の干渉の消失の議論で同じ語を使うことを推奨。
- **フォン・ノイマン方程式** $i\hbar\,\dd\hat\rho/\dd t=[\hat H,\hat\rho]$。
- 行列成分 $\rho_{jk}=\bra j\hat\rho\ket k$。
- 転置の記号 $^{\mathsf T}$（列ベクトルを $(1,0)^{\mathsf T}$ と書くのに使用）。

## 6. OUTLINE からの変更点・補足

- OUTLINE の内容はすべて含めた。追加：直交しない状態の混合（装置 (c)）を全節で使い回す例として導入し、固有値分解と元のアンサンブルが異なること（分解の非一意性の予告）を示した。
- 干渉計の例は、第3章（`sec:03-amplitude`）の規約（透過 $1/\sqrt2$、反射 $i/\sqrt2$、経路 A/B、経路 B に位相板）に合わせ、経路 B の基底ベクトルに位相 $i$ を掛けたものを $\ket1$ とすることで D0 ↔ $\ket+$、D1 ↔ $\ket-$ となる形にした（検算済み）。第11・13章で干渉計を扱う執筆者は、この対応を使える。
- 第1章の「混合状態」と同じ語を量子にも使っている（NOTATION どおり）。
- 一般の測定（POVM）でも確率が $\hat\rho$ だけで決まることを note で予告した（記号 $\hat E_m$ は第11章で定義と明記）。

## 7. 確認できなかった事実・他章への注意

- 書誌はすべて Crossref API で確認（Fano 1957、Hughston–Jozsa–Wootters 1993、Schrödinger 1936、James et al. 2001、Peres 1993、Nielsen–Chuang）。Web 検索ツールはこの環境では使えなかった（access denied）。
- Schrödinger 1936 が「一方の系の測定で他方のアンサンブルを選べる」ことを論じている点は、出版社ページの冒頭部分（WebFetch）で確認した。
- トモグラフィーの数値例（912/497/655 回）は仮想的なもので、本文にその旨を書いた。James et al. 2001 が最尤推定を扱うことは記憶に基づく（論文の存在と書誌は確認済み）。本文では「物理的な密度行列の範囲で最もデータに合うものを選ぶ方法も、上の文献で扱われている」とだけ書いた。
- **第11章の執筆者へ**：非選択的測定の式 `eq:05-nonselective` と、「非対角成分はどこへ消えたのか」の question で、系と装置の相関として残ることを予告した。
- **第12章の執筆者へ**：「ユニタリ発展は純粋度を変えない（純粋状態を混合状態に移さない）」を sec:05-dynamics で強調し、第12章で重要になると予告した。
- **第9章の執筆者へ**：「状態は準備手続きの同値類」「準備の経緯の違いは粒子に物理的な違いを残すか」という問いを第9章へ送った（question box）。
- **第10章の執筆者へ**：到達目標 2 への暫定的な答えを summary に書いた。情報量としての扱いを第10章に委ねている。
- 第4章 `eq:04-bloch-expval`（純粋状態で期待値＝$\vb n$）を引用し、`eq:05-bloch-expval` がその混合状態への拡張であると書いた。

## 8. ペルソナ（ミナト）による通読で見つけた問題と対応

| # | 箇所 | ミナトの反応 | 対応 |
|---|---|---|---|
| 1 | roadmap・sec:05-motivation | 「第1章」が手書きの章番号（FORMAT 違反） | `第\ref{ch:01}章` に置換 |
| 2 | motivation の目標リスト | 「区別できない準備（…）ではなく、どんな測定でも…」が何を言いたいのか分からない | 「どんな測定でも区別できない準備には同じ対象、ある測定で区別できる準備には異なる対象」と書き直した |
| 3 | 最初の question | 「$\ket+$ 以外の状態ベクトルなら代用できるのでは」 | $z$ で 1/2 ずつになる純粋状態は赤道上の点に限られ、どれもその方向で確率 1 になる、という論証を追加 |
| 4 | トレースの基底非依存性 | 「新しい基底での行列は $U^\dagger AU$」の根拠がない | 基底の展開係数 $U$ から成分 $(U^\dagger AU)_{jk}$ を導く式を追加 |
| 5 | 式 eq:05-expval-trace の導出 | 「$\ket\phi$ を $\hat A^\dagger\ket\psi$ に置き換える」が追えない | 置き換えの説明を削除し、直接計算だけを残した |
| 6 | 純粋度の最小値 $1/d$ | 証明がない | $\sum_k(\lambda_k-1/d)^2=\Tr\hat\rho^2-1/d$ による証明を追加 |
| 7 | 干渉計の例 | 第3章の BS の規約（反射で $i/\sqrt2$）と食い違う簡略化をしていた | 第3章の規約から出発し、基底の位相の選び直しで $\ket{\psi_\varphi}$ と D0↔$\ket+$ を導く形に書き直し、検算を追加 |
| 8 | パウリ行列の積 | 引用先が交換子の節だった（第4章では積の公式は sec:04-pauli） | 参照先を修正 |
| 9 | $r_k=\expval{\hat\sigma_k}$ | 第4章で似た式を見た気がする | 第4章の式 `eq:04-bloch-expval` との関係を明記 |
| 10 | 炉から出た原子 | 「どの方向でも等分される」は推測なのか事実なのか | 第2章（sec:02-sg）の記述を引いて実験事実として書き直した |
| 11 | フォン・ノイマン方程式とリウヴィル方程式 | 第1章のどの式か | `eq:01-liouville`、`eq:04-dirac` を明示的に参照 |
| 12 | 選択的測定の導出 | ベイズの定理はどこで学んだか | `eq:01-bayes` を参照 |
| 13 | 非選択的測定の例 | 「実験 3（SG$z$ の後に SG$x$）と同じ構造」は実験 3 の内容と合わない | 「途中に SG$x$ を挟むと $z$ の値が 1/2 ずつに戻った実験 3 と、$z$ と $x$ の役割を入れ替えた同じ構造」と正確に書き直した |
| 14 | 炉の段落の末尾 | 「前節の結果から」がどの結果か不明 | 不要な参照を削除 |
| 15 | ボックスの書式 | `::: theorem {#…}` は FORMAT の形式でない | すべて `::: {.theorem #… title="…"}` 形式に統一 |

日本語の点検：「することができる」「実は」などの禁止・非推奨表現は 0 件（機械的検索と通読）。「それは」で始まる文を一部書き換えた。
