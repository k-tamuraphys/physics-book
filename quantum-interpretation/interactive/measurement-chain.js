// フォン・ノイマン連鎖と三通りの切断の位置（図 fig:11-chain）。
//
// 静止図 figures/src/fig_11_chain.py と同じく、(a) S の直後、(b) M の後、(c) M′ の後の
// 三通りの切断を 3 行に並べる。色も静止図に合わせる：
//   青 ＝ 状態ベクトルで記述し、要請4 で発展させる部分
//   灰 ＝ 切断の外側（結果を出力するものとして扱う部分）（境界で要請2・3 を適用する）
//   赤い破線 ＝ 切断
// S の初期状態は α|0⟩ + β|1⟩。初期値は本文の標準の数値例 α = √0.7, β = i√0.3。
// スライダーで |α|² を変えても β = i√(1 − |α|²) の形は保つ。
// 各行の確率は、例 ex:11-chain-numeric と同じ手順で実際に計算する：
// 装置を |0⟩ に準備し、直前の量子ビットを制御側とする CNOT を切断の位置まで順に掛け、
// 最後に量子的に記述した量子ビット（S、M の指針、M′ の指針）に要請2 を適用する。
// スタイルは同名の measurement-chain.css（ビルドが自動で読み込む）。

const P = "qi-measurement-chain-";
let serial = 0;

function H(tag, cls, parent, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls.split(" ").map((c) => P + c).join(" ");
  if (html != null) e.innerHTML = html;
  if (parent) parent.appendChild(e);
  return e;
}

// 数値の表示。負号は U+2212、「−0.000」は出さない。
function fmt(x, d = 3) {
  const eps = 0.5 * Math.pow(10, -d);
  if (Math.abs(x) < eps) x = 0;
  return x.toFixed(d).replace("-", "−");
}

// 連鎖の箱（左から順に）
const BOXES = [
  { ja: "系", sym: "S" },
  { ja: "装置", sym: "M" },
  { ja: "装置", sym: `M<span class="${P}prime">′</span>` },
  { ja: "観測者", sym: "O" },
];

// ケット。指針状態 |M_j⟩, |M′_j⟩ の M は本文と同じく斜体で書く。
const ket = (j) => `|${j}⟩`;
const ketM = (j) => `|<i>M</i><sub>${j}</sub>⟩`;
const ketM2 = (j) => `|<i>M</i><span class="${P}prime">′</span><sub>${j}</sub>⟩`;
const branch = (k, j) => ket(j) + (k >= 1 ? ketM(j) : "") + (k >= 2 ? ketM2(j) : "");

// 切断の三通りの位置。k は、量子的に記述する装置の数（定理 thm:11-cut の k）。
const CUTS = [
  {
    k: 0, title: "(a) 切断を S と M の間に置く", inside: "S だけ",
    lhs: "|<i>ψ</i>⟩ = ",
    meas: `S の測定（基底 {|0⟩, |1⟩}）。装置 M から先は、切断の外側（結果を出力するもの）として扱う。`,
  },
  {
    k: 1, title: "(b) 切断を M と M′ の間に置く", inside: "S と M",
    lhs: "|<i>Ψ</i>⟩ = ",
    meas: `M の指針を読む測定（基底 {${ketM(0)}, ${ketM(1)}}）。装置 M′ から先は、切断の外側（結果を出力するもの）として扱う。`,
  },
  {
    k: 2, title: "(c) 切断を M′ と O の間に置く", inside: "S と M と M′",
    lhs: "",
    meas: `M′ の指針を読む測定（基底 {${ketM2(0)}, ${ketM2(1)}}）。観測者 O は、切断の外側（結果を出力するもの）として扱う。`,
  },
];

