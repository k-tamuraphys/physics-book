# 執筆報告：第11章「測定過程の量子力学 — 測定理論とハイゼンベルク切断」（ch:11）

## 0. 成果物

| 種類 | パス |
|---|---|
| 本文 | `book/ch11.md`（全体 約 10.3 万字（バイトではなく文字）、数式・図・参照・ボックス記号を除いた地の文 約 2.6 万字） |
| 文献 | `book/refs/ch11.yaml`（28 件。うち 10 件は既存章の yaml と同一内容で再登録） |
| 図 | `fig-11-box`, `fig-11-premeasurement`, `fig-11-sg-pointer`, `fig-11-chain`（`interactive="measurement-chain"`）, `fig-11-visibility`, `fig-11-weak`, `fig-11-povm`（各 svg/pdf/png。スクリプトは `figures/src/fig_11_*.py`。すべて png を目視確認） |
| 検算 | `checks/ch11_measurement.py`（全 assert 通過） |

`build/build.py html` で ch11 に関する警告は 0 件（未執筆の ch14 のラベル `sec:14-cut` への参照が「??」になるのみ）。

地の文が目安（12,000〜20,000 字）を超えたのは、OUTLINE の必須項目（前測定、SG の例、連続的な指針、切断の定理と証明、ただし書き二つ、明瞭度の導出、量子消去、間接測定模型からの測定演算子の導出、POVM の三つの例、測定とは何か、コラム）をすべて省略なしで書いたためである。

## 1. 設計メモ（執筆前）

| 節 | ミナトが知っていること | 新たに定義する語・記号 | 例・図・式 | 想定した素朴な疑問 |
|---|---|---|---|---|
| open-box | 要請1〜5、箱としての装置（sec:03-born）、例 ex:01-pointer（古典の測定模型） | （なし） | fig-11-box | 装置も原子なのになぜ別扱いか |
| von-neumann | テンソル積、積状態の判定、部分トレース、見かけの混合、非選択的測定、$\hat p=-i\hbar\partial_x$、ガウス波束、SG の古典的な力 | 準備完了状態、指針・指針状態、理想的な測定相互作用、CNOT（第10章で既出）、前測定、$\hat x_{\mathrm M},\hat p_{\mathrm M}$ | CNOT 行列、数値例 $\sqrt{0.7},i\sqrt{0.3}$、ガウス重なり、SG のハミルトニアン、fig-11-premeasurement, fig-11-sg-pointer | 「U を工夫すれば一つの結果になるのでは」（定理で回答）、「原子は本当は上か下を飛んでいるのでは」（question） |
| chain | 前節 | フォン・ノイマン連鎖、切断を $k$ 段目の後に置く、ハイゼンベルク切断（定義） | 定理と証明、3 段の連鎖の数値例、fig-11-chain、実験 4 によるただし書き (ii) | 「切断はミクロとマクロの境界では」（question） |
| which-path | MZ（第5章の基底）、明瞭度 $V=2\abs{\rho_{01}}$（第5章） | 量子消去、$\theta_{\mathrm M}$, $\vartheta$ | 明瞭度の導出、部分的な記録の例、fig-11-visibility | 「擾乱で干渉が消えるのでは」（本文で回答） |
| general | 前節、半正定値 | 間接測定模型、プローブ、測定演算子（クラウス演算子）、POVM、理想的な測定、弱い測定 | 測定演算子の導出、弱い測定、誤りのない識別、光子検出、fig-11-weak, fig-11-povm | 「POVM は新しい物理か」（本文と note で回答） |
| what-is-measurement | 全体 | （まとめ） | key ボックス | 「人間が見る必要は」（本文） |
| error-disturbance | ロバートソン不等式 | 準備の不確定性／誤差–擾乱／同時測定の不確定性 | 小澤の不等式（主張のみ） | — |

## 2. 各節の要旨（後続章の執筆者向け）

