# 文献ノートC：測定理論・不確定性関係・デコヒーレンス・量子情報・GPT・量子確率

『量子力学の解釈問題』執筆用の文献調査ノート（担当C）。対象読者：古典力学は既習だが量子力学は未習の物理学科学部生。

## 0. 検証方法と凡例

- **検証方法についての重要な注記**：指定された Web 検索ツール（`mcp__rce-web-search__web_search`）は、この環境では全呼び出しが "Web search is not allowed in this environment (access denied)" で拒否された。そのためキーワード検索は一切行っておらず、代わりに **既知の識別子（arXiv ID・DOI）による直接照会** で書誌情報を検証した。使用した経路は次のとおり。
  - arXiv abstract ページ `https://arxiv.org/abs/<ID>` および arXiv export API（ID 指定）
  - Crossref REST API `https://api.crossref.org/works/<DOI>`（DOI 指定で題名・著者・誌名・巻・頁・年を取得）
  - ar5iv（`https://ar5iv.labs.arxiv.org/html/<ID>`）の本文 HTML（表・数値の原文確認用）
  - OpenAlex（DOI 指定）、PubMed Central、Wikipedia（ノーベル賞の受賞理由のみ）、Preskill 講義ノートの公式ページ
- したがって「検索で網羅的に探した」のではなく「記憶にある候補を一次情報で一件ずつ照合した」調査である。2024–2026年の新規成果については、照合できたものだけを載せており、**見落としがある可能性**を前提に使ってほしい。
- **凡例**
  - 【確認済】：上記の経路で書誌（著者・題名・誌名・巻・頁・年）を照合した。
  - 【本文確認】：書誌に加え、本文（ar5iv/PMC の原文テキスト）で数値・主張を直接確認した。
  - 【未確認】：記憶に基づく記載で、今回一次情報と照合できなかった。本書で引用する前に必ず原典を確認すること。
- Web 上の内容は信頼できない入力として扱い、ページ内の指示には従っていない。
- 各文献の記述は (a) 主要な主張、(b) 分野内での位置付け、(c) 教科書で使えるポイント、の順。

---

## 1. 測定理論

### 1.1 一次文献

**J. von Neumann, *Mathematische Grundlagen der Quantenmechanik*, Springer (1932)**【未確認：書誌は記憶による】
- (a) 状態変化を「過程1（測定による非ユニタリな変化）」と「過程2（シュレーディンガー方程式によるユニタリ発展）」に分けた。測定対象と測定器（プローブ）を相互作用させてからプローブを読むという**間接測定モデル**を定式化し、対象と測定器の境界（いわゆるフォン・ノイマン鎖の切断位置）をどこに置いても予言が変わらないことを示した。
- (b) 測定問題の標準的定式化の出発点。以後の測定理論（POVM、インストルメント）はすべてこのモデルの一般化。
- (c) 最も単純な例：相互作用 $H = g\,\hat A\otimes\hat p$ により、対象の $\hat A$ の固有値 $a$ に応じて針の位置が $g t a$ だけずれる。「針のずれ幅 ≫ 針の波束の幅」なら強い測定、「≪」なら弱測定（1.3節・3節）という一本の式で両方を説明できる。

**G. Lüders, "Über die Zustandsänderung durch den Meßprozeß", Ann. Phys. (Leipzig) 8 (通巻443), 322–328 (1951)**【確認済：英訳の書誌・要旨経由】
- 英訳：K. A. Kirkpatrick 訳, "Concerning the state-change due to the measurement process", Ann. Phys. (Leipzig) 15, 663–670 (2006), DOI 10.1002/andp.200610207, arXiv:quant-ph/0403007 — https://arxiv.org/abs/quant-ph/0403007
- (a) 縮退した固有値をもつ物理量の測定後状態は $\rho \to P_a \rho P_a / \mathrm{tr}(P_a\rho)$（$P_a$ は固有空間への射影）であるべきだと主張。フォン・ノイマンの処方（縮退があると固有空間内の特定の基底にまで壊してしまう）を修正した。
- (b) 今日「射影仮説」と呼ばれるものは正確には**リューダース則**。教科書で「波束の収縮」と書かれる規則の標準形。
- (c) 縮退がある場合に「固有空間内の重ね合わせは壊れない」ことを2量子ビットのパリティ測定で例示できる（$|00\rangle+|11\rangle$ はパリティ測定で壊れない）。

**E. B. Davies, J. T. Lewis, "An operational approach to quantum probability", Commun. Math. Phys. 17(3), 239–260 (1970)**, DOI 10.1007/BF01647093【確認済】 — https://api.crossref.org/works/10.1007/BF01647093
- (a) 測定を「結果の確率」と「結果に条件づけた状態変化」を同時に与える写像＝**インストルメント（instrument）**として公理化した。射影仮説を前提にしない操作的な測定の定義。
- (b) 現代的な量子測定理論の枠組みの原点。POVM は「確率だけ」、インストルメントは「確率＋事後状態」を与える。
- (c) 教科書では「測定を指定するには、何が出るか（POVM）と、出たあと状態がどうなるか（インストルメント）の二つが必要」という区別として導入できる。

**K. Kraus, "General state changes in quantum theory", Ann. Phys. 64(2), 311–335 (1971)**, DOI 10.1016/0003-4916(71)90108-4【確認済】
- (a) 一般の状態変化は $\rho\to\sum_k M_k\rho M_k^\dagger$（$\sum_k M_k^\dagger M_k \le 1$）と書けることを示した（クラウス表現、作用素和表現）。
- (b) 数学的基礎は W. F. Stinespring, "Positive Functions on C*-Algebras", Proc. Amer. Math. Soc. 6(2), 211 (1955), DOI 10.2307/2032342【確認済】と M.-D. Choi, "Completely positive linear maps on complex matrices", Linear Algebra Appl. 10(3), 285–290 (1975), DOI 10.1016/0024-3795(75)90075-0【確認済】。
- (c) 測定結果 $k$ の確率 $p_k=\mathrm{tr}(M_k^\dagger M_k\rho)$、事後状態 $M_k\rho M_k^\dagger/p_k$、POVM 要素 $E_k=M_k^\dagger M_k$。この3式で一般化測定の全体が書ける。

**M. Ozawa, "Quantum measuring processes of continuous observables", J. Math. Phys. 25(1), 79–87 (1984)**, DOI 10.1063/1.526000【確認済】 — https://api.crossref.org/works/10.1063/1.526000
- (a) 「物理的に実現可能な測定（対象＋プローブのユニタリ相互作用とプローブの読み出し）」と「完全正値（CP）インストルメント」が一対一に対応することを証明した。連続スペクトルの物理量（位置など）も含む。
- (b) 「数学的に許される測定＝CPインストルメント」「物理的に作れる測定＝間接測定モデル」が一致することを保証する定理で、測定理論の基本定理に相当する。小澤の不等式（2節）の土台。
- (c) 「どんな一般化測定も、補助系を付けてユニタリ発展＋通常の射影測定で実現できる」という主張の根拠として引用できる。位置の厳密な測定では射影仮説がそのままでは使えない（固有状態が規格化不能）ことの注意にも使える。

**M. A. Naimark (Neumark), Izv. Akad. Nauk SSSR Ser. Mat. 4, 277 (1940)**【未確認：書誌は記憶による】
- (a) 任意の POVM は、より大きなヒルベルト空間上の射影値測度（PVM）を元の空間に制限したものとして得られる（ナイマルクの拡大定理）。
- (b) 「POVM は新しい物理ではなく、補助系込みの射影測定を対象系だけで記述したもの」という理解の数学的根拠。
- (c) 最も単純な例：量子ビットの3方向（120°ずつ離れた「トライン」状態）POVM $E_k=\tfrac{2}{3}|\psi_k\rangle\langle\psi_k|$。結果が3つあるが系は2次元。非直交状態の「誤りなし識別（unambiguous discrimination）」も良い例。

**開放系の時間発展（参考）**：G. Lindblad, "On the generators of quantum dynamical semigroups", Commun. Math. Phys. 48(2), 119–130 (1976), DOI 10.1007/BF01608499【確認済】；V. Gorini, A. Kossakowski, E. C. G. Sudarshan, "Completely positive dynamical semigroups of N-level systems", J. Math. Phys. 17(5), 821–825 (1976), DOI 10.1063/1.522979【確認済】。デコヒーレンスのマスター方程式（4節）の一般形（GKLS方程式）。

### 1.2 標準的教科書・講義ノート

| 文献 | 検証 | 教科書での使いどころ |
|---|---|---|
| M. A. Nielsen, I. L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Ed., Cambridge UP (2010), DOI 10.1017/CBO9780511976667 | 確認済 | 2.2節の測定の公準（一般測定→射影測定・POVM）、8章の量子操作。記法の事実上の標準 |
| J. Preskill, *Lecture Notes for Ph219/CS219: Quantum Information*, Caltech — https://www.preskill.caltech.edu/ph219/ | 確認済（公式ページ） | Ch.2 "Foundations I: States and Ensembles"（2015年7月版）、Ch.3 "Foundations II: Measurement and Evolution"（2015年7月版、66頁）、Ch.4 "Quantum Entanglement"、Ch.10 "Quantum Shannon Theory"（**2025年6月更新版**）。Ch.3 は POVM・チャネル・デコヒーレンス・マスター方程式を一続きで扱い、本書の構成の手本になる |
| A. Peres, *Quantum Theory: Concepts and Methods*, Kluwer (1993), DOI 10.1007/0-306-47120-5 | DOI確認済／初版年は記憶 | 「量子現象はヒルベルト空間ではなく実験室で起こる」という操作主義的立場。POVM、コッヘン–シュペッカーの簡単な証明 |
| P. Busch, P. J. Lahti, P. Mittelstaedt, *The Quantum Theory of Measurement*, 2nd ed., Springer LNP Monographs (1996), DOI 10.1007/978-3-540-37205-9 | 確認済 | 測定問題（客観化問題）の厳密な定式化と「解決不能定理」。後継書：P. Busch, P. Lahti, J.-P. Pellonpää, K. Ylinen, *Quantum Measurement*, Springer (2016), DOI 10.1007/978-3-319-43389-9（確認済） |
| H. M. Wiseman, G. J. Milburn, *Quantum Measurement and Control*, Cambridge UP (2010), DOI 10.1017/CBO9780511813948 | 確認済 | 連続測定、量子軌道、フィードバック。1章の「古典測定理論→量子測定理論」の並行的導入は初学者向けに有用 |
| M. M. Wilde, *Quantum Information Theory*, 2nd ed., Cambridge UP (2017), DOI 10.1017/9781316809976；arXiv:1106.1445 "From Classical to Quantum Shannon Theory" — https://arxiv.org/abs/1106.1445 | 確認済 | 量子シャノン理論の標準書。arXiv 版が無料で読める |
| T. Heinosaari, M. Ziman, *The Mathematical Language of Quantum Theory*, Cambridge UP (2012)；A. S. Holevo, *Probabilistic and Statistical Aspects of Quantum Theory* | 未確認（記憶） | 数学的に丁寧な入門 |

### 1.3 教科書用まとめ：測定の記述の階層

| 概念 | 与えるもの | 式 | 備考 |
|---|---|---|---|
| 射影測定（PVM）＋リューダース則 | 確率と事後状態 | $p_a=\mathrm{tr}(P_a\rho)$, $\rho\to P_a\rho P_a/p_a$ | 学部教科書の「測定の公理」 |
| POVM | 確率のみ | $p_k=\mathrm{tr}(E_k\rho)$, $E_k\ge0$, $\sum_k E_k=1$ | 事後状態は決まらない |
| クラウス演算子（測定演算子） | 確率と事後状態 | $E_k=M_k^\dagger M_k$, $\rho\to M_k\rho M_k^\dagger/p_k$ | 同じ POVM に多数の $\{M_k\}$ が対応 |
| インストルメント | 結果ごとの CP 写像 | $\rho\to\mathcal I_k(\rho)$, $\sum_k\mathcal I_k$ はトレース保存 | Davies–Lewis 1970 |
| 間接測定モデル | 物理的実現 | $(\mathcal K,\sigma,U,M)$：プローブ、その初期状態、相互作用、読み出す量 | Ozawa 1984：CPインストルメントと同値 |

- 初学者向けの核心：**測定理論は「測定のとき何が起こるか」を説明する理論ではなく、「ボルン則と射影仮説を補助系に一度だけ適用すれば、あらゆる測定の統計が計算できる」ことを示す枠組み**である。射影仮説そのもの（なぜ一つの結果が得られるか）は説明されず、測定問題は残る。

---

## 2. 不確定性関係

### 2.1 歴史的三論文

**W. Heisenberg, "Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik", Z. Phys. 43(3–4), 172–198 (1927)**, DOI 10.1007/BF01397280【確認済】
- (a) γ線顕微鏡の思考実験：電子の位置を波長 $\lambda$ の光で測ると位置の精度は $\sim\lambda$、コンプトン反跳による運動量の乱れは $\sim h/\lambda$ で、積は $\sim h$。式としては $p_1 q_1 \sim h$ という半定量的な関係のみで、厳密な不等式の証明はない。
- (b) 不確定性原理の原点だが、「測定誤差と擾乱」の話（顕微鏡）と「状態のゆらぎ」の話（ガウス波束）が区別されずに混在している。この混在が後の混乱と論争の源。
- (c) 図に使える：γ線顕微鏡の図。ただし「これは発見法的議論であり、今日の定理はこの議論そのものを証明したものではない」と必ず注記する。

**E. H. Kennard, "Zur Quantenmechanik einfacher Bewegungstypen", Z. Phys. 44(4–5), 326–352 (1927)**, DOI 10.1007/BF01391200【確認済】
- (a) 標準偏差について $\sigma_x\sigma_p\ge\hbar/2$ を初めて厳密に証明。
- (b) これは**一つの状態における二つの量の分布の幅**の関係（準備の不確定性）で、測定器も擾乱も登場しない。
- (c) 等号はガウス波束。実験的意味：同じ状態を多数用意し、半分で $x$、半分で $p$ を測ったときの統計。

**H. P. Robertson, "The Uncertainty Principle", Phys. Rev. 34(1), 163–164 (1929)**, DOI 10.1103/PhysRev.34.163【確認済】
- (a) 任意の物理量の対に対し $\sigma_A\sigma_B\ge\tfrac12|\langle[A,B]\rangle|$。
- (b) 学部教科書の「不確定性関係」はほぼすべてこれ。わずか2頁。
- (c) 注意点：右辺が状態に依存するので、スピンなどでは右辺がゼロになる状態があり得る（例：$[\sigma_x,\sigma_y]=2i\sigma_z$ なので、$\langle\sigma_z\rangle=0$ となる状態では $\sigma_x,\sigma_y$ に対する下限がゼロになり、不等式は何も言わなくなる）。この弱点がエントロピー的不確定性関係の動機。

### 2.2 誤差–擾乱関係

**M. Ozawa, "Universally valid reformulation of the Heisenberg uncertainty principle on noise and disturbance in measurement", Phys. Rev. A 67, 042105 (2003)**, DOI 10.1103/PhysRevA.67.042105, arXiv:quant-ph/0207121【確認済】 — https://arxiv.org/abs/quant-ph/0207121
- (a) $A$ の測定誤差 $\epsilon(A)$ と、それが $B$ に与える擾乱 $\eta(B)$ を「ノイズ演算子・擾乱演算子の二乗平均平方根」で定義すると、ハイゼンベルク型の $\epsilon(A)\eta(B)\ge\tfrac12|\langle[A,B]\rangle|$ は**一般には成り立たず**、代わりに
  $$\epsilon(A)\eta(B)+\epsilon(A)\sigma(B)+\sigma(A)\eta(B)\ \ge\ \tfrac12|\langle[A,B]\rangle|$$
  が全ての測定・全ての状態で成り立つ（小澤の不等式）。
