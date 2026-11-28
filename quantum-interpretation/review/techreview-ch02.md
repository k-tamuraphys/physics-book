# 技術査読：第2章「素朴な古典的説明が行き詰まる実験」（book/ch02.md）

## 1. 総評

第2章は全体として信頼できる。シュテルン–ゲルラッハ（SG）実験の歴史（1922 年、銀原子、方向量子化の検証として受け取られ、スピンによる説明は 1925 年のウーレンベック–ハウトスミット以後）、逐次 SG 実験 1〜4 を「理想化された構成」（地位 (b)、他の系での裏づけ (c)）として提示していること、実験 4 と対照実験の設定・予言、MZ 干渉計の事実と規約（BS1 透過＝下＝経路 A に位相板、D0 右）、外村らの実験の数値（出典を日立の解説と外村 2003 に限定）、分子干渉の質量は正しい。誤りとして直したのは、電子の 1 個ずつの干渉の先行実験（メルリら）の位置づけと、原子干渉計の実験（Dürr ら 1998）が何を測ったかの書き方の 2 点（いずれも中）で、ほかは書誌の修正と第9章への参照の追加である。

## 2. 直した誤り

| 重大度 | 場所 | 内容 | 修正 | 根拠 |
|---|---|---|---|---|
| 中 | sec:02-double-slit「電子を 1 個ずつ送る」末尾 | 「外村らの実験は、電子が装置の中に 2 個以上いることがほとんどない条件で、蓄積の過程を連続的に記録した点で…標準的な実演となった」は、メルリらの実験にはその条件・記録がなかったと読める。実際には、メルリ–ミッシローリ–ポッツィ（1974 年投稿、1976 年発表）がすでに、弱い電子線で電子が 1 個ずつテレビモニター上に到着し縞が積み上がる様子を示している。 | 多数電子の干渉実験（バイプリズム、ヨンソン 1961）→ メルリらの 1 個ずつの実験（テレビモニター）→ 外村らの実験（位置を伴って 1 個ずつ数える検出装置で記録、広く知られた実演）の順に書き直した。文献 `rosa2012` を追加。 | Rosa, Phys. Perspect. 14, 178 (2012)（PMC 版で本文確認：Möllenstedt–Düker、Jönsson 1961、MMP の TV モニター上の 1 個ずつの到着）。Tonomura et al. 1989 の要旨（ADS：「position-sensitive electron-counting system」）。Physics World 16(5), 20 の読者投稿欄（Crossref で著者に Merli・Pozzi・Missiroli・Tonomura ら）。 |
| 中 | sec:02-mz「マッハ–ツェンダー干渉計」と「経路を検出する」 | durr1998 を「同じ型の干渉計」「経路を区別できる状況で D0 と D1 の確率が φ によらず 1/2 ずつになることが確かめられている」の出典にしていたが、Dürr–Nonn–Rempe の干渉計は定在波によるブラッグ回折でビームを分けて重ね、遠方の空間的な干渉縞を見るもので、二つの検出器の計数を位相の関数として測ったものではない。 | 中性子は「同じ型の干渉計」（rauch1974）、原子は「ビームを二つに分けてから再び重ねる干渉計」と分けて書き、経路を内部状態に記録すると干渉が消えることの出典として、測ったのが空間的な干渉縞であることを括弧で明記した。 | ADS の要旨、EQEC 1998 の要旨（「A first standing light wave splits… a second standing light wave recombines the beams. A spatial interference pattern is produced in the far field」）、arXiv:quant-ph/0109023 の解説。 |
| 低 | `book/refs/ch02.yaml` tonomura2003 | venue が「Physics World, 2003 年 5 月号（Web 版は…2026 年 11 月閲覧）」、url が Web 記事。 | Crossref に合わせ venue「Physics World 16(5), 20–21」、url を DOI（10.1088/2058-7058/16/5/24）に。題名から「（読者投稿）」を外し note に移した。 | Crossref。 |
| 低 | ch02.yaml sakurai2020・tonomura2010 | url が openlibrary の検索 URL・openBD の API。sakurai2020 の ISBN が appC.yaml・Crossref の印刷版 ISBN と食い違い。 | appC.yaml と同じ内容（ISBN 978-1-108-47322-4、DOI 10.1017/9781108587280／サイエンス社の書誌ページ）にした。lint の食い違い警告が解消。 | Crossref（10.1017/9781108587280 の print ISBN 9781108473224、第 3 版、2020）。 |
| 低 | ch02.yaml uhlenbeck1925 の note | 「Crossref の書誌では著者が P. Ehrenfest と記録されている点に注意」はメタデータの事情で、巻末に印刷する内容ではない。 | 削除。巻・号・頁・年は Crossref（10.1007/BF01558878）と一致。 | BRIEF §4。 |
| 低 | checks/ch02_experiments.py の docstring | 旧章題「古典的な描像が破れる実験」、執筆環境の PYTHONPATH。 | 新章題、「実行: python3 checks/ch02_experiments.py」に。 | — |

追加（依頼 8）：sec:02-lessons の「干渉に似た現象の多くを再現できる」の直後に、「そのような模型の一つが干渉計の暗い出口や経路検出器の効果をどう再現するかは、第\ref{sec:09-toy}節（例\ref{ex:09-toy-field}）で見る」の 1 文を足した。両ラベルが ch09.md にあること（l.89, l.236）を grep で、ビルド後の HTML で「第9.2節（例9.2）」と解決されることを確認。

## 3. 確認した事項

