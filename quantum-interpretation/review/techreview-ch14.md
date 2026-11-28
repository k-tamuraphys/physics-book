# 技術査読報告：第14章 コペンハーゲン解釈

対象：`book/ch14.md`、`book/refs/ch14.yaml`、`checks/ch14_copenhagen.py`、`figures/fig-14-*`（2026-11-23）。

## 1. 総評

物理と数学（SG 連鎖の三つの切断、再合流の誤った切断で 1/2、不完全な再合流の $(1+\mathrm{Re}\,\gamma)/2$ と $y$ 方向の 0.2、$D^2+V^2$ の例、ヘルストロム限界の使い方）は、すべて正しかった。切断の言い方は NOTATION §3.6 に沿っている。公平性も、K1〜K3 の書き分け、批判と応答の対が整っており、おおむね信頼できる。

直したのは主に歴史と出典である。マーミン 2004 の内容の要約、ハイゼンベルクの「対象の方向へは動かせない」の理由、1935 年の原稿の出典、ウィグナーが意識説を離れた経緯（第12章との整合）、第7章の文面の引用、書誌の確認状況の注記を直した。

## 2. 直した誤り

| 重大度 | 場所 | 誤り | 修正 | 根拠 |
|---|---|---|---|---|
| 中 | sec:14-variants「黙って計算せよ」 | マーミン 2004 が「出所は自分の 1989 年の文章だと述べている」と断定していた。原文は「最初に使ったのは自分だという仮説を述べる」もので、ファインマンが言った証拠があれば知らせてほしいと書いている。「皮肉」の根拠も示されていなかった | 仮説の形に直した。マーミン自身がこの句を嫌みで考えなしに切り捨てる言い方だったと評し、その後はもっと穏やかな見方をするようになったと述べていることを、同じ文献を出典にして書いた。`mermin2004` の note も直した | Physics Today の本文（https://physicstoday.aip.org/opinion/could-feynman-have-said-this）："I hereby put forth the hypothesis that I was the first…", "It's snide and mindlessly dismissive", "milder and more nuanced opinion" |
| 中 | sec:14-cut の切断の規則の後（旧 l.510） | 「ハイゼンベルクが『原子的な対象の方向へは任意には動かせない』と述べたのは、この規則（後で干渉させる記録）の意味に読める」とし、Schlosshauer–Camilleri を出典にしていた。原稿でハイゼンベルクが挙げた理由は「原子的な系は古典的な概念では記述できず、波動関数の言葉でしか表せない」であり、出典もその読み方をしていない | ハイゼンベルク自身の理由を出典つきで書き、本節の規則はそれを「後で干渉させるかどうか」の条件として述べ直したものと見ることができる（本書の読み方）、と区別した | Crull–Bacciagaluppi の英訳（PhilSci-Archive 8590）の該当段落 |
| 低 | sec:14-collapse（旧 l.628）、sec:14-responses（旧 l.684） | 清水の射影仮説の二つの役割を (A)(B) と呼んでいた（第16章の (A) と衝突。編集方針） | 第13章（l.756）に合わせて「役割 1」「役割 2」に改め、第13章の現在の文面（デコヒーレンスが与えるのは役割 1 だけ、それも厳密にではない）に合わせた。第16章の断り書き（旧 l.488）も削除した | ch13.md l.756、EDITOR-TODO の編集方針 |
| 低 | sec:14-variants の意識説 | ウィグナーが「ツェーの 1970 年の論文に説得された」とだけ書き、第12章（「とその後の研究に」、`esfeld1999` を引く）と食い違っていた。エスフェルトの書評に `\cite` がなかった | 第12章と同じ内容（1960〜70 年代初めまで書き続けた後、ツェーの論文とその後の研究に説得された）にし、`esfeld1999` を ch14.yaml に登録して引いた。第12章の該当節への参照を付けた | Lawrence 2025（arXiv:2509.13470v2 本文）："persuaded by Zeh's paper of 1970 [20] and subsequent work [26]"。Esfeld の書誌は Crossref（10.1016/S1355-2198(98)00031-8：30(1), 145–154） |
| 低 | sec:14-cut の歴史（ハイゼンベルク 1935 年の原稿） | 「EPR 論文に応えて書かれ…パウリの書簡集に収められた」を Schlosshauer–Camilleri だけで支えていたが、同論文は EPR との関係を述べていない | Crull–Bacciagaluppi の翻訳と解説（`crull2011`、新規）を出典に加え、パウリの勧めで EPR への応答として書かれたことを書いた | PhilSci-Archive 8590 の序論 |
| 低 | sec:14-bohr の EPR（2 か所） | 第7章の文面として「ボーアは段階 2 の言い方に問題があると論じた」をかぎ括弧で引いていたが、第7章の現在の文は「段階 2 で使われる『乱さない』に曖昧さがあると論じた」。EPR の再反論の要約（「同時に測れること」）も第7章（「同時に予言できるもの」）と合っていなかった | 第7章の現在の文面に合わせた | ch07.md l.69, l.80 |
| 低 | 例 ex:14-recombine、検出器の相互作用（旧 l.379, 484） | 装置をユニタリに拡張できる根拠に、第11章の定理を参照していなかった | 定理\ref{thm:11-unitary-extension}を参照し、位置の波動関数（無限次元）にはその定理をそのまま使えないこと、無限次元の証明は省くことを明記した | ch11.md l.73 |
| 低 | 識別可能性 $D$ の一般化（旧 l.242） | $D$ は等確率の場合だけ定義したのに、「経路の確率が等しくない場合も含めて $D^2+V^2\le1$」と書いていた | 等しくない場合は、経路の確率で重みをつけた成功確率で同じ式から $D$ を定める、と補った | Englert 1996 の定義 |
| 低 | ch14.yaml `heisenberg1955` | note に「原典は本書の執筆時に未確認」 | 削除し、「初めて現れる文献とされる（Howard 2004、Faye 2024 による）」とした | SEP qm-copenhagen："The term apparently occurs for the first time in Heisenberg (1955)"、書誌も SEP の文献表と一致 |
| 低 | `heisenberg1958` | venue に出版社が二つ、note に転載 URL と「頁番号は未確認」 | venue を SEP の文献表と同じ George Allen & Unwin, London にし、note から執筆事情を消した（ch14.yaml と appC.yaml） | SEP qm-copenhagen の文献表 |
| 低 | `bohr1949` | venue に「頁は資料により…」 | 頁を書かず、The Library of Living Philosophers, Vol. 7, Evanston, Illinois とした（ch14.yaml と appC.yaml） | 頁は資料で 199/201 と揺れるため |
| 低 | `landsman2007` | venue に「頁は資料により異なる」、url が arXiv | Crossref の書誌（Philosophy of Physics, Part A, pp. 417–553、DOI 10.1016/B978-044451560-5/50008-7）に直した（ch14.yaml と appC.yaml） | Crossref |
| 低 | `gibney2025`（ch14.yaml、ch00.yaml） | note に内部文書名 research/B… | 「数値は Nature が公開した回答データの集計による」とし、2025-08-12 の訂正（多世界解釈と無矛盾歴史の統合は誤り）に触れた | Nature の記事ページの Updates & Corrections |
| 低 | `lawrence2025`（ch14.yaml、ch12.yaml） | note の Esfeld の書誌が「30B, 145 (1999)」 | 30(1), 145–154 (1999) に直した（ch12.yaml は書誌の一致のため） | Crossref |

