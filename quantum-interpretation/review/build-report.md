# ビルドシステム報告

対象：`build/`（ビルドシステム）、`interactive/README.md`、`dist/`（出力）。
`book/`、`book/refs/`、`meta/` には手を加えていない。`figures/` に足したのはサンプル用の図
`fig-99-sample.{svg,pdf,png}` だけである（生成スクリプトは `build/sample/fig_99_sample.py`）。

最終確認の時点（原稿は ch00〜ch12 の 13 章、付録と ch13〜ch17 は未執筆）で、
キャッシュを消した状態からの `build/build.sh all` は終了コード 0、所要 104 秒。

| 出力 | 場所 | 大きさ |
|---|---|---|
| HTML 版 | `dist/html/index.html`（章ごと 13 ページ + 索引 + 参考文献） | — |
| 単一ファイル HTML 版 | `dist/book.html` | 19.7 MB |
| PDF 版 | `dist/book.pdf` | 512 ページ、4.5 MB |
| サンプル | `dist/sample/html/`, `dist/sample/book.html`, `dist/sample/book.pdf` | 19 ページ |

使い方としくみの詳細は `build/README.md`、インタラクティブ図の書き方は `interactive/README.md` にある。

## 1. 実装方式

```
book/chNN.md → (1) 前処理 → (2) pandoc -t json → (3) 番号付け（AST、1 回だけ）
                                                   ├→ (4a) HTML 用の変換 → pandoc -t html5 → ページの組み立て
                                                   └→ (4b) LaTeX 用の変換 → pandoc -t latex → main.tex → lualatex
```

- **番号と相互参照は Python で 1 回だけ決める。** 章・節・式・図・表・ボックスの番号を構文木の上で
  振り、ラベル → 番号の表を本全体で 1 つ作る。HTML 版と PDF 版は同じ表を使うので、番号が版によって
  食い違うことはない（LaTeX のカウンタには頼らず、決めた番号を渡している）。pandoc のフィルタ
  （pandoc-crossref など）は使っていない。
- **HTML の数式は KaTeX でビルド時に変換する。** 読者のブラウザで数式用のスクリプトは動かない。
  式番号は KaTeX の外に置き、広い式は式だけが横スクロールする。
- **マクロは `build/macros.tex` の 1 か所。** KaTeX と LuaLaTeX の両方がこのファイルを読む。
- **HTML 版は外部ライブラリなし**（`build/assets/book.css`, `book.js` のみ）。目次、全文検索、
  明暗の配色、書体の切り替え、定義・定理の索引、参考文献、脚注、スマートフォン用のレイアウト、印刷用スタイル。
  CDN などへの参照はなく、`file://` で開ける。
- **インタラクティブ図**は `interactive/名前.js` を esbuild で 1 ファイルにまとめて組み込む。
  モジュールがない、または実行時に失敗したときは静止図のまま。PDF 版は常に静止図。
- **PDF 版**は jlreq（B5、10pt、横組）+ luatexja（原ノ味フォント）+ New Computer Modern。
  ボックスは tcolorbox、表は longtable。
- **書きかけの原稿でも止まらない。** ファイルのない章はスキップ（章番号は詰めない）。未執筆の章への
  参照は番号だけ（リンクなし）か「??」になり、最後に一覧を出す。
- **`build/lint.py`** はビルドとは独立した規約チェック。`ファイル:行: [レベル] 内容` の形で報告する。
  レベルは error（出力が壊れる／必須の規約）、warning（違反だがビルドが吸収）、style（表記）。

| ファイル | 内容 |
|---|---|
| `build/build.sh` | 入口（`html` `single` `pdf` `all` `lint` `sample` `clean` `help`） |
| `build/build.py`, `build/qibook/{core,html,latex}.py` | ビルド本体 |
| `build/lint.py` | 規約チェック |
| `build/book.yaml` | 章立て（OUTLINE §2 に対応） |
| `build/macros.tex` | 数式マクロ |
| `build/assets/book.{css,js}`, `build/katex_render.js`, `build/latex/preamble.tex` | HTML / PDF の体裁 |
| `build/sample/` | 動作確認用のサンプル本と lint の検査用原稿 |
| `build/README.md`, `interactive/README.md` | 説明書 |

