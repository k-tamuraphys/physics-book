# ビルドシステム

`book/chNN.md`（Pandoc Markdown + TeX 数式。規約は `meta/FORMAT.md`）から、次の 3 つを作る。

| 出力 | 場所 | 内容 |
|---|---|---|
| HTML 版 | `dist/html/index.html` | 章ごとのページ。目次・検索・索引・参考文献つき |
| 単一ファイル HTML 版 | `dist/book.html` | 画像・フォント・スクリプトをすべて埋め込んだ 1 ファイル |
| PDF 版 | `dist/book.pdf` | LuaLaTeX + jlreq（B5、横組） |

HTML 版はどちらもネットワークなしで動く（CDN などへの参照はない。`file://` で開ける）。

## 使い方

```sh
build/build.sh all        # 規約チェックの要約 → HTML → 単一ファイル HTML → PDF
build/build.sh html       # 章ごとの HTML 版だけ（数秒）
build/build.sh single     # 単一ファイルの HTML 版だけ
build/build.sh pdf        # PDF 版だけ（全体で 1〜2 分）
build/build.sh lint       # 原稿の規約チェック（全章）
build/build.sh lint book/ch03.md      # 1 章だけ
build/build.sh sample     # 動作確認用のサンプル（build/sample/）→ dist/sample/
build/build.sh clean      # キャッシュ（build/.cache）を消す
build/build.sh help
```

- どのディレクトリから実行してもよい。`PATH` などは `build.sh` が設定する。
- 書きかけの章があってもビルドは止まらない。ファイルのない章はスキップされ、章番号は詰めない
  （`ch05.md` がなくても `ch06.md` は第6章）。未執筆の章への参照は、番号だけ（リンクなし）か
  「??」で出力され、ビルドの最後に一覧が出る。
- 警告（未定義ラベル、未登録の文献など）は表示されるが、終了コードは 0。
  `build/build.sh html --strict` のように `--strict` を付けると、警告が 1 つでもあれば終了コード 1 になる。
- 終了コードが 0 でないのは、pandoc や LuaLaTeX が失敗して出力が作れなかったときだけ。

### 執筆者向け：自分の章を確かめる

```sh
build/build.sh lint book/ch07.md     # 規約違反を行番号つきで表示
build/build.sh html                  # dist/html/ch07.html をブラウザで開く
```

`lint` の出力は `ファイル:行: [レベル] 内容`。レベルは 3 段階。

| レベル | 意味 | 例 |
|---|---|---|
| `error` | 出力が壊れる、または必須の規約に反する | 未定義・重複ラベル、未登録の文献、`$$` の閉じ忘れ、図ファイルなし、roadmap・summary なし、ボックス内の図表 |
| `warning` | 規約違反だがビルド側で吸収している | `::: question {…}` の書き方、`\tag`、`align` 環境、「第3章」の手書き、ラベルの命名、空行の不足 |
| `style` | 表記の統一（`meta/STYLE.md`） | 禁止表現、斜体、全角の英数字、ラベルの大文字、「要請1」の手書き |

`error` か `warning` があれば終了コード 1（`--strict` で `style` も含む）。`--level error` で表示を絞れる。
`--summary` は件数の表だけを出す。未執筆の章を指す参照は誤りに数えず、最後に一覧で示す。

## ツールの場所

すべてユーザー領域の `/workspace/tools/` にある（root 不要）。別の場所に置いた環境では
`QI_TOOLS=/path/to/tools build/build.sh all` とする。

| ツール | 版 | 場所 | 用途 |
|---|---|---|---|
| pandoc | 3.14 | `/workspace/tools/pandoc/bin/pandoc` | Markdown の構文解析と HTML / LaTeX への書き出し |
| TeX Live | 2026（LuaHBTeX 1.24.0） | `/workspace/tools/texlive/bin/aarch64-linux/` | PDF 版 |
| Node.js | 24 | システムのもの | KaTeX と esbuild の実行 |
| KaTeX | 0.19.1 | `/workspace/tools/node/node_modules/katex` | HTML 版の数式（ビルド時に変換）とフォント |
| esbuild | 0.28.2 | `/workspace/tools/node/node_modules/esbuild` | インタラクティブ図のバンドル |
| PyYAML ほか | — | `/workspace/tools/pylib` | `book.yaml` と `refs/*.yaml` の読み込み |
| Playwright + Chromium | 1.65.1 | `/workspace/tools/node/node_modules/playwright`, `/workspace/tools/playwright-browsers`, `/workspace/tools/chromium-libs` | 動作確認（スクリーンショット）だけに使う。ビルドには不要 |
| IPAex ゴシック | 4.01 | `/workspace/tools/fonts/ipaexg00401/` | 図（bookstyle）と動作確認用ブラウザのフォント |

