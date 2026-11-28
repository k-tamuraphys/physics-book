# 執筆報告：第17章「総括 — 合意と論争の地図」

## 1. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/ch17.md` |
| 文献 | `book/refs/ch17.yaml`（56 件。既存キーは他章の yaml と同じ書誌で写した。新規 4 件：`sivasundaram2016`, `norsen2013`, `bose2017`, `marletto2017`。arXiv API・原論文 PDF で書誌と引用した数値を確認） |
| 図 | `figures/src/fig_17_map.py` → `fig-17-map`、`figures/src/fig_17_table.py` → `fig-17-table`（`interactive="interpretation-table"`）、`figures/src/fig_17_survey.py` → `fig-17-survey`。`fig-17-open-problems`（任意）は作っていない |
| 比較表データ | `figures/src/fig_17_table_data.json`（行 10・列 11。各セルに short／detail／refs） |
| 検算 | `checks/ch17_summary.py`（全 assert 通過） |
| 通読 | `review/persona-ch17.md`（サブエージェントがフォアグラウンドで作成） |

## 2. 設計メモ

- 章の目的（OUTLINE-part5）：新しい内容を導入せず、全章を要約し、読者を「量子力学を知らない人に説明できる」状態に到達させる。節ラベルは設計どおり（`sec:17-story, -consensus, -controversy, -table, -surveys, -frontier, -explain, -misconceptions, -next`）。章末に `sec:17-reading`（文献案内）を加えた。
- 各節の要旨（後続の担当者向け）
  - `sec:17-story`：5 部の物語を 1 段落ずつ。地図の完成版（図 fig:17-map）と、C1〜C5 の最終対照表（tbl:17-c1c5。第10章 tbl:10-c1c5 の 4 列に「解釈による違い」を加えた 5 列）。干渉計の基本的な事実＝第1層、経路の区別のしやすさと縞の明瞭さの定量的関係＝第2層（第10章に合わせた）。
  - `sec:17-consensus`：合意 18 項目。各項目に〔(a)/(b)/(c)〕と根拠の節。
  - `sec:17-controversy`：論争 12 項目。対立する立場と「決着に必要なもの」（実験／概念的議論／理論の構成）。ベルの定理は立場 1・2 の両論併記。CSL は第15章の改訂後の値（Majorana 実験 4.9×10⁻¹⁵ s⁻¹ で約 1.7 桁、控えめな仮定 1.7×10⁻¹³ s⁻¹ で約 3.2 桁、2022 年総説の 5.2×10⁻¹³ s⁻¹ で約 3.7 桁）を、仮定と出典を組にして書いた。
  - `sec:17-table`：比較表を図 1 枚（fig:17-table）と Markdown の表 3 つ（tbl:17-table-a/b/c、各 5 列以下）に分けた。表の後に列ごとの読み方（K3 の二通りの読み、ボーム力学の文脈依存性の二つの意味、T3 の各立場の答え、局所的友好性の列の出所）。K2 は行に立てない理由を書いた。
  - `sec:17-surveys`：Nature 2025（公開データと調査方法の PDF を取得し、本章の人数・割合を自分で集計して確認）、Schlosshauer ら 2013、Norsen–Nelson 2013、Sivasundaram–Nielsen 2016。多数決ではないこと、回答者の偏り、選択肢の作り方（MWI と無矛盾歴史の統合と訂正、QBism などの事後的な再コード化）、コペンハーゲン選択者の確信度。第12章・第13章・第14章・第16章が第17章に送った数値（意識 8.6%、「デコヒーレンスで解決」15% と 29%、確信度、訂正）をここで扱った。
  - `sec:17-frontier`：各章の実験の数値を再掲。重力が媒介するエンタングルメントは「提案段階・未実現」と明記（調査ノート C §4.5(4)、Web 検索でも実現報告なし）。実験で決まりうる問い／決まらない問いを分けた。
  - `sec:17-explain`：7 目標を 3→5→4→2→1→7→6 の順に（土台から）。各目標に 30 秒・3 分・誤解と訂正・詳細の場所・次の質問と答え方。比喩は二つ（振幅＝矢印、物理量と文脈＝アンケート）で、対応と破れを明記。key ボックスで 7 つの答えの骨組み。
  - `sec:17-misconceptions`：15 項目の表（tbl:17-misconceptions）と、誤解の三つの型。
  - `sec:17-next`：付録C（sec:C-howto, -textbooks, -reviews, -originals, -bibliography、道筋 5）、付録A、付録B（未執筆。`ch:B` は pending 表示）への案内と、扱わなかった話題。本書の結び → summary → 文献案内。

