# 執筆報告：第10章「情報理論から見た量子力学」（`book/ch10.md`、ラベル `ch:10`）

## 0. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/ch10.md`（地の文 約 3.0 万字。目安を超えたが、情報理論を一から導入し、テレポーテーションの恒等式・ヘルストロム限界・gbit の証明を省略しないことを優先した） |
| 文献 | `book/refs/ch10.yaml`（39 件。他章と共通の key は既存の yaml の記載をそのまま写した） |
| 図 | `figures/src/fig_10_{binary_entropy,discrimination,teleportation,state_spaces,three_layers}.py` → `figures/fig-10-*.{svg,pdf,png}`（5 枚。すべて png を目視確認。OUTLINE の任意の `fig-10-superdense` は作らず、式と本文で済ませた） |
| 検算 | `checks/ch10_information.py`（全 assert 通過） |

`build/build.py html` で ch10 に関する警告は 0 件。

## 1. 設計メモ（節ごと）

| 節 | ミナトが知っていること | 新たに定義するもの | 例・図・式 | 想定した素朴な疑問 |
|---|---|---|---|---|
| classical-info | ビット（第1章）、確率の規則、同時・周辺分布、手袋 | 確率変数、$\log$＝底 2、シャノンエントロピー、2 値エントロピー、同時・条件付きエントロピー、相互情報量、古典情報の 4 性質 | 4 記号の符号（1.75）、偏ったコイン 0.469、手袋のエントロピー、図 binary-entropy、表 classical-properties | — |
| qubit-vs-bit | ブロッホ球、射影測定、トモグラフィー | ホレボ限界（主張）、ヘルストロム限界 | 定理 nonorthogonal、式 helstrom の導出、$\ket0$/$\ket+$ で 0.854、図 discrimination | 「読み出せない連続パラメータは本当にあるのか」（question） |
| no-cloning | ユニタリ・内積の保存、テンソル積、信号不可能性 | 複製装置、複製不可能定理、CNOT（第11章と同じ記法）、BB84、傍受・再送攻撃 | 2 通りの証明、装置込みの一般化、直交状態の複製、ハーバートの提案、表 bb84（25%） | 「測ってから作り直せば？」（本文で処理） |
| entanglement-resource | ベル状態、縮約状態、信号不可能性 | 超高密度符号、ベル基底での測定、量子テレポーテーション、資源 | 式 superdense、恒等式の 5 ステップ、表 teleportation、ボブの $\hat I/2$ の計算、図 teleportation、実験 | 「瞬時に送られたのでは？」「複製では？」（小節で処理） |
| entropy | 密度演算子、部分トレース、シュミット分解、純粋化 | フォン・ノイマンエントロピー、量子の条件付きエントロピー・相互情報量、エンタングルメントエントロピー、モノガミー | 装置 (c) の 0.550、$\ket0/\ket+$ の 0.601、ベル状態の $-1$、表 entropies、$\ket{\Psi_\alpha}$ | — |
| gpt | 操作的な状態、単体、ブロッホ球、PR 箱（第7章） | 一般確率論、凸集合、端点、gbit（正方形）、ボックスワールド | 図 state-spaces、正方形の中心の 2 通りの分解、同時測定の不可能性の証明、可逆変換と対称性 | — |
| what-is-quantum | 第II・III部の全体 | 三層、局所トモグラフィー、量子力学の再構成、情報因果律 | 図 three-layers、key、表 comparison、コラム（複素数） | — |
| summary | — | — | 表 c1c5（完全版）、到達目標 2・3 | — |

## 2. 各節の要旨（後続章の執筆者向け）