## 2. インストールしたツール

すべて `/workspace/tools/` の下（root 不要）。`build/build.sh` が `PATH` などを設定する。

| ツール | 版 | 場所 | 大きさ |
|---|---|---|---|
| pandoc | 3.14 | `/workspace/tools/pandoc/bin/pandoc` | 174 MB |
| TeX Live | 2026（LuaHBTeX 1.24.0）。scheme-basic + 必要なパッケージ | `/workspace/tools/texlive/bin/aarch64-linux/` | 421 MB |
| KaTeX | 0.19.1 | `/workspace/tools/node/node_modules/katex` | （node 全体で 34 MB） |
| esbuild | 0.28.2 | `/workspace/tools/node/node_modules/esbuild` | |
| Playwright | 1.65.1 | `/workspace/tools/node/node_modules/playwright` | |
| Chromium（headless shell）と依存ライブラリ | — | `/workspace/tools/playwright-browsers`, `/workspace/tools/chromium-libs` | 287 MB + 155 MB |
| フォント設定 | — | `/workspace/tools/fonts/fonts.conf` | |

Playwright と Chromium は動作確認（スクリーンショット）にだけ使う。ビルドには不要。
Node.js（v24）と Python 3.9 はシステムのもの、PyYAML・PyMuPDF は既存の `/workspace/tools/pylib` を使った。
ダウンロードした配布物は `/workspace/tools/_dl/` にある（消してよい）。

## 3. 動作確認

### 3.1 実行して確かめたこと

| 項目 | 結果 |
|---|---|
| `build/build.sh clean` → `all`（本番、キャッシュなし） | 終了コード 0、104 秒（HTML 7.7 秒、単一ファイル 1.9 秒、PDF 92 秒） |
| `build/build.sh html` / `single` / `pdf` を個別に | いずれも終了コード 0 |
| `build/build.sh sample` | 終了コード 0。警告 3 件はサンプルがわざと入れているもの（未執筆の章、未定義ラベル、未登録の文献） |
| `build/build.sh lint` | 動作する。違反があるので終了コード 1（§6） |
| `build/build.sh html --strict` | 警告があるので終了コード 1（意図どおり） |
| `build/build.sh lint --config build/sample/book.yaml build/sample/lint-fixture.md` | わざと違反させた原稿で error 36 / warning 36 / style 11 を検出（各検査が働く） |
| PDF のログ | 字形の欠け（Missing character）なし、5pt を超えるはみ出しなし |
| HTML のオフライン動作 | ネットワークを切ったブラウザで外部への要求 0 件、コンソールのエラーなし（本番 4 ページ、サンプル全ページ） |

### 3.2 スクリーンショットで確認できた点

HTML 版（headless Chromium、ネットワーク遮断）：

- サンプル：全種類のボックス（定義・要請・定理・証明・例・注意・コラム・素朴な疑問・要点・位置づけ・まとめ）、
  番号つき／番号なしの式、複数行の式、式・図・表・定理・節・章への参照のリンクと番号、章をまたぐ参照、
  序章と付録の番号、表、図（幅指定）、脚注、文献の引用と参考文献ページ（引用している章へのリンク）、
  定義・定理の索引ページ、前後の章への移動
- インタラクティブ図：モジュールがある図は操作できる図に置き換わり（静止図は隠れる）、ない図は静止図のまま
- 暗い配色（OS の設定に追従、ボタンで切り替え）、書体の切り替え、幅 390px のレイアウトとメニュー
- 検索（結果の一覧、別ページへ移動した後の強調表示）
- 単一ファイル版：表紙と目次、`#ラベル` での移動、図の埋め込み、インタラクティブ図
- 本番：第10章（横スクロールする広い式 (10.12) と式番号）、第12章（図 12.3、検索「ハイゼンベルク切断」15 件）、
  第11章（幅 390px）、単一ファイル版の第12章（暗い配色、定理 12.1 と証明）。これ以前の段階で序章〜第6章も確認した