## 3. 定義した用語・記号

- なし。`sec:17-explain` の到達目標 3 で、一般の聞き手向けに「重ね合わせ」を言い換えて太字にしたが、第3章の定義の言い換えであり新しい定義ではない。記号の追加もない。

## 4. ラベル

- 節：`sec:17-story`, `sec:17-consensus`, `sec:17-controversy`, `sec:17-table`, `sec:17-surveys`, `sec:17-frontier`, `sec:17-explain`, `sec:17-misconceptions`, `sec:17-next`, `sec:17-reading`
- 図：`fig:17-map`, `fig:17-table`, `fig:17-survey`
- 表：`tbl:17-c1c5`, `tbl:17-table-a`, `tbl:17-table-b`, `tbl:17-table-c`, `tbl:17-misconceptions`

## 5. 比較表の各セルの根拠（節・表のラベル）

`fig_17_table_data.json` の refs と同じ。「—」は本書で扱っていない項目。

| 立場 | 状態ベクトル | 三つ組 | 確率 | 予言の違い | ベル | 文脈依存性 | 局所的友好性 | T3 | 切断 | デコヒーレンス | 主な課題 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 教科書的（K3） | `tbl:14-three-meanings`, `tbl:09-interpretations` | `sec:14-responses`, `tbl:12-exits` | `tbl:06-postulates`, `tbl:14-three-meanings` | `sec:14-responses` | `sec:14-responses`, `tbl:07-exits` | `sec:04-values`, `tbl:08-theorem` | `tbl:16-which-assumption` | `tbl:14-tests`, `sec:14-responses` | `tbl:14-three-meanings`, `thm:11-cut` | `tbl:13-interpretations` | `sec:14-collapse`, `sec:14-criticism` |
| ボーア（K1） | `tbl:14-three-meanings`, `tbl:09-interpretations` | `tbl:12-exits`, `sec:14-responses`, `tbl:16-part5` | `def:14-copenhagen` | `sec:14-responses` | `sec:14-responses`, `sec:07-implications` | `sec:14-responses` | `tbl:16-which-assumption` | `tbl:14-tests`, `sec:14-criticism` | `tbl:14-three-cuts` | `tbl:13-interpretations` | `sec:14-criticism`, `sec:14-bohr` |
| 多世界 | `tbl:15-comparison` | `sec:15-everett`, `tbl:15-comparison` | `sec:15-everett-probability`, `tbl:15-comparison` | `tbl:15-comparison` | `tbl:15-comparison`, `sec:15-everett` | `tbl:15-comparison` | `tbl:16-which-assumption` | `tbl:15-tests-everett` | `tbl:15-comparison`, `sec:15-everett` | `tbl:15-comparison`, `tbl:13-interpretations` | `tbl:15-comparison` |
| ボーム力学 | `tbl:15-comparison` | `tbl:15-comparison` | `tbl:15-comparison`, `thm:15-equivariance` | `tbl:15-comparison` | `tbl:15-comparison`, `tbl:07-exits` | `tbl:15-comparison`, `sec:08-meaning` | `tbl:16-which-assumption` | `tbl:15-tests-bohm` | `tbl:15-comparison` | `tbl:15-comparison`, `tbl:13-interpretations` | `tbl:15-comparison` |
| 客観的収縮† | `tbl:15-comparison` | `tbl:15-comparison` | `tbl:15-comparison` | `tbl:15-comparison`, `sec:15-collapse-tests` | `tbl:15-comparison` | `tbl:15-comparison` | `tbl:16-which-assumption` | `tbl:15-tests-collapse` | `tbl:15-comparison`, `sec:15-collapse` | `tbl:15-comparison`, `tbl:13-interpretations` | `tbl:15-comparison` |
| QBism | `tbl:16-part5`, `sec:09-implications` | `sec:16-qbism` | `sec:16-qbism`, `def:16-subjective` | `sec:16-qbism` | `sec:16-qbism`, `sec:07-implications` | `sec:16-qbism` | `tbl:16-which-assumption` | `tbl:16-tests-qbism` | `sec:16-qbism` | `sec:16-qbism`, `tbl:13-interpretations` | `sec:16-qbism` |
| 関係的 | `tbl:16-part5`, `sec:16-rqm` | `sec:16-rqm` | `sec:16-rqm` | `sec:16-rqm` | `sec:16-rqm` | `sec:16-rqm` | `tbl:16-which-assumption`, `sec:16-rqm` | `tbl:16-tests-rqm` | `sec:16-rqm` | `sec:16-rqm`, `tbl:13-interpretations` | `sec:16-rqm` |
| ヒーリー | `tbl:16-part5`, `sec:16-others` | `tbl:16-part5` | `sec:16-others` | `tbl:16-which-assumption` | —（本書で扱っていない） | —（本書で扱っていない） | `tbl:16-which-assumption` | `sec:16-others` | `sec:16-others` | `sec:16-others` | `sec:16-others` |
| 無矛盾歴史 | `tbl:16-part5`, `sec:16-others` | `tbl:16-part5` | `sec:16-others` | `sec:16-others` | —（本書で扱っていない） | `sec:16-others` | `sec:16-lf`, `tbl:16-part5` | `sec:16-fr` | `sec:16-others` | —（本書で扱っていない） | `sec:16-others` |
| (I) を捨てる立場 | `tbl:16-part5` | `tbl:16-part5` | —（本書で扱っていない） | `tbl:16-which-assumption`, `sec:16-lf` | `tbl:07-exits`, `sec:16-others` | —（本書で扱っていない） | `tbl:16-which-assumption` | —（本書で扱っていない） | （理論による） | —（本書で扱っていない） | `tbl:07-exits`, `sec:16-others` |