- **sec:10-classical-info**：確率変数と $\log$（底 2）の約束、$H(X)$ の定義（記号 $H$ はハミルトニアンと引数で区別と明記）、4 記号の符号でエントロピー＝平均符号長、情報源符号化定理（主張のみ）、2 値エントロピー、同時・条件付きエントロピーと相互情報量（$H(X\mid Y)=\sum_y\Pr(y)H(X\mid Y=y)\ge0$ を導出）、手袋の例、$H(X,Y)\ge H(X)$。古典情報の 4 性質 (i)〜(iv) を C1・C2・C4 と対応させた表 `tbl:10-classical-properties`。
- **sec:10-qubit-vs-bit**：状態の指定には連続パラメータ、読み出しは 1 ビット（射影測定なら $H(Y)\le1$ で初等的に、一般の測定ではホレボ限界）。定理 `thm:10-nonorthogonal`（確実に区別できるなら直交）。ヘルストロム限界 `eq:10-helstrom` をブロッホベクトルで射影測定の範囲で導出し、一般の測定でも改善できないことは主張のみ。$\ket0$/$\ket+$ で 0.854（最適方向 $(-1,0,1)/\sqrt2$）、$z$ 測定 0.75。
- **sec:10-no-cloning**：複製装置の定義、定理 `thm:10-no-cloning`（線形性・内積の 2 通りの証明）、装置の状態を含めた一般化、CNOT による直交状態の複製（古典情報の複製はこれ）、測ってから作り直す方法がだめな理由、複製できたら識別と超光速通信が可能になる（ハーバート 1982 とペレスの回想、ウッターズ–ズーレク、ディークス）、古典の確率分布も複製できない・トイモデルでも成り立つ（第1層の伏線）、BB84 の手順と傍受・再送攻撃の誤り率 25%（表 `tbl:10-bb84`）。
- **sec:10-entanglement-resource**：超高密度符号（4 操作で 4 ベル状態、式 `eq:10-superdense`）とホレボ限界・信号不可能性との整合。テレポーテーションの恒等式 `eq:10-tele-identity` を 3 ステップで導き、測定・補正（表 `tbl:10-teleportation`）。光より速くない理由（ボブの状態が $\hat I/2$ になることを 2 段階で計算）、複製でない理由、資源の勘定、実験（1997、2017 年 1400 km・忠実度 0.80）。
- **sec:10-entropy**：フォン・ノイマンエントロピー（`def:10-von-neumann`）、例、準備のエントロピーより小さくなること（装置 (c)、$\ket0/\ket+$）とシューマッハ圧縮。量子の条件付きエントロピー・相互情報量 `eq:10-quantum-conditional`、ベル状態で $-1$（`eq:10-negative`）、表 `tbl:10-entropies`、C4 の定量的表現、分離可能なら $\ge0$。エンタングルメントエントロピー `eq:10-entanglement-entropy`（第6章の約束の回収）、状態併合、モノガミーの簡単な証明（純粋状態の場合）。
- **sec:10-gpt**：凸集合と端点、混合の確率は線形（式 `eq:10-convex`）。古典＝単体、量子ビット＝球、gbit＝正方形。正方形で分解の非一意性と、$M_1,M_2$ の同時測定が存在しないことを証明（両者が同じ根から出ることを指摘）。Barrett 2007 の「単体でない理論に共通の性質」、放送不可能性（Barnum 2007）。ボックスワールドと PR 箱（$S=4$）、テレポーテーション不可・可逆変換が自明（Gross 2010）。対称変換と連続的な可逆変換（Hardy）。
- **sec:10-what-is-quantum**：三層の整理（図 `fig:10-three-layers`、key）、比較表 `tbl:10-comparison`（18 行×4 理論、「—」は未確認）、表の読み方の注意 3 点、量子力学の再構成（Hardy、CDP、Masanes–Müller、Dakić–Brukner。合意／未合意／注意を区別、情報因果律とほぼ量子的な相関）、コラム「複素数は必要か」（Renou 2021、2022 年の 2 実験、Hoffreumon–Woods 2026 の反論で未決着）。
- **sec:10-summary**：C1〜C5 の完全な対照表 `tbl:10-c1c5`、summary（到達目標 2・3 への答え）、第IV部への接続。**sec:10-reading**：文献案内。

## 3. 定義した用語・記号

| 用語・記号 | 定義箇所 |
|---|---|
| 確率変数 $X,Y$、値 $x,y$、$\log$（底 2）、$0\log0=0$ | sec:10-classical-info 冒頭 |
| シャノンエントロピー $H(X)$ | 定義 `def:10-shannon` |
| 情報源符号化定理（主張） | 定理 `thm:10-source-coding` |
| 2 値エントロピー $h(p)$ | 式 `eq:10-binary-entropy` |
| 同時エントロピー $H(X,Y)$、条件付きエントロピー $H(X\mid Y)$、相互情報量 $I(X:Y)$ | 定義 `def:10-conditional` |
| ホレボ限界、ヘルストロム限界 | sec:10-qubit-vs-bit |
| 複製装置、白紙の状態、複製不可能定理 | sec:10-no-cloning、定理 `thm:10-no-cloning` |
| 制御 NOT $\hat U_{\mathrm{CNOT}}$ | sec:10-no-cloning（第11章 `eq:11-cnot` と同じ式。第11章を予告） |
| 鍵、BB84、傍受・再送攻撃 | sec:10-no-cloning |
| 超高密度符号、ベル基底での測定、量子テレポーテーション、資源 | sec:10-entanglement-resource |
| フォン・ノイマンエントロピー $S(\hat\rho)$、$\log\hat\rho$ | 定義 `def:10-von-neumann` |
| 量子データ圧縮（主張） | sec:10-entropy |
| $S(\mathrm{AB}), S(\mathrm A)$、量子の条件付きエントロピー $S(\mathrm A\mid\mathrm B)$、相互情報量 $I(\mathrm A:\mathrm B)$ | 式 `eq:10-quantum-conditional` |
| エンタングルメントエントロピー $E(\ket\Psi)$ | 式 `eq:10-entanglement-entropy` |
| モノガミー | sec:10-entropy |
| 一般確率論、凸集合、端点、gbit、ボックスワールド | sec:10-gpt |
| 局所トモグラフィー、量子力学の再構成、情報因果律 | sec:10-what-is-quantum |
| 第1層・第2層・第3層 | sec:10-what-is-quantum |

