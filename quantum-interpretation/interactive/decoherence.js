// デコヒーレンス因子 |r(t)| と、系の縮約密度行列・干渉縞の連動（図 fig:13-factor）。
//
// 規約は本文（第13章 sec:13-model）と静止図 figures/src/fig_13_factor.py, fig_13_fringes.py,
// fig_13_density_matrix.py に合わせる。
//   - 相互作用 H = Σ_k g_k σ_z^(S) ⊗ σ_z^(k)（式 eq:13-hamiltonian）。環境の各量子ビットの初期状態は |+⟩。
//   - デコヒーレンス因子 r(t) = ⟨E_1(t)|E_0(t)⟩ = Π_k cos(2 g_k t/ℏ)（式 eq:13-r）。この模型では実数。
//   - 時間の単位は ℏ/g。g_k は g の 0.5〜1.5 倍の一様乱数。
//   - 短時間の近似 r(t) ≈ exp(−Γ²t²)、Γ² = (2/ℏ²) Σ_k g_k²、τ_D = 1/Γ（式 eq:13-gauss）。
//   - |r|² の長時間平均は 2^(−N)（式 eq:13-average）。|r| の 2 乗平均の平方根は 2^(−N/2)（ほとんどの時刻の |r| はこれよりずっと小さい）。
//   - 系の初期状態は α = β = 1/√2（位相板の位相を φ とすると β = e^{−iφ}/√2）。
//     縮約密度行列は対角成分 1/2、非対角成分 ρ_01 = (1/2) r(t)（φ = 0。式 eq:13-rho）。
//     干渉縞は Pr(D0) = [1 + r(t) cos φ]/2、明瞭度 = |r(t)|（式 eq:13-visibility）。
//   - 色：N = 1, 5, 20, 100 は静止図と同じ青・橙・緑・黄。すべて g_k = g の場合は紫。
//     密度行列は青＝対角成分、橙＝非対角成分（fig_13_density_matrix.py と同じ）。
// 初期状態は N = 20、t = 0.16 ℏ/g（本文の例。|r| ≈ 0.39）、表示は静止図の (a) と同じ範囲。
// スタイルは同名の decoherence.css（ビルドが自動で読み込む）。

const NS = "http://www.w3.org/2000/svg";
const P = "qi-decoherence-";

// 静止図と同じ g_k/g（numpy.random.default_rng(2024) から N = 1, 5, 20, 100 の順に引いた一様乱数）。
const G_STATIC = {
  1: [1.1758313379812817],
  5: [0.7143232012382577, 0.8094520308816917, 1.2994660967748333, 1.4958020988654668, 0.6422318152800518],
  20: [
    0.578725533761999, 0.6808238136968546, 0.8596468916893509, 0.6696192497070483, 1.0887593155397302,
    1.116807513823778, 0.6053856797483756, 1.0657310510258307, 0.5046296433283858, 0.9651191994088223,
    1.4756221976285375, 1.299428438451497, 1.0968223667041186, 0.8253496550827225, 0.7063439113855303,
    0.9427255670928353, 0.7780413997420152, 1.374957840126224, 0.7131573457339677, 0.7742450042552805,
  ],
  100: [
    1.3071819864678584, 0.7683653259749784, 0.7680628695676293, 0.5708817842301568, 0.967208813825341,
    0.7642054399404685, 1.3889420380314923, 0.7863183125426148, 1.2737669316985376, 0.9872448610522854,
    0.9680190469346087, 1.464930208280478, 1.3982273343115446, 0.5790343170975518, 0.7452042706582658,
    0.684787078676629, 1.405474904040937, 1.0538320422201748, 0.8716589808265252, 1.333897030928954,
    0.8487725784276132, 1.181654051984315, 0.7283505697557374, 0.5238722891280356, 1.196118983482406,
    0.8368527657682617, 0.8419925977211992, 0.7758408680070462, 0.7513437361175035, 1.0701055288247654,
    0.833856221036382, 0.9255977920507085, 0.7019298059417531, 1.0051596709518624, 1.0853872270078448,
    0.9203001608978795, 0.903446866095094, 1.4439428166937511, 0.5482123786459278, 0.8260737905145501,
    1.0189313305691428, 1.0984541580840346, 0.5422951062239733, 0.741256793964522, 0.5542563435005242,
    0.5077307593546776, 0.822097786480973, 0.9069987105120793, 1.3591743528498723, 0.5134764538268769,
    1.2162356050686391, 0.9569535009476371, 1.0890750127558362, 0.6463944191762351, 1.3019590025685646,
    0.8793029101922408, 0.9098156786737914, 1.0658211106850368, 0.7607160525371862, 0.9363584511892198,
    0.6348188587674314, 1.2028911583232353, 0.6005610309859343, 0.7795177487202619, 0.7185206113805,
    0.63162664068691, 1.0490911414028141, 0.6969571564210413, 1.251169557376425, 0.7798727103354204,
    1.4680080970310831, 1.0651127192870162, 0.5879760684896876, 1.1202315964176985, 0.7090192612295143,
    0.8777475872869961, 0.7075402607485127, 0.78412533212399, 1.1132496147256818, 1.005464835672272,
    0.5196190116145205, 1.4167337507638387, 0.746825182951011, 0.9857850422717778, 0.6282596437778598,
    0.8835261044677518, 1.2823281951737204, 0.7391478931568921, 1.3445503514678547, 1.1140793014110142,
    1.1337531224057358, 1.4050745779829756, 1.009680161894145, 0.6387561245867727, 1.140479107939238,
    1.1344262399214868, 1.3000681574518556, 0.626542224397817, 0.718022840072213, 1.4325705095317154,
  ],
};
const N_MAX = 100;
const REF_N = [1, 5, 20, 100];
const COLOR_OF = { 1: "blue", 5: "orange", 20: "aqua", 100: "yellow" };
const TEXT_TIMES = [0, 0.08, 0.16, 0.4]; // 本文と図 fig:13-fringes, fig:13-density-matrix の時刻
const MEAN_G2 = 13 / 12; // 一様分布 [0.5, 1.5] での g_k² の平均（g² を単位として）