- **sec:11-open-box**：第II・III部の「装置を箱として扱う」扱いを確認し、装置も量子系として要請4・5 で記述する方針を立てる。問い 1（相互作用の後の状態は一つの結果を示すか）、問い 2（切断の位置で予言は変わるか）、問い 3（要請2・3 は要請4 から導けるか）を立てる。図 fig-11-box。
- **sec:11-von-neumann**：理想的な測定相互作用の定義（def:11-good-measurement、式 eq:11-good：固有状態を乱さず、直交する指針状態へ正しく対応させる）。量子ビット装置では CNOT（eq:11-cnot、$\ket{M_{\mathrm r}}=\ket{M_0}=\ket0_{\mathrm M}$）。線形性から前測定の式 eq:11-premeasurement。定理 thm:11-linearity（ユニタリな相互作用は一つの結果を選べない。内積の保存だけで証明）。前測定の定義。縮約状態 eq:11-reduced が第5章の非選択的測定と同じ形になり、第5章の question「非対角成分はどこへ」に答える（相関として全体に残る）。ただし見かけの混合。連続的な指針 $g\hat A\otimes\hat p_{\mathrm M}$（例 ex:01-pointer の量子版）、平行移動 eq:11-translation、ガウス波束の重なり eq:11-pointer-overlap（$d=2\sigma$ で 0.61、$6\sigma$ で 0.011、$10\sigma$ で $3.7\times10^{-6}$）。SG では原子の位置が指針（eq:11-sg-hamiltonian、運動量が $\pm\kappa$ ずれる）。question で実験 4 を使い「どちらか一方を飛ぶ」読みを否定（ボーム力学は別と明記）。
- **sec:11-chain（核心）**：(a) S に、(b) M に、(c) M′ に要請2 を適用して同じ予言。フォン・ノイマン連鎖の定義。**定理 thm:11-cut（切断の移動可能性）**を 4 項目（確率、条件付き状態、後の記録との整合、S だけの測定の予言）で述べ、帰納法で省略なく証明（連鎖の状態 eq:11-chain-state）。例 ex:11-chain-numeric（S, M, M′, O の 4 量子ビット、0.7/0.3）。図 fig-11-chain（interactive="measurement-chain"）。**定義 def:11-cut（ハイゼンベルク切断）**は操作的定義。key ボックス（移動可能性と消去不能性）。歴史：フォン・ノイマン 1932 の移動可能性、「切断」の語はハイゼンベルクの 1934〜35 年の講演・論考と EPR への未公刊応答原稿（Schlosshauer–Camilleri 2011 による）、三者の切断が同一概念でないことを一言、詳細は sec:14-cut。清水 2002 の日本語の説明。ただし書き (i)：切断は消去できない（$\abs{c_j}^2$ を確率と読むこと自体が要請2）。ただし書き (ii)：S+M の重ね合わせを検出する測定では予言が 1 と 1/2 に分かれる。**実験 4 を、切断を原子の位置より後に置くと誤った予言（50%）になる例として使った**（第14章の「切断を置ける範囲・下限」の例と同じ）。question「切断はミクロとマクロの境界では」。
- **sec:11-which-path**：第5章の基底（$\ket1$＝経路 B×$i$、D0↔$\ket+$）で、記録装置つき MZ を計算。$\rho_{01}=\tfrac12e^{-i\varphi}\braket{M_1}{M_0}$（eq:11-rho01）、**明瞭度 $V=\abs{\braket{M_0}{M_1}}$（eq:11-visibility）**。key ボックス。部分的な記録の例（$\vartheta=60^\circ$ で 0.5）。意味：(1) 擾乱ではない（対角成分不変、Scully–Englert–Walther 1991、Dürr 1998）、(2) 誰かが読む必要はない、(3) 実験 4 の説明。デコヒーレンスの原型と予告。量子消去（条件付きで $\cos^2(\varphi/2)$ と $\sin^2(\varphi/2)$、合計は 1/2 で信号不可能性と整合）。
- **sec:11-general**：間接測定模型の定義、測定演算子の定義式 eq:11-mm、確率 eq:11-povm-prob、完全性 eq:11-completeness の導出（定理 thm:11-indirect）。定義 def:11-povm（測定演算子、POVM $\hat E_m=\hat M_m^\dagger\hat M_m$）。射影測定は特別な場合、CNOT 模型から $\hat M_j=\ketbra jj$。ナイマルクの定理（主張のみ）と小澤 1984。例 ex:11-weak（強さ $\chi$、eq:11-weak-ops、$P_{\mathrm c}=(1+\sin\chi)/2$、$\Pr(x=-1)=(1-\cos\chi)/2$、$(2P_{\mathrm c}-1)^2+\cos^2\chi=1$）、弱値は論争ありと一言。例 ex:11-discrimination（$\ket0$ と $\ket+$ の誤りのない識別、成功確率 $1-1/\sqrt2\approx0.293$、射影測定では 0.25。第10章のヘルストロム 0.854 と対比）。例 3：光子検出（再現性なし）。note：POVM も切断を M の後に置いた記述にすぎない。
- **sec:11-what-is-measurement**：測定過程の三段階（前測定、増幅と記録、一つの結果）。(1)(2) は要請4・5 で記述でき、(3) は出てこない。**人間や意識は (1)(2) に必要ない**ことを明示し、(3) の場所を意識に置く立場は論理的にはありうるが、意識を必要とする実験事実はないと (c) 合意として述べた。「測定」が特別なのは物理過程としてではなく要請2・3 を適用する場所としてである。key ボックス（到達目標 4 の答え）。
- **sec:11-error-disturbance（コラム）**：準備の不確定性（ロバートソン）、誤差–擾乱（小澤の不等式 eq:11-ozawa、Erhart 2012、Rozema 2012、BLW 2013 による反論、論争中）、同時測定（Arthurs–Kelly 1965）。例 ex:11-weak は誤差–擾乱の最も簡単な例。
- **sec:11-summary**：C2 の現状、summary（到達目標 4・7 の現時点の答え）、次章への接続。**sec:11-reading**：文献案内。

