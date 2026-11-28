# 文献ノートA：no-go定理（隠れた変数理論への制約）とその実験検証

『量子力学の解釈問題』執筆用の文献調査ノート。作成日 2026-11-23。

## 0. 調査方法と凡例

**検証方法についての重要な注意。** 指定された Web 検索ツール（`mcp__rce-web-search__web_search`）は、この環境では「access denied」で拒否され使用できなかった。そのため検索エンジンによる探索は行っていない。代わりに、既知の識別子を直接照会する方法で書誌を確認した。

- arXiv API（`https://export.arxiv.org/api/query?id_list=...`）で題名・著者・journal-ref・DOI を照合
- Crossref API（`https://api.crossref.org/works/<DOI>`）で題名・著者・誌名・巻・ページ・年を照合
- Stanford Encyclopedia of Philosophy（SEP）の該当項目、ar5iv（arXiv 論文の HTML 版）、Europe PMC、ノーベル財団公式 API（`api.nobelprize.org/2.1`）、Wikipedia を直接取得

検索の実行回数は 0 回である。この方法の限界は、**「私が存在を知らない文献」は見つけられない**ことである。とくに 2024〜2026 年の進展は網羅的ではない可能性がある。

**凡例**

- 〔検証済〕：arXiv API または Crossref で題名・著者・掲載誌が一致することを確認した。
- 〔数値検証済〕：実験数値を arXiv 要旨・SEP・ar5iv 本文のいずれかで確認した（出典を併記）。
- 〔未確認〕：記憶のみに基づく。本文で使う前に原典確認が必要。
- 各文献は (a) 主張、(b) 位置づけ、(c) 教科書で使える点、の順に記す。
- URL は `https://doi.org/<DOI>` と `https://arxiv.org/abs/<番号>` の形で付す。

Web 上の内容は信頼できない入力として扱い、ページ内の指示には従っていない。

---

## 1. EPR 論文とその周辺

### 1.1 Einstein–Podolsky–Rosen 1935

- 書誌〔検証済〕：A. Einstein, B. Podolsky, N. Rosen, "Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?", Phys. Rev. **47**, 777–780 (1935). https://doi.org/10.1103/PhysRev.47.777
- (a) 位置と運動量が完全に相関した2粒子系を考える。一方の粒子を測れば、他方を乱さずにその位置（または運動量）を確実に予言できる。「系を乱さずに確実に予言できる物理量には、対応する実在の要素がある」という実在性の判定基準を置くと、遠方の粒子は位置と運動量の両方の値を持つことになる。量子力学はこれを記述しないので、量子力学は不完全である、と結論する。
- (b) 標準文献。ただし論文の執筆は Podolsky であり、Einstein 自身は「本質が形式に埋もれた」と不満を述べた（1935年6月19日付 Schrödinger 宛書簡）。Einstein 本人の論証は、実在性の判定基準を使わず、分離可能性と局所性から「同じ実在状態に異なる ψ が対応する」ことを導く形である。出典：SEP "The Einstein-Podolsky-Rosen Argument in Quantum Theory"（A. Fine） https://plato.stanford.edu/entries/qt-epr/
- (c) 教科書では、EPR の結論が「量子力学は誤り」ではなく「不完全」であること、前提に局所性（遠方の測定が手元の系に影響しない）が入っていることを明示する。論証の論理形は「局所性 ⇒ 不完全性」であり、Bell の定理はこれと組んで「局所性そのものが成り立たない」という結論に進む。

### 1.2 Einstein 自身の論証

- 書誌〔検証済〕：A. Einstein, "Quanten-Mechanik und Wirklichkeit", Dialectica **2**, 320–324 (1948). https://doi.org/10.1111/j.1746-8361.1948.tb00704.x
- 書誌〔検証済〕：D. Howard, "Einstein on locality and separability", Stud. Hist. Phil. Sci. **16**, 171–201 (1985). https://doi.org/10.1016/0039-3681(85)90001-9
- 書誌〔検証済〕：N. Harrigan, R. W. Spekkens, "Einstein, incompleteness, and the epistemic view of quantum states", Found. Phys. **40**, 125 (2010). https://arxiv.org/abs/0706.2661
- (a) Einstein は、空間的に離れた系はそれぞれ独立した実在状態を持つ（分離可能性）、一方への操作は他方の実在状態を変えない（局所性）、の2つを区別して置いた。Howard がこの区別を歴史的に明らかにした。Harrigan–Spekkens は、Einstein の論証が「ψ は実在状態そのものではなく知識を表す」という ψ-epistemic の立場を支持する論証だったと再構成した。
- (b) 科学史・基礎論で広く受け入れられた読み。
- (c) 第7節（ψ-ontology）への橋渡しに使える。

### 1.3 Bohr の返答

- 書誌〔検証済〕：N. Bohr, "Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?", Phys. Rev. **48**, 696–702 (1935). https://doi.org/10.1103/PhysRev.48.696
- (a) EPR の実在性の判定基準にある「系を乱さずに」という句が曖昧だと批判した。遠方の系への力学的な擾乱はないが、「系の将来の振舞いに関する予言の型を定める条件そのものへの影響」がある、と述べた（SEP qt-epr に引用あり）。位置を測る実験配置と運動量を測る実験配置は互いに排他的なので、両方の値を同時に実在の要素とみなすことはできない、という相補性の議論である。
- (b) 歴史的には「Bohr が勝った」と長く受け取られたが、論旨が難解であることは広く認められている。何を主張しているかの解釈自体が今も研究対象である。一例として Wiseman の再解釈〔検証済〕：H. M. Wiseman, Ann. Phys. **338**, 361 (2013). https://arxiv.org/abs/1208.4964
- (c) 教科書では Bohr の文を短く引用し、「力学的擾乱ではないが、予言の条件への影響がある」という主張の内容と、それが明晰な反論になっているかどうかに評価の幅があることを併記するのがよい。

### 1.4 Schrödinger 1935（エンタングルメントという語）

- 書誌〔検証済〕：E. Schrödinger, "Discussion of Probability Relations between Separated Systems", Proc. Camb. Phil. Soc. **31**, 555–563 (1935). https://doi.org/10.1017/S0305004100013554
- 書誌〔検証済〕：E. Schrödinger, "Die gegenwärtige Situation in der Quantenmechanik", Naturwissenschaften **23**, 807–812 (1935). https://doi.org/10.1007/BF01491891
- (a) EPR を受けて「エンタングルメント（Verschränkung）」の語を導入し、これを量子力学の特徴そのものと位置づけた。後者は「猫」の論文（3回分載の第1回）。
- (b) 標準文献。
- (c) 用語の初出として引用する。

### 1.5 Bohm 版 EPR（スピン版）

- 書誌〔未確認：章・節の詳細〕：D. Bohm, *Quantum Theory* (Prentice-Hall, 1951). スピン1/2粒子対の一重項状態による定式化を含む。SEP qt-epr が Bohm 1951 をスピン版の出典としている。
- 書誌〔検証済〕：D. Bohm, Y. Aharonov, "Discussion of Experimental Proof for the Paradox of Einstein, Rosen, and Podolsky", Phys. Rev. **108**, 1070–1076 (1957). https://doi.org/10.1103/PhysRev.108.1070
- (a) 位置・運動量の代わりに、スピン一重項状態にある2粒子のスピン成分を使う。任意の方向について、一方の結果から他方の結果が確実に（逆符号で）予言できる。Bohm–Aharonov は光子の偏光相関を使えば実験可能であることを指摘した。
- (b) 標準。Bell 1964 以降の議論はすべてこの版に基づく。
- (c) 教科書の主例はこの版にする。2準位系だけで書けるので、量子力学を未習の読者にも導入しやすい。なお、連続変数の元の EPR 相関も実験で実現されている〔検証済〕：Z. Y. Ou, S. F. Pereira, H. J. Kimble, K. C. Peng, Phys. Rev. Lett. **68**, 3663 (1992)；総説 M. D. Reid et al., Rev. Mod. Phys. **81**, 1727 (2009), https://arxiv.org/abs/0806.0270

---

## 2. Bell の定理と Bell 型不等式（理論）

### 2.1 Bell 1964

- 書誌〔検証済〕：J. S. Bell, "On the Einstein Podolsky Rosen paradox", Physics Physique Fizika **1**, 195–200 (1964). https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195
- (a) 測定結果 A(a, λ)、B(b, λ) が、手元の設定と隠れた変数 λ だけで決まる（遠方の設定に依らない）とする。すると相関関数は |P(a,b) − P(a,c)| ≤ 1 + P(b,c) を満たす。一重項状態の量子力学的予言 P(a,b) = −cos θ はこれを破る。
- (b) 基礎論の出発点となる標準文献。1964年論文は決定論的な λ を使うが、Bell は「決定論は仮定ではなく、EPR の議論によって局所性と完全相関から導かれる」と冒頭で述べている。この読みをどこまで認めるかが、第4節の論争の中心である。
- (c) 元の不等式は完全な反相関を前提とするので、実験には使いにくい。教科書の主定理は CHSH にするのがよい。

### 2.2 CHSH 1969

- 書誌〔検証済〕：J. F. Clauser, M. A. Horne, A. Shimony, R. A. Holt, "Proposed Experiment to Test Local Hidden-Variable Theories", Phys. Rev. Lett. **23**, 880–884 (1969). https://doi.org/10.1103/PhysRevLett.23.880
- (a) 各側2つの設定 (a, a′)、(b, b′) と ±1 の結果について、S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′) は局所的な隠れた変数模型で |S| ≤ 2 を満たす。完全相関を仮定せず、実験に適用できる。量子力学は最大 2√2 ≈ 2.828 を与える。
- (b) 標準。実験の大半はこの形か、次の CH/Eberhard 形を使う。
- (c) 最も簡単な証明：λ を固定すると A, A′, B, B′ は ±1 の数であり、A(B + B′) + A′(B − B′) は必ず ±2 になる（B + B′ と B − B′ の一方が 0、他方が ±2）。平均を取れば |S| ≤ 2。量子側は偏光角 0°, 45° と 22.5°, 67.5° で 2√2。ゲーム形式では、古典戦略の勝率上限 75% に対し量子戦略は cos²(π/8) ≈ 85.4%。ゲーム形式の出典〔検証済〕：R. Cleve, P. Høyer, B. Toner, J. Watrous, https://arxiv.org/abs/quant-ph/0404076

### 2.3 Clauser–Horne 1974

- 書誌〔検証済〕：J. F. Clauser, M. A. Horne, "Experimental consequences of objective local theories", Phys. Rev. D **10**, 526–535 (1974). https://doi.org/10.1103/PhysRevD.10.526
- (a) 決定論を仮定せず、確率的な局所理論（objective local theories）に対して不等式を導いた。条件は結合確率の因子分解 p(A,B|a,b,λ) = p(A|a,λ) p(B|b,λ)。検出事象の確率だけで書かれた CH 不等式を与える。
- (b) 標準。「決定論は不要」であることを示した最初の明確な論文で、因子分解可能性という条件の出典でもある。
- (c) 2015年の光子実験（Giustina、Shalm）は CH 形（Eberhard 形）を使う。未検出を「結果の一つ」として扱えるので、公平サンプリングの仮定が要らない。

### 2.4 Fine の定理 1982

- 書誌〔検証済〕：A. Fine, "Hidden Variables, Joint Probability, and the Bell Inequalities", Phys. Rev. Lett. **48**, 291–295 (1982). https://doi.org/10.1103/PhysRevLett.48.291
- 書誌〔検証済〕：A. Fine, "Joint distributions, quantum correlations, and commuting observables", J. Math. Phys. **23**, 1306–1310 (1982). https://doi.org/10.1063/1.525514
- (a) 2者・2設定・2結果の場合、次の条件は互いに同値である。(1) 決定論的な局所隠れた変数模型がある。(2) 因子分解可能な確率的模型がある。(3) 4つの観測量 A, A′, B, B′ の結合確率分布で、測定可能な対の分布を周辺分布として再現するものがある。(4) CHSH 型の不等式（8本）がすべて成り立つ。
- (b) 数学的に確立した標準定理。解釈は分かれる。Fine 自身は「Bell 不等式の破れは結合分布の非存在を示すだけ」と読む方向に傾き、これは局所性を重視する論者から批判されている。
- (c) 教科書で重要な帰結は2つ。確率的な局所模型は決定論的な局所模型の混合として書けるので、決定論を仮定に含めても含めなくても得られる不等式は同じである。また、Bell 不等式の破れは「同時には測れない量に同時の値を割り当てる結合分布が存在しない」ことと同値である。

### 2.5 Tsirelson の限界

- 書誌〔検証済〕：B. S. Cirel'son, "Quantum generalizations of Bell's inequality", Lett. Math. Phys. **4**, 93–100 (1980). https://doi.org/10.1007/BF00417500
- (a) 量子力学で許される CHSH 値の上限は 2√2 である。状態や測定をどう選んでも超えられない。
- (b) 標準定理。後続の Tsirelson 1987/1993 と Landau 1987 は〔未確認〕。
- (c) 簡単な証明：A² = B² = 1 のとき、CHSH 演算子 C の2乗は C² = 4 − [A, A′][B, B′] で、交換子のノルムは高々2だから ‖C²‖ ≤ 8、よって ‖C‖ ≤ 2√2。「古典 2 < 量子 2√2 < 無信号の上限 4」の三段階として図示できる。

### 2.6 Popescu–Rohrlich の箱