// 表示の範囲。short は静止図の (a)、longlog は静止図の (b) と同じ範囲と目盛り。
const VIEWS = {
  short: { label: "(a) 短い時間", tmax: 1.6, log: false, step: 0.005, ticks: [0, 0.5, 1, 1.5], refs: [1, 5, 20, 100], dur: 10 },
  long: { label: "長い時間", tmax: 12, log: false, step: 0.01, ticks: [0, 2, 4, 6, 8, 10, 12], refs: [5, 20], dur: 24 },
  longlog: { label: "(b) 長い時間（対数目盛）", tmax: 12, log: true, step: 0.01, ticks: [0, 2, 4, 6, 8, 10, 12], refs: [5, 20], dur: 24 },
};
const LOG_TOP = Math.log10(2); // 対数目盛の範囲は 10^(−6) 〜 2（静止図と同じ）
const LOG_BOTTOM = -6;

/* ---- 物理（本文の式そのまま） ---- */

/** 種つきの擬似乱数（mulberry32）。[0, 1) の一様乱数を返す関数を作る。 */
function makeRng(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/**
 * 結合 g_k/g の組（長さ N）。
 * draw = 0 は静止図の値。N = 1, 5, 20, 100 は静止図の組そのもので、その間の N では、
 * 次に大きい組の先頭 N 個を使う。
 * draw ≥ 1 は引き直した値。0.5〜1.5 の一様乱数を 100 個引き、その先頭 N 個を使う
 * （N を増やすと、それまでの g_k はそのままで、新しい量子ビットが加わる）。
 */
export function couplings(N, draw) {
  if (!draw) {
    const size = REF_N.find((n) => n >= N);
    return G_STATIC[size].slice(0, N);
  }
  const rng = makeRng(2024 + 7919 * draw);
  const g = [];
  for (let k = 0; k < N_MAX; k++) g.push(0.5 + rng());
  return g.slice(0, N);
}

/** デコヒーレンス因子 r(t) = Π_k cos(2 g_k t/ℏ)（式 eq:13-r）。t の単位は ℏ/g。 */
export function decoherenceFactor(g, t) {
  let p = 1;
  for (let k = 0; k < g.length; k++) p *= Math.cos(2 * g[k] * t);
  return p;
}

/** Γ = sqrt(2 Σ_k g_k²)/ℏ（式 eq:13-gauss）。単位は g/ℏ。 */
export function gammaRate(g) {
  let s = 0;
  for (let k = 0; k < g.length; k++) s += g[k] * g[k];
  return Math.sqrt(2 * s);
}

/** 系の縮約密度行列（α = β = 1/√2, φ = 0。式 eq:13-rho）。[[ρ00, ρ01], [ρ10, ρ11]]。 */
export function reducedDensityMatrix(r) {
  return [[0.5, 0.5 * r], [0.5 * r, 0.5]];
}

/** D0 で検出される確率 Pr(D0) = [1 + r cos φ]/2。 */
export function probD0(r, phi) {
  return 0.5 * (1 + r * Math.cos(phi));
}

/* ---- 小さな道具 ---- */

function S(name, attrs, parent) {
  const e = document.createElementNS(NS, name);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
}
function H(tag, cls, parent, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls.split(" ").map((c) => P + c).join(" ");
  if (html != null) e.innerHTML = html;
  if (parent) parent.appendChild(e);
  return e;
}
function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }
function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }

// 数値の表示。負号は U+2212、「−0.00」は出さない。
function fmt(x, d) {
  const eps = 0.5 * Math.pow(10, -d);
  if (Math.abs(x) < eps) x = 0;
  return x.toFixed(d).replace("-", "−");
}
// 小さな数は a×10^b の形で書く（HTML）。
function fmtSmall(x) {
  const a = Math.abs(x);
  if (a === 0) return "0";
  if (a >= 0.001) return fmt(x, 3);
  let e = Math.floor(Math.log10(a));
  let mant = a / Math.pow(10, e);
  if (mant >= 9.95) { mant = 1; e += 1; }
  return `${x < 0 ? "−" : ""}${mant.toFixed(1)}×10<sup>−${-e}</sup>`;
}
// 密度行列の成分（静止図と同じ桁数：0.005 以上は小数 2 桁、それより小さければ 3 桁）
function fmtRho(v) {
  return Math.abs(v) >= 0.005 ? fmt(v, 2) : fmt(v, 3);
}

