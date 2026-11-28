# 技術査読：第12章　観測問題

## 1. 総評

内容は信頼できる。M1〜M3 の文面は、Maudlin (1995) の 1.A〜1.C の原文と対応している（原文は Web 上の論文 PDF の抜粋と、それを引用する arXiv:1305.6940 で確認した）。ウィグナーの友人の計算（友人の記述で 1/2、ウィグナーの記述で 1）、不溶性の議論、基底の書き換えは正しい。直した点は三つある。三つ組の証明で「何を使ったか」の要約が不正確で、手順 3 のラベル対称性の前提と、別証 1・2 の追加の前提を書いていなかった。ウィグナーが意識説を離れた経緯を、出典つきの記述にした。P1〜P3 の区別に出典を付けた。

## 2. 直した誤り

| 場所 | 重大度 | 誤り | 修正 | 根拠 |
|---|---|---|---|---|
| 定理 thm:12-trilemma の後の総括（旧 l.116） | 中 | 「三つの道筋のいずれでも、使ったのは M1、M2、装置の条件だけである（手順 3 だけは理想的な相互作用を加えた）」は誤り。手順 3 は (a) のラベル対称性の前提（状態から性質を読む規則は 0/1 の名前の付け方によらない）を使っている。別証 1 は統計の実験事実（同じ準備から異なる結果）を、別証 2 は M1 の中身として固有値・固有状態リンクを使っている。重みについて対称でない読み取りの規則（「重みの大きい結果を指定する」）を M1 と組み合わせると、手順 3 だけでは不整合が出ない。これが証明の穴になっていた。 | 各道筋が追加で使う前提を明記した。対称でない読み取りの規則では手順 3 が効かず、その場合は別証 1 が不整合を示すことを書いた。手順 3 の対称性の議論がモードリン自身の議論（"simply by symmetry"）と同じであることを出典つきで添えた。 | 証明を一行ずつ追った。モードリンの議論の文言は arXiv:1305.6940 の引用で確認。 |
| ウィグナー自身の結論（旧 l.253）と応答 4（旧 l.335） | 中 | 「離れたと伝えられている…一次資料で確かめていないので立ち入らない」は執筆事情の記述で、出典がなかった。 | Lawrence 2025 の本文に合わせて書き直した。ウィグナーは 1960 年代から 70 年代のはじめまで意識の考えを書き続けたが、ツェーの 1970 年の論文とその後の研究に説得されて考えを改めた。巨視的な装置も環境を考慮すれば実効的に古典的に振る舞いうる、という理解が説得力を持った。典拠として Lawrence が Esfeld 1999 の書評を挙げていることも添えた。応答 4 の「離れたとされ」にも \cite{lawrence2025} を付けた。`lawrence2025`, `zeh1970`（ch14.yaml と同じ書誌）と、新しく `esfeld1999` を ch12.yaml に登録した。 | arXiv:2509.13470 の PDF 本文（§III.A の該当段落と脚注 26）。Esfeld の書誌は Crossref（DOI 10.1016/S1355-2198(98)00031-8：Stud. Hist. Phil. Mod. Phys. 30(1), 145–154, 1999。Crossref の題は "Book review" だが、PhilPapers で "Essay Review: Wigner's View of Physical Reality"、Collected Works B/6 の書評と確認）。 |
| sec:12-three-problems 冒頭 | 低 | P1〜P3 の区別に出典がなかった。 | シュロスハウアーの総説の整理（確定した結果の問題と選好基底の問題、それとは別に量子から古典への移行）にならったものであることを、\cite{schlosshauer2004} 付きで書いた。 | arXiv:quant-ph/0312059 の本文 §II（"We shall therefore regard the measurement problem as composed of both the problem of definite outcomes and the problem of the preferred basis"、§II.D "The quantum-to-classical transition"）。 |
| 例 ex:12-wigner（2 か所）、応答 2 | 低 | 「検算スクリプトで確かめた」の作業報告の形が 3 か所あった。 | 手で追える 2 か所は削除した。装置 6 次元の数値比較は「付属の検算スクリプトで試せる」という読者の使い道の形にした。 | REVISER-BRIEF。 |
| ch12.yaml `adler2003` の note | 中 | 「デコヒーレンスが与える混合は見かけの混合であり…と論じた」は Adler の議論と違う。 | 「観察される互いに直交する結果の状態は、同じ初期状態から決定論的なユニタリ発展では生じえず、この点はデコヒーレンスによって緩和されない」に直した。 | arXiv:quant-ph/0112095 の本文。 |
| ch12.yaml 書誌 | 低 | `bell1990` の venue に「終頁は資料により 40 または 41」、`wigner1961` に「原本の頁と刊行年は資料により揺れがある」、`schlosshauer2004` に Crossref の年の注記、`bassi2000` は始頁だけ。 | bell1990 を Crossref の 33–41 に確定した（ch14, ch15, ch16, appC も同じ内容に）。wigner1961 は揺れのある原本の頁・年を書かず、出版社と、Crossref で確認した再録の頁 247–260 だけにした（ch14, appC も同じ）。schlosshauer2004 は「76(4), 1267–1305」にした。bassi2000 を 373–381 にした。 | Crossref。 |