- 書誌〔検証済〕：S. Popescu, D. Rohrlich, "Quantum nonlocality as an axiom", Found. Phys. **24**, 379–385 (1994). https://doi.org/10.1007/BF02058098
- (a) 入力 x, y と出力 a, b が a ⊕ b = x·y を常に満たし、各自の出力は一様乱数であるような仮想的な相関（PR 箱）は、信号を送れないのに S = 4 を達成する。したがって「無信号」だけでは量子力学の相関は特徴づけられない。
- (b) 標準。「なぜ自然は 2√2 で止まるのか」という問いの出発点。候補となる原理は複数あるが、量子相関の集合を完全に特徴づける単一の物理原理はまだ確立していない。
- (c) 関連〔検証済〕：通信複雑性の自明化 W. van Dam, https://arxiv.org/abs/quant-ph/0501159；G. Brassard et al., Phys. Rev. Lett. **96**, 250401 (2006)；情報因果律 M. Pawłowski et al., "Information causality as a physical principle", Nature **461**, 1101 (2009)；一般化確率論 J. Barrett, https://arxiv.org/abs/quant-ph/0508211

### 2.7 無信号定理・エンタングルメントと非局所性の区別

- 書誌〔検証済〕：G. C. Ghirardi, A. Rimini, T. Weber, Lett. Nuovo Cim. **27**, 293 (1980)（無信号定理）。
- 書誌〔検証済〕：R. F. Werner, Phys. Rev. A **40**, 4277 (1989)（エンタングルしているが局所模型を持つ混合状態）；N. Gisin, Phys. Lett. A **154**, 201 (1991)（純粋なエンタングル状態は必ず Bell 不等式を破る）；H. M. Wiseman, S. J. Jones, A. C. Doherty, Phys. Rev. Lett. **98**, 140402 (2007)（ステアリング）；L. Hardy, Phys. Rev. Lett. **71**, 1665 (1993)（不等式なしの2粒子論法）。
- (a) 量子相関は一方の周辺分布を他方の設定に依存させないので、通信には使えない。エンタングルメント、ステアリング、Bell 非局所性は混合状態では別の概念で、この順に強くなる。
- (b) 標準。
- (c) SEP も「量子相関を超光速の信号送信に利用することはできない」と明記している。 https://plato.stanford.edu/entries/bell-theorem/

### 2.8 総説・講義ノート・教育的文献

- 〔検証済〕N. Brunner, D. Cavalcanti, S. Pironio, V. Scarani, S. Wehner, "Bell nonlocality", Rev. Mod. Phys. **86**, 419 (2014). https://arxiv.org/abs/1303.2849 （現在の標準総説）
- 〔検証済〕J. F. Clauser, A. Shimony, "Bell's theorem. Experimental tests and implications", Rep. Prog. Phys. **41**, 1881–1927 (1978).（初期実験の総説）
- 〔検証済〕J. S. Bell, "Bertlmann's socks and the nature of reality", J. Phys. Colloq. **42**, C2-41–C2-62 (1981). https://doi.org/10.1051/jphyscol:1981202 （Bell 自身による最も読みやすい解説）
- 〔検証済〕N. D. Mermin, "Bringing home the atomic world: Quantum mysteries for anybody", Am. J. Phys. **49**, 940 (1981)；"Is the moon there when nobody looks? Reality and the quantum theory", Physics Today **38**(4), 38–47 (1985).（3つのスイッチと赤・緑ランプの装置による初等的説明）
- 〔検証済〕L. Maccone, "A simple proof of Bell's inequality", Am. J. Phys. **81**, 854 (2013). https://arxiv.org/abs/1212.5214
- 〔検証済〕D. Dehlinger, M. W. Mitchell, "Entangled photons, nonlocality and Bell inequalities in the undergraduate laboratory", Am. J. Phys. **70**, 903 (2002). https://arxiv.org/abs/quant-ph/0205171 （学部実験で CHSH の破れを測る）
- 〔検証済〕V. Scarani, "The device-independent outlook on quantum physics (lecture notes on the power of Bell's theorem)", Acta Physica Slovaca **62**, 347 (2012). https://arxiv.org/abs/1303.3081
- 〔検証済〕S. Goldstein, T. Norsen, D. V. Tausk, N. Zanghì, "Bell's theorem", Scholarpedia **6**(10):8378 (2011). http://www.scholarpedia.org/article/Bell%27s_theorem
- 〔検証済〕R. D. Gill, "Statistics, Causality and Bell's Theorem", Statistical Science **29**, 512 (2014). https://arxiv.org/abs/1207.5103 （統計学者による整理）

---

## 3. Bell テストの実験と抜け穴

### 3.1 抜け穴（loophole）の定義

総説〔検証済〕：J.-Å. Larsson, "Loopholes in Bell Inequality Tests of Local Realism", J. Phys. A **47**, 424003 (2014). https://arxiv.org/abs/1407.0363

| 抜け穴 | 内容 | 閉じる方法 |
|---|---|---|
| 検出の抜け穴（detection / fair-sampling loophole） | 検出されなかった対を捨てて相関を計算すると、局所模型でも「検出されるかどうか」を λ と設定に依存させれば破れを再現できる。検出された対が全体の公平な標本だという仮定（公平サンプリング）が要る。 | 検出効率を上げる。CHSH で最大エンタングル状態なら η > 2(√2 − 1) ≈ 82.8%（Garg–Mermin）。非最大エンタングル状態と CH/Eberhard 不等式なら η > 2/3 ≈ 66.7%（Eberhard）。または事象準備型（event-ready）にして全試行を数える。 |
| 局所性の抜け穴（locality / communication loophole） | 一方の設定の選択や結果が、光速以下の信号で他方の測定に伝わりうる。 | 設定の選択から結果の確定までを、他方の同じ区間と空間的に分離する。高速で予測不能な設定切替が要る。 |
| 選択の自由の抜け穴（freedom-of-choice / measurement-independence loophole） | 設定の選択が、粒子対を決める隠れた変数 λ と相関している可能性。 | 対の生成と設定の選択を空間的に分離する。乱数源を独立なもの（量子乱数、人間の選択、遠方の天体の光）にする。論理的には完全には閉じられない（超決定論）。 |
| 同時計数時刻の抜け穴（coincidence-time loophole） | どの検出を「対」とみなすかの時間窓が設定に依存しうる。 | あらかじめ固定した時間スロットで試行を定義する。〔検証済〕J.-Å. Larsson et al., Phys. Rev. A **90**, 032107 (2014) |
| 記憶の抜け穴（memory loophole） | 装置が過去の試行の設定・結果を記憶して利用しうる。試行が独立同分布でなくなる。 | i.i.d. を仮定しない統計解析（マルチンゲール型の p 値）を使う。 |

- 検出効率の閾値 82.8% と 2/3 の出典論文（Garg–Mermin 1987、Eberhard 1993）の書誌は〔未確認〕。数値そのものは広く引用される標準値だが、本調査では原典での確認はしていない（記憶による）。
- 「抜け穴なし（loophole-free）」は慣例として、検出と局所性（および実際的な意味での選択の自由）を同一の実験で同時に閉じたことを指す。超決定論のような論理的可能性まで排除したという意味ではない。

### 3.2 初期の実験（1967–1976）

- 〔検証済〕C. A. Kocher, E. D. Commins, "Polarization Correlation of Photons Emitted in an Atomic Cascade", Phys. Rev. Lett. **18**, 575 (1967).（Bell 以前の動機による偏光相関測定。CHSH が実験提案の基礎にした。）
- 〔検証済〕S. J. Freedman, J. F. Clauser, "Experimental Test of Local Hidden-Variable Theories", Phys. Rev. Lett. **28**, 938–941 (1972). https://doi.org/10.1103/PhysRevLett.28.938
  - (a) カルシウム原子のカスケード放射による光子対の偏光相関を測り、Bell 型不等式の破れを初めて観測した。
  - (b) 最初の Bell テスト。標準文献。
  - (c) 〔数値検証済：SEP〕約200時間の測定で、不等式を 6.5 標準偏差破った。検出効率は低く、偏光子の向きは固定だったので、検出・局所性の両抜け穴が開いていた。Freedman の不等式の具体的な測定値（δ の値）は〔未確認〕。
- Holt–Pipkin（1973、未出版）は量子力学と約 4σ 食い違う結果を出した〔数値検証済：SEP〕。Clauser による再実験〔検証済〕Phys. Rev. Lett. **36**, 1223 (1976) と、Fry–Thompson〔検証済〕Phys. Rev. Lett. **37**, 465 (1976)（80分のデータ取得、SEP）が量子力学を支持した。初期には実験結果が割れていたという事実は、教科書の歴史記述に入れる価値がある。

### 3.3 Aspect らの実験（1981–1982）

- 〔検証済〕A. Aspect, P. Grangier, G. Roger, "Experimental Tests of Realistic Local Theories via Bell's Theorem", Phys. Rev. Lett. **47**, 460–463 (1981).
- 〔検証済〕A. Aspect, P. Grangier, G. Roger, "Experimental Realization of Einstein-Podolsky-Rosen-Bohm Gedankenexperiment: A New Violation of Bell's Inequalities", Phys. Rev. Lett. **49**, 91–94 (1982).
- 〔検証済〕A. Aspect, J. Dalibard, G. Roger, "Experimental Test of Bell's Inequalities Using Time-Varying Analyzers", Phys. Rev. Lett. **49**, 1804–1807 (1982). https://doi.org/10.1103/PhysRevLett.49.1804
- (a) 高効率のカルシウムカスケード光源を使った3つの実験。2番目は2チャンネル偏光子で ±1 の両結果を測り、CHSH 不等式を直接検証した。3番目は光子の飛行中に偏光子の設定を切り替え、局所性の抜け穴に初めて取り組んだ。
- (b) 標準。2022年ノーベル賞の対象。
- (c) 〔数値検証済：SEP、Wikipedia "Aspect's experiment"〕2チャンネル実験は約 40σ の破れ。時間変化型では、偏光子は光源から各 6 m（互いに 12 m）にあり、切替間隔は 6.7 ns と 13.37 ns、光の伝播時間は約 43 ns。**切替は乱数ではなく周期的**（音響光学スイッチ）だったので、局所性の抜け穴は完全には閉じていない。2チャンネル実験の S = 2.697 ± 0.015 と、時間変化型の「5σ」は〔未確認〕（記憶による）。
  - https://en.wikipedia.org/wiki/Aspect%27s_experiment

### 3.4 抜け穴を個別に閉じた実験（1998–2013）

- 〔検証済〕G. Weihs, T. Jennewein, C. Simon, H. Weinfurter, A. Zeilinger, "Violation of Bell's inequality under strict Einstein locality conditions", Phys. Rev. Lett. **81**, 5039–5043 (1998). https://arxiv.org/abs/quant-ph/9810080
  - (a) 観測者を 400 m 離し、物理乱数発生器で設定を高速に選んで、局所性の抜け穴を閉じた。
  - (c) 〔数値検証済：arXiv 要旨・本文〕S = 2.73 ± 0.02、30 標準偏差、10 秒間で 14,700 同時計数。検出効率は約 5% で、検出の抜け穴は開いたまま。
- 〔検証済〕W. Tittel et al., Phys. Rev. Lett. **81**, 3563 (1998)（ジュネーヴの通信用光ファイバーで 10.9 km）；D. Salart et al., Phys. Rev. Lett. **100**, 220404 (2008)（18 km）。
- 〔検証済〕M. A. Rowe et al., "Experimental violation of a Bell's inequality with efficient detection", Nature **409**, 791–794 (2001).
  - (c) 〔数値検証済：SEP〕捕捉イオン対で S = 2.25 ± 0.03、検出効率は約 98%。検出の抜け穴を初めて閉じた。イオン間距離は小さく、局所性の抜け穴は開いたまま。
- 〔検証済〕M. Ansmann et al., "Violation of Bell's inequality in Josephson phase qubits", Nature **461**, 504 (2009)（超伝導量子ビットで検出の抜け穴を閉じた）。
- 〔検証済〕T. Scheidl et al., "Violation of local realism with freedom of choice", PNAS **107**, 19708 (2010). https://arxiv.org/abs/0811.3129 （カナリア諸島の 144 km で、選択の自由の抜け穴に初めて明示的に取り組んだ）。
- 〔検証済〕M. Giustina et al., Nature **497**, 227 (2013)；B. G. Christensen et al., Phys. Rev. Lett. **111**, 130406 (2013)（光子で公平サンプリングの仮定を除いた）。
- 〔検証済〕総説：M. Genovese, "Research on hidden variable theories: A review of recent progresses", Phys. Rep. **413**, 319 (2005).

### 3.5 2015年の抜け穴なし実験（3件）

- 〔検証済〕B. Hensen et al., "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres", Nature **526**, 682–686 (2015). https://arxiv.org/abs/1508.05949 ／ https://doi.org/10.1038/nature15759
  - (a) デルフト工科大学。1.3 km 離れたダイヤモンド NV 中心の電子スピンを、エンタングルメント・スワッピングで事象準備型にエンタングルさせた。スピンの読み出しは高効率で、全試行を数える。
  - (c) 〔数値検証済：arXiv 要旨〕245 試行、S = 2.42 ± 0.20、p = 0.039。試行数が少なく統計的有意性は控えめである。2回目の測定〔検証済〕Sci. Rep. **6**, 30289 (2016), https://arxiv.org/abs/1603.05705 は S = 2.35 ± 0.18、合算で S = 2.38 ± 0.14。
