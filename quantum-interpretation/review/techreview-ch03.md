# 技術査読：第3章「量子状態と測定の規則 — 量子ビット」（book/ch03.md）

## 1. 総評

第3章の形式の導入は正確で、論理も通っている。要請1〜4 の文面は第4〜6章・第11章の引用（要請2・3 の一般形への書き直し、準備 I／II、行列要素、BS の規約、$\ket{d_0}$、実験 4 の計算）と合っている。干渉計の振幅計算、BS 行列のユニタリ性、$\Pr(\mathrm{D0})=\cos^2(\varphi/2)$、ブロッホ球の対応式と直交状態が対蹠点になること、2 方向の確率 $\cos^2(\Theta/2)$ の導出、歳差運動（1 T で 28 GHz）、ノルムを保つ線形演算子がユニタリであることの証明、射影仮説の非線形性の説明は、すべて一行ずつ追って正しいことを確かめた。半角の議論は循環しておらず、仮定と結論が正しく分けられている。直したのは、半角の主張に実験の出典が無かったこと（中）と、実験 4 の難しさを位相 $\chi$ だけに帰していたこと（低）、および書誌である。

## 2. 直した誤り

| 重大度 | 場所 | 内容 | 修正 | 根拠 |
|---|---|---|---|---|
| 中 | sec:03-bloch「なぜ半角なのか」 | 「この予言はスピンや光子の偏光を使った多くの実験と合っている」に出典が無かった。 | 段落を一つ足し、半角が実験に直接現れる例として中性子のスピン回転の $4\pi$ 周期性を述べ、rauch1975・werner1975 を引いた。何が測られたかを正確に書いた：角度 $\alpha$ の歳差で成分に $e^{\mp i\alpha/2}$ が掛かり、$360^\circ$ の回転で状態ベクトルが $-1$ 倍になる。これは全体の位相なので粒子単独では見えないが、干渉計の一方の経路でだけ回転させると 2 本の経路の相対位相として現れ、出口の計数が $\alpha$ について $720^\circ$ 周期で変わる。checks/ch03_revision.py に検算（$\hat U(2\pi)=-\hat I$、強度の $4\pi$ 周期性）を追加。 | Crossref：Rauch et al., Phys. Lett. A 54(6), 425–427 (1975)「Verification of coherent spinor rotation of fermions」、Werner et al., PRL 35(16), 1053–1055 (1975)。Werner et al. の本文冒頭「We have directly observed the sign reversal of the wave function of a fermion produced by its precession of 2π radians in a magnetic field using a neutron interferometer」と強度の式 $n[1+\cos\delta\cos(\beta)]$ を確認。 |
| 低 | sec:03-summary「実験 4 の説明」 | 実験 4 の難しさ（Englert–Schwinger–Scully）を「この $\chi$ を揃える難しさにほかならない」としていたが、同論文の要点は、2 本のビームを位置・運動量まで完全に重ねないとスピンのコヒーレンスが失われること（いわゆるハンプティ・ダンプティ効果）である。 | 「$\chi$ を揃えることと、2 本のビームを位置も運動量も完全に重ねて (2) の行き先を本当に同じ $\ket{b_0}$ にすることの難しさ」に直し、重なりが不完全だと原子の位置・運動量に経路の違いが残り（定義 def:02-distinguishable の意味で区別できる状況になり）、確率が 1/2 の側へずれることを一文で添えた。 | englert1988 の要旨と、arXiv:1902.07759 の解説（「the contrast is limited by the precision of the spatial recombination」）。 |
| 低 | `book/refs/ch03.yaml` sakurai2020 | url が openlibrary の検索 URL、ISBN が印刷版と食い違い。 | ch02.yaml・appC.yaml と同じ内容に（ISBN 978-1-108-47322-4、DOI 10.1017/9781108587280）。 | Crossref。 |
| 低 | checks/ch03_*.py の docstring | 執筆環境の PYTHONPATH。 | 「実行: python3 checks/…」に。 | — |

## 3. 確認した事項