## 3. この章で定義した用語・記号

| 用語・記号 | 定義箇所 |
|---|---|
| 準備完了状態 $\ket{M_{\mathrm r}}$、指針、指針状態 $\ket{M_j}$ | sec:11-von-neumann |
| 理想的な測定相互作用 | def:11-good-measurement（式 eq:11-good） |
| 制御 NOT（CNOT）、制御側・標的側 $\hat U_{\mathrm{CNOT}}$ | sec:11-von-neumann（eq:11-cnot。第10章 sec:10-no-cloning で同じ記号で既出なので、そちらを参照した） |
| 前測定（premeasurement） | sec:11-von-neumann |
| 指針の位置・運動量 $\hat x_{\mathrm M},\hat p_{\mathrm M}$、相互作用の強さ $g$ | sec:11-von-neumann |
| フォン・ノイマン連鎖、$\mathrm M^{(k)}$, $\ket{M^{(k)}_j}$, 射影 $\hat\Pi^{(k)}_j$、「$k$ 段目の後に切断を置く」 | sec:11-chain |
| ハイゼンベルク切断（単に「切断」） | def:11-cut |
| 観測者の状態 $\ket{O_j}$ | sec:11-chain |
| 記録状態の偏角 $\theta_{\mathrm M}$、記録の角度 $\vartheta$ | sec:11-which-path（節内のみの記号） |
| 量子消去（quantum eraser） | sec:11-which-path |
| 間接測定模型、プローブ | sec:11-general |
| 測定演算子（クラウス演算子）$\hat M_m$、POVM $\hat E_m$ | def:11-povm |
| 理想的な測定（再現性を持つ測定） | sec:11-general |
| 弱い測定、測定の強さ $\chi$（例内の記号 $\epsilon$, $P_{\mathrm c}$） | ex:11-weak |
| 誤りのない識別の POVM $\hat E_+,\hat E_0,\hat E_?$、$s$, $k$ | ex:11-discrimination（例内のみ） |
| 準備の不確定性・誤差–擾乱・同時測定の不確定性、$\epsilon(A)$, $\eta(B)$ | sec:11-error-disturbance（コラム） |

## 4. ラベル一覧（他章から参照されうるもの）