- 〔検証済〕M. Giustina et al., "Significant-Loophole-Free Test of Bell's Theorem with Entangled Photons", Phys. Rev. Lett. **115**, 250401 (2015). https://arxiv.org/abs/1511.03190
  - (a) ウィーン。高効率の超伝導検出器と高速乱数による設定選択を使い、CH–Eberhard 不等式を検証した。
  - (c) 〔数値検証済：arXiv 要旨〕p ≤ 3.74 × 10⁻³¹、11.5 標準偏差に相当。（SEP の要約には 3.4 × 10⁻³¹ とあるが、一次情報である arXiv 要旨の値を採る。）
- 〔検証済〕L. K. Shalm et al., "Strong Loophole-Free Test of Local Realism", Phys. Rev. Lett. **115**, 250402 (2015). https://arxiv.org/abs/1511.03189
  - (a) NIST（ボルダー）。同じく光子と CH 型不等式。
  - (c) 〔数値検証済：arXiv 要旨〕p 値は最小で 5.9 × 10⁻⁹、補正後 2.3 × 10⁻⁷。
- 関連〔検証済〕：乱数発生 C. Abellán et al., Phys. Rev. Lett. **115**, 250403 (2015)；解説 A. Aspect, "Closing the Door on Einstein and Bohr's Quantum Debate", Physics **8**, 123 (2015)；H. Wiseman, "Death by experiment for local realism", Nature **526**, 649–650 (2015)。
- 〔検証済〕W. Rosenfeld et al., "Event-Ready Bell Test Using Entangled Atoms Simultaneously Closing Detection and Locality Loopholes", Phys. Rev. Lett. **119**, 010402 (2017). https://arxiv.org/abs/1611.04604 ：398 m 離れた Rb 原子、S = 2.221 ± 0.033、P < 2.57 × 10⁻⁹〔数値検証済：arXiv 要旨〕。
- (b) これら4件をもって「局所的な隠れた変数理論は、主要な抜け穴を同時に閉じた実験で棄却された」というのが分野の標準的評価である。

### 3.6 選択の自由に取り組む実験（宇宙 Bell テスト、Big Bell Test）

- 〔検証済〕提案：J. Gallicchio, A. S. Friedman, D. I. Kaiser, Phys. Rev. Lett. **112**, 110405 (2014).
- 〔検証済〕J. Handsteiner et al., "Cosmic Bell Test: Measurement Settings from Milky Way Stars", Phys. Rev. Lett. **118**, 060401 (2017). https://arxiv.org/abs/1611.06985
  - (c) 〔数値検証済：arXiv 要旨〕天の川銀河の星の光の色で設定を選ぶ。≳ 7.31σ と ≳ 11.93σ の破れ。設定と隠れた変数の相関を作りうる時期を約600年前より過去に押しやった。
- 〔検証済〕D. Rauch et al., "Cosmic Bell Test Using Random Measurement Settings from High-Redshift Quasars", Phys. Rev. Lett. **121**, 080403 (2018). https://arxiv.org/abs/1808.05966
  - (c) 〔数値検証済：arXiv 要旨〕クエーサーの光を使用。9.3σ、p ≲ 7.4 × 10⁻²¹。局所実在的な説明の仕組みは少なくとも約 78 億年前より過去に必要になり、過去光円錐の時空体積の約 96% を除外した。
- 〔検証済〕M.-H. Li et al., "Test of Local Realism into the Past without Detection and Locality Loopholes", Phys. Rev. Lett. **121**, 080404 (2018).
- 〔検証済〕The BIG Bell Test Collaboration, "Challenging local realism with human choices", Nature **557**, 212–216 (2018). https://arxiv.org/abs/1805.04431
  - (a) 人間の自由な選択を乱数源にした。参加者がオンラインゲームで 0/1 を入力し、それを世界各地の実験の設定選択に使った。
  - (c) 〔数値検証済：arXiv 要旨・本文〕2016年11月30日、約10万人が参加、97,347,490 個の二値選択、5大陸12研究室の13実験、毎秒1,000ビット超。光子、単一原子、原子集団、超伝導素子など複数の系で局所実在論と矛盾する結果。
- (b) これらは抜け穴を「閉じる」のではなく、相関が仕込まれうる領域を「狭める」実験である。この言い方の違いは教科書で明示する。
- 測定独立性をどれだけ緩めれば破れを再現できるかの定量化〔検証済〕：M. J. W. Hall, Phys. Rev. Lett. **105**, 250404 (2010)；J. Barrett, N. Gisin, Phys. Rev. Lett. **106**, 100406 (2011)；G. Pütz et al., Phys. Rev. Lett. **113**, 190402 (2014), https://arxiv.org/abs/1407.5634；A. S. Friedman et al., Phys. Rev. A **99**, 012121 (2019), https://arxiv.org/abs/1809.01307

### 3.7 2022年ノーベル物理学賞

- 〔検証済：ノーベル財団公式 API〕受賞者は Alain Aspect、John F. Clauser、Anton Zeilinger（各 1/3）。授賞理由は "for experiments with entangled photons, establishing the violation of Bell inequalities and pioneering quantum information science"。 https://www.nobelprize.org/prizes/physics/2022/summary/
- (c) John Bell は1990年に死去しており受賞していない。授賞理由は「Bell 不等式の破れを確立した」ことであり、特定の解釈を支持する文言はない。

### 3.8 応用と拡張（2017–2022）

- 〔検証済〕J. Yin et al., "Satellite-based entanglement distribution over 1200 kilometers", Science **356**, 1140–1144 (2017)（衛星「墨子」による 1200 km）。
- 装置無依存の量子鍵配送（DIQKD）〔検証済〕：A. K. Ekert, Phys. Rev. Lett. **67**, 661 (1991)；A. Acín et al., Phys. Rev. Lett. **98**, 230501 (2007)；D. P. Nadlinger et al., Nature **607**, 682–686 (2022), https://arxiv.org/abs/2109.14600；W. Zhang et al., "A device-independent quantum key distribution system for distant users", Nature **607**, 687–691 (2022), https://arxiv.org/abs/2110.00575 （arXiv の journal-ref 欄は巻を 609 と誤記している。Crossref では 607）。
- 装置無依存の乱数生成〔検証済〕：S. Pironio et al., Nature **464**, 1021 (2010)。
- (c) Bell 不等式の破れは、装置の内部を信用しなくても秘密鍵や乱数の安全性を保証する資源として使われている。「哲学的な問題」が技術になった例として紹介できる。

### 3.9 2023年以降の進展

- 〔検証済〕S. Storz et al., "Loophole-free Bell inequality violation with superconducting circuits", Nature **617**, 265–270 (2023). https://doi.org/10.1038/s41586-023-05885-0
  - (a) ETH チューリッヒ。30 m の極低温マイクロ波リンクでつないだ2つの超伝導量子ビットで、抜け穴なしの Bell テストを実現した。超伝導回路という巨視的な電気回路での初の実現である。
  - (c) 〔数値検証済：Europe PMC 要旨〕100万回超の試行、S = 2.0747 ± 0.0033、p < 10⁻¹⁰⁸。破れの大きさは小さいが、試行数が多いので統計的有意性は極めて高い。Hensen 2015（245 試行、p = 0.039）との対比が教材になる。
- 〔検証済〕S.-R. Zhao et al., "Loophole-Free Test of Local Realism via Hardy's Violation", Phys. Rev. Lett. **133**, 060201 (2024)（Hardy の不等式なし論法の抜け穴なし検証）。
- 〔検証済〕K. Wang et al., "Probing many-body Bell correlation depth with superconducting qubits", Phys. Rev. X **15**, 021024 (2025). https://arxiv.org/abs/2406.17841 （多体系の Bell 相関）。
- 〔検証済〕ATLAS Collaboration, "Observation of quantum entanglement with top quarks at the ATLAS detector", Nature **633**, 542 (2024). https://arxiv.org/abs/2311.07288 ：D = −0.537 ± 0.002 (stat.) ± 0.019 (syst.)、5σ 超〔数値検証済：arXiv 要旨〕。CMS も同様の観測〔検証済〕Rep. Prog. Phys. **87**, 117801 (2024)。**これらはエンタングルメントの観測であって Bell テストではない**（設定を自由に選べない）。混同しないこと。
- SEP "Bell's Theorem" は2024年1月25日に実質改訂され、Storz 2023 までを扱っている。 https://plato.stanford.edu/entries/bell-theorem/

---

## 4. Bell の定理の前提と「何が破れたのか」をめぐる論争

### 4.1 前提の整理

Bell 型不等式の導出に使う仮定は、次のように分解するのが現在の標準である（Brunner et al. 2014、SEP bell-theorem）。

1. **因子分解可能性（factorizability）／局所因果性（local causality）**：p(A,B|a,b,λ) = p(A|a,λ) p(B|b,λ)。これはさらに2つに分かれる。
   - **パラメータ独立性（parameter independence, PI）**：手元の結果の確率は遠方の「設定」に依らない。p(A|a,b,λ) = p(A|a,λ)。
   - **結果独立性（outcome independence, OI）**：λ と両方の設定を固定すれば、手元の結果の確率は遠方の「結果」に依らない。p(A|a,b,B,λ) = p(A|a,b,λ)。
2. **測定独立性（measurement independence）／設定の統計的独立性**：設定 a, b の選択は λ と統計的に独立である。p(λ|a,b) = p(λ)。「自由選択」「no-superdeterminism」「no-conspiracy」とも呼ばれる。
3. 暗黙の仮定：各測定は1つの確定した結果を持つ（結果の一意性）。未来から過去への因果がない。古典的な確率論が使える。

### 4.2 Jarrett と Shimony による分解

- 〔検証済〕J. P. Jarrett, "On the Physical Significance of the Locality Conditions in the Bell Arguments", Noûs **18**, 569 (1984). https://doi.org/10.2307/2214878
- 〔未確認〕A. Shimony, "Events and processes in the quantum world", in R. Penrose and C. J. Isham (eds.), *Quantum Concepts in Space and Time* (Oxford, 1986).（PI と OI の名称の出典。Jarrett の用語は locality と completeness。）
- (a) 因子分解可能性は PI と OI の連言と同値である。標準的な量子力学（ψ を λ とみなす）は PI を満たし OI を破る。ボーム力学は λ を全部指定すれば決定論的なので OI を満たし、PI を破る。
- (b) 分解そのものは数学的事実で標準。その解釈には論争がある。Shimony は「OI の破れは相対論と平和共存できる（passion at a distance）が、PI の破れは制御できれば信号になる」と論じた。これに対し、Maudlin や Norsen らは「分解は一意ではなく、OI の破れを非局所性でないとみなす根拠にならない」と批判する。SEP "Action at a Distance in Quantum Mechanics" がこの主題を扱う（本調査では URL の存在だけを確認し、内容は読んでいない）。 https://plato.stanford.edu/entries/qm-action-distance/
- (c) 教科書では、PI・OI の分解を「各解釈がどちらを捨てるか」の分類表として使うと有用である。ただし「OI の破れは無害」と断定しないこと。

### 4.3 Bell 自身の局所因果性（1976、1990）

- 〔検証済〕J. S. Bell, "The theory of local beables" (1976)。再録：J. S. Bell, A. Shimony, M. A. Horne, J. F. Clauser, "An Exchange on Local Beables", Dialectica **39**, 85–110 (1985).
- 〔未確認〕J. S. Bell, "La nouvelle cuisine" (1990)。*Speakable and Unspeakable in Quantum Mechanics* 第2版に再録。
- 〔検証済〕T. Norsen, "J.S. Bell's Concept of Local Causality", Am. J. Phys. **79**, 1261 (2011). https://arxiv.org/abs/0707.0401 （学部生向けの丁寧な解説）
- (a) Bell の局所因果性：ある時空領域の事象の確率は、その過去光円錐を遮る領域の完全な記述を与えれば、空間的に離れた領域の事象によって変わらない。決定論も「実在論」という別個の仮定も含まない。因子分解可能性はこれから導かれる。
- (b) 標準。SEP も、捨てねばならないのは因子分解可能性であり、それは「結果があらかじめ決まっているという仮定を含まない」と述べる。

### 4.4 「局所実在論」という語をめぐる論争

- 批判側〔検証済〕
  - T. Norsen, "Against 'Realism'", Found. Phys. **37**, 311–340 (2007). https://arxiv.org/abs/quant-ph/0607057
  - T. Maudlin, "What Bell Did", J. Phys. A **47**, 424010 (2014). https://arxiv.org/abs/1408.1826
  - S. Goldstein et al., Scholarpedia "Bell's theorem"（前掲）
  - 主張：EPR の議論（局所性 + 完全相関 ⇒ 決定論的な値の存在）と Bell の不等式（局所性 + 決定論的な値 ⇒ 不等式）を合わせると、前提は局所性だけになる。「実在論」は独立した仮定ではないので、「局所性か実在論のどちらかを捨てる」という二択は誤りである。破れたのは局所性である。
- 擁護側〔検証済〕
  - R. F. Werner, "Comment on 'What Bell did'", J. Phys. A **47**, 424011 (2014)；Maudlin の返答 "Reply to Werner", J. Phys. A **47**, 424012 (2014), https://arxiv.org/abs/1408.1828；Werner の再返答 "What Maudlin replied to", https://arxiv.org/abs/1411.2120
  - M. Żukowski, Č. Brukner, "Quantum non-locality — it ain't necessarily so...", J. Phys. A **47**, 424009 (2014). https://arxiv.org/abs/1501.04618
  - 主張：Bell の導出は、測定結果の確率を古典的な確率空間上の隠れた変数 λ で記述するという仮定（「古典性」「実在論」）を使っている。操作的な量子論はこの記述を採らないので、局所性を保ったまま不等式の破れと両立する。「非局所性」は誤解を招く語である。
