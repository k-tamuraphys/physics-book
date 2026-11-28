# 原稿形式の規約（FORMAT）

本書の原稿は **Pandoc Markdown + TeX 数式** の単一ソースで書く。同じソースから次の 2 つを生成する。

- **HTML 版**（主たる閲覧形態）：章間ナビゲーション、検索、操作できる図（インタラクティブ図）を備える。数式は TeX 記法を MathJax/KaTeX で組む。
- **PDF 版**（LaTeX 組版）：印刷・通読用。インタラクティブ図は静止図で代替する。

したがって原稿は「両方の出力で正しく処理できる書き方」に限定する。以下の規約は、執筆者とビルドシステムの間の**契約**である。規約にない書き方（生の HTML、生の LaTeX 環境など）は使わない。

## 1. ファイル構成

```
quantum-interpretation/
  book/ch00.md … ch17.md      本文（1 章 1 ファイル）
  book/appA.md, appB.md, appC.md  付録
  book/refs/chNN.yaml          その章で引用する文献データ
  figures/fig-NN-slug.{svg,pdf,png}   図（スクリプトから生成）
  figures/src/fig_NN_slug.py   図の生成スクリプト（bookstyle.py を使う）
  checks/chNN_*.py             数値・恒等式の検算スクリプト
  interactive/                 インタラクティブ図（HTML 版のみ。別担当が実装）
  meta/                        本規約類
  research/                    文献調査ノート
  review/                      査読フィードバック
  build/                       ビルドスクリプト
```

## 2. 見出しとラベル

- 各ファイルの先頭行は章見出し。章のラベルは `ch:NN`（付録は `ch:A` など）で固定。

  ```markdown
  # ベルの定理 {#ch:07}
  ```
- 節は `##`、小節は `###`。`####` 以下は使わない。節には必ずラベルを付ける。`OUTLINE.md` に指定された節ラベルはそのまま使う（他章から参照されるため）。

  ```markdown
  ## CHSH 不等式の導出 {#sec:07-chsh}
  ### 決定論的な場合 {#sec:07-chsh-det}
  ```
- **章番号・節番号・式番号・図番号を本文に手で書かない。** 番号はビルド時に自動で振られる。見出しにも番号を書かない。
- ラベルの命名：`<種別>:<章番号2桁>-<英小文字とハイフンの短い名前>`。種別は下表のとおり。ラベルは本全体で一意でなければならない（章番号を含めることで保証する）。

| 種別 | 対象 | 例 | 本文での参照の書き方 | 出力例 |
|---|---|---|---|---|
| `ch` | 章 | `ch:07` | `第\ref{ch:07}章` | 第7章 |
| `sec` | 節・小節 | `sec:07-chsh` | `\ref{sec:07-chsh}節` | 7.3節 |
| `eq` | 式 | `eq:07-chsh` | `式\eqref{eq:07-chsh}` | 式(7.5) |
| `fig` | 図 | `fig:07-setup` | `図\ref{fig:07-setup}` | 図7.2 |
| `tbl` | 表 | `tbl:07-loopholes` | `表\ref{tbl:07-loopholes}` | 表7.1 |
| `def` | 定義 | `def:03-state` | `定義\ref{def:03-state}` | 定義3.1 |
| `post` | 要請 | `post:1` | `要請\ref{post:1}` | 要請1 |
| `thm` | 定理 | `thm:07-chsh` | `定理\ref{thm:07-chsh}` | 定理7.1 |
| `ex` | 例 | `ex:03-sg` | `例\ref{ex:03-sg}` | 例3.2 |

- `\ref{...}` は番号だけに、`\eqref{...}` は括弧つき番号に置き換わる（いずれもリンクになる）。「第」「章」「節」「式」「図」などの語は執筆者が書く。
- 付録の章は `付録\ref{ch:A}`（出力：付録A）。

## 3. 数式

- 文中数式は `$...$`、別行立て数式は `$$...$$`。別行立て数式は前後に空行を置き、`$$` は独立した行に書く。

  ```markdown
  したがって確率は

  $$
  \Pr(a_i) = \abs{\braket{a_i}{\psi}}^2
  \label{eq:03-born}
  $$

  となる。
  ```