- 節：`sec:11-open-box`, `sec:11-von-neumann`, `sec:11-chain`, `sec:11-which-path`, `sec:11-general`, `sec:11-what-is-measurement`, `sec:11-error-disturbance`, `sec:11-summary`, `sec:11-reading`
- 定義：`def:11-good-measurement`（理想的な測定相互作用）, `def:11-cut`（ハイゼンベルク切断）, `def:11-povm`（測定演算子と POVM）
- 定理：`thm:11-linearity`（ユニタリな相互作用は一つの結果を選べない）, `thm:11-cut`（切断の移動可能性）, `thm:11-indirect`（間接測定模型から得られる測定演算子）
- 例：`ex:11-chain-numeric`（3 段の連鎖）, `ex:11-weak`（弱い測定）, `ex:11-discrimination`（誤りのない識別）
- 式：`eq:11-good`, `eq:11-cnot`, **`eq:11-premeasurement`**（$\alpha\ket0\ket{M_0}+\beta\ket1\ket{M_1}$。第V部の試金石 T1）, `eq:11-reduced`, `eq:11-translation`, `eq:11-pointer-overlap`, `eq:11-sg-hamiltonian`, `eq:11-chain-state`, `eq:11-rho01`, **`eq:11-visibility`**（明瞭度 $=\abs{\braket{M_0}{M_1}}$。第13章で使う）, `eq:11-mm`, `eq:11-povm-prob`, `eq:11-completeness`, `eq:11-weak-ops`, `eq:11-ozawa`
- 図：`fig:11-box`, `fig:11-premeasurement`, `fig:11-sg-pointer`, `fig:11-chain`（interactive="measurement-chain"）, `fig:11-visibility`, `fig:11-weak`, `fig:11-povm`

## 5. NOTATION.md への追加提案・OUTLINE からの変更

- 追加記号の提案：$\hat U_{\mathrm{CNOT}}$（第10章と共通）、$\hat x_{\mathrm M},\hat p_{\mathrm M}$（指針の位置と運動量）、$\mathrm M^{(k)}$, $\ket{M^{(k)}_j}$（連鎖の $k$ 段目の装置）、$\ket{O_j}$（観測者の記憶の状態）、$\hat\Pi$（射影。第6章でも使用）。いずれも本文で定義済み。
- 用語の追加提案：**理想的な測定相互作用**、**前測定**、**間接測定模型**、**プローブ**、**量子消去**、**弱い測定**、**理想的な測定**（再現性を持つ測定）。
- OUTLINE からの変更・追加：
  - 定理 thm:11-linearity（内積の保存による「一つの結果を選べない」ことの証明）を追加した。第12章の三つ組の証明の前段になる。
  - 切断の定理に主張 3（後の記録との整合）と主張 4（S だけの測定の予言の不変性）を加えた。主張 4 はただし書き (ii) との対比のため。
  - ただし書き (ii) の具体例として、第2章の実験 4（SG の再合流）を使った。第14章の OUTLINE の「下限：SG の再合流実験では切断を原子の位置の前に置くと誤った予言」と同じ論点である。**用語の向きに注意**：本章では「原子の位置（指針）に要請2・3 を適用する＝切断を原子の位置の**後**に置く」と書いた（量子的に記述する側にスピンと位置を入れ、その指針を読む、という意味）。第14章 OUTLINE の「原子の位置の前」と表現が逆に見えるが、指している状況は同じ（原子の位置を量子的に扱わず古典的に確定させること）なので、第14章の執筆者は表現を合わせてほしい。
  - POVM の例 3（光子検出）は測定演算子 $\ketbra01$, $\ketbra00$ で具体化した。
  - 図 `fig-11-povm`（識別 POVM の向きと成功確率）を追加した（OUTLINE の 6 枚＋1）。
  - `sec:11-reading`（文献案内）を追加。

## 6. 確認できなかった事実・他章への注意

