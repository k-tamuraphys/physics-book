# 技術査読：第6章 複合系とエンタングルメント

対象：`book/ch06.md`（全文を通読）、`book/refs/ch06.yaml`、`checks/ch06_entanglement.py`、図 `fig-06-*`（5 枚）。

## 1. 総評

この章の物理・数学は信頼できる。テンソル積、積状態の判定、分離可能な状態の定義（混合状態では「分離可能でない」をエンタングルメントの定義にしている）と純粋状態での一致、相関の上限 $E_{xx}+E_{zz}\le1$、一重項状態の回転不変性と $E=-\vb a\cdot\vb b$、部分トレースの導出、シュミット分解（任意の次元で成り立つ証明）、純粋化、見かけの混合の論証、信号不可能性の証明を、すべて一行ずつ追った。どれも正しい。誤りは出典の 1 か所（中。指示 13 の Adler 2003）と、信号不可能性の定理の括弧書きに根拠がなかった点（低）、書誌 2 件（低）である。

## 2. 直した誤り

| # | 重大度 | 場所 | 誤り | 修正 | 根拠 |
|---|---|---|---|---|---|
| 1 | 中 | sec:06-improper「なぜこの区別が重要なのか」（l.918）と `ch06.yaml` | 「デコヒーレンスの論争の核心の一つは、得られる混合が見かけの混合だという点にある」の出典が Adler 2003 で、yaml の note も「見かけの混合であると論じた」としていた。Adler は密度行列・見かけの混合を論じていない | 文はそのまま残し、出典を Schlosshauer 2004 に替えた。「シュロスハウアー（M. Schlosshauer）の総説も、デコヒーレンスの後の縮約密度演算子は見かけの混合であり、その各項を系が実際にとっている確定した状態とみなすことは標準的な規則のもとでは許されない、と指摘している」を加えた。yaml は adler2003 を削除し、schlosshauer2004（書誌は ch12/ch13/appC と同一）を追加した | Adler 2003 本文（arXiv:quant-ph/0112095v3）を読んだ。論点は「直交する結果の状態 (6a)(6b) は同じ初期状態からユニタリ発展では生じえず、デコヒーレンスはこれを緩和しない」で、密度行列・混合の語は出てこない。Schlosshauer 2004（arXiv:quant-ph/0312059）§III.B・§III.E は "ρ_SA dynamically evolves into the improper ensemble … the orthodox rule … prohibits regarding the components … as corresponding to individual well-defined quantum states" と明言している |
| 2 | 低 | 定理 thm:06-no-signaling の後 | 定理の括弧書き「第11章の一般の測定でも同じことが成り立つ」に根拠がなく、第11章にもこの主張の証明はない（roadmap・summary の「アリスがどんな測定をしても」もこれに依存している） | 定理の文面は変えず、証明の後に一段落を加えた：一般の測定は、補助の系を加えて、ユニタリ操作と射影測定を施すことで実現できる（第11.5節、ナイマルクの定理）。補助の系を加えてもボブの縮約は変わらず（$\Tr\hat\sigma=1$）、その後は「A＋補助の系」に対する定理の範囲に入る | 証明を追って確認した。補題からも $\sum_m\Tr_{\mathrm A}[(\hat M_m\otimes\hat I)\hat\rho(\hat M_m^\dagger\otimes\hat I)]=\Tr_{\mathrm A}\hat\rho$ が直接出る |
| 3 | 低 | `ch06.yaml` schrodinger1935b の venue（ch10/ch12/appC.yaml の同じキーも） | venue が第 1 回（pp. 807–812）だけで、本文の「Verschränkung の語を導入した」を支えない。この語が出るのは第 3 回（§10〜14、pp. 844–849） | 「Die Naturwissenschaften 23, 807–812, 823–828, 844–849（3 回分載）」に。4 ファイルとも該当行だけを書き換えた（appC.yaml は直前に読み直した） | Crossref で 3 回分（10.1007/BF01491891, BF01491914, BF01491987）を確認。原文の目次（§11 "Die Aufhebung der Verschränkung"、846 頁付近。https://www.fisicafundamental.net/relicario/doc/SituationinderQuantenmechanik_Schrodinger.pdf ）と、Trimmer 訳の「three-part 1935 paper」の記述（Proc. Am. Philos. Soc. 124, 323）で確認 |
| 4 | 低 | `ch06.yaml` preskill2015 の label | appC.yaml と食い違い、lint が警告していた | 「Preskill 2015」 | lint の警告 0 を確認 |
| 5 | 低 | `checks/ch06_entanglement.py` の docstring | 執筆環境の固定パス | 「実行: python3 checks/ch06_entanglement.py」 | 指示 17 |

## 3. 確認した事項