特に確かめたセル：
- T3：QBism（`tbl:16-tests-qbism`。F は自分を含む状態から予言しない）、関係的量子力学（`tbl:16-tests-rqm`。版で分かれ、視点間のリンク版は W と同じ 1）、ヒーリー（`sec:16-others`。結果は評価する文脈に相対的、`healey2025`）、無矛盾歴史（`sec:16-fr`。異なる族を一つの推論に混ぜない＝(C) を拒む）、収縮理論（`tbl:15-tests-collapse`。巨視的な友人で 1/2、一般に |α|⁴+|β|⁴）。
- 局所的友好性：`tbl:16-which-assumption` に無矛盾歴史（`tbl:16-part5`「選ぶ族による」）と K1/K3 の区別を加えた。
- ボーム力学の文脈依存性：第8章 `sec:08-meaning` の (a)（2 次元でも現れる装置の配置への依存）と (b)（3 次元以上の KS の意味）を区別して書いた。
- 客観的収縮理論は全表で「別の理論」と明記（行名、キャプション、図の †）。

## 6. 通読の指摘への対応

通読は `meta/PERSONA-REVIEW-PROMPT.md` の文面（`__TARGET__`・`__PRIOR__` を指示どおり置換し、`sec:17-explain` の評価・他章との食い違い・図とデータの確認を追加依頼）でサブエージェントをフォアグラウンドで実行した。40 件（高 2／中 21／低 17）。すべて修正した（見送り 0）。

