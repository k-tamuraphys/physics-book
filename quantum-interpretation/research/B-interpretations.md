# 文献ノートB：量子力学の諸解釈と観測問題の定式化

作成日：2026-11-23　／　対象：教科書『量子力学の解釈問題』（古典力学既習・量子力学未習の学部生向け）

## 0. 調査方法と信頼度についての注意

- **Web検索ツールはこの環境で使用不可だった**（"Web search is not allowed in this environment (access denied)"）。そのため検証は、既知のURL（arXiv の abs ページと ar5iv 全文、Stanford Encyclopedia of Philosophy (SEP)、出版社ページ、Wikipedia、Nature の公開補足資料）を直接取得する方法で行った。検索エンジン経由の網羅的確認はしていない。
- 各文献の書誌の末尾に検証元を示す。記号の意味は次のとおり。
  - **[確認]**：arXiv・出版社ページ・SEP の文献表のいずれかで書誌を照合した。
  - **[二次確認]**：SEP や Wikipedia など二次資料の文献表でのみ照合した（原典ページは未取得）。
  - **[未確認]**：記憶に基づく。本文で引用する前に必ず再確認すること。
- 一次文献の「要点」は、原典の全文を読んだものと、SEP・レビュー経由の要約とが混在する。古典（von Neumann 1932、Bohr、Heisenberg など）は原典を今回取得しておらず、SEP と歴史研究（Howard、Camilleri、Landsman、Zinkernagel）に依拠した。
- Nature 2025 調査の記事本文は有料のため読めていない。数値はすべて Nature が公開した生データ（CSV）を筆者が再集計したものである（6.1節）。記事本文の表現とは小数点以下で食い違う可能性がある。
- 404・403 で取得できなかったもの：philsci-archive、philpapers、iopscience、nobelprize.org。該当項目は [未確認] とした。
- 日本語の教科書・訳書の書誌は本ノートでは扱っていない（別担当D）。

---

## 1. 観測問題の定式化

### 1.1 von Neumann 1932