PDF 版（PyMuPDF で画像にして確認）：

- サンプル：扉、目次、部扉、章扉、全種類のボックス、式番号、図、表、脚注、参考文献、
  上付き・下付きの Unicode 文字、版面より広い式の縮小
- 本番：第10章（縮小された式 (10.12)、表 10.3）、第12章の章扉と位置づけのボックス、図 12.3、参考文献。
  これ以前の段階で目次、序章〜第6章の数ページ、長い表も確認した

### 3.3 確認できなかった点

- **本番の全ページの通読はしていない。** PDF 512 ページのうち目で見たのは数十ページ、HTML も各章の一部だけ。
  ログ上のエラーがないことは確かめたが、個々の図表の位置や改ページの良し悪しは見ていない。
- **明朝体での表示。** 確認用の環境には和文の明朝体がなく、HTML 版の本文はゴシック体で表示された
  （HTML 版は読者の端末のフォントを使う。§4）。
- **Chromium 以外のブラウザ**（Firefox、Safari）と、実機のスマートフォンでのタッチ操作。
- **HTML 版の印刷**（印刷用スタイルは書いたが、出力は見ていない）。
- **本番のインタラクティブ図。** `interactive/` にモジュールがまだないので、本番では 7 個すべて静止図で出力されている
  （`sg-sequence`, `mz-interferometer`, `double-slit`, `bloch-sphere`, `chsh`, `mermin-square`, `measurement-chain`）。
  組み込みのしくみはサンプルのモジュール（`build/sample/interactive/sample-slider.js`）でだけ確かめた。
- **付録と ch13〜ch17。** 原稿がないので、付録の番号（A.1、(A.1)）はサンプルでだけ確かめた。

## 4. 既知の制限

1. **序章の番号**：節・式・図は 0.1、(0.1)、図 0.1 と数える（FORMAT に定めがない）。
2. **PDF の図・表の位置**：図はフロートなので、参照した段落から 1 ページほど離れることがある。
   長い表はページをまたぐが、直前の段落や見出しだけがページ下に残ることがある。
3. **PDF の表の列幅**：内容の長さから自動で決める。数式の多い列は折り返しが不自然になることがある。
4. **PDF の広い数式**：版面に収まらない別行立て数式は自動で縮小する。本番では 27 個が該当し、
   最小は式 (10.12) の 69%（読めるが字が小さい）。他は 80% 以上。原稿で改行を増やせば解消する。
   HTML 版では縮小せず横スクロールになる。
5. **未執筆の章への参照**：章ラベルは番号だけ（リンクなし）、節・式などは「??」。現在は `sec:14-cut`（ch11.md:375）の 1 件。
6. **検索**：部分一致のみ。数式の中身は検索できない。
7. **HTML 版の和文書体**：読者の端末のフォントを使う（埋め込みは KaTeX の数式フォントだけ）。
8. **差分ビルドはしない**：毎回全章を処理する（HTML 数秒、PDF 1〜2 分）。
9. **数式で使える命令**：KaTeX と LaTeX の両方にあるものに限る。KaTeX にない命令は HTML 版でその式が
   ソースのまま赤字になり、警告が出る（現在の原稿では 0 件）。

どうしても対応できなかった FORMAT の項目はない。

## 5. FORMAT の曖昧な点（ビルド側で吸収したもの）

原稿を直さなくても正しく出力される。規約を明確にするなら、次のように読むのが現状の原稿と合う。