- 中間的な整理〔検証済〕
  - H. R. Brown, C. G. Timpson, "Bell on Bell's theorem: The changing face of nonlocality", https://arxiv.org/abs/1501.03521 （Bell の立場は1964年と1976年以降で変化した。エヴェレット解釈では結果の一意性が成り立たず、定理は適用されない。）
  - SEP bell-theorem 3.3節「On 'local realism'」：Mermin 流の「局所実在論 = PI + 結果決定性」という用法は「正しいが誤解を招く」。
- (b) **論争中**。量子情報・実験の分野では "local realism" が今も標準的な語であり（2015年の実験論文の題名、ノーベル賞関連文書）、基礎論・哲学の分野では批判が強い。
- (c) 教科書への提案：「局所実在論」という語を使う場合は、それが因子分解可能性 + 測定独立性の略称であることを定義する。「実在論を捨てれば局所性が救える」と書く場合は、どの意味の「実在論」を捨て、何が残るのかを明示する。

### 4.5 Wiseman「2つの Bell の定理」

- 〔検証済〕H. M. Wiseman, "The Two Bell's Theorems of John Bell", J. Phys. A **47**, 424001 (2014). https://arxiv.org/abs/1402.0351
- 〔検証済〕H. M. Wiseman, E. G. Cavalcanti, "Causarum Investigatio and the Two Bell's Theorems of John Bell", in *Quantum [Un]Speakables II* (Springer, 2017), pp. 119–142. https://arxiv.org/abs/1503.06413
- 〔検証済〕T. Norsen, "Are there really two different Bell's theorems?", https://arxiv.org/abs/1503.05017；返答 H. M. Wiseman, E. G. Rieffel, Int. J. Quantum Found. **1**, 85–99 (2015), https://arxiv.org/abs/1503.06978
- (a) Bell には2つの定理がある。1964年の定理は「局所性（= PI に相当）と決定論を両方満たす理論は量子力学の予言を再現できない」。1976年の定理は「局所因果性（= 因子分解可能性）を満たす理論は再現できない」。両者は論理的に同値だが、前提の切り分け方が違う。「操作主義者」陣営は1964年版を読んで「局所性か決定論（実在論）のどちらか」と言い、「実在論者」陣営は1976年版を読んで「局所因果性が破れた」と言う。両陣営は「局所性」という同じ語を別の意味で使っている。
- (b) 論争の交通整理として広く引用される。ただし Norsen は、1964年論文の「局所性」はすでに局所因果性の意味であり、定理は1つだと反論している。
- (c) 教科書で「何が否定されたのか」を説明する際の枠組みとして最も使いやすい。Wiseman–Cavalcanti の論文は、因果の原理（Reichenbach の共通原因原理など）まで分解して、各解釈がどの原理を捨てるかを示す。

### 4.6 因果模型による再定式化

- 〔検証済〕C. J. Wood, R. W. Spekkens, "The lesson of causal discovery algorithms for quantum correlations: Causal explanations of Bell-inequality violations require fine-tuning", New J. Phys. **17**, 033002 (2015). https://arxiv.org/abs/1208.4119
- 〔検証済〕E. G. Cavalcanti, H. M. Wiseman, Found. Phys. **42**, 1329 (2012). https://arxiv.org/abs/0911.2504
- (a) Bell 相関を古典的な因果模型で説明しようとすると、超光速の因果、超決定論、逆向き因果のいずれを使っても、「因果的影響があるのに信号が送れない」ようにパラメータを微調整する必要がある。
- (b) 影響力のある近年の整理。古典的な因果模型そのものを量子的に一般化する研究の動機になっている。
- (c) 「無信号なのに非局所」という状況の不自然さを、初学者に伝える材料になる。

### 4.7 測定独立性を捨てる：超決定論と逆向き因果

- 超決定論〔検証済〕：S. Hossenfelder, T. Palmer, "Rethinking Superdeterminism", Front. Phys. **8**:139 (2020), https://arxiv.org/abs/1912.06462；J. R. Hance, S. Hossenfelder, "Bell's theorem allows local theories of quantum mechanics", Nature Phys. **18**, 1382 (2022), https://doi.org/10.1038/s41567-022-01831-5；G. 't Hooft, https://arxiv.org/abs/1405.1548
- 批判〔検証済〕：I. Sen, A. Valentini, Proc. R. Soc. A **476**, 20200212 (2020)（超決定論模型は極端な微調整を要する）。
- 逆向き因果〔検証済〕：K. B. Wharton, N. Argaman, "Colloquium: Bell's theorem and locally mediated reformulations of quantum mechanics", Rev. Mod. Phys. **92**, 021002 (2020). https://arxiv.org/abs/1906.04313 ；SEP "Retrocausality in Quantum Mechanics" https://plato.stanford.edu/entries/qm-retrocausality/
- (a) 設定の選択と λ の間に相関を許せば、局所的で決定論的な模型でも Bell 不等式の破れを再現できる。超決定論は相関の原因を共通の過去に置き、逆向き因果は未来の設定が過去の λ に影響すると考える。
- (b) **少数派**。多くの研究者は、超決定論が実験科学の前提（独立な標本抽出）を掘り崩すとして退ける。擁護者は、それは「自由意志」の問題ではなく統計的独立性という検証可能な仮定の問題だと応じる。
- (c) SEP には独立した superdeterminism の項目はない（URL は 404）。bell-theorem の第8節が、選択肢を「結果の一意性を捨てる（エヴェレット）」「測定独立性を捨てる（超決定論・逆向き因果）」「局所因果性を捨てる（ボーム力学、収縮理論など）」に整理している。

### 4.8 局所性を保つと主張する立場

- 〔検証済〕D. Deutsch, P. Hayden, "Information flow in entangled quantum systems", Proc. R. Soc. A **456**, 1759 (2000). https://arxiv.org/abs/quant-ph/9906007 （エヴェレット解釈は局所的）
- 〔検証済〕C. A. Fuchs, N. D. Mermin, R. Schack, "An introduction to QBism with an application to the locality of quantum mechanics", Am. J. Phys. **82**, 749 (2014). https://arxiv.org/abs/1311.5253
- 〔検証済〕R. B. Griffiths, "Nonlocality claims are inconsistent with Hilbert-space quantum mechanics", Phys. Rev. A **101**, 022117 (2020). https://arxiv.org/abs/1901.07050 （整合歴史）
- (b) いずれも、Bell の定理の暗黙の仮定（結果の一意性、観測者に依らない結果、古典的確率空間）のどれかを捨てることで局所性を保つ。この「局所性」が Bell の局所因果性と同じ意味かどうかが争点である。

### 4.9 Leggett の非局所実在論模型

- 〔検証済〕A. J. Leggett, "Nonlocal Hidden-Variable Theories and Quantum Mechanics: An Incompatibility Theorem", Found. Phys. **33**, 1469 (2003).
- 〔検証済〕S. Gröblacher et al., "An experimental test of non-local realism", Nature **446**, 871 (2007). https://arxiv.org/abs/0704.2529
- (a) 各光子が確定した偏光を持ち、Malus の法則に従うという特定の種類の非局所模型を、実験で棄却した。
- (b) 注意が必要。棄却されたのは非局所模型の特定の部分クラスであり、ボーム力学のような非局所理論一般ではない。「非局所性を認めても実在論は救えない」という報道上の要約は過大である。

---

## 5. Kochen–Specker の定理と文脈依存性

### 5.1 von Neumann の証明と Bell 1966

- 〔検証済〕J. S. Bell, "On the Problem of Hidden Variables in Quantum Mechanics", Rev. Mod. Phys. **38**, 447–452 (1966). https://doi.org/10.1103/RevModPhys.38.447
- (a) von Neumann（1932）の「隠れた変数の不可能性証明」は、非可換な観測量についても期待値の加法性 v(A + B) = v(A) + v(B) を個々の隠れた状態に要求しており、この要求は不当に強いと批判した。続いて Gleason の定理の系として、3次元以上では文脈に依らない値の割り当てができないことを示し、その前提（文脈非依存性）も自明ではないと指摘した。執筆は1964年論文より前で、出版が遅れた。
- (b) 標準。ただし von Neumann の証明の評価には再検討がある。Bub と Dieks は「von Neumann は特定の種類の隠れた変数理論だけを排除したと理解しており、誤りではない」と論じ、Mermin–Schack は Bell の批判を擁護した。〔検証済〕J. Bub, https://arxiv.org/abs/1006.0499；D. Dieks, Stud. Hist. Phil. Mod. Phys. **60**, 136 (2017)；N. D. Mermin, R. Schack, "Homer nodded: von Neumann's surprising oversight", Found. Phys. **48**, 1007 (2018).
- (c) 「von Neumann の証明は単純な誤りだった」と断定せず、「前提が強すぎた」と書くのが安全である。ボーム力学（1952）が反例として存在したことは事実。〔検証済〕D. Bohm, Phys. Rev. **85**, 166–179 (1952).

### 5.2 Gleason の定理

- 〔検証済〕A. M. Gleason, "Measures on the Closed Subspaces of a Hilbert Space", J. Math. Mech. **6**, 885–893 (1957). https://doi.org/10.1512/iumj.1957.6.56050
- (a) 3次元以上のヒルベルト空間で、射影演算子への確率の割り当てが、直交する射影について加法的で文脈に依らないなら、それは必ず密度行列 ρ によって p(P) = Tr(ρP) の形に書ける。
- (b) 数学的に確立。Born の規則の導出として使われるが、文脈非依存性を仮定している点に注意が要る。2次元では成り立たない。POVM に拡張すれば2次元でも成り立つ〔検証済〕：P. Busch, Phys. Rev. Lett. **91**, 120403 (2003)；C. M. Caves et al., Found. Phys. **34**, 193 (2004).
- (c) 0 と 1 だけを取る割り当ては密度行列の形に書けないので、Kochen–Specker の定理が系として出る。

### 5.3 Kochen–Specker 1967

- 〔検証済〕S. Kochen, E. P. Specker, "The Problem of Hidden Variables in Quantum Mechanics", J. Math. Mech. **17**, 59–87 (1967). https://doi.org/10.1512/iumj.1968.17.17004
- (a) 3次元以上のヒルベルト空間では、すべての観測量に、測定の文脈（同時に測る他の可換な観測量）に依らない確定値を、関数関係を保つように割り当てることはできない。3次元空間の117個の方向を具体的に構成して示した。
- (b) 標準定理。Bell の定理と違い、特定の状態にも空間的な分離にも依らない。排除されるのは「値の確定性 + 文脈非依存性」の組である。SEP "The Kochen-Specker Theorem"（C. Held）は「選択肢は実質2つ」（値の確定性を捨てるか、文脈依存性を受け入れるか）と整理する。 https://plato.stanford.edu/entries/kochen-specker/
- (c) 簡略化された証明〔検証済〕：
  - A. Peres, "Two simple proofs of the Kochen-Specker theorem", J. Phys. A **24**, L175–L178 (1991)：3次元で33方向、4次元で24方向。
  - A. Cabello, J. M. Estebaranz, G. García-Alcaine, Phys. Lett. A **212**, 183 (1996), https://arxiv.org/abs/quant-ph/9706009：4次元で18ベクトル・9個の基底。各ベクトルがちょうど2つの基底に属するので、「各基底で1つだけ 1」という条件が偶奇性で矛盾する（9は奇数、各ベクトルは偶数回現れる）。**初学者向けに最も短い組合せ論的証明。**
  - S. Yu, C. H. Oh, Phys. Rev. Lett. **108**, 030402 (2012)：3次元で13方向（状態非依存の不等式として）。
- ボーム力学は文脈依存的な隠れた変数理論であり、定理と矛盾しない。

### 5.4 Mermin–Peres の魔方陣

- 〔検証済〕A. Peres, "Incompatible results of quantum measurements", Phys. Lett. A **151**, 107–108 (1990).
- 〔検証済〕N. D. Mermin, "Simple unified form for the major no-hidden-variables theorems", Phys. Rev. Lett. **65**, 3373–3376 (1990).
- 〔検証済〕N. D. Mermin, "Hidden Variables and the Two Theorems of John Bell", Rev. Mod. Phys. **65**, 803–815 (1993). https://arxiv.org/abs/1802.10119
- (a) 2量子ビットの9個の観測量を 3×3 に並べる。

  | | | |
  |---|---|---|
  | X⊗1 | 1⊗X | X⊗X |
  | 1⊗Z | Z⊗1 | Z⊗Z |
  | X⊗Z | Z⊗X | Y⊗Y |

  各行・各列の3つは互いに可換である。行の積はすべて +1、列の積は +1, +1, −1 となる。各観測量に ±1 の値を文脈に依らず割り当てると、全9個の積は、行で計算すれば +1、列で計算すれば −1 となり矛盾する。
- (b) 標準。Kochen–Specker の定理の最も簡単な証明で、状態に依らない。Mermin の1993年の総説は、von Neumann、Bell–KS、Bell の3つを統一的に解説した定番である。
- (c) **教科書の主証明として推奨。** パウリ行列の積の計算だけで済む。ゲーム版（魔方陣ゲーム）では、エンタングル対を共有した2人が古典的には不可能な勝率1を達成する。〔検証済〕P. K. Aravind, https://arxiv.org/abs/quant-ph/0206070；G. Brassard, A. Broadbent, A. Tapp, "Quantum Pseudo-Telepathy", Found. Phys. **35**, 1877 (2005).