- SG 1922：gerlach1922（Z. Phys. 9, 349–352）を Crossref で確認。「中央部で 2 つに分かれ、幅 0.2 mm 程度、両端ではつながる」「当時は方向量子化の検証と受け取られた」は friedrich2003（Physics Today 56(12), 53）に従った前任者の記述で、Friedrich–Herschbach の記述と合う。銀の基底状態は外殻 5s 電子 1 個（軌道角運動量 0）なのでスピンが磁気モーメントを担う、は正しい。Uhlenbeck–Goudsmit 1925（Naturwiss. 13, 953）。改稿で弱めた箇所は、弱めすぎではなく正確な範囲にとどまっている。
- 逐次 SG：実験 1〜4 は「量子力学の教科書が採用してきた理想化された構成」（feynman1965 第 5〜6 章、sakurai2020 第 1 章）として、実際の実験として書いていない。現実の対応物 phipps1932（Z. Phys. 73, 185）・frisch1933（Z. Phys. 80, 610）は Crossref で確認し、「磁場の向きの変化に伴う原子の振る舞いを調べた」「実験 1〜4 をこの形で行ったものではない」という記述は正しい。偏光板で 90° が 45° に対応することも正しい。
- 実験 4 と対照実験：再合流で 100%、+ だけ逆向きの磁石に通すと 50% のまま、という予言は第3章の計算（$\cos^2(\chi/2)$、$\chi=0$）と整合。englert1988 の「少なくとも 10 万分の 1 の精度」は原論文の要旨（"an accuracy of at least one part in 10^5"）と一致。machluf2013（Nat. Commun. 4, 2424）、margalit2021（Sci. Adv. 7, eabg2879「complete Stern–Gerlach interferometer」）は Crossref で確認。
- 説明 A の表 tbl:02-types と予言（実験 3 で 100%）、説明 B の予言、checks/ch02_experiments.py の検算。
- Bell 1966：本文の「スピン 1/2 の 1 個について量子力学のすべての予言を再現する模型」「分離と再合流の過程そのものは扱わない」は、ch08.md の現在の記述（$\lambda$ を $\vb m\cdot\lambda>0$ の半球に $\vb m\cdot\lambda$ に比例する密度で分布させると $\cos^2(\Theta/2)$。ベルの模型は別の形で同じことを実現）と ch09.md l.533（続けて測るには測定後に λ を選び直す）と食い違わない。
- MZ：grangier1986（EPL 1, 173：単一光子の BS での反相関と MZ 干渉）を Crossref で確認。100/0、25/25、$\cos^2(\varphi/2)$、経路検出で 50/50、量子消去（BS2 の後で斜めの偏光を選ぶと干渉が戻る）は正しい。規約（BS1 透過＝下＝経路 A、位相板は経路 A、経路検出器は経路 B、D0 右・D1 上）は図 fig-02-mz、第3章の図・注、interactive/mz-interferometer.js と一致。fig-02-mz-phase の 3 本の線も本文と一致。
- 外村らの実験：日立の解説ページを再取得し、5 万ボルト、光速の約 40%（毎秒 12 万 km）、1 m を 1 億分の 1 秒、毎秒 10 個、20 分後、糸 1 μm 以下を確認（「電子の間隔」の km の値はページにはなく、本文の見積もりは本文自身の計算）。相対論で β=0.413、$v=1.24\times10^8$ m/s、通過 8 ns、重なり確率 $\sim10^{-7}$（毎秒 1,000 個で $10^{-5}$）、間隔 $1.2\times10^4$ km は検算スクリプトと手計算で確認。tonomura1989（Am. J. Phys. 57, 117）と merli1976（Am. J. Phys. 44, 306）を Crossref で確認。
- 分子：arndt1999（C60、720 Da）、fein2019（「beyond 25 kDa」）、pedalino2026（Nature 649, 866：「more than 7,000 atoms at masses greater than 170,000 Da」、直径約 8 nm。IgG 150 kDa との比較は arXiv:2507.21211 の本文にある）、hackermuller2004（Nature 427, 711）を Crossref・要旨・arXiv 本文で確認。
- 図：fig-02-sg、fig-02-sg-sequence（実験 1〜4 の割合）、fig-02-biprism（模式図、縮尺は正確でないと明記）、fig-02-buildup、fig-02-slit-sum（片側ずつ×1/2 の和、暗い縞の位置 y=0.5 で干渉縞はほぼ 0、和は 0 から遠い）を目視で確認。キャプションと一致。
- 主張の強さ（依頼 16）：章題・roadmap・key・C1〜C3 の表・sec:02-lessons の末尾は、いずれも「素朴な説明では再現できない」「古典的な説明の可能性がすべて否定されたわけではない（第III部）」と書いており、4 章の本文に「古典的な描像が破れる」という要約は残っていない（grep で確認）。
- spekkens2007、catani2023（Quantum 7, 1119）の書誌と、「干渉に似た現象の多くを再現できる」という要約は両論文の主張どおり。

## 4. 確認できなかった事項

- Tonomura et al. 1989 の本文（スキャン画像）の数値（電子の到着頻度、加速電圧）は読めなかった。本文は前任者の方針どおり、数値を日立の解説と外村 2003 に限定して書いており、そのままにした。
- 静止図・本文の「その位置は予言できない」（buildup のキャプション）は、量子力学の範囲での言い方として残した。interactive の同種の文言は EDITOR-TODO に書いた。

## 5. 編集者の判断が必要な事項・他章への波及

- interactive/sg-sequence.js l.36、double-slit.js l.30 の「予言できない」は sec:02-lessons (i) より強い（EDITOR-TODO）。他の文言・数値は本文と一致した。
- 新キー `rosa2012` を appC.yaml に写すかどうか（EDITOR-TODO）。
- 静止図 fig-02-sg-sequence に対照実験の段が無い点（前任者の報告）は、本文だけで説明できているのでそのままにした。
