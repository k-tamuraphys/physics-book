// ブロッホ球（図 fig:03-bloch と図 fig:05-bloch-ball で使う）。
//
// 図によって 2 つのモードに分かれる。
//   - 第3章（fig:03-bloch）：純粋状態 |↑n⟩ = cos(θ/2)|0⟩ + e^{iφ} sin(θ/2)|1⟩ を球面上で動かす。
//     静止図 figures/src/fig_03_bloch.py と同じ正射影（視点の方位角 28°、仰角 18°）、同じ初期状態（θ=50°, φ=100°）。
//   - 第5章（fig:05-bloch-ball）：x–z 面の断面。ブロッホベクトル r（|r| ≤ 1）と測定方向 n を動かす。
//     静止図 figures/src/fig_05_bloch_ball.py と同じ初期状態（r = (0.45, 0, 0.35)、n は z 軸から 30°）。
//
// 記号は本文に合わせる。第3章では状態が n、測定方向が m（式 eq:03-cos2）。
// 第5章では状態が r、測定方向が n（式 eq:05-bloch-prob）。
// スタイルは同名の bloch-sphere.css（ビルドが自動で読み込む）。

const NS = "http://www.w3.org/2000/svg";
const P = "qi-bloch-sphere-";
const DEG = Math.PI / 180;
// 分数 1/2（縦に積んで書く）
const HALF = `<span class="${P}frac"><span>1</span><span>2</span></span>`;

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

// 数値の表示。負号は U+2212、「−0.000」は出さない。
function fmt(x, d = 3) {
  const eps = 0.5 * Math.pow(10, -d);
  if (Math.abs(x) < eps) x = 0;
  return x.toFixed(d).replace("-", "−");
}

// 複素数 re + i·im の表示（係数として使うので、2 項あるときは括弧で囲む）
function fmtComplex(re, im, d = 3) {
  const eps = 0.5 * Math.pow(10, -d);
  const zr = Math.abs(re) < eps, zi = Math.abs(im) < eps;
  if (zi) return fmt(re, d);
  if (zr) return fmt(im, d) + "<i>i</i>";
  return "(" + fmt(re, d) + (im < 0 ? " − " : " + ") + fmt(Math.abs(im), d) + "<i>i</i>)";
}

// SVG の <text> に、斜体・太字・下付きを混ぜた短い式を書く。
// parts の要素は文字列（立体）か [文字列, 種類]。種類は "i"（斜体）, "b"（太字）, "sub", "isub", "bsub"。
function mathText(parent, x, y, parts, attrs) {
  const t = S("text", Object.assign({ x, y, class: P + "math" }, attrs || {}), parent);
  let shifted = false;
  for (const p of parts) {
    const str = typeof p === "string" ? p : p[0];
    const kind = typeof p === "string" ? "" : p[1];
    const ts = S("tspan", {}, t);
    ts.textContent = str;
    const sub = kind.indexOf("sub") >= 0;
    if (kind === "i" || kind === "isub") ts.setAttribute("class", P + "mi");
    if (kind === "b" || kind === "bsub") ts.setAttribute("class", P + "mb");
    if (sub) {
      ts.setAttribute("font-size", "76%");
      ts.setAttribute("dy", "3.2");
      shifted = true;
    } else if (shifted) {
      ts.setAttribute("dy", "-3.2");
      shifted = false;
    }
  }
  return t;
}

// 「名前 [スライダー] 値」の 1 行を作る。<label> で包むので、名前がスライダーのラベルになる。
function sliderRow(parent, nameHtml, min, max, step, value) {
  const row = H("label", "row", parent);
  H("span", "row-name math", row, nameHtml);
  const input = document.createElement("input");
  input.type = "range";
  input.min = String(min);
  input.max = String(max);
  input.step = String(step);
  input.value = String(value);
  row.appendChild(input);
  const out = H("span", "row-value", row);
  return { row, input, out };
}

// 確率の棒（幅が Pr(+1) に比例する）
function meter(parent) {
  const track = H("span", "meter", parent);
  const fill = H("span", "meter-fill", track);
  return (p) => { fill.style.width = (100 * Math.max(0, Math.min(1, p))).toFixed(1) + "%"; };
}

// ポインタの位置を SVG の座標（viewBox の単位）に直す
function svgPoint(svg, ev, vbW, vbH) {
  const r = svg.getBoundingClientRect();
  return { x: ((ev.clientX - r.left) / r.width) * vbW, y: ((ev.clientY - r.top) / r.height) * vbH };
}

// タッチでつまむための透明な円。ここから始めたドラッグでは、ページをスクロールさせない。
function grabHandle(parent, r) {
  const c = S("circle", { r, class: P + "handle" }, parent);
  c.addEventListener("touchstart", (ev) => ev.preventDefault(), { passive: false });
  return c;
}

const KET = {
  up_n: "|↑<sub><b>n</b></sub>⟩",
};

export function mount(container, ctx) {
  const fig = ctx.figure;
  const id = (fig && fig.id) || "";
  const src = (ctx.staticImg && ctx.staticImg.getAttribute("src")) || "";
  const ball = /bloch-ball/.test(id) || /bloch-ball/.test(src) || /^fig:05-/.test(id);
  if (ctx.staticImg) ctx.staticImg.hidden = true;
  const root = H("div", ball ? "root ball" : "root sphere", container);
  root.classList.add("qi-bloch-sphere");
  if (ball) mountBall(root);
  else mountSphere(root);
}

/* ====================================================================== 第3章：純粋状態 */