TeX Live は `scheme-basic` に必要なパッケージだけを足したもの
（luatexja, jlreq, haranoaji, newcomputermodern, tcolorbox, longtable 関連, hyperref ほか）。
パッケージを足すときは `/workspace/tools/texlive/bin/aarch64-linux/tlmgr install 名前`。

## しくみ

```
book/chNN.md ─┐
build/book.yaml（章立て）
build/macros.tex（数式マクロ）
book/refs/*.yaml（文献）
              │
              ▼
 (1) 前処理（テキスト）        規約からの小さなずれを直す           qibook/core.py  normalize_source
 (2) pandoc -t json            Markdown → 構文木（AST）             parse_markdown
 (3) 番号付け（AST）           章・節・式・図・表・ボックスに番号    Book._number_chapter
              │                ラベル → 番号の表を本全体で 1 つ作る
      ┌───────┴────────┐
      ▼                ▼
 (4a) HTML 用の変換    (4b) LaTeX 用の変換                         qibook/html.py / qibook/latex.py
      数式 → KaTeX          数式 → equation 環境
      参照 → リンク          参照 → \hyperlink
      ▼                ▼
 (5a) pandoc -t html5  (5b) pandoc -t latex                        章ごとに本文だけを書き出す
      ▼                ▼
 (6a) ページの組み立て (6b) main.tex の組み立て → lualatex         build/.cache/latex/book/
      dist/html/, dist/book.html   dist/book.pdf
```

要点は、**番号付けと相互参照の解決を (3) で 1 回だけ行う**こと。HTML 版と PDF 版は同じ番号表を
使うので、式番号・図番号・定理番号が 2 つの版で食い違うことはない（LaTeX のカウンタには頼らず、
決めた番号を LaTeX に渡している）。

### 番号

- 章番号は `build/book.yaml` での並び順で決まる。序章は「序章」（節・式などは 0.1, (0.1)）、
  付録は A, B, C。
- 節 `##` は「章.節」、小節 `###` は「章.節.小節」。
- 式・図・表は章ごとの通し番号（`(3.12)`、図 3.4、表 3.1）。
- `definition` `theorem` `example` は種類ごとに章内で通し番号（定義 3.2、定理 3.1 が別々に進む）。
  `theorem` は補題・命題・系を兼ねる（FORMAT §4 のとおり、種類は題で書き分ける）。
- `postulate` は `number="N"` で指定した番号（要請 N）。再掲（同じ番号の 2 回目）もできる。
- `proof` `note` `column` `question` `key` `summary` は番号なし。

### 相互参照と文献

- `\ref{label}` は番号だけ、`\eqref{label}` は括弧つきの番号になる。どちらもリンクになる。
  本文中でも数式中でも使える。
- `\cite{key}`、`\cite[p.~12]{key}`、`\cite{a,b}` は `[著者 年]` 形式（`refs/*.yaml` の `label`）に
  なり、巻末の参考文献へリンクする。参考文献は全章の `refs/chNN.yaml` をまとめて 1 つの一覧にし、
  各文献に「引用している章」を付ける。同じキーが複数の章の yaml にあって内容が違うときは警告する。
- 未定義のラベルは「??」になり、警告が出る。

### HTML 版

- 数式はビルド時に KaTeX で HTML に変換する（`build/katex_render.js`。結果は `build/.cache/` に
  キャッシュ）。読者のブラウザでは数式用の JavaScript は動かない。式番号は KaTeX の外に置くので、
  幅の広い式は式だけが横スクロールし、番号は動かない。
