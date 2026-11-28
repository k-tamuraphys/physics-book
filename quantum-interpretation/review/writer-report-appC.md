# 執筆報告：付録C「文献案内」

対象ファイル：`book/appC.md`、`book/refs/appC.yaml`

## 1. 節の要旨

- **導入（roadmap と読み方の四点）**：引用の形式、難易度の目安（入門・中級・上級の定義）、無料で読める資料（SEP と arXiv の説明）、文献の種類（原論文・総説・講義ノートの定義）を述べる。
- **`sec:C-howto` 読み進め方**：目的別の七つの道筋を表 `tbl:C-routes` で示し、それぞれ 4〜5 点を順序つきで挙げる。(1) 標準的な教科書、(2) 量子情報、(3) ベルの定理と不可能性定理、(4) 観測問題とデコヒーレンス、(5) 各解釈を当事者の文章で読む、(6) 歴史、(7) 日本語の文献だけで進む。道筋 5 では、七つの立場について「当事者・支持者の文章」と「批判的な検討」を対にした表 `tbl:C-voices` を置いた。
- **`sec:C-textbooks` 教科書**：量子力学の教科書／量子情報の教科書／測定とデコヒーレンスの専門書／解釈と基礎論の本／本書と書名が近い本／歴史の本と原典の集成、の六つの小節。書名が近い既刊書（和田純夫『量子力学の解釈問題 — 多世界解釈を中心として』、コリン・ブルース著・和田純夫訳『量子力学の解釈問題 — 実験が示唆する「多世界」の実在』）は、叢書・刊行年・副題という確認できた事実だけで本書との違いを述べた（内容の評価は書いていない）。
- **`sec:C-reviews` 総説と講義ノート**：測定と観測問題／ベルの定理／文脈依存性と PBR 定理／デコヒーレンス／各解釈／拡張されたウィグナーの友人／量子情報と一般確率論、の七つの小節。SEP の項目を各話題に含めた。
- **`sec:C-originals` 原論文**：読むときの注意三点と「最初に読む五編」を述べた後、年代順の四つの表（形成期、1940 年代末〜1960 年代、1970〜1990 年代、2000 年以降）に 45 行（51 キー）を載せた。列は「年／著者／内容／本書の章／位置づけ」。
- **`sec:C-bibliography` 全章の文献リスト**：巻末の「参考文献」（自動生成）への案内 3 文。各項目に注記と「引用している章」が出ることを `dist/html/references.html` で確認して書いた。
- **まとめ**：6 項目。

## 2. 載せた文献の数

- 付録C で `\cite` した文献：**180 点**（既存の章の yaml にあるもの 145 点、新しく登録したもの 35 点）。
- 節ごとの異なりキー数：読み進め方 65、教科書 49、総説と講義ノート 84、原論文 52（うち表の中は 51）。
- 表は 6 個（`tbl:C-routes`, `tbl:C-voices`, `tbl:C-orig-a`〜`tbl:C-orig-d`）。

## 3. 字数

- 本文（`\cite`・`\ref`・ラベル・表の罫線などのマークアップと空白を除く）：**約 17,400 字**。
- HTML に組んだ状態（[著者 年] の引用ラベルを含む）：約 21,600 字。ファイル全体（マークアップ込み）：約 26,200 字。
- 節ごと（マークアップ除去後）：導入 1,300／読み進め方 4,500／教科書 3,600／総説 3,700／原論文 3,600／文献リストとまとめ 600。

## 4. 検査の結果

- `build/build.sh lint book/appC.md`：error 0、warning 0、style 0。
- `build/build.sh html`：付録C が生成され（`dist/html/appC.html`）、未定義の引用・参照は 0（「??」なし）。ビルド全体の警告は、ch17.md・appB.md がないことと、`despagnat1976` の ch13.yaml と appC.yaml の食い違い（6 節参照）の 3 件。
- 初学者ペルソナでの通読で直した主な点：「総説」「講義ノート」「事典項目」「SEP」「arXiv」を導入で定義した。本文に出てこない人名のカタカナ表記（Jammer, Bacciagaluppi, Wilde, Mittelstaedt, Wheeler, Graham, Scarani, Maccone, Dehlinger, Mitchell, Cabello, Hossenfelder, Palmer, Dowker）は原綴のままにした。本文で未定義の語（行列力学など）を説明から外した。内容を確認できていない本（Jammer、Bacciagaluppi–Valentini、Griffiths の教科書、Busch ほか 2016）には難易度の表示をつけず、題名・副題・著者から言えることだけを書いた。

## 5. 新しく yaml に追加した文献（35 点）と典拠

既存の 145 点は、章の yaml の label, authors, year, title, venue, url をそのまま写した（note は写さず、章の note が使われる）。新規 35 点には読者向けの note をつけた。典拠の「A〜D」は `research/A-nogo-theorems.md`、`B-interpretations.md`、`C-measurement-decoherence-information.md`、`D-japanese-sources-terminology.md` を指す。