| 点 | ビルド側の扱い |
|---|---|
| 「節には必ずラベル」が `###` にも及ぶか | `##` だけ必須とした。ラベルのない `###` は自動で id を振る（参照はできない） |
| ボックスの開始行 `::: question {#…}` | `::: {.question #…}` と同じに扱う（lint は warning） |
| 要請の再掲（第4章が要請 2・3 を一般の形で述べ直す） | 同じ `number` の `postulate` を複数許す。ラベルは `post:2-general` の形も可 |
| 「要請1」「要請2・3」を本文に手で書く | 要請番号は本全体で固定なので許す（lint は style で件数だけ知らせる） |
| `summary` の後ろに置けるもの | 「次章への接続」「文献案内」の節と note・column は可とした |
| 章の範囲「第\ref{ch:03}〜\ref{ch:06}章」 | そのまま出力する |
| 文献案内での他書の章番号（「文献\cite{…}の第 12 章」） | 手書きの章番号とはみなさない |
| `$$` の中の `align` などの環境、`\tag`、空行 | `aligned` に読み替え、`\tag` は取り除き、空行は詰める |
| 文献情報や本文中の Unicode の上付き・下付き文字（`10⁻⁸`）、`⟨ ⟩` | PDF 版で字形のある組み方に置き換える（`book/refs/ch07.yaml`, `ch11.yaml` の note にある） |

## 6. 原稿側の規約違反

最終確認時点の `build/build.sh lint` の結果：**error 1、warning 22、style 25**。
出力が壊れているものはない（すべてビルド側で吸収済み）。原稿は更新され続けているので、
最新の状態は `build/build.sh lint` で確かめてほしい。

### error（1 件）

- `book/ch01.md:443`：ボックス（例 `ex:01-gloves`）の中に表がある（FORMAT：ボックス内に図や表を置かない）。
  出力は HTML・PDF とも崩れていない。

### warning（22 件）

- **ボックスの開始行が `::: question {…}`**（規約は `::: {.question …}`）：
  `ch00.md:70`、`ch01.md:380`、`ch02.md:143`、`ch02.md:317`
- **章番号の手書き**（規約は `第\ref{ch:NN}章`）：
  `ch00.md:114`（第6章）、`ch02.md:309`（表のキャプション「第2章の実験による…」）、
  `ch03.md:8, 23, 261, 431, 438, 462, 476, 535, 967, 971, 983`（第1章・第2章。462 行は小節の見出し
  「第2章の実験 1〜3 を計算で再現する」）、`ch04.md:6`（第3章）、`ch11.md:264`（第3章）
- **`summary` が章末にない**：`ch05.md:786`（後ろの 797 行に小節「古典的世界観の特徴の現状」がある）
- **証明が定理の直後にない**（間に段落が 1 つある）：`ch06.md:929`、`ch10.md:320`

### style（25 件）

- **ラベルに大文字**（命名規則は英小文字とハイフン。動作に支障はない）：
  `eq:01-dAdt`（ch01:150）、`eq:03-H-spin`（ch03:910）、`eq:06-reduced-C`（ch06:685）、
  第7章の 11 個（`eq:07-Exy`, `eq:07-L`, `eq:07-I`, `eq:07-E-det`, `eq:07-bell-model-E`, `eq:07-S`,
  `eq:07-E-prob`, `eq:07-E-quantum`, `eq:07-S-quantum`, `eq:07-S-phi`, `eq:07-S-square`）、`eq:08-V2`（ch08:55）
- **「要請N」の手書き**（リンクにするなら `要請\ref{post:N}`。許容している）：
  ch03 66 行、ch11 63 行、ch12 16 行、ch04 14 行、ch06 14 行、ch05 12 行、ch09 8 行、ch10 6 行、ch08 2 行、ch00 1 行

### 以前あったが、最終確認時点では解消していたもの

未登録の文献（ch08〜ch12）、章の yaml 間での文献の内容の食い違い、`summary` や `key` のない章、
未定義のラベル（`sec:10-gpt` など）、OUTLINE 指定の節ラベルの欠け。執筆者側で直されたとみられる。

### 規約違反ではないが、原稿で直すと読みやすくなる点

- 式 (10.12)（`ch10.md` の `eq:10-tele-identity`）は 1 行が長く、PDF 版で 69% に縮小されている。
  `aligned` で 2 行に分けるとよい。
