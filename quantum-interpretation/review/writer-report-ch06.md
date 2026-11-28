# 執筆報告：第6章「複合系とエンタングルメント」（`book/ch06.md`、ラベル `ch:06`）

## 0. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/ch06.md`（全体 約 61,000 字、数式・図・参照を除いた地の文 約 23,800 字。目安の 20,000 字を超えたが、依頼の 3 点を省略せずに書いたため） |
| 文献 | `book/refs/ch06.yaml`（15 件） |
| 図 | `figures/fig-06-tensor`、`fig-06-correlations`、`fig-06-singlet-corr`、`fig-06-reduced`、`fig-06-nosignaling`（各 svg/pdf/png。スクリプトは `figures/src/fig_06_*.py`） |
| 検算 | `checks/ch06_entanglement.py`（全 assert 通過） |

`build/build.py html` で ch06 に関する警告は 0 件。

## 1. 第7章で使う式（ラベル名）

| 内容 | ラベル |
|---|---|
| 一重項状態の回転不変性 $\ket{\Psi^-}\simeq(\ket{\uparrow_{\vb n}\downarrow_{\vb n}}-\ket{\downarrow_{\vb n}\uparrow_{\vb n}})/\sqrt2$ | `eq:06-singlet-rot` |
| 4 通りの同時確率 $\Pr(\pm1,\pm1)=\tfrac12\sin^2(\Theta/2)$、$\Pr(\pm1,\mp1)=\tfrac12\cos^2(\Theta/2)$ | `eq:06-singlet-joint` |
| **同じ結果の確率 $\Pr(\text{同じ結果})=\sin^2(\Theta/2)$** | **`eq:06-singlet-same`** |
| **相関 $E(\vb a,\vb b)=-\cos\Theta=-\vb a\cdot\vb b$** | **`eq:06-singlet-corr`** |
| 相関の定義 $E=\Pr(\text{同じ})-\Pr(\text{異なる})$（$ab$ の期待値） | `eq:06-corr-def` |
| 同時確率 $\Pr(a_j,b_k)=\bra\Psi\hat P_j\otimes\hat Q_k\ket\Psi$ | `eq:06-joint` |
| 信号不可能性（周辺確率の形）$\sum_j\Pr(a_j,b_k)$ がアリスの選択によらない | `eq:06-nosignal-prob` |
| 信号不可能性の定理 | `thm:06-no-signaling`（式 `eq:06-no-signaling`） |
| 角度ごとの値の表（0°, 45°, 60°, 90°, 120°, 180°） | `tbl:06-singlet` |
| 図 $E=-\cos\Theta$ と $\sin^2(\Theta/2)$ | `fig:06-singlet-corr` |

導出は 2 通り（回転不変性と $\cos^2(\Theta/2)$ の公式による方法、$\bra{\Psi^-}\hat\sigma_j\otimes\hat\sigma_k\ket{\Psi^-}=-\delta_{jk}$ による方法）を本文に書いた。

## 2. 設計メモ（節ごと）