### 5.5 GHZ

- 〔検証済〕D. M. Greenberger, M. A. Horne, A. Zeilinger, "Going Beyond Bell's Theorem", in M. Kafatos (ed.), *Bell's Theorem, Quantum Theory, and Conceptions of the Universe* (Kluwer, 1989), pp. 69–72. https://arxiv.org/abs/0712.0921
- 〔検証済〕D. M. Greenberger, M. A. Horne, A. Shimony, A. Zeilinger, "Bell's theorem without inequalities", Am. J. Phys. **58**, 1131–1143 (1990).
- 〔検証済〕N. D. Mermin, "Quantum mysteries revisited", Am. J. Phys. **58**, 731–734 (1990)；"Extreme quantum entanglement in a superposition of macroscopically distinct states", Phys. Rev. Lett. **65**, 1838–1840 (1990).
- (a) 3粒子の状態 (|000⟩ + |111⟩)/√2 では、XYY、YXY、YYX の測定結果の積が確実に −1（符号は規約による）、XXX の積が確実に +1 になる。局所的にあらかじめ決まった値 x_i, y_i = ±1 を仮定すると、前の3つの積から x₁x₂x₃ = −1 が導かれ、XXX の予言 +1 と矛盾する。不等式も統計も不要で、1回の測定の予言どうしが矛盾する。
- (b) 標準。原論文は4粒子、Mermin が3粒子に簡略化した。Mermin の PRL は、N 粒子で破れが指数関数的に大きくなることを示した。
- (c) Bell の定理の「確率的でない」版として教科書向き。実験〔検証済〕：J.-W. Pan et al., "Experimental test of quantum nonlocality in three-photon Greenberger–Horne–Zeilinger entanglement", Nature **403**, 515 (2000).

### 5.6 Spekkens の一般化された文脈依存性

- 〔検証済〕R. W. Spekkens, "Contextuality for preparations, transformations, and unsharp measurements", Phys. Rev. A **71**, 052108 (2005). https://arxiv.org/abs/quant-ph/0406166
- (a) 文脈非依存性を操作的に定義し直した：**操作的に区別できない手続きは、存在論的模型でも同じ表現を持つ**。これにより、測定だけでなく準備・変換にも、決定論的でない模型や POVM にも適用できる。量子論は2次元でも準備の文脈非依存性を満たせないことを示した。
- (b) 基礎論・量子情報で広く使われる。ただし Kochen–Specker 型（Budroni らの総説の流儀）とは別の定義であり、どちらが「正しい」文脈依存性かには流派の違いがある。
- (c) 関連〔検証済〕：R. W. Spekkens, Phys. Rev. Lett. **101**, 020401 (2008)（Wigner 関数の負値性と文脈依存性の同値性）；R. Kunjwal, R. W. Spekkens, Phys. Rev. Lett. **115**, 110403 (2015)；実験 M. D. Mazurek et al., "An experimental test of noncontextuality without unphysical idealizations", Nat. Commun. **7**, 11780 (2016)（arXiv 版の題は "unwarranted idealizations"）。

### 5.7 有限精度の抜け穴（MKC 論争）

- 〔検証済〕D. A. Meyer, "Finite precision measurement nullifies the Kochen-Specker theorem", Phys. Rev. Lett. **83**, 3751 (1999)；J. Barrett, A. Kent, "Non-contextuality, finite precision measurement and the Kochen-Specker theorem", Stud. Hist. Phil. Mod. Phys. **35**, 151 (2004).
- (a) 有理数成分の方向だけに限れば文脈非依存な値の割り当てができ、有限精度の実験はこれと区別できない、という指摘（Meyer–Kent–Clifton）。
- (b) 論争あり。この指摘が、状態非依存の不等式や Spekkens 流の操作的定義による実験的検証の動機になった。SEP kochen-specker に解説がある。

### 5.8 不等式形式・グラフ理論・層理論

〔検証済〕A. A. Klyachko et al.（KCBS、3次元・5測定）, Phys. Rev. Lett. **101**, 020403 (2008)；A. Cabello, "Experimentally testable state-independent quantum contextuality", Phys. Rev. Lett. **101**, 210401 (2008)；A. Cabello, S. Severini, A. Winter, "Graph-theoretic approach to quantum correlations", Phys. Rev. Lett. **112**, 040401 (2014)；S. Abramsky, A. Brandenburger, "The sheaf-theoretic structure of non-locality and contextuality", New J. Phys. **13**, 113036 (2011)；A. Cabello, "Converting contextuality into nonlocality", Phys. Rev. Lett. **127**, 070401 (2021), https://arxiv.org/abs/2011.13790

標準総説〔検証済〕：C. Budroni, A. Cabello, O. Gühne, M. Kleinmann, J.-Å. Larsson, "Kochen-Specker Contextuality", Rev. Mod. Phys. **94**, 045007 (2022). https://arxiv.org/abs/2102.13036

### 5.9 文脈依存性の実験

- 〔検証済〕G. Kirchmair et al., "State-independent experimental test of quantum contextuality", Nature **460**, 494 (2009). https://arxiv.org/abs/0904.1655
  - (a) 捕捉した2個の ⁴⁰Ca⁺ イオンで魔方陣の9個の観測量を逐次測定し、状態に依らない文脈非依存性不等式の破れを確認した。
  - (c) 〔数値検証済：arXiv 要旨・本文〕文脈非依存模型の上限 4、量子力学の予言 6 に対し、一重項状態で ⟨X_KS⟩ = 5.46(4)。10種類の状態で 5.23(5)〜5.46(4)。1点あたり 6,600 回の実現。
- 〔検証済〕H. Bartosik et al.（中性子）, Phys. Rev. Lett. **103**, 040403 (2009)；E. Amselem et al.（光子）, Phys. Rev. Lett. **103**, 160405 (2009)；R. Lapkiewicz et al.（単一光子の3準位系、KCBS）, Nature **474**, 490 (2011).
- 〔検証済〕P. Wang et al., "Significant loophole-free test of Kochen-Specker contextuality using two species of atomic ions", Sci. Adv. **8**, eabk1660 (2022). https://arxiv.org/abs/2112.13612 （¹⁷¹Yb⁺ と ¹³⁸Ba⁺ を使い、検出・鋭さ・両立性の抜け穴を同時に閉じた。）
- (b) 文脈依存性の実験では、逐次測定の両立性（先の測定が後の測定を乱さないこと）が Bell テストの局所性に相当する弱点になる。空間的分離のような物理的保証がないので、Bell テストほど決定的とはみなされていない。

### 5.10 計算資源としての文脈依存性

- 〔検証済〕M. Howard, J. Wallman, V. Veitch, J. Emerson, "Contextuality supplies the 'magic' for quantum computation", Nature **510**, 351 (2014). https://arxiv.org/abs/1401.4174
- (a) 奇素数次元の量子系（qudit）で、魔法状態蒸留による万能量子計算が可能であるためには、状態が文脈依存性を示すことが必要である。スタビライザー演算だけでは古典計算機で効率よく模倣でき（Gottesman–Knill）、そこに加える「魔法状態」の資源が文脈依存性と一致する。
- (b) 影響力が大きい。ただし結果は奇素数次元についてであり、量子ビット（2次元）では魔方陣のように状態非依存の文脈依存性があるため、そのままでは成り立たない。量子ビットへの拡張は別途研究されている〔検証済〕：R. Raussendorf, Phys. Rev. A **88**, 022322 (2013)；J. Bermejo-Vega et al., Phys. Rev. Lett. **119**, 120505 (2017).
- (c) 「文脈依存性が量子計算の速さの源である」と一般的に断定しないこと。「特定の計算モデルで必要な資源であることが証明された」と書く。

### 5.11 自由意志定理

- 〔検証済〕J. Conway, S. Kochen, "The Free Will Theorem", Found. Phys. **36**, 1441–1473 (2006).
- (a) Kochen–Specker と EPR 型の相関を組み合わせ、「実験者の選択が過去の情報の関数でないなら、粒子の応答もそうでない」と主張する。
- (b) 論争あり。内容は Bell の定理 + KS の組合せであり、確率的な理論を排除する新しい力はない、という批判が強い（Goldstein らなど、書誌〔未確認〕）。題名が一般向けに誤解されやすい。

---

## 6. Leggett–Garg 不等式と巨視的実在論

### 6.1 Leggett–Garg 1985

- 〔検証済〕A. J. Leggett, A. Garg, "Quantum mechanics versus macroscopic realism: Is the flux there when nobody looks?", Phys. Rev. Lett. **54**, 857–860 (1985). https://doi.org/10.1103/PhysRevLett.54.857
- (a) 2つの仮定を置く。(A1) 巨視的実在論：巨視的に区別できる複数の状態を取りうる系は、どの時刻にもそのどれか1つにある。(A2) 非侵襲的測定可能性：系がどの状態にあるかを、その後の運動を乱さずに知ることが原理的にできる。このとき、±1 の値を取る量 Q の異なる時刻での相関 C_ij = ⟨Q(t_i)Q(t_j)⟩ は K = C₁₂ + C₂₃ − C₁₃ ≤ 1 を満たす。量子力学の2準位系は K = 3/2 まで破る。
- (b) 標準。「時間版の Bell 不等式」と呼ばれる。もとの動機は、SQUID の磁束のような巨視的変数で重ね合わせを検証することだった。
- (c) 証明は CHSH と同型である：Q₁, Q₂, Q₃ = ±1 に確定値があれば Q₁Q₂ + Q₂Q₃ − Q₁Q₃ ≤ 1。量子側は、等間隔の時刻で歳差角 π/3 ずつ進むスピンで C₁₂ = C₂₃ = 1/2、C₁₃ = −1/2、K = 3/2。

### 6.2 総説

- 〔検証済〕C. Emary, N. Lambert, F. Nori, "Leggett-Garg Inequalities", Rep. Prog. Phys. **77**, 016001 (2014). https://arxiv.org/abs/1304.5133
- 〔検証済〕A. J. Leggett, "Testing the limits of quantum mechanics: motivation, state of play, prospects", J. Phys.: Condens. Matter **14**, R415–R451 (2002).
- 〔検証済〕G. Vitagliano, C. Budroni, "Leggett-Garg macrorealism and temporal correlations", Phys. Rev. A **107**, 040101 (2023).
- (c) Emary らの総説が標準の入口。Leggett 2002 は「量子力学はどの規模まで成り立つか」という問題設定の解説として読みやすい。

### 6.3 不器用さの抜け穴（clumsiness loophole）と代替条件

- 〔検証済〕M. M. Wilde, A. Mizel, "Addressing the clumsiness loophole in a Leggett-Garg test of macrorealism", Found. Phys. **42**, 256 (2012).
- 〔検証済〕J. Kofler, Č. Brukner, "Condition for macroscopic realism beyond the Leggett-Garg inequalities", Phys. Rev. A **87**, 052115 (2013)（no-signaling in time, NSIT）.
- 〔検証済〕L. Clemente, J. Kofler, Phys. Rev. A **91**, 062103 (2015)；"No Fine theorem for macrorealism: Limitations of the Leggett-Garg inequality", Phys. Rev. Lett. **116**, 150401 (2016).
- 〔検証済〕O. J. E. Maroney, C. G. Timpson, "Quantum- vs. Macro- Realism: What does the Leggett-Garg Inequality actually test?", https://arxiv.org/abs/1412.6139
- (a) 不等式の破れは「測定が系を乱しただけ」としても説明できる。Bell テストでは空間的分離が非侵襲性を物理的に保証するが、Leggett–Garg テストにはそれに当たる保証がない。これが不器用さの抜け穴である。対策は、理想的な負の結果の測定（検出器が反応しなかった場合だけを使う）や、測定の侵襲性を別途見積もる制御実験である。
- (b) **Bell テストと同じ意味での「抜け穴なし」は達成されておらず、原理的に難しい**というのが共通認識である。また Maroney–Timpson は、破れが排除するのは巨視的実在論の一部の型だけであり、ボーム力学のような理論は巨視的実在論的でありながら不等式を破ると指摘した。
- (c) Clemente–Kofler の結果：Bell の場合の Fine の定理と違い、Leggett–Garg 不等式をすべて満たしても巨視的実在論的な記述があるとは限らない。必要十分条件は NSIT の組で与えられる。

### 6.4 実験