## 3. 確認した事項

- 数値：`checks/ch14_copenhagen.py` を実行し、全 assert が通ることを確かめた。5σ の片側確率 $\epsilon=2.87\times10^{-7}$、$0.4\epsilon\approx1.1\times10^{-7}$、$\gamma=0.6i$ で $(1-\mathrm{Im}\,\gamma)/2=0.2$、$\bra+\hat\rho\ket-=\gamma^*/2$、壊れる記録装置の $D=1-q$, $V=q$（トレース距離で再計算）を手で追った。
- MZ の規約：第11章 sec:11-which-path（経路 A＝透過＝下、位相板は A、記録装置は B、$\rho_{01}=\tfrac12e^{i\varphi}\braket{M_1}{M_0}$、D0＝$\ket+$）と、本章の相補性の節・図 fig-14-complementarity は一致している。
- SG の実験 4：第2章 sec:02-sg-sequence（100%、説明 B は 50%、対照実験は 50%）と、本章の 1 と 1/2 は一致している。
- 「非可換」の一般化：3 章とも grep した。ch14 の l.93, 120 は編集者の修正どおりで、l.148 は σz と σx に限った正しい言い方である。他に一般化は残っていない（ch15, ch16 にもない）。
- 内部文書・「ミナト」・「観測される」：0 件（「観測された事象の絶対性」は術語）。
- 歴史：Howard 2004 の「1955 年に Heisenberg が語を作るまで統一された解釈はなかった」（p.680）と、ボーム・ポパーらによる流布は SEP qm-copenhagen で確認した。ボーアの EPR 応答の要旨「予言の種類を定める条件そのものへの影響」は SEP の引用（CC p.80）と一致する。ハイゼンベルクの 1934 年講演・1935 年の論考・1935 年の原稿・1975 年のヒーラン宛て書簡の内容は、Schlosshauer–Camilleri 2011（arXiv:1009.4072 の本文）と Crull–Bacciagaluppi の翻訳で確認した。ボーアが装置の一部を量子的な対象に含めることがあった、ポパーとブンゲの批判、道具主義的な読みへの異論、「現象の真の本質を明らかにするのではない」の趣旨は SEP で確認した。ボーアの相補性の重点の移り変わり（波動と粒子から運動学的・動力学的な排他性へ）も SEP（Held 1994 による）と合う。
- Mermin 1989 の文言は Physics Today 2004 の本文の引用で確認した。
- 書誌：本章の DOI つき文献（bohr1928, bohr1935, howard2004, schlosshauer2011, camilleri2015, zinkernagel2016, englert1996, durr1998, durr1998b, wootters1979, mermin1989, mermin2004, ballentine1970, kochen1967, englert1988, machluf2013, margalit2021, pedalino2026, bild2023, devoret1985, gibney2025）を Crossref で照合した。`bell1990` と `wigner1961` は ch12.yaml と同じ内容である（照合スクリプトで差なし）。`wigner1961` の label と本文の「1961 年」は変えていない。
- 図：fig-14-timeline, cut-sg, cut-range, recombine, complementarity の png を見て、本文・キャプションと一致することを確かめた。

## 4. 確認できなかった事項と扱い

- Heisenberg 1955 の原典の本文：見ていない。「初めて現れる」は Howard 2004 と SEP によると note に明記した。
- Bohr 1949 の頁：資料で揺れるので書かない形にした。
- Esfeld 1999 の書評の中身：Crossref の題は "Book review" で著者名もない。本文ではローレンスが典拠として挙げている、とだけ書いた（第12章と同じ扱い）。
- Heisenberg 1934 年の講演の原文：Schlosshauer–Camilleri の引用による（本文は「シュロスハウアーとカミレリの調査によれば」と明示済み）。

## 5. 編集者の判断が必要な事項・他章に波及する事項

- 規則とハイゼンベルクの制限の関係を「本書の読み方」として残した。不要なら、ハイゼンベルクの理由を述べる一文だけにしてもよい。
- 分量（約 4.8 万字）は改稿報告のとおり目安を大きく超える。今回は増やしていない（数文の追加のみ）。
- 第16章 l.488 の (A)(B) の断り書きは、本章の改名に合わせて削除した（第16章の報告にも記載）。
- 新しい key `crull2011`・`esfeld1999` は appC.yaml に入っていない（EDITOR-TODO に記載）。