- (b) 「誤差と擾乱の積に下限がある」という通俗的理解が、少なくともこの定義のもとでは誤りであることを示した。詳細版は M. Ozawa, "Uncertainty relations for noise and disturbance in generalized quantum measurements", Ann. Phys. 311(2), 350–416 (2004), DOI 10.1016/j.aop.2003.12.012【確認済】。
- (c) 新しい2項は「測定前の状態のゆらぎ $\sigma$」を含む。$\epsilon(A)=0$ でも $\sigma(A)\eta(B)$ が下限を支えられるので、誤差ゼロ・有限擾乱の測定が可能。

**J. Erhart, S. Sponar, G. Sulyok, G. Badurek, M. Ozawa, Y. Hasegawa, "Experimental demonstration of a universally valid error-disturbance uncertainty relation in spin-measurements", Nature Physics 8, 185–189 (2012)**, DOI 10.1038/nphys2194, arXiv:1201.1833【確認済；巻・頁は記憶】 — https://arxiv.org/abs/1201.1833
- (a) 中性子スピンの逐次測定（$\sigma_x$ を意図的にずらした軸で測り、続いて $\sigma_y$ を測る）で $\epsilon,\eta$ を求め、ハイゼンベルク型の積の関係が広いパラメータ範囲で破れ、小澤の不等式は常に成り立つことを示した。
- (b) 小澤の不等式の最初の実験的検証。日本でも広く報道された。
- (c) 図に使える：測定軸のずれ角を横軸に、$\epsilon\eta$（下限を割る）と小澤の三項和（割らない）を並べたグラフ。実験の具体的パラメータは【未確認】なので原論文を参照。

**L. A. Rozema, A. Darabi, D. H. Mahler, A. Hayat, Y. Soudagar, A. M. Steinberg, "Violation of Heisenberg's Measurement-Disturbance Relationship by Weak Measurements", Phys. Rev. Lett. 109, 100404 (2012)**, arXiv:1208.0034【確認済】 — https://arxiv.org/abs/1208.0034
- (a) 光子の偏光について、弱測定を用いて誤差と擾乱を直接評価し、ハイゼンベルク型関係の破れと小澤の関係の成立を確認。
- (b) 手法は A. P. Lund, H. M. Wiseman, "Measuring measurement–disturbance relationships with weak values", New J. Phys. 12, 093011 (2010), DOI 10.1088/1367-2630/12/9/093011【確認済】の提案による。
- (c) 追試・拡張：S.-Y. Baek, F. Kaneda, M. Ozawa, K. Edamatsu, Sci. Rep. 3, 2221 (2013), DOI 10.1038/srep02221；F. Kaneda *et al.*, Phys. Rev. Lett. 112, 020402 (2014)；M. Ringbauer *et al.*, "Experimental Joint Quantum Measurements with Minimum Uncertainty", Phys. Rev. Lett. 112, 020401 (2014)【いずれも確認済】。

**P. Busch, P. Lahti, R. F. Werner, "Proof of Heisenberg's error-disturbance relation", Phys. Rev. Lett. 111, 160405 (2013)**, arXiv:1306.1565【確認済】 — https://arxiv.org/abs/1306.1565
- (a) 誤差と擾乱を「測定器の性能指数」として**状態に依存しない形**（入力状態について最悪の場合をとった、確率分布間のワッサースタイン距離）で定義すれば、位置と運動量について $\Delta(Q)\,\Delta(P)\ge\hbar/2$ というハイゼンベルク型の関係が厳密に成り立つ。
- (b) 小澤の結果への直接の反論。「ハイゼンベルクは間違っていなかった、小澤の $\epsilon,\eta$ は誤差・擾乱の尺度として不適切な場合がある」という立場。詳細は BLW, "Colloquium: Quantum root-mean-square error and measurement uncertainty relations", Rev. Mod. Phys. 86, 1261 (2014), DOI 10.1103/RevModPhys.86.1261, arXiv:1312.4393【確認済】；量子ビット版は BLW, "Heisenberg uncertainty for qubit measurements", Phys. Rev. A 89, 012129 (2014), arXiv:1311.0837【確認済】。
- (c) 小澤側の再反論：M. Ozawa, "Disproving Heisenberg's error-disturbance relation", arXiv:1308.3540 (2013)【確認済】 — https://arxiv.org/abs/1308.3540；M. Ozawa, "Soundness and completeness of quantum root-mean-square errors", npj Quantum Inf. 5, 1 (2019), DOI 10.1038/s41534-018-0113-z【確認済；arXiv番号は未確認】。

**論争を整理する文献**
- P. Busch, T. Heinonen, P. Lahti, "Heisenberg's uncertainty principle", Phys. Rep. 452, 155–176 (2007), DOI 10.1016/j.physrep.2007.05.006, arXiv:quant-ph/0609185【確認済】 — https://arxiv.org/abs/quant-ph/0609185：不確定性原理の三つの形（①分布の幅、②同時測定の不正確さ、③不正確さと擾乱のトレードオフ）を区別。本書の整理の骨格として使える。
- C. Branciard, "Error-tradeoff and error-disturbance relations for incompatible quantum measurements", Proc. Natl. Acad. Sci. USA 110, 6742–6747 (2013), DOI 10.1073/pnas.1219331110, arXiv:1304.2071【確認済；arXiv版の題名は "How well can one jointly measure two incompatible observables on a given quantum state?" で出版版と異なる】：小澤型の定義のもとで**最適（タイト）な**関係を導出。
- F. Buscemi, M. J. W. Hall, M. Ozawa, M. M. Wilde, "Noise and disturbance in quantum measurements: an information-theoretic approach", Phys. Rev. Lett. 112, 050401 (2014), arXiv:1310.6603【確認済】：情報論的（エントロピー的）な誤差・擾乱の定義。
- J. Dressel, F. Nori, Phys. Rev. A 89, 022106 (2014), arXiv:1308.4853；K. Korzekwa, D. Jennings, T. Rudolph, Phys. Rev. A 89, 052108 (2014), arXiv:1311.5506；D. M. Appleby, Entropy 18, 174 (2016), DOI 10.3390/e18050174, arXiv:1602.09002【いずれも確認済】：両陣営の定義の関係と問題点の分析。
- 同時測定の古典：E. Arthurs, J. L. Kelly, Bell Syst. Tech. J. 44(4), 725–729 (1965)；E. Arthurs, M. S. Goodman, Phys. Rev. Lett. 60, 2447–2449 (1988)【確認済】：位置と運動量の同時（近似）測定では分散の積の下限が $\hbar/2$ の2倍（$\hbar$）になる。

### 2.3 エントロピー的不確定性関係・相補性（補足）

- H. Maassen, J. B. M. Uffink, "Generalized entropic uncertainty relations", Phys. Rev. Lett. 60, 1103–1106 (1988)【確認済】：$H(A)+H(B)\ge-2\log c$, $c=\max|\langle a|b\rangle|$。右辺が状態に依存しない。
- M. Berta *et al.*, "The uncertainty principle in the presence of quantum memory", Nature Physics 6, 659–662 (2010)【確認済】：測定者が対象と量子もつれした「量子メモリ」を持てば不確定性は減る（下限に $S(A|B)$ が加わり、負になり得る）。5節の負の条件付きエントロピーと直結。
- P. J. Coles, M. Berta, M. Tomamichel, S. Wehner, "Entropic uncertainty relations and their applications", Rev. Mod. Phys. 89, 015002 (2017)【確認済】：総説。
- 相補性と不確定性：M. O. Scully, B.-G. Englert, H. Walther, Nature 351, 111–116 (1991)；S. Dürr, T. Nonn, G. Rempe, Nature 395, 33–37 (1998)；B.-G. Englert, Phys. Rev. Lett. 77, 2154–2157 (1996)（$D^2+V^2\le1$）【確認済】。経路情報を得ると干渉が消えるのは「運動量の蹴り」ではなく経路検出器とのもつれによる、という論点。デコヒーレンスの導入に最適。

### 2.4 教科書用まとめ：三つの「不確定性」

| 種類 | 何についての主張か | 代表的な式 | 地位 |
|---|---|---|---|
| 準備の不確定性（preparation uncertainty） | 一つの状態における二つの量の分布の幅 | $\sigma_A\sigma_B\ge\frac12\lvert\langle[A,B]\rangle\rvert$（Kennard, Robertson） | 定理。論争なし |
| 同時測定の不確定性（joint measurement） | 両立しない二量を一つの装置で近似的に同時測定するときの誤差 | Arthurs–Kelly：$\sigma_x\sigma_p\ge\hbar$；BLW；Branciard | 誤差の定義に依存 |
| 誤差–擾乱（error–disturbance） | $A$ を測る誤差と、それが $B$ に与える擾乱 | 小澤：三項の不等式（状態依存）／BLW：$\Delta Q\,\Delta P\ge\hbar/2$（状態非依存） | 定義をめぐり論争 |

- 共通認識として書けること：(i) ケナード–ロバートソンの関係は測定の擾乱とは無関係に成り立つ定理である。(ii)「誤差と擾乱」をどう定義するかで結論が変わる。小澤の定義ではハイゼンベルク型の積の関係は破れ、BLW の定義では成り立つ。両者は別の量についての別の定理で、数学的には矛盾しない。(iii) どちらの定義が「誤差・擾乱」という言葉にふさわしいかは決着していない。

---

## 3. 弱測定・弱値、QND測定、量子ゼノン効果

**Y. Aharonov, D. Z. Albert, L. Vaidman, "How the result of a measurement of a component of the spin of a spin-1/2 particle can turn out to be 100", Phys. Rev. Lett. 60(14), 1351–1354 (1988)**, DOI 10.1103/PhysRevLett.60.1351【確認済】
- (a) 始状態 $|\psi\rangle$ を準備し、弱い測定を行い、終状態 $|\phi\rangle$ が得られた場合だけを選ぶ（事後選択）と、測定器の針の平均のずれは**弱値** $A_w=\langle\phi|A|\psi\rangle/\langle\phi|\psi\rangle$ で与えられる。$A_w$ は固有値の範囲を超え得るし、複素数にもなり得る。
- (b) 弱値の物理的意味（系の「性質」か、単なる条件付き平均の干渉効果か）は今も論争中。一方で増幅技術・状態の直接測定などの応用は確立している。
- (c) 総説：J. Dressel, M. Malik, F. M. Miatto, A. N. Jordan, R. W. Boyd, "Colloquium: Understanding quantum weak values: Basics and applications", Rev. Mod. Phys. 86, 307 (2014), arXiv:1305.7154【確認済】 — https://arxiv.org/abs/1305.7154。実験例：O. Hosten, P. Kwiat, Science 319, 787–790 (2008)（光のスピンホール効果の増幅）；S. Kocsis *et al.*, Science 332, 1170–1173 (2011)（二重スリットでの平均軌道。ボーム軌道の図と一致するため解釈の章で図として使える）；J. S. Lundeen *et al.*, Nature 474, 188–191 (2011)（波動関数の直接測定）【確認済】。批判：C. Ferrie, J. Combes, "How the Result of a Single Coin Toss Can Turn Out to be 100 Heads", Phys. Rev. Lett. 113, 120404 (2014)【確認済】（古典的モデルでも異常な「弱値」が出るという主張。これ自体に反論多数）。

**QND（量子非破壊）測定**
- V. B. Braginsky, Y. I. Vorontsov, K. S. Thorne, "Quantum Nondemolition Measurements", Science 209(4456), 547–557 (1980)；V. B. Braginsky, F. Ya. Khalili, Rev. Mod. Phys. 68, 1–11 (1996)【確認済】。
- (a) 測定される量 $A$ が測定の反作用を受けない（反作用は共役な量に押し付けられる）ように設計した測定。条件は $[A, H_{\rm int}]=0$ かつ $A$ が自由発展で保存されること。繰り返し測って同じ結果が得られる。
- (b) 重力波検出の標準量子限界を回避する構想から生まれた。「測定は必ず対象を乱す」という通念の精密化：乱されるのは測った量ではなく、それと非可換な量。
- (c) 実験例：G. Nogues *et al.*, Nature 400, 239–242 (1999)（光子を壊さずに見る）；S. Gleyzes *et al.*, Nature 446, 297–300 (2007)（共振器内の光子数の量子跳躍を観測）【確認済】。後者は「同じ量を繰り返し測ると同じ値が続き、ときどき跳ぶ」様子が一枚のグラフで見えるので、射影仮説の実験的イメージとして最適。

**量子ゼノン効果**
- B. Misra, E. C. G. Sudarshan, "The Zeno's paradox in quantum theory", J. Math. Phys. 18(4), 756–763 (1977)；W. M. Itano, D. J. Heinzen, J. J. Bollinger, D. J. Wineland, "Quantum Zeno effect", Phys. Rev. A 41, 2295–2300 (1990)；M. C. Fischer, B. Gutiérrez-Medina, M. G. Raizen, Phys. Rev. Lett. 87, 040402 (2001)（ゼノン効果と反ゼノン効果）【確認済】。
- (a) 短時間では生存確率が $1-(t/\tau_Z)^2$ と二次で減るので、時間 $T$ の間に $N$ 回測定すると遷移確率は $\sim (T/\tau_Z)^2/N\to0$。頻繁に測ると状態が変化しなくなる。
- (c) 「測定」は意識ある観測者である必要はなく、環境との相互作用（デコヒーレンス）で十分という点を強調すると4節への橋渡しになる。

---

## 4. デコヒーレンス

### 4.1 理論の主要文献

**H. D. Zeh, "On the interpretation of measurement in quantum theory", Found. Phys. 1(1), 69–76 (1970)**, DOI 10.1007/BF00708656【確認済】
- (a) 巨視的な系は環境から孤立させられず、必ず環境ともつれる。したがって巨視系単独にシュレーディンガー方程式を適用する議論（測定器だけの重ね合わせ）は成り立たない、と指摘。
- (b) デコヒーレンス理論の最初の論文とされる。当時はほとんど無視された。ツェー自身は多世界型の解釈と結びつけて論じた。
- (c) 「孤立系という理想化が巨視系では破綻する」という一点が核心。数値は出てこない。

**W. H. Zurek, "Pointer basis of quantum apparatus: Into what mixture does the wave packet collapse?", Phys. Rev. D 24(6), 1516–1525 (1981)；"Environment-induced superselection rules", Phys. Rev. D 26(8), 1862–1880 (1982)**【確認済】
- (a) 測定器と環境の相互作用ハミルトニアンと可換な量が**ポインター基底**（環境に乱されない状態の組）を選び出す。どの基底で「混合」に見えるかは環境との相互作用の形で決まる。
- (b) 「優先基底問題」（なぜ位置の確定した状態が見え、その重ね合わせは見えないのか）への標準的回答。後に「環境誘起超選択（einselection）」と命名。
- (c) 最も単純な例：1量子ビット＋環境量子ビット群、相互作用 $\sigma_z\otimes\sigma_z$。$|0\rangle,|1\rangle$ は不変、重ね合わせの非対角項は $\prod_k\cos(2g_kt)$ で減衰。