- 〔検証済〕A. Palacios-Laloy et al., "Experimental violation of a Bell's inequality in time with weak measurement", Nature Phys. **6**, 442 (2010)（超伝導量子ビット、初の破れ）.
- 〔検証済〕M. E. Goggin et al., PNAS **108**, 1256 (2011)（光子）；G. C. Knee et al., Nat. Commun. **3**, 606 (2012)（シリコン中の核スピン、理想的な負の測定）.
- 〔検証済〕C. Robens et al., "Ideal Negative Measurements in Quantum Walks Disprove Theories Based on Classical Trajectories", Phys. Rev. X **5**, 011003 (2015)：Cs 原子の量子ウォーク、6σ の破れ〔数値検証済：要旨〕。
- 〔検証済〕G. C. Knee et al., "A strict experimental test of macroscopic realism in a superconducting flux qubit", Nat. Commun. **7**, 13253 (2016)：磁束量子ビットで約 84 標準偏差。重ね合わされた電流状態の差は約 170 nA、時間は約 10 ns〔数値検証済：要旨〕。
- 〔検証済〕J. A. Formaggio et al., "Violation of the Leggett-Garg Inequality in Neutrino Oscillations", Phys. Rev. Lett. **117**, 050402 (2016)：MINOS のニュートリノ振動データ、735 km、6σ 超〔数値検証済：要旨〕。
- 〔検証済〕E. Kreuzgruber et al., "Violation of a Leggett-Garg Inequality Using Ideal Negative Measurements in Neutron Interferometry", Phys. Rev. Lett. **132**, 260201 (2024). https://arxiv.org/abs/2307.04409 ：K = 1.120 ± 0.007〔数値検証済：arXiv 要旨〕。
- (b) 破れは多くの系で確認されている。ただし「巨視的」と呼べるかは系による。核スピンや単一原子は微視的であり、磁束量子ビットでも関与する自由度の「巨視性」の尺度には議論がある。
- (c) 関連：2025年ノーベル物理学賞〔検証済：ノーベル財団公式 API〕は John Clarke、Michel H. Devoret、John M. Martinis に、"for the discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit" の理由で授与された。Leggett が提起した「巨視的変数は量子力学に従うか」という問いへの1980年代の実験的回答であり、Leggett–Garg の文脈で紹介できる。 https://www.nobelprize.org/prizes/physics/2025/summary/

---

## 7. 存在論的模型と ψ-ontology 定理

### 7.1 存在論的模型の枠組み

- 〔検証済〕N. Harrigan, R. W. Spekkens, "Einstein, incompleteness, and the epistemic view of quantum states", Found. Phys. **40**, 125 (2010). https://arxiv.org/abs/0706.2661 ／ https://doi.org/10.1007/s10701-009-9347-0
- (a) 存在論的模型では、系は実在状態（ontic state）λ を持つ。準備 ψ は λ 上の確率分布 μ_ψ(λ) を定め、測定は応答関数 ξ(k|λ, M) を定める。予言は p(k|ψ, M) = ∫ ξ(k|λ, M) μ_ψ(λ) dλ で、これが Born の規則を再現することを要求する。**ψ-ontic**：異なる純粋状態の分布が決して重ならない（λ から ψ が一意に決まる）。**ψ-epistemic**：重なる分布を持つ異なる純粋状態がある（同じ λ が複数の ψ と両立する）。
- (b) 現在の標準的枠組み。Bell の局所因果性、Kochen–Specker、PBR はすべてこの枠組みの中の定理として定式化できる。批判もある。枠組みそのものを採らない解釈（QBism、関係的量子力学、エヴェレット解釈の一部の読み）には、これらの定理は直接は適用されない。
- (c) 教科書では、古典統計力学の類比（λ = 相空間の点、μ = リウヴィル分布）で導入できる。古典力学を既習の読者には最も自然な入口である。

### 7.2 Spekkens のトイ模型

- 〔検証済〕R. W. Spekkens, "In defense of the epistemic view of quantum states: a toy theory", Phys. Rev. A **75**, 032110 (2007). https://arxiv.org/abs/quant-ph/0401052
- (a) 1つの系は4つの実在状態のどれかにある。「知識均衡原理」：最大限の知識を持っていても、知っていることと知らないことが同量である（4状態のうち2つまでしか絞れない）。この制限を課した古典的な確率模型が、非可換性、干渉、複製不可能性、テレポーテーション、エンタングルメント、ステアリングなど量子論の多くの特徴を再現する。再現できないのは Bell 不等式の破れと文脈依存性である。
- (b) 広く引用される。ψ-epistemic な見方の動機づけとして標準。局所的かつ文脈非依存なので、量子論そのものにはなりえない。
- (c) 「何が真に量子的か」を切り分ける教材になる。干渉や複製不可能性は古典的な無知でも再現でき、Bell 非局所性と文脈依存性は再現できない。関連〔検証済〕：S. D. Bartlett, T. Rudolph, R. W. Spekkens, Phys. Rev. A **86**, 012103 (2012)（ガウス型量子力学の再現）；R. W. Spekkens, "Quasi-quantization", https://arxiv.org/abs/1409.5041；L. Catani, M. Leifer, D. Schmid, R. W. Spekkens, "Why interference phenomena do not capture the essence of quantum theory", Quantum **7**, 1119 (2023).

### 7.3 PBR 定理

- 〔検証済〕M. F. Pusey, J. Barrett, T. Rudolph, "On the reality of the quantum state", Nature Phys. **8**, 475 (2012). https://arxiv.org/abs/1111.3328
- (a) 仮定：(1) 系は実在状態 λ を持つ（存在論的模型の枠組み）。(2) 準備独立性：独立に準備された系の実在状態は独立に分布する。結論：量子論の予言を再現する模型は ψ-ontic でなければならない。つまり、ψ を「同じ実在状態についての知識の違い」とだけ解釈することはできない。
- (b) 広く認められた重要定理。ただし「ψ が実在することを証明した」という要約は不正確である。枠組みと準備独立性を受け入れた場合の条件付きの結論であり、反実在論的な ψ-epistemic 解釈（QBism など）は枠組み自体を採らないので影響を受けない。
- (c) 最も簡単な版：|0⟩ と |+⟩ の分布が重なるとする。2つの系を独立に準備すると、4通りの積状態 |00⟩, |0+⟩, |+0⟩, |++⟩ のすべてと両立する λ の組が正の確率（重なりの確率 q の2乗）で生じる。ところが、4つの結果がそれぞれ4状態の1つに直交するエンタングルした測定がある。その λ の組に対してはどの結果も出てはならず、矛盾する。
- 準備独立性への批判と仮定を弱める試み〔検証済〕：M. Schlosshauer, A. Fine, Phys. Rev. Lett. **108**, 260404 (2012)；J. Emerson et al., https://arxiv.org/abs/1312.1345；S. Mansfield, Phys. Rev. A **94**, 042124 (2016).
- 準備独立性を置かなければ ψ-epistemic 模型は構成できる〔検証済〕：P. G. Lewis, D. Jennings, J. Barrett, T. Rudolph, Phys. Rev. Lett. **109**, 150404 (2012)；S. Aaronson et al., Phys. Rev. A **88**, 032111 (2013).

### 7.4 Colbeck–Renner

- 〔検証済〕R. Colbeck, R. Renner, "No extension of quantum theory can have improved predictive power", Nat. Commun. **2**, 411 (2011). https://arxiv.org/abs/1005.5173
- 〔検証済〕R. Colbeck, R. Renner, "Is a system's wave function in one-to-one correspondence with its elements of reality?", Phys. Rev. Lett. **108**, 150402 (2012). https://arxiv.org/abs/1111.6597
- (a) 測定設定を「自由に」選べるなら、量子論より予言力の高い拡張理論は存在せず、波動関数は実在の要素と一対一に対応する、と主張する。
- (b) **論争あり**。彼らの「自由選択」の仮定は、設定が過去光円錐の外のすべての変数と独立であることを要求しており、パラメータ独立性を含む強い条件である。ボーム力学はこの仮定を破るので排除されるが、それは仮定に組み込まれた結果だという批判がある。Leifer の総説がこの点を詳しく論じている。
- (c) 題名どおりに「量子論は完全だと証明された」と紹介しないこと。

### 7.5 Hardy 2013

- 〔検証済〕L. Hardy, "Are quantum states real?", Int. J. Mod. Phys. B **27**, 1345012 (2013). https://arxiv.org/abs/1205.1439
- (a) 準備独立性の代わりに「実在的無差別性（ontic indifference）」を仮定する：ある純粋状態を変えないユニタリ変換は、その状態の台にある実在状態も変えないように実現できる。この仮定の下で ψ-ontic を導く。
- (b) PBR の代替証明として標準的に引用される。仮定の自然さには異論がある（Leifer の総説が検討している。ψ-epistemic な模型の側から見ると、この仮定は結論をほぼ先取りしているという批判がある。この要約は記憶による）。

### 7.6 総説と、仮定なしで得られる制限

- 〔検証済〕M. S. Leifer, "Is the quantum state real? An extended review of ψ-ontology theorems", Quanta **3**, 67–155 (2014). https://arxiv.org/abs/1409.1570
- (c) この分野の標準総説。PBR、Hardy、Colbeck–Renner の3定理を比較し、各仮定の弱点を示す。
- 補助仮定なしで示せるのは「重なりの量に上限がある」こと（ψ-epistemic な説明は量子状態の識別不可能性を十分には説明できない）〔検証済〕：M. S. Leifer, O. J. E. Maroney, Phys. Rev. Lett. **110**, 120401 (2013)；J. Barrett, E. G. Cavalcanti, R. Lal, O. J. E. Maroney, Phys. Rev. Lett. **112**, 250403 (2014)；M. S. Leifer, Phys. Rev. Lett. **112**, 160404 (2014)；C. Branciard, Phys. Rev. Lett. **113**, 020409 (2014).
- 一般向け解説〔検証済〕：D. Jennings, M. Leifer, "No Return to Classical Reality", Contemp. Phys., https://doi.org/10.1080/00107514.2015.1063233 ／ https://arxiv.org/abs/1501.03202

### 7.7 実験

- 〔検証済〕M. Ringbauer et al., "Measurements on the reality of the wavefunction", Nature Phys. **11**, 249 (2015)（光子。重なりの上限を検証）.
- 〔検証済〕D. Nigg et al., "Can different quantum state vectors correspond to the same physical state? An experimental test", New J. Phys. **18**, 013007 (2016)（捕捉イオンによる PBR 型の検証）.
- 〔検証済：arXiv のみ、査読誌未確認〕S. Yang, H. Yuan, C. H. W. Barnes, "Experimental Demonstration of the PBR Test on a Superconducting Processor", https://arxiv.org/abs/2510.11213 （2025年10月のプレプリント。IBM の 156 量子ビット機 Heron2 "Marrakesh" を使用）.
- (b) これらは特定の型の ψ-epistemic 模型を、雑音と検出効率についての補助仮定の下で排除するもので、Bell テストのような抜け穴なしの水準には達していない。

---

## 8. Wigner の友人と拡張 Wigner の友人シナリオ

### 8.1 Wigner 1961

- 〔検証済：再録版〕E. P. Wigner, "Remarks on the Mind-Body Question", in I. J. Good (ed.), *The Scientist Speculates* (Heinemann, London, 1961)。再録：*The Collected Works of Eugene Paul Wigner*, Vol. B/6 (Springer, 1995), pp. 247–260. https://doi.org/10.1007/978-3-642-78374-6_20 （原書のページ 284–302 は〔未確認〕。）
- (a) 友人が実験室の中で量子系を測定する。外にいる Wigner は、友人と系の全体をユニタリ発展する孤立系として記述するので、友人が結果を見た後も全体は重ね合わせにある。友人自身は確定した結果を見たと報告する。収縮はいつ、誰にとって起きたのか。Wigner は当時、意識が収縮を起こすと示唆した。
- (b) 測定問題を鋭くした古典。Wigner 自身は後年（デコヒーレンスの議論を受けて）意識による収縮の立場を離れた、というのが通説である（出典の書誌は〔未確認〕）。
- (c) 背景〔検証済〕：H. Everett, "'Relative State' Formulation of Quantum Mechanics", Rev. Mod. Phys. **29**, 454–462 (1957)；D. Deutsch, "Quantum theory as a universal physical theory", Int. J. Theor. Phys. **24**, 1–41 (1985)（観測者を含む系への干渉測定という、拡張シナリオの原型）。
- Wikipedia の項目は概観に使える。 https://en.wikipedia.org/wiki/Wigner%27s_friend （SEP に独立した wigners-friend の項目はない。）

### 8.2 Frauchiger–Renner 2018

- 〔検証済〕D. Frauchiger, R. Renner, "Quantum theory cannot consistently describe the use of itself", Nat. Commun. **9**, 3711 (2018). https://arxiv.org/abs/1604.07422
- (a) 2組の「友人 + Wigner」を使う思考実験。次の3つの仮定をすべて満たす理論は矛盾に至る。(Q) 量子論の普遍性：どの主体も、他の主体を含む任意の系に量子論（確率1の予言についての Born の規則）を適用できる。(C) 整合性：主体 A が「主体 B は理論を使って x を確信している」と確信するなら、A も x を確信してよい。(S) 単一結果：主体にとって測定結果は1つである。構造は Hardy のパラドックスに基づく。
- (b) **大きな論争を呼んだ**。数学的導出は正しいと広く認められるが、何を意味するかで意見が割れる。主な反応は、(1) 推論の連鎖が、後で干渉測定によって消される結果を使っている（ボーム力学からの応答）、(2) 異なる主体の視点を組み合わせる (C) が、非可換な文脈をまたいでおり不当（Bub、Healey、QBism、関係的量子力学など）、(3) エヴェレット解釈は (S) を捨てる、である。
- (c) 各解釈が Q・C・S のどれを捨てるかを一覧する表（原論文にある。表番号は〔未確認〕）は、解釈の分類に使える。文献〔検証済〕：M. F. Pusey, "An inconsistent friend", Nature Phys. **14**, 977–978 (2018)（短い解説）；R. Healey, Found. Phys. **48**, 1568 (2018)；D. Lazarovici, M. Hubert, https://arxiv.org/abs/1809.08070；A. Sudbery, Found. Phys. **47**, 658 (2017)；J. Bub, https://arxiv.org/abs/2008.08538；V. Baumann, Č. Brukner, https://arxiv.org/abs/1901.11274；N. Nurgalieva, S. Mathis, L. del Rio, R. Renner, https://arxiv.org/abs/2209.06236；J. M. Renes, https://arxiv.org/abs/2107.02193