// 切断を k 段目の後に置いたときの計算。
// S と k 個の装置（どれも量子ビット）の状態ベクトルを作り、最後の量子ビットを読む確率を求める。
function predict(k, p) {
  const n = k + 1;
  const dim = 1 << n;
  const bit = (j) => 1 << (n - 1 - j); // 左から j 番目の量子ビット（j = 0 が S）
  let re = new Array(dim).fill(0), im = new Array(dim).fill(0);
  // 初期状態：S は α|0⟩ + β|1⟩（α = √p, β = i√(1 − p)）、装置はすべて |0⟩
  re[0] = Math.sqrt(p);
  im[bit(0)] = Math.sqrt(1 - p);
  // j 段目の相互作用：量子ビット j − 1 を制御側、量子ビット j を標的側とする CNOT（要請4）
  for (let j = 1; j <= k; j++) {
    const re2 = new Array(dim).fill(0), im2 = new Array(dim).fill(0);
    for (let s = 0; s < dim; s++) {
      const t = s & bit(j - 1) ? s ^ bit(j) : s;
      re2[t] = re[s];
      im2[t] = im[s];
    }
    re = re2;
    im = im2;
  }
  // 最後の量子ビット（k 番目）に要請2 を適用する：Pr(j) = ‖Π_j |Ψ⟩‖²
  const pr = [0, 0];
  for (let s = 0; s < dim; s++) pr[s & bit(k) ? 1 : 0] += re[s] * re[s] + im[s] * im[s];
  return pr;
}