- 番号を付けたい式には `\label{eq:NN-name}` を書く（1 つの `$$` ブロックにつき 1 個まで、ブロックの末尾に置く）。ラベルのない式には番号が付かない。後で参照する式、重要な式にはラベルを付ける。`\tag` は使わない。
- 複数行の式は `aligned` 環境を使う（`align`, `equation`, `eqnarray` は使わない）。

  ```markdown
  $$
  \begin{aligned}
  \braket{+}{+} &= \tfrac{1}{2}\bigl(\bra{0}+\bra{1}\bigr)\bigl(\ket{0}+\ket{1}\bigr) \\
  &= \tfrac{1}{2}\bigl(\braket{0}{0}+\braket{0}{1}+\braket{1}{0}+\braket{1}{1}\bigr) \\
  &= 1
  \end{aligned}
  $$
  ```
- 行列は `pmatrix`。場合分けは `cases`。
- **使えるマクロ**（`build/macros.tex` に定義。これ以外の独自マクロを章内で定義しない）：

| マクロ | 意味 | 出力 |
|---|---|---|
| `\ket{\psi}` | ケット | $\lvert\psi\rangle$ |
| `\bra{\psi}` | ブラ | $\langle\psi\rvert$ |
| `\braket{\phi}{\psi}` | 内積（2 引数） | $\langle\phi\vert\psi\rangle$ |
| `\ketbra{\psi}{\phi}` | 外積 | $\lvert\psi\rangle\langle\phi\rvert$ |
| `\expval{\hat{A}}` | 期待値 | $\langle\hat{A}\rangle$ |
| `\Tr` | トレース（部分トレースは `\Tr_{\mathrm{E}}`） | $\mathrm{Tr}$ |
| `\abs{x}` | 絶対値 | $\lvert x\rvert$ |
| `\norm{x}` | ノルム | $\lVert x\rVert$ |
| `\vb{n}` | 太字ベクトル | $\boldsymbol{n}$ |
| `\dd` | 微分の d（立体） | $\mathrm{d}$ |
| `\Pr` | 確率（LaTeX 標準） | $\Pr$ |

- 行列要素は `\bra{\phi}\hat{A}\ket{\psi}` と書く。
- **数式中に裸の縦棒 `|` を書かない**（表の区切りと衝突し、出力間で挙動が異なるため）。ケット・ブラ・絶対値は上のマクロで、条件付き確率の縦棒は `\mid` で書く（例：`\Pr(a \mid x, \lambda)`）。
- 演算子にはハットを付ける（`\hat{A}`）。系のラベルは立体（`\mathrm{S}`）。詳細は `NOTATION.md`。
- 数式中の日本語は `\text{...}` に入れる。ただし数式中の日本語は最小限にする。

## 4. ボックス（定義・定理など）

Pandoc の fenced div を使う。開始行は `::: {.種類 #ラベル title="題"}`、終了行は `:::`。前後に空行を置く。

```markdown
::: {.definition #def:05-density title="密度演算子"}
確率 $p_k$ で状態 $\ket{\psi_k}$ が準備されるとき、
$\hat{\rho} = \sum_k p_k \ketbra{\psi_k}{\psi_k}$ を**密度演算子**という。
:::
```

| 種類（クラス） | 見出し | 番号 | 用途 |
|---|---|---|---|
| `definition` | 定義 | 章ごと | 用語・概念の正式な定義 |
| `postulate` | 要請 | 本全体で通し（`number="1"` と明示） | 量子力学の基本要請 |
| `theorem` | 定理 | 章ごと | 証明できる主張（命題・補題も含めてすべて「定理」とする） |
| `proof` | 証明 | なし | 定理の直後に置く |
| `example` | 例 | 章ごと | 具体例・計算例 |
| `question` | 素朴な疑問 | なし | ペルソナが抱く疑問とその回答。title に疑問文を書く |
| `key` | 要点 | なし | その章で最も重要な主張（1 章 1〜3 個） |
| `note` | 注意 | なし | 誤解しやすい点、補足 |
| `column` | コラム | なし | 発展的話題・歴史。読み飛ばしても本筋に影響しない内容 |
| `roadmap` | この章の位置づけ | なし | 章冒頭に必ず 1 個 |
| `summary` | この章のまとめ | なし | 章末に必ず 1 個 |

- `title` は省略可（`roadmap`, `summary`, `proof` では通常省略）。ラベルは番号つきの種類（definition, postulate, theorem, example）では必須。
- ボックスの入れ子はしない。ボックス内に図や表を置かない（数式・箇条書きは可）。
- `roadmap` の中身は、太字の小見出し 4 つ（**ここまでに学んだこと**／**浮上した問題**／**この章で行うこと**／**結論の先取り**）で書く。