| 番号 | 重大度 | 対応 | 内容 |
|---|---|---|---|
| 17-01 | 中 | 修正 | 第II部の段落に要請1〜5 の中身を一行ずつ添え、表 tbl:06-postulates を参照。付録B への参照は指示（触れてよい）に従い残した（pending 表示） |
| 17-02 | 中 | 修正 | C1〜C5 表を 5 列にし、第10章の「古典的な変数で保てるか」の列を残した。C4 の但し書きを表の後に加えた |
| 17-03 | 低 | 修正 | 余分な空白を削除 |
| 17-04 | 低 | 修正 | テレポーテーションと超高密度符号を分けて書いた |
| 17-05 | 中 | 修正 | ψ存在的・ψ完全・ψ補完・意味 1/2・存在的状態・結果独立性・空の波・尾の問題・族・切断に、その場で一言の言い換えを付けた |
| 17-06 | 低 | 修正 | note で、土台は (b)、評価が (c) である理由を書いた |
| 17-07 | 高 | 修正 | CSL の上限を第15章の改訂後の値に合わせた（下記 §7）。検算も更新 |
| 17-08 | 低 | 修正 | K2 を行に立てない理由を書いた |
| 17-09 | 低 | 修正 | 静止図に、予言が異なる行（橙）と (A) を捨てる立場（青）の強調、† と — の凡例を加えた |
| 17-10 | 低 | 修正 | 「M1 の前提を受け入れない」に統一し、第12章の呼び名に触れた |
| 17-11 | 中 | 修正 | (I) を捨てる立場の「予言の違い」を「理論による（ベル実験の相関は再現）」に変更（JSON も） |
| 17-12 | 低 | 修正 | 「そのまま写した」を「…を加えたもの」に |
| 17-13 | 中 | 修正 | $\hat\Pi$ の中身と 1/2・1 の意味を T3 の段落に書いた |
| 17-14 | 中 | 修正 | K3 の T3 の根拠（切断の規則）を明記 |
| 17-15 | 中 | 修正 | 「呼び名として選んでいる」を推測の形に弱めた |
| 17-16 | 低 | 修正 | 残りの選択肢の割合と、Q7 の「観測者」の説明（巨視的な環境との相互作用でもよい）を加えた。「その他 10.2%」を列挙に入れた |
| 17-17 | 低 | 修正 | 2025 年ノーベル賞を「巨視的な重ね合わせ」の小節に移し、意味を添えた |
| 17-18 | 中 | 修正 | 重力媒介エンタングルメントの根拠を、第6章の分離可能な状態の定義から一段ずつ書いた |
| 17-19 | 中 | 修正 | 「(L)(I) を満たすもの」と限定し、(I) の余地に触れた |
| 17-20 | 低 | 修正 | 「一因だと考えられる」に弱めた |
| 17-21 | 高 | 修正 | 到達目標 3 を第10章の三層に沿って全面的に書き直した（干渉計は入口、第1層は古典的模型で真似できる、真似できないのは相関の強さと文脈依存性、量子力学を区別するのは 2√2 で止まることなど）。質問の答えも第9章の場の模型と矛盾しない形に |
| 17-22 | 中 | 修正 | 「別々の結果に至る矢印は足さない」を規則として一文で書いた |
| 17-23 | 中 | 修正 | ベルの相関を条件（答えの一覧を運ぶ、選び方は無関係）と数値（2、約 2.83、実験で 2 超）つきで到達目標 3 に入れた |
| 17-24 | 中 | 修正 | 複素数・局所的・非文脈的・ベルの不等式・文脈依存性を日常語で言い換え、到達目標 5 を予告 |
| 17-25 | 中 | 修正 | 「物が持つ値ではなく」を「測り方によらずに物が持つ値の一覧としては扱えず、手順として定義される」に限定（30 秒・本文・key・summary） |
| 17-26 | 中 | 修正 | 魔方陣の掛け算の規則と矛盾の導き方を二文で加えた |
| 17-27 | 低 | 修正 | 位置と運動量は「同時に確定しない組という点で同じ、結果は連続的」と書き直した |
| 17-28 | 中 | 修正 | 到達目標 3 で「重ね合わせ」を名付け、到達目標 4 からそれに結びつけた |
| 17-29 | 中 | 修正 | 誤解を「状態が変わる（干渉が消える）」と言い直し、訂正を記録の点に絞った |
| 17-30 | 中 | 修正 | 到達目標 2 に「比べている相手は普通のビット」という一文を加えた（key・summary も） |
| 17-31 | 中 | 修正 | 手袋の破れの理由に条件（粒子が運ぶ情報だけで決まり、選び方は無関係）を付けた（到達目標 2・6） |
| 17-32 | 低 | 修正 | 「必ず見つけられる」を「必ず跡が残り、十分な数を照らし合わせれば見つけられる」に |
| 17-33 | 中 | 修正 | 到達目標 1 の質問の答えに、使い方の規則で予言は一つに決まるが規則の根拠と友人の結果の確定を理論は語らない、と書き、到達目標 7 からも参照 |
| 17-34 | 中 | 修正 | 再合流の例を第14章と同じ「縦で上の原子を横に分けて重ね直し縦で測る」に（1/2 と 1） |
| 17-35 | 低 | 修正 | 針の向きを上・下にそろえた |
| 17-36 | 低 | 修正 | 第16章の答えから、友人の記憶を消す思考実験と結論を 2〜3 文で加えた |
| 17-37 | 低 | 修正 | 読み方 I でも信号は送れないことを一文加えた |
| 17-38 | 中 | 修正 | 結びの「不完全な理論だからでもない」を、完全かどうか自体が論点であるという書き方に |
| 17-39 | 低 | 修正 | 「専門用語をほとんど使わずに、使うときはその場で言い換えて」に（roadmap・key・summary） |
| 17-40 | 低 | 修正 | 地図の第6章を ②③ に。序章の地図との違いは EDITOR-TODO に記載 |

