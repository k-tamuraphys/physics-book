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

  // interactive/chsh.js
  var chsh_exports = {};
  __export(chsh_exports, {
    mount: () => mount
  });
  var NS = "http://www.w3.org/2000/svg";
  var P = "qi-chsh-";
  var DEG = Math.PI / 180;
  var S_MAX = 2 * Math.SQRT2;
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
  function clear(node) {
    while (node.firstChild) node.removeChild(node.firstChild);
  }
  function fmt(x, d = 3) {
    const eps = 0.5 * Math.pow(10, -d);
    if (Math.abs(x) < eps) x = 0;
    return x.toFixed(d).replace("-", "−");
  }
  function fmtInt(n) {
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }
  function mathText(parent, x, y, parts, attrs) {
    const t = S("text", Object.assign({ x, y, class: P + "math" }, attrs || {}), parent);
    let shifted = false;
    for (const p of parts) {
      const str = typeof p === "string" ? p : p[0];
      const kind = typeof p === "string" ? "" : p[1];
      const ts = S("tspan", {}, t);
      ts.textContent = str;
      if (kind === "i") ts.setAttribute("class", P + "mi");
      if (kind === "b") ts.setAttribute("class", P + "mb");
      if (kind === "sub") {
        ts.setAttribute("font-size", "74%");
        ts.setAttribute("dy", "3");
        shifted = true;
      } else if (shifted) {
        ts.setAttribute("dy", "-3");
        shifted = false;
      }
    }
    return t;
  }
  function fold(deg) {
    const t = (deg % 360 + 360) % 360;
    return t > 180 ? 360 - t : t;
  }
  function wrap(deg) {
    let t = (deg % 360 + 360) % 360;
    if (t > 180) t -= 360;
    return t;
  }
  var eQM = (Th) => -Math.cos(Th * DEG);
  var eBell = (Th) => -1 + 2 * Th / 180;
  var sQM = (phi) => -(3 * Math.cos(phi * DEG) - Math.cos(3 * phi * DEG));
  var sBell = (phi) => 3 * eBell(fold(phi)) - eBell(fold(3 * phi));
  var PAIRS = [
    { x: 0, y: 0, a: "a0", b: "b0" },
    { x: 0, y: 1, a: "a0", b: "b1" },
    { x: 1, y: 0, a: "a1", b: "b0" },
    { x: 1, y: 1, a: "a1", b: "b1" }
  ];
  var VEC = {
    a0: { html: "<b>a</b><sub>0</sub>", parts: [["a", "b"], ["0", "sub"]], who: "A" },
    a1: { html: "<b>a</b><sub>1</sub>", parts: [["a", "b"], ["1", "sub"]], who: "A" },
    b0: { html: "<b>b</b><sub>0</sub>", parts: [["b", "b"], ["0", "sub"]], who: "B" },
    b1: { html: "<b>b</b><sub>1</sub>", parts: [["b", "b"], ["1", "sub"]], who: "B" }
  };
  var ORDER = ["a0", "a1", "b0", "b1"];
  function mount(container, ctx) {
    if (ctx.staticImg) ctx.staticImg.hidden = true;
    const root = H("div", "root", container);
    root.classList.add("qi-chsh");
    const st = { phi: 45, free: false, dirs: { a0: 0, a1: 90, b0: 45, b1: -45 } };
    let sim = null;
    function dirs() {
      if (st.free) return st.dirs;
      return { a0: 0, b0: st.phi, a1: 2 * st.phi, b1: -st.phi };
    }
    function correlations() {
      const d = dirs();
      const rows = PAIRS.map((p) => {
        const Th = fold(d[p.a] - d[p.b]);
        return { Th, q: eQM(Th), b: eBell(Th) };
      });
      return {
        rows,
        Sq: rows[0].q + rows[1].q + rows[2].q - rows[3].q,
        Sb: rows[0].b + rows[1].b + rows[2].b - rows[3].b
      };
    }
    const legend = H("div", "legend", root);
    legend.innerHTML = `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-qm"></span>量子力学（一重項）</span><span class="${P}legend-item"><span class="${P}swatch ${P}swatch-bell"></span>ベルの模型</span><span class="${P}legend-item"><span class="${P}swatch ${P}swatch-band"></span><span>局所的な隠れた変数で実現できる範囲 |<i>S</i>| ≤ 2</span></span>`;
    const chartWrap = H("div", "chart", root);
    const svg = S("svg", {
      class: P + "svg",
      role: "img",
      "aria-label": "CHSH 量 S を角度 φ の関数として描いたグラフ。グラフの上を押すかドラッグすると、その位置の φ を選べる。"
    }, chartWrap);
    const gStatic = S("g", {}, svg);
    const gMark = S("g", {}, svg);
    const chartNote = H("div", "note", root);
    chartNote.innerHTML = `横線は、いま選んでいる 4 方向での <i>S</i> の値を表す。曲線は、4 方向を <i>φ</i> で決めた場合のものである。`;
    const phiRow = H("label", "row", root);
    H("span", "row-name math", phiRow, "角度 <i>φ</i>");
    const phiInput = document.createElement("input");
    phiInput.type = "range";
    phiInput.min = "0";
    phiInput.max = "180";
    phiInput.step = "1";
    phiInput.value = String(st.phi);
    phiRow.appendChild(phiInput);
    const phiOut = H("span", "row-value", phiRow);
    const mid = H("div", "mid", root);
    const dirWrap = H("div", "dirs", mid);
    const dsvg = S("svg", {
      viewBox: "0 0 220 206",
      class: P + "dsvg",
      role: "img",
      "aria-label": "x–z 面内の 4 つの測定方向。実線の矢印がアリスの方向 a0, a1、破線の矢印がボブの方向 b0, b1。"
    }, dirWrap);
    const gDir = S("g", {}, dsvg);
    H(
      "div",
      "dirs-legend",
      dirWrap,
      `<span class="${P}legend-item"><span class="${P}swatch ${P}swatch-alice"></span>アリスの方向</span><span class="${P}legend-item"><span class="${P}swatch ${P}swatch-bob"></span>ボブの方向</span>`
    );
    const tableWrap = H("div", "tablewrap", mid);
    const table = H("table", "table", tableWrap);
    table.innerHTML = `<thead><tr><th scope="col">相関</th><th scope="col">なす角 <span class="${P}math"><i>Θ</i></span></th><th scope="col"><span class="${P}swatch ${P}swatch-qm"></span>量子力学<br><span class="${P}math ${P}th-sub">−cos <i>Θ</i></span></th><th scope="col"><span class="${P}swatch ${P}swatch-bell"></span>ベルの模型<br><span class="${P}math ${P}th-sub">−1 + 2<i>Θ</i>/<i>π</i></span></th></tr></thead>`;
    const tbody = H("tbody", "", table);
    const cells = PAIRS.map((p, k) => {
      const tr = H("tr", "", tbody);
      const th = H(
        "th",
        "math",
        tr,
        `<span class="${P}sign">${k === 3 ? "−" : "+"}</span><i>E</i>(${p.x},${p.y})<span class="${P}pairdirs">${VEC[p.a].html}, ${VEC[p.b].html}</span>`
      );
      th.setAttribute("scope", "row");
      return { Th: H("td", "num", tr), q: H("td", "num", tr), b: H("td", "num", tr) };
    });
    const tfoot = H("tfoot", "", table);
    const trS = H("tr", "", tfoot);
    H("th", "math", trS, `<i>S</i>`).setAttribute("scope", "row");
    H("td", "", trS, "");
    const sqCell = H("td", "num strong", trS);
    const sbCell = H("td", "num strong", trS);
    H(
      "div",
      "formula math",
      tableWrap,
      `<i>S</i> = <i>E</i>(0,0) + <i>E</i>(0,1) + <i>E</i>(1,0) − <i>E</i>(1,1)`
    );
    const verdict = H("div", "verdict", tableWrap);
    const freeToggle = H("label", "check", root);
    const freeBox = document.createElement("input");
    freeBox.type = "checkbox";
    freeToggle.appendChild(freeBox);
    H("span", "", freeToggle, "4 つの方向を別々に動かす");
    const freeRows = H("div", "subrows", root);
    const freeInputs = {};
    ORDER.forEach((key) => {
      const row = H("label", "row", freeRows);
      H("span", "row-name math", row, `${VEC[key].html} の向き`);
      const input = document.createElement("input");
      input.type = "range";
      input.min = "-180";
      input.max = "180";
      input.step = "1";
      row.appendChild(input);
      const out = H("span", "row-value", row);
      input.addEventListener("input", () => {
        st.dirs[key] = Number(input.value);
        sim = null;
        update();
      });
      freeInputs[key] = { input, out };
    });
    H("div", "note", freeRows, `向きは、<i>z</i> 軸から <i>x</i> 軸の向きへ測った角度で表す。`);
    const simBox = H("div", "sim", root);
    H("div", "sim-title", simBox, "模擬実験");
    H(
      "div",
      "note",
      simBox,
      "一重項状態の対を、4 つの設定の組のそれぞれで <i>N</i> 対ずつ測る。各対の結果は、量子力学の予言する確率に従う乱数で作る。"
    );
    const simCtl = H("div", "sim-controls", simBox);
    const nLabel = H("label", "select", simCtl);
    H("span", "", nLabel, "<i>N</i> =");
    const nSel = document.createElement("select");
    [100, 1e3, 1e4].forEach((n) => {
      const o = document.createElement("option");
      o.value = String(n);
      o.textContent = fmtInt(n);
      nSel.appendChild(o);
    });
    nSel.value = "100";
    nLabel.appendChild(nSel);
    const simBtn = H("button", "btn", simCtl, "測定する");
    simBtn.type = "button";
    const simOut = H("div", "sim-out", simBox);
    function runSim() {
      const N = Number(nSel.value);
      const c = correlations();
      const est = [];
      let varS = 0;
      c.rows.forEach((r) => {
        const pSame = Math.pow(Math.sin(r.Th * DEG / 2), 2);
        let same = 0;
        for (let k = 0; k < N; k++) if (Math.random() < pSame) same++;
        const E = (2 * same - N) / N;
        est.push(E);
        varS += (1 - E * E) / N;
      });
      sim = { N, est, S: est[0] + est[1] + est[2] - est[3], err: Math.sqrt(varS) };
      renderSim();
    }
    function renderSim() {
      if (!sim) {
        simOut.innerHTML = "";
        simOut.hidden = true;
        return;
      }
      simOut.hidden = false;
      const items = PAIRS.map((p, k) => `<span class="${P}sim-item ${P}math"><i>E</i>(${p.x},${p.y}) = ${fmt(sim.est[k])}</span>`).join("");
      const c = correlations();
      const abs = Math.abs(sim.S);
      simOut.innerHTML = `<div class="${P}sim-line">各 ${fmtInt(sim.N)} 対の結果から求めた相関：</div><div class="${P}sim-items">${items}</div><div class="${P}sim-line ${P}math"><i>S</i> = ${fmt(sim.S)} ± ${fmt(sim.err)}<span class="${P}sim-aside">（± は統計的なゆらぎの標準偏差の見積もり。量子力学の予言は <i>S</i> = ${fmt(c.Sq)}）</span></div><div class="${P}sim-line">` + (abs > 2 ? `この回の値は |<i>S</i>| = ${fmt(abs)} で、2 を超えている。` : `この回の値は |<i>S</i>| = ${fmt(abs)} で、2 を超えていない。`) + `</div>`;
    }
    simBtn.addEventListener("click", runSim);
    let geo = null;
    function drawChart() {
      const w = Math.max(260, Math.round(chartWrap.clientWidth || 600));
      const h = Math.round(Math.max(236, Math.min(340, w * 0.56)));
      const narrow = w < 440;
      const m = { l: 44, r: 40, t: 26, b: narrow ? 56 : 42 };
      const pw = w - m.l - m.r, ph = h - m.t - m.b;
      const X = (phi) => m.l + phi / 180 * pw;
      const Y = (s) => m.t + (3.1 - s) / 6.2 * ph;
      geo = { w, h, m, pw, ph, X, Y, narrow };
      svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
      clear(gStatic);
      const g = gStatic;
      S("rect", { x: m.l, y: Y(2), width: pw, height: Y(-2) - Y(2), class: P + "band" }, g);
      if (!narrow) {
        const bt = S("text", { x: m.l + 8, y: Y(1.3) - 3, class: P + "small" }, g);
        const l1 = S("tspan", { x: m.l + 8 }, bt);
        l1.textContent = "局所的な隠れた変数で";
        const l2 = S("tspan", { x: m.l + 8, dy: 14 }, bt);
        l2.textContent = "実現できる範囲 |";
        const l2s = S("tspan", { class: P + "mi" }, bt);
        l2s.textContent = "S";
        const l2e = S("tspan", {}, bt);
        l2e.textContent = "| ≤ 2";
      }
      S("line", { x1: m.l, y1: m.t, x2: m.l, y2: m.t + ph, class: P + "axis" }, g);
      S("line", { x1: m.l, y1: m.t + ph, x2: m.l + pw, y2: m.t + ph, class: P + "axis" }, g);
      [0, 45, 90, 135, 180].forEach((d) => {
        S("line", { x1: X(d), y1: m.t + ph, x2: X(d), y2: m.t + ph + 4, class: P + "axis" }, g);
        const t = S("text", { x: X(d), y: m.t + ph + 17, class: P + "tick", "text-anchor": "middle" }, g);
        t.textContent = d + "°";
      });
      [-3, -2, -1, 0, 1, 2, 3].forEach((v) => {
        S("line", { x1: m.l - 4, y1: Y(v), x2: m.l, y2: Y(v), class: P + "axis" }, g);
        const t = S("text", { x: m.l - 7, y: Y(v) + 3.8, class: P + "tick", "text-anchor": "end" }, g);
        t.textContent = String(v).replace("-", "−");
      });
      S("line", { x1: m.l, y1: Y(0), x2: m.l + pw, y2: Y(0), class: P + "zero" }, g);
      const yl = S("text", {
        x: 0,
        y: 0,
        class: P + "axis-label",
        "text-anchor": "middle",
        transform: `translate(11 ${m.t + ph / 2}) rotate(-90)`
      }, g);
      yl.appendChild(document.createTextNode("CHSH 量 "));
      const yls = S("tspan", { class: P + "mi" }, yl);
      yls.textContent = "S";
      const famParts = [
        "（",
        ["a", "b"],
        ["0", "sub"],
        " = 0,  ",
        ["b", "b"],
        ["0", "sub"],
        " = ",
        ["φ", "i"],
        ",  ",
        ["a", "b"],
        ["1", "sub"],
        " = 2",
        ["φ", "i"],
        ",  ",
        ["b", "b"],
        ["1", "sub"],
        " = −",
        ["φ", "i"],
        "）"
      ];
      const cx = m.l + pw / 2;
      if (narrow) {
        mathText(g, cx, m.t + ph + 34, [["角度 ", "ja"], ["φ", "i"]], { "text-anchor": "middle", class: P + "math " + P + "axis-label" });
        mathText(g, cx, m.t + ph + 50, famParts, { "text-anchor": "middle", class: P + "math " + P + "axis-label" });
      } else {
        mathText(
          g,
          cx,
          m.t + ph + 36,
          [["角度 ", "ja"], ["φ", "i"]].concat(famParts),
          { "text-anchor": "middle", class: P + "math " + P + "axis-label" }
        );
      }
      [[2, "2", ""], [-2, "−2", ""], [S_MAX, "2√2", "dash"], [-S_MAX, "−2√2", "dash"]].forEach(([v, label, kind]) => {
        S("line", { x1: m.l, y1: Y(v), x2: m.l + pw, y2: Y(v), class: P + "bound" + (kind ? " " + P + "bound-dash" : "") }, g);
        const t = S("text", { x: m.l + pw + 5, y: Y(v) + 4, class: P + "math " + P + "bound-label" }, g);
        t.textContent = label;
      });
      let dq = "", db = "";
      for (let k = 0; k <= 360; k++) {
        const phi = k / 2;
        dq += (k ? "L" : "M") + X(phi).toFixed(2) + " " + Y(sQM(phi)).toFixed(2);
        db += (k ? "L" : "M") + X(phi).toFixed(2) + " " + Y(sBell(phi)).toFixed(2);
      }
      S("path", { d: db, class: P + "curve " + P + "curve-bell" }, g);
      S("path", { d: dq, class: P + "curve " + P + "curve-qm" }, g);
      [45, 135].forEach((d) => S("circle", { cx: X(d), cy: Y(sQM(d)), r: 4, class: P + "ref-dot" }, g));
      if (!narrow && !st.free) {
        S("line", { x1: X(45) + 4, y1: Y(-S_MAX) - 1.5, x2: X(61), y2: Y(-2.57), class: P + "leader" }, g);
        mathText(
          g,
          X(62),
          Y(-2.55) + 4,
          [["φ", "i"], " = 45°：", ["S", "i"], " = −2√2 ≈ −2.83"],
          { class: P + "math " + P + "annot" }
        );
      }
      drawMark();
    }
    function drawMark() {
      if (!geo) return;
      clear(gMark);
      const g = gMark;
      const { m, pw, ph, X, Y, w } = geo;
      const c = correlations();
      if (!st.free) {
        const x = X(st.phi);
        S("line", { x1: x, y1: m.t, x2: x, y2: m.t + ph, class: P + "guide" }, g);
        S("circle", { cx: x, cy: Y(c.Sb), r: 4.6, class: P + "dot " + P + "dot-bell" }, g);
        S("circle", { cx: x, cy: Y(c.Sq), r: 5.2, class: P + "dot " + P + "dot-qm" }, g);
        const tx = Math.max(m.l + 34, Math.min(w - 40, x));
        mathText(g, tx, m.t - 9, [["S", "i"], " = " + fmt(c.Sq)], { "text-anchor": "middle", class: P + "math " + P + "readout" });
      } else {
        const clampS = (s) => Math.max(-3.1, Math.min(3.1, s));
        S("line", { x1: m.l, y1: Y(clampS(c.Sb)), x2: m.l + pw, y2: Y(clampS(c.Sb)), class: P + "hline " + P + "hline-bell" }, g);
        S("line", { x1: m.l, y1: Y(clampS(c.Sq)), x2: m.l + pw, y2: Y(clampS(c.Sq)), class: P + "hline " + P + "hline-qm" }, g);
        S("circle", { cx: m.l, cy: Y(clampS(c.Sb)), r: 4.6, class: P + "dot " + P + "dot-bell" }, g);
        S("circle", { cx: m.l, cy: Y(clampS(c.Sq)), r: 5.2, class: P + "dot " + P + "dot-qm" }, g);
      }
    }
    function drawDirs() {
      clear(gDir);
      const g = gDir;
      const CX = 110, CY = 104, R = 68;
      S("circle", { cx: CX, cy: CY, r: R, class: P + "dcircle" }, g);
      S("line", { x1: CX - R - 10, y1: CY, x2: CX + R + 10, y2: CY, class: P + "daxis" }, g);
      S("line", { x1: CX, y1: CY + R + 10, x2: CX, y2: CY - R - 10, class: P + "daxis" }, g);
      mathText(g, CX + R + 14, CY + 15, [["x", "i"]], { "text-anchor": "middle", class: P + "math " + P + "dmuted" });
      mathText(g, CX - 12, CY - R - 6, [["z", "i"]], { "text-anchor": "middle", class: P + "math " + P + "dmuted" });
      const d = dirs();
      ["b0", "b1", "a0", "a1"].forEach((key) => {
        const t = d[key] * DEG;
        const ux = Math.sin(t), uy = -Math.cos(t);
        const bob = VEC[key].who === "B";
        const len = bob ? R - 1 : R - 1;
        const tx = CX + ux * len, ty = CY + uy * len;
        S("line", { x1: CX, y1: CY, x2: tx - ux * 6, y2: ty - uy * 6, class: P + "arrow " + P + (bob ? "arrow-bob" : "arrow-alice") }, g);
        const hs = 10, bx = tx - ux * hs, by = ty - uy * hs, hw = 4.2;
        S("path", {
          d: `M${tx} ${ty}L${bx - uy * hw} ${by + ux * hw}L${bx + uy * hw} ${by - ux * hw}Z`,
          class: P + (bob ? "head-bob" : "head-alice")
        }, g);
      });
      const items = ORDER.map((key) => ({ key, ang: wrap(d[key]) })).sort((p, q) => p.ang - q.ang);
      const groups = [];
      items.forEach((it) => {
        const last = groups[groups.length - 1];
        if (last && it.ang - last.items[last.items.length - 1].ang < 17) last.items.push(it);
        else groups.push({ items: [it] });
      });
      if (groups.length > 1) {
        const first = groups[0], last = groups[groups.length - 1];
        if (first.items[0].ang + 360 - last.items[last.items.length - 1].ang < 17) {
          first.items.forEach((it) => last.items.push({ key: it.key, ang: it.ang + 360 }));
          groups.shift();
        }
      }
      groups.forEach((gr) => {
        const mean = gr.items.reduce((s, it) => s + it.ang, 0) / gr.items.length;
        const t = mean * DEG;
        const ux = Math.sin(t), uy = -Math.cos(t);
        const keys = gr.items.map((it) => it.key).sort((p, q) => ORDER.indexOf(p) - ORDER.indexOf(q));
        let parts = [];
        keys.forEach((key, k) => {
          if (k) parts.push(", ");
          parts = parts.concat(VEC[key].parts);
        });
        const anchor = ux > 0.3 ? "start" : ux < -0.3 ? "end" : "middle";
        mathText(g, CX + ux * (R + 9), CY + uy * (R + 9) + (uy > 0.3 ? 11 : uy < -0.3 ? -2 : 4.5), parts, { "text-anchor": anchor });
      });
    }
    function update() {
      const c = correlations();
      phiOut.textContent = st.phi + "°";
      phiInput.disabled = st.free;
      phiRow.classList.toggle(P + "disabled", st.free);
      freeRows.hidden = !st.free;
      chartNote.hidden = !st.free;
      const d = dirs();
      ORDER.forEach((key) => {
        freeInputs[key].input.value = String(Math.round(wrap(d[key])));
        freeInputs[key].out.textContent = fmt(wrap(d[key]), 0) + "°";
      });
      c.rows.forEach((r, k) => {
        cells[k].Th.textContent = fmt(r.Th, 0) + "°";
        cells[k].q.textContent = fmt(r.q);
        cells[k].b.textContent = fmt(r.b);
      });
      sqCell.textContent = fmt(c.Sq);
      sbCell.textContent = fmt(c.Sb);
      const abs = Math.abs(c.Sq);
      let v;
      if (abs > 2 + 1e-9) {
        v = `量子力学の値は |<i>S</i>| = ${fmt(abs)} &gt; 2 で、CHSH 不等式を破っている。`;
        if (S_MAX - abs < 5e-4) v += `これは量子力学の上限 2√2 ≈ 2.828（ツィレルソン限界）に等しい。`;
      } else {
        v = `量子力学の値は |<i>S</i>| = ${fmt(abs)} ≤ 2 で、CHSH 不等式を満たしている。`;
      }
      v += `ベルの模型の値は |<i>S</i>| = ${fmt(Math.abs(c.Sb))} で、2 を超えない。`;
      verdict.innerHTML = v;
      drawMark();
      drawDirs();
      renderSim();
    }
    phiInput.addEventListener("input", () => {
      st.phi = Number(phiInput.value);
      sim = null;
      update();
    });
    freeBox.addEventListener("change", () => {
      if (freeBox.checked) {
        const d = dirs();
        ORDER.forEach((key) => {
          st.dirs[key] = Math.round(wrap(d[key]));
        });
      }
      st.free = freeBox.checked;
      sim = null;
      drawChart();
      update();
    });
    let dragging = null;
    function pickPhi(ev) {
      const r = svg.getBoundingClientRect();
      const x = (ev.clientX - r.left) / r.width * geo.w;
      const phi = Math.round((x - geo.m.l) / geo.pw * 180);
      st.phi = Math.max(0, Math.min(180, phi));
      phiInput.value = String(st.phi);
      sim = null;
      update();
    }
    svg.addEventListener("pointerdown", (ev) => {
      if (st.free || !geo || ev.button != null && ev.button > 0) return;
      dragging = ev.pointerId;
      try {
        svg.setPointerCapture(ev.pointerId);
      } catch (e) {
      }
      pickPhi(ev);
    });
    svg.addEventListener("pointermove", (ev) => {
      if (dragging === ev.pointerId) pickPhi(ev);
    });
    const end = (ev) => {
      if (dragging === ev.pointerId) dragging = null;
    };
    svg.addEventListener("pointerup", end);
    svg.addEventListener("pointercancel", end);
    let lastW = 0;
    function onResize() {
      const w = Math.round(chartWrap.clientWidth);
      if (!w || w === lastW) return;
      lastW = w;
      drawChart();
    }
    if (typeof ResizeObserver !== "undefined") new ResizeObserver(onResize).observe(chartWrap);
    else window.addEventListener("resize", onResize);
    update();
    drawChart();
    lastW = Math.round(chartWrap.clientWidth);
  }
  return __toCommonJS(chsh_exports);
})();
(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};if(Q.register)Q.register("chsh",__qi_module);else Q.modules["chsh"]=__qi_module;})();