## 4. ラベル一覧

- 節：`sec:10-classical-info`, `sec:10-qubit-vs-bit`, `sec:10-no-cloning`, `sec:10-entanglement-resource`, `sec:10-entropy`, `sec:10-gpt`, `sec:10-what-is-quantum`, `sec:10-summary`, `sec:10-reading`
- 定義：`def:10-shannon`, `def:10-conditional`, `def:10-von-neumann`
- 定理：`thm:10-source-coding`, `thm:10-nonorthogonal`, `thm:10-no-cloning`
- 例：`ex:10-code`, `ex:10-gloves-entropy`, `ex:10-helstrom`
- 式：`eq:10-shannon`, `eq:10-binary-entropy`, `eq:10-conditional`, `eq:10-mutual`, `eq:10-conditional-avg`, `eq:10-joint-ge`, `eq:10-success`, `eq:10-helstrom`, `eq:10-cloner`, `eq:10-superdense`, `eq:10-tele-expand`, `eq:10-tele-identity`, `eq:10-von-neumann`, `eq:10-quantum-conditional`, `eq:10-negative`, `eq:10-entanglement-entropy`, `eq:10-convex`
- 図：`fig:10-binary-entropy`, `fig:10-discrimination`, `fig:10-teleportation`, `fig:10-state-spaces`, `fig:10-three-layers`
- 表：`tbl:10-classical-properties`, `tbl:10-bb84`, `tbl:10-teleportation`, `tbl:10-entropies`, `tbl:10-comparison`（三層の比較表）, `tbl:10-c1c5`（C1〜C5 の完全な対照表）

## 5. NOTATION への追加提案・OUTLINE からの変更

- 追加提案：$h(p)$（2 値エントロピー）、$H(X,Y)$, $H(X\mid Y)$, $I(X:Y)$、$S(\mathrm A\mid\mathrm B)$, $I(\mathrm A:\mathrm B)$、$E(\ket\Psi)$（エンタングルメントエントロピー。**相関 $E(x,y)$ と同じ文字なので、引数がケットであることで区別する**。NOTATION に注意書きを入れることを提案）、$\hat U_{\mathrm{CNOT}}$（第10章で先に使う）、gbit、ボックスワールド。
- 記号 $H$（シャノン）と $S$（フォン・ノイマン）の衝突については、NOTATION の指示どおり本文で注意を述べた。
- テレポーテーションでは量子ビットに 1, 2, 3 の番号を添字として付けた（系のラベル $\mathrm A,\mathrm B$ ではなく）。送る状態は $\ket\chi=\alpha\ket0+\beta\ket1$。
- OUTLINE からの変更・追加：
  - ホレボ限界は「射影測定なら結果が 2 値なので $I\le H(Y)\le1$」という初等的な議論を先に置き、一般の測定への拡張を主張として述べた（POVM を使わずに済むため）。
  - ヘルストロム限界は、OUTLINE どおり射影測定の範囲で導出し、一般の測定でも改善できないことは主張のみ（第11章を予告）。
  - 複製不可能定理に、装置の状態を含めた一般化（内積による証明の拡張）と、「測ってから作り直す」方法の検討を加えた。
  - BB84 は「盗聴者が誤った基底を選ぶと 1/2 で誤る」表を加えた。数値は 25% のみ（実験の具体的な誤り率は書いていない）。
  - エンタングルメントのモノガミーは、純粋状態の場合の簡単な証明（定理 `thm:06-product-pure` を AB|C に適用）を加え、CKW の不等式は主張のみ。
  - エンタングルメントエントロピーを導入し、第6章の「エンタングルメントの尺度は第10章」という予告を回収した。
  - 一般確率論の「正方形の例で一つ確かめる」として、**同時測定の不可能性**を証明し、それが分解の非一意性と同じ根から来ることを示した。
  - 比較表に、OUTLINE の挙げた行のほか、放送不可能性、「すべての純粋状態を一度に区別する測定がない」、純粋状態の連続性、超高密度符号、負の条件付きエントロピーを加えた。
  - OUTLINE の任意の図 `fig-10-superdense` は作らなかった。