- **書誌**：von Neumann, J. (1932) *Mathematische Grundlagen der Quantenmechanik*, Berlin: Springer. 英訳：R. T. Beyer 訳 *Mathematical Foundations of Quantum Mechanics*, Princeton University Press, 1955. [二次確認：SEP qt-issues https://plato.stanford.edu/entries/qt-issues/]
- **(a) 要点**：状態の時間変化を二種類に分けた。過程1は測定に伴う非因果的・不連続な変化（射影）、過程2は Schrödinger 方程式に従う因果的・連続的な変化。測定器も量子力学で記述すると、対象と測定器が絡み合うだけで結果は確定しない（von Neumann 鎖）。鎖のどこで過程1を適用しても、観測者が得る統計は変わらないことを示した（切断の移動可能性）。
- **(b) 位置付け**：観測問題の標準的な数学的定式化の出発点。教科書的な「射影仮説」の原型（Dirac 1930 とあわせて「Dirac–von Neumann 流」と呼ばれる）。
- **(c) 教科書で使える点**：
  - 「切断はどこに置いても予測が同じ」という結果は、切断が恣意的であることの証明であると同時に、「ではいつ過程1が起きるのか」を理論が定めていないことの表明でもある。
  - SEP qt-issues は、von Neumann 自身の立場と Wigner の「意識が収縮を起こす」説を混同しないよう注意している。von Neumann は鎖の終端に観測者の主観的知覚を置いたが、意識が物理的に波束を収縮させると主張したわけではない、という読みが有力。
  - SEP qt-issues によれば、収縮の考えは1927年 Solvay 会議や Heisenberg 1930 ですでに議論され、Dirac は「跳躍」を物理的過程として扱った。

### 1.2 Schrödinger 1935（猫）

- **書誌**：Schrödinger, E. (1935) "Die gegenwärtige Situation in der Quantenmechanik", *Naturwissenschaften* 23: 807–812, 823–828, 844–849. 英訳：Trimmer, J. D. (1980) *Proc. Am. Phil. Soc.* 124: 323–338. [二次確認：SEP qt-epr https://plato.stanford.edu/entries/qt-epr/]
- **(a) 要点**：ミクロな不確定性（原子核の崩壊）が、相互作用を通じてマクロな不確定性（猫の生死）に移されることを示す。Schrödinger はこれを「滑稽な事例」と呼び、波動関数を現実の完全な記述とみなすことへの反証として提示した。同じ論文で「もつれ（Verschränkung）」の語を導入。
- **(b) 位置付け**：EPR 論文（1935）を受けて書かれた総説。SEP qt-epr によれば、猫は Einstein の1935年8月8日付書簡の「火薬樽」の例に触発されている。
- **(c) 教科書で使える点**：猫は「猫が生きていて同時に死んでいる」ことを主張する例ではなく、「そう言わざるを得なくなる記述は不完全ではないか」という背理法的な議論である。初学者の誤解の典型（8.3節）。

### 1.3 Wigner 1961（Wigner の友人）

- **書誌**：Wigner, E. P. (1961) "Remarks on the Mind-Body Question", in I. J. Good (ed.), *The Scientist Speculates*, London: Heinemann. 再録：*The Collected Works of Eugene Paul Wigner*, vol. B/6, Springer 1995, pp. 247–260, doi:10.1007/978-3-642-78374-6_20. [二次確認：https://en.wikipedia.org/wiki/Wigner%27s_friend]
- **注意（書誌の揺れ）**：原本の頁は資料により異なる。SEP qt-issues は「1962年、pp. 284–320」とし、筆者の記憶では pp. 284–302。刊行年も 1961／1962 の両方が流通している。引用時は現物確認が必要。[未確認]
- **(a) 要点**：実験室内の友人が測定を行い、外の Wigner が実験室全体を量子力学で記述すると、友人にとっては結果が確定しているのに、Wigner にとっては重ね合わせのままになる。Wigner は当時、意識をもつ観測者のところで線形性が破れると考えた。
- **(b) 位置付け**：「誰にとっての収縮か」を問う思考実験の原型。Wigner 自身は後年（1970年代以降、デコヒーレンスの考えを受けて）意識説を放棄した。
- **(c) 教科書で使える点**：近年の「拡張 Wigner の友人」no-go 定理（1.9節）の出発点。Heisenberg 切断を「友人の内側」に置くか「外側」に置くかで記述が食い違う、という形で切断の問題を可視化できる。

### 1.4 Bell 1990 "Against 'measurement'"

- **書誌**：Bell, J. S. (1990) "Against 'measurement'", *Physics World* 3(8): 33–40, doi:10.1088/2058-7058/3/8/26. 再録：Bell, *Speakable and Unspeakable in Quantum Mechanics*, 2nd ed., CUP 2004, pp. 213–231. [二次確認：SEP qt-issues。Wikipedia は終頁を41とする]
- **(a) 要点**：「測定」「観測者」「装置」「系」「環境」といった語は、基礎理論の定式化に現れるべきではないと主張。Dirac、Landau–Lifshitz、Gottfried、van Kampen の教科書的議論を検討し、いずれも「実用上は十分（FAPP: for all practical purposes）」にとどまると批判した。系と装置の境界を「shifty split（ずれ動く分割）」と呼んだ。
- **(b) 位置付け**：観測問題を「解釈の好みの問題」ではなく「理論の定式化の曖昧さの問題」として提示した論文として、基礎論で最も引用される文章の一つ。
- **(c) 教科書で使える点**：
  - Bell の二者択一「波動関数がすべてではない（隠れた変数）か、Schrödinger 方程式が正しくない（収縮理論）か」。SEP qt-issues はこの枠組みで解釈を三分類する（7.1節）。
  - Bell はボーム力学と GRW を「正確な（exact）」理論の例として挙げた。多世界解釈には懐疑的だった。
  - 「FAPP」「shifty split」「beable（存在可能量）」は訳語を決めて本文で使う価値がある。

### 1.5 Maudlin 1995 "Three measurement problems"

- **書誌**：Maudlin, T. (1995) "Three measurement problems", *Topoi* 14: 7–15, doi:10.1007/BF00763473. [確認：Springer https://link.springer.com/article/10.1007/BF00763473]
- **(a) 要点**：次の三つの主張は同時には成り立たない（三つ組の矛盾）。(A) 波動関数は系の物理的性質をすべて定める（完全性）。(B) 波動関数は常に線形な方程式に従って発展する。(C) 測定は確定した結果をもつ。Maudlin はこれを「結果の問題」と呼び、さらに「統計の問題」「効果の問題（測定後の状態）」を区別した。要旨では、実際に見込みがあるのは収縮理論と隠れた変数理論だけで、解決には新しい物理が要ると結論する。
- **(b) 位置付け**：解釈を「どの前提を捨てるか」で分類する際の標準的参照点。哲学寄りの文献で広く使われる。
- **(c) 教科書で使える点**：(A) を捨てる＝ボーム力学など、(B) を捨てる＝収縮理論、(C) を捨てる＝多世界解釈、という対応が明快。ただし QBism・関係的量子力学・Bohr 流は、三つ組の前提にある「波動関数は系の物理的状態を表す」という共通の前提そのものを退けるので、三択にきれいには収まらない点を補足すべき。
- **注**：三つ組の文言 (A)(B)(C) は今回原文を取得できず、記憶と二次資料による。[未確認：正確な文言]

### 1.6 Leggett の定式化（巨視的実在論）

- **書誌**：
  - Leggett, A. J. & Garg, A. (1985) "Quantum mechanics versus macroscopic realism: Is the flux there when nobody looks?", *Phys. Rev. Lett.* 54(9): 857–860, doi:10.1103/PhysRevLett.54.857. [二次確認：https://en.wikipedia.org/wiki/Leggett%E2%80%93Garg_inequality]
  - Leggett, A. J. (2002) "Testing the limits of quantum mechanics: motivation, state of play, prospects", *J. Phys.: Condens. Matter* 14(15): R415–R451, doi:10.1088/0953-8984/14/15/201. [二次確認]
  - Emary, C., Lambert, N. & Nori, F. (2014) "Leggett–Garg inequalities", *Rep. Prog. Phys.* 77: 016001, arXiv:1304.5133. [二次確認]
  - Leggett (2005) "The quantum measurement problem", *Science* 307: 871–872；Leggett (1980) *Prog. Theor. Phys. Suppl.* 69: 80。[未確認]
- **(a) 要点**：Leggett は観測問題を「量子力学はマクロな世界まで外挿できるのか」という実験的問いに言い換えた。巨視的実在論＝(i) マクロな系は常に巨視的に区別できる状態のどれか一つにある、(ii) その状態は原理的に乱さずに測定できる。この二つから Leggett–Garg 不等式（時間版の Bell 不等式）が導かれ、量子力学はこれを破る。
- **(b) 位置付け**：解釈論争を実験プログラム（SQUID、超伝導量子ビット、巨大分子干渉）に接続した。2025年 Nobel 物理学賞（Clarke、Devoret、Martinis；電気回路における巨視的量子トンネルとエネルギー量子化）は、この路線の実験的出発点への授賞である（受賞者は確認済み、授賞理由の文言は [未確認]）。
- **(c) 教科書で使える点**：Leggett の論点は「デコヒーレンスは干渉項が見えなくなることを説明するが、どれか一つの結果が実現することは説明しない」。収縮理論の検証実験（4.6節）と直結する。

### 1.7 Bub–Pitowsky "Two dogmas about quantum mechanics"

- **書誌**：Bub, J. & Pitowsky, I. (2010) "Two dogmas about quantum mechanics", in Saunders, Barrett, Kent & Wallace (eds.), *Many Worlds? Everett, Quantum Theory, & Reality*, OUP, pp. 433–459 [頁は未確認]. arXiv:0712.4258. [確認：https://arxiv.org/abs/0712.4258]
- **(a) 要点**：二つのドグマを退ける。第一（Bell のドグマ）：測定は理論の中で原始的概念として現れてはならず、力学的に分析されねばならない。第二：量子状態は物理的実在を表す。両方を捨てると、観測問題の手に負えない部分である「大きな（big）観測問題」は擬似問題になる（ここまで要旨で確認）。本文では、big＝個々の測定でなぜ確定した結果が生じるか、small＝なぜマクロな世界が古典的（Boole 的）に見えるか、と定義され、後者はデコヒーレンスで扱えるとされる。また Hilbert 空間は、特殊相対論における Minkowski 時空と同様に、事象の確率的構造を定める運動学的枠組みとみなされる（この二文は記憶による。要旨には small の定義がない）。[未確認：本文の定義]
- **(b) 位置付け**：情報論的解釈の代表的定式化。big／small の区別は他の立場の論者にも広く借用されている。
- **(c) 教科書で使える点**：「デコヒーレンスが解くのは small の方だけ」という整理は、デコヒーレンスの章での誤解防止に有効。

### 1.8 Brukner 2015 "On the quantum measurement problem"

- **書誌**：Brukner, Č. (2017) "On the quantum measurement problem", in Bertlmann & Zeilinger (eds.), *Quantum [Un]Speakables II*, Springer, doi:10.1007/978-3-319-38987-5 [章の頁 pp. 95–117 は未確認]. arXiv:1507.05255. [確認：https://arxiv.org/abs/1507.05255]
- **(a) 要点**（要旨で確認）：コペンハーゲン解釈の伝統に立つと明言したうえで、三つの仮定を置く。(i) 量子状態は（現実の、または仮想的な）観測者の知識の表現である。(ii) 測定は確定した結果をもつ（一つの結果だけが起きる）。(iii) 量子論は普遍的で、測定の不可逆性は実用上のものにすぎない。これらを Deutsch 版の Wigner の友人（友人は「確定した結果を見た」ことだけを Wigner に伝える）で検討し、Wigner と友人に共通の「世界の事実」を想定すると隠れた変数プログラムと同じ困難に陥る、「事実」は観測者に相対的にしか存在できない、と結論する。
- **注**：本文で Brukner は観測問題を「小さな問題（なぜ特定の結果が出るか）」と「大きな問題（何が測定を測定たらしめるか）」に分けていたと記憶するが、要旨には現れず、今回は本文で確認できていない。[未確認]
- **(b) 位置付け**：2018年の "A no-go theorem for observer-independent facts"（*Entropy* 20(5): 350）および拡張 Wigner の友人の研究の起点。
- **(c) 教科書で使える点**：三つの仮定 (i)〜(iii) は、「コペンハーゲン系の立場を現代的に述べるとこうなる」という見本として使える。Bub–Pitowsky と Brukner とでは big／small の割り当てが一致しないと記憶しているので、この用語を本文に導入する場合は、両論文の本文を確認したうえで、どちらの用法かを明記すること。

### 1.9 拡張 Wigner の友人（2016年以降）

- **書誌**：
  - Frauchiger, D. & Renner, R. (2018) "Quantum theory cannot consistently describe the use of itself", *Nat. Commun.* 9: 3711, arXiv:1604.07422. [確認]
  - Bong, K.-W. et al. (2020) "A strong no-go theorem on the Wigner's friend paradox", *Nat. Phys.* 16: 1199–1205, arXiv:1907.05607, doi:10.1038/s41567-020-0990-x. [確認]
  - Proietti, M. et al. (2019) "Experimental test of local observer independence", *Sci. Adv.* 5: eaaw9832. [二次確認]
  - Schmid, D., Yīng, Y. & Leifer, M. (2023) "A review and analysis of six extended Wigner's friend arguments", arXiv:2308.16220（arXiv 上に掲載誌情報なし）. [確認]
- **(a) 要点**：Bong らの「Local Friendliness」定理は、(i) 超決定論の否定、(ii) 局所性、(iii) 観測された事象の絶対性、の三つを同時には保てないことを示す。Bell の定理より仮定が弱く、したがって結論が強い。
- **(c) 教科書で使える点**：「どの仮定を捨てるか」による分類の最新版。多世界・QBism・関係的量子力学は (iii) を、ボーム力学は (ii) を、超決定論は (i) を捨てる。詳細は別ノートA（no-go 定理）に譲る。

---

## 2. コペンハーゲン解釈

### 2.1 Bohr の一次文献

- **書誌**：
  - Bohr, N. (1928) "The Quantum Postulate and the Recent Development of Atomic Theory", *Nature* 121(3050): 580–590, doi:10.1038/121580a0.（1927年9月 Como 講演の刊行版）[二次確認：SEP qm-copenhagen]
  - Bohr, N. (1935) "Can Quantum-Mechanical Description of Physical Reality be Considered Complete?", *Phys. Rev.* 48(8): 696–702, doi:10.1103/PhysRev.48.696. [二次確認]
  - Bohr, N. (1949) "Discussion with Einstein on Epistemological Problems in Atomic Physics", in P. A. Schilpp (ed.), *Albert Einstein: Philosopher-Scientist*, Evanston: Library of Living Philosophers, pp. 199–241（SEP qt-uncertainty は 201–241 とする）. [二次確認]
- **(a) 要点**：
  - 1928：作用量子の存在（量子仮説）のため、対象と測定手段の相互作用を任意に小さくできず、時空的記述と因果的記述（エネルギー・運動量保存）は同時には適用できない。両者は「相補的」である。
  - 1935：EPR の「実在の要素」の基準には曖昧さがある。ある量を予言できるための実験条件そのものが、その量について語ることの意味を定める。力学的な擾乱ではなく、「将来の振る舞いに関する予言の型を定める条件への影響」が問題だとした。
  - 1949：Einstein との論争の回顧。実験装置と結果は古典的概念を用いた日常言語で記述されなければならない、現象とは実験配置全体を含めた観測のことである、と定式化した。
- **(b) 位置付け**：相補性と「古典的概念の不可欠性」の原典。ただし Bohr の文章は難解で、解釈は現在も分かれる。
- **(c) 教科書で使える点**（SEP qm-copenhagen, Faye, 2024年改訂 https://plato.stanford.edu/entries/qm-copenhagen/ による）：
  - Bohr は波束の収縮を物理過程として論じていない。波動関数は「記号的（symbolic）」であって、絵画的な表現ではないとした。
  - Bohr にとって切断はミクロ／マクロの境界ではない。どこまでを対象とし、どこからを測定装置として古典的に記述するかは、実験の文脈に依存する。
  - 古典的概念が必要な理由は、実験結果を曖昧さなく他者に伝達するためであり、「マクロな物体は量子力学に従わない」という主張ではない。

### 2.2 Heisenberg の一次文献

- **書誌**：
  - Heisenberg, W. (1927) "Über den anschaulichen Inhalt der quantentheoretischen Kinematik und Mechanik", *Z. Phys.* 43: 172–198. 英訳は Wheeler & Zurek (eds.) *Quantum Theory and Measurement*, Princeton UP 1983, pp. 62–84. [二次確認：SEP qt-uncertainty https://plato.stanford.edu/entries/qt-uncertainty/]
  - Heisenberg, W. (1930) *Die Physikalischen Prinzipien der Quantentheorie*, Leipzig: Hirzel. [二次確認]
  - Heisenberg, W. (1955) "The Development of the Interpretation of the Quantum Theory", in W. Pauli (ed.), *Niels Bohr and the Development of Physics*, London: Pergamon, pp. 12–29. [二次確認]
  - Heisenberg, W. (1958) *Physics and Philosophy: The Revolution in Modern Science*, New York: Harper / London: Allen & Unwin. [二次確認]
- **(a) 要点**：
  - 1927：γ線顕微鏡の思考実験で、位置の測定が運動量を乱すことから不確定性関係を論じた。SEP qt-uncertainty によれば、Heisenberg は「擾乱」と「測定が値を作り出す」という読みを用い、Bohr は擾乱の描像を退けて「相補的な古典的記述を同時に定義できないこと」の表現だとした。
  - 1955：「コペンハーゲン解釈」という語を用いて、Bohm らの批判に対抗する統一的立場を描いた。
  - 1958：確率関数は「可能性（potentia）」を表し、観測によって可能から現実への移行が起きると述べた。収縮を Bohr より実在論的に扱っている。
- **(c) 教科書で使える点**：不確定性関係の「擾乱による説明」は Heisenberg の初期の説明で、Bohr の理解とも現代の定式化（Robertson の不等式は状態の統計的広がりについての関係）とも異なる。

### 2.3 「Heisenberg 切断（Heisenbergscher Schnitt）」の出典

Schlosshauer & Camilleri (2011)（下記2.5、ar5iv https://ar5iv.labs.arxiv.org/html/1009.4072 で本文確認）が挙げる Heisenberg の原典は次のとおり。

| 原典 | 内容 | 状態 |
|---|---|---|
| 1934年の講演（*Philosophic Problems in Nuclear Science*, 1952, pp. 11–26 所収） | 測定装置は古典的に、対象は波動関数で記述する。 | [二次確認] |
| 1935年の論考 "Questions of principle in modern physics"（同書 pp. 41–52） | 分割線は「物理過程のいかなる不連続性も意味しない」。 | [二次確認] |
| 1935年の未公刊原稿 "Ist eine deterministische Ergänzung der Quantenmechanik möglich?"（EPR への応答。W. Pauli, *Wissenschaftlicher Briefwechsel*, vol. II, Springer 1985, pp. 409–418 所収） | 切断（Schnitt）は観測者の側へはいくらでも動かせるが、原子的対象の内側へは動かせない。切断の位置は量子力学の適用にとって決定的である。 | [二次確認] |

- 上記1935年原稿の英訳と分析は、Bacciagaluppi & Crull (2009) "Heisenberg (and Schrödinger, and Pauli) on hidden variables", *Stud. Hist. Phil. Mod. Phys.* 40: 374–382、および両者の著書 *The Einstein Paradox*（CUP）にあるはずだが、今回は取得できなかった。[未確認]
- **Bohr との違い**：Schlosshauer & Camilleri によれば、Heisenberg は後年（1975年の Heelan 宛書簡）、Bohr は切断の位置が実験配置によって一意に定まると考えていた、と回想している。Heisenberg は位置を選べると考え、von Neumann は移動しても統計が変わらないことを証明した。三者の「切断」は同じ概念ではない。
- **注意**：英語版 Wikipedia "Heisenberg cut" の記事（https://en.wikipedia.org/wiki/Heisenberg_cut）は、「1929年 Como 会議」「von Neumann 1933」という年の記載があり（Como は1927年、von Neumann の著書は1932年）、切断を意識と結びつけて説明している。典拠として使わないこと。

### 2.4 歴史研究：「コペンハーゲン解釈」は誰が作ったか

- **Howard 2004**
  - **書誌**：Howard, D. (2004) "Who Invented the 'Copenhagen Interpretation'? A Study in Mythology", *Philosophy of Science* 71(5): 669–682, doi:10.1086/425941. [確認：Cambridge UP のページ]
  - **(a) 要点**：統一された「コペンハーゲン解釈」は1950年代半ばの発明であり、主に Heisenberg に由来する。Bohr の相補性には、波束の収縮も、特権的な主観的観測者も含まれない。この像は、Bohm、Feyerabend、Hanson、Popper といった批判者たちが、それぞれの目的のために広めた。
  - **(b) 位置付け**：「コペンハーゲン解釈は神話である」という見方の標準的典拠。
- **Camilleri 2009**
  - **書誌**：Camilleri, K. (2009) "Constructing the Myth of the Copenhagen Interpretation", *Perspectives on Science* 17(1): 26–57, doi:10.1162/posc.2009.17.1.26. [二次確認]／Camilleri, K. (2009) *Heisenberg and the Interpretation of Quantum Mechanics: The Physicist as Philosopher*, CUP. [二次確認]
  - **(a) 要点**：Howard の議論を引き継ぎ、1950年代の論争（ソ連のマルクス主義的批判、Bohm の隠れた変数理論）の中で、Heisenberg が統一的な「正統」を構成した経緯を跡づける。
- **SEP "Copenhagen Interpretation of Quantum Mechanics"**（Jan Faye；初版2002年5月3日、2024年5月31日改訂）https://plato.stanford.edu/entries/qm-copenhagen/ [確認]
  - Bohr と Heisenberg は完全には合意しておらず、どちらも共同の立場の名称としてこの語を使わなかった。語の登場は1955年頃。
  - von Neumann も切断を部分的に恣意的とみなしたが、過程1の終端に観測者の意識を置いた点で Bohr と異なる。
- **SEP qt-issues**（Myrvold）：「コペンハーゲン解釈」という語は1950年代半ばから使われているが、合意された単一の意味はない。https://plato.stanford.edu/entries/qt-issues/ [確認]
- **その他の基本文献**（いずれも [二次確認]）：Jammer, M. (1974) *The Philosophy of Quantum Mechanics*, Wiley／Beller, M. (1999) *Quantum Dialogue: The Making of a Revolution*, University of Chicago Press／Scheibe, E. (1973) *The Logical Analysis of Quantum Mechanics*, Pergamon／Faye, J. (1991) *Niels Bohr: His Heritage and Legacy*, Kluwer／Faye, J. & Folse, H. (eds.) (2017) *Niels Bohr and the Philosophy of Physics*, Bloomsbury／Howard, D. (1994) "What Makes a Classical Concept Classical?", in Faye & Folse (eds.), *Niels Bohr and Contemporary Philosophy*, Kluwer, pp. 201–229.

### 2.5 Landsman、Zinkernagel、Camilleri–Schlosshauer：切断と古典的概念の現代的検討

- **Landsman 2007 "Between classical and quantum"**
  - **書誌**：Landsman, N. P. (2007) "Between classical and quantum", in J. Butterfield & J. Earman (eds.), *Handbook of the Philosophy of Science, Vol. 2: Philosophy of Physics*, Elsevier, pp. 417–553（SEP は 415–555 とする。頁は [未確認]）. arXiv:quant-ph/0506082. [確認：ar5iv で本文]
  - **(a) 要点**：Heisenberg 切断はコペンハーゲン解釈にとって中心的である。測定装置は「あたかも」古典的であるかのように扱われるのであって、これは存在論ではなく認識論上の措置である。切断は von Neumann 鎖の二段階版（第二の環が古典的）として理解でき、その位置は、量子的記述と古典的記述が一致する領域の中でなら任意に選べる（Bohr 1935 の条件）。ミクロ／マクロの区別が原理なのではない。Pauli（1949）も切断の位置は部分的に恣意的で実用的に選ばれると述べた。Bohr と Heisenberg の間には鋭い相違があり、共同の教義はなかった。
  - **(b) 位置付け**：古典極限・デコヒーレンス・コペンハーゲン解釈の関係についての、数理物理学者による最も詳しいレビュー。
- **Landsman 2006**：Landsman, N. P. (2006) "When champions meet: Rethinking the Bohr–Einstein debate", *Stud. Hist. Phil. Mod. Phys.* 37: 212–242. [二次確認]（依頼にあった「Landsman 2006」はこの論文か上記レビューの arXiv 版のいずれかを指すと思われる。）
- **Zinkernagel 2016**
  - **書誌**：Zinkernagel, H. (2016) "Niels Bohr on the wave function and the classical/quantum divide", *Stud. Hist. Phil. Mod. Phys.* 53: 9–19, arXiv:1603.00353, doi:10.1016/j.shpsb.2015.11.001. [確認]
  - **(a) 要点**：Bohr の波動関数観は、ψ-epistemic でも ψ-ontic でもなく「記号的」である。古典的記述と量子的記述は相互に依存しあい、どちらか一方を基礎とすることはできない（量子基礎主義の否定）。Bohr が収縮をどう考えたかについて新しい資料的証拠を示す。
  - 関連：Zinkernagel, H. (2015) "Are we living in a quantum world? Bohr and quantum fundamentalism", in Aaserud & Kragh (eds.), *One Hundred Years of the Bohr Atom*, pp. 419–434. [二次確認]
- **Camilleri & Schlosshauer 2015／Schlosshauer & Camilleri 2011**
  - **書誌**：Camilleri, K. & Schlosshauer, M. (2015) "Niels Bohr as philosopher of experiment: Does decoherence theory challenge Bohr's doctrine of classical concepts?", *Stud. Hist. Phil. Mod. Phys.* 49: 73–83, arXiv:1502.06547. [確認]／Schlosshauer, M. & Camilleri, K. (2011) "What classicality? Decoherence and Bohr's classical concepts", *AIP Conf. Proc.* 1327: 26–35, arXiv:1009.4072. [確認]
  - **(a) 要点**：Bohr の古典的概念の教義は、古典的世界の物理的起源についての主張ではなく、実験という営みの認識論的条件についての主張である。したがってデコヒーレンス理論は Bohr を反駁もしないし、単独で正当化もしない。切断を「環境との絡み合いによって干渉が実質的に観測できなくなる場所」と読み替えるなら、デコヒーレンスは切断を説明し定量化する。

### 2.6 「教科書的（正統）解釈」と "Shut up and calculate"

- **Dirac–von Neumann 流の教科書的解釈**：状態ベクトルは系の完全な記述であり、測定のときに固有状態へ射影される（射影仮説）、という公理系。これは Bohr の相補性とは別物で、Bohr には収縮の公理がない（2.1、2.4）。現在「コペンハーゲン解釈」と呼ばれているものの多くは、実際にはこちらを指す。
- **Mermin 1989／2004**
  - **書誌**：Mermin, N. D. (1989) "What's Wrong with this Pillow?", *Physics Today* 42(4): 9, doi:10.1063/1.2810963.／Mermin, N. D. (2004) "Could Feynman Have Said This?", *Physics Today* 57(5): 10–11, doi:10.1063/1.1768652. [二次確認：Wikipedia Copenhagen interpretation https://en.wikipedia.org/wiki/Copenhagen_interpretation]
  - **(a) 要点**：1989年のコラムで Mermin は、コペンハーゲン解釈を一言に要約するなら「黙って計算せよ（Shut up and calculate!）」になる、と書いた。2004年のコラムでは、この句が Feynman の言葉として流布していることを取り上げ、出所は自分の1989年の文章だと確認している。
  - **(c) 教科書で使える点**：この句は Feynman の言葉ではない。また Mermin は肯定的な標語としてではなく、戦後の物理学の実用主義的態度を皮肉る形で書いた。Mermin 自身は後に QBism に移った（Mermin (2012) "Fixing the shifty split", *Physics Today* 65(7): 8–10 [二次確認]；Mermin (2014) *Nature* 507: 421–423 [二次確認]）。
- **「解釈は不要」という立場**：Fuchs, C. A. & Peres, A. (2000) "Quantum theory needs no 'interpretation'", *Physics Today* 53(3): 70–71. [二次確認]／Peres, A. (2002) "Popper's experiment and the Copenhagen interpretation", *Stud. Hist. Phil. Mod. Phys.* 33: 23. [二次確認]
- **統計（アンサンブル）解釈**：Ballentine, L. E. (1970) "The Statistical Interpretation of Quantum Mechanics", *Rev. Mod. Phys.* 42: 358–381. [二次確認] 状態ベクトルは個々の系ではなく、同様に準備された系の集団を記述するとする。

---

## 3. 多世界解釈（Everett 解釈）

### 3.1 Everett 1957 と DeWitt

- **書誌**：
  - Everett, H. (1957) "'Relative State' Formulation of Quantum Mechanics", *Rev. Mod. Phys.* 29(3): 454–462, doi:10.1103/RevModPhys.29.454. [二次確認：SEP qm-manyworlds]
  - DeWitt, B. S. (1970) "Quantum Mechanics and Reality", *Physics Today* 23(9): 30–35. [二次確認]
  - DeWitt, B. S. & Graham, N. (eds.) (1973) *The Many-Worlds Interpretation of Quantum Mechanics*, Princeton UP.（Everett の長い学位論文を収録）[二次確認]
- **(a) 要点**：過程1（収縮）を公理から除き、観測者を含む全体系が常に Schrödinger 方程式に従うとする。測定後の全体状態は「対象の各結果」と「それを記録した観測者」の相関した項の重ね合わせであり、観測者の各状態に「相対的に」対象の状態が定まる（相対状態）。Everett 自身は「世界が分裂する」という言い方をしておらず、「多世界」の名称と分岐の描像は DeWitt が広めた。
- **(b) 位置付け**：「量子力学の形式をそのまま宇宙全体に適用する」立場の原点。量子宇宙論と量子情報の研究者に支持が多い。
- **(c) 教科書で使える点**：
  - 捨てる前提：Maudlin の三つ組でいえば (C)「測定は唯一の確定した結果をもつ」。
  - Heisenberg 切断：存在しない。観測者も装置も量子系である。
  - 波動関数の地位：実在的（ψ-ontic）で完全。宇宙の波動関数だけが基本的存在。

### 3.2 現代的 Everett 解釈：デコヒーレンスと創発

- **書誌**：
  - Saunders, S., Barrett, J., Kent, A. & Wallace, D. (eds.) (2010) *Many Worlds? Everett, Quantum Theory, & Reality*, Oxford UP. [二次確認]
  - Wallace, D. (2012) *The Emergent Multiverse: Quantum Theory according to the Everett Interpretation*, Oxford UP. [二次確認]
  - Wallace, D. (2010) "Decoherence and Ontology", in *Many Worlds?*, pp. 53–72. [二次確認]
  - Zurek, W. H. (2003) "Decoherence, einselection, and the quantum origins of the classical", *Rev. Mod. Phys.* 75: 715–775. [二次確認]／Zurek, W. H. (2025) *Decoherence and Quantum Darwinism*, CUP. [二次確認]
- **(a) 要点**：「世界」は基本的な存在ではなく、デコヒーレンスによって近似的に独立に発展する準古典的な分枝として創発する構造である（Wallace）。分枝の数は厳密には定義されない。
- **(c) 教科書で使える点**：SEP qm-manyworlds（Vaidman）によれば、優先基底問題は局所的相互作用とデコヒーレンスによって定まるとされ、もはや深刻とはみなされないことが多い（ただし Hemmo–Shenker 2022 の異論がある）。

### 3.3 確率問題

- **書誌**：
  - Deutsch, D. (1999) "Quantum Theory of Probability and Decisions", *Proc. R. Soc. Lond. A* 455: 3129–3137, arXiv:quant-ph/9906015, doi:10.1098/rspa.1999.0443. [確認]
  - Wallace, D. (2003) *Stud. Hist. Phil. Mod. Phys.* 34: 415–438／(2007) 同 38: 311–332／(2010) "How to Prove the Born Rule", in *Many Worlds?*, pp. 227–263. [二次確認]
  - Zurek, W. H. (2005) "Probabilities from entanglement, Born's rule p_k=|ψ_k|² from envariance", *Phys. Rev. A* 71: 052105, arXiv:quant-ph/0405161. [確認]
  - Sebens, C. T. & Carroll, S. M. (2018) "Self-Locating Uncertainty and the Origin of Probability in Everettian Quantum Mechanics", *Brit. J. Phil. Sci.* 69(1): 25–74, arXiv:1405.7577. [確認]
  - Vaidman, L. (1998) "On schizophrenic experiences of the neutron or why we should believe in the many-worlds interpretation of quantum theory", *Int. Stud. Phil. Sci.* 12: 245–261. [二次確認]／McQueen, K. J. & Vaidman, L. (2019) *Stud. Hist. Phil. Mod. Phys.* 66: 14–23. [二次確認]
  - 批判：Kent, A. (2010) "One World Versus Many: The Inadequacy of Everettian Accounts of Evolution, Probability, and Scientific Confirmation", in *Many Worlds?*, pp. 307–354, arXiv:0905.0624. [確認]／Albert, D. (2010) "Probability in the Everett Picture", in *Many Worlds?*, pp. 355–368. [二次確認]
- **(a) 要点**：すべての結果が起きるのなら、「結果 k が確率 |ψ_k|² で起きる」とは何を意味するのか。問題は二つある。(1) 非整合性問題（incoherence problem；語は Wallace 2003）：すべてが起きる理論で確率を語ること自体に意味があるか。(2) 定量的問題：なぜ分枝の数え上げでなく Born 則の重みなのか。
  - Deutsch–Wallace：合理的な行為者が分岐する状況で賭けをするとき、合理性の公理から、Born 則の重みを確率として扱わなければならないことを導く（決定理論的アプローチ）。
  - Vaidman：測定後、結果を見る前の観測者は「自分がどの分枝にいるか」を知らない（自己位置の不確実性）。
  - Zurek：絡み合った状態の対称性（envariance）から Born 則を導く。
  - Sebens–Carroll：自己位置の不確実性に、「環境の状態は自分の信念に影響しない」という認識論的原理を加えて Born 則を導く。
- **(b) 位置付け**：SEP qm-manyworlds（Lev Vaidman；初版2002年3月24日、**2026年6月17日改訂**）https://plato.stanford.edu/entries/qm-manyworlds/ は、非整合性問題を「おそらく最も深刻な困難」と位置づける。批判として Kent、Albert（決定理論は、結果を見てから賭けを選ぶのでは「遅すぎる」）、Dawid–Thébault 2014/2015、Dawid–Friederich 2020、Gao 2025 を挙げ、典型性（typicality）に基づく代替として Lazarovici 2023、Barrett 2025 を挙げる。[確認]
- **(c) 教科書で使える点**：
  - 未解決の課題は、確率の意味と Born 則の導出。「導出できた」とする側と「循環している」とする側で合意がない。
  - SEP によれば、多世界解釈はボーム力学と実験的に区別できないが、収縮理論とは原理的に区別できる。
  - 関連：Carroll, S. M. & Singh, A. (2019) "Mad-Dog Everettianism: Quantum Mechanics at Its Most Minimal"。[二次確認：書誌詳細は未確認]

---

## 4. ボーム力学と客観的収縮理論

### 4.1 de Broglie 1927 と Bohm 1952

- **書誌**：
  - de Broglie, L. (1928) "La nouvelle dynamique des quanta", in *Électrons et Photons: Rapports et Discussions du Cinquième Conseil de Physique*, Paris: Gauthier-Villars, pp. 105–132.（1927年 Solvay 会議報告）[二次確認：SEP qm-bohm]
  - de Broglie, L. (1927) *J. Phys. Radium* 8: 225–241. [未確認]
  - Bacciagaluppi, G. & Valentini, A. (2009) *Quantum Theory at the Crossroads: Reconsidering the 1927 Solvay Conference*, CUP. [二次確認]
  - Bohm, D. (1952) "A Suggested Interpretation of the Quantum Theory in Terms of 'Hidden' Variables, I and II", *Phys. Rev.* 85(2): 166–179, 180–193, doi:10.1103/PhysRev.85.166. [二次確認]
- **(a) 要点**：粒子は常に確定した位置をもち、その速度は波動関数によって定まる（案内方程式）。波動関数自体は常に Schrödinger 方程式に従う。de Broglie が1927年に多粒子系の一階の力学として提示し、Bohm が1952年に独立に再発見して、測定過程の解析まで含めて完成させた。Bohm は二階の形式（量子ポテンシャル）で書いた。
- **(b) 位置付け**：「隠れた変数理論は不可能」という当時の通念（von Neumann の証明の誤読）に対する具体的反例。Bell が不等式を発見する直接の動機になった。

### 4.2 Dürr–Goldstein–Zanghì と現代的定式化

- **書誌**：
  - Dürr, D., Goldstein, S. & Zanghì, N. (1992) "Quantum Equilibrium and the Origin of Absolute Uncertainty", *J. Stat. Phys.* 67: 843–907, arXiv:quant-ph/0308039. [確認]
  - Valentini, A. (1991) "Signal-locality, uncertainty, and the subquantum H-theorem. I", *Phys. Lett. A* 156: 5–11（SEP 文献表では 158: 1–8 の II とあわせて挙がる。巻・頁は [未確認]）.
  - 教科書：Holland, P. (1993) *The Quantum Theory of Motion*, CUP／Bohm, D. & Hiley, B. (1993) *The Undivided Universe*, Routledge／Dürr, D. & Teufel, S. (2009) *Bohmian Mechanics*, Springer／Norsen, T. (2017) *Foundations of Quantum Mechanics*, Springer／Dürr, D. & Lazarovici, D. (2020) *Understanding Quantum Mechanics*, Springer／Tumulka, R. (2022) *Foundations of Quantum Mechanics*, Springer. [いずれも二次確認]
- **(a) 要点**：粒子配置が |ψ|² に従って分布していれば、その分布は時間発展で保たれる（同変性）。宇宙の典型的な初期配置について、部分系の測定統計は Born 則に一致する（量子平衡仮説）。部分系には「条件付き波動関数」が定義でき、測定のとき実効的に収縮する。測定の公理は不要で、定理として導かれる。
- **(c) 教科書で使える点**（SEP "Bohmian Mechanics"、Sheldon Goldstein；初版2001年10月26日、**2025年9月20日改訂** https://plato.stanford.edu/entries/qm-bohm/ [確認]）：
  - 捨てる前提：Maudlin の (A) 完全性。波動関数に粒子の位置を加える。
  - Heisenberg 切断：不要。装置も粒子の集まりで、指針の位置は粒子配置で決まる。
  - 波動関数の地位：実在的だが、粒子とは別種の存在。法則的（nomological）とみる論者もいる。
  - 非局所性が明示的：一つの粒子の速度が、遠方の粒子の位置に瞬時に依存する。量子平衡では信号伝達には使えない。
  - 文脈依存性は、測定結果が装置との相互作用で決まることの自然な帰結として扱われる。
  - 典型性による Born 則の正当化の地位は論争中（Valentini の力学的緩和説との対立）。

### 4.3 Bell の評価

- **書誌**：Bell, J. S. (1982) "On the Impossible Pilot Wave", *Found. Phys.* 12(10): 989–999.／Bell, J. S. (1987) *Speakable and Unspeakable in Quantum Mechanics*, CUP（2nd ed. 2004）.／Bell, J. S. "Beables for Quantum Field Theory"（同書所収）. [二次確認]
- **(a) 要点**：Bell は、Bohm の1952年論文を見て「不可能なことがなされた」と述べ、なぜ教科書がパイロット波を無視するのかを問うた。非局所性はボーム理論の欠陥ではなく、量子力学の予言を再現するどの理論にも必要な特徴であることを示したのが Bell の定理である、という関係にある。
- **(c) 教科書で使える点**：「Bell の定理は隠れた変数を否定した」という誤解を正す材料。Bell 自身はボーム力学の支持者だった。

### 4.4 相対論・場の量子論との関係の現状

- **書誌**：
  - Dürr, D., Goldstein, S., Münch-Berndl, K. & Zanghì, N. (1999) "Hypersurface Bohm–Dirac Models", *Phys. Rev. A* 60: 2729. [二次確認]
  - Dürr, D., Goldstein, S., Tumulka, R. & Zanghì, N. (2004) "Bohmian Mechanics and Quantum Field Theory", *Phys. Rev. Lett.* 93: 090402, arXiv:quant-ph/0303156. [二次確認]
  - Struyve, W. (2010) "Pilot-Wave Theory and Quantum Fields", *Rep. Prog. Phys.* 73: 106001. [二次確認]
  - Dürr, D., Goldstein, S., Norsen, T., Struyve, W. & Zanghì, N. (2014) "Can Bohmian Mechanics Be Made Relativistic?", *Proc. R. Soc. A* 470: 20130699, arXiv:1307.1714. [二次確認]
  - Dürr, D. et al. (2020) "Bohmian Trajectories for Hamiltonians with Interior-Boundary Conditions", *J. Stat. Phys.* 180: 34–73. [二次確認]
  - Goldstein, S., Tumulka, R. & Zanghì, N. (2024) 到達時刻に関する2論文（*Sci. Rep.* 14: 3775；*Found. Phys.* 54: 63）. [二次確認]
- **現状**（SEP qm-bohm 2025年改訂版による）：
  - 基本的な Lorentz 不変性はない。案内方程式は同時刻面（葉層構造）を必要とする。葉層を波動関数から共変的に決める提案があり、その場合、観測可能な予言は Lorentz 不変になるが、基本レベルに特権的な構造が残る。
  - 場の量子論への拡張は複数ある。粒子の生成消滅を確率的跳躍で扱う「Bell 型場の量子論」、場の配位を実在とする版など。標準模型全体を覆う完成版はまだない。基本的実在が粒子か場かも未決着。

### 4.5 客観的収縮理論：GRW、CSL、Diósi–Penrose

- **書誌**：
  - Ghirardi, G. C., Rimini, A. & Weber, T. (1986) "Unified Dynamics for Microscopic and Macroscopic Systems", *Phys. Rev. D* 34(2): 470–491. [二次確認：SEP qm-collapse]
  - Pearle, P. (1989) "Combining stochastic dynamical state-vector reduction with spontaneous localization", *Phys. Rev. A* 39(5): 2277–2289. [二次確認]
  - Ghirardi, G. C., Pearle, P. & Rimini, A. (1990) "Markov processes in Hilbert space and continuous spontaneous localization of systems of identical particles", *Phys. Rev. A* 42(1): 78–89. [二次確認]
  - Diósi, L. (1987) *Phys. Lett. A* 120(8): 377–381／(1989) *Phys. Rev. A* 40(3): 1165–1174. [二次確認]
  - Penrose, R. (1996) "On Gravity's Role in Quantum State Reduction", *Gen. Relativ. Gravit.* 28(5): 581–600／(2014) *Found. Phys.* 44: 557–575. [二次確認]
  - Bell, J. S. (1987) "Are There Quantum Jumps?", in C. W. Kilmister (ed.), *Schrödinger: Centenary Celebration of a Polymath*, CUP, pp. 41–52. [二次確認]
  - Bassi, A. & Ghirardi, G. C. (2003) "Dynamical reduction models", *Phys. Rep.* 379: 257–426. [二次確認]
  - Bassi, A., Lochan, K., Satin, S., Singh, T. P. & Ulbricht, H. (2013) "Models of Wave-function Collapse, Underlying Theories, and Experimental Tests", *Rev. Mod. Phys.* 85(2): 471–527, arXiv:1204.4325. [確認]
- **(a) 要点**：Schrödinger 方程式に非線形で確率的な項を加える。GRW では各粒子が平均頻度 λ で自発的に幅 r_C に局在化する。原案の値は λ = 10⁻¹⁶ s⁻¹、r_C = 10⁻⁷ m。1個の粒子はほぼ決して収縮しないが、約 10²³ 個の粒子が絡み合ったマクロな物体はほぼ瞬時に局在する（増幅機構）。CSL は同種粒子に適用できる連続版。Diósi–Penrose は収縮を重力に結びつけ、重ね合わされた質量分布の重力的自己エネルギー差 ΔE から寿命 τ ≈ ħ/ΔE を与える。
- **(b) 位置付け**：標準量子力学と異なる予言をする、数少ない「反証可能な」解決案。Bell が高く評価した。
- **(c) 教科書で使える点**（SEP "Collapse Theories"、Ghirardi & Bassi；初版2002年3月7日、**2025年9月30日改訂** https://plato.stanford.edu/entries/qm-collapse/ [確認]）：
  - 捨てる前提：Maudlin の (B) 線形な発展。
  - Heisenberg 切断：パラメータ λ と r_C によって、ミクロとマクロの移行が客観的かつ定量的に定まる。切断を物理法則に置き換える試みといえる。
  - 波動関数の地位：実在的。ただし三次元空間に何があるかについて、閃光（flash）存在論（Bell）と質量密度存在論（Ghirardi–Grassi–Benatti 1995）がある。
  - 未解決の課題：収縮後も波動関数の裾が残る「tails 問題」、エネルギー非保存（自発加熱）、相対論的定式化。
  - 相対論：Tumulka, R. (2006) "A relativistic version of the Ghirardi–Rimini–Weber model", *J. Stat. Phys.* 125: 821–840（相互作用のない粒子の閃光モデル）／Bedingham, D. (2011) *Found. Phys.* 41: 686–704／Myrvold, W. (2017) *Phys. Rev. A* 96: 062116（非標準的な自由度なしには Markov 的な Lorentz 不変収縮は不可能という no-go）. [二次確認]

### 4.6 収縮理論の実験的制約

- **Donadi et al. 2021（Gran Sasso）**
  - **書誌**：Donadi, S., Piscicchia, K., Curceanu, C., Diósi, L., Laubenstein, M. & Bassi, A. (2021) "Underground test of gravity-related wave function collapse", *Nature Physics* 17: 74–78, doi:10.1038/s41567-020-1008-4, arXiv:2111.13490. [確認]
  - **(a) 要点**：収縮は荷電粒子をランダムに揺らすので、微弱な放射を生む。Gran Sasso 地下研究所の高純度ゲルマニウム検出器で約62日間、1〜3.8 MeV の放射を測定し、予言される過剰が見られないことから、Diósi–Penrose モデルの空間分解能パラメータに R0 > 0.54×10⁻¹⁰ m（95%信頼水準）の下限を得た。Penrose の提案に従って R0 を原子核の波動関数の広がりで決めると R0 ≈ 0.05×10⁻¹⁰ m となり、これは排除される。
  - **(c) 注意**：排除されたのは「自由パラメータなしの最も単純な Diósi–Penrose モデル」である。R0 を自由パラメータとする版や、散逸・有色ノイズを入れた拡張は残っている。「重力による収縮が否定された」と書くのは言い過ぎ。
- **Carlesso et al. 2022（レビュー）**
  - **書誌**：Carlesso, M., Donadi, S., Ferialdi, L., Paternostro, M., Ulbricht, H. & Bassi, A. (2022) "Present status and future challenges of non-interferometric tests of collapse models", *Nature Physics* 18: 243–250, doi:10.1038/s41567-021-01489-5, arXiv:2203.04231. [確認：ar5iv で本文]
  - **(a) 要点**：干渉実験によらない検証（自発放射、自発加熱、力学的振動子の過剰雑音）の現状をまとめる。r_C = 10⁻⁷ m における CSL の収縮率 λ の上限は下表のとおり。

    | 方法 | λ の上限（s⁻¹） |
    |---|---|
    | X線自発放射（Gran Sasso） | < 5.2×10⁻¹³ |
    | 固体の自発加熱（bulk heating） | < 3.3×10⁻¹¹ |
    | 海王星の熱収支 | < 6.6×10⁻¹¹ |
    | カンチレバー | < 2.0×10⁻¹⁰ |
    | LISA Pathfinder | < 3.8×10⁻⁹ |
    | 冷却原子 | < 5.1×10⁻⁸ |
    | 中性子星 | < 9.4×10⁻⁷ |
    | 物質波干渉 | < 約 10⁻⁷ |

  - 比較：GRW の原案 λ = 10⁻¹⁶ s⁻¹。Adler の提案 λ ≈ 4×10⁻⁸±² s⁻¹（r_C = 10⁻⁷ m；Adler, S. L. (2007) *J. Phys. A* 40: 2935）。白色雑音の CSL については Adler の値は排除済み。GRW の値まではなお数桁ある。
  - 有色雑音や散逸を入れた拡張はパラメータが増え、制約は弱まる。今後は浮揚ナノ粒子、回転自由度の光学機械系、宇宙・自由落下実験が有望とされる。
- **個別の実験**（いずれも [二次確認：Carlesso et al. 2022 の文献表]）：Carlesso, Bassi, Falferi & Vinante (2016) *Phys. Rev. D* 94: 124036／Helou, Slagmolen, McClelland & Chen (2017) "LISA Pathfinder appreciably constrains collapse models", *Phys. Rev. D* 95: 084054／Vinante et al. (2016) *Phys. Rev. Lett.* 116: 090402；(2017) 同 119: 110401；(2020) 同 125: 100404／Zheng et al. (2020) *Phys. Rev. Research* 2: 013057／Pontin et al. (2020) *Phys. Rev. Research* 2: 023349／Tilloy & Stace (2019) *Phys. Rev. Lett.* 123: 080402／Donadi et al. (2021) "Novel CSL bounds from the noise-induced radiation emission from atoms", *Eur. Phys. J. C* 81: 773.

### 4.7 2022〜2026年の進展

| 年 | 文献 | 内容 | 状態 |
|---|---|---|---|
| 2022 | Arnquist et al. (Majorana Collaboration), *Phys. Rev. Lett.* 129: 080401 | Majorana Demonstrator のデータによる波動関数収縮モデルの制約。 | [二次確認] |
| 2023 | Di Bartolomeo, Carlesso, Piscicchia, Curceanu, Derakhshani & Diósi, "On the linear friction many-body equation for dissipative spontaneous wavefunction collapse", *Phys. Rev. A* 108: 012202, doi:10.1103/PhysRevA.108.012202, arXiv:2301.07661 | 散逸を含む収縮モデルの多体方程式。 | [確認] |
| 2023 | Bild et al., "Schrödinger cat states of a 16-microgram mechanical oscillator", *Science*, doi:10.1126/science.adf7553, arXiv:2211.00449 | 16 μg の結晶振動子で猫状態を生成。質量の点で記録的な重ね合わせ。 | [確認] |
| 2023–24 | Piscicchia, Donadi, Manti, Bassi, Derakhshani, Diósi & Curceanu, arXiv:2301.09920, "Cancellation effects as a fingerprint of quantum collapse models at atomic scale" | X線の自発放射率が原子の種類と収縮モデルに依存することを示し、モデルの識別法を与える。arXiv ページに掲載誌の記載はない。*Phys. Rev. Lett.* 132: 250203 (2024) に別題で掲載されたと記憶するが確認できていない。 | [arXiv 確認／掲載誌は未確認] |
| 2024 | Altamura, Carlesso, Donadi & Bassi, *Phys. Rev. A* 109: 062212 | 回転自由度を用いた非干渉的検証と、試料形状の最適化。 | [二次確認] |
| 2025 | Altamura, Vinante & Carlesso, "Improved Bounds on Collapse Models from Rotational Noise of the LISA Pathfinder Mission", *Phys. Rev. A* 111: L020203 | LISA Pathfinder の回転雑音から制約を更新。 | [確認] |
| 2025 | Pedalino, Ramírez-Galindo, Ferstl, Hornberger, Arndt & Gerlich, "Probing quantum mechanics using nanoparticle Schrödinger cats", arXiv:2507.21211（2025年7月28日） | 7,000個以上の原子からなる 170,000 Da 超のナトリウムナノ粒子で物質波干渉。巨視性の指標 μ = 15.5 で、巨視的実在論的な修正に対するこれまでで最も厳しい排除。2026年11月時点で arXiv ページに掲載誌の記載はない。 | [arXiv 確認／掲載誌は未確認] |
| 2025 | SEP "Collapse Theories" 2025年9月改訂 | 現在の制約は r_C = 10⁻⁷ m で λ = 10⁻¹³ s⁻¹ をわずかに下回る水準、Adler の値は排除、単純な Diósi–Penrose は反証、と総括。 | [確認] |

- XENONnT など暗黒物質検出器による収縮モデルの制約は、今回確認できなかった。[未確認]

---

## 5. 認識論的・関係的・歴史的アプローチとその他

### 5.1 QBism

- **書誌**：
  - Caves, C. M., Fuchs, C. A. & Schack, R. (2002) "Quantum probabilities as Bayesian probabilities", *Phys. Rev. A* 65: 022305, arXiv:quant-ph/0106133. [確認]
  - Caves, C. M., Fuchs, C. A. & Schack, R. (2002) "Unknown quantum states: The quantum de Finetti representation", *J. Math. Phys.* 43: 4537–4559. [二次確認]
  - Fuchs, C. A. (2010) "QBism, the Perimeter of Quantum Bayesianism", arXiv:1003.5209. [二次確認]
  - Fuchs, C. A. & Schack, R. (2013) "Quantum-Bayesian coherence", *Rev. Mod. Phys.* 85: 1693–1715. [二次確認]
  - Fuchs, C. A., Mermin, N. D. & Schack, R. (2014) "An Introduction to QBism with an Application to the Locality of Quantum Mechanics", *Am. J. Phys.* 82(8): 749–754, arXiv:1311.5253, doi:10.1119/1.4874855. [確認]
  - Mermin, N. D. (2014) "Physics: QBism puts the scientist back into science", *Nature* 507: 421–423. [二次確認]
  - Fuchs, C. A. (2017) "On Participatory Realism"／"Notwithstanding Bohr, the Reasons for QBism", *Mind and Matter* 15: 245–300. [二次確認]
  - DeBrota, J. B., Fuchs, C. A. & Schack, R. (2020) "Respecting One's Fellow: QBism's Analysis of Wigner's Friend", *Found. Phys.* 50: 1859–1874. [二次確認]
- **(a) 要点**：量子状態は、世界の状態ではなく、それを割り当てる行為者（agent）の個人的な信念の度合いを表す。確率は de Finetti 流の主観確率である。測定とは行為者が世界に対して行う行為であり、結果はその行為者の個人的経験である。Born 則は自然法則ではなく、信念の整合性についての規範である。収縮は信念の更新にすぎず、物理過程ではない。したがって観測問題も非局所性もないとする。
- **(b) 位置付け**：2002年の「量子ベイズ主義」から、2010年頃にいっそう徹底した主観主義（QBism）へ発展した。Bohr との違いを QBism 側は強調する（状態も結果も行為者ごとに個人的）。
- **(c) 教科書で使える点**（SEP "Quantum-Bayesian and Pragmatist Views of Quantum Theory"、Richard Healey；初版2016年12月8日、**2026年9月8日改訂** https://plato.stanford.edu/entries/quantum-bayesian/ [確認]）：
  - 捨てる前提：「波動関数は系の物理的状態を表す」という、Maudlin の三つ組に共通する前提そのもの。加えて「測定結果は全員に共通の事実である」こと。
  - Heisenberg 切断：行為者とその外部世界との境界として、行為者ごとに置かれる。切断は物理的な境界ではなく、「誰が理論を使っているか」を示す。Mermin "Fixing the shifty split"（2.6節）はこの趣旨。
  - 波動関数の地位：ψ-epistemic ですらなく、「信念」（Cabello の分類では type-II の belief）。
  - 批判：独我論の疑い、道具主義との区別、科学的説明ができるか（なぜその信念が成功するのか）。Timpson, C. G. (2008) "Quantum Bayesianism: A Study", *Stud. Hist. Phil. Mod. Phys.* 39(3): 579–609. [二次確認]／Bacciagaluppi, G. (2014) "A Critic Looks at QBism"（in Galavotti et al. (eds.), *New Directions in the Philosophy of Science*, Springer；書誌詳細は [未確認]）／Brown, H. R. (2019)（書誌詳細は [未確認]）。

### 5.2 関係的量子力学（RQM）

- **書誌**：
  - Rovelli, C. (1996) "Relational Quantum Mechanics", *Int. J. Theor. Phys.* 35(8): 1637–1678, arXiv:quant-ph/9609002, doi:10.1007/BF02302261. [確認]
  - Smerlak, M. & Rovelli, C. (2007) "Relational EPR", *Found. Phys.* 37: 427–445. [二次確認]
  - Di Biagio, A. & Rovelli, C. (2021) "Stable Facts, Relative Facts", *Found. Phys.* 51: 30. [二次確認]
  - Adlam, E. & Rovelli, C. (2023) "Information is Physical: Cross-Perspective Links in Relational Quantum Mechanics", *Philosophy of Physics* 1(1): 4, doi:10.31389/pop.8, arXiv:2203.13342（2022）. [確認]
  - Rovelli, C. (2021) *Helgoland*, Penguin（一般向け）. [二次確認]
  - 批判と応答：Pienaar, J. (2021) "A Quintet of Quandaries: Five No-Go Theorems for Relational Quantum Mechanics", *Found. Phys.* 51: 97／Brukner, Č. (2021) "Qubits are not observers – a no-go theorem", arXiv:2107.03513 [未確認]／Lawrence, J., Markiewicz, M. & Żukowski, M. (2023) "Relative Facts of Relational Quantum Mechanics are Incompatible with Quantum Mechanics", *Quantum* 7: 1015／Laudisa, F. (2019) *J. Gen. Phil. Sci.* 50: 215–230／Adlam, E. (2022) *Synthese* 200: 522／Muciño, Okon & Sudarsky (2022)／Riedel (2024)。[二次確認：SEP qm-relational の文献表。最後の二つは書誌詳細未確認]
- **(a) 要点**：物理量は、系が他の系と相互作用するときにだけ値をとり、その値は相手の系に相対的である。「観測者」は意識も巨視性も要さず、どんな物理系でもよい。量子状態は、ある系が別の系について得た過去の相互作用の結果をまとめた帳簿であり、Hamilton–Jacobi 関数のような計算の道具である。
- **(b) 位置付け**：特殊相対論の「同時性の相対性」になぞらえて、「状態の相対性」を受け入れる立場。Wigner の友人の状況では、友人にとっての事実と Wigner にとっての事実がともに正しい。
- **(c) 教科書で使える点**（SEP "Relational Quantum Mechanics"、Rovelli；2025年2月4日改訂 https://plato.stanford.edu/entries/qm-relational/ [確認]）：
  - 捨てる前提：観測者に依存しない絶対的な事実（Local Friendliness 定理の「観測事象の絶対性」）。
  - Heisenberg 切断：あらゆる相互作用に置かれる。切断は一つではなく、系の対ごとにある。
  - 波動関数の地位：実在ではなく帳簿。実在するのは相互作用の際の「事象（事実）」。
  - **2022年以降の展開**：Adlam–Rovelli は「視点間リンク（cross-perspective links）」の公準を加えた。Alice が系を測定して得た値は、Bob が後で Alice を測定すれば（適切な基底で）必ず読み出せる、というもの。これにより観測者間で事実が共有でき、独我論の批判に応える。ただし相対的事実の徹底した相対性を弱めることになり、RQM が QBism 寄りの版と実在論寄りの版に分かれつつある。SEP は強い読みと弱い読みを区別している。

### 5.3 無矛盾歴史／デコヒーレント歴史

- **書誌**：
  - Griffiths, R. B. (1984) "Consistent Histories and the Interpretation of Quantum Mechanics", *J. Stat. Phys.* 36: 219–272. [二次確認：SEP qm-consistent-histories]
  - Griffiths, R. B. (2002) *Consistent Quantum Theory*, CUP.／Griffiths, R. B. (2014) "The New Quantum Logic", *Found. Phys.* 44: 610–640. [二次確認]
  - Omnès, R. (1988) "Logical reformulation of quantum mechanics. I. Foundations", *J. Stat. Phys.* 53: 893–932.／Omnès, R. (1994) *The Interpretation of Quantum Mechanics*, Princeton UP. [二次確認]／Omnès, R. (1992) *Rev. Mod. Phys.* 64: 339. [未確認]
  - Gell-Mann, M. & Hartle, J. B. (1990) "Quantum Mechanics in the Light of Quantum Cosmology", in W. H. Zurek (ed.), *Complexity, Entropy and the Physics of Information*, Addison-Wesley, pp. 425–458.／Gell-Mann, M. & Hartle, J. B. (1993) "Classical equations for quantum systems", *Phys. Rev. D* 47: 3345–3382. [二次確認]
  - 批判：Dowker, F. & Kent, A. (1996) "On the consistent histories approach to quantum mechanics", *J. Stat. Phys.* 82: 1575–1646.／Kent, A. (1997) *Phys. Rev. Lett.* 78: 2874–2877.／Bassi, A. & Ghirardi, G. C. (1999/2000).／応答：Griffiths, R. B. & Hartle, J. B. (1998). [二次確認]
- **(a) 要点**：系の性質の時系列（歴史）に確率を割り当てる。ただし割り当てが許されるのは、干渉項が消える「無矛盾（デコヒーレント）」な歴史の族の中だけである。両立しない族を一つの記述の中で組み合わせてはならない（単一枠組み規則）。時間発展は常に確率的で、測定は特別な役割をもたない。
- **(b) 位置付け**：提唱者は「正しくやり直したコペンハーゲン」と呼ぶ。Gell-Mann と Hartle は、外部の観測者がいない量子宇宙論のために同様の形式（デコヒーレント歴史）を作った。
- **(c) 教科書で使える点**（SEP、Robert B. Griffiths；初版2014年8月7日、2024年6月19日改訂 https://plato.stanford.edu/entries/qm-consistent-histories/ [確認]）：
  - 捨てる前提：古典論理に基づく「唯一の真なる記述」。同じ系について、互いに組み合わせられない複数の正しい記述がある（Griffiths は「量子的多元性（pluricity）」と呼ぶ）。
  - Heisenberg 切断：不要。測定器も量子系として同じ形式で扱う。ただし、どの枠組み（族）を使うかは記述する者が選ぶ。
  - 波動関数の地位：確率を計算するための道具（Griffiths は「前確率」と呼ぶ）。Cabello は type-I の ψ-epistemic に分類する。
  - 未解決の課題：準古典的でない無矛盾な族が無数にある（Dowker–Kent）。なぜ我々の経験が準古典的な族に対応するのかを、形式そのものは説明しない。
  - **分類上の注意**：無矛盾歴史は分岐する世界を含まず、多世界解釈とは別の立場である。Nature 2025 調査はこの二つを一つの選択肢にまとめてしまい、後に訂正を出した（6.1節）。

### 5.4 Healey のプラグマティズム

- **書誌**：Healey, R. (2012) "Quantum Theory: A Pragmatist Approach", *Brit. J. Phil. Sci.* 63(4): 729–771.／Healey, R. (2017) *The Quantum Revolution in Philosophy*, Oxford UP. [二次確認：SEP quantum-bayesian]
- **(a) 要点**：量子状態は物理的実在を表象するのではなく、物理的状況に置かれた行為者に対して、通常の（非量子的な）物理的主張にどれだけの信頼を置くべきかを助言する。QBism と違い、状態の割り当ても測定結果も客観的である。ただし状態は行為者の物理的状況に相対的。Born 則をいつ適用してよいかはデコヒーレンスが定める。
- **(c) 教科書で使える点**：「波動関数は実在を表さない」と「量子力学は客観的である」が両立しうることを示す例。QBism の主観性に抵抗がある読者への対照例になる。

### 5.5 情報論的解釈

- **書誌**：
  - Zeilinger, A. (1999) "A Foundational Principle for Quantum Mechanics", *Found. Phys.* 29(4): 631–643, doi:10.1023/A:1018820410908. [二次確認]
  - Brukner, Č. & Zeilinger, A. (2003) "Information and Fundamental Elements of the Structure of Quantum Theory", in L. Castell & O. Ischebeck (eds.), *Time, Quantum and Information*, Springer, pp. 323–354, arXiv:quant-ph/0212084. [確認]
  - Zeilinger, A. (2005) "The message of the quantum", *Nature* 438: 743. [二次確認]
  - Bub–Pitowsky（1.7節）、Brukner（1.8節）。
- **(a) 要点**：基本原理として「一つの基本的な系は1ビットの情報だけを担う」を置く（Zeilinger）。1ビットを一つの測定への確定的な答えに使い切ると、他の測定の結果は不可避的にランダムになる。絡み合いは、情報が個々の系ではなく相関に担われている状況として理解される。
- **(b) 位置付け**：量子情報科学の発展とともに支持を伸ばした。2011年の Schlosshauer らの調査で24%、Nature 2025 で「認識論的・情報論的」が17%（6章）。
- **(c) 教科書で使える点**：「情報」が誰の、何についての情報なのかが問われる（Bell の批判："information about what?"）。Bohr 流・QBism・RQM との境界は必ずしも明確でない。

### 5.6 超決定論

- **書誌**：
  - 't Hooft, G. (2016) *The Cellular Automaton Interpretation of Quantum Mechanics*, Springer（オープンアクセス）, arXiv:1405.1548. [arXiv 番号は二次確認／出版情報は未確認]
  - Hossenfelder, S. & Palmer, T. (2020) "Rethinking Superdeterminism", *Front. Phys.* 8: 139, arXiv:1912.06462. [確認]
- **(a) 要点**：Bell の定理の仮定のうち「測定設定の選択は隠れた変数と統計的に独立である」（測定独立性、統計的独立性）を捨てる。そうすれば局所的で決定論的な理論が Bell 不等式の破れと両立しうる。Hossenfelder と Palmer は、これは「自由意志の否定」や「陰謀」ではなく、統計的独立性の破れという物理的仮定であると主張する。
- **(b) 位置付け**：少数派（Nature 2025 で1.5%）。批判の中心は、実験科学の方法そのもの（無作為抽出）を掘り崩すという点と、微調整が必要という点。
- **(c) 教科書で使える点**：Bell の定理の仮定を数え上げる章で、「第三の抜け道」として簡潔に触れるのが適切。

### 5.7 逆因果

- **書誌**：
  - SEP "Retrocausality in Quantum Mechanics"（Friederich, S. & Evans, P. W.；初版2019年6月3日、2023年11月13日改訂）https://plato.stanford.edu/entries/qm-retrocausality/ [確認]
  - Aharonov, Y., Bergmann, P. G. & Lebowitz, J. L. (1964) "Time symmetry in the quantum process of measurement", *Phys. Rev.* 134: B1410. [二次確認]
  - Cramer, J. G. (1986) "The transactional interpretation of quantum mechanics", *Rev. Mod. Phys.* 58: 647.／Price, H. (1996) *Time's Arrow and Archimedes' Point*, Oxford UP.／Wharton, K. B. & Argaman, N. (2020) "Colloquium: Bell's theorem and locally mediated reformulations of quantum mechanics", *Rev. Mod. Phys.* 92: 021002. [未確認]
- **(a) 要点**：未来の測定設定が、過去の（隠れた）状態に影響することを認める。これも測定独立性を捨てる立場だが、超決定論と違い、相関を共通の過去ではなく未来からの因果で説明する。Costa de Beauregard の「ジグザグ」、Cramer の交流解釈、二状態ベクトル形式が代表例。
- **(c) 教科書で使える点**：SEP は、Maudlin の交流解釈への反論、Wood–Spekkens の微調整の議論、Shrapnel–Costa の no-go を主な論点として挙げる。発展編のコラム向き。

### 5.8 Spekkens 流の epistemic view

- **書誌**：
  - Spekkens, R. W. (2007) "Evidence for the epistemic view of quantum states: A toy theory", *Phys. Rev. A* 75: 032110, arXiv:quant-ph/0401052（arXiv 版の題は "In defense of the epistemic view of quantum states: a toy theory"）. [確認]
  - Harrigan, N. & Spekkens, R. W. (2010) "Einstein, incompleteness, and the epistemic view of quantum states", *Found. Phys.* 40: 125–157, arXiv:0706.2661. [確認]
  - Pusey, M. F., Barrett, J. & Rudolph, T. (2012) "On the reality of the quantum state", *Nature Phys.* 8: 475–478, arXiv:1111.3328. [確認]
  - Leifer, M. S. (2014) "Is the quantum state real? An extended review of ψ-ontology theorems", *Quanta* 3: 67–155, arXiv:1409.1570, doi:10.12743/quanta.v3i1.22. [確認]
- **(a) 要点**：Spekkens のおもちゃ理論は、局所的で非文脈的な隠れた状態の上に「知識均衡原理」（最大限の知識をもつとき、知っていることと知らないことが等量である）を課す。これだけで、非可換性、干渉、複製不可能性、テレポーテーション、絡み合いに似た現象など、量子的とされる多くの現象が再現される。ただし Bell 不等式の破れと文脈依存性は再現できない。
- **(b) 位置付け**：量子状態が「実在の状態についての不完全な知識」であるという見方（ψ-epistemic）に具体的な証拠を与え、ψ-ontic／ψ-epistemic の区別（Harrigan–Spekkens）と、それを制限する PBR 定理の研究を生んだ。
- **(c) 教科書で使える点**：「どの現象が真に非古典的か」を切り分ける教材として優れる。干渉や複製不可能性は「量子の神秘」の核心ではなく、Bell の非局所性と文脈依存性こそが核心である、という整理ができる。

---

## 6. 物理学者の意識調査

**読み方の注意**：どの調査も母集団が異なり、無作為抽出ではない。会議の参加者を対象にした調査は、会議の主題によって結果が大きく変わる（6.3節の比較表）。「物理学者の何％が○○解釈を支持」という一般化には使えない。

### 6.1 Nature 2025 大規模調査

- **書誌**：Gibney, E. (2025) "Physicists disagree wildly on what quantum mechanics says about reality, Nature survey shows", *Nature* 643(8074): 1175–1179（2025年7月30日公開、8月12日訂正）, doi:10.1038/d41586-025-02342-y. 追加分析：Richard Van Noorden、Jeffrey M. Perkel. https://www.nature.com/articles/d41586-025-02342-y [確認：書誌と補足資料。記事本文は有料のため未読]
- **補足資料（公開）**：調査方法 https://www.nature.com/magazine-assets/d41586-025-02342-y/51289210 ／質問票 https://www.nature.com/magazine-assets/d41586-025-02342-y/51289208 ／生データ https://www.nature.com/magazine-assets/d41586-025-02342-y/51289206
- **以下の数値の出所**：すべて、上記の生データ（CSV、回答者 ID のある行が1,101）を筆者が集計したもの。百分率は各設問の回答者数に対する割合で、小数第1位まで。主要な値（コペンハーゲン36%、認識論的17%、多世界15%、Bohm 7%、収縮4%、「確信している」24%）は、筆者が記憶している記事の見出しの数値と一致する。ただし記事本文は読めていないので、記事中の数値との照合はしていない。本文で引用する前に、記事の図表と突き合わせること。
- **調査方法**（補足資料による）：
  - 質問票は Philip Ball、Sean Carroll、Elise Crull、Federico Levi の協力で作成。
  - 対象：関連論文の筆頭・責任著者 15,582人にメール（雑誌 *Quantum* の2020〜25年の論文、基礎論の8つの重要な成果を引用した論文、Scopus のキーワード検索）。加えて Helgoland 2025 会議の参加者約300人。
  - 有効回答 1,101人、回答率約7%。
  - 回答者の構成：大学等86%、理論68%・実験17%・両方13%、女性8%。分野（複数選択の延べ数に対する割合）は量子情報35%、原子分子光物理・物性24%、基礎論・哲学19%、素粒子8%、宇宙論7%。
  - 自由記述から「QBism」「黙って計算せよ／解釈は不要」「どれでもない／不明」の三つが事後的に選択肢として再コード化された。
- **訂正**（2025年8月12日）：調査は多世界解釈と無矛盾歴史を一つの選択肢にまとめたが、無矛盾歴史は世界の分岐を含まないので、これは誤りだったとされた。自由記述で無矛盾歴史を挙げた回答者は3人（うち2人は「その他」、1人はコペンハーゲンを選択）。

**表6.1a　Q1：最も支持する解釈（n = 1,101、単一選択）**

| 選択肢 | 人数 | ％ |
|---|---|---|
| コペンハーゲン解釈 | 397 | 36.1 |
| 認識論的・情報論的解釈 | 183 | 16.6 |
| Everett／多世界／無矛盾歴史 | 165 | 15.0 |
| その他 | 112 | 10.2 |
| Bohm–de Broglie パイロット波 | 73 | 6.6 |
| 自発的収縮（GRW、CSL、Orch-OR） | 41 | 3.7 |
| どれでもない／不明（再コード化） | 41 | 3.7 |
| 関係的量子力学 | 39 | 3.5 |
| 黙って計算せよ／解釈不要（再コード化） | 18 | 1.6 |
| 超決定論 | 16 | 1.5 |
| 逆因果（交流解釈を含む） | 10 | 0.9 |
| QBism（再コード化） | 6 | 0.5 |

注：QBism は当初の選択肢になく、「認識論的・情報論的」を選んだ QBist が相当数いると考えられる。0.5% を QBism の支持率と読んではならない。

**表6.1b　Q1a：その解釈への確信度（n = 1,101）**

| 選択肢 | 人数 | ％ |
|---|---|---|
| 確信している（これが正しい解釈である） | 267 | 24.3 |
| かなり確信している（妥当な解釈である） | 362 | 32.9 |
| 確信はない（知るかぎり最良、または有用な道具） | 472 | 42.9 |

**表6.1c　その他の設問（％は各設問の回答者に対する割合）**

| 設問 | n | 結果 |
|---|---|---|
| Q2　観測問題の最良の解決は | 1,008 | 測定の際に量子的記述から古典的記述へ移る 21.6／波動関数は情報にすぎないので問題はない 21.1／別の見解・組み合わせ 17.6／多数の分枝 12.8／追加の変数 10.3／Schrödinger 方程式の修正 8.5／意見なし 8.0 |
| Q3　遠隔作用は実在するか | 1,029 | はい 33.1／いいえ、信念の更新である 15.5／別の見解 15.4／いいえ、相関は実在するが物理的説明はない 10.7／わからない 8.4／いいえ、宇宙が分岐する 7.8／はい、ただし隠れた変数による 6.2／いいえ、抜け穴・自由意志 2.9 |
| Q4　古典的対象と量子的対象の境界はあるか | 1,018 | ない 45.0／あるが明確ではない 39.6／わからない 10.1／あり、明確である 5.3 |
| Q5　波動関数とは何か | 1,014 | 数学的道具にすぎない 46.8／実在の部分的表現 18.7／実在の完全な表現 17.1／それ以外 7.9／主観的信念 7.7／意見なし 1.8 |
| Q5a　多粒子系で三次元空間に存在するものは | 932 | 波動関数から創発・計算されるもの 48.5／何もない（高次元空間が基本） 14.8／それ以外 14.2／意見なし 13.1／波動関数とは別のもの 9.4 |
| Q6　観測されていない電子は二つのスリットを両方通るか | 1,007 | 無意味な問いである 48.1／はい 31.5／いいえ 14.2／わからない 6.3 |
| Q7　測定に観測者は必要か | 996 | 必要だが意識は関係ない 55.7／不要 27.6／必要で、意識をもたねばならない 8.6／わからない 8.0 |
| Q8　解釈を考えることは重要か | 998 | 哲学的にも物理学にとっても重要 64.0／物理学にとって重要 15.4／重要でない 11.4／哲学的に重要 6.2／意見なし 2.9 |
| Q9　実験は解釈の決着に役立つか | 999 | はい 57.9／わからない 21.1／いいえ 21.0 |
| Q10　量子情報の基礎論への寄与 | 1,000 | 刺激を与えたし今後も続く 62.5／まだ明らかでない 11.2／役割を終えた 8.2／意見なし 8.0／無関係 5.3／その他 4.8 |
| Q11　量子論は将来置き換えられるか | 996 | はい、ただし要素は残る 67.0／意見なし 12.9／いいえ 12.1／はい、完全に置き換えられる 8.0 |
| Q12　所属部局での基礎論への関心 | 999 | 不足 46.6／適切 27.8／意見なし 20.4／過剰 5.1 |

Q5 で「実在の部分的表現」と「完全な表現」を合わせた「何らかの意味で実在」は35.8%。

**表6.1d　クロス集計（筆者による独自計算。Nature の記事や補足資料に載っている数値ではない）**

| 切り口 | 結果 |
|---|---|
| 解釈別の「確信している」の割合 | コペンハーゲン 14%（「確信はない」が50%）／認識論的 17%／多世界 21%／Bohm 33%／収縮 17%／関係的 15%／その他 62% |
| 解釈別の波動関数観（Q5） | コペンハーゲン選択者：道具 55%、完全な表現 14%、部分的表現 12%／多世界選択者：完全な表現 44%、道具 22%／Bohm 選択者：部分的表現 49%、道具 36%／認識論的選択者：道具 53%、主観的信念 19%／QBism 選択者：6人中5人が主観的信念 |
| 基礎論・哲学で論文を書く回答者（n = 381） | その他 20.7%／コペンハーゲン 19.9%／認識論的 14.4%／多世界 13.6%／Bohm 10.5%／収縮 5.5%／関係的 4.5% |
| それ以外の回答者（n = 720） | コペンハーゲン 44.6%／認識論的 17.8%／多世界 15.7%／Bohm 4.6% |

- **教科書で使える読み取り**：
  - 最多のコペンハーゲンでも36%で、過半数を得た解釈はない。
  - コペンハーゲンを選んだ人の半数は「確信はない」と答えている。「正統解釈」は積極的に信じられているというより、既定値として選ばれている。
  - コペンハーゲンを選んだ人のうち、波動関数を「実在の完全な表現」とみる人が14%いる。これは Bohr の立場とは相容れず、教科書的な Dirac–von Neumann 流を「コペンハーゲン」と呼んでいることを示唆する（2.6節）。
  - 基礎論を専門とする人ほどコペンハーゲンを選ばない（約20% 対 約45%）。補足資料も、基礎論の研究者はコペンハーゲンを選びにくいと述べている。
  - Q4（古典と量子の境界）で「ない」が45%、「あるが明確ではない」が40%。明確な切断を支持する人は5%にすぎない。

### 6.2 Schlosshauer–Kofler–Zeilinger 2013

- **書誌**：Schlosshauer, M., Kofler, J. & Zeilinger, A. (2013) "A Snapshot of Foundational Attitudes Toward Quantum Mechanics", *Stud. Hist. Phil. Mod. Phys.* 44(3): 222–230, arXiv:1301.1069, doi:10.1016/j.shpsb.2013.04.004. [確認：arXiv PDF 本文]
- **対象**：会議 "Quantum Physics and the Nature of Reality"（2011年7月3〜7日、オーストリア Traunkirchen）の参加者35人中33人。複数回答可（したがって合計は100%を超える）。

| 設問 | 結果（％） |
|---|---|
| Q12　支持する解釈 | コペンハーゲン 42／情報論的 24／Everett 18／客観的収縮 9／QBism 6／関係的 6／その他 12／なし 12／de Broglie–Bohm、無矛盾歴史、様相、統計、交流はいずれも 0 |
| Q5　観測問題 | 擬似問題 27／デコヒーレンスで解決済み 15／別の方法で解決済み・解決される 39／深刻な困難 24／どれでもない 27 |
| Q9　量子状態 | 認識論的 27／存在論的 24／両者の混合 33／統計的 3／その他 12 |
| Q10　観測者 | 複雑な量子系にすぎない 39／基本的役割なし 21／形式の適用では基本的だが物理的に特別ではない 55／物理的に特別な役割 6 |
| Q1　ランダムさ | 見かけだけ 9／隠れた決定論 0／還元不可能 48／自然の基本概念 64 |
| Q2　測定前に性質は定まっているか | すべての場合に 3／場合による 52／いいえ 48／未定 9 |
| Q3　Einstein の見方 | 正しい 0／誤り 64 |
| Q4　Bohr の見方 | 正しい 21／誤り 27／様子見 30 |
| Q6　Bell 不等式の破れの意味 | 局所実在論は維持不能 64／何らかの非局所性 36／行われなかった測定に結果はない 52／遠隔作用 12 |
| Q13　解釈を変えたことがあるか | ない 33／一度 21／複数回 21 |
| Q14　解釈の選択は個人の哲学的先入見によるか | 大いに 58／少し 27／まったく 15 |
| Q15　巨視的な重ね合わせ | 原理的に可能 67／いずれ実現する 36／原理的に不可能 12／収縮のため不可能 6 |

（Q3、Q4 など一部の設問は主な選択肢だけを抜き出した。）

### 6.3 その他の調査と比較

- **Tegmark 1997**
  - **書誌**：Tegmark, M. (1998) "The Interpretation of Quantum Mechanics: Many Worlds or Many Words?", *Fortschr. Phys.* 46(6–8): 855–862, arXiv:quant-ph/9709032. [確認]
  - **対象**：1997年8月、UMBC（メリーランド大学ボルティモア郡校）のワークショップ "Fundamental Problems in Quantum Theory" での非公式な挙手調査。著者自身が非科学的と断っている（複数回投票した人や棄権者が多い）。
  - **結果**（計48票）：コペンハーゲン 13／多世界 8／Bohm 4／無矛盾歴史 4／修正力学（GRW/DRM） 1／なし・未定 18。
- **Sommer 2013**
  - **書誌**：Sommer, C. (2013) "Another Survey of Foundational Attitudes Towards Quantum Mechanics", arXiv:1303.2719. [確認：arXiv]
  - **対象**：ドイツ・黒い森での量子力学の哲学の集まりの参加者21人中18人（Schlosshauer らと同じ質問票）。
  - **結果**：de Broglie–Bohm 3人、Everett 0人。「黙って計算せよ」に近い態度が多かった。コペンハーゲンの正確な割合は [未確認]。
- **Norsen & Nelson 2013**
  - **書誌**：Norsen, T. & Nelson, S. (2013) "Yet Another Snapshot of Foundational Attitudes Toward Quantum Mechanics", arXiv:1306.4646. [確認：arXiv]
  - **対象**：会議 "Quantum Theory Without Observers III"（2013年4月、Bielefeld）の参加者約100人中76人。
  - **結果**：de Broglie–Bohm 63%／客観的収縮 16%／なし 11%／その他 8%／情報論的 5%／コペンハーゲン 4%／統計 4%／QBism 3%／無矛盾歴史 1%／Everett 0%。観測問題：別の方法で解決 51%、深刻な困難 37%、擬似問題 12%、デコヒーレンスで解決 3%。量子状態：存在論的 45%、認識論的 9%。
- **Sivasundaram & Nielsen 2016**
  - **書誌**：Sivasundaram, S. & Nielsen, K. H. (2016) "Surveying the Attitudes of Physicists Concerning Foundational Issues of Quantum Mechanics", arXiv:1612.00676（掲載誌なし）. [確認：arXiv PDF 本文]
  - **対象**：8大学（Aarhus、Copenhagen、Göttingen、Heidelberg、Oxford、Caltech、シンガポール国立大学、UCL）の物理学者1,234人にメール。回答150、分析対象149（約12%）。約44%がデンマークの所属。基礎論の専門家ではなく一般の物理学者が対象である点が特徴。
  - **結果**：コペンハーゲン 39%（59人）／特に支持する解釈なし 36%（55人）／Everett 6%（9人）／情報論的 6%（9人）／統計 3%（5人）／その他 3%（4人）／de Broglie–Bohm 2%（3人）／客観的収縮 2%（3人）／QBism 1%（2人）／無矛盾歴史 1%（2人）／様相 1%（1人）／交流 0%。
  - 観測問題：擬似問題 17%／デコヒーレンスで解決 29%／別の方法で解決 16%／深刻な困難 6%／「問題をよく知らない」32%。
  - Bell 不等式を知らないと答えた人が29%。37%は Bell 不等式の破れの意味として「隠れた変数は不可能」を選んだ（これは誤りで、排除されるのは局所的な隠れた変数である）。
  - 約80%は一度も解釈を変えたことがない。

**表6.3　支持する解釈の比較（％。調査ごとに選択肢と回答方式が異なるので、数字の直接比較には注意）**

| 調査 | 年 | 対象と人数 | コペンハーゲン | 多世界 | Bohm | 収縮 | 情報論・認識論 | QBism | 関係的 | なし・未定 |
|---|---|---|---|---|---|---|---|---|---|---|
| Tegmark | 1997 | 基礎論の会議、48票 | 27 | 17 | 8 | 2 | — | — | — | 38 |
| Schlosshauer ら | 2011 | 基礎論の会議、33人（複数回答可） | 42 | 18 | 0 | 9 | 24 | 6 | 6 | 12 |
| Norsen–Nelson | 2013 | ボーム系の会議、76人 | 4 | 0 | 63 | 16 | 5 | 3 | — | 11 |
| Sivasundaram–Nielsen | 2016 | 8大学の一般の物理学者、149人 | 39 | 6 | 2 | 2 | 6 | 1 | — | 36 |
| Nature | 2025 | 量子関連論文の著者、1,101人 | 36 | 15（無矛盾歴史を含む） | 7 | 4 | 17 | 0.5（自由記述のみ） | 4 | 4 |

注：Tegmark の百分率は、原論文の票数を筆者が48で割って丸めたもの。「—」は選択肢がなかったか、値を記録していないことを示す。

### 6.4 量子力学100周年（2025年）の関連動向

- **国際量子科学技術年（IYQ）**：国連総会は2024年6月7日、2025年を International Year of Quantum Science and Technology と宣言した。Heisenberg が1925年に Helgoland 島で行列力学の着想を得てから100年を記念する。開会式は2025年2月4〜5日にパリの UNESCO 本部で行われ、閉会式は2026年2月にガーナで行うとされている（Wikipedia の記載。実施の確認はしていない）。[二次確認：https://en.wikipedia.org/wiki/International_Year_of_Quantum_Science_and_Technology]
- **Helgoland 2025**：2025年6月9〜14日、Helgoland 島で記念ワークショップが開かれ、約300人が参加した。Nature 調査は、この参加者にも配布された。[二次確認：同上と Nature 補足資料]
- **Nobel 物理学賞**：2022年は Aspect、Clauser、Zeilinger（Bell 不等式の破れの実験）。2025年は John Clarke、Michel H. Devoret、John M. Martinis。授賞理由は、電気回路における巨視的量子トンネル効果とエネルギー量子化の発見、と記憶する。[受賞者は二次確認／授賞理由の正確な文言は未確認] Leggett が1980年代に提起した「巨視的な変数は量子力学に従うか」という問い（1.6節）に対する最初の実験的回答にあたる。
- **SEP の改訂**：解釈に関する主要項目が2024〜2026年に相次いで改訂された。Copenhagen（2024年5月）、Consistent Histories（2024年6月）、Relational（2025年2月）、Bohmian Mechanics（2025年9月）、Collapse Theories（2025年9月）、Many-Worlds（2026年6月）、Quantum-Bayesian and Pragmatist Views（2026年9月）。教科書で SEP を引く場合は改訂日を明記すること。

---

## 7. 解釈の分類法

### 7.1 Bell の二者択一と SEP の三分類

- **出典**：SEP "Philosophical Issues in Quantum Theory"（Wayne Myrvold；初版2016年7月25日、2022年3月23日改訂）https://plato.stanford.edu/entries/qt-issues/ [確認]
- Bell の二者択一：Schrödinger 方程式で与えられる波動関数が「すべてではない」か、「正しくない」か。SEP はこれに基づき、観測問題への対応を三つに分ける。
  1. **波動関数は完全な記述ではない**：隠れた変数理論（ボーム力学）、様相解釈。SEP はコペンハーゲンの諸変種、QBism、プラグマティズムも、状態を実在の完全な表現とはみなさないものとしてここで論じる。
  2. **力学を修正する**：収縮理論（GRW、CSL、Diósi–Penrose）。
  3. **どちらの角も拒否する**：Everett 解釈（確定した唯一の結果という前提を捨てる）。関係的量子力学もこの文脈で論じられる。

### 7.2 Maudlin の三つ組による分類

（1.5節。前提 (A) 完全性、(B) 線形な発展、(C) 確定した単一の結果。）

### 7.3 ψ-ontic／ψ-epistemic と PBR 定理

- **出典**：Harrigan & Spekkens 2010、Pusey–Barrett–Rudolph 2012、Leifer 2014（書誌は5.8節）。
- **定義**：系には実在の状態 λ（ontic state）があるとする。量子状態 ψ が λ によって一意に決まるなら ψ-ontic（ψ は実在の一部）。異なる ψ に対応する λ の確率分布が重なりうるなら ψ-epistemic（ψ は λ についての知識）。
- **PBR 定理**：独立に準備された系の実在の状態は独立である（準備独立性）という仮定のもとで、ψ-epistemic なモデルは量子力学の予言と矛盾する。
- **注意**：この分類は「実在の状態 λ がある」という枠組み（存在論的モデル）の内側の区別である。QBism、Bohr、RQM のように λ の存在自体を認めない立場は、PBR 定理の対象外。「ψ-epistemic」という語は、この狭い意味と、「波動関数は知識・情報である」という広い意味の両方で使われるので、本文では区別して導入する必要がある。

### 7.4 Cabello "map of madness" と Leifer の分類

- **書誌**：Cabello, A. (2017) "Interpretations of quantum theory: A map of madness", in O. Lombardi, S. Fortin, F. Holik & C. López (eds.), *What is Quantum Information?*, CUP, pp. 138–144（頁は [未確認]）, doi:10.1017/9781316494233.009, arXiv:1509.04711. [確認：ar5iv で本文]
- **(a) 要点**：解釈を、量子論の確率が何についてのものかで二つに大別する。

| 型 | 下位区分 | 含まれる解釈（Cabello の表による） |
|---|---|---|
| Type-I（内在的実在論）：確率は、観測者から独立な系の内在的性質によって決まる | ψ-ontic | ボーム力学、多世界、様相解釈、Bell の beable、収縮理論 |
| | ψ-epistemic | Einstein、Ballentine の統計解釈、無矛盾歴史、Spekkens |
| Type-II（参与的実在論）：確率は、観測者（行為者）と世界の関係についてのもの | 知識について | コペンハーゲン、Wheeler、関係的量子力学、Zeilinger、「解釈不要」（Fuchs–Peres）、Brukner |
| | 信念について | QBism |

- **(b) 位置付け**：この表は、Leifer の講演 "Is the wavefunction real?"（第12回 IQSA 隔年会議、Olomouc、2014年）の分類に基づくと Cabello 自身が明記している。関連して、Cabello et al. (2016) "Thermodynamical cost of some interpretations of quantum theory", *Phys. Rev. A* 94: 052127 は、Type-I の解釈には熱力学的コストが伴うと論じる。[二次確認]
- **Leifer の「Copenhagenish」**：Leifer は、Bohr・Heisenberg の系譜に連なる現代の諸立場（QBism、RQM、Healey、Brukner、Bub など）を「Copenhagenish（コペンハーゲン風）」と総称し、共通点として、(i) 結果は観測者に相対的でありうる、(ii) 量子論は普遍的に適用できる、(iii) 量子論は完全である（隠れた変数を足さない）、(iv) 確率は客観的な頻度そのものではない、を挙げていたと記憶する。出典（講演か論文か）は今回確認できなかった。[未確認]

### 7.5 「どの仮定を捨てるか」による一覧（教科書用の作業表）

以下は、上記の文献を筆者が整理したもので、特定の一つの文献の表ではない。各セルの根拠は該当節を参照。

| 解釈 | 捨てる（修正する）前提 | Heisenberg 切断の扱い | 波動関数の地位 | 主な未解決課題 |
|---|---|---|---|---|
| 教科書的（Dirac–von Neumann） | なし（二つの時間発展を併置） | どこかに置くが、位置は理論が定めない | 完全な状態記述。測定で収縮 | いつ、なぜ収縮が起きるか |
| Bohr の相補性 | 「測定装置を含めた全体を、観測者なしに量子力学だけで記述できる」こと | 実験配置ごとに定まる。装置は古典的概念で記述 | 記号的（予言の道具） | 古典的記述の必要性の根拠 |
| 多世界 | (C) 単一の確定した結果 | なし | 実在的で完全 | 確率の意味と Born 則 |
| ボーム力学 | (A) 完全性。局所性 | なし | 実在的だが粒子位置を加える | Lorentz 不変性、場の量子論 |
| 収縮理論 | (B) 線形な発展 | 物理法則（λ、r_C）に置き換える | 実在的 | 実験的制約、相対論、tails |
| QBism | ψ が系の状態を表すこと。結果の絶対性 | 行為者ごとに置かれる | 行為者の信念 | 独我論の疑い、説明力 |
| 関係的量子力学 | 事実の絶対性 | あらゆる相互作用にある | 帳簿 | 観測者間の整合性 |
| 無矛盾歴史 | 唯一の記述（古典論理） | なし（枠組みの選択が残る） | 確率計算の道具 | 枠組みの非一意性 |
| Healey | ψ の表象性 | デコヒーレンスが適用条件を定める | 助言を与える道具（客観的） | 説明力 |
| 超決定論・逆因果 | 測定独立性 | 理論による | 理論による | 微調整、具体的モデル |

---

## 8. まとめ

### 8.1 業界の共通認識

- **単一の「コペンハーゲン解釈」は歴史的には存在しなかった**。語は1955年頃に Heisenberg が導入したもので、Bohr と Heisenberg は切断や収縮の理解で一致していなかった。
  - Howard 2004 https://doi.org/10.1086/425941 ／SEP qm-copenhagen https://plato.stanford.edu/entries/qm-copenhagen/ ／SEP qt-issues https://plato.stanford.edu/entries/qt-issues/ ／Landsman https://arxiv.org/abs/quant-ph/0506082
- **「コペンハーゲン解釈」という語は、少なくとも三つの異なるものを指して使われている**。
  1. Bohr の相補性：収縮の公理はなく、波動関数は記号的。装置は古典的概念で記述する。
  2. Heisenberg の立場：切断は移動でき、観測は「可能から現実への移行」。
  3. 教科書的な Dirac–von Neumann 流：状態は完全な記述で、測定で射影される。
  - 現在の物理学者が「コペンハーゲン」と言うとき、多くは 3 か、「解釈に深入りしない」という態度を指す（Nature 2025 でコペンハーゲン選択者の半数が「確信はない」と回答。https://www.nature.com/articles/d41586-025-02342-y ）。
- **Heisenberg 切断について**。
  - 切断とは、量子力学的に（波動関数で）記述する部分と、古典的概念で記述する部分との境界のこと。出典は Heisenberg の1934〜35年の講演・論考と、EPR への未公刊の応答原稿（https://ar5iv.labs.arxiv.org/html/1009.4072 ）。
  - von Neumann は、切断を観測者の側へ動かしても予言が変わらないことを示した。Heisenberg も、観測者の側へは動かせるが対象の内側へは動かせないとした。
  - Bohr にとって切断は、ミクロ／マクロの境界でも物理的な不連続でもなく、実験配置によって定まる記述上の区別である（SEP qm-copenhagen；Landsman）。
  - 切断を置ける範囲には条件がある。量子的記述と古典的記述が実質的に同じ予言を与える領域の中でなければならない（Landsman）。デコヒーレンス理論は、この領域がどこから始まるかを定量化する（Schlosshauer–Camilleri https://arxiv.org/abs/1009.4072 ）。
  - 切断の位置を理論が定めないことが、Bell の言う「shifty split」であり、観測問題の一つの表現である。
- **デコヒーレンスだけでは観測問題は解けない**。干渉が見えなくなることは説明するが、一つの結果が実現することは説明しない。この点は、基礎論の専門家の間では解釈の立場を問わずほぼ合意されている。ただし一般の物理学者の間では「デコヒーレンスで解決した」という回答も多い（2016年調査で29%）（Bub–Pitowsky https://arxiv.org/abs/0712.4258 ；SEP qt-issues）。
- **どの解釈も多数派ではない**。最大規模の調査でも最多は36%（6.1節）。
- **標準的な諸解釈は、現在の実験では区別できない**。例外は収縮理論で、標準量子力学と異なる予言をもち、実際にパラメータ空間が狭められている（Carlesso et al. 2022 https://arxiv.org/abs/2203.04231 ）。
- **自由パラメータのない最も単純な Diósi–Penrose モデルは実験的に排除された**（Donadi et al. 2021 https://doi.org/10.1038/s41567-020-1008-4 ）。
- **「黙って計算せよ」は Mermin の言葉**であり、Feynman のものではない（Mermin 2004 https://doi.org/10.1063/1.1768652 ）。
- **Bell の定理が排除するのは局所的な隠れた変数理論**であり、隠れた変数理論一般ではない。ボーム力学は非局所的な隠れた変数理論として量子力学の予言を再現する（SEP qm-bohm https://plato.stanford.edu/entries/qm-bohm/ ）。

### 8.2 論争のある点

- **観測問題は本物の問題か、擬似問題か**。2011年調査では擬似問題27%、深刻な困難24%。Nature 2025 では「波動関数は情報にすぎないので問題はない」が21%（https://arxiv.org/abs/1301.1069 ；6.1節）。
- **Bohr は収縮を認めたか、Bohr の波動関数観は何か**。Howard は Bohr に収縮はないとし、Zinkernagel は Bohr の収縮理解について新しい証拠を論じ、「記号的」という第三の地位を主張する（https://arxiv.org/abs/1603.00353 ）。
- **デコヒーレンスは Bohr の古典的概念の教義を支持するか、不要にするか**（Camilleri–Schlosshauer https://arxiv.org/abs/1502.06547 ）。
- **多世界解釈で確率は意味をもつか、Born 則は導出できるか**。Deutsch–Wallace、Zurek、Sebens–Carroll は導出できるとし、Kent、Albert らは循環や不適切な前提を指摘する（SEP qm-manyworlds https://plato.stanford.edu/entries/qm-manyworlds/ ）。
- **ボーム力学は相対論と両立するか**。予言のレベルでは両立するが、基本レベルに特権的な葉層構造が要る。これを欠陥とみるかどうかで評価が分かれる。量子平衡（典型性）の地位も論争中（SEP qm-bohm）。
- **収縮理論の存在論**（閃光か質量密度か）、tails 問題、相対論的定式化（SEP qm-collapse https://plato.stanford.edu/entries/qm-collapse/ ）。
- **QBism は独我論や道具主義にすぎないのか**（SEP quantum-bayesian https://plato.stanford.edu/entries/quantum-bayesian/ ）。
- **関係的量子力学で、観測者間の事実はどう整合するか**。視点間リンクの導入は RQM の修正か、放棄か（Adlam–Rovelli https://arxiv.org/abs/2203.13342 ；SEP qm-relational https://plato.stanford.edu/entries/qm-relational/ ）。
- **無矛盾歴史で、準古典的な枠組みはどう選ばれるか**（SEP qm-consistent-histories https://plato.stanford.edu/entries/qm-consistent-histories/ ）。
- **波動関数は実在か**。Nature 2025 では「道具にすぎない」47%、「実在の（部分的または完全な）表現」36%。PBR 定理は、存在論的モデルの枠内では ψ-epistemic を強く制限するが、枠組み自体を拒む立場には及ばない（https://arxiv.org/abs/1111.3328 ；https://arxiv.org/abs/1409.1570 ）。
- **拡張 Wigner の友人の定理は何を示したか**。観測事象の絶対性を捨てるべきか、局所性を捨てるべきか（Bong et al. https://arxiv.org/abs/1907.05607 ；Schmid–Yīng–Leifer https://arxiv.org/abs/2308.16220 ）。
- **解釈の選択は実験で決着するか**。Nature 2025 で「はい」58%、「いいえ」21%。

### 8.3 初学者が誤解しやすい点

- **「コペンハーゲン解釈＝意識が波動関数を収縮させる」ではない**。意識説は Wigner（1961、後に撤回）と von Neumann の一部の読みに由来し、Bohr も Heisenberg も主張していない（SEP qm-copenhagen；SEP qt-issues）。Nature 2025 でも、測定に意識ある観測者が必要と答えたのは9%。
- **「Heisenberg 切断＝ミクロとマクロの境界」ではない**。Bohr にとっては実験の文脈で決まる記述上の区別であり、マクロな物体も原理的には量子力学に従う（SEP qm-copenhagen；Landsman）。また切断は物理過程の不連続を意味しない（Heisenberg 1935）。英語版 Wikipedia の "Heisenberg cut" は年代と説明に誤りがあるので注意（2.3節）。
- **「Schrödinger の猫は、猫が生きていて同時に死んでいることを示す」ではない**。Schrödinger はこの帰結を不合理とみなし、波動関数による記述が完全ではないことの論拠にした（SEP qt-epr https://plato.stanford.edu/entries/qt-epr/ ）。
- **「不確定性関係＝測定が対象を乱すこと」ではない**。擾乱による説明は Heisenberg の1927年の発見的議論で、Bohr は当初からこれを不十分とした（SEP qt-uncertainty https://plato.stanford.edu/entries/qt-uncertainty/ ）。
- **「Bell の定理は隠れた変数を否定した」ではない**。否定されるのは局所的な隠れた変数。2016年調査では物理学者の37%がこの誤った選択肢を選んだ（https://arxiv.org/abs/1612.00676 ）。
- **「デコヒーレンスが観測問題を解決した」ではない**（8.1節）。2016年調査では29%が「解決した」と回答しており、物理学者の間でも広い誤解。
- **「多世界解釈は世界が分裂するという追加の仮定を置く」ではない**。公理を減らす（収縮を除く）立場であり、「世界」はデコヒーレンスから創発する近似的な構造である。Everett 自身は「多世界」と言っていない。
- **「多世界解釈と無矛盾歴史は同じもの」ではない**。Nature 2025 調査自身がこの混同を訂正した（6.1節）。
- **「ボーム力学は古典力学への回帰」ではない**。非局所的で、波動関数が配位空間上にあり、速度が一階の方程式で決まる点で、Newton 力学とは構造が異なる。
- **「重力による収縮は否定された」ではない**。否定されたのはパラメータのない最も単純な版（4.6節）。
- **「QBism は波動関数が頭の中にあると言うだけの主観主義」ではない**。QBism は外部世界の存在を認め、測定結果は行為者の意のままにならないとする。否定するのは、波動関数がその世界を表象するということ（Fuchs–Mermin–Schack https://arxiv.org/abs/1311.5253 ）。
- **「『黙って計算せよ』は Feynman の言葉」ではない**（Mermin 2004）。
- **「物理学者の大多数はコペンハーゲン解釈を信じている」ではない**。選ぶ人は最多だが36%で、その半数は確信がなく、基礎論の研究者では約20%（6.1節。後者は筆者の集計）。
- **「解釈は哲学の問題で物理には関係ない」とは言いきれない**。収縮理論は実験で検証されており、Bell 不等式の検証は量子情報技術の基礎になった。Nature 2025 では79%が「物理学にとって重要」と回答（「哲学的にも物理学にとっても」64% ＋「物理学にとって」15%）。

---

## 9. 未確認事項の一覧（執筆前に要確認）

| 項目 | 状況 |
|---|---|
| Nature 2025 記事本文の数値と表現 | 有料のため未読。数値は公開生データの再集計。クロス集計（表6.1d）は筆者独自 |
| Wigner 1961 の原本の頁と刊行年 | 284–302（記憶）と 284–320（SEP）、1961 と 1962 が混在 |
| Bell 1990 の終頁 | 40（SEP）と 41（Wikipedia） |
| Landsman のレビューの頁 | 417–553（記憶）と 415–555（SEP） |
| Bohr 1949 の頁 | 199–241 と 201–241 |
| Maudlin 1995 の三つ組の正確な文言 | 原文未取得 |
| Bub–Pitowsky と Brukner の big／small の定義 | 要旨に small の定義なし。本文未確認 |
| Bub–Pitowsky、Brukner、Cabello の書籍中の頁 | 記憶による |
| Heisenberg の1935年未公刊原稿の英訳（Bacciagaluppi & Crull 2009；*The Einstein Paradox*） | 取得できず |
| Leggett 2005 *Science*、Leggett 1980 *Prog. Theor. Phys. Suppl.* | 記憶による |
| de Broglie 1927 *J. Phys. Radium* 8: 225–241 | 記憶による |
| Valentini 1991 の巻・頁 | 記憶による |
| Omnès 1992 *Rev. Mod. Phys.* 64: 339 | 記憶による |
| Cramer 1986、Price 1996、Wharton & Argaman 2020 | 記憶による |
| 't Hooft の著書の出版情報 | 記憶による |
| Piscicchia et al. の掲載誌（*Phys. Rev. Lett.* 132: 250203?） | arXiv に記載なし |
| Pedalino et al. 2025 の掲載誌 | arXiv に記載なし |
| XENONnT など暗黒物質検出器による収縮モデルの制約 | 未調査 |
| Brukner 2021 "Qubits are not observers"、Muciño–Okon–Sudarsky 2022、Riedel 2024、Bacciagaluppi 2014、Brown 2019、Carroll–Singh 2019 の書誌詳細 | SEP の文献表で存在のみ確認 |
| Sommer 2013 のコペンハーゲン支持の割合 | 未確認 |
| Leifer の「Copenhagenish」の出典と定義 | 記憶による |
| 2025年 Nobel 物理学賞の授賞理由の文言 | 受賞者のみ確認 |
| IYQ 閉会式の実施 | Wikipedia の予定記載のみ |
| 古典の原典（von Neumann 1932、Bohr 1928/1935/1949、Heisenberg 1927/1930/1955/1958、Everett 1957、Bohm 1952、GRW 1986 など） | 原典は未取得。書誌は SEP の文献表で照合、内容は SEP とレビュー経由 |
| 日本語の教科書・訳書 | 本ノートの対象外 |