通読後、自分で冒頭から末尾まで読み直し、次も直した：第II部の段落の重複文、PBR の項目の二重括弧、Norsen–Nelson の会議の言い方（「ボーム力学の研究者が多く集まる」→会議の主題で記述）、文献案内の不自然な一文、「実は」「驚く」などの禁止表現。

## 7. 章間の食い違いとして見つけた事項

- **第15章の改訂（執筆中）**：第15章・第16章が執筆途中（22:32〜22:33）に技術査読で改訂され、CSL の最も強い上限が Majorana 実験の値（`arnquist2022`）に変わった。初稿で使った「約 3.7 桁」「SEP の評価で約 3 桁」は改訂後の第15章と合わなくなったので、改訂後の値に合わせた。表（tbl:15-*, tbl:16-*）は改訂の前後で変わっていないことを確認した。
- 序章の地図 fig-00-map の第6章に ② がない（EDITOR-TODO に追記）。
- 「M1 の前提を問い直す」（tbl:12-exits）と「受け入れない」（tbl:16-part5）の呼び名の揺れ（EDITOR-TODO に追記）。
- 第16章 l.711 付近の「超決定論も量子力学の予言をそのまま再現する」は言い切りが強い可能性（EDITOR-TODO に追記）。

## 8. 未確認事項

- Nature 2025 の記事本文（有料）は読んでいない。本章の数値は、Nature が公開した調査方法の PDF と回答データ（CSV、1,101 行）を取得して自分で集計したもので、調査ノート B §6.1 の値と一致した。基礎論の研究者とそれ以外の比較（約 20% と約 45%）は公開データからの独自集計であり、本文でもそう書いた（Nature の調査方法の説明が定性的に同じことを述べている）。
- 重力が媒介するエンタングルメントが「まだ実現していない」ことは、調査ノート C と 2026 年の Web 検索の範囲での確認であり、網羅的な確認ではない。
- `fig-17-open-problems`（任意）は作っていない。

## 9. 検算（`checks/ch17_summary.py`）

CHSH（古典 2、一重項 2√2、3 方向 2.5、ゲーム 75%/85.4%）、識別 0.854、一重項の縮約状態と信号不可能性、重ね合わせと混合、魔方陣（非文脈的な上限 4）、明瞭度と D²+V²=1、ウィグナーの友人（1/2・1・|α|⁴+|β|⁴）、CSL の上限と GRW 原案の開き（Majorana の値から 1.7 桁・3.2 桁、総説の値で 3.7 桁）、Nature 2025 の人数から割合の再計算、1280 m の光の時間、5σ の p 値、空洞の D² と T_d、ダルトンの換算、分岐の数え上げ、テレポーテーション前のボブの状態、BB84 の 25%。

## 10. 字数

数式・図・表・ラベルを除いた地の文で約 4.1 万字（目安 2.5〜3.5 万字を超過）。通読の指摘（条件の付け忘れ、言い換え、根拠の一段）に応えて加筆したためで、重複は削ったが、説明を削ることは避けた。