## 6. 確認できたこと・できなかったこと、他章への注意

- 書誌はすべて Crossref API、arXiv API、出版社・書店ページ（Web 検索）で照合した。Holevo 1973 は原典を見ておらず、複数の論文の参考文献欄の記載（Problemy Peredachi Informatsii 9(3), 3–11；英訳 Problems of Information Transmission 9, 177–183）で照合した。Helstrom 1976 は出版社ページ（Academic Press, Mathematics in Science and Engineering 123）で確認。Bennett–Brassard 1984 は 2014 年の再録版で確認し、原典の会議録は未見。『量子情報科学入門』は第 2 版（共立出版、2024）を書店ページで確認し、著者は NOTATION §3.5 のとおり。
- Ren et al. 2017 の「最大 1400 km」「平均忠実度 0.80±0.01」「6 つの入力状態」は arXiv 要旨で確認した。「古典的な通信だけで達成できる上限」の具体的な値（2/3）は本文に書いていない。
- Chen et al. 2022 の「標準偏差の 43 倍」は APS の要旨で確認した。Hoffreumon–Woods は Crossref で PRL 掲載（2026 年 11 月 17 日）を確認したが、巻・論文番号は未確認（yaml に明記）。
- Peres 2003 の内容は要旨（"I was the referee who approved the publication of Nick Herbert's FLASH paper, knowing perfectly well that it was wrong. I explain why my decision was the correct one"）の範囲でのみ書いた。
- 「分離可能な状態では $S(\mathrm A\mid\mathrm B)\ge0$」は Horodecki ら 2009 の総説に依拠し、検算スクリプトでランダムな分離可能状態について確かめた。原典（エントロピー的な分離可能性の判定条件）は引用していない。
- 「シュレーディンガーが 1935 年に、全体の最大の知識が部分の最大の知識を含むとは限らないことを強調した」は研究ノート C の記述に依拠し、第6章の `schrodinger1935b` を引いた。原文の該当箇所は未照合。
- 比較表 `tbl:10-comparison` のセルは、研究ノート C §6.3 の表（Barrett 2007 の本文確認など）と Spekkens 2007 の要旨、本章・第7〜9章で証明した事実に基づく。トイモデルの文脈依存性「×」とベル非局所性「×（2）」は、トイモデルが局所的・非文脈的な模型であることから導いた。ボックスワールドの「干渉」「文脈依存性」「超高密度符号」「純粋化」、トイモデルの「局所トモグラフィー」「純粋化」「負の条件付きエントロピー」は確認できなかったので「—」とした。
- 「BB84 の安全性は一般の盗聴に対しても証明されている」は Nielsen–Chuang に依拠した一般的な記述で、個別の証明論文は引いていない。
- **第7章の執筆者へ**：`sec:07-beyond`（PR 箱）、`sec:07-quantum`（ツィレルソン限界）、`sec:07-game`（CHSH ゲームの $\cos^2(\pi/8)$）を参照している。PR 箱は第7章の式 `eq:07-pr`（出力 $\pm1$）をそのまま参照し、本章では再定義していない。
- **第8章の執筆者へ**：`sec:08-experiments`（文脈依存性と量子計算）を参照している。
- **第11章の執筆者へ**：$\hat U_{\mathrm{CNOT}}=\ketbra00\otimes\hat I+\ketbra11\otimes\hat\sigma_x$ を、第11章の `eq:11-cnot` と同じ形で複製不可能定理の節で先に使い、「第\ref{sec:11-von-neumann}節で測定の模型として詳しく扱う」と予告した。ベル基底での測定は 2 量子ビットの射影測定として扱い、CNOT とアダマール変換による実現は書いていない。ヘルストロム限界とホレボ限界で「第11章で定義する一般の測定」を予告した。
- **第12〜13章の執筆者へ**：再構成が観測問題を解かないことを明記した。
- **第17章の執筆者へ**：到達目標 2・3 への答えを summary に書いた。三層の整理（図 `fig:10-three-layers`、表 `tbl:10-comparison`）と C1〜C5 の完全な対照表 `tbl:10-c1c5` を第17章で再掲・要約できる。

## 7. ペルソナ（ミナト）による通読で見つけた問題と対応

（下に記載）
