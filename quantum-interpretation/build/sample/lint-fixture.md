# 第1章 lint の確認用 {#ch:98}

これは `build/lint.py` の確認用のファイルで、わざと規約違反を並べてある（ビルドには含まれない）。

## 1.1 番号つきの見出し {#sec:98-numbered}
本文が見出しの直後にある。驚くべきことに、実は魔法のようだ。なんと衝撃的である。
第3章と 2.1 節、式(3.4)、図2.1、定理 7.1 を手で書いた。要請1 も手で書いた。

## ラベルのない節

#### 深すぎる見出し

*斜体*を使い、ＡＢＣと全角で書き、(半角括弧)を使った。<span>HTML</span> と <!-- コメント --> もある。

\begin{equation}
E = mc^2
\end{equation}

\newcommand{\foo}{bar}

\textbf{太字}を LaTeX で書いた。\autoref{sec:98-numbered} と [@bell1964] も使った。

文中数式 $|\psi\rangle$ に裸の縦棒、$状態$ に日本語、$a = b \label{eq:98-inline}$ にラベルがある。
$$
\begin{align}
a &= b \tag{1} \label{eq:98-A} \\
c &= d \label{eq:98-two}
\end{align}

$$
次の式は 1 行に書いた： $$ x = 1 $$

\ref{eq:98-A} と \eqref{sec:98-numbered} は命令が逆。\ref{ch:01} は「第」「章」がない。
\eqref{eq:98-nothing} は未定義。\cite{nobody1900} は未登録。\cite{Bad_Key} は形式違反。

::: {.lemma #thm:98-lemma}
規約にない種類。
:::

::: {.definition title="ラベルなし"}
番号つきなのにラベルがない。
:::

::: {.theorem #def:98-wrong-prefix}
接頭辞が違う。

![ボックス内の図](../figures/fig-99-sample.svg){#fig:98-inbox width=50%}
:::

::: {.postulate #post:9}
number がない。
:::

::: {.proof}
定理の直後にない証明。
:::

::: {.note}
::: {.note}
入れ子。
:::
:::

::: question {title="混在した書き方"}
回答。
:::

![](figures/nothing.png){#figure-no-prefix interactive="Bad Name"} 同じ行の文。

![ファイルがない図。](../figures/fig-98-nothing.svg){#fig:98-nothing width=75%}

| a | b |
|---|---|
| 1 | $|x|$ |
| 1 | 2 | 3 |

キャプションのない表の後の文。

| a | b |
|---|---|
| 1 | 2 |
: ラベルのないキャプション。

脚注[^a]と、定義のない脚注[^b]。

[^a]: 定義。

[^c]: 参照されない脚注。

## 重複ラベル {#sec:98-numbered}

::: {.summary}
まとめ。
:::

::: {.key}
まとめの後のボックス。$閉じていない

::: {.roadmap}
**ここまでに学んだこと** だけ。
