# 執筆報告：第4章「物理量とは何か — エルミート演算子と非可換性」（ch:04）

- 本文：`book/ch04.md`（本文の地の文 約 2.6 万字。数式・図を除き空白を除いた文字数）
- 文献：`book/refs/ch04.yaml`（16 件）
- 図：`figures/src/fig_04_{observable,uncertainty,gaussian,double_slit}.py` → `figures/fig-04-*.{svg,pdf,png}`（4 枚。すべて png を目視確認）
- 検算：`checks/ch04_observables.py`（全 assert 通過）

## 1. 各節の要旨

- `sec:04-observable` 物理量をエルミート演算子で表す：測定の指定には「基底」と「数値」が要ることを SG の例で示し、外積・射影演算子（$\hat P^2=\hat P$、完全性）・$\Pr(j)=\bra\psi\hat P_j\ket\psi$ を導入。$\hat A=\sum_ja_j\hat P_j$ にまとめ、固有値・固有ベクトルから基底と数値を復元できることを示す。エルミート共役の基底によらない特徴づけ（`eq:04-dagger`）、エルミート演算子、スペクトル分解の定理（2 次元は証明、一般は付録 A）、例（固有値 4 と 1 の $2\times2$ 行列）。物理量の定義（`def:04-observable`）。「可観測量」「オブザーバブル」を別名として一度だけ紹介。$\hat\sigma_x$ が第3章の鏡の行列 $\hat X$ と同じであることに注意。古典と量子の物理量の対比図。
- `sec:04-general-postulates` 要請2・3 の一般形：縮退と固有空間への射影、要請2・3 の一般形（`post:2-general`, `post:3-general`、リューダースの規則）、縮退があると測定後の状態が元の状態に依存する 3 次元の例。期待値 $\bra\psi\hat A\ket\psi$ と分散の公式の導出、数値例。
- `sec:04-pauli` パウリ行列：$\hat\sigma_{x,y,z}$ を第3章の固有ベクトルから組み立て、積・2 乗の性質、$2\times2$ エルミート行列の一般形 $a_0\hat I+\vb a\cdot\hat{\vb\sigma}$。$\hat{\vb\sigma}\cdot\vb n$ の固有ベクトルが $\ket{\uparrow_{\vb n}}$ であることを加法定理で確認。$(\expval{\hat\sigma_x},\expval{\hat\sigma_y},\expval{\hat\sigma_z})=\vb n$、$\expval{\hat{\vb\sigma}\cdot\vb m}=\cos\Theta$。期待値は古典の矢印と同じだが個々の測定値は $\pm1$。
- `sec:04-commutator` 非可換性：交換子、$[\hat\sigma_x,\hat\sigma_y]=2i\hat\sigma_z$ など。定理：可換 ⇔ 同時固有基底（非縮退の場合を証明）。両立する／両立しない物理量の定義（同時測定と順序によらない同時分布）。例：$\ket0$ に $z$→$x$ と $x$→$z$ で同時分布が異なる。定理：$\hat\sigma_z$ と $\hat\sigma_x$ の両方が確率 1 で結果を出す状態はない。古典との対比、C1 との関係（隠れた値の否定ではないことを明記）。
- `sec:04-uncertainty` 不確定性関係：コーシー–シュワルツの不等式（証明）、ロバートソンの不等式（3 ステップで省略なし）。歴史（Heisenberg 1927, Kennard 1927, Robertson 1929）と「不確定性原理」の名称。スピンの例：$\ket0$ で等号、$\ket+$ で下限 0。図（ブロッホ球上での積と下限）。**note：準備の不確定性であり測定の擾乱についての主張ではない。誤差–擾乱関係は第11章のコラム**（論争ありと明記）。
- `sec:04-values`（核心）物理量は測定前に値を持つか：定理（確率 1 ⇔ 固有状態 ⇔ 分散 0）を証明。固有値・固有状態リンクを紹介し、形式ではなく解釈上の主張（地位 (d)）であることを二つの理由（要請は測定前の値について沈黙、ボーム力学の存在）で説明。$\hat\sigma_x+\hat\sigma_z$ の固有値 $\pm\sqrt2$ が値の和 $\{-2,0,2\}$ にならない例。期待値は加法的（$\ket0$ で 0.854/0.146、平均 1）。ただし $\hat\sigma_x+\hat\sigma_z=\sqrt2\,\hat{\vb\sigma}\cdot\vb n_{45}$ の測定は 45° の SG 装置で測って $\sqrt2$ 倍することであり、$x$ と $z$ を測って足すことではないので、隠れた値は否定されない（否定されたのは非可換な物理量についての加法性）。von Neumann 1932 と Bell 1966 は第8章へ。`key` ボックスと素朴な疑問（3 つの立場を (d) として並記）。
- `sec:04-position-momentum` 位置と運動量：離散化からの類推で波動関数 $\psi(x)=\braket{x}{\psi}$、確率密度、積分の内積、$\hat x$。ド・ブロイの関係から $\hat p=-i\hbar\partial_x$ を決め、部分積分でエルミート性を確認。運動量の波動関数 $\tilde\psi(p)$（記号 $\tilde\psi$ は本章で導入）。例：C$_{60}$ の波長（約 2.5 pm）、50 eV 電子（0.17 nm）、野球ボール。$[\hat x,\hat p]=i\hbar$、$\Delta x\Delta p\ge\hbar/2$。ポアソン括弧との対応（Dirac 1925）と期待値の時間発展 $\dd\expval{\hat A}/\dd t=\expval{[\hat A,\hat H]}/(i\hbar)$。グレーネヴォルトの定理の note。ガウス波束の計算（等号）と三角形の波束（$\sqrt{3/10}\,\hbar$）。1 粒子のシュレーディンガー方程式、二重スリットの縞の式 $\Delta y=\lambda L/d$ と図。エーレンフェストの定理と、それが古典的世界の説明にならないこと（第13章）。
- `sec:04-summary`：古典と量子の物理量の対比表、C1・C2 の現状、summary（到達目標 5 への現時点の答え）、次章への接続（第5章の混合状態）。
- `sec:04-reading`：文献案内。