| key | 文献 | 典拠 |
|:--|:--|:--|
| wilde2017 | Wilde, Quantum Information Theory (2nd ed.) | B, C。DOI を Crossref で確認（Crossref のオンライン公開年は 2016。調査ノートの 2017 を採った） |
| bacciagaluppi2009 | Bacciagaluppi & Valentini, Quantum Theory at the Crossroads | A, B, C（B では二次確認の扱い）。DOI を Crossref で確認 |
| jammer1974 | Jammer, The Philosophy of Quantum Mechanics | B |
| becker2021 | ベッカー『実在とは何か』（吉田三知世 訳） | D。副題と ISBN を openBD で確認 |
| takabayashi2010 | 高林武彦『量子論の発展史』（ちくま学芸文庫） | D（紀伊國屋の書誌ページ、目次） |
| tsutsui2011 | 筒井泉『量子力学の反常識と素粒子の自由意志』 | A, D |
| kimura2026 | 木村元・平野琢也「ベル定理を詳解する」日本物理学会誌 81(1) | D（DOI つき） |
| hotta2021 | 堀田昌寛『入門 現代の量子力学』 | D（出版社ページ、目次） |
| tanimura2021 | 谷村省吾『量子力学10講』 | D（出版社ページ、目次） |
| busch2016 | Busch, Lahti, Pellonpää, Ylinen, Quantum Measurement | C, D。DOI を Crossref で確認 |
| ozawa2018 | 小澤正直『量子と情報』 | D（出版社ページ、目次） |
| morita2011 | 森田邦久『量子力学の哲学』 | D |
| namiki1992 | 並木美喜雄『量子力学入門』 | D |
| bell2004 | Bell, Speakable and Unspeakable in Quantum Mechanics (2nd ed.) | A, B。収録論文を Crossref の章一覧（DOI 10.1017/CBO9780511815676）で確認 |
| griffiths2002 | Griffiths, Consistent Quantum Theory | B。DOI を Crossref で確認（Crossref のオンライン公開年は 2001。印刷版の 2002 を採った） |
| wada2020 | 和田純夫『量子力学の解釈問題 — 多世界解釈を中心として』 | D |
| bruce2008 | ブルース（和田純夫 訳）『量子力学の解釈問題 — 実験が示唆する「多世界」の実在』 | D。書誌を openBD で確認 |
| wheeler1983 | Wheeler & Zurek (eds.), Quantum Theory and Measurement | A, B, C。部の構成を Crossref（DOI 10.1515/9781400854554）で確認 |
| dewitt1973 | DeWitt & Graham (eds.), The Many-Worlds Interpretation of Quantum Mechanics | B。収録内容を Crossref（10.2307/jj.28248892.*）で確認 |
| bohr1999 | ボーア『因果性と相補性』（山本義隆 編訳、岩波文庫） | D。書誌を openBD で確認 |
| tanimura2013 | 谷村省吾「波動関数は実在するか」数理科学 2013 年 12 月号 | D（著者公開の PDF） |
| leggett2002 | Leggett, J. Phys.: Condens. Matter 14, R415 | A, B, C。DOI を Crossref で確認 |
| ozawa2004 | 小澤正直「不確定性原理・保存法則・量子計算」日本物理学会誌 59(3) | D |
| tanimura2016 | 谷村省吾「メイドインジャパン物理用語：量子物理編 — 小澤の不等式」パリティ 31(2) | D（著者公開の PDF） |
| maccone2013 | Maccone, Am. J. Phys. 81, 854 | A。DOI を Crossref で確認 |
| scarani2012 | Scarani, Acta Physica Slovaca 62, 347（arXiv:1303.3081） | A |
| clauser1978 | Clauser & Shimony, Rep. Prog. Phys. 41, 1881 | A, B, D。DOI を Crossref で確認 |
| dehlinger2002 | Dehlinger & Mitchell, Am. J. Phys. 70, 903 | A。DOI を Crossref で確認 |
| goldstein2011 | Goldstein, Norsen, Tausk, Zanghì, "Bell's theorem", Scholarpedia 6(10), 8378 | A, B, D |
| hanson2019 | Hanson & Shalm（谷村省吾 監修）日経サイエンス 2019 年 2 月号 | D。https://www.nikkei-science.com/201902_054.html で確認 |
| cabello2017 | Cabello, "Interpretations of Quantum Theory: A Map of Madness" | B。DOI を Crossref で確認 |
| kimura2025 | 木村元「量子力学の基礎問題」数理科学 2025 年 1 月号 | D |
| vonbaeyer2013 | フォン・バイヤー「Qビズム 量子力学の新解釈」日経サイエンス 2013 年 7 月号 | D |
| pusey2018 | Pusey, Nature Physics 14, 977 | A。DOI を Crossref で確認 |
| brukner2022 | Brukner, Nature Reviews Physics 4, 628 | A, B, D。DOI を Crossref で確認 |

