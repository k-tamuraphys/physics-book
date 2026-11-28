// 図 2.5：電子が 1 個ずつ到着して干渉縞ができる様子（第2章 sec:02-double-slit）。
//
// 静止図のスクリプト figures/src/fig_02_buildup.py と合わせた点
// - 到着位置 x の分布：I(x) ∝ cos²(πx/s)·exp(−(x/w)²)、s = 1.0（縞の間隔）、w = 4.0。
// - x は区間 (−8, 8) の一様乱数から棄却法で選ぶ。縦方向の位置は一様乱数。表示範囲は −7 から 7。
// - 到着数 N = 10, 100, 1,000, 10,000 の 4 コマ（同じ乱数列の先頭 N 個）を並べる。点は本文の文字色。
// 乱数の生成器は静止図（numpy）と違うので、個々の点の位置は静止図と同じではない。分布は同じである。
//
// 片方のスリットを閉じたとき、どちらのスリットを通ったかを検出するときの分布は ∝ exp(−(x/w)²)（縞のない包絡線）。
// これは |ψ1+ψ2|² = 4|ψ|²cos²(πx/s) に対する |ψ1|² と |ψ1|²+|ψ2|² にあたり、第4章の fig-04-double-slit と同じ関係である。
// 曲線の色も fig-04-double-slit に合わせた（青：両方が開いていて区別できない、橙：縞のない分布）。
import { htmlEl, makeRng, fmtInt, reducedMotion, createLoop, observeWidth } from "./ch02-common.js";

const P = "qi-double-slit-";
const S = 1.0;
const WENV = 4.0;
const XR = 8; // 乱数を引く範囲 (−XR, XR)
const XV = 7; // 表示する範囲 (−XV, XV)
const BIN = 0.1;
const NB = Math.round((2 * XV) / BIN);
const MAXN = 100000;
const SNAP = [10, 100, 1000, 10000];
const SEED = 1989;

const MODES = [
  {
    key: "both",
    label: "両方のスリットを開ける",
    note:
      "両方のスリットが開いていて、電子がどちらを通ったかを区別する手段がない。個々の電子の到着位置を前もって言い当てる方法は知られていないが、" +
      "到着点が増えると、その分布は干渉縞の強度分布（青い線）に近づいていく。",
  },
  {
    key: "one",
    label: "片方のスリットを閉じる",
    note:
      "片方のスリットを閉じると、縞は消え、なだらかな分布だけが残る。両方のスリットを開けたときにはほとんど電子が来なかった暗い縞の位置にも、電子が来る。" +
      "この計算では、どちらのスリットを閉じても分布は同じである。スリットを通り抜ける電子の数は減るが、ここでは到着した電子の数 N をそろえて分布の形を比べている。",
  },
  {
    key: "which",
    label: "両方開けたまま、どちらのスリットを通ったかを検出する",
    note:
      "両方のスリットを開けたまま、各電子がどちらのスリットを通ったかを区別できるようにすると、縞は消える。" +
      "分布は、片方ずつ開けたときの分布を足したものになる。",
  },
];

function density(key, x) {
  const env = Math.exp(-(x / WENV) * (x / WENV));
  if (key !== "both") return env;
  const c = Math.cos((Math.PI * x) / S);
  return c * c * env;
}
/** (−XR, XR) での積分（台形公式）。確率分布の規格化に使う。 */
function integral(key) {
  const n = 16000;
  const h = (2 * XR) / n;
  let s = 0.5 * (density(key, -XR) + density(key, XR));
  for (let i = 1; i < n; i++) s += density(key, -XR + i * h);
  return s * h;
}

function makeSampler(key, seed) {
  const rng = makeRng(seed);
  const xs = new Float32Array(MAXN);
  let n = 0;
  return {
    xs,
    ensure(m) {
      const target = Math.min(m, MAXN);
      while (n < target) {
        const x = -XR + 2 * XR * rng();
        const u = rng();
        if (u < density(key, x)) xs[n++] = x;
      }
    },
  };
}

// 到着数が増えるにつれて点を小さくする。段階の境目（TIER_MAX）を越えたときだけ全体を描き直す。
const TIER_MAX = [30, 300, 3000, 10000, 30000, MAXN];
const TIER_R = [2.6, 2.0, 1.3, 0.95, 0.75, 0.6];
function tierOf(n) {
  let t = 0;
  while (t < TIER_MAX.length - 1 && n > TIER_MAX[t]) t++;
  return t;
}

