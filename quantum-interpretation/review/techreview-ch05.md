# 技術査読：第5章 混合状態と密度演算子

対象：`book/ch05.md`（全文を通読）、`book/refs/ch05.yaml`、`checks/ch05_density.py`、図 `fig-05-*`（4 枚）、`interactive/bloch-sphere.js`。

## 1. 総評

この章の内容は信頼できる。トレースの巡回性と基底非依存性、密度演算子の 3 性質とその逆（thm:05-converse）、純粋度の判定（thm:05-purity）、純粋度の下限 1/d、ブロッホ球との対応、HJW の分類、時間発展、選択的・非選択的測定の導出は、すべて一行ずつ追って正しい。数値（装置 (c) の固有値、弦の端点、トモグラフィーの例、明瞭度）もすべて再計算して一致した。MZ 干渉計の規約は第2・3・11・13章と一致している。C1 の記述（改稿で訂正済み）も正しい。誤りは書誌の label の食い違い（低）だけである。

## 2. 直した誤り

| # | 重大度 | 場所 | 誤り | 修正 | 根拠 |
|---|---|---|---|---|---|
| 1 | 低 | `ch05.yaml` preskill2015 の label | 「Preskill (lecture notes)」（年がない）で、appC.yaml の統一後の label と食い違い、lint が警告していた | 「Preskill 2015」 | appC.yaml と一致させ、lint の警告 0 を確認 |
| 2 | 低 | `checks/ch05_density.py` の docstring | 執筆環境の固定パス | 「実行: python3 checks/ch05_density.py」 | 指示 17 |

## 3. 確認した事項

**密度演算子（指示 7）**
- 3 性質の証明（エルミート・トレース 1・半正定値）と、逆（スペクトル分解で「確率 λ_k で $\ket{r_k}$」のアンサンブルを作る）は正しい。
- 純粋度：$\sum(\lambda_k-1/d)^2=\Tr\hat\rho^2-1/d$。$\hat\rho_{\mathrm c}$ の純粋度 7/9、固有値 $(3\pm\sqrt5)/6$、ブロッホベクトル $(2/3,0,1/3)$、$\abs{\vb r}=\sqrt5/3$、x 測定で 5/6 を確認した。
- 非一意性：$\vb n_\pm=(\pm\sqrt3/2,0,1/2)$ の平均、斜めの弦 $\tfrac23\vb n_1+\tfrac13\vb n_2=(0,0,\tfrac12)$、3 次元以上への拡張（0 でない固有値 2 つの部分に量子ビットの議論を当てはめる）は正しい。
- HJW の言明「$\sqrt{p_k}\ket{\psi_k}=\sum_lu_{kl}\sqrt{q_l}\ket{\phi_l}$（u はユニタリ、項数は 0 の重みで揃える）」は正確である。Schrödinger 1936 と Hughston–Jozsa–Wootters 1993 への帰属も標準的（Crossref で書誌を確認）。
- 時間発展：$\rho_{01}\to e^{-i\omega t}\rho_{01}$ が $(r_x,r_y)$ の z 軸まわりの反時計回りの回転にあたることを、ハイゼンベルクの式（$\dot r_x=-\omega r_y$, $\dot r_y=\omega r_x$）と突き合わせて確認した。フォン・ノイマン方程式とリウヴィル方程式（ch01 eq:01-liouville、$\partial\mu/\partial t=\{H,\mu\}$）の対応の符号も正しい。
- 選択的測定の導出（ベイズで $\Pr(a_j\mid k)$ が約分される）、非選択的測定、「結果を見た人と見ない人の予言の整合」、実験 4 の $\cos^2(\chi/2)$ と、{|±⟩} 基底での非対角成分 $\tfrac12e^{-i\chi}$ を確認した。
- C1〜C5 の記述：C1（l.841）は「どの状態にも、それを固有状態に持たない物理量がある。量子ビットでは非可換な二つの両方を確定させる状態は一つもない」で、第4章と一致する。旧 l.801 の誤った一般化は残っていない（`grep` で確認）。

**MZ 干渉計（指示 8）**：BS の透過 $1/\sqrt2$、反射 $i/\sqrt2$、下の経路（BS1 で透過）＝経路 A に位相板。基底を $\ket1$＝経路 B の $i$ 倍に取り直すと、状態は $(\ket0+e^{-i\varphi}\ket1)/\sqrt2$、$\rho_{01}=\tfrac12e^{i\varphi}$、D0 は $i\braket+\psi$、$\Pr(\mathrm{D0})=\tfrac12+\mathrm{Re}\,\rho_{01}=\cos^2(\varphi/2)$ になる。振幅を手で追って確認した（φ=0 で D0 が 100%）。第2章（fig-02-mz のキャプション「下の経路（経路 A）に位相板」）、第3章 l.28、第11章 eq:11-rho01（$\tfrac12e^{i\varphi}\braket{M_1}{M_0}$）、第13章 l.377（$\beta=e^{-i\varphi}/\sqrt2$、$\rho_{01}=\tfrac12e^{i\varphi}r(t)$）と一致する。明瞭度 $V=2\abs{\rho_{01}}$ と、図 fig-05-mz-mixed の V=1, 1/2, 0 も確認した。

**「無知による混合」（指示 9）**：§5.4「準備の経緯を知っている場合にしか正当化されない」は、第6章の真の混合／見かけの混合（「区別は密度演算子の種類ではなく経緯」）、第12章 l.263、第13章 l.398 と同じ使い方である。l.665「どれかの純粋状態にあったとは言えないことが証明できる混合状態が現れる」は、第6章 sec:06-improper の論証（全体が純粋状態のとき）で裏づけられている。

**トモグラフィーの数値**：912/497/655 回から $\vb r=(0.824,-0.006,0.310)$、$\abs{\vb r}=0.880$、純粋度 0.888。James et al. 2001（PRA 64, 052312）は Crossref で確認した。

**図とインタラクティブ図（指示 16）**：4 枚の図は本文と一致する（fig-05-bloch-ball の $\vb r=(0.45,0,0.35)$ と n の 30°、■の位置 $\vb r\cdot\vb n\approx0.53$。fig-05-simplex-vs-ball の 3 本の弦）。`interactive/bloch-sphere.js` を読んだ。第3章部は状態 n・測定方向 m、$\Pr(+1)=\cos^2(\Theta/2)=(1+\vb n\cdot\vb m)/2$。第5章部は状態 r・測定方向 n、密度行列 $\tfrac12(I+\vb r\cdot\boldsymbol\sigma)$、固有値 $(1\pm\abs{\vb r})/2$、純粋度 $(1+\abs{\vb r}^2)/2$、$\Pr(\pm1\mid\vb n)=\tfrac12(1\pm\vb r\cdot\vb n)$。プリセット (a) $(1,0,0)$、(b) 中心、(c) 長さ $\sqrt5/3$・角度 atan2(2/3,1/3)、初期値 $(0.45,0,0.35)$・30°。いずれも本文・表 tbl:05-examples と一致したので、EDITOR-TODO への追記はない。

**書誌**：Crossref で fano1957、james2001、hughston1993、schrodinger1936、peres1993、nielsen2010 を照合した。preskill2015 の URL は有効（HTTP 200）。

**検算**：`checks/ch05_density.py` は全 assert が通る。

## 4. 確認できなかった事項

なし。

## 5. 編集者の判断が必要な事項・他章への波及

なし（定義・定理の文面とラベルは変えていない）。
