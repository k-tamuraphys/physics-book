var __qi_module = (() => {
  var __defProp = Object.defineProperty;
  var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
  var __getOwnPropNames = Object.getOwnPropertyNames;
  var __hasOwnProp = Object.prototype.hasOwnProperty;
  var __export = (target, all) => {
    for (var name in all)
      __defProp(target, name, { get: all[name], enumerable: true });
  };
  var __copyProps = (to, from, except, desc) => {
    if (from && typeof from === "object" || typeof from === "function") {
      for (let key of __getOwnPropNames(from))
        if (!__hasOwnProp.call(to, key) && key !== except)
          __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
    }
    return to;
  };
  var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

  // interactive/interpretation-table.js
  var interpretation_table_exports = {};
  __export(interpretation_table_exports, {
    mount: () => mount
  });

  // figures/src/fig_17_table_data.json
  var fig_17_table_data_default = {
    title: "解釈の比較表（第17章）",
    notes: [
      "各セルの short は静止図と表に使う短い表示、detail は 1〜2 文の説明、refs は根拠の節・表のラベル。",
      "「—」は本書で扱っていない項目。",
      "客観的収縮理論は解釈ではなく、予言の異なる別の理論である。",
      "T3 の Π̂ は第12章の例（系が |+⟩ のとき）。標準的な量子力学の予言は「はい」が確率 1。"
    ],
    columns: [
      {
        id: "state",
        name: "状態ベクトルの地位",
        short: "状態ベクトル"
      },
      {
        id: "trilemma",
        name: "三つ組で捨てるもの",
        short: "三つ組"
      },
      {
        id: "probability",
        name: "確率の意味",
        short: "確率"
      },
      {
        id: "prediction",
        name: "標準的な量子力学と予言が異なるか",
        short: "予言の違い"
      },
      {
        id: "bell",
        name: "ベルの定理への応答",
        short: "ベル"
      },
      {
        id: "contextuality",
        name: "文脈依存性の扱い",
        short: "文脈依存性"
      },
      {
        id: "lf",
        name: "局所的友好性で捨てる仮定",
        short: "局所的友好性"
      },
      {
        id: "t3",
        name: "T3 ウィグナーの友人への答え",
        short: "T3"
      },
      {
        id: "cut",
        name: "ハイゼンベルク切断の扱い",
        short: "切断"
      },
      {
        id: "decoherence",
        name: "デコヒーレンスの役割",
        short: "デコヒーレンス"
      },
      {
        id: "problems",
        name: "主な課題",
        short: "主な課題"
      }
    ],
    rows: [
      {
        id: "k3",
        name: "教科書的な定式化（K3）",
        short: "教科書的（K3）",
        chapter: "ch:14"
      },
      {
        id: "k1",
        name: "ボーアの立場（K1）",
        short: "ボーア（K1）",
        chapter: "ch:14"
      },
      {
        id: "everett",
        name: "多世界解釈",
        short: "多世界",
        chapter: "ch:15"
      },
      {
        id: "bohm",
        name: "ボーム力学",
        short: "ボーム力学",
        chapter: "ch:15"
      },
      {
        id: "collapse",
        name: "客観的収縮理論（別の理論）",
        short: "客観的収縮†",
        chapter: "ch:15"
      },
      {
        id: "qbism",
        name: "QBism",
        short: "QBism",
        chapter: "ch:16"
      },
      {
        id: "rqm",
        name: "関係的量子力学",
        short: "関係的",
        chapter: "ch:16"
      },
      {
        id: "healey",
        name: "ヒーリーのプラグマティズム",
        short: "ヒーリー",
        chapter: "ch:16"
      },
      {
        id: "histories",
        name: "無矛盾歴史",
        short: "無矛盾歴史",
        chapter: "ch:16"
      },
      {
        id: "superdet",
        name: "測定の独立性を捨てる立場（超決定論・逆向きの因果）",
        short: "(I) を捨てる立場",
        chapter: "ch:16"
      }
    ],
    cells: {
      k3: {
        state: {
          short: "完全な記述",
          detail: "状態ベクトルを系の完全な記述とみなす（ψ存在的・ψ完全）。",
          refs: [
            "tbl:14-three-meanings",
            "tbl:09-interpretations"
          ]
        },
        trilemma: {
          short: "測定時に M2 停止",
          detail: "M1 を認め、測定のときに限って M2 を停止して要請3 で状態を置き換える。停止する時点（切断の位置）は理論が定めない。要請3 を記述の更新と読めば、M1 の前提を問い直す側に移る。",
          refs: [
            "sec:14-responses",
            "tbl:12-exits"
          ]
        },
        probability: {
          short: "要請2 として置く",
          detail: "確率はボルンの規則（要請2）として公理に置く。",
          refs: [
            "tbl:06-postulates",
            "tbl:14-three-meanings"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "標準的な量子力学そのもの。ただし友人のところで物理的に収縮すると定めれば、予言の異なる別の理論になる。",
          refs: [
            "sec:14-responses"
          ]
        },
        bell: {
          short: "物理的収縮なら (L)",
          detail: "状態ベクトルそのものが λ の役割を果たし、アリスの測定がボブの粒子の状態を変える（出口 (i)）。",
          refs: [
            "sec:14-responses",
            "tbl:07-exits"
          ]
        },
        contextuality: {
          short: "固有状態のときだけ値",
          detail: "固有値・固有状態リンク：固有状態のときに限り値を持つとし、非文脈的な値を割り当てないので定理と衝突しない。",
          refs: [
            "sec:04-values",
            "tbl:08-theorem"
          ]
        },
        lf: {
          short: "定まらない",
          detail: "核と同じく一つには定まらない。友人のところで物理的に収縮すると読めば、量子力学の普遍的な適用を捨てる。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "要請1〜5 なら 1",
          detail: "要請1〜5 で計算すれば、実験室全体を内側に入れて Π̂ の「はい」は確率 1。収縮が友人のところで物理的に起きると読めば 1/2。",
          refs: [
            "tbl:14-tests",
            "sec:14-responses"
          ]
        },
        cut: {
          short: "置くが位置は指定しない",
          detail: "どこかに置くが、理論は位置を指定しない（移しても統計は不変）。",
          refs: [
            "tbl:14-three-meanings",
            "thm:11-cut"
          ]
        },
        decoherence: {
          short: "切断の実用的な目安",
          detail: "収縮は別の要請として残る。デコヒーレンスを起こした記録はその後の時点で確定扱いしてよい、という目安を与える。",
          refs: [
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "「測定」が未定義",
          detail: "いつ、どこで収縮が起きるのか。基本法則に未定義の「測定」が現れる（移ろう境界）。収縮を物理過程とみれば遠方の瞬間的な変化。",
          refs: [
            "sec:14-collapse",
            "sec:14-criticism"
          ]
        }
      },
      k1: {
        state: {
          short: "予言の記号的道具",
          detail: "予言のための記号的な道具であり、実在の描写ではない。λ を立てない（意味 2）。",
          refs: [
            "tbl:14-three-meanings",
            "tbl:09-interpretations"
          ]
        },
        trilemma: {
          short: "M1 の前提を受け入れない",
          detail: "状態ベクトルは観測者から独立した物理的状況の記述ではないとするので、M1 の前提が成り立たない（第12章の表では「M1 の前提を問い直す」出口）。",
          refs: [
            "tbl:12-exits",
            "sec:14-responses",
            "tbl:16-part5"
          ]
        },
        probability: {
          short: "装置の記録の確率",
          detail: "量子力学は、古典的に記述される装置の記録がどの確率で得られるかを与える（共通の核 (i)(ii)）。",
          refs: [
            "def:14-copenhagen"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "要請1〜5 の予言の規則をそのまま使う。",
          refs: [
            "sec:14-responses"
          ]
        },
        bell: {
          short: "λ を立てない",
          detail: "ベルの定理の出発点（λ による記述）を採らない。立場 1 からは逃げ道にならない、相関の説明がない、と批判される。",
          refs: [
            "sec:14-responses",
            "sec:07-implications"
          ]
        },
        contextuality: {
          short: "結果は実験配置と不可分",
          detail: "測定結果は実験配置の全体と切り離して語れない、という主張と整合する（定理の予見ではない）。",
          refs: [
            "sec:14-responses"
          ]
        },
        lf: {
          short: "定まらない",
          detail: "共通の核と同じく、本書の整理では一つに定まらない。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "記録を読むだけなら同じ",
          detail: "友人の記録を読むだけの測定なら二つの記述は同じ予言。実験室全体を干渉させる測定では W の記述（確率 1）を使う。二人の記述の突き合わせ方は答えない。",
          refs: [
            "tbl:14-tests",
            "sec:14-criticism"
          ]
        },
        cut: {
          short: "実験配置で定まる",
          detail: "何を装置として使うかで定まる記述上の区別。装置は古典的な概念で記述する。",
          refs: [
            "tbl:14-three-cuts"
          ]
        },
        decoherence: {
          short: "評価が分かれる",
          detail: "古典的な記述の範囲に物理的な裏付けを与えるとする見方と、ボーアの主張とは別の問題だとする見方がある。",
          refs: [
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "古典的記述の根拠",
          detail: "古典的な概念が必要な理由。外部に装置を持たない系（宇宙全体）への適用。説明を放棄しているという批判。",
          refs: [
            "sec:14-criticism",
            "sec:14-bohr"
          ]
        }
      },
      everett: {
        state: {
          short: "実在（完全）",
          detail: "宇宙全体の状態ベクトルが実在のすべて（ψ存在的・ψ完全）。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        trilemma: {
          short: "M3",
          detail: "全体の記述としての M3 を捨てる。各分岐の観測者の経験としては一つの結果が保たれる。",
          refs: [
            "sec:15-everett",
            "tbl:15-comparison"
          ]
        },
        probability: {
          short: "導出は未決着",
          detail: "確率を基本法則に置かない。決定理論、自己位置の不確かさ、エンバリアンスによる導出の試みがあるが未決着。",
          refs: [
            "sec:15-everett-probability",
            "tbl:15-comparison"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "予言が曖昧でない範囲で標準的な量子力学と同じ。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        bell: {
          short: "単一の結果を捨てる",
          detail: "各試行に一つの結果の組が対応するという前提を捨てる。局所的だと主張されるが論争中。",
          refs: [
            "tbl:15-comparison",
            "sec:15-everett"
          ]
        },
        contextuality: {
          short: "値を割り当てない",
          detail: "あらかじめ値を割り当てないので、定理と衝突しない。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        lf: {
          short: "(A)",
          detail: "友人の結果は各分岐に相対的に存在し、全員に共通の一つの値はない。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "1",
          detail: "W の記述が実験室全体の正しい記述、F の記述は F の記憶に相対的に正しい。Π̂ の「はい」は確率 1。測定の後に F の記録は残らない。",
          refs: [
            "tbl:15-tests-everett"
          ]
        },
        cut: {
          short: "基本法則にない",
          detail: "観測者が自分の分岐に注目する場所として現れる。",
          refs: [
            "tbl:15-comparison",
            "sec:15-everett"
          ]
        },
        decoherence: {
          short: "不可欠",
          detail: "分岐（世界）と指針基底を定め、分岐の間の干渉を見えなくする。",
          refs: [
            "tbl:15-comparison",
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "確率の意味",
          detail: "確率の意味とボルンの規則、「世界」の定義、存在論的な負担。",
          refs: [
            "tbl:15-comparison"
          ]
        }
      },
      bohm: {
        state: {
          short: "実在＋粒子の位置",
          detail: "波動関数と粒子の実際の位置（ψ存在的・ψ補完）。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        trilemma: {
          short: "M1",
          detail: "結果を決めるのは波動関数に含まれない粒子の位置。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        probability: {
          short: "初期位置への無知",
          detail: "量子平衡仮説（初期位置が |ψ|² に従う）と同変性から、確率は初期位置についての無知になる。",
          refs: [
            "tbl:15-comparison",
            "thm:15-equivariance"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "量子平衡のもとで標準的な量子力学と同じ。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        bell: {
          short: "(L) を捨てる",
          detail: "パラメータ独立性を破る。基本法則に特別な同時刻の面が要る。量子平衡のもとでは信号は送れない。",
          refs: [
            "tbl:15-comparison",
            "tbl:07-exits"
          ]
        },
        contextuality: {
          short: "装置の配置に依存。3 次元以上は文脈依存",
          detail: "位置以外の測定結果は装置の配置全体に依存して決まる（2 次元でも）。3 次元以上ではコッヘン–シュペッカーの意味でも文脈依存的。二つは区別する。",
          refs: [
            "tbl:15-comparison",
            "sec:08-meaning"
          ]
        },
        lf: {
          short: "(L)",
          detail: "結果は粒子の位置で一つに定まり (A) を保つ。代わりに遠方の設定が手元の粒子の運動に影響する。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "1",
          detail: "友人は確定した結果を見ているが、全体の波動関数も正しい。Π̂ の「はい」は確率 1。空の波が再び影響し、友人の記録は残らない。",
          refs: [
            "tbl:15-tests-bohm"
          ]
        },
        cut: {
          short: "基本法則にない",
          detail: "指針の実際の位置が結果を決める。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        decoherence: {
          short: "空の波を無害にする",
          detail: "粒子の入っていない波束が以後の運動に影響しないこと（実効的な収縮）を保証する。",
          refs: [
            "tbl:15-comparison",
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "相対論との整合",
          detail: "相対論・場の量子論との整合、配位空間の波動関数の地位、空の波、量子平衡の正当化。",
          refs: [
            "tbl:15-comparison"
          ]
        }
      },
      collapse: {
        state: {
          short: "実在（完全）",
          detail: "状態ベクトルが実在のすべて（ψ存在的・ψ完全）。3 次元空間の実在として閃光か質量密度を考える。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        trilemma: {
          short: "M2",
          detail: "シュレーディンガー方程式に確率的な自発的局在化を加える。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        probability: {
          short: "法則に書き込む",
          detail: "基本法則に確率的な過程を書き込み、その確率をボルンの規則の形に選ぶ。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        prediction: {
          short: "異なる（別の理論）",
          detail: "大きな物体の干渉の消失、自発的な加熱・放射を予言する。解釈ではなく予言の異なる別の理論。",
          refs: [
            "tbl:15-comparison",
            "sec:15-collapse-tests"
          ]
        },
        bell: {
          short: "非局所的（結果独立性）",
          detail: "収縮が瞬時に遠方の状態を変える。信号は送れない。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        contextuality: {
          short: "値を割り当てない",
          detail: "あらかじめ値を割り当てないので、定理と衝突しない。",
          refs: [
            "tbl:15-comparison"
          ]
        },
        lf: {
          short: "普遍的適用を捨てる",
          detail: "(A)(L)(I) のどれも捨てない。友人ほどの系は自発的に収縮し、友人の測定は元に戻せないので、友人が十分大きければ不等式は破れない。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "1/2（巨視的な友人）",
          detail: "友人の実験室は速やかに一方に収縮する。系が |+⟩ なら Π̂ の「はい」は 1/2、一般には |α|⁴+|β|⁴。友人が光子 1 個なら 1。",
          refs: [
            "tbl:15-tests-collapse"
          ]
        },
        cut: {
          short: "自然定数に置換",
          detail: "切断は自然法則の二つの定数で決まる物理過程に置き換わる。",
          refs: [
            "tbl:15-comparison",
            "sec:15-collapse"
          ]
        },
        decoherence: {
          short: "取り除くべき背景",
          detail: "収縮とは別の効果。検証実験では抑えなければならない競合する効果。",
          refs: [
            "tbl:15-comparison",
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "尾の問題・実験的制約",
          detail: "尾の問題、相対論的な定式化、存在論の選択、パラメータの恣意性、エネルギーの非保存。実験による制約の強まり。",
          refs: [
            "tbl:15-comparison"
          ]
        }
      },
      qbism: {
        state: {
          short: "行為者の信念",
          detail: "量子状態は行為者の信念。λ を立てない（広い意味で ψ認識的と呼ばれることがあるが、狭い意味の ψ認識的なモデルではない）。",
          refs: [
            "tbl:16-part5",
            "sec:09-implications"
          ]
        },
        trilemma: {
          short: "M1 の前提を受け入れない",
          detail: "状態は系の性質の一覧ではない。M2 は信念の更新として、M3 は各行為者の経験として認める。",
          refs: [
            "sec:16-qbism"
          ]
        },
        probability: {
          short: "主観的確率",
          detail: "確率は行為者の信念の度合い。ボルンの規則は信念の間の整合性の規範。",
          refs: [
            "sec:16-qbism",
            "def:16-subjective"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "量子力学の予言の規則をそのまま使う。",
          refs: [
            "sec:16-qbism"
          ]
        },
        bell: {
          short: "λ なし・局所的と主張",
          detail: "立場 2 を徹底し、量子力学は局所的だと論じる。相関の説明を放棄している、行き過ぎだという批判がある。",
          refs: [
            "sec:16-qbism",
            "sec:07-implications"
          ]
        },
        contextuality: {
          short: "値を割り当てない",
          detail: "測定結果は行為者の行為の帰結としてその時に生じる。",
          refs: [
            "sec:16-qbism"
          ]
        },
        lf: {
          short: "(A)",
          detail: "友人の結果は友人の経験であり、アリスにとっての事実ではない。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "W は 1／F は予言しない",
          detail: "W は Π̂ の「はい」を確率 1 と予言する。F が自分を含む系に状態を割り当てて 1/2 を出すことは認められない。",
          refs: [
            "tbl:16-tests-qbism"
          ]
        },
        cut: {
          short: "行為者ごとに置く",
          detail: "行為者と、その行為者が状態を割り当てる対象との間に、行為者ごとに置く。",
          refs: [
            "sec:16-qbism"
          ]
        },
        decoherence: {
          short: "結果の説明には不要",
          detail: "各行為者の結果はもともと一つ。連鎖のデコヒーレンスの計算は信念の整合性の条件（反省原理）と読む。",
          refs: [
            "sec:16-qbism",
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "独我論の疑い・説明力",
          detail: "独我論ではないか、説明を与えないのではないか、行為者とは何か、客観性。",
          refs: [
            "sec:16-qbism"
          ]
        }
      },
      rqm: {
        state: {
          short: "系の間の情報の帳簿",
          detail: "ある系が別の系について持つ情報の帳簿。λ を立てない。",
          refs: [
            "tbl:16-part5",
            "sec:16-rqm"
          ]
        },
        trilemma: {
          short: "M1 の前提を受け入れない",
          detail: "M2 は外から見た記述として、M3 は相手の系に相対化した形で認める。",
          refs: [
            "sec:16-rqm"
          ]
        },
        probability: {
          short: "相互作用で生じる値の確率",
          detail: "状態は、ある系が別の系と今後相互作用したときに、その系に対して生じる値の確率を計算する道具。確率の数値はボルンの規則による。",
          refs: [
            "sec:16-rqm"
          ]
        },
        prediction: {
          short: "同じ（異論あり）",
          detail: "予言の規則をそのまま使う。ただし、主張が量子力学と両立しないという批判が正しければ、解釈ではありえない。",
          refs: [
            "sec:16-rqm"
          ]
        },
        bell: {
          short: "λ なし・局所的と主張",
          detail: "相関は記録が相互作用で突き合わされたときに事実になると論じる。視点間のリンクを加えた版は、提唱者自身が非局所的と認める。",
          refs: [
            "sec:16-rqm"
          ]
        },
        contextuality: {
          short: "値は相互作用で生じる",
          detail: "測定の前にすべての物理量が値を持つとは考えない。",
          refs: [
            "sec:16-rqm"
          ]
        },
        lf: {
          short: "(A)（強い読みで (L)）",
          detail: "友人の結果は友人に対して定まり、アリスに対しては定まらない。視点間のリンクの強い読みでは (A) を保ち (L) を捨てる。",
          refs: [
            "tbl:16-which-assumption",
            "sec:16-rqm"
          ]
        },
        t3: {
          short: "W は 1／F は版による",
          detail: "W に対しては Π̂ の「はい」は確率 1。F 自身の予言は版で分かれ、視点間のリンクを加えた版では W と同じ 1。",
          refs: [
            "tbl:16-tests-rqm"
          ]
        },
        cut: {
          short: "相互作用する対ごと",
          detail: "切断は一つではなく、相互作用する系の対ごとに境界がある。",
          refs: [
            "sec:16-rqm"
          ]
        },
        decoherence: {
          short: "事実を安定にする",
          detail: "値が生じるためには不要。ある系に対する値を、多くの系に共有される安定な事実にする。",
          refs: [
            "sec:16-rqm",
            "tbl:13-interpretations"
          ]
        },
        problems: {
          short: "観測者間の整合",
          detail: "異なる観測者の事実の整合（視点間のリンクは修正か放棄か）、ピーナールの定理、どの物理量が値をとるか。",
          refs: [
            "sec:16-rqm"
          ]
        }
      },
      healey: {
        state: {
          short: "客観的な助言",
          detail: "行為者に、通常の物理的主張にどれだけ信頼を置くべきかを助言するもの。客観的だが、行為者の物理的な状況に相対的。",
          refs: [
            "tbl:16-part5",
            "sec:16-others"
          ]
        },
        trilemma: {
          short: "M1 の前提を受け入れない",
          detail: "状態は物理的実在を表象しない。",
          refs: [
            "tbl:16-part5"
          ]
        },
        probability: {
          short: "信頼の度合いの助言",
          detail: "ボルンの規則は、通常の物理的主張への信頼の度合いについての客観的な助言を与える。",
          refs: [
            "sec:16-others"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "量子力学の予言をそのまま再現する。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        bell: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        contextuality: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        lf: {
          short: "(A)",
          detail: "測定結果は、それを評価する物理的な文脈に相対的な事実である。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "結果は絶対的でない",
          detail: "拡張されたウィグナーの友人の状況では結果は絶対的でないと認める。予言は量子力学どおり。",
          refs: [
            "sec:16-others"
          ]
        },
        cut: {
          short: "デコヒーレンスが適用条件",
          detail: "ボルンの規則をいつ適用してよいかをデコヒーレンスが定める。",
          refs: [
            "sec:16-others"
          ]
        },
        decoherence: {
          short: "ボルンの規則の適用条件",
          detail: "ボルンの規則を適用してよい場面を定める。",
          refs: [
            "sec:16-others"
          ]
        },
        problems: {
          short: "説明力",
          detail: "状態の割り当てを支える物理的な根拠を伏せており、説明の出発点になれないという批判。",
          refs: [
            "sec:16-others"
          ]
        }
      },
      histories: {
        state: {
          short: "歴史の確率の道具",
          detail: "歴史の確率を計算するための道具（前確率）。系の性質の一覧ではない。",
          refs: [
            "tbl:16-part5",
            "sec:16-others"
          ]
        },
        trilemma: {
          short: "M1 の前提を受け入れない",
          detail: "測定を特別扱いせず、装置も観測者も同じ形式で扱う。",
          refs: [
            "tbl:16-part5"
          ]
        },
        probability: {
          short: "無矛盾な族の中で",
          detail: "整合条件を満たす族の中でだけ、歴史に通常の確率を与える。",
          refs: [
            "sec:16-others"
          ]
        },
        prediction: {
          short: "同じ",
          detail: "測定を行った場合の歴史の確率は、要請2・3 を続けて使った確率と同じ式になる。",
          refs: [
            "sec:16-others"
          ]
        },
        bell: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        contextuality: {
          short: "異なる族を混ぜない",
          detail: "単一枠組みの規則：異なる無矛盾な族の結論を一つの推論の中で混ぜない。",
          refs: [
            "sec:16-others"
          ]
        },
        lf: {
          short: "族の選び方による",
          detail: "どの仮定が拒まれるかは、どの族を選び、それが整合条件を満たすかの計算による。表の一行には収まらない。",
          refs: [
            "sec:16-lf",
            "tbl:16-part5"
          ]
        },
        t3: {
          short: "視点を混ぜない",
          detail: "友人の結果と W の結果は異なる族に属し、一つの推論に混ぜない（フラウヒガー–レナーの (C) を拒む）。",
          refs: [
            "sec:16-fr"
          ]
        },
        cut: {
          short: "不要",
          detail: "測定装置も観測者も同じ形式で扱うので切断は不要。",
          refs: [
            "sec:16-others"
          ]
        },
        decoherence: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        problems: {
          short: "族の選択",
          detail: "整合条件を満たす族は無数にあり、なぜ私たちの経験が準古典的な族に対応するのかを形式は説明しない。",
          refs: [
            "sec:16-others"
          ]
        }
      },
      superdet: {
        state: {
          short: "理論による",
          detail: "具体的な理論による。",
          refs: [
            "tbl:16-part5"
          ]
        },
        trilemma: {
          short: "理論による",
          detail: "具体的な理論による。",
          refs: [
            "tbl:16-part5"
          ]
        },
        probability: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        prediction: {
          short: "理論による",
          detail: "量子力学の予言を再現するように作られているかぎり、ベル実験と局所的友好性の実験でも同じ予言を与える（第16章）。どこまで再現するかは具体的な理論による。",
          refs: [
            "tbl:16-which-assumption",
            "sec:16-lf"
          ]
        },
        bell: {
          short: "(I) を捨てる",
          detail: "設定の選択と λ が、共通の過去の原因（超決定論）や未来からの影響（逆向きの因果）で相関している。",
          refs: [
            "tbl:07-exits",
            "sec:16-others"
          ]
        },
        contextuality: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        lf: {
          short: "(I)",
          detail: "設定の選択と、それ以前の友人の結果が相関している。",
          refs: [
            "tbl:16-which-assumption"
          ]
        },
        t3: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        cut: {
          short: "理論による",
          detail: "具体的な理論による。",
          refs: []
        },
        decoherence: {
          short: "—",
          detail: "本書では扱っていない。",
          refs: []
        },
        problems: {
          short: "微調整・統計的独立性",
          detail: "相関を合わせるのに極端な調整が要る。無作為に選んだ設定から結論を引き出す実験科学の方法を掘り崩す。",
          refs: [
            "tbl:07-exits",
            "sec:16-others"
          ]
        }
      }
    }
  };

  // interactive/interpretation-table.js
  var P = "qi-interpretation-table-";
  var serial = 0;
  var GROUPS = [
    { name: "基本の立場", from: 0, to: 4 },
    { name: "不可能性定理と友人との関係", from: 4, to: 8 },
    { name: "測定の扱いと課題", from: 8, to: 11 }
  ];
  var FILTERS = [
    {
      column: "trilemma",
      options: [
        { key: "M1", label: "M1", test: /M1/, unless: /前提/, desc: "M1：状態ベクトルによる記述は完全である。" },
        { key: "M2", label: "M2", test: /M2/, unless: /前提/, desc: "M2：状態ベクトルは常に要請4（線形なユニタリ発展）に従う。" },
        { key: "M3", label: "M3", test: /M3/, unless: /前提/, desc: "M3：測定は、ただ一つの確定した結果をもたらす。" },
        {
          key: "premise",
          label: "三つ組の前提を受け入れない",
          test: /前提/,
          desc: "三つ組の前提：状態ベクトルは、観測者から独立した物理的状況の記述である。"
        }
      ]
    },
    {
      column: "lf",
      options: [
        { key: "A", label: "(A)", test: /[(（]A[)）]/, desc: "(A)：観測された事象の絶対性。" },
        { key: "L", label: "(L)", test: /[(（]L[)）]/, desc: "(L)：局所性。" },
        { key: "I", label: "(I)", test: /[(（]I[)）]/, desc: "(I)：測定の独立性。" },
        {
          key: "universal",
          label: "量子力学の普遍的な適用",
          test: /普遍的/,
          desc: "量子力学の普遍的な適用：友人ほどの大きさの系にも量子力学が成り立つ。"
        }
      ]
    }
  ];
  var OTHER = { key: "other", label: "その他", desc: "その他：上の選択肢のどれにも分類できない語句の立場。" };
  var EMPHASIS = [
    { column: "prediction", test: /^異なる/, tone: "orange", toneName: "橙", label: "標準的な量子力学と予言が異なる立場" },
    { column: "lf", test: /^[(（]A[)）]/, tone: "blue", toneName: "青", label: "局所的友好性の定理で (A) を捨てる立場" }
  ];
  var EMPTY = /^[—–―-]$/;
  var NOTE_HIDDEN = /\b(short|detail|refs)\b/;
  var DAGGER = "†";
  var KIND_NAMES = {
    ch: "章",
    sec: "節",
    eq: "式",
    fig: "図",
    tbl: "表",
    def: "定義",
    post: "要請",
    thm: "定理",
    ex: "例"
  };
  var NARROW_PX = 540;
  var WIDE_PX = 1e3;
  function H(tag, cls, parent, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls.split(" ").map((c) => P + c).join(" ");
    if (text != null) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function button(cls, parent, text) {
    const b = H("button", cls, parent, text);
    b.type = "button";
    return b;
  }
  var str = (v) => typeof v === "string" ? v : v == null ? "" : String(v);
  var norm = (s) => str(s).replace(/\s+/g, " ").trim();
  var show = (s) => str(s).replace(/\|([^|<>\s]{1,4})>/g, "|$1⟩");
  var isEmpty = (s) => !s || EMPTY.test(s);
  function entries(list) {
    const out = [];
    const seen = /* @__PURE__ */ new Set();
    (Array.isArray(list) ? list : []).forEach((x) => {
      if (!x || typeof x !== "object" || x.id == null) return;
      const id = str(x.id);
      if (seen.has(id)) return;
      seen.add(id);
      const name = norm(x.name) || norm(x.short) || id;
      out.push({ id, name, short: norm(x.short) || name, chapter: str(x.chapter) });
    });
    return out;
  }
  function parseLabel(label) {
    const m = /^([a-z]+):([0-9]{1,2}|[A-Z])(?:-|$)/.exec(label);
    return m ? { kind: m[1], ch: m[2] } : null;
  }
  function chapterName(ch) {
    if (/^[A-Z]$/.test(ch)) return "付録" + ch;
    const n = parseInt(ch, 10);
    return n === 0 ? "序章" : `第${n}章`;
  }
  function chapterFile(ch) {
    return /^[A-Z]$/.test(ch) ? `app${ch}.html` : `ch${("0" + ch).slice(-2)}.html`;
  }
  function numberedText(kind, num) {
    if (kind === "ch") {
      if (/^[0-9]+$/.test(num)) return chapterName(num);
      return /^[A-Z]$/.test(num) ? "付録" + num : num;
    }
    if (kind === "sec") return `第${num}節`;
    if (kind === "eq") return "式" + (/^\(.*\)$/.test(num) ? num : `(${num})`);
    return (KIND_NAMES[kind] || "") + num;
  }
  var refIndexCache = null;
  function refIndex() {
    if (refIndexCache) return refIndexCache;
    const map = /* @__PURE__ */ new Map();
    document.querySelectorAll("a.ref[href]").forEach((a) => {
      const href = a.getAttribute("href") || "";
      const i = href.lastIndexOf("#");
      if (i < 0) return;
      let label = href.slice(i + 1);
      try {
        label = decodeURIComponent(label);
      } catch (e) {
      }
      const num = norm(a.textContent);
      if (!label || !num || map.has(label)) return;
      map.set(label, { href, num, title: a.getAttribute("title") || "" });
    });
    if (document.readyState !== "loading") refIndexCache = map;
    return map;
  }
  function resolveRef(label) {
    const p = parseLabel(label);
    const hit = refIndex().get(label);
    if (hit) {
      return { href: hit.href, text: p ? numberedText(p.kind, hit.num) : hit.num, title: hit.title };
    }
    const here = !!document.getElementById(label);
    if (!p) return { href: here ? "#" + label : null, text: label, title: "" };
    const where = chapterName(p.ch);
    const kind = KIND_NAMES[p.kind];
    return {
      href: here ? "#" + label : chapterFile(p.ch) + "#" + label,
      text: p.kind === "ch" ? where : `${where}の${kind || "項目"}`,
      title: ""
    };
  }
  function refLink(label, parent) {
    const r = resolveRef(label);
    const wrap = H("span", "ref-item", parent);
    if (r.href) {
      const a = H("a", "ref", wrap, r.text);
      a.setAttribute("href", r.href);
      if (r.title) a.title = r.title;
    } else {
      H("span", "ref", wrap, r.text);
    }
    if (r.title) H("span", "ref-title", wrap, `（${r.title}）`);
    return wrap;
  }
  function mount(container, ctx) {
    const cols = entries(fig_17_table_data_default && fig_17_table_data_default.columns);
    const rows = entries(fig_17_table_data_default && fig_17_table_data_default.rows);
    if (!cols.length || !rows.length) throw new Error("interpretation-table: データに行または列がない");
    const colById = new Map(cols.map((c) => [c.id, c]));
    const rowById = new Map(rows.map((r) => [r.id, r]));
    const colIndex = new Map(cols.map((c, j) => [c.id, j]));
    const rowIndex = new Map(rows.map((r, i) => [r.id, i]));
    const src = fig_17_table_data_default && fig_17_table_data_default.cells && typeof fig_17_table_data_default.cells === "object" ? fig_17_table_data_default.cells : {};
    const cells = /* @__PURE__ */ new Map();
    const cellKey = (rid, cid) => rid + "\0" + cid;
    rows.forEach((r) => {
      const line = src[r.id] && typeof src[r.id] === "object" ? src[r.id] : {};
      cols.forEach((c) => {
        const x = line[c.id] && typeof line[c.id] === "object" ? line[c.id] : {};
        cells.set(cellKey(r.id, c.id), {
          short: norm(x.short),
          detail: norm(x.detail),
          refs: Array.isArray(x.refs) ? x.refs.filter((s) => typeof s === "string" && s) : []
        });
      });
    });
    const cell = (rid, cid) => cells.get(cellKey(rid, cid));
    const shortText = (x) => x.short ? show(x.short) : "（記載なし）";
    const groupOfCol = cols.map((c, j) => {
      const g = GROUPS.findIndex((G) => j >= G.from && j < G.to);
      return g >= 0 ? g : GROUPS.length - 1;
    });
    const groups = GROUPS.map((G, g) => ({ g, name: G.name })).filter((G) => groupOfCol.indexOf(G.g) >= 0);
    const isGroupStart = (j) => j > 0 && groupOfCol[j] !== groupOfCol[j - 1];
    const filters = [];
    FILTERS.forEach((F) => {
      const col = colById.get(F.column);
      if (!col) return;
      const options = F.options.concat([OTHER]).map((o) => ({ ...o, count: 0 }));
      const cats = /* @__PURE__ */ new Map();
      rows.forEach((r) => {
        const s = cell(r.id, col.id).short;
        let keys = F.options.filter((o) => o.test.test(s) && !(o.unless && o.unless.test(s))).map((o) => o.key);
        if (!keys.length) keys = [OTHER.key];
        cats.set(r.id, keys);
        options.forEach((o) => {
          if (keys.indexOf(o.key) >= 0) o.count++;
        });
      });
      filters.push({ col, options: options.filter((o) => o.count > 0), cats, chosen: /* @__PURE__ */ new Set() });
    });
    const filterOfCol = (cid) => filters.find((F) => F.col.id === cid) || null;
    if (ctx && ctx.staticImg) ctx.staticImg.hidden = true;
    const uid = P + ++serial;
    const root = H("div", "root", container);
    root.classList.add("qi-interpretation-table");
    const st = {
      narrow: false,
      view: groups[0].g,
      // 表示する列のまとまり（番号）または "all"
      viewAuto: true,
      // 読者がまだ選んでいない（幅に応じて決める）
      axis: "row",
      // 狭い表示：row ＝ 立場ごと、col ＝ 項目ごと
      row: rows[0].id,
      // 狭い表示で選んでいる立場
      col: cols[0].id,
      // 狭い表示で選んでいる項目
      sel: null,
      // 選んだセル { r, c }
      sortCol: null,
      // 並べ替えに使う列の id
      cmp: []
      // 比べる立場の id（2 つまで）
    };
    let rover = { r: rows[0].id, c: cols[0].id };
    const filterBox = H("div", "filters", root);
    filters.forEach((F) => {
      const line = H("div", "filter", filterBox);
      line.setAttribute("role", "group");
      line.setAttribute("aria-label", `${F.col.name}で絞り込む`);
      H("span", "filter-name", line, F.col.name);
      const chips = H("span", "chips", line);
      F.allBtn = button("chip", chips, "すべて");
      F.allBtn.addEventListener("click", () => {
        F.chosen.clear();
        update();
      });
      F.options.forEach((o) => {
        o.btn = button("chip", chips);
        H("span", "chip-label", o.btn, o.label);
        H("span", "chip-count", o.btn, String(o.count));
        o.btn.title = o.desc;
        o.btn.addEventListener("click", () => {
          if (F.chosen.has(o.key)) F.chosen.delete(o.key);
          else F.chosen.add(o.key);
          update();
        });
      });
    });
    const status = H("div", "status", filterBox);
    status.setAttribute("role", "status");
    const statusCount = H("div", "status-count", status);
    const statusLegend = H("div", "status-legend", status);
    if (!filters.length) filterBox.hidden = true;
    const matches = (rid) => filters.every((F) => !F.chosen.size || F.cats.get(rid).some((k) => F.chosen.has(k)));
    const filtering = () => filters.some((F) => F.chosen.size > 0);
    const viewBar = H("div", "bar viewbar", root);
    viewBar.setAttribute("role", "group");
    viewBar.setAttribute("aria-label", "表示する列");
    H("span", "bar-name", viewBar, "表示する列");
    const viewBtns = groups.map((G) => {
      const b = button("tab", viewBar, G.name);
      b.addEventListener("click", () => {
        st.view = G.g;
        st.viewAuto = false;
        update();
      });
      return { view: G.g, b };
    });
    if (groups.length > 1) {
      const b = button("tab", viewBar, "すべての列");
      b.addEventListener("click", () => {
        st.view = "all";
        st.viewAuto = false;
        update();
      });
      viewBtns.push({ view: "all", b });
    } else {
      viewBar.hidden = true;
      st.view = "all";
    }
    const narrowBar = H("div", "bar narrowbar", root);
    const axisGroup = H("div", "axis", narrowBar);
    axisGroup.setAttribute("role", "group");
    axisGroup.setAttribute("aria-label", "表の見方");
    const axisBtns = [
      { axis: "row", b: button("tab", axisGroup, "立場を選んで見る") },
      { axis: "col", b: button("tab", axisGroup, "項目を選んで見る") }
    ];
    axisBtns.forEach((a) => a.b.addEventListener("click", () => {
      st.axis = a.axis;
      update();
    }));
    const pick = H("div", "pick", narrowBar);
    const pickLabel = H("label", "pick-name", pick);
    pickLabel.htmlFor = uid + "-pick";
    const prevBtn = button("step", pick, "◀");
    const select = H("select", "select", pick);
    select.id = uid + "-pick";
    const nextBtn = button("step", pick, "▶");
    const pickFull = H("div", "pick-full", narrowBar);
    select.addEventListener("change", () => choose(select.value));
    prevBtn.addEventListener("click", () => step(-1));
    nextBtn.addEventListener("click", () => step(1));
    function choose(id) {
      if (st.axis === "row" && rowById.has(id)) {
        st.row = id;
        if (st.sel) st.sel = { r: id, c: st.sel.c };
      } else if (st.axis === "col" && colById.has(id)) {
        st.col = id;
        if (st.sel) st.sel = { r: st.sel.r, c: id };
      }
      update();
    }
    function step(d) {
      const ids = st.axis === "row" ? rowOrder().map((r) => r.id) : cols.map((c) => c.id);
      const i = ids.indexOf(st.axis === "row" ? st.row : st.col);
      choose(ids[(i + d + ids.length) % ids.length]);
    }
    const sortLine = H("div", "sortline", root);
    const sortText = H("span", "sort-text", sortLine);
    const sortReset = button("btn", sortLine, "本書の順に戻す");
    sortReset.addEventListener("click", () => {
      st.sortCol = null;
      update();
    });
    function sortKey(rid, cid) {
      const s = cell(rid, cid).short;
      if (isEmpty(s)) return "\0empty";
      const F = filterOfCol(cid);
      return F ? "\0cat:" + F.cats.get(rid)[0] : s;
    }
    function rowOrder() {
      const cid = st.sortCol;
      if (!cid || !colById.has(cid)) return rows.slice();
      const F = filterOfCol(cid);
      const first = /* @__PURE__ */ new Map();
      rows.forEach((r, i) => {
        const k = sortKey(r.id, cid);
        if (!first.has(k)) first.set(k, i);
      });
      const rank = (r) => {
        const s = cell(r.id, cid).short;
        const empty = isEmpty(s) ? 1 : 0;
        const cat = F ? F.options.findIndex((o) => o.key === F.cats.get(r.id)[0]) : 0;
        return [empty, cat, first.get(sortKey(r.id, cid)), rowIndex.get(r.id)];
      };
      return rows.slice().sort((a, b) => {
        const x = rank(a), y = rank(b);
        for (let k = 0; k < x.length; k++) if (x[k] !== y[k]) return x[k] - y[k];
        return 0;
      });
    }
    const scroll = H("div", "scroll", root);
    const table = H("table", "table", scroll);
    const thead = H("thead", "", table);
    const headRow = H("tr", "", thead);
    const corner = H("th", "corner", headRow, "立場");
    corner.scope = "col";
    const headEls = cols.map((c, j) => {
      const th = H("th", "colhead" + (isGroupStart(j) ? " gstart" : ""), headRow);
      th.scope = "col";
      const b = button("colbtn", th);
      H("span", "colbtn-label", b, show(c.short));
      const mark = H("span", "colbtn-mark", b);
      b.title = `${c.name}（押すと、この列の内容が同じ立場をまとめて並べる）`;
      b.addEventListener("click", () => {
        st.sortCol = st.sortCol === c.id ? null : c.id;
        update();
      });
      return { th, b, mark };
    });
    const tbody = H("tbody", "", table);
    const usedTones = /* @__PURE__ */ new Set();
    const toneOf = (cid, short) => EMPHASIS.find((e) => e.column === cid && e.test.test(norm(short))) || null;
    const rowEls = /* @__PURE__ */ new Map();
    const cellEls = /* @__PURE__ */ new Map();
    rows.forEach((r) => {
      const tr = H("tr", "row", tbody);
      const th = H("th", "rowhead", tr);
      th.scope = "row";
      const name = H("span", "rowname", th, show(r.short));
      name.title = r.name;
      const mark = H("span", "rowmark", th);
      const cmpLabel = H("label", "cmp", th);
      const cmp = H("input", "", cmpLabel);
      cmp.type = "checkbox";
      cmp.setAttribute("aria-label", `${r.name}を、比べる立場に選ぶ`);
      H("span", "", cmpLabel, "比べる");
      cmp.addEventListener("change", () => {
        st.cmp = st.cmp.filter((id) => id !== r.id);
        if (cmp.checked) st.cmp.push(r.id);
        if (st.cmp.length > 2) st.cmp.shift();
        update();
      });
      rowEls.set(r.id, { tr, th, mark, cmp });
      cols.forEach((c, j) => {
        const x = cell(r.id, c.id);
        const td = H("td", "cellbox" + (isGroupStart(j) ? " gstart" : ""), tr);
        const tone = toneOf(c.id, x.short);
        const b = button("cell" + (isEmpty(x.short) ? " cell-empty" : "") + (tone ? " tone-" + tone.tone : ""), td);
        if (tone) usedTones.add(tone);
        b.tabIndex = -1;
        H("span", "cell-k", b, show(c.short));
        H("span", "cell-v", b, shortText(x));
        const diff = H("span", "cell-diff", b);
        H("span", "", diff, "≠").setAttribute("aria-hidden", "true");
        H("span", "sr", diff, "（比べている立場と語句が異なる）");
        diff.hidden = true;
        b.addEventListener("click", () => selectCell(r.id, c.id, true));
        b.addEventListener("focus", () => setRover(r.id, c.id));
        b.addEventListener("keydown", (ev) => onCellKey(ev, r.id, c.id));
        cellEls.set(cellKey(r.id, c.id), { td, b, diff });
      });
    });
    function setRover(rid, cid) {
      const old = cellEls.get(cellKey(rover.r, rover.c));
      if (old) old.b.tabIndex = -1;
      rover = { r: rid, c: cid };
      cellEls.get(cellKey(rid, cid)).b.tabIndex = 0;
    }
    const isCard = () => st.narrow && st.axis === "row";
    function visibleCols() {
      if (isCard()) return cols;
      if (st.narrow) return cols.filter((c) => c.id === st.col);
      return st.view === "all" ? cols : cols.filter((c, j) => groupOfCol[j] === st.view);
    }
    function visibleRows() {
      const order = rowOrder();
      return isCard() ? order.filter((r) => r.id === st.row) : order;
    }
    function onCellKey(ev, rid, cid) {
      const k = ev.key;
      let dr = 0, dc = 0;
      if (k === "ArrowLeft") dc = -1;
      else if (k === "ArrowRight") dc = 1;
      else if (k === "ArrowUp") dr = -1;
      else if (k === "ArrowDown") dr = 1;
      else return;
      if (isCard()) {
        dc = dr;
        dr = 0;
      }
      const vc = visibleCols(), vr = visibleRows();
      const j = vc.findIndex((c) => c.id === cid) + dc;
      const i = vr.findIndex((r) => r.id === rid) + dr;
      ev.preventDefault();
      if (i < 0 || i >= vr.length || j < 0 || j >= vc.length || !dr && !dc) return;
      cellEls.get(cellKey(vr[i].id, vc[j].id)).b.focus();
    }
    function selectCell(rid, cid, toggle) {
      if (toggle && st.sel && st.sel.r === rid && st.sel.c === cid) {
        st.sel = null;
      } else {
        st.sel = { r: rid, c: cid };
        st.row = rid;
        st.col = cid;
        const g = groupOfCol[colIndex.get(cid)];
        if (!st.narrow && st.view !== "all" && st.view !== g) {
          st.view = g;
          st.viewAuto = false;
        }
      }
      update();
    }
    if (usedTones.size) {
      const legend = H("div", "legend", root);
      EMPHASIS.forEach((e) => {
        if (!usedTones.has(e)) return;
        const item = H("span", "legend-item", legend);
        H("span", "swatch swatch-" + e.tone, item).setAttribute("aria-hidden", "true");
        const col = colById.get(e.column);
        H("span", "", item, `${e.toneName}の地（「${show(col.short)}」の列）：${e.label}`);
      });
    }
    const hint = H("div", "hint", root);
    const HINT_TABLE = "セルを押すと、その説明と根拠を表示する。列の見出しを押すと、その列の内容が同じ立場をまとめて並べる。キーボードでは、矢印キーでセルを移り、Enter で選ぶ。";
    const HINT_CARD = "項目を押すと、そのすぐ下に説明と根拠を表示する。もう一度押すと閉じる。";
    const panelHome = H("div", "panel-home", root);
    const panel = H("div", "panel", panelHome);
    panel.setAttribute("role", "region");
    panel.setAttribute("aria-live", "polite");
    panel.setAttribute("aria-label", "選んだセルの説明");
    let panelKey = null;
    function renderPanel() {
      const key = st.sel ? cellKey(st.sel.r, st.sel.c) : "";
      if (key === panelKey) return;
      panelKey = key;
      panel.textContent = "";
      panel.classList.toggle(P + "panel-empty", !st.sel);
      if (!st.sel) {
        H("p", "panel-hint", panel, "セルを選ぶと、ここに説明と根拠が出る。");
        return;
      }
      const r = rowById.get(st.sel.r), c = colById.get(st.sel.c), x = cell(r.id, c.id);
      const head = H("div", "panel-head", panel);
      const title = H("div", "panel-title", head);
      H("span", "panel-row", title, show(r.name));
      H("span", "panel-sep", title, "／");
      H("span", "panel-col", title, show(c.name));
      const close = button("close", head, "閉じる");
      close.addEventListener("click", () => {
        const at = cellEls.get(key);
        st.sel = null;
        update();
        if (at && at.b.offsetParent !== null) at.b.focus();
      });
      H("div", "panel-short", panel, shortText(x));
      H("p", "panel-detail", panel, x.detail ? show(x.detail) : "この項目の説明は、データに書かれていない。");
      if (x.refs.length) {
        const line = H("div", "panel-refs", panel);
        H("span", "panel-key", line, "根拠");
        x.refs.forEach((label) => refLink(label, line));
      }
      if (r.chapter) {
        const line = H("div", "panel-refs", panel);
        H("span", "panel-key", line, "この立場を扱う章");
        refLink(r.chapter, line);
      }
    }
    const compare = H("div", "compare", root);
    let compareKey = null;
    function differs(cid) {
      if (st.cmp.length < 2) return false;
      return cell(st.cmp[0], cid).short !== cell(st.cmp[1], cid).short;
    }
    function renderCompare() {
      const key = st.cmp.join("\0");
      if (key === compareKey) return;
      compareKey = key;
      compare.textContent = "";
      compare.hidden = !st.cmp.length;
      if (!st.cmp.length) return;
      const head = H("div", "compare-head", compare);
      const title = H("div", "compare-title", head);
      const stop = button("btn", head, "比べるのをやめる");
      stop.addEventListener("click", () => {
        st.cmp = [];
        update();
      });
      const a = rowById.get(st.cmp[0]);
      if (st.cmp.length < 2) {
        title.textContent = `${show(a.name)}と比べる立場を、もう一つ選ぶ。`;
        return;
      }
      const b = rowById.get(st.cmp[1]);
      const diff = cols.filter((c) => differs(c.id));
      const same = cols.filter((c) => !differs(c.id));
      title.textContent = `${show(a.name)}と${show(b.name)}：${cols.length} 項目のうち ${diff.length} 項目で、表の語句が異なる。`;
      if (diff.length) {
        const wrap = H("div", "compare-scroll", compare);
        const t = H("table", "ctable", wrap);
        const hr = H("tr", "", H("thead", "", t));
        H("th", "", hr, "項目").scope = "col";
        H("th", "", hr, show(a.short)).scope = "col";
        H("th", "", hr, show(b.short)).scope = "col";
        const tb = H("tbody", "", t);
        diff.forEach((c) => {
          const tr = H("tr", "", tb);
          const th = H("th", "", tr, show(c.short));
          th.scope = "row";
          th.title = c.name;
          [a, b].forEach((r) => {
            const x = cell(r.id, c.id);
            const v = button("cvalue" + (isEmpty(x.short) ? " cell-empty" : ""), H("td", "", tr), shortText(x));
            v.title = "押すと、このセルの説明を表示する";
            v.addEventListener("click", () => selectCell(r.id, c.id, false));
          });
        });
      }
      if (same.length) {
        H("div", "compare-same", compare, "語句が同じ項目：" + same.map((c) => show(c.short)).join("、"));
      }
      H(
        "div",
        "compare-note",
        compare,
        "比べているのは表の短い語句である。語句が同じでも、説明の内容は立場によって異なることがある。"
      );
    }
    const notes = (Array.isArray(fig_17_table_data_default && fig_17_table_data_default.notes) ? fig_17_table_data_default.notes : []).map(norm).filter((s) => s && !NOTE_HIDDEN.test(s));
    const daggerNames = rows.filter((r) => r.short.indexOf(DAGGER) >= 0).map((r) => r.name.replace(/[（(].*$/, "").trim()).filter(Boolean);
    if (notes.length || daggerNames.length) {
      const ul = H("ul", "notes", root);
      let explained = false;
      notes.forEach((s) => {
        const li = H("li", "", ul);
        if (daggerNames.some((n) => s.indexOf(n) >= 0)) {
          H("span", "note-mark", li, DAGGER);
          explained = true;
        }
        H("span", "", li, show(s));
      });
      if (!explained) {
        rows.filter((r) => r.short.indexOf(DAGGER) >= 0).forEach((r) => {
          const li = H("li", "", ul);
          H("span", "note-mark", li, DAGGER);
          H("span", "", li, show(r.name));
        });
      }
    }
    let orderKey = null;
    let selectKey = null;
    function update() {
      const card = isCard();
      const single = st.narrow && !card;
      const active = filtering();
      root.classList.toggle(P + "narrow", st.narrow);
      root.classList.toggle(P + "card", card);
      root.classList.toggle(P + "single", single);
      root.classList.toggle(P + "all", !st.narrow && st.view === "all");
      root.classList.toggle(P + "filtering", active);
      let nMatch = 0;
      rows.forEach((r) => {
        if (matches(r.id)) nMatch++;
      });
      filters.forEach((F) => {
        F.allBtn.setAttribute("aria-pressed", String(!F.chosen.size));
        F.options.forEach((o) => o.btn.setAttribute("aria-pressed", String(F.chosen.has(o.key))));
      });
      const conds = filters.filter((F) => F.chosen.size).map((F) => `${F.col.name}＝${F.options.filter((o) => F.chosen.has(o.key)).map((o) => o.label).join(" または ")}`);
      statusCount.textContent = `該当する立場：${nMatch} / ${rows.length}` + (active ? `（条件：${conds.join("、かつ、")}）` : "（絞り込みなし）");
      statusLegend.textContent = "";
      if (active) {
        filters.forEach((F) => F.options.forEach((o) => {
          if (F.chosen.has(o.key) && o.desc) H("div", "", statusLegend, o.desc);
        }));
        H(
          "div",
          "",
          statusLegend,
          (nMatch ? "該当しない立場は、淡く表示している。" : "条件に合う立場はない。") + "該当するかどうかは、その列の表の語句に記号が現れるかどうかで決めている（但し書きの中の記号も含む）。"
        );
      }
      viewBar.hidden = st.narrow || groups.length < 2;
      narrowBar.hidden = !st.narrow;
      viewBtns.forEach((v) => v.b.setAttribute("aria-pressed", String(v.view === st.view)));
      axisBtns.forEach((a) => a.b.setAttribute("aria-pressed", String(a.axis === st.axis)));
      const order = rowOrder();
      const newOrderKey = order.map((r) => r.id).join("\0");
      if (newOrderKey !== orderKey) {
        orderKey = newOrderKey;
        order.forEach((r) => tbody.appendChild(rowEls.get(r.id).tr));
      }
      const sortCol = st.sortCol ? colById.get(st.sortCol) : null;
      sortText.textContent = !sortCol ? "並び順：本書で扱った順" : filterOfCol(sortCol.id) ? `並び順：「${show(sortCol.name)}」を、上の絞り込みと同じ分け方でまとめた順（太い線がまとまりの区切り）` : `並び順：「${show(sortCol.name)}」の内容が同じ立場をまとめた順（太い線がまとまりの区切り）`;
      hint.textContent = card ? HINT_CARD : HINT_TABLE;
      sortReset.hidden = !sortCol;
      sortLine.hidden = card && !sortCol;
      if (st.narrow) {
        const list = st.axis === "row" ? order : cols;
        const cur = st.axis === "row" ? st.row : st.col;
        const what = st.axis === "row" ? "立場" : "項目";
        pickLabel.textContent = what;
        prevBtn.setAttribute("aria-label", `前の${what}`);
        nextBtn.setAttribute("aria-label", `次の${what}`);
        const key = st.axis + "" + newOrderKey + "" + (st.axis === "row" && active ? rows.map((r) => matches(r.id) ? 1 : 0).join("") : "");
        if (key !== selectKey) {
          selectKey = key;
          select.textContent = "";
          const add = (parent, x) => {
            const o = H(
              "option",
              "",
              parent,
              (st.axis === "row" && active && matches(x.id) ? "✓ " : "") + show(x.short)
            );
            o.value = x.id;
          };
          if (st.axis === "col" && groups.length > 1) {
            groups.forEach((G) => {
              const og = H("optgroup", "", select);
              og.label = G.name;
              cols.forEach((c, j) => {
                if (groupOfCol[j] === G.g) add(og, c);
              });
            });
          } else {
            list.forEach((x) => add(select, x));
          }
        }
        select.value = cur;
        const curItem = st.axis === "row" ? rowById.get(cur) : colById.get(cur);
        pickFull.textContent = show(curItem.name);
      }
      const vis = new Set(visibleCols().map((c) => c.id));
      let prevKey = null;
      order.forEach((r) => {
        const el = rowEls.get(r.id);
        const m = matches(r.id);
        const k = sortCol ? sortKey(r.id, sortCol.id) : null;
        el.tr.hidden = card && r.id !== st.row;
        el.tr.classList.toggle(P + "match", active && m);
        el.tr.classList.toggle(P + "nomatch", active && !m);
        el.tr.classList.toggle(P + "gsep", !!sortCol && prevKey !== null && k !== prevKey);
        el.tr.classList.toggle(P + "compared", st.cmp.indexOf(r.id) >= 0);
        prevKey = k;
        el.mark.textContent = !active ? "" : m ? "✓ 該当" : "対象外";
        el.cmp.checked = st.cmp.indexOf(r.id) >= 0;
      });
      cols.forEach((c, j) => {
        const el = headEls[j];
        const on = st.sortCol === c.id;
        el.th.hidden = !vis.has(c.id);
        el.th.classList.toggle(P + "sorted", on);
        el.th.classList.toggle(P + "diffcol", differs(c.id));
        el.b.setAttribute("aria-pressed", String(on));
        el.mark.textContent = on ? "まとめ中" : "⇅";
      });
      rows.forEach((r) => {
        const compared = st.cmp.length === 2 && st.cmp.indexOf(r.id) >= 0;
        cols.forEach((c) => {
          const el = cellEls.get(cellKey(r.id, c.id));
          const on = !!st.sel && st.sel.r === r.id && st.sel.c === c.id;
          const d = compared && differs(c.id);
          el.td.hidden = !vis.has(c.id);
          el.b.classList.toggle(P + "selected", on);
          el.b.setAttribute("aria-pressed", String(on));
          el.b.classList.toggle(P + "diff", d);
          el.diff.hidden = !d;
        });
      });
      const vr = visibleRows();
      if (!vis.has(rover.c) || !vr.some((r) => r.id === rover.r)) {
        const s = st.sel && vis.has(st.sel.c) && vr.some((r) => r.id === st.sel.r) ? st.sel : null;
        setRover(s ? s.r : vr[0].id, s ? s.c : visibleCols()[0].id);
      } else {
        setRover(rover.r, rover.c);
      }
      renderPanel();
      const want = card && st.sel ? cellEls.get(cellKey(st.sel.r, st.sel.c)).td : panelHome;
      if (panel.parentNode !== want) want.appendChild(panel);
      panel.hidden = card && !st.sel;
      renderCompare();
    }
    function measure() {
      const w = root.clientWidth;
      if (!w) return;
      const narrow = w < NARROW_PX;
      let changed = narrow !== st.narrow;
      st.narrow = narrow;
      if (st.viewAuto && groups.length > 1) {
        const v = w >= WIDE_PX ? "all" : groups[0].g;
        if (v !== st.view) {
          st.view = v;
          changed = true;
        }
      }
      if (changed) update();
    }
    measure();
    update();
    let pending = 0;
    const onResize = () => {
      if (pending) return;
      pending = requestAnimationFrame(() => {
        pending = 0;
        measure();
      });
    };
    if (typeof ResizeObserver === "function") {
      new ResizeObserver(onResize).observe(root);
    } else {
      window.addEventListener("resize", onResize);
    }
  }
  return __toCommonJS(interpretation_table_exports);
})();
(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};if(Q.register)Q.register("interpretation-table",__qi_module);else Q.modules["interpretation-table"]=__qi_module;})();