- **Web 検索**：この環境では使えた（拒否されなかった）が、主な書誌は Crossref API（DOI 指定）と arXiv API で照合した。照合済み：Maudlin 1995、Wigner 1963、Fine 1970、Ivanovic 1987、Dieks 1988、Peres 1988、Ozawa 1984/2003、Erhart 2012、Rozema 2012、Busch–Lahti–Werner 2013、Busch–Heinonen–Lahti 2007、Scully–Englert–Walther 1991、Scully–Drühl 1982、Walborn 2002、Huttner 1996、Aharonov–Albert–Vaidman 1988、Arthurs–Kelly 1965、Schlosshauer 2004（Crossref の発行年は 2005。yaml に注記）、Schlosshauer–Camilleri 2011（AIP Conf. Proc. 1327）、Busch–Lahti–Mittelstaedt 1996。
- **フォン・ノイマン 1932**：書誌は既存章と同じ（原典は未取得）。「切断を移動しても統計が変わらないことを示した」は研究ノート B §1.1（SEP qt-issues 経由）による。「境界に恣意的な部分があるとした」は研究ノート B §2.4 による SEP "Copenhagen Interpretation"（Faye 2024）の要約に依拠し、`faye2024` を引いた（SEP の本文は本章執筆時に再確認していない）。
- **ハイゼンベルクの「切断」の出典**：研究ノート B §2.3（Schlosshauer–Camilleri 2011 の本文で確認されたもの）に従い、1934〜35 年の講演・論考と 1935 年の未公刊原稿としてだけ書いた。原典（Pauli 書簡集所収の原稿、Bacciagaluppi–Crull 2009）は未確認。英語版 Wikipedia "Heisenberg cut" は使っていない。
- **ナイマルクの定理**：書誌は記憶のみ（研究ノート C）なので原論文は引かず、Nielsen–Chuang と Peres の教科書、および Ozawa 1984 を引いた。
- **Arthurs–Kelly の「ばらつきの積の下限が $\hbar/2$ の 2 倍」**：研究ノート C §2.2 の要約に依拠（論文本文は未読）。
- **Nielsen–Chuang の節番号（2.2.3〜2.2.6）、フォン・ノイマンの第 VI 章**：記憶による。
- **第12章の執筆者へ**（自分）：ただし書き (ii) の数値（1 と 1/2）を本章でも先に示した。
- **第13章の執筆者へ**：明瞭度の式は `eq:11-visibility`（$V=\abs{\braket{M_0}{M_1}}$）、非対角成分は `eq:11-rho01`（$\rho_{01}=\tfrac12e^{-i\varphi}\braket{M_1}{M_0}$）。基底は第5章と同じ（$\ket0$＝経路 A、$\ket1$＝経路 B×$i$、D0↔$\ket+$）。デコヒーレンス因子 $r(t)=\braket{E_1(t)}{E_0(t)}$ は、本章の $\braket{M_1}{M_0}$ と同じ順序の内積になっているので、$\rho_{01}\propto r(t)$ とそのまま対応する。本章では「環境との相互作用で干渉が見えなくなる現象（デコヒーレンス。第13章）」として予告だけしており、デコヒーレンスを定義していない。
- **第14章の執筆者へ**：定義 `def:11-cut` は操作的定義であり、ボーア・ハイゼンベルク・フォン・ノイマンの違いは「同一の概念ではない」と一言書いただけで、詳細を `sec:14-cut` に送った。切断はミクロとマクロの境界ではないことは本章の question で先に述べたので、第14章の note (a) では本章を参照できる。ウィグナーの意識説の撤回は第12章で「二次資料で知られ、原典未確認」とした。
- **第3章・第5章の不整合（既知）**：第3章は位相板を下の経路（透過側）、第5章は経路 B（反射側）に置いている。本章は第5章の基底に従い、「位相板をどちらに置くかで $\varphi$ の符号が変わるだけ」と注記して回避した。
- **第10章の執筆者へ**：第10章 `sec:10-no-cloning` が「第11章で詳しく扱う CNOT」と書いており、本章はそれを受けて同じ記号 $\hat U_{\mathrm{CNOT}}$ を使った。第10章の「第11章で定義する一般の測定」は `def:11-povm`、直交しない状態の識別の POVM 版は `ex:11-discrimination`。

## 7. ペルソナ通読で見つけた問題と対応

（下に記載）
