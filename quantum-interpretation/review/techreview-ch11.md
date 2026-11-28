# 技術査読：第11章　測定過程の量子力学 — 測定理論とハイゼンベルク切断

## 1. 総評

物理と数学の内容は信頼できる。定理 thm:11-unitary-extension・thm:11-linearity・thm:11-cut の仮定と結論は正確で、証明は一行ずつ追って穴がなかった。ただし書き (i)(ii) と「切断を観測者の側へだけ動かせる理由」の小節は NOTATION §3.6 に合っている。実験 4 で「分かれた直後に位置を確定させると 1/2」という計算も正しい。歴史の記述（フォン・ノイマン 1932、ハイゼンベルク 1935 年の未公刊原稿、ボーア・ハイゼンベルク・フォン・ノイマンの違い）は、Schlosshauer–Camilleri 2011 の本文と SEP で確認できた。直した誤りは、MZ 干渉計の位相の規約が改稿済みの第5章と逆だったこと（結論は不変）と、検算スクリプトへの作業報告形の言及である。

## 2. 直した誤り

| 場所 | 重大度 | 誤り | 修正 | 根拠 |
|---|---|---|---|---|
| sec:11-which-path（設定・計算・量子消去。旧 l.510–551, 603–610） | 中 | 位相板を経路 B（$\ket1$ 側）に置いた旧規約のままだった。状態は $(\ket0+e^{i\varphi}\ket1)/\sqrt2$、$\rho_{01}=\tfrac12e^{-i\varphi}\braket{M_1}{M_0}$ で、「記録装置がないときの非対角成分 $\tfrac12e^{-i\varphi}$（第5章）」は、第5章の現在の値 $\tfrac12e^{i\varphi}$ と符号が食い違っていた。 | 第2・3・5章の規約（下＝経路 A＝BS1 で透過、位相板は経路 A、記録装置は経路 B、D0↔$\ket+$）を明記した。状態を $(\ket0+e^{-i\varphi}\ket1)/\sqrt2$、$\ket\Phi=(\ket0\ket{M_0}+e^{-i\varphi}\ket1\ket{M_1})/\sqrt2$ に、密度演算子の交差項・式 eq:11-rho01 を $\rho_{01}=\tfrac12e^{i\varphi}\braket{M_1}{M_0}$ に、$\Pr(\mathrm{D0})=\tfrac12[1+V\cos(\varphi+\theta_{\mathrm M})]$ に、量子消去の条件付き状態を $(\ket0\pm e^{-i\varphi}\ket1)/\sqrt2$ に直した。「位相板をどちらの経路に置くかで符号が変わるが結論に影響しない」の断りは不要になったので削った。明瞭度 $V=\abs{\braket{M_0}{M_1}}$、$\Pr(\mathrm{D0}\mid\pm)=\cos^2(\varphi/2),\sin^2(\varphi/2)$、記録装置なしで $\cos^2(\varphi/2)$ は不変。 | ch05.md の $\ket{\psi_\varphi}=(\ket0+e^{-i\varphi}\ket1)/\sqrt2$、$\rho_{01}=\tfrac12e^{i\varphi}$、eq:05-mz-prob。`checks/ch11_measurement.py` 節 5 を新規約に直し、記録装置なしで第5章と一致する検算を追加（all checks passed）。 |
| sec:11-which-path「この結果が意味すること」第二 | 低 | 第2章の新しい定義 def:02-distinguishable が参照されていなかった（EDITOR-TODO [ch02 → ch03, ch11, ch14]）。 | 規則 3' の言い直しの直後に、定義\ref{def:02-distinguishable}を量子力学の言葉で言い直したものであること、不完全な記録では部分的にだけ区別でき縞も部分的に残ることを一文で加えた。 | ch02.md:143 の定義（記録の有無、人が読むかは無関係）。 |
| 例 ex:11-chain-numeric 末尾 | 低 | 「これらの値は検算スクリプトで確かめた」（作業報告の形。手で追える計算）。 | 削除。 | REVISER-BRIEF の方針。 |

## 3. 確認した事項