### 8.3 Brukner 2018

- 〔検証済〕Č. Brukner, "A no-go theorem for observer-independent facts", Entropy **20**, 350 (2018). https://arxiv.org/abs/1804.00749 （先行：Č. Brukner, "On the quantum measurement problem", https://arxiv.org/abs/1507.05255）
- (a) エンタングルした対を2人の友人が測定し、2人の Wigner が各自の実験室について「友人の結果を読む」か「実験室全体を干渉測定する」かを選ぶ。量子論の普遍性、局所性、選択の自由、観測者に依らない事実（友人の結果と Wigner の結果が同時に確定値を持つ）を仮定すると、Bell 型不等式が導かれ、量子論はこれを破る。
- (b) 影響力は大きいが、批判もある。この導出は、測定されていない量にも確定値を仮定しており、通常の Bell の定理と実質的に同じ仮定になっている（Healey、Schmid らの総説）。これを改良したのが次の Local Friendliness 定理である。
- (c) 解説〔検証済〕：Č. Brukner, "Wigner's friend and relational objectivity", Nat. Rev. Phys. **4**, 628–630 (2022).

### 8.4 Local Friendliness 定理（Bong et al. 2020）

- 〔検証済〕K.-W. Bong, A. Utreras-Alarcón, F. Ghafari, Y.-C. Liang, N. Tischler, E. G. Cavalcanti, G. J. Pryde, H. M. Wiseman, "A strong no-go theorem on the Wigner's friend paradox", Nature Phys. **16**, 1199–1205 (2020). https://arxiv.org/abs/1907.05607
- (a) 仮定は3つ。(1) 観測された事象の絶対性（Absoluteness of Observed Events, AOE）：観測された事象は、誰にとっても同じ1つの絶対的な事象である。(2) 超決定論の否定（No-Superdeterminism）。(3) 局所性（Locality、パラメータ独立性に相当）。これらから LF 不等式が導かれる。仮定は Bell の定理より厳密に弱い（結果の決定性も因子分解可能性も仮定しない）ので、破れの含意はより強い。量子論が観測者の規模まで成り立つなら、不等式は破れる。
- (b) 現在、拡張 Wigner の友人の議論のうち最も動機づけが明確で、経験的に検証可能な唯一のものと評価されている（Schmid–Yīng–Leifer）。ただし本当の検証には「観測者」と呼べる系へのコヒーレントな制御が要る。
- (c) 論文の実験は、光子の経路を「友人」とみなす原理実証である。測定値は〔未確認〕。各側2設定の場合は LF 不等式が Bell 不等式と一致し、3設定以上で両者が分かれる（〔未確認〕、記憶による）。
- 続く理論〔検証済〕：E. G. Cavalcanti, "The view from a Wigner bubble", Found. Phys. **51**, 39 (2021)；E. G. Cavalcanti, H. M. Wiseman, "Implications of Local Friendliness violation for quantum causality", Entropy **23**, 925 (2021)；M. Haddara, E. G. Cavalcanti, New J. Phys. **25**, 093028 (2023)；A. Utreras-Alarcón, E. G. Cavalcanti, H. M. Wiseman, https://arxiv.org/abs/2305.09102

### 8.5 Proietti et al. 2019（実験）

- 〔検証済〕M. Proietti, A. Pickston, F. Graffitti, P. Barrow, D. Kundys, C. Branciard, M. Ringbauer, A. Fedrizzi, "Experimental test of local observer-independence", Sci. Adv. **5**, eaaw9832 (2019). https://arxiv.org/abs/1902.05080
- (a) Brukner の提案を6光子で実装した。光子が「友人」の役を果たし、別の光子の偏光を「測定」して記録する。
- (c) 〔数値検証済：arXiv 要旨・本文〕S = 2.416 ± 0.075 で、上限 2 を約 5 標準偏差破った。
- (b) **解釈に強い注意が要る**。著者自身が、結論は「光子を観測者とみなす」ことを受け入れるかどうかに依ると明記している。光子1個の「記録」を観測とみなさなければ、これは通常の多光子エンタングルメント実験である。報道の「客観的実在は存在しないことが実験で示された」は過大である。

### 8.6 総説

- 〔検証済〕N. Nurgalieva, R. Renner, "Testing quantum theory with thought experiments", Contemp. Phys. **61**(3), 193–216 (2020；オンライン公開は2021年). https://arxiv.org/abs/2106.05314
  - (c) Wigner の友人から Frauchiger–Renner までの思考実験を、各解釈がどう扱うかとともに解説する。
- 〔検証済：arXiv のみ〕D. Schmid, Y. Yīng, M. Leifer, "A review and analysis of six extended Wigner's friend arguments", https://arxiv.org/abs/2308.16220 （v3。査読誌の掲載情報は確認できなかった。）
  - (a) 6つの議論（Brukner、Local Friendliness、Pusey–Masanes、Frauchiger–Renner、Gao、Guérin et al.）を統一的に分析する。どの議論も、「どの観測者にも同時にはアクセスできない相関」についての仮定に依存している。
  - (b) 評価：Local Friendliness が最も動機づけが良く、経験的に検証可能な唯一のもの。Brukner の議論は Bell の定理に新しいものを加えない。
  - (c) 教科書でこの話題を扱う際の基準文献として推奨。
- その他の議論〔検証済〕：M. Żukowski, M. Markiewicz, "Physics and Metaphysics of Wigner's Friends: Even Performed Premeasurements Have No Results", Phys. Rev. Lett. **126**, 130402 (2021)；J. Lawrence, M. Markiewicz, M. Żukowski, Quantum **7**, 1015 (2023)（「前測定は測定ではない」という批判）；P. A. Guérin et al., Commun. Phys. **4**, 93 (2021)；A. Di Biagio, C. Rovelli, Found. Phys. **51**, 30 (2021)；E. Adlam, C. Rovelli, https://arxiv.org/abs/2203.13342；N. Ormrod, J. Barrett, https://arxiv.org/abs/2209.03940；G. Leegwater, https://arxiv.org/abs/1811.02442

### 8.7 2023〜2026年の進展

- 〔検証済〕H. M. Wiseman, E. G. Cavalcanti, E. G. Rieffel, "A 'thoughtful' Local Friendliness no-go theorem: a prospective experiment with new assumptions to suit", Quantum **7**, 1112 (2023). https://arxiv.org/abs/2209.08491
  - (a) 「友人」を大規模な量子計算機上で動く人間並みの人工知能とする実験を提案し、それに合わせて仮定を組み直した。「光子は観測者でない」という批判に正面から答える設計である。実現は遠い将来。
- 〔検証済〕Y. Yīng et al., "Relating Wigner's Friend scenarios to Nonclassical Causal Compatibility, Monogamy Relations, and Fine Tuning", Quantum **8**, 1485 (2024). https://arxiv.org/abs/2309.12987 （LF 不等式を因果模型の両立性の問題として導出）
- 〔検証済〕W. Zeng, F. Labib, V. Russo, "Towards violations of Local Friendliness with quantum computers", Quantum **9**, 1851 (2025). https://arxiv.org/abs/2409.15302 （「友人」の規模を測る指標 branch factor を導入し、量子計算機のシミュレータと実機で LF 不等式の破れを試験）
- 〔検証済〕L. Walleghem, R. Wagner, Y. Yīng, D. Schmid, "Extended Wigner's friend paradoxes do not require nonlocal correlations", Phys. Rev. A **112**, 022212 (2025). https://arxiv.org/abs/2310.06976
- 〔検証済〕L. Walleghem, Y. Yīng, R. Wagner, D. Schmid, "Connecting extended Wigner's friend arguments and noncontextuality", Quantum **9**, 1819 (2025). https://arxiv.org/abs/2409.07537
- 〔検証済〕C. L. Jones, M. P. Mueller, "On the significance of Wigner's Friend in contexts beyond quantum foundations", Quantum **10**, 2147 (2026). https://arxiv.org/abs/2402.08727
- 〔検証済〕V. Vilasini, M. P. Woods, "General Quantum Circuit Framework for Extended Wigner's Friend Scenarios: Logically and Causally Consistent Reasoning without Absolute Measurement Events", Phys. Rev. X **16**, 031062 (2026). https://doi.org/10.1103/nqbv-6qgr ／ https://arxiv.org/abs/2209.09281
- 〔検証済：arXiv〕E. Adlam, https://arxiv.org/abs/2309.03171 （拡張 Wigner の友人が解釈に課す制約の哲学的分析）
- (b) 傾向：(1) 議論の焦点が Frauchiger–Renner から Local Friendliness に移った。(2) 拡張 Wigner の友人の議論を、文脈依存性や因果模型の言葉で統一的に理解する方向に進んでいる。(3) 量子計算機上での「小さな友人」による段階的な検証が始まった。どの解釈が正しいかについての合意は生じていない。

---

## 9. 参照した事典項目・講義ノート

### 9.1 Stanford Encyclopedia of Philosophy（内容を取得して確認したもの）

- "Bell's Theorem"（W. Myrvold, M. Genovese, A. Shimony。初版2004年7月21日、実質改訂2024年1月25日） https://plato.stanford.edu/entries/bell-theorem/
  - 3.3節「On 'local realism'」と第8節（定理への応答の選択肢）が、本ノート第4節の主な典拠である。
- "The Kochen-Specker Theorem"（C. Held。初版2000年9月11日、改訂2022年9月6日） https://plato.stanford.edu/entries/kochen-specker/
- "The Einstein-Podolsky-Rosen Argument in Quantum Theory"（A. Fine。初版2004年5月10日、改訂2017年10月31日） https://plato.stanford.edu/entries/qt-epr/

### 9.2 SEP の関連項目（URL が存在することだけを確認。内容は未読）

- https://plato.stanford.edu/entries/qm-action-distance/ （Action at a Distance in Quantum Mechanics）
- https://plato.stanford.edu/entries/qm-retrocausality/ （Retrocausality in Quantum Mechanics）
- https://plato.stanford.edu/entries/qt-issues/ （Philosophical Issues in Quantum Theory）
- https://plato.stanford.edu/entries/qt-entangle/ （Quantum Entanglement and Information）
- https://plato.stanford.edu/entries/qm-bohm/ 、 https://plato.stanford.edu/entries/qm-manyworlds/ 、 https://plato.stanford.edu/entries/qm-collapse/ 、 https://plato.stanford.edu/entries/qm-copenhagen/ 、 https://plato.stanford.edu/entries/qm-relational/ 、 https://plato.stanford.edu/entries/quantum-bayesian/
- 存在しない項目（404）：`wigners-friend`、`superdeterminism`。これらを SEP の項目として引用しないこと。

### 9.3 講義ノート・オンライン資料

- J. Preskill, Lecture Notes for Physics 219/229 "Quantum Computation"（Caltech）。目次： https://www.preskill.caltech.edu/ph219/index.html 。第4章 "Quantum Entanglement" が Bell 不等式、CHSH、Tsirelson の限界、GHZ を扱う。目次に載っているリンクは http://www.preskill.caltech.edu/ph229/notes/chap4_01.pdf （PDF 自体の取得は未確認。旧 URL `theory.caltech.edu/~preskill/ph219/chap4_01.pdf` は 404）。
- V. Scarani の講義ノート（前掲、 https://arxiv.org/abs/1303.3081 ）。
- Scholarpedia "Bell's theorem"（前掲。局所性重視の立場からの解説であることに注意）。 http://www.scholarpedia.org/article/Bell%27s_theorem
- Wikipedia "Bell test" https://en.wikipedia.org/wiki/Bell_test （実験の年表として便利。数値は一次文献で確認すること）。
- arXiv 論文の HTML 版は `https://ar5iv.labs.arxiv.org/html/<番号>` で読める。

### 9.4 研究者の意識調査

- 〔検証済〕E. Gibney, "Physicists disagree wildly on what quantum mechanics says about reality, Nature survey shows", Nature **643**, 1175–1179 (2025). https://doi.org/10.1038/d41586-025-02342-y
- (c) 「解釈について研究者の合意はない」ことの最新の典拠として使える。調査の具体的な数値（回答者数、各解釈の支持率）は取得できておらず〔未確認〕。本文に数値を書く場合は原記事を確認すること。

### 9.5 日本語文献（すべて〔未確認〕、記憶による）

書誌の確認は別の調査（文献調査D：日本語文献と訳語）に委ねる。候補だけ挙げる。

- 清水明『新版 量子論の基礎』（サイエンス社）：Bell の不等式の章。
- 筒井泉『量子力学の反常識と素粒子の自由意志』（岩波科学ライブラリー）：Bell、Kochen–Specker、自由意志定理の一般向け解説。
- 石坂智・小川朋宏・河内亮周・木村元・林正人『量子情報科学入門』（共立出版）：CHSH と Tsirelson の限界。
- 堀田昌寛『入門 現代の量子力学』（講談社）：Bell 不等式の破れから量子力学を導入する構成。

---

## 10. まとめ

### 10.1 業界の共通認識

- **Bell 不等式は実験で破れている。** 検出と局所性の抜け穴を同時に閉じた実験が、2015年以降、ダイヤモンド NV 中心、光子、中性原子、超伝導回路という独立した4種類の系で成功している。
  - https://arxiv.org/abs/1508.05949 、 https://arxiv.org/abs/1511.03190 、 https://arxiv.org/abs/1511.03189 、 https://arxiv.org/abs/1611.04604 、 https://doi.org/10.1038/s41586-023-05885-0