export function mount(container, ctx) {
  if (ctx.staticImg) ctx.staticImg.hidden = true;
  const root = H("div", "root", container);
  root.classList.add("qi-measurement-chain");
  const st = { p: 0.7, cut: 0 };
  const radioName = P + "cut-" + (++serial);

  /* ---- |α|² のスライダー ---- */
  const row = H("label", "row", root);
  H("span", "row-name math", row, "|<i>α</i>|<sup>2</sup>");
  const input = document.createElement("input");
  input.type = "range";
  input.min = "0";
  input.max = "1";
  input.step = "0.01";
  input.value = String(st.p);
  row.appendChild(input);
  const pOut = H("span", "row-value", row);
  const ampLine = H("div", "amp math", root);

  /* ---- 凡例 ---- */
  H("div", "legend", root,
    `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-q"></span>内側：状態ベクトルで記述（要請4）</span>` +
    `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-box"></span>外側：結果を出力するもの（要請2・3）</span>` +
    `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-cut"></span>切断</span>`);

  /* ---- 3 行の連鎖 ---- */
  const rowsEl = H("div", "rows", root);
  rowsEl.setAttribute("role", "radiogroup");
  rowsEl.setAttribute("aria-label", "切断の位置");
  const rowEls = CUTS.map((cut, idx) => {
    const r = H("div", "chainrow", rowsEl);
    const head = H("label", "rowhead", r);
    const radio = document.createElement("input");
    radio.type = "radio";
    radio.name = radioName;
    radio.checked = idx === st.cut;
    head.appendChild(radio);
    H("span", "", head, cut.title);
    radio.addEventListener("change", () => { if (radio.checked) { st.cut = idx; update(); } });

    const body = H("div", "rowbody", r);
    const chain = H("div", "chain", body);
    BOXES.forEach((b, i) => {
      const quantum = i <= cut.k;
      H("div", "box " + (quantum ? "box-q" : "box-box"), chain,
        `<span>${b.ja}</span> <span class="${P}math">${b.sym}</span>`);
      if (i < 3) {
        const gap = H("div", "gap", chain);
        if (i === cut.k) H("span", "cut", gap, `<span class="${P}cut-label">切断</span>`);
      }
    });
    const pred = H("div", "pred", body);
    H("div", "pred-label", pred, "予言");
    const p0 = H("div", "pred-line math", pred);
    const p1 = H("div", "pred-line math", pred);
    // 行のどこを押しても、その切断を選ぶ
    r.addEventListener("click", (ev) => {
      if (ev.target === radio) return;
      st.cut = idx;
      radio.checked = true;
      update();
    });
    return { r, radio, p0, p1 };
  });

  /* ---- 選んだ切断の計算 ---- */
  const detail = H("div", "detail", root);
  const dTitle = H("div", "detail-title", detail);
  const dl = H("dl", "dl", detail);
  const item = (name) => {
    H("dt", "", dl, name);
    return H("dd", "", dl);
  };
  const dInside = item("切断の内側（状態ベクトルで記述する部分）");
  const dState = item("要請2 を適用する直前の状態");
  const dMeas = item("要請2 を適用する測定");
  const dProb = item("結果の確率");
  const probRows = [0, 1].map(() => {
    const line = H("div", "prob", dProb);
    const text = H("span", "prob-text math", line);
    const track = H("span", "meter", line);
    const fill = H("span", "meter-fill", track);
    return { text, fill };
  });
  const dAfter = item("結果を条件とした直後の状態（要請3。全体の位相は除く）");

  /* ---- 注意 ---- */
  H("div", "notes", root,
    `<p>3 行のどれでも、予言は Pr(0) = |<i>α</i>|<sup>2</sup>, Pr(1) = |<i>β</i>|<sup>2</sup> で同じである。` +
    `ただし、どの行にも切断が一本ある。予言を得るには、連鎖のどこかで一度、要請2・3 を適用しなければならない。</p>` +
    `<p>予言が同じになるのは、結果の確率と、結果を条件とした S の状態である。` +
    `内側の装置を後で干渉させる測定（装置の重ね合わせを検出する測定）をする場合には、その装置の記録を干渉より前の時点で確定したものとして扱うと予言を誤る（本文のただし書き (ii)）。</p>`);

  function update() {
    const p = st.p;
    const a = Math.sqrt(p), b = Math.sqrt(1 - p);
    pOut.textContent = fmt(p, 2);
    ampLine.innerHTML =
      `<i>α</i> = √${fmt(p, 2)} = ${fmt(a)}、<i>β</i> = <i>i</i>√${fmt(1 - p, 2)} = ${fmt(b)}<i>i</i>` +
      `<span class="${P}aside">（|<i>β</i>|<sup>2</sup> = 1 − |<i>α</i>|<sup>2</sup> = ${fmt(1 - p, 2)}）</span>`;

    rowEls.forEach((el, idx) => {
      const pr = predict(CUTS[idx].k, p);
      el.r.classList.toggle(P + "selected", idx === st.cut);
      el.radio.checked = idx === st.cut;
      el.p0.innerHTML = `Pr(0) = |<i>α</i>|<sup>2</sup> = ${fmt(pr[0])}`;
      el.p1.innerHTML = `Pr(1) = |<i>β</i>|<sup>2</sup> = ${fmt(pr[1])}`;
    });

    const cut = CUTS[st.cut];
    const k = cut.k;
    const pr = predict(k, p);
    dTitle.textContent = cut.title + "を置いた場合の計算";
    dInside.textContent = cut.inside;
    dState.innerHTML =
      `<div class="${P}math">${cut.lhs}<i>α</i>${branch(k, 0)} + <i>β</i>${branch(k, 1)}</div>` +
      `<div class="${P}math">= ${fmt(a)} ${branch(k, 0)} + ${fmt(b)}<i>i</i> ${branch(k, 1)}</div>`;
    dMeas.innerHTML = `<span class="${P}math-inline">${cut.meas}</span>`;
    probRows[0].text.innerHTML = `Pr(0) = |<i>α</i>|<sup>2</sup> = ${fmt(pr[0])}`;
    probRows[1].text.innerHTML = `Pr(1) = |<i>β</i>|<sup>2</sup> = ${fmt(pr[1])}`;
    probRows[0].fill.style.width = (100 * pr[0]).toFixed(1) + "%";
    probRows[1].fill.style.width = (100 * pr[1]).toFixed(1) + "%";
    dAfter.innerHTML = [0, 1].map((j) =>
      pr[j] < 1e-12
        ? `<div>結果 ${j}：確率が 0 なので、この結果は出ない。</div>`
        : `<div>結果 ${j}：<span class="${P}math">${branch(k, j)}</span>` +
          (k >= 1 ? `　S の状態は <span class="${P}math">${ket(j)}</span>` : "") + `</div>`).join("");
  }

  input.addEventListener("input", () => { st.p = Number(input.value); update(); });
  update();
}