const VIEW0 = { az: 28, el: 18 }; // 静止図と同じ視点

function mountSphere(root) {
  const W = 380, HH = 336, CX = 190, CY = 172, R = 112;
  const st = { th: 50, ph: 100, mOn: false, mth: 95, mph: 100, az: VIEW0.az, el: VIEW0.el };

  const top = H("div", "top", root);
  const svgWrap = H("div", "svgwrap", top);
  const svg = S("svg", {
    viewBox: `0 0 ${W} ${HH}`, role: "img", class: P + "svg",
    "aria-label": "ブロッホ球。状態を表す青い矢印の先をドラッグすると状態が動き、それ以外の場所をドラッグすると視点が回る。",
  }, svgWrap);
  const scene = S("g", {}, svg);
  const hState = grabHandle(svg, 20);
  const hMeas = grabHandle(svg, 16);

  /* ---- 表示欄 ---- */
  const info = H("div", "info", top);
  const stateBox = H("div", "block", info);
  H("div", "block-title", stateBox, "状態ベクトル");
  H("div", "line math", stateBox,
    `${KET.up_n} = cos(<i>θ</i>/2) |0⟩ + <i>e</i><sup><i>iφ</i></sup> sin(<i>θ</i>/2) |1⟩`);
  const ampLine = H("div", "line math num", stateBox);
  H("div", "block-title", stateBox, "球面上の点");
  const nLine = H("div", "line math num", stateBox);

  const probBox = H("div", "block", info);
  H("div", "block-title", probBox, "方向 <span class=\"" + P + "math\"><b>m</b></span> のスピンの測定");
  H("div", "line math", probBox, "Pr(±1) = (1 ± <b>n</b>·<b>m</b>)/2");
  const table = H("table", "table", probBox);
  const thead = H("thead", "", table);
  thead.innerHTML =
    `<tr><th scope="col">測定方向 <span class="${P}math"><b>m</b></span></th>` +
    `<th scope="col"><span class="${P}math"><b>n</b>·<b>m</b></span></th>` +
    `<th scope="col" colspan="2">Pr(+1)</th><th scope="col">Pr(−1)</th></tr>`;
  const tbody = H("tbody", "", table);
  const rows = [
    { name: `<i>z</i> 方向`, dir: () => [0, 0, 1] },
    { name: `<i>x</i> 方向`, dir: () => [1, 0, 0] },
    { name: `<i>y</i> 方向`, dir: () => [0, 1, 0] },
    { name: `選んだ <b>m</b>`, dir: () => unit(st.mth, st.mph), free: true },
  ].map((r) => {
    const tr = H("tr", r.free ? "free" : "", tbody);
    H("th", "math", tr, r.name).setAttribute("scope", "row");
    const dot = H("td", "num", tr);
    const p = H("td", "num", tr);
    const bar = H("td", "barcell", tr);
    const set = meter(bar);
    const q = H("td", "num", tr);
    return Object.assign(r, { tr, dot, p, q, set });
  });
  const angleLine = H("div", "note math", probBox);

  /* ---- 操作部 ---- */
  const controls = H("div", "controls", root);
  const sTh = sliderRow(controls, "状態の極角 <i>θ</i>", 0, 180, 1, st.th);
  const sPh = sliderRow(controls, "状態の方位角 <i>φ</i>", 0, 359, 1, st.ph);

  const presetRow = H("div", "buttons", controls);
  H("span", "buttons-label", presetRow, "特別な状態：");
  [["|0⟩", 0, 0], ["|1⟩", 180, 0], ["|+⟩", 90, 0], ["|−⟩", 90, 180], ["|+<i>i</i>⟩", 90, 90], ["|−<i>i</i>⟩", 90, 270]]
    .forEach(([label, th, ph]) => {
      const b = H("button", "btn math", presetRow, label);
      b.type = "button";
      b.addEventListener("click", () => { st.th = th; st.ph = ph; syncInputs(); update(); });
    });

  const mToggle = H("label", "check", controls);
  const mBox = document.createElement("input");
  mBox.type = "checkbox";
  mToggle.appendChild(mBox);
  H("span", "math-inline", mToggle, `<i>x</i>, <i>y</i>, <i>z</i> 以外の測定方向 <b>m</b> を選ぶ`);
  const mRows = H("div", "subrows", controls);
  const sMth = sliderRow(mRows, "<b>m</b> の極角", 0, 180, 1, st.mth);
  const sMph = sliderRow(mRows, "<b>m</b> の方位角", 0, 359, 1, st.mph);

  const sAz = sliderRow(controls, "視点の回転", -180, 180, 1, st.az);
  const viewRow = H("div", "buttons", controls);
  const resetView = H("button", "btn", viewRow, "視点を戻す");
  resetView.type = "button";
  H("span", "hint", viewRow, "青い矢印の先をドラッグすると状態が動く。球のほかの場所をドラッグすると視点が回る。");

  function syncInputs() {
    sTh.input.value = String(Math.round(st.th));
    sPh.input.value = String(Math.round(st.ph) % 360);
    sMth.input.value = String(Math.round(st.mth));
    sMph.input.value = String(Math.round(st.mph) % 360);
    sAz.input.value = String(Math.round(st.az));
    mBox.checked = st.mOn;
  }

  sTh.input.addEventListener("input", () => { st.th = Number(sTh.input.value); update(); });
  sPh.input.addEventListener("input", () => { st.ph = Number(sPh.input.value); update(); });
  sMth.input.addEventListener("input", () => { st.mth = Number(sMth.input.value); update(); });
  sMph.input.addEventListener("input", () => { st.mph = Number(sMph.input.value); update(); });
  sAz.input.addEventListener("input", () => { st.az = Number(sAz.input.value); update(); });
  mBox.addEventListener("change", () => { st.mOn = mBox.checked; update(); });
  resetView.addEventListener("click", () => { st.az = VIEW0.az; st.el = VIEW0.el; syncInputs(); update(); });

  /* ---- 幾何 ---- */
  let B = null;
  function setBasis() {
    const az = st.az * DEG, el = st.el * DEG;
    B = {
      r: [-Math.sin(az), Math.cos(az), 0],
      u: [-Math.sin(el) * Math.cos(az), -Math.sin(el) * Math.sin(az), Math.cos(el)],
      v: [Math.cos(el) * Math.cos(az), Math.cos(el) * Math.sin(az), Math.sin(el)],
    };
  }
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const proj = (p) => ({ x: CX + R * dot(p, B.r), y: CY - R * dot(p, B.u), d: dot(p, B.v) });

  // 点列を、手前（実線）と奥（破線）の折れ線に分ける
  function splitCurve(pts) {
    let front = "", back = "";
    let prev = null;
    for (let k = 0; k < pts.length; k++) {
      const q = proj(pts[k]);
      const vis = q.d >= -1e-9;
      const seg = `${q.x.toFixed(2)} ${q.y.toFixed(2)}`;
      if (prev === null || prev.vis !== vis) {
        // 切り替わりの点は両方の折れ線に入れて、線がつながって見えるようにする
        if (prev !== null) { if (prev.vis) front += "L" + seg; else back += "L" + seg; }
        if (vis) front += "M" + seg; else back += "M" + seg;
      } else if (vis) front += "L" + seg;
      else back += "L" + seg;
      prev = { vis };
    }
    return { front, back };
  }
  function polyline(pts) {
    return pts.map((p, k) => { const q = proj(p); return (k ? "L" : "M") + q.x.toFixed(2) + " " + q.y.toFixed(2); }).join("");
  }
  function arrowHead(g, from, to, size, cls) {
    const dx = to.x - from.x, dy = to.y - from.y, len = Math.hypot(dx, dy);
    if (len < 1.5) return;
    const ux = dx / len, uy = dy / len;
    const bx = to.x - ux * size, by = to.y - uy * size, w = size * 0.42;
    S("path", { d: `M${to.x} ${to.y}L${bx - uy * w} ${by + ux * w}L${bx + uy * w} ${by - ux * w}Z`, class: cls }, g);
  }

  const special = [
    { v: [0, 0, 1], parts: ["|0⟩ = |↑", ["z", "isub"], "⟩"], pole: true },
    { v: [0, 0, -1], parts: ["|1⟩ = |↓", ["z", "isub"], "⟩"], pole: true },
    { v: [1, 0, 0], parts: ["|+⟩"] },
    { v: [-1, 0, 0], parts: ["|−⟩"] },
    { v: [0, 1, 0], parts: ["|+", ["i", "i"], "⟩"] },
    { v: [0, -1, 0], parts: ["|−", ["i", "i"], "⟩"] },
  ];

  function draw() {
    setBasis();
    while (scene.firstChild) scene.removeChild(scene.firstChild);
    const g = scene;
    const O = proj([0, 0, 0]);
    // 置いたラベルの外接長方形（中心と幅・高さ）。後から置くラベルは、これと重ならない位置を選ぶ。
    const placed = [];
    const cxOf = (x, w, anchor) => (anchor === "start" ? x + w / 2 : anchor === "end" ? x - w / 2 : x);
    const reg = (x, y, w, anchor, tag) => placed.push({ x: cxOf(x, w, anchor), y: y - 4.5, w, h: tag ? 10 : 15, tag });
    const clash = (x, y, w, anchor, skip) => {
      const c = cxOf(x, w, anchor);
      return placed.some((b) => !(skip && b.tag === skip) &&
        Math.abs(b.x - c) < (b.w + w) / 2 + 2 && Math.abs(b.y - (y - 4.5)) < (b.h + 15) / 2);
    };

    // 球の輪郭
    S("circle", { cx: CX, cy: CY, r: R, class: P + "ball-fill" }, g);
    S("circle", { cx: CX, cy: CY, r: R, class: P + "outline" }, g);

    // 赤道（x–y 面）と x–z 面の大円
    const N = 144;
    const eq = [], xz = [];
    for (let k = 0; k <= N; k++) {
      const t = (2 * Math.PI * k) / N;
      eq.push([Math.cos(t), Math.sin(t), 0]);
      xz.push([Math.sin(t), 0, Math.cos(t)]);
    }
    const cxz = splitCurve(xz), ceq = splitCurve(eq);
    S("path", { d: cxz.back, class: P + "circle-xz " + P + "dashed" }, g);
    S("path", { d: cxz.front, class: P + "circle-xz" }, g);
    S("path", { d: ceq.back, class: P + "circle-eq " + P + "dashed" }, g);
    S("path", { d: ceq.front, class: P + "circle-eq" }, g);

    // 座標軸（負の側は点線）
    [[-1, 0, 0], [0, -1, 0], [0, 0, -1]].forEach((v) => {
      const q = proj(v);
      S("line", { x1: O.x, y1: O.y, x2: q.x, y2: q.y, class: P + "axis-neg" }, g);
    });
    [[[1.45, 0, 0], "x"], [[0, 1.45, 0], "y"], [[0, 0, 1.45], "z"]].forEach(([v, name]) => {
      const q = proj(v);
      S("line", { x1: O.x, y1: O.y, x2: q.x, y2: q.y, class: P + "axis" }, g);
      arrowHead(g, O, q, 8, P + "axis-head");
      const dx = q.x - O.x, dy = q.y - O.y, len = Math.hypot(dx, dy) || 1;
      mathText(g, q.x + (dx / len) * 11, q.y + (dy / len) * 11 + 4.5, [[name, "i"]], { "text-anchor": "middle" });
      reg(q.x + (dx / len) * 11, q.y + (dy / len) * 11 + 4.5, 12, "middle");
    });

    // 測定方向 m（破線の軸）
    const mv = unit(st.mth, st.mph);
    if (st.mOn) {
      const a = proj(scale(mv, -1.22)), b = proj(scale(mv, 1.22)), tip = proj(mv);
      S("line", { x1: a.x, y1: a.y, x2: b.x, y2: b.y, class: P + "meas-axis" }, g);
      arrowHead(g, a, b, 8, P + "meas-head");
      S("circle", { cx: tip.x, cy: tip.y, r: 4.2, class: P + (tip.d >= -0.02 ? "meas-dot" : "meas-dot-back") }, g);
    }

    // 特別な 6 点
    special.forEach((sp) => {
      const q = proj(sp.v);
      const front = q.d >= -0.02;
      S("circle", { cx: q.x, cy: q.y, r: 4.4, class: P + (front ? "pt" : "pt-back") }, g);
      // ラベルは、軸に重ならないよう、画面上で軸と直交する向きにずらす
      let dx = q.x - O.x, dy = q.y - O.y;
      const len = Math.hypot(dx, dy);
      let px, py;
      if (len < 12) { px = 0.75; py = -0.66; } else {
        dx /= len; dy /= len;
        px = -dy; py = dx;
        if (sp.pole ? px < 0 : py > 0) { px = -px; py = -py; }
        px += dx * 0.35; py += dy * 0.35;
      }
      const anchor = px > 0.25 ? "start" : px < -0.25 ? "end" : "middle";
      const lx = q.x + px * 11, ly = q.y + py * 11 + (py > 0.3 ? 9 : py < -0.3 ? 0 : 4.5);
      mathText(g, lx, ly, sp.parts, { "text-anchor": anchor });
      reg(lx, ly, sp.pole ? 64 : 28, anchor);
    });

    // 状態の点と m の点の上には、ラベルを置かない
    {
      const q = proj(unit(st.th, st.ph));
      reg(q.x, q.y + 4.5, 12, "middle", "state");
      if (st.mOn) { const t = proj(mv); reg(t.x, t.y + 4.5, 12, "middle", "m"); }
    }
    // 測定方向 m のラベル。軸の名前や特別な点のラベルと重なるときは、軸と直交する向きへずらす。
    if (st.mOn) {
      const b = proj(scale(mv, 1.22));
      const dx = b.x - O.x, dy = b.y - O.y, len = Math.hypot(dx, dy);
      const ux = len > 1 ? dx / len : 0.7, uy = len > 1 ? dy / len : -0.7;
      const anchor = ux > 0.35 ? "start" : ux < -0.35 ? "end" : "middle";
      const cands = [[9, 0], [6, 15], [6, -15], [22, 0], [6, 24], [6, -24]];
      let pos = null;
      for (const [along, side] of cands) {
        const x = b.x + ux * along - uy * side, y = b.y + uy * along + ux * side + 4.5;
        if (!clash(x, y, 16, anchor, "m")) { pos = [x, y]; break; }
      }
      if (!pos) pos = [b.x + ux * 9, b.y + uy * 9 + 4.5];
      mathText(g, pos[0], pos[1], [["m", "b"]], { "text-anchor": anchor });
      reg(pos[0], pos[1], 16, anchor);
    }

    // 状態 n
    const n = unit(st.th, st.ph);
    const pn = proj(n);
    const behind = pn.d < -0.02;
    const nxy = proj([n[0], n[1], 0]);
    S("path", { d: `M${O.x} ${O.y}L${nxy.x} ${nxy.y}L${pn.x} ${pn.y}`, class: P + "state-guide" }, g);
    // 角 θ（z 軸から n へ）と角 φ（x 軸から、n の赤道面への射影へ）
    const th = st.th * DEG, ph = st.ph * DEG;
    if (st.th > 0.5) {
      const arc = [];
      for (let k = 0; k <= 40; k++) {
        const s = (th * k) / 40;
        arc.push([0.38 * Math.sin(s) * Math.cos(ph), 0.38 * Math.sin(s) * Math.sin(ph), 0.38 * Math.cos(s)]);
      }
      S("path", { d: polyline(arc), class: P + "angle-arc" }, g);
      const mid = proj(scale(arc[20], 1.38));
      mathText(g, mid.x, mid.y + 4.5, [["θ", "i"]], { "text-anchor": "middle" });
    }
    if (st.ph > 0.5 && st.th > 0.5 && st.th < 179.5) {
      const arc = [];
      for (let k = 0; k <= 60; k++) {
        const s = (ph * k) / 60;
        arc.push([0.45 * Math.cos(s), 0.45 * Math.sin(s), 0]);
      }
      S("path", { d: polyline(arc), class: P + "angle-arc" }, g);
      const mid = proj(scale(arc[30], 1.4));
      mathText(g, mid.x, mid.y + 4.5, [["φ", "i"]], { "text-anchor": "middle" });
    }
    const sg = S("g", { class: behind ? P + "state-behind" : "" }, g);
    S("line", { x1: O.x, y1: O.y, x2: pn.x, y2: pn.y, class: P + "state-arrow" }, sg);
    arrowHead(sg, O, pn, 11, P + "state-head");
    S("circle", { cx: pn.x, cy: pn.y, r: 5.2, class: P + (behind ? "state-dot-back" : "state-dot") }, sg);
    {
      let dx = pn.x - O.x, dy = pn.y - O.y;
      const len = Math.hypot(dx, dy);
      if (len < 12) { dx = 0.7; dy = -0.7; } else { dx /= len; dy /= len; }
      const anchor = dx > 0.3 ? "start" : dx < -0.3 ? "end" : "middle";
      // ほかのラベルと重なるときは、矢印と直交する向きか、さらに外側へずらす
      const adj = dy > 0.3 ? 10 : dy < -0.3 ? -1 : 4.5;
      const cands = [[12, 0], [8, 18], [8, -18], [30, 0], [10, 28], [10, -28], [46, 0], [10, 40], [10, -40]];
      let pos = null;
      for (const [along, side] of cands) {
        const x = pn.x + dx * along - dy * side, y = pn.y + dy * along + dx * side + adj;
        if (!clash(x, y, 34, anchor, "state")) { pos = [x, y]; break; }
      }
      if (!pos) pos = [pn.x + dx * 12, pn.y + dy * 12 + adj];
      mathText(g, pos[0], pos[1],
        ["|↑", ["n", "bsub"], "⟩"], { "text-anchor": anchor, class: P + "math " + P + "state-label" });
    }

    const note = S("text", { x: W - 4, y: 13, class: P + "small", "text-anchor": "end" }, g);
    note.textContent = "白丸は球の裏側の点";

    hState.setAttribute("cx", pn.x);
    hState.setAttribute("cy", pn.y);
    const pm = proj(mv);
    hMeas.setAttribute("cx", pm.x);
    hMeas.setAttribute("cy", pm.y);
    hMeas.style.display = st.mOn ? "" : "none";
  }

  function update() {
    draw();
    const th = st.th * DEG, ph = st.ph * DEG;
    const n = unit(st.th, st.ph);
    sTh.out.textContent = Math.round(st.th) + "°";
    sPh.out.textContent = (Math.round(st.ph) % 360) + "°";
    sMth.out.textContent = Math.round(st.mth) + "°";
    sMph.out.textContent = (Math.round(st.mph) % 360) + "°";
    sAz.out.textContent = fmt(st.az, 0) + "°";

    const a = Math.cos(th / 2), s = Math.sin(th / 2);
    ampLine.innerHTML = `= ${fmt(a)} |0⟩ + ${fmtComplex(s * Math.cos(ph), s * Math.sin(ph))} |1⟩`;
    nLine.innerHTML = `<b>n</b> = (sin <i>θ</i> cos <i>φ</i>, sin <i>θ</i> sin <i>φ</i>, cos <i>θ</i>)<br>` +
      `= (${fmt(n[0])}, ${fmt(n[1])}, ${fmt(n[2])})`;

    rows.forEach((r) => {
      r.tr.hidden = !!r.free && !st.mOn;
      const d = dot(n, r.dir());
      const p = (1 + d) / 2;
      r.dot.textContent = fmt(d);
      r.p.textContent = fmt(p);
      r.q.textContent = fmt(1 - p);
      r.set(p);
    });
    mRows.hidden = !st.mOn;
    angleLine.hidden = !st.mOn;
    if (st.mOn) {
      const d = Math.max(-1, Math.min(1, dot(n, unit(st.mth, st.mph))));
      const Th = Math.acos(d) / DEG;
      angleLine.innerHTML = `<b>n</b> と <b>m</b> のなす角 <i>Θ</i> = ${fmt(Th, 1)}°、` +
        `Pr(+1) = cos<sup>2</sup>(<i>Θ</i>/2) = ${fmt((1 + d) / 2)}`;
    }
  }

  /* ---- ドラッグ ---- */
  let drag = null;
  function pointOnFront(ev) {
    const q = svgPoint(svg, ev, W, HH);
    let u = (q.x - CX) / R, w = -(q.y - CY) / R;
    const rr = u * u + w * w;
    let d = 0;
    if (rr > 1) { const k = Math.sqrt(rr); u /= k; w /= k; } else d = Math.sqrt(1 - rr);
    return [u * B.r[0] + w * B.u[0] + d * B.v[0], u * B.r[1] + w * B.u[1] + d * B.v[1], u * B.r[2] + w * B.u[2] + d * B.v[2]];
  }
  function toAngles(v) {
    const th = Math.acos(Math.max(-1, Math.min(1, v[2]))) / DEG;
    let ph = Math.atan2(v[1], v[0]) / DEG;
    if (ph < 0) ph += 360;
    return { th, ph };
  }
  svg.addEventListener("pointerdown", (ev) => {
    if (ev.button != null && ev.button > 0) return;
    const q = svgPoint(svg, ev, W, HH);
    const pn = proj(unit(st.th, st.ph));
    const pm = proj(unit(st.mth, st.mph));
    let kind = "view";
    if (Math.hypot(q.x - pn.x, q.y - pn.y) <= 20) kind = "state";
    else if (st.mOn && Math.hypot(q.x - pm.x, q.y - pm.y) <= 16) kind = "meas";
    drag = { kind, x: ev.clientX, y: ev.clientY, id: ev.pointerId };
    try { svg.setPointerCapture(ev.pointerId); } catch (e) { /* 古いブラウザ */ }
    svg.classList.add(P + "dragging");
    if (kind !== "view") ev.preventDefault();
  });
  svg.addEventListener("pointermove", (ev) => {
    if (!drag || ev.pointerId !== drag.id) return;
    if (drag.kind === "view") {
      const r = svg.getBoundingClientRect();
      const k = (W / r.width) * 0.55;
      st.az -= (ev.clientX - drag.x) * k;
      st.el += (ev.clientY - drag.y) * k;
      st.el = Math.max(-89, Math.min(89, st.el));
      while (st.az > 180) st.az -= 360;
      while (st.az < -180) st.az += 360;
      drag.x = ev.clientX;
      drag.y = ev.clientY;
    } else {
      const a = toAngles(pointOnFront(ev));
      if (drag.kind === "state") { st.th = a.th; st.ph = a.ph; } else { st.mth = a.th; st.mph = a.ph; }
    }
    syncInputs();
    update();
  });
  const endDrag = (ev) => {
    if (!drag || ev.pointerId !== drag.id) return;
    drag = null;
    svg.classList.remove(P + "dragging");
  };
  svg.addEventListener("pointerup", endDrag);
  svg.addEventListener("pointercancel", endDrag);

  syncInputs();
  update();
}

