# physics-book

物理の教科書の原稿を置くリポジトリ。

## 量子力学の解釈問題（`quantum-interpretation/`）

古典力学と解析力学を学んだ学部生に向けて、観測問題、物理量、測定、コペンハーゲン解釈とハイゼンベルク切断、主要な解釈を、量子ビットを題材にして説明する教科書。5 部 18 章（序章と第1〜17章）と付録 A〜C からなる。

### 読む

| 形式 | 場所 | 備考 |
|---|---|---|
| PDF 版 | [`quantum-interpretation/dist/book.pdf`](quantum-interpretation/dist/book.pdf) | B5 判 |
| HTML 版 | `quantum-interpretation/dist/html/index.html` | 手元に取得して、ブラウザで開く。操作できる図がある。ネットワークは不要 |

### ディレクトリ

| 場所 | 内容 |
|---|---|
| `quantum-interpretation/book/` | 原稿（Pandoc Markdown と TeX の数式）。`chNN.md` が章、`appA〜C.md` が付録、`refs/` が文献 |
| `quantum-interpretation/checks/` | 付属の検算スクリプト。本文の数値と恒等式を確かめる（`python3 checks/ch07_bell.py` など。Python 3、numpy、scipy が必要） |
| `quantum-interpretation/figures/` | 図と、図の生成スクリプト（`figures/src/`） |
| `quantum-interpretation/interactive/` | HTML 版の操作できる図 |
| `quantum-interpretation/build/` | ビルドシステム。使い方は [`build/README.md`](quantum-interpretation/build/README.md) |
| `quantum-interpretation/meta/` | 構成（`OUTLINE.md`）、記号と用語の約束（`NOTATION.md`）、原稿の書式（`FORMAT.md`） |
| `quantum-interpretation/research/` | 執筆のための文献調査 |
| `quantum-interpretation/review/` | 通読と改稿の記録 |
| `quantum-interpretation/dist/` | ビルドの出力 |

### ビルド

```sh
cd quantum-interpretation
build/build.sh all    # HTML 版、単一ファイルの HTML 版、PDF 版
```

pandoc、LuaLaTeX、Node.js などが必要である。ツールの置き場所は `QI_TOOLS` で指定する（`build/README.md` を参照）。単一ファイルの HTML 版（`dist/book.html`）は大きいのでリポジトリには含めていない。上のコマンドで作られる。