| 節 | ミナトが知っていること | 新たに定義するもの | 例・図・式 | 想定した素朴な疑問 |
|---|---|---|---|---|
| tensor | 状態ベクトル、内積、演算子の行列、第1章の複合系（直積） | 複合系／部分系、テンソル積、$\ket{jk}$、要請5、演算子のテンソル積、クロネッカー積 | 数値例 $\vb a\otimes\vb b$、$\hat\sigma_z\otimes\hat I$ など 4 つの $4\times4$ 行列、表 dimension、図 tensor | 「なぜ状態の組ではいけないのか」（本文で処理） |
| entanglement | — | 積状態、エンタングルした状態、エンタングルメント（量子もつれ）、ベル状態、一重項状態 | $\ket{\Phi^+}$ が積でない証明、判定法 $c_{00}c_{11}=c_{01}c_{10}$、$\ket{++}$ と $\ket w$、現実の実験 | — |
| local-measurement | 縮退のある射影仮説、両立する物理量、ブロッホベクトル | 相関 $E$、$\hat\rho_{\mathrm{cl}}$、分離可能な状態 | $\ket{\Phi^+}$ の $zz$, $xx$、手袋型の混合、定理 $E_{xx}+E_{zz}\le1$、一重項の回転不変性と $E=-\cos\Theta$、図 correlations, singlet-corr | 「手袋に性質を二つ持たせればよいのでは」（本文で正面から扱い、第7章へ） |
| reduced | 密度演算子、トレース | 部分トレース、縮約密度演算子、シュミット分解／係数、最大にエンタングルした状態、純粋化、ステアリング | $4\times4$ のブロック規則、$\ket{\Phi^+}$・$\ket w$・$\cos\alpha\ket{00}+\sin\alpha\ket{11}$、純粋化 $\tfrac{\sqrt3}{2}\ket{00}+\tfrac12\ket{11}$ とボブの $z$/$x$ 測定で第5章の 2 つの分解が現れること、図 reduced | 「ステアリングで信号が送れるのでは」（次節へ） |
| improper | — | 真の混合／見かけの混合 | 無知として読むと $\hat\rho_{\mathrm{cl}}$ になり $E_{xx}$ と矛盾、一般化（分離可能性の定理） | 「アリスが測れば ±1 が出るのだから本当は決まっていたのでは」（question） |
| no-signaling | 選択的測定、分解の非一意性 | 条件付き状態、無条件の状態、信号不可能性 | $\ket{\Phi^+}$ でのアリスの $z$/$x$、数値例、定理と証明（補題：部分トレースの巡回性）、図 nosignaling | 「アリスの選択がボブの状態を瞬時に変えたのでは。相対論に反しないか」（question） |
| summary | — | — | 要請1〜5 の表、C1〜C5 の表、Q1・Q2、到達目標 3 | — |

## 3. 各節の要旨（後続章の執筆者向け）

- **sec:06-tensor**：「状態の組」では重ね合わせが表せないことを示し、テンソル積と要請5 を導入。ベクトル・演算子のクロネッカー積を成分で示し、$\hat X\otimes\hat I$ と $\hat I\otimes\hat Y$ の可換性を導く。次元は積。古典の確率分布も指数関数的だが、量子では純粋状態でも指数関数的、という正確な対比を表と図で示す。
- **sec:06-entanglement**：積状態とエンタングルした状態の定義、ベル状態、2 量子ビットの判定法（定理）、見かけでは判断できない例 $\ket{++}$ と $\ket w$、偏光エンタングル光子対・1.3 km・1203 km の実験例。
- **sec:06-local-measurement**：部分系の測定 $\hat P_j\otimes\hat I$、同時確率、相関 $E$。$\ket{\Phi^+}$ は $z$ でも $x$ でも完全相関、手袋型の混合 $\hat\rho_{\mathrm{cl}}$ は $x$ で無相関。分離可能な状態では $E_{xx}+E_{zz}\le1$（定理、Cauchy–Schwarz で証明）だが $\ket{\Phi^+}$ は 2（key）。ただし量子状態でない隠れた値（2 性質の手袋）なら 2 方向の相関は再現できることを正直に述べ、第7章に送る。一重項の回転不変性と $E=-\cos\Theta$、$\Pr(\text{同じ})=\sin^2(\Theta/2)$。
- **sec:06-reduced**：アリスの測定統計を再現する条件から部分トレースを導き、一意性も示す。$4\times4$ のブロック規則。$\ket{\Phi^+}$ の縮約は $\hat I/2$：全体は純粋なのに部分は完全混合（key、C4 の破れ）。$\hat\rho_A=CC^\dagger$、エンタングルメントの程度、シュミット分解（証明つき、一般次元でも同じ証明）、積状態 ⇔ 縮約が純粋、純粋化、ステアリング（第5章の分解をボブの測定の選択で実現）。
- **sec:06-improper**：真の混合と見かけの混合（デスパーニャ）。見かけの混合を「本当はどれかの純粋状態」と読むと全体が分離可能になり相関と矛盾する。第11・13章（測定装置・デコヒーレンス）での重要性を予告。
- **sec:06-no-signaling**：条件付き状態と無条件の状態。アリスの任意の射影測定・ユニタリ操作でボブの縮約状態が不変であることの定理と証明。周辺確率の形 `eq:06-nosignal-prob`。手袋の例との共通点（条件付き確率）と相違点（アリスが測定の種類を選べ、見かけの混合なので「もともと決まっていた」とは言えない）。測定の順序によらないこと。未解決の点（局所的説明の可否、収縮の地位）を第7・9章と第V部に送る（key）。
- **sec:06-summary**：要請1〜5 の表、C1〜C5 の表（C1 疑わしい／C2 形式上破れ／C3 後半破れ／C4 破れ／C5 信号は OK・それ以上は未決着）、Q1（→第III部）・Q2（→第IV部）、到達目標 3、次章への接続。**sec:06-reading**：文献案内。