## 5. 図

- 図は必ずスクリプトから生成する（`figures/src/fig_NN_slug.py`。`bookstyle.py` を import し、`bs.save(fig, "fig-NN-slug")` で svg/pdf/png の 3 形式を出力）。実行は
  `PYTHONPATH=/workspace/tools/pylib python3 figures/src/fig_NN_slug.py`。
- 生成した **png を必ず自分の目で確認する**（Read ツールで画像として開く）。文字の重なり、はみ出し、日本語の文字化け、意図した内容になっているかを確かめ、問題があれば直す。
- 本文への挿入は、独立した段落として次のように書く。パスは `../figures/…svg`。幅は `width=NN%`。

  ```markdown
  ![シュテルン–ゲルラッハ装置の模式図。不均一磁場を通った銀原子のビームは 2 本に分かれる。](../figures/fig-02-sg.svg){#fig:02-sg width=75%}
  ```
- キャプションには「何の図か」に加えて「何を読み取るべきか」を 1〜2 文で書く。キャプション内に数式を書いてよい。
- 図中の文字は日本語でよい。記号は `NOTATION.md` に合わせる（matplotlib の mathtext では `\ket` が使えないので `$|0\rangle$` のように書く）。
- 図のスタイルは `bookstyle.py` の規約（docstring 参照）に従う：系列色は固定順、文字は墨色、線 2pt、格子は薄く、2 軸グラフは禁止、2 系列以上は凡例。
- **インタラクティブ図**：`OUTLINE.md` で指定された箇所では、静止図に `interactive="名前"` 属性を付ける。HTML 版では同じ場所に操作できる図が入り、PDF 版では静止図がそのまま使われる。静止図だけで本文の説明が完結するように書く（インタラクティブ図は理解を深める補助であり、本文の論理がそれに依存してはならない）。

  ```markdown
  ![CHSH 量 $S$ の測定角度依存性。…](../figures/fig-07-chsh-angle.svg){#fig:07-chsh-angle width=80% interactive="chsh"}
  ```

## 6. 表

Pandoc のパイプ表を使い、表の直後（空行を挟まず次の行）にキャプションを書く。

```markdown
| 抜け穴 | 内容 | 閉じ方 |
|---|---|---|
| 検出の抜け穴 | … | … |
: ベル実験の主な抜け穴。 {#tbl:07-loopholes}
```

表のセル内の数式でも裸の `|` は使わない（§3）。セル内で改行はしない。

## 7. 文献の引用

- 本文では `\cite{key}` と書く。出力は「[Bell 1964]」のような著者・年のラベルで、巻末の文献一覧へのリンクになる。複数は `\cite{bell1964,chsh1969}`。
- key は `筆頭著者の姓（小文字）＋発表年`（例：`bell1964`, `zurek2003`）。同一著者・同一年が複数あれば `a`, `b` を付ける。日本語文献はローマ字（`shimizu2004`）。
- その章で引用した文献は `book/refs/chNN.yaml` に登録する（章ごとに別ファイル。他章と重複してよい。ビルド時に統合される）。

  ```yaml
  - key: bell1964
    label: "Bell 1964"
    authors: "J. S. Bell"
    year: 1964
    title: "On the Einstein Podolsky Rosen paradox"
    venue: "Physics Physique Fizika 1, 195–200"
    url: "https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195"
    note: "局所的な隠れた変数理論が量子力学の予言を再現できないことを初めて示した論文。"
  ```
- 書誌情報は `research/` の調査ノートにある検証済みのものを使う。ノートにない文献は Web 検索で確認してから登録する。

## 8. その他

- 強調は `**太字**`（用語の定義時と、特に重要な語句のみ）。斜体は使わない（日本語では読みにくい）。
- 脚注（`[^1]`）は使ってよいが最小限に。本筋に必要なことは本文に書く。
- 箇条書きは、並列する項目の整理に限って使う。論理の流れは文章で書く。
- 生の HTML タグ、生の LaTeX 環境（`\begin{figure}` など）、`\newcommand` は書かない。
- 全角・半角：数字と欧文は半角。括弧は和文中では全角（）。数式の前後に空白は不要。
- 検算スクリプト（`checks/chNN_*.py`）：その章に現れる数値、恒等式、不等式の飽和例などを numpy で確認し、`assert` で検証する。実行は
  `PYTHONPATH=/workspace/tools/pylib python3 checks/chNN_xxx.py`。全 assert が通ることを確認してから原稿を完成とする。