export function mount(container, ctx) {
  if (ctx.staticImg) ctx.staticImg.hidden = true;
  const root = htmlEl("div", { class: "qi-double-slit" }, container);

  // ---- 状態 ----
  const samplers = MODES.map(function (m, i) {
    return { sampler: makeSampler(m.key, SEED + i), Z: integral(m.key) };
  });
  const ys = new Float32Array(MAXN);
  let nY = 0;
  const rngY = makeRng(SEED + 100);
  function ensure(m) {
    samplers[modeIdx].sampler.ensure(m);
    while (nY < Math.min(m, MAXN)) ys[nY++] = rngY();
  }
  const TH_MAX = BIN / samplers[0].Z; // 両方開けたときの、区間あたりの確率の最大値（縦軸の基準）

  let modeIdx = 0;
  let N = 0;
  let running = false;
  let acc = 0;
  let hold = 0;
  let tier = 0;
  const counts = new Int32Array(NB);
  let maxCount = 0;
  let highlights = [];
  let W = 0;
  let screenH = 150;
  const HIST_H = 112;
  let thumbW = 60;
  let thumbH = 60;
  let colors = {};

  /** 段階 t の点の半径。幅の狭い画面では小さくする。 */
  function radiusOf(t) {
    const wf = Math.max(0.62, Math.min(1, W / 600));
    return Math.max(0.4, TIER_R[t] * wf);
  }
  /**
   * 点の不透明度。n 個の点を幅 w・高さ h の領域に描いたとき、いちばん混む場所（両方のスリットを開けたときの中央の明るい縞）で
   * 点が何重に重なるかを見積もり、重なっても塗りつぶされないように薄くする。重なりが少ないうちは不透明のままにする。
   */
  function dotAlpha(n, r, w, h) {
    const layers = (n * 4 * r * r * ((2 * XV) / w)) / (samplers[0].Z * h);
    if (layers <= 1.3) return 1;
    return Math.max(0.12, 1 - Math.pow(0.08, 1 / layers));
  }

  // ---- 設定 ----
  const fs = htmlEl("fieldset", { class: P + "modes" }, root);
  htmlEl("legend", { text: "スリットの状態" }, fs);
  const radioName = P + "mode-" + Math.random().toString(36).slice(2, 8);
  MODES.forEach(function (m, i) {
    const lab = htmlEl("label", { class: P + "mode" }, fs);
    const inp = htmlEl("input", { type: "radio", name: radioName, value: m.key }, lab);
    if (i === modeIdx) inp.checked = true;
    htmlEl("span", { text: m.label }, lab);
    inp.addEventListener("change", function () {
      if (!inp.checked) return;
      modeIdx = i;
      setN(N);
      drawThumbs();
      renderNote();
    });
  });

  // ---- 4 コマ（静止図と同じ内容） ----
  const stage = htmlEl("div", { class: P + "stage" }, root);
  const thumbsBox = htmlEl("div", { class: P + "thumbs" }, stage);
  const thumbs = SNAP.map(function (n) {
    const b = htmlEl(
      "button",
      { type: "button", class: P + "thumb", "aria-label": "N = " + fmtInt(n) + " のときのスクリーンを下に表示する" },
      thumbsBox
    );
    const cap = htmlEl("span", { class: P + "thumb-cap" }, b);
    htmlEl("i", { class: P + "var", text: "N" }, cap);
    cap.appendChild(document.createTextNode(" = " + fmtInt(n)));
    const cv = htmlEl("canvas", { class: P + "thumb-canvas", "aria-hidden": "true" }, b);
    b.addEventListener("click", function () {
      setRunning(false);
      setN(n);
    });
    return { n, cv };
  });
  htmlEl(
    "p",
    {
      class: P + "hint",
      text: "上の 4 コマは、到着した電子の数 N が 10、100、1,000、10,000 のときのスクリーンである。コマを選ぶと、下のスクリーンがその個数になる。",
    },
    stage
  );

  // ---- スクリーン ----
  const status = htmlEl("p", { class: P + "status" }, stage);
  const screenBox = htmlEl("div", { class: P + "screen" }, stage);
  const screen = htmlEl("canvas", { class: P + "screen-canvas", role: "img" }, screenBox);
  const overlay = htmlEl("canvas", { class: P + "overlay", "aria-hidden": "true" }, screenBox);
  const hist = htmlEl("canvas", { class: P + "hist", role: "img" }, stage);
  htmlEl("p", { class: P + "xlabel", text: "スクリーン上の位置（横方向）" }, stage);
  const legend = htmlEl("p", { class: P + "legend" }, stage);
  htmlEl("span", { class: P + "key-bar", "aria-hidden": "true" }, legend);
  legend.appendChild(document.createTextNode("到着した電子の割合（縞の間隔の 1/10 の幅ごとに数えた）　"));
  const key2 = htmlEl("span", { class: P + "key" }, legend);
  const keyLine = htmlEl("span", { class: P + "key-line", "aria-hidden": "true" }, key2);
  const keyText = document.createTextNode("");
  key2.appendChild(keyText);

  // ---- 操作 ----
  const bar = htmlEl("div", { class: P + "send" }, root);
  const btnRun = htmlEl("button", { type: "button", class: P + "btn " + P + "btn-run", "aria-pressed": "false", text: "開始" }, bar);
  const btnOne = htmlEl("button", { type: "button", class: P + "btn", text: "電子を 1 個送る" }, bar);
  const btnBatch = htmlEl("button", { type: "button", class: P + "btn", text: "100 個送る" }, bar);
  const speedLabel = htmlEl("label", { class: P + "speed" }, bar);
  htmlEl("span", { text: "速さ" }, speedLabel);
  const speed = htmlEl("select", null, speedLabel);
  const RATES = [10, 100, 1000, 10000];
  RATES.forEach(function (r, i) {
    htmlEl("option", { value: i, text: "毎秒 " + fmtInt(r) + " 個" }, speed);
  });
  speed.value = "1";
  const btnReset = htmlEl("button", { type: "button", class: P + "btn", text: "リセット" }, bar);

  const note = htmlEl("p", { class: P + "note" }, root);
  htmlEl(
    "p",
    {
      class: P + "hint",
      text:
        "これは計算機によるシミュレーションで、実験の写真ではない。到着位置は乱数で決めている。" +
        "スリットの状態を切り替えると、その状態で同じ個数の電子が到着したときの様子を表示する。",
    },
    root
  );

  // ---- 描画 ----
  function readColors() {
    const cs = getComputedStyle(root);
    function v(name, fallback) {
      const s = cs.getPropertyValue(name).trim();
      return s || fallback;
    }
    colors = {
      dot: v("--text", "#23221f"),
      blue: v("--qi-blue", "#2a78d6"),
      orange: v("--qi-orange", "#eb6834"),
      bar: v("--qi-bar", "#b9b7b0"),
      axis: v("--border-strong", "#c9c6bd"),
    };
  }
  function fit(cv, w, h) {
    const dpr = Math.max(1, Math.min(3, window.devicePixelRatio || 1));
    cv.width = Math.round(w * dpr);
    cv.height = Math.round(h * dpr);
    cv.style.width = w + "px";
    cv.style.height = h + "px";
    const c = cv.getContext("2d");
    c.setTransform(dpr, 0, 0, dpr, 0, 0);
    return c;
  }
  function g(cv) {
    return cv.getContext("2d");
  }
  function drawDots(c, from, to, w, h, r, alpha) {
    const xs = samplers[modeIdx].sampler.xs;
    c.fillStyle = colors.dot;
    c.globalAlpha = alpha;
    const m = r + 1;
    if (r < 1) {
      const d = 2 * r;
      for (let i = from; i < to; i++) {
        const x = xs[i];
        if (x <= -XV || x >= XV) continue;
        c.fillRect(((x + XV) / (2 * XV)) * w - r, m + ys[i] * (h - 2 * m) - r, d, d);
      }
    } else {
      // 半透明のときは、重なった点が濃くなるように 1 個ずつ塗る
      const each = alpha < 1;
      if (!each) c.beginPath();
      for (let i = from; i < to; i++) {
        const x = xs[i];
        if (x <= -XV || x >= XV) continue;
        const px = ((x + XV) / (2 * XV)) * w;
        const py = m + ys[i] * (h - 2 * m);
        if (each) c.beginPath();
        c.moveTo(px + r, py);
        c.arc(px, py, r, 0, 6.2832);
        if (each) c.fill();
      }
      if (!each) c.fill();
    }
    c.globalAlpha = 1;
  }
  function drawScreen() {
    const c = g(screen);
    c.clearRect(0, 0, W, screenH);
    tier = tierOf(N);
    const r = radiusOf(tier);
    drawDots(c, 0, N, W, screenH, r, dotAlpha(TIER_MAX[tier], r, W, screenH));
  }
  function drawThumbs() {
    ensure(SNAP[SNAP.length - 1]);
    const R = [2.0, 1.4, 0.8, 0.5];
    thumbs.forEach(function (t, k) {
      const c = g(t.cv);
      c.clearRect(0, 0, thumbW, thumbH);
      drawDots(c, 0, t.n, thumbW, thumbH, R[k], dotAlpha(t.n, R[k], thumbW, thumbH));
    });
  }
  function drawHist() {
    const c = g(hist);
    const h = HIST_H;
    c.clearRect(0, 0, W, h);
    const base = h - 1.5;
    const plotH = h - 10;
    const frMax = N > 0 ? maxCount / N : 0;
    const ymax = Math.max(1.25 * TH_MAX, frMax);
    const bw = W / NB;
    // 到着した電子の割合
    if (N > 0) {
      c.fillStyle = colors.bar;
      for (let b = 0; b < NB; b++) {
        if (!counts[b]) continue;
        const hh = (counts[b] / N / ymax) * plotH;
        c.fillRect(b * bw, base - hh, bw, hh);
      }
    }
    // 基線
    c.strokeStyle = colors.axis;
    c.lineWidth = 1;
    c.beginPath();
    c.moveTo(0, base + 0.5);
    c.lineTo(W, base + 0.5);
    c.stroke();
    // 理論の確率分布
    const key = MODES[modeIdx].key;
    const Z = samplers[modeIdx].Z;
    c.strokeStyle = key === "both" ? colors.blue : colors.orange;
    c.lineWidth = 2;
    c.lineJoin = "round";
    c.beginPath();
    const steps = Math.max(200, Math.round(W * 2));
    for (let i = 0; i <= steps; i++) {
      const x = -XV + (2 * XV * i) / steps;
      const y = base - ((density(key, x) * BIN) / Z / ymax) * plotH;
      const px = (i / steps) * W;
      if (i === 0) c.moveTo(px, y);
      else c.lineTo(px, y);
    }
    c.stroke();
  }
  function drawOverlay() {
    const c = g(overlay);
    c.clearRect(0, 0, W, screenH);
    if (!highlights.length) return;
    const xs = samplers[modeIdx].sampler.xs;
    const r = radiusOf(tier);
    const m = r + 1;
    c.strokeStyle = colors.orange;
    c.lineWidth = 1.5;
    for (const hl of highlights) {
      const x = xs[hl.i];
      if (x <= -XV || x >= XV) continue;
      c.globalAlpha = Math.max(0, 1 - hl.age / 0.6);
      c.beginPath();
      c.arc(((x + XV) / (2 * XV)) * W, m + ys[hl.i] * (screenH - 2 * m), 6, 0, 6.2832);
      c.stroke();
    }
    c.globalAlpha = 1;
  }

  function renderStatus() {
    status.textContent = "";
    status.appendChild(document.createTextNode("スクリーンに到着した電子の数　"));
    const nv = htmlEl("span", { class: P + "nowrap" }, status);
    htmlEl("i", { class: P + "var", text: "N" }, nv);
    nv.appendChild(document.createTextNode(" = " + fmtInt(N)));
    if (N >= MAXN) htmlEl("span", { class: P + "status-sub", text: "（ここで止まる。リセットすると最初から送り直せる）" }, status);
    screen.setAttribute(
      "aria-label",
      "スクリーン。" + MODES[modeIdx].label + "。到着した電子 " + fmtInt(N) + " 個の到着点を表示している。"
    );
    hist.setAttribute(
      "aria-label",
      "到着した電子の位置ごとの割合と、理論の確率分布（" + (modeIdx === 0 ? "等間隔の縞がある" : "縞のないなだらかな山") + "）。"
    );
  }
  function renderNote() {
    note.textContent = MODES[modeIdx].note;
    keyLine.className = P + "key-line " + P + (modeIdx === 0 ? "key-blue" : "key-orange");
    keyText.nodeValue = modeIdx === 0 ? "理論の確率分布（干渉縞がある）" : "理論の確率分布（縞がない）";
  }

  function recount() {
    counts.fill(0);
    maxCount = 0;
    addCounts(0, N);
  }
  function addCounts(from, to) {
    const xs = samplers[modeIdx].sampler.xs;
    for (let i = from; i < to; i++) {
      const b = Math.floor((xs[i] + XV) / BIN);
      if (b < 0 || b >= NB) continue;
      const cnt = ++counts[b];
      if (cnt > maxCount) maxCount = cnt;
    }
  }

  /** 到着数を n にして、すべて描き直す */
  function setN(n) {
    N = Math.max(0, Math.min(MAXN, n));
    ensure(N);
    highlights = [];
    recount();
    drawScreen();
    drawOverlay();
    drawHist();
    renderStatus();
  }
  /** k 個の電子を到着させる */
  function advance(k, mark) {
    const to = Math.min(MAXN, N + k);
    if (to === N) return;
    ensure(to);
    addCounts(N, to);
    if (tierOf(to) !== tier) {
      N = to;
      drawScreen();
    } else {
      const r = radiusOf(tier);
      drawDots(g(screen), N, to, W, screenH, r, dotAlpha(TIER_MAX[tier], r, W, screenH));
      N = to;
    }
    if (mark) for (let i = Math.max(to - 3, to - k); i < to; i++) highlights.push({ i, age: 0 });
    drawHist();
    renderStatus();
    if (N >= MAXN) setRunning(false);
  }

  const loop = createLoop(root, function (dt) {
    if (running) {
      const reduced = reducedMotion();
      acc += dt * RATES[Number(speed.value)];
      hold += dt;
      // 動きを減らす設定では、0.5 秒ごとにまとめて表示を更新する
      if (!reduced || hold >= 0.5) {
        hold = 0;
        const k = Math.floor(acc);
        acc -= k;
        if (k > 0) advance(k, !reduced && k <= 3);
      }
    }
    if (highlights.length) {
      for (const hl of highlights) hl.age += dt;
      highlights = highlights.filter(function (hl) {
        return hl.age < 0.6;
      });
      drawOverlay();
    }
    loop.setWanted(running || highlights.length > 0);
  });

  function setRunning(v) {
    running = v && N < MAXN;
    acc = running ? 1 : 0;
    hold = 1;
    btnRun.setAttribute("aria-pressed", running ? "true" : "false");
    btnRun.textContent = running ? "一時停止" : "開始";
    loop.setWanted(running || highlights.length > 0);
  }
  btnRun.addEventListener("click", function () {
    setRunning(!running);
  });
  btnOne.addEventListener("click", function () {
    advance(1, !reducedMotion());
    loop.setWanted(true);
  });
  btnBatch.addEventListener("click", function () {
    advance(100, false);
  });
  btnReset.addEventListener("click", function () {
    setRunning(false);
    setN(0);
  });

  function resize(w) {
    W = Math.max(240, Math.min(680, w));
    screenH = Math.round(Math.max(120, Math.min(200, W * 0.34)));
    const gap = 6;
    thumbW = Math.floor((W - 3 * gap) / 4) - 2;
    thumbH = Math.round(Math.max(56, Math.min(110, thumbW * 0.9)));
    stage.style.maxWidth = W + "px";
    fit(screen, W, screenH);
    fit(overlay, W, screenH);
    fit(hist, W, HIST_H);
    thumbs.forEach(function (t) {
      fit(t.cv, thumbW, thumbH);
    });
    screenBox.style.height = screenH + "px";
    redrawAll();
  }
  function redrawAll() {
    readColors();
    ensure(N);
    drawThumbs();
    drawScreen();
    drawOverlay();
    drawHist();
    renderStatus();
  }

  renderNote();
  observeWidth(root, function () {
    // root の内側の幅（パディングを除く）に合わせる
    const cs = getComputedStyle(root);
    const inner = root.clientWidth - parseFloat(cs.paddingLeft || "0") - parseFloat(cs.paddingRight || "0");
    resize(Math.floor(inner));
  });
  if (!W) resize(320);
  if (ctx.onThemeChange) ctx.onThemeChange(redrawAll);
}