- 半角の論理（依頼 11(a)）：仮定は (i) 各方向 $\vb n$ に「その方向の SG で確実に $+1$」の状態があり、それが $\ket{\uparrow_{\vb n}}$ である、(ii) 測定値の平均が $\vb n\cdot\vb m=\cos\Theta$。(ii) から $2\Pr(+1)-1=\cos\Theta$ で $\Pr(+1)=\cos^2(\Theta/2)$、$\vb m=\vb z$ で $\abs\alpha=\cos(\theta/2)$。表し方として書いた $\abs\alpha=\cos(\theta/2)$ の $\theta$ が空間の極角であることを導いており、循環していない。3 点（0°, 90°, 180°）だけでは関数形が決まらないという反例 $1-\Theta/\pi$ も正しい（第8章 l.439 の一様分布の模型と同じ直線）。導かれるのは $\abs\alpha$ の半角で、方位角 $\varphi$ の対応は第4章（$\hat{\vb\sigma}\cdot\vb n$ の固有ベクトル）で確かめる、という分担も ch04.md l.401・427 と一致。地位を (c) とした点はそのままにした。
- 振幅の規則：$tr+rt=i$、$tt+rr=0$、片方を塞ぐと 1/4 ずつ、位相板で $\cos^2(\varphi/2)$、実数の割り当て $1/\sqrt2$ では確率の和が 2、$\abs{t}^2=\abs{r}^2=1/2$ と和 1 から $r=\pm i/\sqrt2$。
- BS の規約（依頼 12）：$\hat B=\tfrac1{\sqrt2}\begin{pmatrix}1&i\\i&1\end{pmatrix}$ のユニタリ性、$\hat U=\hat B\hat X\hat\Phi(\varphi)\hat B$ の各段（手計算で確認）、$\ket{f_0}=(\hat B\hat X)^\dagger\ket0=\tfrac1{\sqrt2}(-i,1)$ が $\ket{d_0}$ に一致。BS1 の直後の基底では D0 が $\tfrac1{\sqrt2}(\ket0+i\ket1)$ に対応し、第5章はこの注を引用したうえで経路 B の基底ベクトルに $i$ を掛けて D0↔$\ket+$ としている（ch05.md l.364–381）。位相板は経路 A（下）で第2章・図と一致。
- ブロッホ球：式 eq:03-bloch-state と eq:03-n、6 方向の対応、$\ket{\downarrow_{\vb n}}$ が $\ket{\uparrow_{-\vb n}}$ と位相を除いて一致（対蹠点）。2 方向の確率の展開は一行ずつ追った。$\Theta=45^\circ$ で 0.854、60° で 3/4。図 fig-03-bloch・cos2・precession（$\theta=60^\circ$ で最大 0.933）・superposition・amplitudes を目視で確認。
- 例 3.x の数値：$\tfrac15(3,4i)$ で SG$z$ 0.36/0.64、SG$x$ 0.5/0.5、SG$y$ 0.98/0.02。
- 実験 4 の計算：(1)(2) がユニタリでありうること（直交する状態を直交する状態へ）、$\Pr(+1)=\cos^2(\chi/2)$、記録したときの 1/2。
- 歳差運動：$\hat U(t)$、方位角が $\varphi+\omega t$ に、$x$ 方向の確率 $\tfrac12(1+\sin\theta\cos(\varphi+\omega t))$、$2\mu_{\mathrm B}B/h\approx28$ GHz（検算あり）。
- 定理 thm:03-norm-unitary の証明（(2)(3) で $M_{jk}=0$）。射影仮説の非線形性の説明（規格化の分母が入力に依存）。
- Weinberg 1989・Bollinger et al. 1989（依頼 13）：Crossref で書誌一致（Ann. Phys. 194, 336–386；PRL 63, 1031–1034「Test of the linearity of quantum mechanics by rf spectroscopy of the 9Be+ ground state」）。本文は上限の数値を書かず「非線形性に強い上限を与えた」とだけ述べており、論文の題・内容と合う。Gisin 1990・Polchinski 1991 の「非線形性と信号」には触れていない（触れる必要もない）。
- グリーソンの定理（3 次元以上、文脈によらない確率の仮定）、born1926（Z. Phys. 37, 863）、schrodinger1926（Ann. Phys. 384, 361）、gleason1957（J. Math. Mech. 6, 885）、vonneumann1932、nielsen2010 の書誌。
- 先取りの記述（依頼 14）：4 章の中に「非可換なら両方の値が確定した状態はない」型の一般化は無い（grep で「非可換」「同時に確定」「両方の値」を確認）。第3章 summary の「一つの状態ベクトルで、すべての測定の結果が確定する状態は存在しない」は量子ビットの $\ket{\uparrow_{\vb n}}$ についての主張で、理由（$\vb m\ne\pm\vb n$ では確率 1 にならない）が添えてあり正しい。複製不可能定理・不確定性関係は第3章では先取りしていない。
- 他章の引用（依頼 10）：ch04（l.66, 77, 125, 347, 401, 427, 591, 906, 1227）、ch05、ch06、ch07（l.658 の 0.854）、ch08、ch09、ch10、ch11（l.4, 67, 219, 311, 506, 595）、ch12、ch13 の第3章への参照を開いて、参照先の現在の内容と合うことを確認した。
- interactive/bloch-sphere.js：状態 $(\theta,\varphi)$・測定方向 $\vb m$・$\Theta$ の表示、白丸＝裏側の点は静止図と一致（球の内部の表示は第5章の担当）。

## 4. 確認できなかった事項

- 「中間の角度での $\cos^2(\Theta/2)$ がスピンや光子の偏光の多くの実験と合う」の一般的な記述そのものに対応する単一の実験論文は挙げていない（光子の偏光ではマリュスの法則、スピンでは中性子の 4π 実験を代表例として示した形）。地位 (c) の表示はそのままにした。

## 5. 編集者の判断が必要な事項・他章への波及

- 新キー `rauch1975`・`werner1975` を appC.yaml に写すかどうか（EDITOR-TODO）。
- 要請1〜4・準備 I／II・C1〜C3 の現状の文面は変更していない。ラベルの追加・変更も無い（`eq:03-H-spin` の大文字は他章参照があるので変えていない）。