## 3. 確認した事項

- **M1〜M3 とモードリンの原文**：1.A "The wave-function of a system is complete, i.e. the wave-function specifies (directly or indirectly) all of the physical properties of a system." / 1.B "...always evolves in accord with a linear dynamical equation..." / 1.C "Measurements ... always (or at least usually) have determinate outcomes..."、"Formally, the following three claims are mutually inconsistent"。本文の M1（直接にあるいは間接に指定）、M2（線形なユニタリ発展。本書は「測定装置や観測者を含む系についても例外はない」を補う）、M3（ただ一つの確定した結果）は、それぞれ 1.A〜1.C に対応する。第二の三つ組 2.A〜2.C（決定論的な発展、同じ初期状態から異なる結果とボルンの規則）が別証 1 にあたる、という注も正しい。結果・統計・効果の三つの問題の区別（文献案内）も正しい。
- **過程 1・過程 2**：SEP qt-issues（Myrvold 2022）の記述と一致した。過程 1 が測定、過程 2 がユニタリ発展である。
- **応答 4 のフォン・ノイマンの扱い**：SEP qt-issues は "Neither von Neumann nor Dirac take awareness of the result by a conscious observer to be a necessary condition for collapse" と書き、「フォン・ノイマン–ウィグナー解釈」という呼び方を誤解としている。本文の記述と \cite{myrvold2022} は合っている。
- **ウィグナーの友人**：$\hat\Pi$ の行列、W の記述で 1、F の記述（混合）で $\tfrac12\cdot\tfrac12+\tfrac12\cdot\tfrac12=1/2$。$\hat U^\dagger$ を使った実行手順と、三状態の記憶でも同じ確率になることは、`checks/ch12_measurement_problem.py` と手計算で確かめた。切断の言い方は NOTATION §3.6-6 に合っている（「S と F の間」「実験室と W の間」）。
- **不溶性の議論**：$\hat\Pi_0\hat\rho_{\text{後}}\hat\Pi_1\neq0$、$\Tr(\hat X\hat X^\dagger)=\tfrac14\sum_kq_k^2$（ユニタリ性から $\braket{M_1^{(k)}}{M_1^{(l)}}=\delta_{kl}$）を確かめた。ウィグナー 1963、ファイン 1970、ブッシュ–ラハティ–ミッテルシュテット 1996、バッシ–ギラルディ 2000 の書誌は Crossref と一致する。
- **シュレーディンガー 1935**：「burleske Fälle」の言い回しと、背理法としての意図は `research/B` §1.2（SEP qt-epr 経由）と一致する。
- **基底の書き換え** eq:12-basis-rewrite と、$\abs\alpha\neq\abs\beta$ でシュミット分解が一意になる注意は正しい。
- **ベル 1990（FAPP）**、**マイヴォルドの三分類**：SEP の記述と一致する。

## 4. 確認できなかった事項

- ウィグナーが立場を変えた経緯の一次資料（ウィグナー自身の後年の著作、Esfeld 1999 の本文）は閲覧していない。本文は「ローレンスの解説によれば」とし、ローレンスが挙げる典拠（Esfeld 1999）を示す形にとどめた。
- Wigner 1961 の原本の頁と刊行年は確定できなかった。図書目録では 1962 年の版しか見つからず、頁は 284–302／303 と揺れる。巻末の venue には書かない形にした。

## 5. 編集者の判断が必要な事項・他章への波及

- `wigner1961` の label と本文の「1961 年の論文」：図書目録と SEP は 1962 年とする。物理の文献の慣用は 1961 年である。全章の表記を変えるかどうかは編集判断（EDITOR-TODO に記載）。
- 第14章で同じ経緯を書く場合は、`esfeld1999` を ch14.yaml に登録できる。ch14.yaml の lawrence2025 の note にある「30B, 145」は、Crossref では 30(1), 145–154（EDITOR-TODO に記載）。
- 定理の証明の総括を直したので、第13章 l.722 の「定理 thm:12-trilemma の証明は装置の大きさや構造によらなかった」は、そのまま正しい（追加の前提は装置の大きさに関係しない）。