確認に使った外部の情報源：openBD API（https://api.openbd.jp/v1/get?isbn=…）、Crossref API（https://api.crossref.org）、日経サイエンスの記事ページ（上記）。いずれも書誌の照合だけに使った。

## 6. 既存の yaml・本文で見つけた誤り・不一致

`review/EDITOR-TODO.md` の末尾に追記した（7 項目）。要点は次のとおり。

1. **同じ key の書誌の食い違い**：`despagnat1976` だけ（ch06.yaml は更新済み、ch13.yaml が旧内容）。ch06 改稿担当がすでに EDITOR-TODO に記載している。ほかの 337 キーに章間の食い違いはない。
2. **巻末に印刷される note に内部向けの文言が残っている**：`gibney2025`（「research/B-interpretations.md 6.1 節」）、`heisenberg1955`、`holevo1973`、`albert1992`、`despagnat1976`（ch13）、`debroglie1928`、`hensen2015`。
3. **venue に確認状況が書かれている**：`schmid2023`、`yang2025`、`hoffreumon2026`、`bell1990`、`wigner1961`、`bohr1949`、`landsman2007`。bell1990 の再録頁は Crossref の章一覧で pp. 213–231。
4. **url**：`albert1992` と `debroglie1928` の url が SEP qm-bohm を指す。`tonomura2010` は openBD の API の URL、`sakurai2020` と `goldstein2002` は openlibrary の検索 URL。`ishizaka2024` は url が空。`heisenberg1958` は venue に出版社が二つ。
5. **label の形式の揺れ**：「Nielsen–Chuang 2010」「Busch–Heinonen–Lahti 2007」「Preskill (lecture notes)」、SEP 項目の「(SEP)」の有無、`mermin1990` の label「Mermin 1990a」、日本語著者の区切り。
6. **本文の誤り**：ch07.md:950「清水明の教科書がベルの不等式を最終章で扱っており」。出版社の目次では第 8 章がベルの不等式、第 9 章がまとめ。
7. **保守上の注意**：appC.yaml は章の yaml より先に読まれる。章の yaml の書誌を今後直すときは、appC.yaml の同じ key も直す必要がある（lint が食い違いを警告する）。

## 7. 載せるのを見送った文献と理由

- **内容を確認できていない**：上田正仁『現代量子物理学』、北野正雄『量子力学の基礎』、Heinosaari–Ziman の教科書、Holevo の著書、Zurek の 2025 年の著書、Bacciagaluppi–Crull のヘルマンについての本、木村元の日経サイエンスの記事（題名しか確認できない）。
- **書誌を確認できていない**：サクライ、ディラック、フォン・ノイマン、ロヴェッリ、アナンサスワーミーの邦訳、朝永振一郎『量子力学』、沙川・上田の著書、和田純夫『量子力学の多世界解釈』、高林武彦『量子力学 — 観測と解釈問題』、森田邦久『アインシュタイン vs. 量子力学』、堀田昌寛『量子情報と時空の物理』、ハイゼンベルク『部分と全体』、朝永「光子の裁判」（収録書が未確認）、Brukner 2017 と Bub–Pitowsky（頁が未確認）。
- **本書で定義していない話題が中心**：Wiseman–Milburn（連続測定と制御）、Conway–Kochen（自由意志定理。筒井の本の紹介で「本書では扱わなかった」と一言触れるにとどめた）。
- **本文の章の文献案内にはあるが付録C では省いたもの**：各章の個別の実験論文や補助的な文献（`adlam2023`、`camilleri2015`、`englert1996`、`hornberger2003` など）。付録C は「次に読むもの」に絞り、網羅は巻末の参考文献に任せた。

## 8. 未解決の問題・編集者への依頼

- ch17・付録A・付録B への `\ref` は入れていない（執筆時にファイルがなかった）。ch17 ができたら、道筋 5 に第 17 章の比較表への参照を足すかどうかを判断してほしい。
- 邦訳のある本（サクライ、ディラック、フォン・ノイマン、ハイゼンベルク、ロヴェッリなど）は、邦訳の書誌を確認できていないので原書だけを挙げた。日本語の読者には邦訳の情報が有用なので、書誌を確認できれば追記したい。
- 難易度の表示（入門・中級・上級）は、調査ノートの内容紹介と本書との対応から判断した目安であり、全文を通読したうえでの評価ではない文献を含む。内容を確認できていない本（4 節に挙げた 4 冊と Wheeler–Zurek の論文集）には表示をつけていない。
- 他の担当が章の yaml を改稿中なので、最終的な通しビルドの前に appC.yaml と章の yaml の食い違いを lint で確認してほしい。