**定義・定理（指示 10）**
- 要請5、クロネッカー積、$(\hat X\otimes\hat Y)(\hat X'\otimes\hat Y')$、外積とテンソル積の等式 eq:06-outer-tensor は正しい。次元の表（純粋 $2^{n+1}-2$、混合 $4^n-1$）も正しい。
- thm:06-product-test（det C=0）、$\ket w$ の判定（−1/2）と最大エンタングル（$CC^\dagger=\hat I/2$）は正しい。
- def:06-separable：分離可能でない混合状態を「エンタングルした状態」と定義しており、標準の定義と一致する。純粋状態で積状態と一致することの証明（$\ket\eta\perp\ket\Psi$ ではさむ）も正しい。
- thm:06-separable-bound：$E_{xx}=r_xs_x$ などとコーシー–シュワルツで、上限 1。$\hat\rho_{\mathrm{cl}}$ で等号、$\ket{\Phi^+}$ で 2。
- 一重項状態：$\ket{\uparrow_{\vb n}}\otimes\ket{\downarrow_{\vb n}}$ などの展開と、$\ket{\Psi^-}=-e^{-i\varphi}(\cdots)/\sqrt2$ を再計算した。同時確率 eq:06-singlet-joint、$E=-\cos\Theta$、$\bra{\Psi^-}\hat\sigma_j\otimes\hat\sigma_k\ket{\Psi^-}=-\delta_{jk}$（$\hat\sigma_x\otimes\hat\sigma_z\ket{\Psi^-}=-(\ket{00}+\ket{11})/\sqrt2$ も）、表 tbl:06-singlet の値も確認した。全スピン：$[\hat S_x,\hat S_z]=-2i\hat S_y$、$\hat S_{x,z}\ket{\Psi^-}=0$、$\ket{00}$ で $\hat S_x$ は確定しない。
- 部分トレース：要請 eq:06-reduced-req からの導出、一意性（$\hat X=\ketbra{j'}{j}$）、二つの形の同値、ブロック規則、$\hat\rho_{\mathrm B}=(C^\dagger C)^{\mathsf T}$、半正定値性を確認した。「局所的な測定の統計は縮約密度演算子だけで決まる」は定義の要請そのものとして示されている。
- シュミット分解（thm:06-schmidt）：$\braket{\tilde w_{i'}}{\tilde w_i}=\lambda_i\delta_{ii'}$ の導出は次元によらない。項の数が小さいほうの次元以下であることの論証も正しい。付録A（sec:A-schmidt）は特異値分解で別証明を与えており、本文と矛盾しない。
- thm:06-product-pure、thm:06-purification、$\ket w=(\ket0\ket++\ket1\ket-)/\sqrt2$、純粋化の例と、ボブの x 測定による $\ket{\uparrow_{\vb n_\pm}}$（ステアリング）を確認した。

**信号不可能性（指示 11）**：補題（A 側の巡回性）の成分計算は正しい。射影測定とユニタリについての証明も正しい。一般の測定は #2 のとおり補った。「形式から言えること（証明済み）」は射影測定とユニタリに限定されている。書き分けも適切である：「相関は（条件付き状態として）変わる」と「ボブの無条件の状態は変わらない」、同時性の相対性、さらに「信号不可能性は (L) より弱い」（第7章 l.865 以降と整合）。GRW 1980（Lett. Nuovo Cimento 27, 293）への帰属は Crossref で確認した。

**真の混合／見かけの混合（指示 12）**：定義、d'Espagnat 1976 の書誌（W. A. Benjamin, 1976, ISBN 0-8053-2383-X。確定済みのとおり）、論証を確認した。論証は「アリスの量子ビットは本当は何らかの純粋状態」⇒「各対は $\ketbra{\psi_k}{\psi_k}\otimes\hat\rho_{\mathrm B}^{(k)}$」⇒「全体は分離可能」⇒「$E_{xx}+E_{zz}\le1$ に反する」という順である。各対の全体が混合でもよい場合の議論（縮約が純粋なら各成分が積状態）も正しい。結論は「全体が純粋状態 $\ket{\Phi^+}$ にあること（その相関）と両立しない」で、正確である。用法は第5章（経緯の区別）、第12章 l.263・l.349、第13章 l.398・l.735 と一致する。

**歴史・実験（指示 14）**：Schrödinger 1935（PCPS 31, 555 で entanglement、Naturwissenschaften で Verschränkung）、EPR 1935 は Crossref で確認した。実験の数値も確認した：Kwiat et al. 1995（PRL 75, 4337）、Hensen et al. 2015（1.3 km。Nature 526, 682 の題に明記）、Yin et al. 2017（Science 356, 1140、1203 km）。Bohm & Aharonov 1957（Phys. Rev. 108, 1070）、Bell 1981、Horodecki 2009 も確認した。複製不可能定理は本章では扱っていない。

**手袋の例（指示 15）**：第1章（sec:01-composite）の手袋、第7章 l.74・l.82（「前章からの宿題：2 方向なら手袋で説明できる」）と一致している。「2 方向なら z と x の値を両方持たせた手袋で再現できる」「任意の方向ではベルの定理（第7章）」と書き分けており、第7章の内容を先取りして言い過ぎてはいない（l.614 も「いくつかの方向の組を組み合わせると」）。

**図**：5 枚とも本文・キャプションと一致した（fig-06-tensor の $2^{n+1}-2$, $2^n-1$, $6n$。fig-06-correlations の 0.5/0.25。fig-06-singlet-corr の 6 角度と 60° で 1/4。fig-06-nosignaling。fig-06-reduced）。

**検算・ビルド**：`checks/ch06_entanglement.py` は全 assert が通る。`build/build.sh lint book/ch06.md` は error・warning 0。`build/build.sh html`（/scratch に複製してビルド）で、ch04〜06 の未定義参照・警告は 0。

## 4. 確認できなかった事項

なし。

## 5. 編集者の判断が必要な事項・他章への波及

- ch13.md:881（文献案内）「アドラーの短い論文は…見かけの混合の議論で簡潔に述べている」は #1 と同じ誤り。EDITOR-TODO に追記した（第13章本文 l.766 の Adler の要約は正しい）。
- schrodinger1935b の venue を ch10・ch12・appC.yaml でも直した（書誌の一致のため。EDITOR-TODO に記録）。
- ch10/ch11/ch13.yaml の preskill2015、ch11.yaml の busch2007 は旧 label のまま（最終整合で。EDITOR-TODO に記録）。
- 定義・定理の文面とラベルは変えていない。追加したのは本文の一段落（#2）と一文（#1）だけである。