- **因子分解可能性（局所因果性）と測定独立性を両方満たし、各測定が単一の結果を持つ理論は、量子力学の予言を再現できない。** これは数学的定理であり、異論はない。
  - https://plato.stanford.edu/entries/bell-theorem/ 、 https://arxiv.org/abs/1303.2849
- **決定論は Bell の定理の本質的な仮定ではない。** 確率的な局所模型も同じ不等式を満たす（Clauser–Horne 1974、Fine 1982）。
  - https://doi.org/10.1103/PhysRevD.10.526 、 https://doi.org/10.1103/PhysRevLett.48.291
- **量子相関は信号の送信には使えない。** 相対論の「超光速通信の禁止」とは矛盾しない。
  - https://plato.stanford.edu/entries/bell-theorem/
- **量子相関の強さには上限がある**（CHSH で 2√2）。無信号条件だけならば 4 まで許される。
  - https://doi.org/10.1007/BF00417500 、 https://doi.org/10.1007/BF02058098
- **3次元以上では、文脈に依らない確定値の割り当てはできない**（Kochen–Specker）。隠れた変数理論を作るなら文脈依存的でなければならない。
  - https://plato.stanford.edu/entries/kochen-specker/ 、 https://arxiv.org/abs/2102.13036
- **隠れた変数理論そのものは不可能ではない。** ボーム力学は非局所的かつ文脈依存的な隠れた変数理論として、非相対論的量子力学の予言を再現する。no-go 定理は「隠れた変数理論が持たねばならない性質」を示すものである。
  - https://doi.org/10.1103/RevModPhys.38.447 、 https://arxiv.org/abs/1802.10119
- **超決定論は論理的には排除できない。** 宇宙 Bell テストは、相関が仕込まれうる時空領域を狭めるだけである。
  - https://arxiv.org/abs/1808.05966 、 https://arxiv.org/abs/1407.0363
- **Leggett–Garg 不等式の破れは多くの系で観測されているが、Bell テストと同じ意味での抜け穴なしの検証はない**（不器用さの抜け穴）。
  - https://arxiv.org/abs/1304.5133
- **PBR 定理は、存在論的模型の枠組みと準備独立性の下で、ψ-epistemic 模型を排除する。** 導出の正しさに異論はない。
  - https://arxiv.org/abs/1111.3328 、 https://arxiv.org/abs/1409.1570
- **解釈についての合意はない。**
  - https://doi.org/10.1038/d41586-025-02342-y

### 10.2 論争のある点

- **Bell の定理が否定したのは「局所性」か「局所実在論」か。** 一方（Norsen、Maudlin、Goldstein ら）は、EPR の議論と合わせれば前提は局所性だけであり、自然は非局所的だと結論する。他方（Werner、Żukowski–Brukner ら）は、古典的な隠れた変数による記述という仮定（「実在論」「古典性」）を捨てれば局所性は保たれると主張する。Wiseman は、両陣営が「局所性」を別の意味で使っていると整理する。
  - https://arxiv.org/abs/quant-ph/0607057 、 https://arxiv.org/abs/1408.1826 、 https://arxiv.org/abs/1501.04618 、 https://arxiv.org/abs/1411.2120 、 https://arxiv.org/abs/1402.0351 、 https://plato.stanford.edu/entries/bell-theorem/
- **Bell の1964年論文は何を仮定していたか。** 決定論を仮定した（Wiseman）のか、局所性から導いた（Norsen、Maudlin）のか。
  - https://arxiv.org/abs/1402.0351 、 https://arxiv.org/abs/1503.05017 、 https://arxiv.org/abs/1503.06978 、 https://arxiv.org/abs/1501.03521
- **結果独立性の破れは「非局所性」か。** Shimony の「平和共存」論と、それへの批判。
  - https://plato.stanford.edu/entries/qm-action-distance/ 、 https://doi.org/10.2307/2214878
- **エヴェレット解釈、QBism、関係的量子力学、整合歴史は本当に局所的か。** それぞれの擁護者はそう主張するが、その「局所性」が Bell の意味と同じかどうかに異論がある。
  - https://arxiv.org/abs/quant-ph/9906007 、 https://arxiv.org/abs/1311.5253 、 https://arxiv.org/abs/1901.07050
- **超決定論は科学的に真剣な選択肢か。**
  - https://arxiv.org/abs/1912.06462 、 https://doi.org/10.1038/s41567-022-01831-5 、 https://arxiv.org/abs/1405.1548
- **von Neumann の証明は誤りだったのか。**
  - https://arxiv.org/abs/1006.0499
- **Kochen–Specker の定理は有限精度の実験で検証できるか**（MKC 論争）。また、文脈依存性の定義は Kochen–Specker 型と Spekkens 型のどちらを採るべきか。
  - https://plato.stanford.edu/entries/kochen-specker/ 、 https://arxiv.org/abs/quant-ph/0406166 、 https://arxiv.org/abs/2102.13036
- **Leggett–Garg 不等式の破れは何を排除するのか。** 巨視的実在論そのものか、その特定の型だけか。
  - https://arxiv.org/abs/1412.6139
- **PBR の準備独立性、Colbeck–Renner の「自由選択」は妥当な仮定か。** とくに Colbeck–Renner の「量子論の拡張は不可能」という結論は、仮定が強すぎるという批判がある。
  - https://arxiv.org/abs/1409.1570 、 https://arxiv.org/abs/1005.5173
- **Frauchiger–Renner の議論は何を示したのか。** 新しい制約か、既知の測定問題の言い換えか、不当な推論の組合せか。
  - https://arxiv.org/abs/1604.07422 、 https://arxiv.org/abs/2106.05314 、 https://arxiv.org/abs/2308.16220
- **光子を「観測者」とする実験（Proietti 2019、Bong 2020）は、Wigner の友人の検証と呼べるか。** どの程度の系なら「観測者」か。
  - https://arxiv.org/abs/1902.05080 、 https://arxiv.org/abs/1907.05607 、 https://arxiv.org/abs/2209.08491

### 10.3 初学者が誤解しやすい点

- **「Bell の定理は隠れた変数理論を否定した」** → 否定されたのは「局所的な」隠れた変数理論である。非局所的な隠れた変数理論（ボーム力学）は生きている。Bell 自身がボーム力学の支持者だった。
  - https://plato.stanford.edu/entries/bell-theorem/ 、 https://plato.stanford.edu/entries/qm-bohm/
- **「Bell の定理は決定論を否定した」「Einstein の『神はサイコロを振らない』が否定された」** → 定理は決定論を仮定に含まない。確率的でも局所的なら不等式を満たす。Einstein の主な懸念も決定論より局所性・分離可能性だった。
  - https://doi.org/10.1103/PhysRevD.10.526 、 https://plato.stanford.edu/entries/qt-epr/
- **「エンタングルメントを使えば超光速で情報を送れる」** → 送れない。片側の統計は、相手が何を測っても変わらない。
  - https://plato.stanford.edu/entries/bell-theorem/
- **「EPR は量子力学が間違っていると主張した」** → 主張は「不完全」である。予言の正しさは認めていた。
  - https://plato.stanford.edu/entries/qt-epr/
- **「エンタングルメントは、左右の手袋を別々の箱に入れたのと同じだ」** → その種の説明（あらかじめ決まった値の相関）がまさに局所的な隠れた変数模型であり、Bell 不等式を満たすので実験と合わない。Bell の「Bertlmann の靴下」はこの違いを説明するための題材である。
  - https://doi.org/10.1051/jphyscol:1981202
- **「エンタングルしていれば必ず Bell 不等式を破る」** → 純粋状態では正しいが、混合状態では、エンタングルしていても局所模型を持つものがある（Werner 状態）。
  - https://arxiv.org/abs/1303.2849
- **「エンタングルメントが観測された = Bell テストが行われた」** → 違う。加速器でのトップクォーク対のエンタングルメント観測（2024年）は Bell テストではない。
  - https://arxiv.org/abs/2311.07288
- **「抜け穴なしの実験で、すべての抜け穴が閉じた」** → 閉じたのは検出と局所性（および実際的な意味での選択の自由）である。超決定論は原理的に閉じられない。
  - https://arxiv.org/abs/1407.0363
- **「1982年の Aspect の実験で決着した」** → 設定の切替は周期的で、検出効率も低かった。抜け穴なしの実験は2015年である。
  - https://plato.stanford.edu/entries/bell-theorem/ 、 https://en.wikipedia.org/wiki/Aspect%27s_experiment
- **「破れが大きいほど、あるいは S が 2√2 に近いほど、良い実験だ」** → 重要なのは統計的有意性と閉じた抜け穴である。Storz 2023 は S ≈ 2.07 だが p < 10⁻¹⁰⁸、Hensen 2015 は S ≈ 2.42 だが p = 0.039。
  - https://doi.org/10.1038/s41586-023-05885-0 、 https://arxiv.org/abs/1508.05949
- **「文脈依存性とは、測定が系を乱すことだ」** → 違う。文脈依存性は、同時に測れる（互いに乱さない）観測量の組の取り方に値が依存することを指す。
  - https://plato.stanford.edu/entries/kochen-specker/
- **「Kochen–Specker の定理は Bell の定理の特殊な場合だ（あるいはその逆）」** → 仮定が違う。KS は状態にも空間的分離にも依らないが、文脈非依存性という、物理的な根拠が局所性ほど明確でない仮定を使う。Bell の定理は、文脈非依存性を局所性によって正当化した場合とみなせる。
  - https://arxiv.org/abs/1802.10119
- **「PBR 定理は波動関数が実在することを証明した」** → 存在論的模型の枠組みと準備独立性を認めた場合の結論である。枠組みを採らない解釈には及ばない。
  - https://arxiv.org/abs/1409.1570
- **「Wigner の友人の実験で、客観的実在がないことが示された」** → 実験の「友人」は光子である。結論は、光子を観測者とみなすかどうかに依る。
  - https://arxiv.org/abs/1902.05080 、 https://arxiv.org/abs/2308.16220
- **「Leggett–Garg 不等式の破れは、猫のような巨視的物体の重ね合わせを実証した」** → 実験の多くは微視的な系か、少数の自由度の系である。また測定の侵襲性による説明を完全には排除できていない。
  - https://arxiv.org/abs/1304.5133
- **「2022年のノーベル賞は、Einstein が間違っていたことを証明した業績に与えられた」** → 授賞理由は Bell 不等式の破れの確立と量子情報科学の開拓である。局所的な隠れた変数理論という、Einstein が望んだ型の理論が否定されたのは事実だが、「何が否定されたか」の解釈は 10.2 のとおり分かれる。
  - https://www.nobelprize.org/prizes/physics/2022/summary/

---

## 11. 未確認事項の一覧と、記憶と違っていた点

### 11.1 本文で使う前に原典確認が必要なもの〔未確認〕

- Freedman–Clauser 1972 の測定値（δ の値）
- Aspect–Grangier–Roger 1982 の S = 2.697 ± 0.015、Aspect–Dalibard–Roger 1982 の「5σ」
- Garg–Mermin 1987、Eberhard 1993 の書誌（検出効率の閾値 82.8%、2/3 の原典）
- Tsirelson 1987/1993、Landau 1987 の書誌
- Shimony 1986 "Events and processes in the quantum world" の書誌
- Bell 1990 "La nouvelle cuisine" の書誌
- Bohm 1951 *Quantum Theory* の該当章・節
- Wigner 1961 の原書ページ（284–302）、Wigner が後年立場を変えたことの出典
- Frauchiger–Renner 論文中の解釈対応表の表番号
- Bong et al. 2020 の実験数値、「2設定では LF 不等式と Bell 不等式が一致する」という記述（記憶による）
- 自由意志定理への批判論文の書誌
- Nature 2025 年調査の具体的な数値
- Schmid–Yīng–Leifer 総説の査読誌掲載の有無
- Preskill 講義ノート第4章 PDF の取得可否
- 第9.5節の日本語文献すべて
- nobelprize.org の各ページは WebFetch では 403 で取得できなかった。受賞者と授賞理由は公式 API で確認した。

### 11.2 記憶と違っていた点（検証で訂正したもの）

- Nature の2025年調査記事のページは **643, 1175–1179**（1157 ではない）。
- Zhang et al. の DIQKD 論文は **Nature 607, 687–691 (2022)**、出版時の題名は "A device-independent quantum key distribution system for distant users"。arXiv の journal-ref 欄は巻を 609 と誤記している。
- Werner の J. Phys. A 掲載論文は **"Comment on 'What Bell did'"（47, 424011）**。"What Maudlin replied to"（arXiv:1411.2120）はそれとは別の、後の文書である。
- Mazurek et al. の出版時の題名は "…without **unphysical** idealizations"（arXiv 版は "unwarranted"）。
- Giustina et al. 2015 の p 値は arXiv 要旨で **3.74 × 10⁻³¹**。SEP の要約では 3.4 × 10⁻³¹ と表示される。
- Nurgalieva–Renner の総説は巻号上は **Contemp. Phys. 61(3), 2020**、オンライン公開は2021年。
- SEP "Bell's Theorem" は **2024年1月に実質改訂**され、Storz 2023 を含む。
- Popescu–Rohrlich の1994年論文と、arXiv:quant-ph/9508009（Rohrlich–Popescu "Nonlocality as an axiom for quantum theory"）は別の論文である。
- SEP には Wigner の友人と超決定論の独立項目はない。
- Aspect 1982 の時間変化型実験の設定切替は乱数ではなく周期的だった（SEP で確認）。