## 4. この章で定義した用語・記号

| 用語・記号 | 定義箇所 |
|---|---|
| 複合系／部分系（量子） | sec:06-tensor |
| テンソル積 $\otimes$、$\ket{jk}$、成分の並べ方（00, 01, 10, 11） | sec:06-tensor、式 eq:06-kron-vec |
| 要請5（複合系） | `post:5` |
| 演算子のテンソル積、クロネッカー積 | sec:06-tensor、式 eq:06-op-tensor, eq:06-kron |
| 積状態、エンタングルした状態、エンタングルメント（量子もつれ） | 定義 def:06-entangled |
| ベル状態 $\ket{\Phi^\pm},\ket{\Psi^\pm}$、一重項状態 | sec:06-entanglement、式 eq:06-bell-states |
| 相関 $E$ | sec:06-local-measurement、式 eq:06-corr-def |
| 古典的な混合 $\hat\rho_{\mathrm{cl}}$ | 式 eq:06-rho-cl |
| 分離可能な状態（混合状態を含むエンタングルメントの定義） | sec:06-local-measurement（定理 thm:06-separable-bound の直前） |
| 部分トレース $\Tr_{\mathrm B}$、縮約密度演算子 $\hat\rho_{\mathrm A}$ | 定義 def:06-partial-trace |
| シュミット分解、シュミット係数、最大にエンタングルした状態 | 定理 thm:06-schmidt とその後 |
| 純粋化 | 定理 thm:06-purification |
| ステアリング | sec:06-reduced（最後の小節） |
| 真の混合／見かけの混合 | 定義 def:06-improper |
| 条件付き状態／無条件の状態 | sec:06-no-signaling、式 eq:06-conditional |
| 信号不可能性 | 定理 thm:06-no-signaling |
| $\simeq$（全体の位相を除いて等しい） | sec:06-local-measurement（一般の 2 方向） |

## 5. ラベル一覧

- 節：`sec:06-tensor`, `sec:06-entanglement`, `sec:06-local-measurement`, `sec:06-reduced`, `sec:06-improper`, `sec:06-no-signaling`, `sec:06-summary`, `sec:06-reading`
- 要請：`post:5`
- 定義：`def:06-entangled`, `def:06-partial-trace`, `def:06-improper`
- 定理：`thm:06-product-test`, `thm:06-separable-bound`, `thm:06-schmidt`, `thm:06-product-pure`, `thm:06-purification`, `thm:06-no-signaling`
- 式：`eq:06-kron-vec`, `eq:06-bilinear`, `eq:06-general-state`, `eq:06-inner`, `eq:06-op-tensor`, `eq:06-kron`, `eq:06-op-product`, `eq:06-bell-states`, `eq:06-product-test`, `eq:06-w`, `eq:06-local-meas`, `eq:06-joint`, `eq:06-corr-def`, `eq:06-phi-x`, `eq:06-rho-cl`, `eq:06-phi-matrix`, `eq:06-separable-bound`, `eq:06-singlet-rot`, `eq:06-singlet-joint`, `eq:06-singlet-same`, `eq:06-singlet-corr`, `eq:06-reduced-req`, `eq:06-ptrace-comp`, `eq:06-ptrace`, `eq:06-ptrace-block`, `eq:06-reduced-phi`, `eq:06-reduced-C`, `eq:06-schmidt`, `eq:06-purification-ex`, `eq:06-conditional`, `eq:06-no-signaling`, `eq:06-nosignal-prob`
- 図：`fig:06-tensor`, `fig:06-correlations`, `fig:06-singlet-corr`, `fig:06-reduced`, `fig:06-nosignaling`
- 表：`tbl:06-dimension`, `tbl:06-singlet`, `tbl:06-postulates`（要請1〜5 の完全な表）, `tbl:06-c1c5`（C1〜C5 の完全な表）

## 6. NOTATION.md への追加提案・食い違い