## 2. 定義した用語・記号（定義した節）

| 用語・記号 | 節 |
|---|---|
| 外積 $\ketbra{a}{b}$、射影演算子 $\hat P$、完全性 $\sum_j\ketbra{e_j}{e_j}=\hat I$ | `sec:04-observable` |
| 行列要素 $\bra{v}\hat A\ket{u}$、エルミート演算子／エルミート行列、スペクトル分解、物理量（定義）、測定値＝固有値 | `sec:04-observable` |
| 縮退、固有空間、固有空間への射影 $\hat P_j$、要請2・3 の一般形、リューダースの規則、期待値 $\expval{\hat A}$, $\expval{\hat A}_\psi$、標準偏差 $\Delta A$ | `sec:04-general-postulates` |
| パウリ行列 $\hat\sigma_{x,y,z}$、$\hat{\vb\sigma}\cdot\vb n$ | `sec:04-pauli` |
| 交換子 $[\hat A,\hat B]$、可換／非可換、同時固有基底、両立する／両立しない物理量 | `sec:04-commutator` |
| コーシー–シュワルツの不等式、ロバートソンの不等式、不確定性関係（「不確定性原理」は歴史的名称）、準備の不確定性関係 | `sec:04-uncertainty` |
| 固有値・固有状態リンク（解釈上の原則として） | `sec:04-values` |
| 波動関数 $\psi(x)$、確率密度、$\hat x$, $\hat p$、ド・ブロイ波長、運動量の波動関数 $\tilde\psi(p)$、正準交換関係、ガウス波束、エーレンフェストの定理 | `sec:04-position-momentum` |

## 3. ラベル一覧

- 節：`sec:04-observable`, `sec:04-general-postulates`, `sec:04-pauli`, `sec:04-commutator`, `sec:04-uncertainty`, `sec:04-values`, `sec:04-position-momentum`, `sec:04-summary`, `sec:04-reading`
- 要請：`post:2-general`（`number="2"`、確率の一般形）, `post:3-general`（`number="3"`、測定後の状態の一般形）
- 定義：`def:04-observable`
- 定理：`thm:04-spectral`, `thm:04-commuting`, `thm:04-no-joint-eigen`, `thm:04-cauchy-schwarz`, `thm:04-robertson`, `thm:04-eigen-certain`（確率 1 ⇔ 固有状態）
- 例：`ex:04-spectral`, `ex:04-expval`, `ex:04-order`（測定順序で同時分布が変わる）, `ex:04-sum`（$\hat\sigma_x+\hat\sigma_z$）, `ex:04-de-broglie`
- 図：`fig:04-observable`, `fig:04-uncertainty`, `fig:04-gaussian`, `fig:04-double-slit`
- 表：`tbl:04-classical-quantum`
- 式（主なもの）：`eq:04-spectral`, `eq:04-dagger`, `eq:04-born`, `eq:04-projection`, `eq:04-expval`, `eq:04-variance`, `eq:04-pauli`, `eq:04-sigma-n`, `eq:04-bloch-expval`, `eq:04-pauli-comm`, `eq:04-robertson`, `eq:04-robertson-spin`, `eq:04-de-broglie`, `eq:04-p-op`, `eq:04-momentum-wf`, `eq:04-xp`, `eq:04-kennard`, `eq:04-dirac`, `eq:04-heisenberg-eq`, `eq:04-gaussian`, `eq:04-schrodinger-x`, `eq:04-double-slit`