function unit(thDeg, phDeg) {
  const th = thDeg * DEG, ph = phDeg * DEG;
  return [Math.sin(th) * Math.cos(ph), Math.sin(th) * Math.sin(ph), Math.cos(th)];
}
function scale(v, k) { return [v[0] * k, v[1] * k, v[2] * k]; }

/* ====================================================================== 第5章：x–z 面の断面 */

function mountBall(root) {
  const W = 360, HH = 338, CX = 172, CY = 168, R = 118;
  // len = |r|、ang = r の向き、nAng = 測定方向 n の向き（どちらも z 軸から x 軸の向きへ測った角度、度）
  const st = { len: Math.hypot(0.45, 0.35), ang: Math.atan2(0.45, 0.35) / DEG, nAng: 30 };

  const top = H("div", "top", root);
  const svgWrap = H("div", "svgwrap", top);
  const svg = S("svg", {
    viewBox: `0 0 ${W} ${HH}`, role: "img", class: P + "svg",
    "aria-label": "ブロッホ球の x–z 面での断面。橙の矢印（状態 r）の先と、測定方向 n の破線の端をドラッグして動かせる。",
  }, svgWrap);
  const scene = S("g", {}, svg);
  const hState = grabHandle(svg, 20);
  const hMeas = grabHandle(svg, 18);

  const info = H("div", "info", top);
  const b1 = H("div", "block", info);
  H("div", "block-title", b1, "状態（ブロッホベクトル）");
  const rLine = H("div", "line math num", b1);
  const kindLine = H("div", "line", b1);
  H("div", "block-title", b1,
    `密度行列　<span class="${P}math">${hat("ρ")} = ${HALF}(${hat("I")} + <b>r</b>·${hat("<b>σ</b>")})</span>`);
  const rhoLine = H("div", "line math num matrixline", b1);
  const eigLine = H("div", "line math num", b1);

  const b2 = H("div", "block", info);
  H("div", "block-title", b2, `方向 <span class="${P}math"><b>n</b></span> のスピンの測定`);
  const dotLine = H("div", "line math num", b2);
  const pLine = H("div", "line math num", b2);
  const barLine = H("div", "line barline", b2);
  const setBar = meter(barLine);
  const qLine = H("div", "line math num", b2);

  const controls = H("div", "controls", root);
  const sLen = sliderRow(controls, "長さ |<b>r</b>|", 0, 1, 0.01, st.len.toFixed(2));
  const sAng = sliderRow(controls, "<b>r</b> の向き", -180, 180, 1, Math.round(st.ang));
  const sN = sliderRow(controls, "測定方向 <b>n</b> の向き", -180, 180, 1, st.nAng);
  H("div", "hint", controls, "向きは、<i>z</i> 軸から <i>x</i> 軸の向きへ測った角度で表す。橙の矢印の先と、破線の端（◆）はドラッグでも動かせる。")
    .classList.add(P + "math-inline");
  const presetRow = H("div", "buttons", controls);
  H("span", "buttons-label", presetRow, "本文の表の例：");
  [
    ["(a) 毎回 |+⟩", 1, 90],
    ["(b) コインで |0⟩ か |1⟩", 0, null],
    ["(c) 1/3 で |0⟩、2/3 で |+⟩", Math.sqrt(5) / 3, Math.atan2(2 / 3, 1 / 3) / DEG],
  ].forEach(([label, len, ang]) => {
    const b = H("button", "btn", presetRow, label);
    b.type = "button";
    b.addEventListener("click", () => { st.len = len; if (ang != null) st.ang = ang; syncInputs(); update(); });
  });

  function syncInputs() {
    sLen.input.value = st.len.toFixed(2);
    sAng.input.value = String(Math.round(st.ang));
    sN.input.value = String(Math.round(st.nAng));
  }
  sLen.input.addEventListener("input", () => { st.len = Number(sLen.input.value); update(); });
  sAng.input.addEventListener("input", () => { st.ang = Number(sAng.input.value); update(); });
  sN.input.addEventListener("input", () => { st.nAng = Number(sN.input.value); update(); });

  const X = (x) => CX + R * x, Y = (z) => CY - R * z;

  function draw(rx, rz, nx, nz) {
    while (scene.firstChild) scene.removeChild(scene.firstChild);
    const g = scene;
    S("circle", { cx: CX, cy: CY, r: R, class: P + "disc" }, g);
    S("line", { x1: X(-1.15), y1: CY, x2: X(1.15), y2: CY, class: P + "axis2" }, g);
    S("line", { x1: CX, y1: Y(-1.15), x2: CX, y2: Y(1.15), class: P + "axis2" }, g);
    // 軸の名前は、軸の端の脇に置く（軸の延長上は、測定方向 n の端（◆）が通るので空けておく）
    mathText(g, X(1.15) - 9, CY + 15, [["x", "i"]], { class: P + "math " + P + "muted-text" });
    mathText(g, CX - 19, Y(1.15) + 9, [["z", "i"]], { class: P + "math " + P + "muted-text" });

    // 測定方向 n の軸
    S("line", { x1: X(-1.25 * nx), y1: Y(-1.25 * nz), x2: X(1.25 * nx), y2: Y(1.25 * nz), class: P + "meas-axis" }, g);
    const ex = X(1.25 * nx), ey = Y(1.25 * nz);
    S("path", { d: `M${ex} ${ey - 5.5}L${ex + 5.5} ${ey}L${ex} ${ey + 5.5}L${ex - 5.5} ${ey}Z`, class: P + "meas-dot" }, g);
    {
      // ラベルは軸の延長上に置く。「測定方向 n」と書くと図の左右へはみ出す向きでは、n だけを書く
      const lx = X(1.25 * nx) + nx * 12, ly = Y(1.25 * nz) - nz * 12;
      const anchor = nx > 0.45 ? "start" : nx < -0.45 ? "end" : "middle";
      const wFull = 60;
      const left = anchor === "start" ? lx : anchor === "end" ? lx - wFull : lx - wFull / 2;
      const full = left >= 2 && left + wFull <= W - 2;
      const t = S("text", { x: lx, y: ly + (nz < -0.3 ? 10 : nz > 0.3 ? -2 : 4.5), class: P + "small", "text-anchor": anchor }, g);
      if (full) t.appendChild(document.createTextNode("測定方向 "));
      const ts = S("tspan", { class: P + "mb" }, t);
      ts.textContent = "n";
    }

    // 純粋状態の 4 点と中心
    [[0, 1, "|0⟩", 9, -9, "start"], [0, -1, "|1⟩", 9, 17, "start"], [1, 0, "|+⟩", 7, -11, "start"], [-1, 0, "|−⟩", -7, -11, "end"]]
      .forEach(([x, z, lab, ox, oy, anchor]) => {
        S("circle", { cx: X(x), cy: Y(z), r: 4.6, class: P + "pure-pt" }, g);
        mathText(g, X(x) + ox, Y(z) + oy, [lab], { "text-anchor": anchor });
      });
    S("circle", { cx: CX, cy: CY, r: 5.2, class: P + "center-pt" }, g);
    {
      // 中心のラベル Î/2（ハットは字の上に置く）。静止図と同じ左下を基本にして、
      // 測定方向の破線や r の矢印と重なるときは、中心のまわりの空いている側へ移す
      const rpx = R * rx, rpy = -R * rz;
      const rl2 = rpx * rpx + rpy * rpy;
      const clear = ([cx, cy]) => {
        const dAxis = Math.abs(cx * (-nz) - cy * nx); // 破線（向き (nx, −nz)）までの距離
        let dArrow = Infinity;
        if (rl2 > 4) {
          const u = Math.max(0, Math.min(1, (cx * rpx + cy * rpy) / rl2));
          dArrow = Math.hypot(cx - u * rpx, cy - u * rpy);
        }
        return Math.min(dAxis, dArrow);
      };
      const spots = [[-40, 19], [40, 19], [-40, -17], [40, -17]];
      const spot = spots.find((c) => clear(c) > 15) || spots.slice().sort((a, b) => clear(b) - clear(a))[0];
      const tx = CX + spot[0] - 10, ty = CY + spot[1] + 4.5;
      mathText(g, tx, ty, [["I", "i"], "/2"], {});
      // ^ は同じ字の大きさで、大文字の高さの分（0.25em）だけ上げる
      mathText(g, tx + 5, ty - 3.4, ["^"], { "text-anchor": "middle" });
    }

    // 射影（■）と状態 r
    const d = rx * nx + rz * nz;
    const px = d * nx, pz = d * nz;
    S("line", { x1: X(rx), y1: Y(rz), x2: X(px), y2: Y(pz), class: P + "proj-line" }, g);
    S("rect", { x: X(px) - 4.2, y: Y(pz) - 4.2, width: 8.4, height: 8.4, class: P + "proj-pt" }, g);
    const len = Math.hypot(rx, rz);
    if (len > 0.02) {
      S("line", { x1: CX, y1: CY, x2: X(rx), y2: Y(rz), class: P + "r-arrow" }, g);
      const ux = rx / len, uz = rz / len;
      const hs = Math.min(11, len * R * 0.8), tx = X(rx), ty = Y(rz);
      const bx = tx - ux * hs, by = ty + uz * hs, w = hs * 0.42;
      S("path", { d: `M${tx} ${ty}L${bx + uz * w} ${by + ux * w}L${bx - uz * w} ${by - ux * w}Z`, class: P + "r-head" }, g);
    } else {
      S("circle", { cx: X(rx), cy: Y(rz), r: 3.6, class: P + "r-head" }, g);
    }
    {
      // r のラベルは、矢印の先から、射影の点と反対の側へずらす
      let ox = rx - px, oz = rz - pz;
      const l = Math.hypot(ox, oz);
      // r が破線の上にあるときは、矢印の先の点や軸の名前を避けて、矢印の先より少し手前の脇に置く
      let bx = X(rx), by = Y(rz);
      if (l < 0.02) {
        ox = nz; oz = -nx;
        if (len > 0.2) { bx -= (rx / len) * 20; by += (rz / len) * 20; }
      } else { ox /= l; oz /= l; }
      mathText(g, bx + ox * 13, by - oz * 13 + 4.5, [["r", "b"]], { "text-anchor": "middle" });
    }

    hState.setAttribute("cx", X(rx));
    hState.setAttribute("cy", Y(rz));
    hMeas.setAttribute("cx", ex);
    hMeas.setAttribute("cy", ey);
  }

  function update() {
    const a = st.ang * DEG, b = st.nAng * DEG;
    const rx = st.len * Math.sin(a), rz = st.len * Math.cos(a);
    const nx = Math.sin(b), nz = Math.cos(b);
    draw(rx, rz, nx, nz);

    sLen.out.textContent = fmt(st.len, 2);
    sAng.out.textContent = fmt(st.ang, 0) + "°";
    sN.out.textContent = fmt(st.nAng, 0) + "°";

    rLine.innerHTML = `<b>r</b> = (<i>r<sub>x</sub></i>, <i>r<sub>y</sub></i>, <i>r<sub>z</sub></i>) = (${fmt(rx)}, 0, ${fmt(rz)})<br>` +
      `|<b>r</b>| = ${fmt(st.len)}`;
    kindLine.textContent = st.len > 0.9995 ? "球の表面の点：純粋状態"
      : st.len < 0.0005 ? "球の中心：完全混合状態"
        : "球の内部の点：混合状態";
    rhoLine.innerHTML = `${hat("ρ")} = ` + matrix([
      [fmt((1 + rz) / 2), fmt(rx / 2)],
      [fmt(rx / 2), fmt((1 - rz) / 2)],
    ]);
    eigLine.innerHTML = `固有値 (1 ± |<b>r</b>|)/2 = ${fmt((1 + st.len) / 2)}, ${fmt((1 - st.len) / 2)}<br>` +
      `純粋度 Tr ${hat("ρ")}<sup>2</sup> = (1 + |<b>r</b>|<sup>2</sup>)/2 = ${fmt((1 + st.len * st.len) / 2)}`;

    const d = rx * nx + rz * nz;
    const p = (1 + d) / 2;
    dotLine.innerHTML = `<b>r</b>·<b>n</b> = ${fmt(d)}（■の位置）`;
    pLine.innerHTML = `Pr(+1 | <b>n</b>) = ${HALF}(1 + <b>r</b>·<b>n</b>) = ${fmt(p)}`;
    setBar(p);
    qLine.innerHTML = `Pr(−1 | <b>n</b>) = ${HALF}(1 − <b>r</b>·<b>n</b>) = ${fmt(1 - p)}`;
  }

  let drag = null;
  svg.addEventListener("pointerdown", (ev) => {
    if (ev.button != null && ev.button > 0) return;
    const q = svgPoint(svg, ev, W, HH);
    const a = st.ang * DEG, b = st.nAng * DEG;
    const tx = X(st.len * Math.sin(a)), ty = Y(st.len * Math.cos(a));
    const ex = X(1.25 * Math.sin(b)), ey = Y(1.25 * Math.cos(b));
    const dState = Math.hypot(q.x - tx, q.y - ty), dMeas = Math.hypot(q.x - ex, q.y - ey);
    let kind = null;
    if (dState <= 20 && dState <= dMeas) kind = "state";
    else if (dMeas <= 18) kind = "meas";
    else if (Math.hypot(q.x - CX, q.y - CY) <= R) kind = "state"; // 円の中を押したら、そこへ r を動かす
    if (!kind) return;
    drag = { kind, id: ev.pointerId };
    try { svg.setPointerCapture(ev.pointerId); } catch (e) { /* 古いブラウザ */ }
    svg.classList.add(P + "dragging");
    if (ev.target === hState || ev.target === hMeas) ev.preventDefault();
    move(ev);
  });
  function move(ev) {
    const q = svgPoint(svg, ev, W, HH);
    const x = (q.x - CX) / R, z = -(q.y - CY) / R;
    const ang = Math.atan2(x, z) / DEG;
    if (drag.kind === "state") {
      st.len = Math.min(1, Math.hypot(x, z));
      if (st.len > 1e-6) st.ang = ang;
    } else if (Math.hypot(x, z) > 0.05) st.nAng = ang;
    syncInputs();
    update();
  }
  svg.addEventListener("pointermove", (ev) => { if (drag && ev.pointerId === drag.id) move(ev); });
  const endDrag = (ev) => {
    if (!drag || ev.pointerId !== drag.id) return;
    drag = null;
    svg.classList.remove(P + "dragging");
  };
  svg.addEventListener("pointerup", endDrag);
  svg.addEventListener("pointercancel", endDrag);

  syncInputs();
  update();
}

// ハット付きの文字（HTML）。ハットは CSS の ::before で字の上に置く。
function hat(inner) {
  const cap = inner === "I" ? ` ${P}hat-cap` : "";
  return `<span class="${P}hat${cap}"><i>${inner}</i></span>`;
}

// 2×2 行列（HTML）
function matrix(m) {
  return `<span class="${P}matrix">` +
    m.map((row) => row.map((c) => `<span>${c}</span>`).join("")).join("") +
    `</span>`;
}