- **相関 $E$ を第6章で先に定義した**。NOTATION では $E(x,y)$ の定義章は第7章だが、OUTLINE が第6章で $E=-\cos\Theta$ を導くことを求めているため、第6章で「$ab$ の期待値」として定義し、方向で書くときは $E(\vb a,\vb b)$ とした（NOTATION の「方向で書くときは $E(\vb a,\vb b)$」に一致）。設定ラベル $x,y$ は使っていない（第7章で導入）。NOTATION の定義章を「6（方向）、7（設定）」とすることを提案。
- アリス・ボブの結果 $a,b\in\{\pm1\}$ も第6章で使った（NOTATION では第7章）。同じ意味なので衝突はない。
- 追加提案：**分離可能な状態**（separable state）、**シュミット分解**、**純粋化**、**ステアリング**、**最大にエンタングルした状態**、**条件付き状態／無条件の状態**、$\hat\rho_{\mathrm{cl}}$（本章内のみ）、$\simeq$（全体の位相を除いて等しい）。
- 研究ノート D（`research/D-japanese-sources-terminology.md` §3）は proper/improper mixture に「本来の混合／見かけの混合」、no-signaling に「無信号条件」、entanglement に「量子もつれ（エンタングルメント）」を推奨しているが、本章は `meta/NOTATION.md`（真の混合／見かけの混合、信号不可能性、「無信号条件とは書かない」、エンタングルメントが主で量子もつれは別名）に従った。編集方針として統一が必要であれば、NOTATION 側の判断を仰ぎたい。和書では partial trace を「部分対角和」と呼ぶ例（清水）があることも研究ノート D にあるが、本文では紹介していない。

## 7. OUTLINE からの変更・追加

- 追加：**定理 thm:06-separable-bound**（分離可能な状態では $E_{xx}+E_{zz}\le1$）。OUTLINE は「$z$ でも $x$ でも完全相関 → 手袋型の相関とは区別できる」としているが、「$z$ と $x$ の値を両方持つ手袋」という古典的模型なら 2 方向の完全相関は再現できてしまう。そこで、(i) 量子状態の範囲（分離可能な状態）では再現できないことを定理として示し、(ii) 量子状態でない隠れた値による説明は 2 方向だけなら可能であり、それを排除するのは第7章のベルの定理であることを明記した。第7章の執筆者はこの「2 性質の手袋」に言及すると接続がよい。
- 追加：純粋化の後に「ボブの $z$/$x$ 測定で、第5章の $\vb r=(0,0,1/2)$ の 2 つの分解がちょうど現れる」例を置き、信号不可能性の節への橋渡しにした（検算済み）。
- 純粋状態について「分離可能 ⇔ 積状態」の短い証明を入れた。
- 信号不可能性の定理は、射影測定とユニタリ操作について証明した（一般の測定は第11章の範囲なので扱っていない）。混合状態の $\hat\rho$ でも成り立つ形で述べた。
- 第II部のまとめの表で、C1 を「疑わしい」（隠れた値は未否定）、C5 を「信号については成り立つ、それ以上は未決着」とした（OUTLINE どおり）。

## 8. 確認できなかった事実・他章への注意

- 書誌はすべて Crossref API または arXiv API で確認。Hensen 2015 の「1.3 km」、Yin 2017 の「1203 km」は arXiv の要旨で確認。Kwiat 1995 の内容（SPDC による偏光エンタングル光子対の光源）は題名と研究ノート以外の一次情報では確認していないが、記述は題名の範囲にとどめた。
- **d'Espagnat 1976（第 2 版）の書誌は未確認**。Open Library で初版（1971）の存在は確認したが、第 2 版の出版社・年は記憶による。yaml の note に明記した。proper/improper の区別の初出は d'Espagnat の 1966 年の論文とされることが多いが未確認のため書いていない。
- Schrödinger 1935 の「Verschränkung」「entanglement」の語の導入は研究ノート A §1.4 に依拠。
- Bohm 1951 の教科書（スピン版 EPR の初出）は研究ノート A で〔未確認〕のため引用せず、Bohm–Aharonov 1957 を引いた。
- **第7章の執筆者へ**：$E=-\cos\Theta$ と $\Pr(\text{同じ})=\sin^2(\Theta/2)$ のラベルは §1 の表のとおり。信号不可能性の周辺確率の形は `eq:06-nosignal-prob`。EPR 論文の内容（Einstein ら 1935）は「第7章で扱う」とだけ書いた。
- **第11〜13章の執筆者へ**：見かけの混合（`def:06-improper`）を「無知として読めない」ことの形式的な論証（分離可能性の定理経由）を sec:06-improper に置いた。デコヒーレンスの論争では Adler 2003 を一度だけ引用した。
- **第9章の執筆者へ**：「状態の収縮は物理的な過程か知識の更新か」を第9章と第V部に送った。
- **第10章の執筆者へ**：エンタングルメントの尺度（縮約状態の混合の程度）を第10章で扱うと予告した。
- 第3章 `eq:03-bloch-state`, `eq:03-bloch-down`, `eq:03-cos2`、第4章 `eq:04-cs` を参照している。