- `build/assets/book.css`、`build/assets/book.js` がスタイルと動作のすべて。外部ライブラリなし。
  機能：サイドバーの目次（現在位置の表示）、全文検索（ビルド時に作った索引を使う）、
  明るい配色／暗い配色、本文書体の切り替え（明朝／ゴシック）、前後の章への移動、
  定義・定理の索引ページ、参考文献ページ、脚注、スマートフォン向けのレイアウト、印刷用スタイル。
- 図は SVG を使う（`figures/fig-NN-*.svg`）。
- `interactive="名前"` の図は、`interactive/名前.js` があれば esbuild で 1 ファイルにまとめて
  組み込む。なければ静止図のまま（ビルドの最後に名前の一覧が出る）。モジュールの書き方は
  `interactive/README.md`。
- 単一ファイル版は、同じ内容を 1 つの HTML にまとめ、CSS・JS・フォント（woff2）・図を
  すべて埋め込む。全章が 1 ページに並び、目次と相互参照はページ内の移動になる。

### PDF 版

- `jlreq`（`book, paper=b5j, 10pt, twoside, openany`）+ `luatexja-preset[haranoaji,deluxe]`。
  欧文と数式は New Computer Modern。プリアンブルは `build/latex/preamble.tex`。
- ボックスは tcolorbox（ページをまたげる）。表は longtable（列幅は内容から自動で決める）。
- 図は PDF 版（`figures/fig-NN-*.pdf`）を使う。
- 版面より広い別行立て数式は、版面の幅まで自動で縮小する（ビルドの出力に個数と、
  80% 未満に縮小した式の番号が出る）。
- 中間ファイルは `build/.cache/latex/book/`（`main.tex`、`main.log`）。LuaLaTeX は相互参照が
  落ち着くまで最大 4 回実行する。

## ファイル

| ファイル | 内容 |
|---|---|
| `build.sh` | 入口。ツールへのパスを設定して下の 2 つを呼ぶ |
| `build.py` | ビルドの本体（`html` `single` `pdf` `all`、`--config`、`--strict`） |
| `lint.py` | 規約チェック（ビルドとは独立。pandoc を使わず原稿を直接読む） |
| `book.yaml` | 本の構成：部と章の並び、各ディレクトリの場所。章を増やすときはここに書く |
| `macros.tex` | 数式マクロの唯一の定義。HTML 版（KaTeX）と PDF 版の両方が読む |
| `qibook/core.py` | 前処理、構文解析、番号付け、文献、HTML・LaTeX 共通の変換 |
| `qibook/html.py` | HTML 版（章ごと・単一ファイル）、検索索引、インタラクティブ図のバンドル |
| `qibook/latex.py` | PDF 版（LaTeX への変換、表の列幅、LuaLaTeX の実行、ログの要約） |
| `katex_render.js` | 数式をまとめて KaTeX に通す Node スクリプト |
| `assets/book.css`, `assets/book.js` | HTML 版のスタイルと動作 |
| `latex/preamble.tex` | PDF 版のプリアンブル |
| `sample/` | 動作確認用のサンプル本（下記） |
| `.cache/` | キャッシュと LaTeX の中間ファイル（消してよい） |

### マクロを足すとき

`build/macros.tex` に 1 行 1 定義で書く。使える書式は `\newcommand{\名前}[引数の数]{本体}` と
`\DeclareMathOperator{\名前}{文字列}` の 2 つだけ（HTML 側がこのファイルを機械的に読むため）。
本体には KaTeX と LaTeX（amsmath, amssymb）の両方にある命令だけを使う。

### 章を足すとき

`build/book.yaml` の `parts` に `{file: chNN.md, label: "ch:NN", title: "…"}` を足す。
番号は並び順で決まる。`title` は未執筆の章を目次に出すためと、原稿の見出しとの食い違いの検査に使う
（出力に使う題は原稿の 1 行目）。

## サンプル（動作確認）

`build/sample/` は FORMAT.md のすべての機能を使う小さな本で、本番のビルドには含まれない。

```sh
build/build.sh sample            # → dist/sample/html/, dist/sample/book.html, dist/sample/book.pdf
build/build.sh sample html       # HTML 版だけ
```

