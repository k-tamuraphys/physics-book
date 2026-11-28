# インタラクティブ図の書き方

原稿で `interactive="名前"` を付けた図（`meta/FORMAT.md` §5）は、HTML 版で操作できる図に置き換わる。
このディレクトリに `名前.js` を置くと、ビルドがそれを HTML 版に組み込む。
PDF 版と、モジュールがまだない図は、静止図のまま出力される（ビルドは止まらない）。

```markdown
![CHSH 量 $S$ の測定角度依存性。…](../figures/fig-07-chsh-angle.svg){#fig:07-chsh-angle width=80% interactive="chsh"}
```

→ `interactive/chsh.js`（必要なら `interactive/chsh.css`）

## モジュールの約束

`名前.js` は ES モジュールとして書き、`mount` を export する。

```js
// interactive/chsh.js
import "./chsh.css";                       // 任意。同名の .css を置くだけでも読み込まれる

export function mount(container, ctx) {
  ctx.staticImg.hidden = true;             // 静止図を隠す（消さない）
  const root = document.createElement("div");
  root.className = "qi-chsh";
  container.appendChild(root);
  // … root の中に SVG や <input type="range"> などを作る …
}
```

| 引数 | 内容 |
|---|---|
| `container` | 図の本体（`<div class="figure-body">`）。最初は静止図の `<img>` だけが入っている。ここに要素を追加する |
| `ctx.staticImg` | 静止図の `<img>`。**削除せず** `hidden = true` で隠す。下敷きとして使い続けてもよい |
| `ctx.name` | `interactive="…"` の名前 |
| `ctx.figure` | 図全体（`<figure>`）。キャプションは `figure.querySelector("figcaption")` |
| `ctx.theme` | 現在の配色。`"light"` または `"dark"` |
| `ctx.onThemeChange(fn)` | 配色が切り替わったときに `fn("light" | "dark")` が呼ばれる |

- `mount` は、図が画面に近づいたときに 1 回だけ呼ばれる（同じモジュールを複数の図で使えば、図ごとに 1 回）。
- `mount` は Promise を返してもよい。
- `mount` が例外を投げた（または Promise が失敗した）ときは、ビルド側のスクリプトが `container` を元に戻し、静止図を表示する。したがって、読者に見えるのは「操作できる図」か「静止図」のどちらかで、壊れた図が残ることはない。
- 成功すると `<figure>` に `is-mounted` クラスが付き、キャプションに「操作できる図」と表示される。

## 守ること

1. **オフラインで動くこと。** CDN やリモートの URL から読み込まない。使うライブラリは `import` で取り込み、ビルド時に 1 つのスクリプトにまとめる（esbuild が行う）。`file://` で開いた HTML で動く必要があるので、実行時の `fetch`・動的 `import()`・Web Worker は使わない。データはモジュールに埋め込む。
2. **静止図だけで本文が読めること**（FORMAT §5）。インタラクティブ図は補助であり、本文の論理が依存してはならない。初期状態は静止図と同じ内容にしておくとよい。
3. **配色は CSS 変数で書く**（明るい配色・暗い配色の両方に追従する）。`build/assets/book.css` の先頭で定義している。

   | 変数 | 用途 |
   |---|---|
   | `--text`, `--text-2`, `--muted` | 文字（濃→淡） |
   | `--bg`, `--surface`, `--figure-bg` | 背景 |
   | `--border`, `--border-strong` | 罫線 |
   | `--accent`, `--link` | 強調色 |

   系列の色は `figures/src/bookstyle.py` と同じ順（青 `#2a78d6`、橙 `#eb6834`、…）を使い、静止図と見た目を揃える。
4. **CSS のクラス名には `qi-名前-` を前置する**（本文のスタイルと衝突させない）。
5. **キーボードとタッチで操作できること。** スライダーは `<input type="range">`、ボタンは `<button>` を使い、`<label>` を付ける。
6. 幅は `container` に合わせる（`width: 100%` と SVG の `viewBox`）。スマートフォン（幅 360px 程度）でも崩れないこと。
7. 名前は英数字とハイフン（`chsh`, `mermin-square`）。`interactive/名前.js` というファイル名にそのまま対応する。
8. 記号と用語は `meta/NOTATION.md` に合わせる。数式を表示したいときは、KaTeX を import せず、Unicode の文字（`θ`, `⟨A⟩`, `|0⟩`）か SVG の `<text>` で書く（KaTeX のフォントとスタイルは読み込み済みなので、単純な添字は `<sub>` でよい）。

## ビルドでの扱い

- `build/build.sh html`（または `single`, `all`）が、原稿で使われている名前ごとに `interactive/名前.js` を esbuild で 1 ファイルにまとめる（`import` した `.js`・`.css`・`.svg`・`.png` を含む）。出力は `dist/html/interactive/名前.js`（と `.css`）で、その図がある章のページからだけ読み込まれる。単一ファイル版（`dist/book.html`）には埋め込まれる。
- `interactive/名前.js` がなければ、ビルドの最後に「インタラクティブ図（未実装のため静止図で出力）: 名前, …」と表示される。
- 変換に失敗した（文法の誤りなど）ときは警告を出し、その図は静止図になる。

## 動作確認

```sh
build/build.sh html
# dist/html/chNN.html をブラウザで開く（file:// でよい）
```

そのまま動く最小の例が `build/sample/interactive/sample-slider.js`（と `.css`）にある。
`build/build.sh sample` でビルドすると `dist/sample/html/ch02.html` の図 2.2 で確かめられる。

## 名前の一覧

`meta/OUTLINE.md` §5 で指定されている名前（内容の詳細は OUTLINE を参照）。

| 名前 | 章 | 内容 |
|---|---|---|
| `sg-sequence` | 2（3 でも参照可） | シュテルン–ゲルラッハ装置の逐次測定 |
| `mz-interferometer` | 2 | マッハ–ツェンダー干渉計 |
| `double-slit` | 2 | 二重スリット（電子が 1 個ずつ蓄積する） |
| `bloch-sphere` | 3（5 でも参照可） | ブロッホ球 |
| `chsh` | 7 | CHSH 量の測定角度依存性 |
| `mermin-square` | 8 | マーミンの魔方陣 |
| `measurement-chain` | 11（14 でも参照可） | 測定の連鎖とハイゼンベルク切断 |
| `decoherence` | 13 | デコヒーレンス |
| `interpretation-table` | 17 | 解釈の比較表 |