// SVG の <text> に、斜体・下付き・上付きを混ぜた短い式を書く。
// parts の要素は文字列（立体）か [文字列, 種類]。種類は "i"（斜体）, "sub", "isub"（斜体の下付き）, "sup"。
function mathText(parent, attrs, parts) {
  const t = S("text", attrs, parent);
  let shift = 0;
  for (const p of parts) {
    const str = typeof p === "string" ? p : p[0];
    const kind = typeof p === "string" ? "" : p[1];
    const ts = S("tspan", {}, t);
    ts.textContent = str;
    let want = 0;
    if (kind === "i") ts.setAttribute("class", P + "mi");
    if (kind === "m") ts.setAttribute("class", P + "mr");
    if (kind === "sub" || kind === "isub") {
      ts.setAttribute("font-size", "74%");
      ts.setAttribute("class", kind === "isub" ? P + "mi" : P + "mr");
      want = 3;
    }
    if (kind === "sup") {
      ts.setAttribute("font-size", "74%");
      ts.setAttribute("class", P + "mr");
      want = -5;
    }
    if (want !== shift) {
      ts.setAttribute("dy", String(want - shift));
      shift = want;
    }
  }
  return t;
}

const hat = (ch) => `<span class="${P}hat"><i>${ch}</i></span>`;
const HBAR_G = `<span class="${P}math">ℏ/<i>g</i></span>`;
const GK = `<i>g</i><sub><i>k</i></sub>`;

function reducedMotion() {
  return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
}

let serial = 0;