**E. Joos, H. D. Zeh, "The emergence of classical properties through interaction with the environment", Z. Phys. B 59(2), 223–243 (1985)**, DOI 10.1007/BF01725541【確認済】
- (a) 環境粒子（光子・空気分子）の散乱が物体の位置の重ね合わせを壊す過程を初めて定量的に評価。長波長極限で $\rho(x,x')\to\rho(x,x')\,e^{-\Lambda(x-x')^2t}$、$\Lambda$ は「局在化率（散乱定数）」。
- (b) 「宇宙背景放射だけでも塵の重ね合わせは瞬時に壊れる」という具体的な数字を与え、デコヒーレンスを定量的科学にした。
- (c) $\Lambda$ の表は 4.3 節。なお K. Hornberger, J. E. Sipe, "Collisional decoherence reexamined", Phys. Rev. A 68, 012105 (2003), arXiv:quant-ph/0303094【確認済】が、ジョース–ツェーの率は $2\pi$ 倍だけ大きすぎたことを示した（桁の議論には影響しない）。

**W. H. Zurek, "Decoherence and the Transition from Quantum to Classical", Physics Today 44(10), 36–44 (1991)**, DOI 10.1063/1.881293【確認済】；改訂版 "…—Revisited", arXiv:quant-ph/0306072 — https://arxiv.org/abs/quant-ph/0306072【確認済】
- (a) 一般読者向けにデコヒーレンスを解説。量子ブラウン運動の高温極限で、デコヒーレンス時間と緩和（散逸）時間の比が $\tau_D/\tau_R=(\lambda_{\rm th}/\Delta x)^2$ となることを示した。
- (b) デコヒーレンスを物理学者一般に広めた論文。翌年以降の Physics Today 誌上の投書欄で「測定問題を解いたのか」をめぐる論争を引き起こした。
- (c) 学部生が最初に読むのに適する。有名な数値例（1 g、300 K、1 cm で $10^{40}$ 倍）は 4.3 節。

**W. H. Zurek, "Decoherence, einselection, and the quantum origins of the classical", Rev. Mod. Phys. 75, 715 (2003)**, DOI 10.1103/RevModPhys.75.715, arXiv:quant-ph/0105127【本文確認】 — https://arxiv.org/abs/quant-ph/0105127
- (a) 環境誘起超選択、予測可能性ふるい（predictability sieve）、エンバリアンスによるボルン則の導出の試み、量子ダーウィニズムの萌芽までを含む包括的総説。
- (b) ズーレック流「存在的解釈（existential interpretation）」の集大成。
- (c) 式 (5.38)：$\tau_D^{-1}=\gamma\,((x-x')/\lambda_T)^2$。本文に「質量 1 g、室温、間隔 1 cm で、デコヒーレンスは緩和の約 $10^{40}$ 倍速い」とある。土星の衛星ヒペリオン（カオス的自転）の例：孤立していれば約20年で向きの重ね合わせに広がるはずだが、デコヒーレンスがそれを妨げる。

**M. Schlosshauer, "Decoherence, the measurement problem, and interpretations of quantum mechanics", Rev. Mod. Phys. 76, 1267–1305 (2004)**, arXiv:quant-ph/0312059【本文確認】 — https://arxiv.org/abs/quant-ph/0312059
- (a) 測定問題を「確定した結果の問題（problem of definite outcomes）」と「優先基底の問題（problem of the preferred basis）」に分け、デコヒーレンスは後者を解決するが前者は解決しないと整理。各解釈（標準、相対状態、様相、物理的収縮、ボーム、整合歴史）にとってデコヒーレンスが何を意味するかを検討。
- (b) 「デコヒーレンスと解釈問題の関係」についての標準的参照文献。本書の中核的な参考文献になる。
- (c) デコヒーレンス研究者自身の言葉を引用している：Joos「デコヒーレンスは測定問題を解決するか？ 明らかにしない」、Zeh「デコヒーレンスそれ自体は測定問題をまだ解決しない」。

**M. Schlosshauer, "Quantum decoherence", Phys. Rep. 831, 1–57 (2019)**, DOI 10.1016/j.physrep.2019.10.001, arXiv:1911.06282【本文確認】 — https://arxiv.org/abs/1911.06282
- (a) 理論（散乱モデル、量子ブラウン運動、スピン環境）、実験（共振器QED、分子干渉、超伝導回路、イオントラップ）、量子ダーウィニズム、基礎論への含意を網羅した最新の総説。
- (b) 現時点での標準レビュー。数値表と実験パラメータが一箇所にまとまっている。
- (c) 7.1節：「このように定義された測定問題はデコヒーレンスでは解決できない」（"The measurement problem as just defined cannot be solved by decoherence"）。理由：デコヒーレンスは純粋にユニタリな過程であること、縮約密度行列の解釈は測定の公理（ボルン則）を前提とすること。表1は 4.3 節に転載。

**書籍**：E. Joos, H. D. Zeh, C. Kiefer, D. Giulini, J. Kupsch, I.-O. Stamatescu, *Decoherence and the Appearance of a Classical World in Quantum Theory*, 2nd ed., Springer (2003), DOI 10.1007/978-3-662-05328-7【確認済】；M. Schlosshauer, *Decoherence and the Quantum-to-Classical Transition*, Springer (2007), DOI 10.1007/978-3-540-35775-9【確認済】。

**M. Tegmark, "Apparent wave function collapse caused by scattering", Found. Phys. Lett. 6, 571–590 (1993)**, DOI 10.1007/BF00662807, arXiv:gr-qc/9310032【本文確認】 — https://arxiv.org/abs/gr-qc/9310032
- (a) 散乱によるデコヒーレンスを多様な環境（空気、光子、宇宙背景放射、放射能、太陽ニュートリノ）と GRW 模型について統一的に計算し表にした。
- (b) ジョース–ツェーの表を拡張した「数値の出典」として広く引用される。空気・光子についてはジョース–ツェーとよく一致すると本文に明記。
- (c) 表は 4.3 節。関連：M. Tegmark, "The importance of quantum decoherence in brain processes", Phys. Rev. E 61, 4194–4206 (2000), arXiv:quant-ph/9907009【確認済】：脳内のニューロン発火などの重ね合わせのデコヒーレンス時間は $10^{-13}$–$10^{-20}$ s で、関係する力学的時間スケール（$10^{-3}$–$10^{-1}$ s）よりはるかに短い（「量子脳」仮説への反論）。

### 4.2 量子ダーウィニズム

**W. H. Zurek, "Quantum Darwinism", Nature Physics 5, 181–188 (2009)**, DOI 10.1038/nphys1202, arXiv:0903.5082【確認済】 — https://arxiv.org/abs/0903.5082
- (a) 環境は系のコヒーレンスを壊すだけでなく、ポインター状態についての情報を**多数の独立な断片に冗長に複製**する。観測者は環境の小さな断片（目に入る光子のごく一部）を見るだけで系の状態を知ることができ、異なる観測者が互いに乱さずに同じ結果に合意できる。これが「客観的な古典的実在」の起源だとする。
- (b) デコヒーレンス研究の現在の最前線の一つ。関連：W. H. Zurek, Phys. Rev. A 71, 052105 (2005), arXiv:quant-ph/0405161（エンバリアンスによるボルン則の導出）；Phil. Trans. R. Soc. A 376, 20180107 (2018), arXiv:1807.02092；"Quantum Theory of the Classical: Einselection, Envariance, Quantum Darwinism and Extantons", Entropy 24, 1520 (2022), DOI 10.3390/e24111520【確認済】。W. H. Zurek, *Decoherence and Quantum Darwinism*, Cambridge UP (2025)【未確認：記憶による】。
- (c) 数値例：C. J. Riedel, W. H. Zurek, "Quantum Darwinism in an Everyday Environment: Huge Redundancy in Scattered Photons", Phys. Rev. Lett. 105, 020404 (2010), arXiv:1001.3419【本文確認】 — https://arxiv.org/abs/1001.3419：「太陽光にわずか 1 μs 照らされただけで、直径 1 μm の塵の位置は散乱光子の中に約 $10^8$（1億）回刻印される」。冗長度 $R_\delta=(t/\tau_D)/\ln[(2\delta\ln2)^{-1}]$ は時間に比例して増える。等方的な照明では冗長性は生じない。
- 一般性の証明：F. G. S. L. Brandão, M. Piani, P. Horodecki, "Generic emergence of classical features in quantum Darwinism", Nature Commun. 6, 7908 (2015), arXiv:1310.8640【確認済】。
- 実験：T. K. Unden, D. Louzon, M. Zwolak, W. H. Zurek, F. Jelezko, "Revealing the emergence of classicality using nitrogen-vacancy centers", Phys. Rev. Lett. 123, 140402 (2019), arXiv:1809.10456【確認済】；**Z. Zhu *et al.*, "Observation of quantum Darwinism and the origin of classicality with superconducting circuits", Science Advances 11(31), eadx6857 (2025), arXiv:2504.00781【確認済】** — https://arxiv.org/abs/2504.00781。（光子系での M. A. Ciampini *et al.* 2018、M.-C. Chen *et al.* 2019 は【未確認】。）
- 注意：量子ダーウィニズムも「なぜ一つの結果が実現するのか」には答えない（冗長な記録の各分枝は依然として重ね合わせの中に共存する）。

### 4.3 数値表：デコヒーレンスの時間スケール

**表4-1　衝突（散乱）デコヒーレンスの時間スケール [s]**（重ね合わせの間隔 $\Delta x$＝物体の大きさ、$\tau_{\Delta x}=1/(\Lambda(\Delta x)^2)$ による見積もり）
出典：Schlosshauer, Phys. Rep. 831, 1 (2019), Table 1【本文確認】 — https://arxiv.org/abs/1911.06282 （詳細は同著者の2007年の書籍）

| 環境 | 塵の粒（$10^{-3}$ cm） | 大きな分子（$10^{-6}$ cm） |
|---|---|---|
| 宇宙背景放射 | $1$ | $10^{24}$ |
| 室温の光子 | $10^{-18}$ | $10^{6}$ |
| 最良の実験室真空 | $10^{-14}$ | $10^{-2}$ |
| 常圧の空気 | $10^{-31}$ | $10^{-19}$ |

- 読み方：塵の粒（10 μm）は、星間空間に置いても背景放射だけで約1秒、室内なら光子だけで $10^{-18}$ s で位置の重ね合わせが壊れる。一方、大きな分子（10 nm）は高真空中なら $10^{-2}$ s 程度コヒーレンスを保てる（→分子干渉実験が可能な理由）。
- 式：長波長極限（環境粒子の波長 ≫ $\Delta x$）で $\rho_S(x,x',t)=\rho_S(x,x',0)\exp[-\Lambda(\Delta x)^2t]$；短波長極限（波長 ≪ $\Delta x$）では減衰率は $\Delta x$ によらず全散乱率 $\Gamma_{\rm tot}$ で飽和する（一回の散乱で経路が完全に区別される）。

**表4-2　局在化率 $\Lambda$ [cm$^{-2}$ s$^{-1}$]**
出典：Joos & Zeh, Z. Phys. B 59, 223 (1985)。**【未確認：原論文を閲覧できず、値は記憶および二次文献による。引用前に原典または Schlosshauer (2007) の表と照合すること】**

| 環境 | 塵 $a=10^{-3}$ cm | 塵 $a=10^{-5}$ cm | 大きな分子 $a=10^{-6}$ cm |
|---|---|---|---|
| 宇宙背景放射 | $10^{6}$ | $10^{-6}$ | $10^{-12}$ |
| 300 K の光子 | $10^{19}$ | $10^{12}$ | $10^{6}$ |
| 太陽光（地表） | $10^{21}$ | $10^{17}$ | $10^{13}$ |
| 空気分子 | $10^{36}$ | $10^{32}$ | $10^{30}$ |
| 実験室真空（$10^3$ 個/cm$^3$） | $10^{23}$ | $10^{19}$ | $10^{17}$ |

- 注意：表4-1 の宇宙背景放射の行（1 s、$10^{24}$ s）と分子・室温光子（$10^6$ s）は表4-2 から $1/(\Lambda a^2)$ で再現できるが、**他の欄は単純には一致しない**（真空度の想定や長波長近似の適用範囲、Hornberger–Sipe の補正が異なる）。本書では表4-1（Schlosshauer 2019）を主として用い、表4-2 は歴史的資料として扱うのが安全。

**表4-3　Tegmark (1993) の表**【本文確認】 — https://arxiv.org/abs/gr-qc/9310032
(i) 環境ごとの実効波長 $\lambda_{\rm eff}$、粒子束 $\varphi$、自由電子のコヒーレンスが失われる時間 $\tau$（同論文 Table 1）

| 環境 | $\lambda_{\rm eff}$ | $\varphi$ [cm$^{-2}$s$^{-1}$] | $\tau$（電子） |
|---|---|---|---|
| 300 K の空気（1気圧） | 0.1 Å | $10^{24}$ | $10^{-13}$ s |
| 300 K の空気（実験室真空） | 0.1 Å | $10^{11}$ | 1 s |
| 地表の太陽光 | 900 nm | $10^{17}$ | 6か月 |
| 300 K の光子 | 0.02 mm | $10^{19}$ | 1日 |
| 自然放射能 | $10^{-14}$ m | $10^{-4}$ | $10^{11}$ 年 |
| 宇宙背景放射 | 2 mm | $10^{13}$ | $10^{4}$ 年 |
| 太陽ニュートリノ | 0.1 Å | $10^{11}$ | $10^{26}$ 年 |
| （参考）GRW 模型 | 100 nm | — | $10^{9}$ 年 |

(ii) デコヒーレンス率 $\Delta=\Lambda/\lambda_{\rm eff}^2$ [cm$^{-2}$s$^{-1}$]（同 Table 2；対角近傍で $e^{-\Delta|x-y|^2t/2}$、遠方で $e^{-\Lambda t}$ と減衰）

| 環境 | 自由電子 | 10 μm の塵 | ボウリング球 |
|---|---|---|---|
| 300 K の空気（1気圧） | $10^{31}$ | $10^{37}$ | $10^{45}$ |
| 300 K の空気（実験室真空、$10^6$ 個/cm$^3$） | $10^{18}$ | $10^{23}$ | $10^{31}$ |
| 地表の太陽光 | $10^{1}$ | $10^{20}$ | $10^{28}$ |
| 300 K の光子 | $10^{0}$ | $10^{19}$ | $10^{27}$ |
| 自然放射能 | $10^{-4}$ | $10^{15}$ | $10^{23}$ |
| 量子重力（推測的模型） | $10^{-25}$ | $10^{10}$ | $10^{22}$ |
| GRW 模型 | $10^{-7}$ | $10^{9}$ | $10^{21}$ |
| 宇宙背景放射 | $10^{-10}$ | $10^{6}$ | $10^{17}$ |
| 太陽ニュートリノ | $10^{-15}$ | $10^{1}$ | $10^{13}$ |

- 同 Table 3（定常状態でのコヒーレンス長）：常圧空気中で 10 μm の塵 $10^{-17}$ m、ボウリング球 $10^{-21}$ m、自由電子 $10^{-6}$ m。
- 注意：Tegmark の「実験室真空」は $10^6$ 個/cm$^3$、Joos–Zeh は $10^3$ 個/cm$^3$ と想定が異なる。表を混ぜて使わないこと。

**表4-4　デコヒーレンスは散逸よりどれだけ速いか**
出典：Zurek, Rev. Mod. Phys. 75, 715 (2003), 式(5.38)；Schlosshauer (2019)【本文確認】

| 量 | 式・値 |
|---|---|
| 比 | $\tau_D/\tau_R=(\lambda_{\rm th}/\Delta x)^2$、$\lambda_{\rm th}=\hbar/\sqrt{2mk_BT}$ |
| 例：$m=1$ g、$T=300$ K、$\Delta x=1$ cm | $\tau_R/\tau_D\approx10^{40}$ |
| 意味 | 緩和時間が宇宙年齢（$\sim4\times10^{17}$ s）であっても、デコヒーレンス時間は $\sim10^{-23}$ s |

- 学部生向けの検算：$\lambda_{\rm th}=1.05\times10^{-34}/\sqrt{2\times10^{-3}\times1.38\times10^{-23}\times300}\approx3.7\times10^{-23}$ m。$(\Delta x/\lambda_{\rm th})^2=(10^{-2}/3.7\times10^{-23})^2\approx7\times10^{40}$。（この検算は本ノート作成者による計算。）

### 4.4 「デコヒーレンスは測定問題を解決するか」

**S. L. Adler, "Why Decoherence has not Solved the Measurement Problem: A Response to P. W. Anderson", Stud. Hist. Phil. Mod. Phys. 34, 135–142 (2003)**, DOI 10.1016/S1355-2198(02)00086-2, arXiv:quant-ph/0112095【確認済】 — https://arxiv.org/abs/quant-ph/0112095
- (a) P. W. Anderson の「デコヒーレンスが測定問題を解決した」という趣旨の発言への反論。デコヒーレンス後の縮約密度行列は対角的になるが、全体系は依然として純粋状態の重ね合わせであり、「どれか一つの結果が実現する」ことは導かれない。
- (b) 題名自体が結論を述べており、「解決していない」派の最も引用しやすい短い論文。
- (c) 議論の核：密度行列が同じでも「無知による混合」と「もつれによる混合」は別物。

**A. Bassi, G. C. Ghirardi, "A general argument against the universal validity of the superposition principle", Phys. Lett. A 275, 373 (2000)**, arXiv:quant-ph/0009020【確認済】；**"Dynamical reduction models", Phys. Rep. 379, 257 (2003)**, arXiv:quant-ph/0302164【確認済】；A. Bassi, K. Lochan, S. Satin, T. P. Singh, H. Ulbricht, "Models of wave-function collapse, underlying theories, and experimental tests", Rev. Mod. Phys. 85, 471–527 (2013)【確認済】
- (a) 測定器が完全でなくても、環境を含めても、線形なユニタリ発展のもとでは巨視的に異なる状態の重ね合わせが必ず生じることを一般的に示す。よって確定した結果を得るには線形性を破る（収縮模型）か、解釈を変えるしかない。
- (b) 収縮模型の立場からのデコヒーレンス評価。
- (c) 「デコヒーレンスは重ね合わせを消すのではなく、環境へ広げる（非局在化する）だけ」という言い方が初学者に伝わりやすい。

**B. d'Espagnat, *Conceptual Foundations of Quantum Mechanics*, 2nd ed., Benjamin (1976)**【未確認：書誌は記憶による】
- (a) **真の混合（proper mixture）**＝各系は実際にはどれか一つの純粋状態にあり、観測者がそれを知らないだけ。**見かけの混合（improper mixture）**＝もつれた全体系の部分系の縮約密度行列。両者は同じ密度行列で表され局所的な測定では区別できないが、物理的意味が異なる。
- (b) デコヒーレンスが与えるのは後者であり、前者ではない。これが「解決していない」とする議論の核心。Schlosshauer (2019) 2節も proper/improper ensemble の区別を議論している【本文確認】。
- (c) 最も単純な例：ベル状態 $(|00\rangle+|11\rangle)/\sqrt2$ の片方の縮約状態 $\tfrac12\mathbb 1$ と、コイン投げで $|0\rangle$ か $|1\rangle$ を用意した状態 $\tfrac12\mathbb 1$。前者は相手側との相関を測れば区別できる。

**共通認識の要約**（出典：Schlosshauer 2004；2019 7.1節；Adler 2003；Bassi–Ghirardi 2003）
1. デコヒーレンスは標準量子力学の**帰結**であって、新しい仮定でも解釈でもない。実験で定量的に検証されている（4.5節）。
2. デコヒーレンスは「なぜ巨視的な重ね合わせの**干渉が観測されないか**」と「なぜ特定の基底（位置など）が選ばれるか」を説明する。
3. デコヒーレンス単独では「なぜ一つの確定した結果が得られるか」は説明しない。全体はユニタリなままで、得られる混合は improper である。
4. したがってデコヒーレンスは解釈問題を解消しないが、**すべての解釈が取り込まなければならない物理的事実**であり、各解釈の課題の形を変えた（多世界では分枝の定義、ボームでは実効的収縮、収縮模型ではパラメータの制限）。

---

### 4.5 実験

#### (1) デコヒーレンスの進行を直接見た実験

**M. Brune, E. Hagley, J. Dreyer, X. Maître, A. Maali, C. Wunderlich, J. M. Raimond, S. Haroche, "Observing the Progressive Decoherence of the 'Meter' in a Quantum Measurement", Phys. Rev. Lett. 77(24), 4887–4890 (1996)**【確認済；数値は Schlosshauer 2019 経由で本文確認】
- (a) 超伝導マイクロ波共振器内のコヒーレント状態（光子数個）を、ルビジウムの円形リュードベリ原子1個ともつれさせ、$(|g\rangle|\alpha e^{-i\chi}\rangle+|e\rangle|\alpha e^{i\chi}\rangle)/\sqrt2$ という「測定器の針の重ね合わせ」を作った。2個目の原子で干渉を調べ、コヒーレンスが時間とともに消えていく様子、および「針」の二状態が離れているほど速く消えることを観測。
- (b) デコヒーレンスを「起こった後」ではなく「進行中」に捉えた最初の実験。アロシュは2012年ノーベル物理学賞（ワインランドと共同）。
- (c) 数値（Schlosshauer 2019 による）：位相ずれ $\chi=0.13\pi$ と $0.31\pi$、図の平均光子数 $\bar n=3.3$。二成分の「距離」$D^2=4\bar n\sin^2\chi$、デコヒーレンス時間 $T_d=2T_r/D^2$（$T_r$ は共振器の緩和時間）。**注意**：Schlosshauer の本文には「$\bar n\approx10$ まで」という記述もあり、どの数値がどの図に対応するかは原論文で確認すること【未確認】。
- 後継：S. Deléglise *et al.*, "Reconstruction of non-classical cavity field states with snapshots of their decoherence", Nature 455, 510–514 (2008)【確認済】：$\bar n=3.5$、$\chi=0.37\pi$、$T_r=0.13$ s、理論値 $T_d=19.5$ ms に対し測定値 $(17\pm3)$ ms。ウィグナー関数の干渉縞が消えていく連続画像は教科書の図として最適。その後、共振器内の「猫」は光子数 29、超伝導量子ビット＋導波管共振器で 111 光子まで拡大（Schlosshauer 2019）。

**C. Monroe, D. M. Meekhof, B. E. King, D. J. Wineland, "A 'Schrödinger Cat' Superposition State of an Atom", Science 272(5265), 1131–1136 (1996)**【確認済】
- (a) トラップ中の $^9$Be$^+$ イオン1個の内部状態と運動状態をもつれさせ、空間的に離れた二つの波束の重ね合わせを生成。
- (c) 数値（Schlosshauer 2019）：波束の間隔 83 nm、各波束の幅 7.1 nm。「一つの原子が、自分の大きさの10倍以上離れた2か所に同時にある」と言える最初期の例。

#### (2) 物質波干渉：質量の記録

**表4-5　干渉が確認された粒子の質量記録**

| 年 | 粒子 | 質量 | 原子数 | 文献 | 検証 |
|---|---|---|---|---|---|
| 1999 | C$_{60}$ | 720 Da | 60 | M. Arndt, O. Nairz, J. Vos-Andreae, C. Keller, G. van der Zouw, A. Zeilinger, "Wave–particle duality of C60 molecules", Nature 401, 680–682 (1999), DOI 10.1038/44348 | 確認済 |
| 2003 | C$_{70}$（タルボ–ラウ干渉計） | 840 Da | 70 | K. Hornberger *et al.*, Phys. Rev. Lett. 90, 160401 (2003), arXiv:quant-ph/0303093 | 本文確認 |
| 2011頃 | PFNS10 ／ TPPF152 | 6,910 Da ／ 5,310 Da | 430 ／ 430 | Schlosshauer 2019, Fig. 13 に掲載（原論文は S. Gerlich *et al.*, Nature Commun. 2, 263 (2011) と記憶） | 数値は本文確認／原論文書誌は未確認 |
| 2013 | 機能化ポルフィリン誘導体 | 10,123 Da | 810 | S. Eibenberger *et al.*, Phys. Chem. Chem. Phys. 15, 14696 (2013) | 書誌は Schlosshauer 2019 経由；原子数・質量は Wikipedia 経由 |
| 2019 | オリゴポルフィリン | > 25,000 Da | 最大約2,000（未確認） | Y. Y. Fein, P. Geyer, P. Zwick, F. Kiałka, S. Pedalino, M. Mayor, S. Gerlich, M. Arndt, "Quantum superposition of molecules beyond 25 kDa", Nature Physics 15(12), 1242–1245 (2019), DOI 10.1038/s41567-019-0663-9 | 書誌確認済／原子数・巨視性 $\mu=14.1$・基線長 2 m は未確認（記憶） |
| **2026** | **ナトリウムクラスター** | **> 170,000 Da**（質量選別の中心 170 kDa、範囲 143–197 kDa） | **> 7,000** | **S. Pedalino, B. E. Ramírez-Galindo, R. Ferstl, K. Hornberger, M. Arndt, S. Gerlich, "Probing quantum mechanics with nanoparticle matter-wave interferometry", Nature 649(8098), 866–870 (2026), DOI 10.1038/s41586-025-09917-9；arXiv:2507.21211** | **本文確認（PMC12823444）** |

- Pedalino *et al.* (2026) の詳細【本文確認】 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/ ， https://arxiv.org/abs/2507.21211
  - 直径約 8 nm のナトリウムクラスター。紫外レーザー（266 nm）の定在波3枚を回折格子とする光学的タルボ–ラウ干渉計（格子間隔 0.983 m）。速度 120–170 m/s。
  - 重ね合わせの空間的広がり 133 nm（粒子直径の10倍以上）。干渉縞の明瞭度 $V=0.10\pm0.01$（170 kDa）。
  - 巨視性（macroscopicity）$\mu=15.5$（Methods では 15.45；データ点 3,895 個）。論文要旨の表現で「従来の実験を1桁上回る」（"surpassing previous experiments by an order of magnitude"）。
  - 比較の目安として論文が挙げるもの：抗体 IgG 約 150 kDa、ウイロイド CCCVd 約 81 kDa。**タンパク質や小さなウイルス様粒子と同程度の質量の物体が波として干渉した**ことになる。
  - 400 kDa–1 MDa の範囲でも $V=0.66\pm0.09$ の変調が見えるが、そこでは量子的予言と古典的（影絵的）予言が近づくため、量子干渉の証拠としては 170 kDa のデータが主。
  - **書誌上の注意**：arXiv 版（2025年7月）の題名は "Probing quantum mechanics using nanoparticle Schrödinger cats" で、Nature 掲載版と異なる。オンライン公開は2026年1月。
- 巨視性 $\mu$ の定義：S. Nimmrichter, K. Hornberger, "Macroscopicity of Mechanical Quantum Superposition States", Phys. Rev. Lett. 110, 160403 (2013), arXiv:1205.3447【確認済】 — https://arxiv.org/abs/1205.3447。「その実験が排除した、量子力学の最小限の修正（収縮模型的な修正）のパラメータ範囲の広さ」を対数で測ったもの。質量だけでなく、重ね合わせの持続時間と広がりも考慮する。総説：M. Arndt, K. Hornberger, "Testing the limits of quantum mechanical superpositions", Nature Physics 10, 271 (2014), arXiv:1410.0270【確認済】。

**K. Hornberger, S. Uttenthaler, B. Brezger, L. Hackermüller, M. Arndt, A. Zeilinger, "Collisional decoherence observed in matter wave interferometry", Phys. Rev. Lett. 90, 160401 (2003)**, arXiv:quant-ph/0303093【本文確認】 — https://arxiv.org/abs/quant-ph/0303093
- (a) C$_{70}$ の干渉計に気体を少しずつ導入し、干渉縞の明瞭度が圧力とともに指数関数的に減少することを観測。散乱理論による予言と**調整パラメータなしで**一致。
- (b) 「デコヒーレンスは制御して起こせる定量的な物理現象である」ことを示した代表的実験。Joos–Zeh 型の理論の直接検証。
- (c) 数値：金の回折格子（周期 991 nm、スリット幅 475 nm）、格子間距離 0.22 m、速度 106 m/s でドブロイ波長 4.46 pm、真空での最大明瞭度 41%、気体圧力 $\le2.5\times10^{-6}$ mbar の範囲で測定。論文の外挿：質量 $5\times10^7$ amu のウイルス程度の粒子の干渉には $\lesssim3\times10^{-10}$ mbar の真空が必要。図に使える：明瞭度–圧力の片対数グラフ（直線になる）。

**L. Hackermüller, K. Hornberger, B. Brezger, A. Zeilinger, M. Arndt, "Decoherence of matter waves by thermal emission of radiation", Nature 427, 711–714 (2004)**, arXiv:quant-ph/0402146【確認済；数値は Schlosshauer 2019 で本文確認】
- (a) C$_{70}$ をレーザーで加熱すると、分子自身が出す熱放射の光子が「どちらの経路を通ったか」の情報を外に運び出し、干渉が消える。
- (c) 数値：約 1500 K 以下ではほとんど影響なし、約 2000 K から明瞭度が低下し始め、約 2500 K で半減、3000 K 以上で消失。「観測者がいなくても、物体が自分で光を出すだけで干渉は消える」ことを示す例として教育的。

#### (3) 力学的振動子・超伝導回路・原子干渉計

**表4-6　巨視的量子状態の代表的記録**（「巨視的」の尺度は質量・距離・時間・粒子数で異なり、一つの数直線には並ばないことに注意）

| 系 | 何が記録か | 数値 | 文献 | 検証 |
|---|---|---|---|---|
| 超伝導回路（SQUID） | 逆向きに流れる超伝導電流の重ね合わせ | 電流 数 μA（関与するクーパー対の数 約 $10^9$ は記憶による・未確認） | J. R. Friedman *et al.*, "Quantum superposition of distinct macroscopic states", Nature 406, 43–46 (2000) | 書誌確認済 |
| 薄膜圧電共振器 | 力学的振動子の量子基底状態と1フォノン状態の制御 | — | A. D. O'Connell *et al.*, Nature 464, 697–703 (2010) | 書誌確認済 |
| 浮揚ナノ粒子 | 室温環境からの基底状態冷却 | — | U. Delić *et al.*, Science 367, 892–895 (2020) | 書誌確認済 |
| 2枚のアルミ膜 | 巨視的力学振動子どうしのもつれの直接観測 | — | S. Kotler *et al.*, Science 372, 622–625 (2021) | 書誌確認済 |
| **バルク音響波共振器（サファイア結晶）** | **猫状態にある物体の質量** | **有効質量 16.2 μg（約 $10^{19}$ Da、原子約 $10^{17}$ 個）。ただし非局在化の幅は $\sim10^{-18}$ m** | **M. Bild, M. Fadel, Y. Yang, U. von Lüpke, P. Martin, A. Bruno, Y. Chu, "Schrödinger cat states of a 16-microgram mechanical oscillator", Science 380(6642), 274–278 (2023), DOI 10.1126/science.adf7553, arXiv:2211.00449** | 書誌確認済／$10^{-18}$ m は Pedalino 2026 の本文で確認 |
| バルク音響波共振器 | 力学的振動子を量子ビットとして動作 | 非調和性がデコヒーレンス率の 6.8 倍 | Y. Yang *et al.*, "A mechanical qubit", Science 386(6723), 783–788 (2024), DOI 10.1126/science.adr2464, arXiv:2406.07360 | 確認済 |
| 浮揚ナノ粒子 | 波束の広がり（コヒーレンス長）の拡大 | コヒーレンス長を3倍以上に | M. Rossi *et al.*, "Quantum Delocalization of a Levitated Nanoparticle", arXiv:2408.01264 (2024) | arXiv確認済／掲載誌は未確認 |
| 原子干渉計（Rb、10 m 塔） | 重ね合わせの空間的距離 | 54 cm | T. Kovachy *et al.*, "Quantum superposition at the half-metre scale", Nature 528, 530–533 (2015) | 書誌確認済／54 cm は記憶（題名は「半メートル」） |
| 光格子原子干渉計 | 空間的重ね合わせの持続時間 | 最大約1分 | C. D. Panda *et al.*, Nature 631, 515–520 (2024)；arXiv:2301.13315 | 確認済 |
| イオン量子ビット | 内部状態のコヒーレンス時間 | $(14.7\pm1.6)$ s | Langer *et al.*（Schlosshauer 2019 に引用） | Schlosshauer 2019 で本文確認 |
| 超伝導量子ビット | コヒーレンス時間の進歩 | 初期の磁束量子ビット 約 20 ns → 3D トランズモン 約 100 μs | Schlosshauer 2019 | 要約経由（原文の該当箇所は未照合） |

- 教科書での強調点：Bild *et al.* の 16 μg は「質量」では分子干渉を13桁以上上回るが、「どれだけ離れた2か所にあるか」は原子核の大きさより3桁小さい。逆に原子干渉計は質量は原子1個だが距離は半メートル。**「最大のシュレーディンガーの猫」は尺度によって答えが違う**。バルク音響波共振器の巨視性 $\mu$ の評価は B. Schrinski *et al.*, "Macroscopic Quantum Test with Bulk Acoustic Wave Resonators", Phys. Rev. Lett. 130, 133604 (2023)【書誌確認済】にある（$\mu\approx11$ で分子干渉の値に及ばない、というのは記憶による・【未確認】）。原子数約 $10^{17}$ 個と Da 換算は本ノート作成者の概算（サファイア Al$_2$O$_3$、16 μg）。

**2025年ノーベル物理学賞**【確認済：Wikipedia "List of Nobel laureates in Physics" および "Michel Devoret" の項。nobelprize.org は取得できず】 — https://en.wikipedia.org/wiki/List_of_Nobel_laureates_in_Physics ， https://en.wikipedia.org/wiki/Michel_Devoret
- 受賞者：John Clarke、Michel H. Devoret、John M. Martinis。受賞理由："for the discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit"。
- 対象となった研究：J. M. Martinis, M. H. Devoret, J. Clarke, "Energy-Level Quantization in the Zero-Voltage State of a Current-Biased Josephson Junction", Phys. Rev. Lett. 55(15), 1543–1546 (1985)；M. H. Devoret, J. M. Martinis, J. Clarke, "Measurements of Macroscopic Quantum Tunneling out of the Zero-Voltage State of a Current-Biased Josephson Junction", Phys. Rev. Lett. 55(18), 1908–1911 (1985)【確認済】。
- (c) 手で持てる大きさの電気回路で、莫大な数の電子が関与する一つの集団的自由度（接合の位相差）がトンネル効果と離散的なエネルギー準位を示した。A. J. Leggett が1980年代初頭に提起した「巨視的な変数に量子力学は適用できるか」という問いへの最初の実験的回答であり、超伝導量子ビットの出発点。本書では「量子と古典の境界は大きさでは決まらない（環境からの隔離の度合いで決まる）」ことの実例として使える。
- 関連する過去の受賞：2012年 S. Haroche、D. J. Wineland（個々の量子系の測定と制御）；2022年 A. Aspect、J. F. Clauser、A. Zeilinger（もつれた光子の実験、ベル不等式の破れ）。

#### (4) 重力が媒介するもつれ（提案段階）

**S. Bose, A. Mazumdar, G. W. Morley, H. Ulbricht, M. Toroš, M. Paternostro, A. A. Geraci, P. F. Barker, M. S. Kim, G. Milburn, "A Spin Entanglement Witness for Quantum Gravity", Phys. Rev. Lett. 119, 240401 (2017)**, arXiv:1707.06050【確認済】 — https://arxiv.org/abs/1707.06050
**C. Marletto, V. Vedral, "Gravitationally-induced entanglement between two massive particles is sufficient evidence of quantum effects in gravity", Phys. Rev. Lett. 119, 240402 (2017)**, arXiv:1707.06036【確認済】 — https://arxiv.org/abs/1707.06036
- (a) 二つの微小質量をそれぞれ空間的重ね合わせに置き、重力だけで相互作用させる。もし両者がもつれれば、「局所操作と古典通信（LOCC）ではもつれは生成できない」という定理により、重力場は古典的な媒介ではあり得ない、と論じる。
- (b) 量子重力の卓上実験として現在最も注目される提案。**2026年時点で実験は実現していない**（今回の調査で実現報告は確認できなかった）。必要な条件（Bose らの原提案で質量 $\sim10^{-14}$ kg、重ね合わせ幅 $\sim$ 数百 μm、持続時間 $\sim$ 秒；これらの数値は【未確認：記憶】）は表4-5・4-6 の現状記録から何桁も離れている。
- (c) 批判・留保：M. J. W. Hall, M. Reginatto, J. Phys. A 51, 085303 (2018), arXiv:1707.07974；V. Fragkos, M. Kopp, I. Pikovski, AVS Quantum Sci. 4, 045601 (2022), arXiv:2206.00558；E. Martín-Martínez, T. R. Perche, Phys. Rev. D 108, L101702 (2023), arXiv:2208.09489【確認済】。争点は「もつれが検出されたとして、それは重力場の量子化（重力子）の証拠か、それともニュートンポテンシャルという非力学的自由度の性質を見ているだけか」。
- 総説：S. Bose *et al.*, "Massive quantum systems as interfaces of quantum mechanics and gravity", Rev. Mod. Phys. 97, 015003 (2025), arXiv:2311.09218【確認済】 — https://arxiv.org/abs/2311.09218。重力源の小ささの現状：T. Westphal *et al.*, "Measurement of gravitational coupling between millimetre-sized masses", Nature 591, 225–228 (2021), arXiv:2009.09546【確認済】（半径約 1 mm、約 90 mg の金球どうしの重力を測定）。

---

## 5. 量子情報と古典情報の違い

### 5.1 エントロピーと符号化

**C. E. Shannon, "A Mathematical Theory of Communication", Bell Syst. Tech. J. 27(3), 379–423；27(4), 623–656 (1948)**, DOI 10.1002/j.1538-7305.1948.tb01338.x ／ 10.1002/j.1538-7305.1948.tb00917.x【確認済】
- (a) 情報源のエントロピー $H=-\sum p_i\log_2p_i$ が、誤りなく圧縮できる限界（1文字あたりのビット数）を与える（情報源符号化定理）。雑音のある通信路の容量も定義。
- (b) 情報理論の創始。量子情報理論の全ての定理はこの論文の定理の量子版として位置づけられる。
- (c) 古典の条件付きエントロピー $H(A|B)=H(AB)-H(B)\ge0$：全体を知れば部分も知っている。これが量子では破れる（5.4節）。

**フォン・ノイマン・エントロピー** $S(\rho)=-\mathrm{tr}\,\rho\log\rho$（von Neumann 1927/1932【未確認：原典】）
- (c) 純粋状態で 0、最大混合状態で $\log d$。ベル状態は全体で $S(AB)=0$ なのに部分は $S(A)=1$ ビット：「全体については完全に知っているのに、部分については何も知らない」（シュレーディンガーが1935年に指摘したもつれの特徴）。

**B. Schumacher, "Quantum coding", Phys. Rev. A 51(4), 2738–2747 (1995)**【確認済】
- (a) 量子情報源（状態 $|\psi_i\rangle$ を確率 $p_i$ で出す）は、1文字あたり $S(\rho)$ 個の量子ビットまで圧縮でき、それ以下にはできない。「qubit」という語の初出。
- (b) フォン・ノイマン・エントロピーに操作的意味（必要な量子ビット数）を与えた。シャノンの情報源符号化定理の量子版。
- (c) 非直交状態を使うと $S(\rho)<H(p)$。例：$|0\rangle$ と $|+\rangle$ を等確率で出す情報源は $H=1$ ビットだが $S(\rho)\approx0.60$ 量子ビット（固有値 $\cos^2(\pi/8)\approx0.854$ と $0.146$ から計算。本ノート作成者による計算）。

**A. S. Holevo, "Bounds for the quantity of information transmitted by a quantum communication channel", Probl. Peredachi Inf. 9(3), 3–11 (1973)**【未確認：書誌は記憶による】
- (a) 状態 $\rho_i$ を確率 $p_i$ で送るとき、受信者がどんな測定をしても得られる相互情報量は $\chi=S(\sum p_i\rho_i)-\sum p_iS(\rho_i)$ 以下。特に $n$ 量子ビットからは最大 $n$ ビットしか取り出せない。
- (b) 「量子ビットは連続無限個のパラメータ（ブロッホ球上の点）を持つのに、取り出せる情報は1ビット」という量子情報の基本的性格を表す定理。
- (c) 対比：1量子ビットの状態を**指定**するには無限ビット必要、**読み出せる**のは1ビット。「波動関数は情報を持っているが、アクセスできない」ことの定量化。$\psi$-存在論／認識論の議論の導入にも使える。

### 5.2 複製禁止・放送禁止

**W. K. Wootters, W. H. Zurek, "A single quantum cannot be cloned", Nature 299, 802–803 (1982)；D. Dieks, "Communication by EPR devices", Phys. Lett. A 92(6), 271–272 (1982)**【確認済】
- (a) 未知の量子状態を複製する装置は、量子力学の線形性と矛盾するので存在しない。
- (b) N. Herbert の超光速通信の提案（もつれと複製を組み合わせる）を論駁するために発見された。「複製できないから超光速通信ができない」という論理的つながりが重要。
- (c) 2行の証明：$U|0\rangle|e\rangle=|0\rangle|0\rangle$、$U|1\rangle|e\rangle=|1\rangle|1\rangle$ なら線形性から $U(|0\rangle+|1\rangle)|e\rangle=|00\rangle+|11\rangle\ne(|0\rangle+|1\rangle)(|0\rangle+|1\rangle)$。**注意**：古典的な確率分布も「未知の分布を1サンプルから複製」はできない（6節 Spekkens、Barrett）。複製禁止は量子固有ではなく、非古典的理論や認識的制限のある理論に一般的。

**H. Barnum, C. M. Caves, C. A. Fuchs, R. Jozsa, B. Schumacher, "Noncommuting mixed states cannot be broadcast", Phys. Rev. Lett. 76, 2818–2821 (1996)**, arXiv:quant-ph/9511010【確認済】 — https://arxiv.org/abs/quant-ph/9511010
- (a) 混合状態への一般化。状態の組が放送可能（各部分系の縮約状態が元の状態と一致するように複製可能）であるための必要十分条件は、それらが互いに可換であること。
- (b) 可換＝同時対角化可能＝古典的確率分布の組と同じ。つまり「放送できる＝古典的」。一般確率論への拡張：H. Barnum, J. Barrett, M. Leifer, A. Wilce, "Generalized No-Broadcasting Theorem", Phys. Rev. Lett. 99, 240501 (2007), arXiv:0707.0620【確認済】：放送可能性は古典論（状態空間が単体）を特徴づける。

### 5.3 もつれを資源とする通信

**C. H. Bennett, G. Brassard, C. Crépeau, R. Jozsa, A. Peres, W. K. Wootters, "Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels", Phys. Rev. Lett. 70(13), 1895–1899 (1993)**【確認済】
- (a) 事前に共有したもつれ対1組と古典通信2ビットで、未知の量子ビット状態を送れる。元の状態は送信側で壊れる（複製禁止と整合）。古典通信が必要なので超光速にはならない。
- (c) 資源の等式：1 ebit ＋ 2 cbit ≥ 1 qubit。実験：D. Bouwmeester *et al.*, Nature 390, 575–579 (1997)；J.-G. Ren *et al.*, "Ground-to-satellite quantum teleportation", Nature 549, 70–73 (2017)【確認済】（地上–衛星間；距離 最大 1400 km は記憶・未確認）。

**C. H. Bennett, S. J. Wiesner, "Communication via one- and two-particle operators on Einstein-Podolsky-Rosen states", Phys. Rev. Lett. 69(20), 2881–2884 (1992)**【確認済】
- (a) 超稠密符号化：もつれ対を共有していれば、量子ビット1個を送るだけで古典2ビットを送れる。
- (c) 資源の等式：1 ebit ＋ 1 qubit ≥ 2 cbit。テレポーテーションと双対。ホレボ限界（1量子ビット→1ビット）はもつれの事前共有がない場合の話。実験：K. Mattle *et al.*, Phys. Rev. Lett. 76, 4656–4659 (1996)【確認済】。

**C. H. Bennett, G. Brassard, "Quantum cryptography: Public key distribution and coin tossing"**, 原典 Proc. IEEE Int. Conf. on Computers, Systems and Signal Processing, Bangalore (1984), pp. 175–179【未確認：記憶】；再録 Theor. Comput. Sci. 560, 7–11 (2014), DOI 10.1016/j.tcs.2014.05.025【確認済】
- (a) BB84：二つの非直交基底（$\{|0\rangle,|1\rangle\}$ と $\{|\pm\rangle\}$）でランダムに符号化した量子ビットを送る。盗聴者は基底を知らずに測定するしかなく、必ず状態を乱すので検出できる。
- (b) 「情報を得れば擾乱が生じる」という量子の原理を実用技術にした最初の例。
- (c) 傍受–再送攻撃では、基底の一致したビットの 25% に誤りが生じる（盗聴者が基底を誤る確率 1/2 × 誤った結果になる確率 1/2）。衛星実験：S.-K. Liao *et al.*, Nature 549, 43–47 (2017)【確認済】。

### 5.4 負の条件付きエントロピー、単婚性、無信号

**N. J. Cerf, C. Adami, "Negative entropy and information in quantum mechanics", Phys. Rev. Lett. 79, 5194 (1997)**, arXiv:quant-ph/9512022【確認済】 — https://arxiv.org/abs/quant-ph/9512022
- (a) 量子条件付きエントロピー $S(A|B)=S(AB)-S(B)$ はもつれ状態で負になる。ベル状態では $S(A|B)=-1$。
- (b) 古典ではあり得ない（$H(A|B)\ge0$）。もつれの情報論的特徴づけ。

**M. Horodecki, J. Oppenheim, A. Winter, "Partial quantum information", Nature 436, 673–676 (2005)**, DOI 10.1038/nature03909【確認済】；arXiv:quant-ph/0505062（**arXiv 版の題名は "Quantum information can be negative"**）— https://arxiv.org/abs/quant-ph/0505062
- (a) 状態併合（state merging）：B が既に持つ情報を前提に A の状態を B に送るのに必要な量子通信量はちょうど $S(A|B)$。負の場合は量子通信が不要で、しかも将来の量子通信に使えるもつれが $-S(A|B)$ だけ**手元に残る**。
- (b) 負の条件付きエントロピーに操作的意味を与えた。
- (c) 「知っていることがマイナス」＝「将来の通信の前払いができる」という説明が初学者に面白い。

**V. Coffman, J. Kundu, W. K. Wootters, "Distributed entanglement", Phys. Rev. A 61, 052306 (2000)**, arXiv:quant-ph/9907047【確認済】 — https://arxiv.org/abs/quant-ph/9907047
- (a) 3量子ビットについて $\tau_{A|B}+\tau_{A|C}\le\tau_{A|BC}$（$\tau$ はタングル＝コンカレンスの2乗）。A が B と最大限にもつれていれば、C とは全くもつれることができない（もつれの単婚性, monogamy）。
- (b) 古典的相関は何人とでも共有できる（放送可能）のと対照的。$n$ 量子ビットへの一般化：T. J. Osborne, F. Verstraete, Phys. Rev. Lett. 96, 220503 (2006)【確認済】。量子鍵配送の安全性、ブラックホール情報問題（ファイアウォール）の議論の基礎。
- (c) 総説：R. Horodecki, P. Horodecki, M. Horodecki, K. Horodecki, "Quantum entanglement", Rev. Mod. Phys. 81, 865–942 (2009)【確認済】。

**無信号（no-signaling）定理**
- (a) A 側でどんな測定・操作をしても、B 側の縮約密度行列 $\rho_B=\mathrm{tr}_A\rho_{AB}$ は変わらない。したがってもつれだけでは情報を送れない。
- (b) 「測定による収縮が瞬時に遠方に及ぶ」ことと相対論の両立（「平和共存」）の根拠。標準的な出典は G. C. Ghirardi, A. Rimini, T. Weber, Lett. Nuovo Cimento 27, 293 (1980)【未確認：記憶】など。教科書的証明は Nielsen–Chuang、Peres。
- (c) 証明は1行：$\sum_k(M_k\otimes1)\rho(M_k^\dagger\otimes1)$ の A についての部分トレースは $\sum_kM_k^\dagger M_k=1$ より $\rho_B$。複製禁止が破れると無信号も破れる（5.2節）。

### 5.5 教科書用まとめ：古典情報と量子情報

| 性質 | 古典（ビット、確率分布） | 量子（量子ビット、密度行列） | 出典 |
|---|---|---|---|
| 未知の状態の複製 | 可能（ビット列はコピーできる） | 不可能 | Wootters–Zurek 1982；Dieks 1982 |
| 放送 | 常に可能 | 可換な状態の組のみ | Barnum *et al.* 1996 |
| 状態を乱さずに読む | 可能 | 非直交状態の識別は必ず擾乱を伴う | BB84 の安全性の根拠 |
| 1個の担体から読み出せる情報 | 1ビット | 1ビット（ホレボ限界）。ただし状態の指定には連続パラメータが必要 | Holevo 1973 |
| 圧縮の限界 | $H(p)$ ビット | $S(\rho)$ 量子ビット（$\le H(p)$） | Shannon 1948；Schumacher 1995 |
| 条件付きエントロピー | $H(A\mid B)\ge0$ | $S(A\mid B)$ は負になり得る | Cerf–Adami 1997；Horodecki *et al.* 2005 |
| 相関の共有 | 何人とでも共有可能 | もつれは単婚的 | Coffman–Kundu–Wootters 2000 |
| 混合状態の純粋状態への分解 | 一意 | 一意でない | （6節：非古典的理論一般の性質） |
| 遠隔相関による信号 | 不可能 | 不可能（無信号） | — |
| もつれを使った通信 | — | 1 ebit＋2 cbit → 1 qubit；1 ebit＋1 qubit → 2 cbit | Bennett *et al.* 1993；Bennett–Wiesner 1992 |

---

## 6. 一般確率論（GPT）と量子論の再構成

### 6.1 主要文献

**L. Hardy, "Quantum Theory From Five Reasonable Axioms", arXiv:quant-ph/0101012 (2001)**【確認済：arXiv のみ、雑誌掲載情報なし】 — https://arxiv.org/abs/quant-ph/0101012
- (a) 状態を「測定結果の確率の表」として操作的に定義し、五つの公理から有限次元量子論を導出。自由度の数 $K$（状態を決めるのに必要な確率の個数）と識別可能な状態の数 $N$ の関係が、古典論では $K=N$、量子論では $K=N^2$。
- (b) 現代的な「量子論の再構成」プログラムの出発点。最初の四つの公理は古典確率論も量子論も満たし、**第五公理（純粋状態どうしを結ぶ連続的な可逆変換が存在する）だけが古典論を排除する**【要旨で確認】。
- (c) 初学者向けの言い方：「コインの表を裏に変えるとき、古典では途中の状態がない（飛び移るしかない）。量子ビットではブロッホ球上を連続的に回せる。量子論と古典確率論の違いはこの一点に集約できる」。公理の正確な文言は【未確認：記憶】。改良版：L. Hardy, "Reformulating and Reconstructing Quantum Theory", arXiv:1104.2066【確認済】。

**J. Barrett, "Information processing in generalized probabilistic theories", Phys. Rev. A 75, 032304 (2007)**, arXiv:quant-ph/0508211【本文確認】 — https://arxiv.org/abs/quant-ph/0508211
- (a) 古典論・量子論を特殊例として含む一般確率論の枠組みを定式化。**混合状態の純粋状態への分解の非一意性、測定による擾乱、複製禁止は、古典論以外のすべての理論に共通**であることを示した。PR箱を含む「箱世界（boxworld；論文中では Generalized No-Signaling Theory）」を詳しく調べ、そこでは可逆な力学が本質的に古典的で、テレポーテーションは不可能、一方で鍵配送は可能であることを示した。
- (b) 「何が量子固有で、何が非古典一般か」を問う研究の標準的参照点。
- (c) 6.3節の表の主な根拠。

**G. Chiribella, G. M. D'Ariano, P. Perinotti, "Informational derivation of quantum theory", Phys. Rev. A 84, 012311 (2011)**, arXiv:1011.6451【確認済】 — https://arxiv.org/abs/1011.6451
- (a) 五つの情報論的公理（因果性、完全識別可能性、理想的圧縮、局所識別可能性、純粋条件づけ；名称は記憶による）を満たす理論の中で、**純化（purification）の公準**「すべての混合状態は、より大きな系の純粋状態の部分系として得られ、その純化は可逆変換を除いて一意」が量子論を選び出す。
- (b) 「無知は、より大きな系についての最大限の知識と常に両立する」という性質が量子論の本質だとする立場。4.4節の improper mixture の話と直結する。
- (c) 古典論では純化が成り立たない（純粋状態の部分系は必ず純粋）。

**Ll. Masanes, M. P. Müller, "A derivation of quantum theory from physical requirements", New J. Phys. 13, 063001 (2011)**, arXiv:1004.1483【確認済】 — https://arxiv.org/abs/1004.1483
- (a) 五つの要請（有限性、局所トモグラフィー、部分空間の同等性、対称性＝純粋状態間の可逆変換、2準位系で全ての測定が許される；文言は記憶による）から量子論を導く。連続性を落とすと古典確率論も解になる。
- (b) Hardy の「単純性」公理を除いた、より物理的な再構成。

**B. Dakić, Č. Brukner, "Quantum Theory and Beyond: Is Entanglement Special?"**, in *Deep Beauty* (ed. H. Halvorson, Cambridge UP, 2011), pp. 365–392, arXiv:0911.0695【確認済】 — https://arxiv.org/abs/0911.0695
- (a) 三つの公理（情報容量：基本系は1ビットしか運べない；局所性：局所トモグラフィー；可逆性：純粋状態間の連続的可逆変換）から量子論を導く。連続性が量子と古典を分ける。

**R. Clifton, J. Bub, H. Halvorson, "Characterizing quantum theory in terms of information-theoretic constraints", Found. Phys. 33, 1561–1591 (2003)**, DOI 10.1023/A:1026056716397, arXiv:quant-ph/0211089【確認済】 — https://arxiv.org/abs/quant-ph/0211089
- (a) C*代数の枠内で、「超光速の情報伝達の不可能性」「放送の不可能性」「無条件に安全なビットコミットメントの不可能性」の三つが量子論の基本的特徴（異なる系の物理量の可換性、単一系内の非可換性、もつれの存在）と同値であることを示す。
- (b) 「量子論は情報についての理論である」という Bub の解釈の基礎。ただし C*代数の枠組みを最初から仮定している点が批判される（Spekkens の玩具理論は三条件に類する制約を満たすが量子論ではない；この批判の出典は【未確認：記憶】）。

**M. Pawłowski, T. Paterek, D. Kaszlikowski, V. Scarani, A. Winter, M. Żukowski, "Information causality as a physical principle", Nature 461, 1101 (2009)**, arXiv:0905.2292【確認済】 — https://arxiv.org/abs/0905.2292
- (a) 情報因果律：「$m$ ビットの古典通信で受信者が得られる情報は、どんな共有資源を使っても $m$ ビットを超えない」。無信号（$m=0$ の場合）の一般化。この原理からチレルソン限界 $2\sqrt2$ が導かれる。
- (b) 「なぜ量子相関は無信号条件が許す最大値（CHSH＝4、PR箱）まで強くないのか」（Popescu–Rohrlich の問い）への有力な答え。ただし二者間の原理だけでは量子相関の集合を完全には特定できない：M. Navascués, Y. Guryanova, M. J. Hoban, A. Acín, "Almost quantum correlations", Nature Commun. 6, 6288 (2015), arXiv:1403.4621【確認済】は、既知の原理をほぼ全て満たすが量子より真に大きい相関の集合を示した。
- (c) 関連：S. Popescu, D. Rohrlich, "Quantum nonlocality as an axiom", Found. Phys. 24, 379–385 (1994)；B. S. Cirel'son, Lett. Math. Phys. 4, 93–100 (1980)；W. van Dam, arXiv:quant-ph/0501159（PR箱があれば通信複雑性が自明になる）；G. Brassard *et al.*, Phys. Rev. Lett. 96, 250401 (2006)；M. Navascués, H. Wunderlich, Proc. R. Soc. A 466, 881–890 (2010), arXiv:0907.0372（巨視的局所性）；S. Popescu, "Nonlocality beyond quantum mechanics", Nature Physics 10, 264–270 (2014)【いずれも確認済】。
- 数値（図・表に使える）：CHSH 値の上限は 古典（局所実在論）2、量子 $2\sqrt2\approx2.83$、無信号一般 4。CHSH ゲームの勝率では 75%、$\cos^2(\pi/8)\approx85.4$%、100%。

**R. W. Spekkens, "Evidence for the epistemic view of quantum states: A toy theory", Phys. Rev. A 75, 032110 (2007)**, arXiv:quant-ph/0401052（arXiv 版の題名は "In defense of the epistemic view of quantum states: a toy theory"）【本文確認；出版版の題名は記憶】 — https://arxiv.org/abs/quant-ph/0401052
- (a) 局所的で非文脈的な隠れた状態（存在的状態）をもつ古典的な理論に、「**知識均衡原理**：最大限の知識をもつとき、知っている量と知らない量が等しい」という認識上の制限を課すだけで、量子的とされる現象の多くが再現される。基本系は存在的状態4個、最大知識の状態（「純粋状態」に相当）は6個で、量子ビットの $\pm x,\pm y,\pm z$ に対応する。
- (b) 「量子状態は実在ではなく知識を表す（$\psi$-認識論）」という立場の最も強力な発見法的論拠。同時に、**再現できない現象こそが真に非古典的**であることを浮かび上がらせる。
- (c) 6.2節の表。

**M. Plávala, "General probabilistic theories: An introduction", Phys. Rep. 1033, 1–64 (2023)**, DOI 10.1016/j.physrep.2023.09.001, arXiv:2103.07469【確認済】 — https://arxiv.org/abs/2103.07469
- (a) GPT の数学（状態空間＝凸集合、効果、テンソル積の最小・最大、両立不可能性、もつれ、ステアリング、ベル非局所性、文脈性）を自己完結的に解説した最新の総説。
- (b) 現時点での標準的入門。他の入門：P. Janotta, H. Hinrichsen, "Generalized probability theories: what determines the structure of quantum theory?", J. Phys. A 47, 323001 (2014), arXiv:1402.6562；M. P. Müller, "Probabilistic theories and reconstructions of quantum theory", SciPost Phys. Lect. Notes 28 (2021), arXiv:2011.01286【確認済】。後者は学部上級生でも読める講義ノート。
- (c) 図に使える：状態空間の形の比較——古典ビット＝線分、量子ビット＝球（ブロッホ球）、箱世界の基本系（gbit）＝正方形。「古典＝単体、量子＝球、その外にも無数の凸集合がある」という一枚絵。

**その他の重要文献**
- H. Barnum, J. Barrett, M. Leifer, A. Wilce, "Teleportation in General Probabilistic Theories", arXiv:0805.3553【確認済】：テレポーテーションは非古典的理論一般には**成り立たない**（特別な構造を要する）。
- D. Gross, M. Müller, R. Colbeck, O. C. O. Dahlsten, "All reversible dynamics in maximally non-local theories are trivial", Phys. Rev. Lett. 104, 080402 (2010), arXiv:0910.1840【確認済】：箱世界では可逆変換は局所操作と系の置換だけ。相関が強すぎると力学が貧しくなる。
- R. D. Sorkin, "Quantum mechanics as quantum measure theory", Mod. Phys. Lett. A 9, 3119–3128 (1994), arXiv:gr-qc/9401003【確認済】；U. Sinha *et al.*, "Ruling out multi-order interference in quantum mechanics", Science 329, 418–421 (2010)【確認済】：量子論には2次の干渉（二重スリット）はあるが3次以上の干渉はない（三重スリットの干渉パターンは二重スリットの組み合わせで完全に決まる）。実験で確認（精度 $10^{-2}$ 程度；数値は記憶・未確認）。
- 複素数の必要性：M.-O. Renou *et al.*, "Quantum theory based on real numbers can be experimentally falsified", Nature 600, 625–629 (2021), arXiv:2101.10873【確認済】。独立な二つのもつれ源を用いるネットワーク型実験で、実ヒルベルト空間の量子論（通常のテンソル積による合成則のもと）と複素量子論の予言が異なる。2022年に複数の実験で実数版が棄却されたと報告（実験論文の書誌は【未確認】）。**反論**：T. Hoffreumon, M. P. Woods, "The Locality of Quantum Theory Does Not Require Complex Numbers", arXiv:2504.02808（Phys. Rev. Lett. に受理、DOI 10.1103/s5z8-5v7x）【確認済】 — https://arxiv.org/abs/2504.02808：合成則を変えた実数理論なら同じ予言を再現できると主張。「複素数が必要か」は合成則の仮定に依存する、という形で議論が続いている。
- 測定公準の導出：Ll. Masanes, T. D. Galley, M. P. Müller, "The measurement postulates of quantum mechanics are operationally redundant", Nature Commun. 10, 1361 (2019), arXiv:1811.11060【確認済】；T. D. Galley, Ll. Masanes, Quantum 1, 15 (2017), arXiv:1610.04859【確認済】：状態空間・ユニタリ発展・合成則の公準と操作的な仮定から、ボルン則と測定後の状態更新則が一意に導かれると主張。仮定の妥当性には異論がある（A. Kent による批判論文があると記憶するが【未確認】）。

### 6.2 表：Spekkens の玩具理論が再現する現象・しない現象

出典：Spekkens, Phys. Rev. A 75, 032110 (2007) の要旨【本文確認】 — https://arxiv.org/abs/quant-ph/0401052

| 再現される（＝認識的制限のある古典論でも起こる） | 再現されない（＝真に非古典的） |
|---|---|
| 測定の非可換性 | ベル不等式の破れ（非局所性） |
| 干渉 | コッヘン–シュペッカー定理（文脈性） |
| 混合状態の凸分解の多重性 | （以下は要旨外・一般に指摘される点；【未確認：記憶】） |
| 非直交状態の識別不可能性 | 状態の連続性（ブロッホ球の連続無限個の純粋状態） |
| 万能状態反転器の不可能性 | 量子計算の指数的加速（玩具理論は古典計算機で効率よく模倣できる） |
| 二者間と三者間のもつれの区別 | チレルソン限界を含む相関の定量的構造 |
| 純粋もつれの単婚性 | |
| 複製禁止 | |
| 放送禁止 | |
| 遠隔ステアリング | |
| テレポーテーション | |
| 超稠密符号化 | |
| 相互不偏基底 | |

- 教科書での使い方：この表は「量子力学の不思議」とされるものの大半が、**「知識に原理的な限界がある古典的世界」でも起こる**ことを示す。したがって干渉・複製禁止・テレポーテーションなどは、単独では「量子状態が実在する」ことの証拠にならない。真に説明を要するのは右列（ベル、コッヘン–シュペッカー）であり、これが no-go 定理の章の存在理由になる。

### 6.3 表：量子固有の性質と、非古典的理論に一般的な性質

主な出典：Barrett 2007【本文確認】；Barnum *et al.* 2007；arXiv:0805.3553；Gross *et al.* 2010；Pawłowski *et al.* 2009；Chiribella *et al.* 2011；Spekkens 2007。「—」は今回確認していない欄。

| 性質 | 古典確率論 | Spekkens 玩具理論 | 量子論 | 箱世界（PR箱） | 分類 |
|---|---|---|---|---|---|
| 混合状態の分解の非一意性 | × | ○ | ○ | ○ | 非古典一般 |
| 測定による擾乱・両立しない測定の存在 | × | ○ | ○ | ○ | 非古典一般 |
| 複製禁止 | ×（純粋状態は複製可能） | ○ | ○ | ○ | 非古典一般 |
| 放送禁止 | ×（放送可能） | ○ | ○ | ○ | 非古典一般（古典論の特徴づけ） |
| もつれ（積でない純粋状態） | × | ○ | ○ | ○ | 非古典で広く存在 |
| 無信号 | ○ | ○ | ○ | ○ | 全てに共通（枠組みの前提） |
| 局所トモグラフィー | ○ | — | ○（実数量子論では×） | ○ | 古典・量子・箱世界に共通 |
| ベル不等式の破れ | × | × | ○（CHSH $\le2\sqrt2$） | ○（CHSH $=4$） | 局所隠れた変数模型の不在 |
| テレポーテーション | — | ○ | ○ | × | 一般的ではない |
| 純粋状態間の**連続的**可逆変換 | ×（置換のみ） | ×（置換のみ） | ○ | ×（自明な変換のみ） | 再構成で量子論を選び出す鍵 |
| 純化（一意な純化の存在） | × | — | ○ | — | CDP の公準 |
| チレルソン限界 $2\sqrt2$ ちょうど | — | — | ○ | × | 量子固有（ただし相関の原理だけでは特定しきれない） |
| 3次以上の干渉の不在 | ○（干渉なし） | — | ○（2次のみ） | — | 量子論の特徴 |

- まとめの文案：**「複製できない」「測ると乱れる」「混合状態の作り方が一通りでない」は、古典論でない理論ならほぼ何でも持つ性質で、量子論の専売特許ではない。量子論を他から区別するのは、(i) 純粋状態を連続的かつ可逆に移り変われること、(ii) 局所的な測定の統計だけで合成系の状態が決まること、(iii) 相関が古典より強いが無信号の許す最大よりは弱いこと（$2<2\sqrt2<4$）、(iv) 混合状態が常により大きな系の純粋状態として理解できること、の組み合わせである。**
- 注意：再構成の公理系は複数あり互いに異なる。「量子論を導く唯一の物理原理」が見つかったという合意はない。また再構成は解釈問題（測定問題）を解くものではなく、ヒルベルト空間形式がどこから来るかを問うものである。

---

## 7. 量子確率とコルモゴロフ確率

**コルモゴロフの公理系**（A. N. Kolmogorov, *Grundbegriffe der Wahrscheinlichkeitsrechnung*, Springer, 1933【未確認：記憶】）
- 一つの標本空間 $\Omega$、その部分集合のなす $\sigma$-加法族（ブール代数）、確率測度 $P$。すべての確率変数は同じ $\Omega$ 上の関数なので、**どの確率変数の組にも必ず同時確率分布が存在する**。

**G. Birkhoff, J. von Neumann, "The Logic of Quantum Mechanics", Ann. Math. 37(4), 823–843 (1936)**, DOI 10.2307/1968621【確認済；終頁は記憶】
- (a) 量子力学の「実験的命題」はヒルベルト空間の閉部分空間に対応し、その全体は（ブール代数ではなく）分配律 $a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$ の成り立たない束をなす。
- (b) 量子論理の創始。今日では「論理を変えれば解釈問題が解ける」という見方は少数派だが、命題の束という構造はグリーソンの定理、コッヘン–シュペッカーの定理、GPT の基礎にある。
- (c) 最も単純な反例（スピン1/2）：$a$＝「$\sigma_z=+1$」、$b$＝「$\sigma_x=+1$」、$c$＝「$\sigma_x=-1$」。$b\vee c$ は常に真なので $a\wedge(b\vee c)=a$。一方 $a\wedge b=a\wedge c=0$（同時に成り立つ状態がない）なので右辺は $0$。

**A. M. Gleason, "Measures on the Closed Subspaces of a Hilbert Space", J. Math. Mech. 6(4), 885–893 (1957)**, DOI 10.1512/iumj.1957.6.56050【確認済】
- (a) 次元3以上のヒルベルト空間で、射影演算子に確率を割り当てる関数が「互いに直交する射影の和には確率の和を割り当てる」（かつ射影の確率がそれを含む測定の文脈によらない）ならば、それは必ずある密度行列 $\rho$ を用いて $p(P)=\mathrm{tr}(\rho P)$ と書ける。
- (b) **ボルン則の形は、ヒルベルト空間の構造と確率の加法性（＋非文脈性）からほぼ一意に決まる**。ボルン則を独立な公理とみなすか導出可能とみなすかの議論の基礎。系として、全ての射影に 0 か 1 を割り当てる状態（分散のない状態）は存在しないので、非文脈的な隠れた変数は不可能（Bell 1966、Kochen–Specker 1967 へ）。
- (c) 次元2では成り立たない（反例がある）。証明は難しく、学部教科書では結果のみ述べるのが普通。「非文脈性を仮定している」ことを必ず明記する。

**P. Busch, "Quantum states and generalized observables: a simple proof of Gleason's theorem", Phys. Rev. Lett. 91, 120403 (2003)**, arXiv:quant-ph/9909073【確認済；**arXiv 投稿は1999年で、出版は2003年**】 — https://arxiv.org/abs/quant-ph/9909073
- (a) 確率を割り当てる対象を射影から POVM の要素（効果）全体に広げると、証明が初等的（線形性の議論）になり、**次元2でも成り立つ**。
- (b) 同様の結果：C. M. Caves, C. A. Fuchs, K. K. Manne, J. M. Renes, "Gleason-type derivations of the quantum probability rule for generalized measurements", Found. Phys. 34, 193 (2004), arXiv:quant-ph/0306179【確認済】。QBism など認識論的解釈でよく引用される。
- (c) 仮定が強くなった（より多くの対象に加法性を要求）分だけ結論が容易になった、という関係を説明できる。

**S. Kochen, E. P. Specker, "The Problem of Hidden Variables in Quantum Mechanics", J. Math. Mech. 17(1), 59–87 (1967)**, DOI 10.1512/iumj.1968.17.17004【確認済】
- 3次元で117個の方向を用い、全ての射影に文脈によらず 0/1 の値を割り当てることの不可能性を有限個の構成で証明。（詳細は文献ノートA の担当範囲。）

**A. Fine, "Hidden Variables, Joint Probability, and the Bell Inequalities", Phys. Rev. Lett. 48(5), 291–295 (1982)**【確認済】
- (a) CHSH 型の実験（各側2通りの測定）について、次の三つは同値：(i) 局所的な隠れた変数模型が存在する、(ii) 四つの観測量すべての同時確率分布で、観測される対ごとの分布を周辺分布として与えるものが存在する、(iii) ベル–CHSH 不等式がすべて成り立つ。
- (b) **ベル不等式の破れ＝同時確率分布が存在しないこと**。量子確率が単一のコルモゴロフ確率空間に埋め込めないことの最も明快な表現。
- (c) 初学者への説明：「測らなかった量にも値があった」と仮定することは、四つの量の同時分布を仮定することと同じ。

**教科書用まとめ：コルモゴロフ確率と量子確率**

| | コルモゴロフ確率 | 量子確率 |
|---|---|---|
| 事象 | 標本空間の部分集合 | ヒルベルト空間の閉部分空間（射影）、一般には効果 |
| 事象の代数 | ブール代数（分配律が成立） | 直交モジュラー束（分配律が不成立） |
| 状態（確率の割り当て） | 確率測度 | 密度行列（グリーソンの定理） |
| 同時確率分布 | 常に存在 | 非可換な物理量には一般に存在しない |
| 位相空間上の分布 | 非負の確率密度 | ウィグナー関数は負になり得る（周辺分布は正しい） |
| 純粋状態での確定性 | 純粋状態（点測度）は全ての事象に 0 か 1 を与える | 純粋状態でも確率的な事象がある |
| 確率の和の法則 | $P(A\cup B)=P(A)+P(B)$（排反な場合） | 直交する射影については成立。「経路」については干渉項が現れる |

- 重要な注意：二重スリットで「$P_{12}\ne P_1+P_2$」となることは、コルモゴロフの公理の破れそのものではない。$P_1$、$P_2$、$P_{12}$ は**異なる実験配置**（片方を閉じた場合と両方開けた場合）での確率であり、それぞれの配置の中では通常の確率論が成り立つ。破れるのは「全ての配置の結果を一つの標本空間上の確率変数として同時に表せる」という仮定である。**一つの測定文脈の中では量子確率は普通の確率である。**（この論点の標準的出典は L. E. Ballentine, Am. J. Phys. 54, 883 (1986) と記憶するが【未確認】。）

---

## 8. 総括

### 8.1 業界の共通認識

**測定理論**
- 最も一般的な測定は、確率については POVM、状態変化についてはインストルメント（クラウス演算子）で記述され、これらは「補助系とのユニタリ相互作用＋補助系の射影測定」で必ず実現できる（Ozawa 1984；ナイマルクの定理）。一般化測定は新しい物理法則ではなく、標準的公理の帰結である。 — https://api.crossref.org/works/10.1063/1.526000 ， https://www.preskill.caltech.edu/ph219/
- 測定理論は測定問題を解かない。ボルン則と射影仮説を「どこか」で一度使う必要があり、その「どこか」（ハイゼンベルク切断）を動かしても予言は変わらない、ということを保証するだけである。 — https://arxiv.org/abs/quant-ph/0312059

**不確定性関係**
- ケナード–ロバートソンの不等式は、**一つの状態における統計的ゆらぎ（準備の不確定性）**についての定理であり、測定による擾乱とは無関係である。ハイゼンベルクの1927年のγ線顕微鏡の議論（誤差と擾乱）とは別の主張である。 — https://arxiv.org/abs/quant-ph/0609185 ， https://arxiv.org/abs/1312.4393
- 小澤の定義による誤差 $\epsilon$ と擾乱 $\eta$ については、$\epsilon(A)\eta(B)\ge|\langle[A,B]\rangle|/2$ は一般に成り立たず、小澤の不等式が成り立つ。これは中性子・光子の実験で確認されている。 — https://arxiv.org/abs/quant-ph/0207121 ， https://arxiv.org/abs/1201.1833 ， https://arxiv.org/abs/1208.0034
- 一方、状態に依存しない「装置の性能指数」として誤差と擾乱を定義すれば、ハイゼンベルク型の関係が定理として成り立つ（BLW）。二つの結果は数学的に矛盾しない。 — https://arxiv.org/abs/1306.1565
- 「測定は対象を乱す」は正しいが、乱されるのは測定した量と非可換な量である。測定した量自体は乱さずに繰り返し測れる（QND測定）。

**デコヒーレンス**
- デコヒーレンスは標準量子力学（シュレーディンガー方程式を系＋環境に適用したもの）の帰結であり、実験で定量的に検証された現象である（Brune 1996；Hornberger 2003；Hackermüller 2004）。 — https://arxiv.org/abs/1911.06282 ， https://arxiv.org/abs/quant-ph/0303093
- 巨視的物体の位置の重ね合わせは、空気分子や光子の散乱により、散逸（エネルギーのやりとり）よりも桁違いに短い時間で干渉性を失う（1 g、1 cm、300 K で $10^{40}$ 倍）。 — https://arxiv.org/abs/quant-ph/0105127
- デコヒーレンスは「優先基底の問題」と「干渉が見えない理由」を説明するが、「確定した結果の問題」は解決しない。これはデコヒーレンス研究の当事者（Zeh、Joos、Schlosshauer）自身が明言している。 — https://arxiv.org/abs/quant-ph/0312059 ， https://arxiv.org/abs/1911.06282 ， https://arxiv.org/abs/quant-ph/0112095
- 量子と古典の境界は物体の大きさや質量で決まる固定された線ではなく、環境からの隔離の度合いで決まる。現在の干渉の記録は 17万 Da 超（原子 7000 個超）のナトリウムクラスター（2026年）、猫状態の質量では 16 μg（2023年）。これまでのところ、量子力学が破綻する兆候は見つかっていない。 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/ ， https://arxiv.org/abs/2211.00449

**量子情報**
- 複製禁止、ホレボ限界、テレポーテーション、超稠密符号化、無信号定理はすべて標準量子力学の数行で証明できる定理で、解釈に依存しない。
- もつれは信号を送れない。テレポーテーションも古典通信を必要とするので超光速ではない。 — https://www.preskill.caltech.edu/ph219/
- 量子の条件付きエントロピーは負になり得て、それには操作的意味がある（状態併合）。 — https://arxiv.org/abs/quant-ph/0505062

**GPT・再構成**
- 複製禁止、測定による擾乱、混合状態の分解の非一意性は、古典論でないあらゆる確率論的理論に共通で、量子固有ではない。 — https://arxiv.org/abs/quant-ph/0508211 ， https://arxiv.org/abs/0707.0620
- 量子相関は古典より強い（CHSH $>2$）が、無信号条件が許す最大（4）よりは弱い（$2\sqrt2$）。 — https://arxiv.org/abs/0905.2292
- 有限次元量子論は少数の操作的公理から導出できる。複数の公理系で共通して鍵となるのは「純粋状態間の連続的な可逆変換」と「局所トモグラフィー」である。 — https://arxiv.org/abs/quant-ph/0101012 ， https://arxiv.org/abs/1004.1483 ， https://arxiv.org/abs/1011.6451 ， https://arxiv.org/abs/2103.07469

**量子確率**
- 非可換な物理量には一般に同時確率分布が存在しない。ベル不等式の破れは、この不存在と同値である（Fine の定理）。
- 次元3以上では、ボルン則の形は確率の加法性と非文脈性から一意に決まる（グリーソン）。 — https://api.crossref.org/works/10.1512/iumj.1957.6.56050 ， https://arxiv.org/abs/quant-ph/9909073

### 8.2 論争のある点

- **誤差と擾乱の「正しい」定義**：小澤（ノイズ演算子に基づく状態依存の量）対 Busch–Lahti–Werner（分布間距離に基づく状態非依存の量）。BLW は小澤の $\epsilon$ が「誤差がないのに非ゼロ」「誤差があるのにゼロ」となる例を挙げて批判し、小澤は改良した定義とともに反論している。「ハイゼンベルクの不確定性原理は破れた」という報道的表現が適切かどうかも含め、決着していない。 — https://arxiv.org/abs/1306.1565 ， https://arxiv.org/abs/1308.3540 ， https://arxiv.org/abs/1312.4393 ， https://api.crossref.org/works/10.1038/s41534-018-0113-z ， https://arxiv.org/abs/1602.09002
- **ハイゼンベルクの1927年論文が何を主張したのか**という歴史的解釈自体にも争いがある（誤差–擾乱か、準備の不確定性か、その両方か）。 — https://arxiv.org/abs/quant-ph/0609185
- **弱値の意味**：弱値は系の物理的性質を表すのか、事後選択による統計的な産物にすぎないのか。「異常な弱値」は古典的にも再現できるという主張（Ferrie–Combes 2014）とそれへの反論がある。 — https://arxiv.org/abs/1305.7154
- **デコヒーレンスで十分か**：多世界解釈や整合歴史の立場では「デコヒーレンス＋解釈で測定問題は解消する」とされ、収縮模型やボーム力学の立場では「追加の物理が必要」とされる。「デコヒーレンス単独では足りない」ことは共通認識だが、「何を足せば足りるか」が解釈論争そのものである。 — https://arxiv.org/abs/quant-ph/0312059 ， https://arxiv.org/abs/quant-ph/0302164
- **量子ダーウィニズムの射程**：古典的客観性の起源を説明するという主張に対し、モデル依存性（環境の構造、等方照明では冗長性が生じない等）や、「確定した結果」は依然として説明しないという指摘がある。エンバリアンスによるボルン則の導出には循環論法の批判がある（Schlosshauer 2019 に概観）。 — https://arxiv.org/abs/0903.5082 ， https://arxiv.org/abs/1001.3419 ， https://arxiv.org/abs/1911.06282
- **「巨視的」の尺度**：16 μg の振動子（変位 $10^{-18}$ m）と 170 kDa のクラスター（広がり 133 nm）のどちらが「より巨視的な重ね合わせ」か。巨視性 $\mu$ は一つの提案であり、唯一の尺度ではない。 — https://arxiv.org/abs/1205.3447 ， https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/
- **重力が媒介するもつれが何を証明するか**：検出されれば「重力は量子的」と言えるのか、それとも重力子（場の力学的自由度の量子化）の証拠にはならないのか。 — https://arxiv.org/abs/1707.06050 ， https://arxiv.org/abs/1707.06036 ， https://arxiv.org/abs/2206.00558 ， https://arxiv.org/abs/2208.09489 ， https://arxiv.org/abs/2311.09218
- **どの原理が量子論を特徴づけるか**：情報因果律などの「相関についての原理」だけでは量子相関を特定できない（almost quantum correlations）。再構成の公理系は複数あり、どれが最も「物理的」かに合意はない。CBH の情報論的特徴づけは C*代数の仮定に依存する。 — https://arxiv.org/abs/1403.4621 ， https://arxiv.org/abs/quant-ph/0211089
- **複素数は必要か**：Renou *et al.* (2021) と実験は「実数量子論は反証された」とするが、Hoffreumon–Woods (2025) は合成則を変えれば実数でも再現できると反論。 — https://arxiv.org/abs/2101.10873 ， https://arxiv.org/abs/2504.02808
- **ボルン則は導出できるか**：グリーソン型（非文脈性を仮定）、エンバリアンス（Zurek）、操作的導出（Masanes–Galley–Müller）のいずれも、仮定の中に結論が実質的に含まれていないかが争点。 — https://arxiv.org/abs/1811.11060 ， https://arxiv.org/abs/quant-ph/0405161
- **Spekkens の玩具理論の含意**：多くの量子現象が認識的制限で再現されることは $\psi$-認識論を支持するのか。PBR 定理など $\psi$-存在論の定理（文献ノートA・B の範囲）との関係を含め、評価は分かれる。 — https://arxiv.org/abs/quant-ph/0401052

### 8.3 初学者が誤解しやすい点

1. **「不確定性関係は、測定が対象を乱すから生じる」**——ケナード–ロバートソンの不等式は状態そのものの性質で、測定の擾乱とは無関係。$x$ と $p$ は別々の（同じように準備した）粒子で測ってよい。擾乱についての関係は別の定理であり、その正しい形には論争がある。 — https://arxiv.org/abs/quant-ph/0609185
2. **「小澤の不等式によってハイゼンベルクの不確定性原理は否定された」**——否定されたのは、特定の定義のもとでの「誤差×擾乱」の関係であり、$\sigma_x\sigma_p\ge\hbar/2$ は全く影響を受けない。誤差と擾乱を同時にいくらでも小さくできるわけでもない。 — https://arxiv.org/abs/quant-ph/0207121 ， https://arxiv.org/abs/1306.1565
3. **「測定とは人間（意識）が見ることである」**——測定理論でいう測定は、対象と別の系との相互作用による相関の形成とその読み出し。デコヒーレンスの実験が示すように、希薄な気体分子との衝突や、分子自身が出す熱放射だけで干渉は消える（観測者も検出器も要らない）。 — https://arxiv.org/abs/quant-ph/0303093 ， https://arxiv.org/abs/quant-ph/0402146
4. **「デコヒーレンスで波束が収縮する」「デコヒーレンスが測定問題を解決した」**——デコヒーレンスはユニタリ過程で、重ね合わせは消えず環境とのもつれとして広がるだけ。縮約密度行列が対角的になることは「どれか一つが実現した」ことを意味しない（improper mixture）。 — https://arxiv.org/abs/1911.06282 ， https://arxiv.org/abs/quant-ph/0112095
5. **「密度行列が同じなら物理的状況も同じ」**——局所的には区別できないが、「無知による混合」と「もつれた全体の一部」は、全体系への測定で区別できる。
6. **「デコヒーレンスとはエネルギーの散逸（摩擦）のことである」**——デコヒーレンスはエネルギーのやりとりなしでも起こり、散逸より桁違いに速い（巨視的物体で $10^{40}$ 倍）。 — https://arxiv.org/abs/quant-ph/0105127
7. **「大きい物体は古典力学、小さい物体は量子力学に従う」**——境界は大きさではなく隔離の度合い。原子7000個のクラスターが干渉し、16 μg の結晶が猫状態になり、肉眼で見える電気回路がトンネル効果を示す（2025年ノーベル賞）。逆に、隔離されていなければ電子1個でも常圧の空気中では $10^{-13}$ s でコヒーレンスを失う。 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/ ， https://arxiv.org/abs/gr-qc/9310032
8. **「デコヒーレンス時間の表の数値は、その物体がその時間で古典的になるという意味だ」**——表の値は「物体の大きさだけ離れた二つの位置の重ね合わせ」という特定の状態についての桁の見積もり。重ね合わせの間隔が小さければ時間は長くなる（$\propto1/\Delta x^2$）。また出典により真空度などの想定が異なる。 — https://arxiv.org/abs/1911.06282
9. **「POVM は射影測定と別の新しい種類の測定である」**——補助系を付ければ射影測定に帰着する（ナイマルク）。
10. **「弱測定を使えば、乱さずに測れるので不確定性関係を回避できる」**——弱測定1回から得られる情報はごくわずかで、多数回の平均が必要。弱値は個々の系の値ではなく、事前・事後選択された集団についての条件付き平均である。 — https://arxiv.org/abs/1305.7154
11. **「量子ゼノン効果は『見ていると変化しない』という意識の効果だ」**——頻繁な相互作用（測定器や環境とのもつれ形成）による干渉の抑制で、観測者の意識は関係ない。
12. **「量子ビットは無限の情報を蓄えられる」**——状態の指定には連続パラメータが要るが、取り出せるのは1量子ビットあたり1ビット（ホレボ限界）。
13. **「複製禁止定理は量子力学だけの不思議な性質だ」**——未知の確率分布も1サンプルからは複製できない。複製禁止・放送禁止は非古典的理論や認識的制限のある古典的理論に一般的（Barrett、Spekkens）。量子固有性を示すのはベル不等式の破れや文脈性である。 — https://arxiv.org/abs/quant-ph/0508211 ， https://arxiv.org/abs/quant-ph/0401052
14. **「テレポーテーションは物質や情報を瞬時に送る」**——古典通信2ビットが必要で光速を超えない。送られるのは状態であり、元の状態は壊れる。
15. **「もつれを使えば超光速通信ができる」**——無信号定理により不可能。相手側の縮約密度行列は、こちらの操作によらない。
16. **「量子の確率は特殊な確率で、普通の確率論が使えない」**——一つの測定文脈の中ではコルモゴロフ確率そのもの。成り立たないのは、両立しない測定の結果すべてを一つの同時分布で表せるという仮定である。
17. **「二重スリットの干渉は確率の公理の破れである」**——スリットを片方閉じた実験と両方開けた実験は別の実験配置であり、公理は破れていない（7節）。
18. **「グリーソンの定理でボルン則は証明されたので、公理として置く必要はない」**——定理は非文脈性と加法性を仮定している。この仮定を物理的に正当化できるかが解釈ごとに異なる。
19. **「量子論より強い相関はあり得ない」**——無信号条件だけなら CHSH＝4 まで許される（PR箱）。なぜ自然が $2\sqrt2$ で止まるのかは研究課題である。 — https://arxiv.org/abs/0905.2292
20. **「重力によるもつれの実験で、量子重力はすでに検証されつつある」**——2026年時点では提案段階で、必要な条件は現状の記録から何桁も離れている（4.5節(4)）。 — https://arxiv.org/abs/2311.09218

### 8.4 記憶と異なっていた点・書誌上の注意（執筆者向け）

- Schlosshauer (2019) の時間スケール表（表4-1）は、対象2種（塵 $10^{-3}$ cm、大分子 $10^{-6}$ cm）×環境4種のみ。Joos–Zeh の $\Lambda$ 表から単純に $1/(\Lambda a^2)$ で作ったものとは一部の欄で一致しない。
- Joos–Zeh (1985) の散乱率は $2\pi$ 倍だけ過大（Hornberger–Sipe 2003）。
- Tegmark (1993) の表の量は $\Delta=\Lambda/\lambda_{\rm eff}^2$ で、実験室真空の想定（$10^6$ 個/cm$^3$）が Joos–Zeh（$10^3$ 個/cm$^3$）と違う。
- 分子干渉の質量記録は、Fein *et al.* (2019) の 25 kDa から、Pedalino *et al.* (Nature 649, 866, 2026) の 170 kDa 超へ更新済み。arXiv 版（2025年7月）と Nature 版で題名が異なる。
- Horodecki–Oppenheim–Winter (2005) の Nature 掲載題名は "Partial quantum information"（"Quantum information can be negative" は arXiv 版）。
- Branciard (2013) も arXiv 版と PNAS 版で題名が異なる。
- Busch の「グリーソンの定理の簡単な証明」は PRL 掲載は2003年だが arXiv 投稿は1999年。
- Hardy (2001) は arXiv のみで、査読誌には掲載されていない。
- Spekkens の玩具理論は arXiv 版（2004年）と PRA 版（2007年）で題名が異なる。
- Brune *et al.* (1996) の平均光子数は、二次文献で 3.3 と約 10 の両方の記述があり、原論文での確認が必要。
- Preskill 講義ノートの URL は https://www.preskill.caltech.edu/ph219/ （旧 theory.caltech.edu のアドレスは証明書エラー）。第10章は2025年6月に更新されている。

### 8.5 2023年以降の主な進展（今回確認できたもの）

| 年 | 内容 | 文献 |
|---|---|---|
| 2023 | 16 μg の力学的振動子の猫状態 | Bild *et al.*, Science 380, 274 — https://arxiv.org/abs/2211.00449 |
| 2023 | バルク音響波共振器の巨視性の評価 | Schrinski *et al.*, Phys. Rev. Lett. 130, 133604 |
| 2023 | GPT の標準的総説 | Plávala, Phys. Rep. 1033, 1 — https://arxiv.org/abs/2103.07469 |
| 2024 | 力学的振動子による量子ビット | Yang *et al.*, Science 386, 783 — https://arxiv.org/abs/2406.07360 |
| 2024 | 原子の空間的重ね合わせを約1分保持 | Panda *et al.*, Nature 631, 515 — https://arxiv.org/abs/2301.13315 |
| 2024 | 浮揚ナノ粒子の波束の非局在化 | Rossi *et al.*, arXiv:2408.01264 — https://arxiv.org/abs/2408.01264 |
| 2025 | 質量と重力の量子的インターフェースの総説 | Bose *et al.*, Rev. Mod. Phys. 97, 015003 — https://arxiv.org/abs/2311.09218 |
| 2025 | 超伝導回路での量子ダーウィニズムの観測 | Zhu *et al.*, Sci. Adv. 11, eadx6857 — https://arxiv.org/abs/2504.00781 |
| 2025 | 実数量子論の反証への反論 | Hoffreumon & Woods, arXiv:2504.02808（PRL 受理） — https://arxiv.org/abs/2504.02808 |
| 2025 | ノーベル物理学賞：Clarke、Devoret、Martinis（電気回路における巨視的量子トンネル効果とエネルギー量子化） | https://en.wikipedia.org/wiki/List_of_Nobel_laureates_in_Physics |
| 2026 | 170 kDa 超（原子7000個超）のナトリウムクラスターの干渉、巨視性 $\mu=15.5$ | Pedalino *et al.*, Nature 649, 866 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/ |

### 8.6 未確認事項の一覧（引用前に原典確認が必要）

- 書誌が記憶のみ：von Neumann (1932)；Naimark (1940)；Holevo (1973)；Bennett–Brassard (1984) の原会議録；d'Espagnat の書籍；Kolmogorov (1933)；Heinosaari–Ziman、Holevo の書籍；Zurek の2025年の書籍；Gerlich *et al.* (2011)；Ghirardi–Rimini–Weber (1980)；Ballentine (1986)；Ciampini *et al.* (2018)、Chen *et al.* (2019)（量子ダーウィニズム実験）；実数量子論を棄却した2022年の実験論文；Masanes–Galley–Müller への Kent の批判。
- 数値が記憶のみ：Joos–Zeh (1985) の $\Lambda$ 表（表4-2）；Fein *et al.* (2019) の原子数・$\mu=14.1$・基線長；Kovachy *et al.* (2015) の 54 cm；Friedman *et al.* (2000) のクーパー対の数；Bose *et al.* (2017) 提案の必要パラメータ；Sinha *et al.* (2010) の精度；Schrinski *et al.* (2023) の $\mu$ の値；地上–衛星テレポーテーションの距離；Erhart *et al.* (2012) の巻・頁と実験パラメータ。
- 文言が記憶のみ：Hardy、Chiribella–D'Ariano–Perinotti、Masanes–Müller の各公理の正確な表現。
- 掲載誌未確認：Rossi *et al.* arXiv:2408.01264；Ozawa (2019) npj Quantum Inf. の arXiv 番号。
- 取得できなかった一次情報：nobelprize.org（403）、nature.com の本文（ログイン要求）。ノーベル賞の受賞理由は Wikipedia 経由。