## 9. ペルソナ（ミナト）による通読で見つけた問題と対応

| # | 箇所 | ミナトの反応 | 対応 |
|---|---|---|---|
| 1 | tensor：組の記述が駄目な理由 | 「$(\ket0+\ket1,\ket0+\ket1)$ が $\ket+\ket+$ を表すなら、それが重ね合わせでいいのでは」 | 「両方 0」と「両方 1」の重ね合わせなら $z$ の結果は必ず一致するはずだが、$\ket{++}$ では確率 1/2 で食い違う、という具体的な理由を追加 |
| 2 | local-measurement：相関の定義 | $a$, $b$ が未定義 | アリスの結果 $a$、ボブの結果 $b$ を定義してから $E$ を導入 |
| 3 | 分離可能な状態の定義 | 「純粋状態では分離可能＝積状態」の根拠がない | 直交補空間を使った短い証明を追加 |
| 4 | reduced：条件\eqref{eq:06-reduced-req}を「すべての $\hat X$」に要求 | 物理量はエルミートなのに、一意性の証明で $\ketbra{j'}{j}$ を使うのはずるい | $\hat X=\hat H_1+i\hat H_2$ と分解できるので、エルミートで成り立てば全演算子で成り立つことを追加 |
| 5 | ステアリング | 「どの分解でも実現できる」は量子ビットの射影測定でも本当か | 「ボブの系の次元が十分に大きく、第11章の一般の測定も許せば」と条件を明記 |
| 6 | no-signaling の数値例 | $\bra{a_x}$, $\bra{b_z}$ という記号が未定義 | $\Pr(+1,+1)=\abs{(\bra+\otimes\bra0)\ket{\Phi^+}}^2$ を具体的に計算する形に書き直した |
| 7 | 「前節」の参照 | 可換性・$\ket w$・2 性質の手袋・ステアリングの「前節」が実際には 2 節前を指していた | 4 か所を節ラベルによる参照に修正 |
| 8 | $\Pr(+1)=\abs{1/\sqrt2}^2$ | なぜ射影したベクトルの長さの 2 乗が確率なのか | $\bra\Psi\hat\Pi\ket\Psi=\norm{\hat\Pi\ket\Psi}^2$ を一文で説明 |
| 9 | 定理 thm:06-separable-bound の証明 | 第4章のコーシー–シュワルツは複素ベクトルの形だった | 式 `eq:04-cs` を参照し、実ベクトルは特別な場合と注記 |
| 10 | key ボックスが 4 個 | STYLE は 1 章 1〜3 個 | 見かけの混合の key を note に変更（残る key：分離可能性の上限、全体純粋・部分混合、信号不可能性） |
| 11 | 次章への接続 | 「どの方向の組でも再現できるわけではない」の意味が二通りに読める | 「すべての方向の組について再現することはできない」に修正 |
| 12 | 手袋の比較全体 | 「性質を二つ持つ手袋なら $z$ と $x$ の両方で一致するのでは」 | 本文で正面から認め、量子状態の範囲での不可能性（定理）と、隠れた値一般の不可能性（第7章）を分けて書いた（執筆時に対応） |
| 13 | 信号不可能性 | 「どちらの測定が先か」は相対論では観測者によるのでは | $\hat P_j\otimes\hat I$ と $\hat I\otimes\hat Q_k$ の可換性から同時確率が順序によらないことを「広く合意されていること」に追加（執筆時に対応） |
| 14 | ボックスの書式 | FORMAT の `::: {.種類 …}` 形式に統一 | 修正済み |

日本語の点検：「することができる」「実は」等は 0 件。「それは」で始まる文 2 か所は文脈上残した。