- `sample/book/ch00.md`〜`ch02.md`, `appA.md`：序章・章・付録、全種類のボックス、番号つき／なしの式、
  複数行の式、図（幅指定、インタラクティブ、未実装のインタラクティブ）、表、脚注、章をまたぐ参照、
  未執筆の章（`ch03.md` はわざと置いていない）への参照、未定義ラベル、未登録の文献。
  最後の 3 つは警告が出るのが正しい動作。
- `sample/interactive/sample-slider.js`：インタラクティブ図の最小の実例。
- `sample/fig_99_sample.py`：サンプル用の図 `figures/fig-99-sample.{svg,pdf,png}` を bookstyle で作る。
- `sample/lint-fixture.md`：`lint.py` の検査項目をひととおり踏む、わざと規約に反した原稿。
  `build/build.sh lint --config build/sample/book.yaml build/sample/lint-fixture.md` で、
  各検査が働くことを確かめられる（サンプルのビルドには含まれない）。

ビルドシステムを直したときは、`build/build.sh sample` と `build/build.sh all` の両方が
通ることを確かめる。

## ビルド側で吸収している書き方

FORMAT.md どおりでなくても、次のものは正しく出力する（`lint` は `warning` か `style` で知らせる）。

- `::: question {#q:…}` のように、種類を波括弧の外に書いたボックス
- ボックスや `$$`、表、リストの前後に空行がない
- `$$ … $$` の中の空行
- `$$` の中の `\begin{align}`・`\begin{gather}`・`\begin{equation}`（`aligned` などに読み替える）、
  `$$` で囲まずに直接書いた数式環境
- `\tag{…}`（取り除いて自動の番号を使う）
- 章のラベル `{#ch:NN}` が `book.yaml` と食い違う、または付いていない
- ラベルのない `###` 小節（自動で id を付ける。参照はできない）
- 本文や文献情報の中の Unicode の上付き・下付き数字（`10⁻⁸`）と `⟨ ⟩`（PDF 版で字形のある組み方に置き換える）
- 版面より広い別行立て数式（HTML：横スクロール、PDF：縮小）
- ボックスの中の表や図（番号は通常どおり付く。PDF 版ではボックス内に固定して置く）

## 既知の制限

- **序章の番号**：序章の節・式・図は 0.1、(0.1)、図 0.1 と数える（章番号を出さない書き方は
  FORMAT に定めがないため）。
- **PDF の図・表の位置**：図は LaTeX のフロートとして置くので、参照した段落から 1 ページほど
  離れることがある。長い表はページをまたぐが、表の直前の段落や見出しだけがページの下に残ることが
  ある。
- **PDF の表の列幅**：内容の長さから自動で決める。数式の多い列は見積もりが粗く、折り返しが
  不自然になることがある。
- **PDF の広い数式**：自動で縮小するので、極端に長い 1 行の式は字が小さくなる。ビルドの出力に
  「80% 未満に縮小した式」として番号が出るので、原稿で改行位置（`\\`）を増やすとよい。
- **未執筆の章への参照**：章ラベル（`ch:NN`）は番号が決まっているのでそのまま出るが、リンクには
  ならない。節・式などは「??」になる。
- **検索**：HTML 版の検索は本文の文字列の部分一致（かな漢字の読みや形態素は見ない）。
  数式の中身は検索できず、結果の抜粋では数式が省かれる。
- **HTML 版の本文書体**：和文の明朝体・ゴシック体は読者の端末のフォントを使う（埋め込んでいるのは
  KaTeX の数式フォントだけ）。端末に明朝体がなければゴシック体で表示される。
- **インタラクティブ図**：`interactive/` にモジュールがない図は静止図で出力される。
  PDF 版は常に静止図。
- **KaTeX にない命令**：`macros.tex` にも KaTeX にもない TeX 命令を数式で使うと、HTML 版では
  その式が赤字のソース表示になり、警告が出る（PDF 版では LaTeX のエラーになることがある）。
  `\newcommand` を原稿に直接書くことはできない（FORMAT §3）。
- **差分ビルドはしない**：毎回すべての章を処理する。HTML 版は数秒（KaTeX の結果はキャッシュする）、
  PDF 版は LuaLaTeX を複数回実行するので全体で 1〜2 分かかる。