- **定理 thm:11-unitary-extension**：有限次元で、グラム–シュミットの補完と $\hat U=\sum\ketbra{v_i}{u_i}$ で正しい。$\hat U\hat U^\dagger=\hat I$ も示されている。
- **定理 thm:11-linearity**：仮定（$\mathcal H_0\perp\mathcal H_1$、固有状態の出力がそれぞれの部分空間に入る、系は乱されてよい）から、線形性とノルム保存だけで $\norm{(\hat I\otimes\hat\Pi_0)\ket\Phi}^2=\abs\alpha^2$ が出る。結論は強すぎない（「0 を示す状態でも 1 を示す状態でもない」だけ）。
- **定理 thm:11-cut**：主張 1〜4 は、各段が直前の指針を読む理想的な相互作用であるという前提のもとで正しい。主張 4 が「S だけの測定」に限られ、S と装置にまたがる測定を扱わないことが明記されている。帰納法による連鎖の状態 eq:11-chain-state、確率 $\abs{c_j}^2$、条件付き状態、後段の一致（主張 3）を追った。
- **ただし書き (i)**：連鎖を延ばしても確率は出ない。正しい。
- **ただし書き (ii)**：手続き (A) で 1、(B) で 1/2。$\hat\Pi$ の測定を「$\hat U^\dagger$ の後に S を $\{\ket\pm\}$、M を $\ket{M_{\mathrm r}}$ を含む基底で読む」で実現する式 $\abs{\bra+\bra{M_{\mathrm r}}\hat U^\dagger\ket\chi}^2=\bra\chi\hat\Pi\ket\chi$ は正しい。実験 4 の対応（再合流＝$\hat U^\dagger$、最後の SG$z$＝「元の $\ket0$ か」）も正しい。NOTATION §3.6-5 の言い方（時点を言う、「デコヒーレンスの前には置けない」と書かない）に合っている。図 fig-11-recombine-cut は本文・キャプションと一致する（png を確認）。
- **「観測者の側へ」の小節**：内側を広げても、それまで正しかった予言は失われない。狭めるのは、外側に出した系を後で干渉させない場合に限られる。この議論は正しく、「巨大な系については直接確かめられていない」の限定も適切。
- **連続的な指針**：$e^{-ic\hat p/\hbar}$ による平行移動、ガウス波束の重なり $e^{-d^2/(8\sigma^2)}$（$d=2\sigma$ で 0.61、$6\sigma$ で 0.011、$10\sigma$ で $3.7\times10^{-6}$）を再計算した。
- **SG の模型**：$\hat H_{\mathrm{int}}$ の第 2 項による運動量のずれ $\kappa=\mu bt$ は、古典的な力 $F_z=\mu b$ と一致する。
- **一般の測定**：測定演算子の導出、完全性の証明（エルミート演算子の期待値の議論）、弱い測定（$P_{\mathrm c}=(1+\sin\chi)/2$、$\Pr(x=-1)=(1-\cos\chi)/2$、$\chi=0.2$ で 0.599・0.010、$\pi/6$ で 0.75・0.067）、誤りのない識別（$k_{\max}=2-\sqrt2$、成功確率 $1-1/\sqrt2\approx0.293$、一般の重なり $s$ で $1/(1+s)$ と $1-s$、射影測定では 0.25、ヘルストロム 0.854）をすべて手で再計算した。
- **歴史**：
  - フォン・ノイマン 1932 の第 VI 章（観測される系・装置・観測者の境界をどこに置いても統計が変わらない、過程 1 と過程 2）：SEP "Philosophical Issues in Quantum Theory"（Myrvold）の記述と一致。SEP によれば、フォン・ノイマンは二つの過程を物理的に別の過程とは考えておらず、どちらを適用するかは世界の分け方による。本章の「操作的な線引き」という定義と整合する。
  - ハイゼンベルクの 1935 年の未公刊原稿：Schlosshauer–Camilleri 2011（arXiv:1009.4072）の本文で確認した。「cut can be shifted arbitrarily far in the direction of the observer」「cannot be shifted arbitrarily in the direction of the atomic system」[Pauli Briefwechsel vol. II, p. 414]。ボーアとの違い（1935 年の往復書簡、1975 年の Heelan 宛書簡）も同じ論文にある。`research/B-interpretations.md` §2.3 と一致。
  - 清水 2002 の「Heisenberg cut は測定器の側へずらす分には同じ結果」：`research/D` §2.1-6 と一致。
- **コラム**：小澤 2003 の不等式、Erhart 2012・Rozema 2012、Busch–Lahti–Werner 2013、Arthurs–Kelly 1965 の主張の要約は、標準的な理解と合っている。
- **書誌**：ch11.yaml の DOI と arXiv 番号はすべて Crossref・arXiv と一致した（サブエージェントによる照合）。schlosshauer2004 の venue から「（第 76 巻は 2004 年。Crossref の発行年は 2005）」を削り、「Reviews of Modern Physics 76(4), 1267–1305」にした（同じ key の ch12, ch13, ch15, appC も同じ内容に）。

## 4. 確認できなかった事項

- フォン・ノイマンの原典（独語原本・英訳）の第 VI 章そのものは閲覧していない。内容は SEP と Schlosshauer–Camilleri 2011 で二重に確かめた。本文の記述は SEP の要約の範囲に収まっているので、そのまま残した。
- §11.1 l.453「測定理論の文献でも、この点が測定理論の到達点として整理されている\cite{schlosshauer2004}」は一般的な言い方で、反対する文献も見当たらないので残した。

## 5. 編集者の判断が必要な事項・他章への波及

- `interactive/measurement-chain.js` の文言が、改稿後の本章の用語と食い違っている。食い違いの一覧（行、現在の文言、合わせるべき文言）は EDITOR-TODO の末尾に書いた。要点は次の三つ。
  - 行題「S の直後に切断」「M の後に切断」は、静止図の「切断を X と Y の間に置く」に合わせる。
  - 凡例「量子的に記述する部分」「箱として扱う部分」は、「内側」「外側」に合わせる。
  - 注の「切断の位置によって予言が変わる（ただし書き (ii)）」は、「記録を干渉より前の時点で確定させると予言を誤る」に合わせる。
- 第5章の規約に合わせたので、第14章 ex:14-recombine などで ch11 の式 eq:11-rho01 の具体的な符号を引いている箇所があれば確認が要る（grep では、eq:11-rho01 を参照しているのは ch13 だけで、ch13 も同時に直した）。