## 4. NOTATION への追加提案・OUTLINE からの変更

- 追加記号：$\tilde\psi(p)$（運動量表示の波動関数）、$\vb n_{45}$（本節限りの記号）、$\ket{e_j}$（一般の基底）、$\ket{a_j^{(k)}}$（縮退した固有空間の基底）、$\mathrm{Re}, \mathrm{Im}$、$\delta_{jk}$（第3章で導入）。
- NOTATION §2.1 では $\ketbra{\psi}{\phi}$ の定義章が 4 なので本章で定義した。$\hat A^\dagger$ は第3章で定義済み（定義章 3）。
- 「エルミート」は第3章 `sec:03-unitary` で $\hat H^\dagger=\hat H$ という条件として名前だけ先に出し、本章で正式に扱った。
- OUTLINE からの変更：
  - `sec:04-reading` を追加。
  - 「両立する」の定義に「順序によらない同時分布」を含め、例 `ex:04-order` を追加した。
  - $\hat\sigma_x+\hat\sigma_z$ の例に「45° の SG 装置で測って $\sqrt2$ 倍する」という操作的な読みを加え、隠れた値が否定されない理由を具体化した。
  - 期待値の時間発展の式 `eq:04-heisenberg-eq` を加え、$\dd A/\dd t=\{A,H\}$（第1章）との対応を示した（OUTLINE にない）。
  - 等号が成り立たない例として三角形の波束を加えた。

## 5. 確認できなかった事実・他章への注意

- **C$_{60}$ の速さ**：Arndt et al. 1999 の原文は取得できなかった（Nature は有料、抄録も取得不可）。本文では「典型的な速さは毎秒 200 m 程度」「$v=220$ m/s として λ≈2.5 pm」と書いた。2.5 pm は英語版 Wikipedia「Matter wave」の記述（Arndt らが最確速度での波長を 2.5 pm と計算した）と一致し、$h/(mv)$ の計算とも合う。原典での速度の値（最確速度 約 220 m/s と記憶）は未照合。査読時に確認されたい。
- 「分子の大きさ約 1 nm」は概数（C$_{60}$ の外径の目安）であり、出典は付けていない。
- 固有値・固有状態リンク：SEP「Quantum Mechanics」（Ismael, 2025 年 1 月改訂）が原則 (4.2) として "A system has a value for observable A if, and only if, the vector representing its state is an eigenstate of the A-operator" と述べ、解釈上の前提として扱っていることを WebFetch で確認した。SEP「Philosophical Issues in Quantum Theory」（Myrvold, 2022 年 3 月改訂）4.1 節がこのリンクを指針に適用すると確定した結果が出ないことを述べていることも確認した。Gilton 2016 は書誌のみ Crossref で照合（内容は読んでいない。「歴史研究がある」とだけ書いた）。名称の考案者（Fine 1973 とされることがある）は確認できなかったので書いていない。
- リューダースの論文：Crossref の発行年は 1950、通常の引用は 1951（Ann. Phys. 8）。ノート C に合わせ key は `luders1951` とし、yaml の venue に注記した。
- 第8章への注意：`sec:04-values` で von Neumann 1932 の証明と Bell 1966 の批判を予告し、「証明は前提が強すぎた」（単純な誤りとは書いていない。ノート A §5.1 の注意に従った）とした。また「3 次元以上で値の割り当てに困難が生じ、値が文脈に依存しなければならない」と結論の先取りをした。
- 第11章への注意：`sec:04-uncertainty` の note で「誤差と擾乱の関係は第11章のコラム、定義によって結論が変わり論争がある」と予告した（ノート C §2.4 の整理に依拠）。
- 第13章への注意：エーレンフェストの定理が古典的世界の出現を説明しないことを予告した。
- 第15章への注意：ボーム力学について「粒子は常に確定した位置を持つ」「他の物理量の測定結果は装置の配置にも依存する」と書いた。
- 第5章への注意：第5章は `sec:04-observable` の完全性 $\sum_j\ketbra{e_j}{e_j}=\hat I$、外積のエルミート共役、スペクトル分解 $\hat V D\hat V^\dagger$、`sec:04-general-postulates` の要請2 の一般形 $\Pr(a_j)=\bra\psi\hat P_j\ket\psi$ を参照している。すべて本章にある。

## 6. ペルソナ通読で見つけた問題と対応

（下に記載）