export function mount(container, ctx) {
  if (ctx && ctx.staticImg) ctx.staticImg.hidden = true;
  const uid = ++serial;
  const root = H("div", "", container);
  root.className = "qi-decoherence";

  const st = { N: 20, draw: 0, view: "short", t: 0.16, playing: false };
  let g = couplings(st.N, st.draw);

  /* ================= 操作部（環境） ================= */
  const controls = H("div", "controls", root);

  const nRow = H("label", "row", controls);
  H("span", "row-name", nRow, `環境の量子ビットの数 <i>N</i>`);
  const nInput = document.createElement("input");
  nInput.type = "range";
  nInput.min = "1";
  nInput.max = String(N_MAX);
  nInput.step = "1";
  nInput.value = String(st.N);
  nRow.appendChild(nInput);
  const nOut = H("span", "row-value math", nRow);

  const nBtnRow = H("div", "buttons", controls);
  nBtnRow.setAttribute("role", "group");
  nBtnRow.setAttribute("aria-label", "本文の図の N を選ぶ");
  H("span", "buttons-label", nBtnRow, `本文の図の <i>N</i>：`);
  const nBtns = REF_N.map((n) => {
    const b = H("button", "btn btn-num", nBtnRow, String(n));
    b.type = "button";
    b.setAttribute("aria-label", "N = " + n);
    b.addEventListener("click", () => setN(n));
    return b;
  });

  const gBtnRow = H("div", "buttons", controls);
  H("span", "buttons-label", gBtnRow, `結合 ${GK}：`);
  const drawBtn = H("button", "btn", gBtnRow, "引き直す");
  drawBtn.type = "button";
  const resetBtn = H("button", "btn", gBtnRow, "はじめの値に戻す");
  resetBtn.type = "button";
  const drawOut = H("span", "status", gBtnRow);

  const stripWrap = H("div", "strip", controls);
  const stripSvg = S("svg", { class: P + "strip-svg", role: "img" }, stripWrap);

  /* ================= 表示の範囲 ================= */
  const viewSet = H("fieldset", "views", root);
  H("legend", "", viewSet, "時間の範囲");
  const viewInputs = {};
  Object.keys(VIEWS).forEach((key) => {
    const lab = H("label", "view", viewSet);
    const inp = document.createElement("input");
    inp.type = "radio";
    inp.name = P + "view-" + uid;
    inp.value = key;
    inp.checked = key === st.view;
    lab.appendChild(inp);
    H("span", "", lab, VIEWS[key].label);
    inp.addEventListener("change", () => { if (inp.checked) setView(key); });
    viewInputs[key] = inp;
  });

  /* ================= グラフ ================= */
  const legend = H("div", "legend", root);
  const chartWrap = H("div", "chart", root);
  const svg = S("svg", { class: P + "svg", role: "img" }, chartWrap);
  const clipId = P + "clip-" + uid;
  const gStatic = S("g", {}, svg);
  const gMark = S("g", {}, svg);

  /* ================= 時刻 ================= */
  const tRow = H("label", "row", root);
  H("span", "row-name", tRow, `時刻 <i>t</i>`);
  const tInput = document.createElement("input");
  tInput.type = "range";
  tInput.min = "0";
  tRow.appendChild(tInput);
  const tOut = H("span", "row-value row-value-wide math", tRow);

  const tBtnRow = H("div", "buttons", root);
  const playBtn = H("button", "btn btn-play", tBtnRow, "再生");
  playBtn.type = "button";
  playBtn.setAttribute("aria-pressed", "false");
  const timeGroup = H("span", "buttons-group", tBtnRow);
  timeGroup.setAttribute("role", "group");
  timeGroup.setAttribute("aria-label", "本文の例の時刻を選ぶ");
  H("span", "buttons-label", timeGroup, "本文の例の時刻：");
  TEXT_TIMES.forEach((tt) => {
    const b = H("button", "btn btn-num", timeGroup, tt === 0 ? "0" : tt.toFixed(2));
    b.type = "button";
    b.setAttribute("aria-label", "t = " + tt.toFixed(2) + " ℏ/g");
    b.addEventListener("click", () => {
      setPlaying(false);
      if (tt > VIEWS[st.view].tmax) return;
      st.t = tt;
      syncTime();
      updateTime();
    });
  });

  const readout = H("div", "readout", root);
  const rLine = H("div", "readout-main math", readout);
  const tauLine = H("div", "readout-sub", readout);

  /* ================= 密度行列と干渉縞 ================= */
  const panels = H("div", "panels", root);

  const mPanel = H("div", "panel panel-matrix", panels);
  H("div", "panel-title", mPanel,
    `系の縮約密度行列 <span class="${P}math">${hat("ρ")}<sub>S</sub>(<i>t</i>)</span>`);
  const mSvg = S("svg", {
    viewBox: "0 0 224 206", class: P + "msvg", role: "img",
  }, mPanel);
  H("div", "legend legend-center", mPanel,
    `<span class="${P}legend-item"><span class="${P}box ${P}box-diag"></span>対角成分</span>` +
    `<span class="${P}legend-item"><span class="${P}box ${P}box-off"></span>非対角成分</span>`);
  const mLine = H("div", "panel-line math", mPanel);
  H("div", "note", mPanel,
    `<span class="${P}math"><i>α</i> = <i>β</i> = 1/√2</span> の場合。正方形の面積が成分の大きさに比例する。` +
    `対角成分は 0.50 のまま変わらず、非対角成分だけが <span class="${P}math"><i>r</i>(<i>t</i>)</span> 倍になる。`);

  const fPanel = H("div", "panel panel-fringe", panels);
  H("div", "panel-title", fPanel,
    `干渉縞　<span class="${P}math">Pr(D0) = [1 + <i>r</i>(<i>t</i>) cos <i>φ</i>]/2</span>`);
  const fSvg = S("svg", { viewBox: "0 0 320 206", class: P + "fsvg", role: "img" }, fPanel);
  H("div", "legend legend-center", fPanel,
    `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-fringe"></span>時刻 <i>t</i> の縞</span>` +
    `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-fringe0"></span><span class="${P}math"><i>t</i> = 0</span> の縞</span>`);
  const fLine = H("div", "panel-line math", fPanel);
  H("div", "note", fPanel,
    `縞の中心の高さ 1/2 は変わらない。<span class="${P}math"><i>r</i>(<i>t</i>)</span> が負のときは、縞の山と谷が入れ替わる。`);

  /* ================= 注 ================= */
  const note = H("div", "note note-foot", root);

  /* ---------------------------------------------------------------
     密度行列の図（作りは fig_13_density_matrix.py と同じ）
     --------------------------------------------------------------- */
  const MX = 46, MY = 6, CELL = 84;
  const mCells = [];
  (function buildMatrix() {
    for (let i = 0; i < 2; i++) {
      for (let j = 0; j < 2; j++) {
        const x = MX + j * CELL, y = MY + i * CELL;
        S("rect", { x, y, width: CELL, height: CELL, class: P + "cell" }, mSvg);
        const sq = S("rect", { class: P + (i === j ? "sq-diag" : "sq-off") }, mSvg);
        const bg = S("rect", { class: P + "val-bg", rx: 2 }, mSvg);
        const tx = S("text", { x: x + CELL / 2, y: y + CELL / 2 + 5, class: P + "val", "text-anchor": "middle" }, mSvg);
        mCells.push({ i, j, x, y, sq, bg, tx });
      }
    }
    ["0", "1"].forEach((s, k) => {
      mathText(mSvg, { x: MX - 9, y: MY + k * CELL + CELL / 2 + 5, class: P + "ket", "text-anchor": "end" }, ["|" + s + "⟩"]);
      mathText(mSvg, { x: MX + k * CELL + CELL / 2, y: MY + 2 * CELL + 22, class: P + "ket", "text-anchor": "middle" }, ["⟨" + s + "|"]);
    });
  })();
  function drawMatrix(r) {
    const rho = reducedDensityMatrix(r);
    mCells.forEach((c) => {
      const v = rho[c.i][c.j];
      const side = Math.sqrt(Math.abs(v) / 0.5) * 0.9 * CELL; // 面積が |ρ_jk| に比例
      c.sq.setAttribute("x", (c.x + CELL / 2 - side / 2).toFixed(2));
      c.sq.setAttribute("y", (c.y + CELL / 2 - side / 2).toFixed(2));
      c.sq.setAttribute("width", side.toFixed(2));
      c.sq.setAttribute("height", side.toFixed(2));
      const s = fmtRho(v);
      c.tx.textContent = s;
      const wv = s.length * 8.2 + 8;
      // 正方形が数値より小さくなったら、数値を正方形の下へ出す（重なると正方形が見えないため）
      const below = side < wv + 6;
      const cy = below ? c.y + CELL / 2 + side / 2 + 13 : c.y + CELL / 2;
      c.tx.setAttribute("y", (cy + 5).toFixed(1));
      c.bg.setAttribute("x", (c.x + CELL / 2 - wv / 2).toFixed(1));
      c.bg.setAttribute("y", (cy - 10).toFixed(1));
      c.bg.setAttribute("width", wv.toFixed(1));
      c.bg.setAttribute("height", "20");
      c.bg.style.display = below ? "none" : "";
    });
    mSvg.setAttribute("aria-label",
      `系の縮約密度行列。対角成分は 0.50 と 0.50、非対角成分は ${fmtRho(0.5 * r)}。`);
    mLine.innerHTML =
      `<span class="${P}nowrap"><i>ρ</i><sub>01</sub> = <i>ρ</i><sub>10</sub> = <i>r</i>(<i>t</i>)/2 = ${fmtSmall(0.5 * r)}</span>`;
  }

  /* ---------------------------------------------------------------
     干渉縞の図（範囲と目盛りは fig_13_fringes.py と同じ）
     --------------------------------------------------------------- */
  const FG = { l: 44, r: 12, t: 8, b: 40, w: 320, h: 206 };
  FG.pw = FG.w - FG.l - FG.r;
  FG.ph = FG.h - FG.t - FG.b;
  const FX = (phi) => FG.l + (phi / (4 * Math.PI)) * FG.pw;
  const FY = (p) => FG.t + ((1.05 - p) / 1.05) * FG.ph;
  function fringePath(r) {
    let d = "";
    const n = 160;
    for (let i = 0; i <= n; i++) {
      const phi = (4 * Math.PI * i) / n;
      d += (i ? "L" : "M") + FX(phi).toFixed(1) + " " + FY(probD0(r, phi)).toFixed(1);
    }
    return d;
  }
  let fCurve = null;
  (function buildFringe() {
    [0, 0.5, 1].forEach((v) => {
      S("line", { x1: FG.l, y1: FY(v), x2: FG.l + FG.pw, y2: FY(v), class: P + (v === 0 ? "axis" : "grid") }, fSvg);
      const t = S("text", { x: FG.l - 6, y: FY(v) + 3.8, class: P + "tick", "text-anchor": "end" }, fSvg);
      t.textContent = v.toFixed(1);
    });
    ["0", "π", "2π", "3π", "4π"].forEach((s, k) => {
      const x = FX(k * Math.PI);
      if (k > 0) S("line", { x1: x, y1: FG.t, x2: x, y2: FG.t + FG.ph, class: P + "grid" }, fSvg);
      S("line", { x1: x, y1: FG.t + FG.ph, x2: x, y2: FG.t + FG.ph + 4, class: P + "axis" }, fSvg);
      const parts = k === 0 ? ["0"] : k === 1 ? [["π", "i"]] : [String(k), ["π", "i"]];
      mathText(fSvg, { x, y: FG.t + FG.ph + 17, class: P + "tick " + P + "tick-math", "text-anchor": "middle" }, parts);
    });
    S("line", { x1: FG.l, y1: FG.t, x2: FG.l, y2: FG.t + FG.ph, class: P + "axis" }, fSvg);
    mathText(fSvg, { x: FG.l + FG.pw / 2, y: FG.h - 5, class: P + "axis-label", "text-anchor": "middle" }, ["位相 ", ["φ", "i"]]);
    mathText(fSvg, {
      x: 0, y: 0, class: P + "axis-label", "text-anchor": "middle",
      transform: `translate(12 ${FG.t + FG.ph / 2}) rotate(-90)`,
    }, [["Pr(D0)", "m"]]);
    S("path", { d: fringePath(1), class: P + "fringe0" }, fSvg);
    fCurve = S("path", { class: P + "fringe" }, fSvg);
  })();
  function drawFringe(r) {
    fCurve.setAttribute("d", fringePath(r));
    const a = Math.abs(r);
    fSvg.setAttribute("aria-label",
      `D0 で検出される確率を位相 φ の関数として描いた干渉縞。明瞭度は ${fmt(a, 3)}。`);
    fLine.innerHTML =
      `<span class="${P}nowrap">最大 ${fmt((1 + a) / 2, 3)}、最小 ${fmt((1 - a) / 2, 3)}</span>` +
      `<span class="${P}nowrap">明瞭度 = |<i>r</i>(<i>t</i>)| = ${fmtSmall(a)}</span>`;
  }

  /* ---------------------------------------------------------------
     g_k の分布
     --------------------------------------------------------------- */
  function drawStrip() {
    const w = Math.max(240, Math.round(stripWrap.clientWidth || 600));
    const h = 44;
    const l = 14, r = 14, base = 24;
    const X = (v) => l + (v - 0.5) * (w - l - r);
    stripSvg.setAttribute("viewBox", `0 0 ${w} ${h}`);
    stripSvg.setAttribute("aria-label",
      `結合 g_k を g で割った値の分布。0.5 から 1.5 の範囲に ${st.N} 個ある。`);
    clear(stripSvg);
    S("line", { x1: X(0.5), y1: base, x2: X(1.5), y2: base, class: P + "axis" }, stripSvg);
    [0.5, 1, 1.5].forEach((v) => {
      S("line", { x1: X(v), y1: base, x2: X(v), y2: base + 4, class: P + "axis" }, stripSvg);
      const t = S("text", { x: X(v), y: base + 16, class: P + "tick", "text-anchor": "middle" }, stripSvg);
      t.textContent = v.toFixed(1);
    });
    g.forEach((gk) => {
      S("line", { x1: X(gk).toFixed(1), y1: 6, x2: X(gk).toFixed(1), y2: base - 1, class: P + "gtick" }, stripSvg);
    });
    mathText(stripSvg, { x: (X(1) + X(1.5)) / 2, y: base + 16, class: P + "tick " + P + "tick-math", "text-anchor": "middle" },
      [["g", "i"], ["k", "isub"], "/", ["g", "i"], `（${st.N} 個）`]);
  }

  /* ---------------------------------------------------------------
     |r(t)| のグラフ
     --------------------------------------------------------------- */
  let geo = null;
  function selColor() { return COLOR_OF[st.N] || "magenta"; }

  function drawChart() {
    const view = VIEWS[st.view];
    const w = Math.max(260, Math.round(chartWrap.clientWidth || 600));
    const h = Math.round(clamp(w * 0.5, 216, 320));
    const m = { l: view.log ? 50 : 44, r: 14, t: 24, b: 40 };
    const pw = w - m.l - m.r, ph = h - m.t - m.b;
    const X = (t) => m.l + (t / view.tmax) * pw;
    const Y = view.log
      ? (v) => {
        const lv = v > 1e-12 ? Math.log10(v) : -12;
        return m.t + ((LOG_TOP - lv) / (LOG_TOP - LOG_BOTTOM)) * ph;
      }
      : (v) => m.t + ((1.05 - v) / 1.05) * ph;
    geo = { w, h, m, pw, ph, X, Y, view };
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
    svg.setAttribute("aria-label",
      `デコヒーレンス因子の大きさ |r(t)| を時間 t の関数として描いたグラフ。N = ${st.N}。` +
      "グラフの上を押すかドラッグすると、時刻 t を選べる。");
    clear(gStatic);
    const gs = gStatic;

    const defs = S("defs", {}, gs);
    const cp = S("clipPath", { id: clipId }, defs);
    S("rect", { x: m.l, y: m.t - 2, width: pw + 2, height: ph + (view.log ? 2 : 3) }, cp);

    // 格子と目盛り
    const yTicks = view.log ? [0, -2, -4, -6] : [0, 0.5, 1];
    yTicks.forEach((v) => {
      const y = view.log ? Y(Math.pow(10, v)) : Y(v);
      const isBase = view.log ? v === LOG_BOTTOM : v === 0;
      if (!isBase) S("line", { x1: m.l, y1: y, x2: m.l + pw, y2: y, class: P + "grid" }, gs);
      S("line", { x1: m.l - 4, y1: y, x2: m.l, y2: y, class: P + "axis" }, gs);
      if (view.log) {
        mathText(gs, { x: m.l - 7, y: y + 4, class: P + "tick", "text-anchor": "end" },
          ["10", [(v === 0 ? "0" : "−" + -v), "sup"]]);
      } else {
        const t = S("text", { x: m.l - 7, y: y + 3.8, class: P + "tick", "text-anchor": "end" }, gs);
        t.textContent = v.toFixed(1);
      }
    });
    view.ticks.forEach((v) => {
      const x = X(v);
      if (v > 0) S("line", { x1: x, y1: m.t, x2: x, y2: m.t + ph, class: P + "grid" }, gs);
      S("line", { x1: x, y1: m.t + ph, x2: x, y2: m.t + ph + 4, class: P + "axis" }, gs);
      const t = S("text", { x, y: m.t + ph + 17, class: P + "tick", "text-anchor": "middle" }, gs);
      t.textContent = view.tmax > 2 ? String(v) : v.toFixed(1);
    });
    S("line", { x1: m.l, y1: m.t, x2: m.l, y2: m.t + ph, class: P + "axis" }, gs);
    S("line", { x1: m.l, y1: m.t + ph, x2: m.l + pw, y2: m.t + ph, class: P + "axis" }, gs);

    // 軸の名前
    mathText(gs, { x: m.l + pw / 2, y: h - 6, class: P + "axis-label", "text-anchor": "middle" },
      ["時間 ", ["t", "i"], "（単位 ", ["ℏ/", "m"], ["g", "i"], "）"]);
    mathText(gs, {
      x: 0, y: 0, class: P + "axis-label", "text-anchor": "middle",
      transform: `translate(12 ${m.t + ph / 2}) rotate(-90)`,
    }, [["|", "m"], ["r", "i"], ["(", "m"], ["t", "i"], [")|", "m"]].concat(view.log ? ["（対数目盛）"] : []));

    // 曲線
    const gc = S("g", { "clip-path": `url(#${clipId})` }, gs);
    const n = view.tmax > 2 ? clamp(Math.round(pw * 12), 3000, 8000) : clamp(Math.round(pw * 3), 600, 1600);
    const yFloor = m.t + ph + 30;
    function curve(fn, cls) {
      const parts = [];
      for (let i = 0; i <= n; i++) {
        const t = (view.tmax * i) / n;
        const y = Math.min(Y(Math.abs(fn(t))), yFloor);
        parts.push((i ? "L" : "M") + X(t).toFixed(1) + " " + y.toFixed(1));
      }
      return S("path", { d: parts.join(""), class: cls }, gc);
    }
    const isRef = COLOR_OF[st.N] != null;
    view.refs.forEach((nr) => {
      if (nr === st.N) return;
      const gr = couplings(nr, st.draw);
      curve((t) => decoherenceFactor(gr, t), `${P}curve ${P}c-${COLOR_OF[nr]}`);
    });
    if (st.view !== "short") {
      // すべて g_k = g の場合：r = cos^N(2gt/ℏ)
      curve((t) => Math.pow(Math.abs(Math.cos(2 * t)), st.N), `${P}curve ${P}c-violet`);
    }
    curve((t) => decoherenceFactor(g, t), `${P}curve ${P}curve-sel ${st.view === "short" ? "" : P + "curve-sel-long "}${P}c-${selColor()}`);
    const G = gammaRate(g);
    if (st.view === "short") {
      // 短時間の近似 exp(−Γ²t²)。静止図と同じ N = 100 の分と、選んでいる N の分。
      if (st.N !== 100) {
        const G100 = gammaRate(couplings(100, st.draw));
        curve((t) => Math.exp(-G100 * G100 * t * t), P + "gauss");
      }
      curve((t) => Math.exp(-G * G * t * t), P + "gauss");
      // τ_D = 1/Γ の位置
      const xt = X(1 / G);
      if (xt <= m.l + pw) {
        S("path", { d: `M${xt - 4} ${m.t - 8}L${xt + 4} ${m.t - 8}L${xt} ${m.t - 1}Z`, class: P + "tau-mark" }, gs);
        const right = xt > m.l + pw - 30;
        mathText(gs, {
          x: right ? xt - 7 : xt + 7, y: m.t - 5, class: P + "small", "text-anchor": right ? "end" : "start",
        }, [["τ", "i"], ["D", "sub"]]);
      }
    } else {
      // |r| の 2 乗平均の平方根 2^(−N/2)
      const typ = Math.pow(2, -st.N / 2);
      const y = Y(typ);
      if (y <= m.t + ph - 1) S("line", { x1: m.l, y1: y, x2: m.l + pw, y2: y, class: P + "typ" }, gs);
    }

    // 凡例
    const item = (sw, html) => `<span class="${P}legend-item"><span class="${P}swatch ${P}${sw}"></span><span>${html}</span></span>`;
    const nEq = (k) => `<span class="${P}math"><i>N</i> = ${k}</span>`;
    let lg = "";
    const shown = view.refs.slice();
    if (!isRef || shown.indexOf(st.N) < 0) shown.push(st.N);
    shown.sort((a, b) => a - b);
    shown.forEach((k) => {
      if (k === st.N) lg += item(`sw-${selColor()} ${P}sw-sel`, `${nEq(k)}（選択中）`);
      else lg += item(`sw-${COLOR_OF[k]}`, nEq(k));
    });
    if (st.view === "short") {
      lg += item("sw-gauss",
        `短時間の近似 <span class="${P}math"><i>e</i><sup>−Γ<sup>2</sup><i>t</i><sup>2</sup></sup></span>（${st.N === 100 ? nEq(100) : `<span class="${P}math"><i>N</i> = ${Math.min(st.N, 100)}, ${Math.max(st.N, 100)}</span>`}）`);
    } else {
      lg += item("sw-violet", `${nEq(st.N)}（すべて <span class="${P}math">${GK} = <i>g</i></span>）`);
      lg += item("sw-typ", `2 乗平均の平方根 <span class="${P}math">2<sup>−<i>N</i>/2</sup></span>（${nEq(st.N)}）`);
    }
    legend.innerHTML = lg;

    drawMark();
  }

  function drawMark() {
    if (!geo) return;
    clear(gMark);
    const { m, ph, pw, X, Y } = geo;
    const x = X(clamp(st.t, 0, geo.view.tmax));
    S("line", { x1: x, y1: m.t, x2: x, y2: m.t + ph, class: P + "cursor" }, gMark);
    const y = Y(Math.abs(decoherenceFactor(g, st.t)));
    if (y <= m.t + ph + 0.5) {
      S("circle", { cx: x, cy: y, r: 4.5, class: `${P}dot ${P}f-${selColor()}` }, gMark);
    }
    // 押せる範囲（グラフ全体）
    S("rect", { x: m.l, y: m.t, width: pw, height: ph, class: P + "hit" }, gMark);
  }

  /* ---------------------------------------------------------------
     更新
     --------------------------------------------------------------- */
  function updateTime() {
    const r = decoherenceFactor(g, st.t);
    tOut.innerHTML = `<i>t</i> = ${st.t.toFixed(st.view === "short" ? 3 : 2)} ℏ/<i>g</i>`;
    rLine.innerHTML =
      `<span class="${P}readout-item">デコヒーレンス因子 <i>r</i>(<i>t</i>) = ${fmtSmall(r)}</span>` +
      `<span class="${P}readout-item">明瞭度 |<i>r</i>(<i>t</i>)| = ${fmtSmall(Math.abs(r))}</span>`;
    drawMark();
    drawMatrix(r);
    drawFringe(r);
  }

  function updateEnv() {
    g = couplings(st.N, st.draw);
    nOut.innerHTML = `<i>N</i> = ${st.N}`;
    nInput.value = String(st.N);
    nBtns.forEach((b, k) => b.setAttribute("aria-pressed", REF_N[k] === st.N ? "true" : "false"));
    resetBtn.disabled = st.draw === 0;
    drawOut.textContent = st.draw === 0 ? "本文の図と同じ値" : `引き直した値（${st.draw} 回目）`;
    const G = gammaRate(g);
    const est = 1 / Math.sqrt(2 * st.N * MEAN_G2);
    tauLine.innerHTML =
      `<span class="${P}readout-item">デコヒーレンス時間 <span class="${P}math"><i>τ</i><sub>D</sub> = 1/Γ = ${fmt(1 / G, 3)} ℏ/<i>g</i></span>` +
      `（この ${GK} の組での値。<span class="${P}math">${GK}<sup>2</sup></span> の期待値 <span class="${P}math">(13/12)<i>g</i><sup>2</sup></span> を使う本文の見積もりでは ${fmt(est, 3)}）</span>` +
      `<span class="${P}readout-item">長い時間での <span class="${P}math">|<i>r</i>|</span> の 2 乗平均の平方根 <span class="${P}math">2<sup>−<i>N</i>/2</sup> = ${fmtSmall(Math.pow(2, -st.N / 2))}</span></span>`;
    drawStrip();
    drawChart();
    updateTime();
  }

  function syncTime() {
    const view = VIEWS[st.view];
    tInput.max = String(view.tmax);
    tInput.step = String(view.step);
    st.t = clamp(Math.round(st.t / view.step) * view.step, 0, view.tmax);
    tInput.value = String(st.t);
  }

  function setN(n) {
    st.N = clamp(Math.round(n), 1, N_MAX);
    updateEnv();
  }
  function setView(key) {
    setPlaying(false);
    st.view = key;
    Object.keys(viewInputs).forEach((k) => { viewInputs[k].checked = k === key; });
    syncTime();
    drawChart();
    updateTime();
  }

  nInput.addEventListener("input", () => setN(Number(nInput.value)));
  drawBtn.addEventListener("click", () => { st.draw += 1; updateEnv(); });
  resetBtn.addEventListener("click", () => { st.draw = 0; updateEnv(); });
  tInput.addEventListener("input", () => {
    setPlaying(false);
    st.t = Number(tInput.value);
    updateTime();
  });

  /* ---- 再生 ---- */
  let raf = 0, last = 0, hold = 0, tFloat = 0;
  function frame(now) {
    raf = 0;
    if (!st.playing) return;
    const view = VIEWS[st.view];
    const dt = clamp((now - last) / 1000, 0, 0.1);
    last = now;
    tFloat += (dt * view.tmax) / view.dur;
    hold += dt;
    // 動きを減らす設定では、0.5 秒ごとにまとめて表示を更新する
    if (!reducedMotion() || hold >= 0.5 || tFloat >= view.tmax) {
      hold = 0;
      st.t = Math.min(tFloat, view.tmax);
      tInput.value = String(st.t);
      updateTime();
    }
    if (tFloat >= view.tmax) { setPlaying(false); return; }
    raf = requestAnimationFrame(frame);
  }
  function setPlaying(v) {
    v = !!v;
    if (v === st.playing) return;
    st.playing = v;
    playBtn.textContent = v ? "停止" : "再生";
    playBtn.setAttribute("aria-pressed", v ? "true" : "false");
    if (v) {
      if (st.t >= VIEWS[st.view].tmax - 1e-9) st.t = 0; // 右端にいるときは最初から
      tFloat = st.t;
      hold = 0;
      last = performance.now();
      raf = requestAnimationFrame(frame);
    } else {
      if (raf) cancelAnimationFrame(raf);
      raf = 0;
      syncTime();
      updateTime();
    }
  }
  playBtn.addEventListener("click", () => setPlaying(!st.playing));
  document.addEventListener("visibilitychange", () => { if (document.hidden) setPlaying(false); });

  /* ---- グラフの上を押す・ドラッグすると時刻を選ぶ ---- */
  let dragging = null;
  function pickTime(ev) {
    const rc = svg.getBoundingClientRect();
    if (!rc.width) return;
    const x = ((ev.clientX - rc.left) / rc.width) * geo.w;
    const view = geo.view;
    const t = ((x - geo.m.l) / geo.pw) * view.tmax;
    st.t = clamp(Math.round(t / view.step) * view.step, 0, view.tmax);
    tInput.value = String(st.t);
    updateTime();
  }
  svg.addEventListener("pointerdown", (ev) => {
    if (!geo || (ev.button != null && ev.button > 0)) return;
    setPlaying(false);
    dragging = ev.pointerId;
    try { svg.setPointerCapture(ev.pointerId); } catch (e) { /* 古いブラウザ */ }
    pickTime(ev);
  });
  svg.addEventListener("pointermove", (ev) => { if (dragging === ev.pointerId) pickTime(ev); });
  const endDrag = (ev) => { if (dragging === ev.pointerId) dragging = null; };
  svg.addEventListener("pointerup", endDrag);
  svg.addEventListener("pointercancel", endDrag);

  /* ---- 注（本文の図との対応） ---- */
  (function writeNote() {
    const label = (id) => {
      const f = document.getElementById(id);
      const c = f && f.querySelector(".caption-label");
      return c ? c.textContent.trim() : "";
    };
    const a = label("fig:13-fringes"), b = label("fig:13-density-matrix");
    let s =
      `結合 ${GK} は、<i>g</i> の 0.5〜1.5 倍の一様乱数である。はじめは本文の図と同じ値を使っている。` +
      `「引き直す」を押すと、別の乱数の組に替わる。`;
    if (a && b) {
      s += `はじめの値で <span class="${P}math"><i>N</i> = 20</span> とし、時刻を 0, 0.08, 0.16, 0.40 にすると、${a}と${b}の状態になる。`;
    }
    note.innerHTML = s;
  })();

  /* ---- 幅が変わったら描き直す（文字の大きさを保つため、viewBox を画面の幅に合わせている） ---- */
  let lastW = 0;
  function onResize() {
    const w = Math.round(chartWrap.clientWidth);
    if (!w || w === lastW) return;
    lastW = w;
    drawStrip();
    drawChart();
  }
  if (typeof ResizeObserver !== "undefined") new ResizeObserver(onResize).observe(chartWrap);
  else window.addEventListener("resize", onResize);

  syncTime();
  updateEnv();
  lastW = Math.round(chartWrap.clientWidth);
}
