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

  // interactive/mz-interferometer.js
  var mz_interferometer_exports = {};
  __export(mz_interferometer_exports, {
    mount: () => mount
  });

  // interactive/ch02-common.js
  var SVG_NS = "http://www.w3.org/2000/svg";
  function svgEl(name, attrs, parent) {
    const e = document.createElementNS(SVG_NS, name);
    if (attrs) for (const k in attrs) e.setAttribute(k, String(attrs[k]));
    if (parent) parent.appendChild(e);
    return e;
  }
  function htmlEl(tag, props, parent) {
    const e = document.createElement(tag);
    if (props) {
      for (const k in props) {
        const v = props[k];
        if (v === void 0 || v === null) continue;
        if (k === "class") e.className = v;
        else if (k === "text") e.textContent = v;
        else e.setAttribute(k, String(v));
      }
    }
    if (parent) parent.appendChild(e);
    return e;
  }
  function makeRng(seed) {
    let a = seed >>> 0;
    return function() {
      a = a + 1831565813 | 0;
      let t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function fmtInt(n) {
    return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }
  function fmtPct(p, digits) {
    const d = digits === void 0 ? 1 : digits;
    const v = p * 100;
    const r = Math.round(v);
    if (Math.abs(v - r) < 1e-9) return r + "%";
    return v.toFixed(d) + "%";
  }
  function reducedMotion() {
    return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  }
  function createLoop(target, onFrame) {
    let wanted = false;
    let visible = true;
    let raf = 0;
    let last = 0;
    function frame(t) {
      raf = 0;
      const dt = Math.max(0, Math.min(0.1, (t - last) / 1e3));
      last = t;
      onFrame(dt);
      schedule();
    }
    function schedule() {
      if (raf || !wanted || !visible || document.hidden) return;
      raf = requestAnimationFrame(function(t) {
        if (!last || t - last > 250) last = t;
        frame(t);
      });
    }
    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(function(entries) {
        visible = entries[entries.length - 1].isIntersecting;
        schedule();
      });
      io.observe(target);
    }
    document.addEventListener("visibilitychange", schedule);
    return {
      setWanted(v) {
        wanted = !!v;
        if (wanted) schedule();
      },
      get wanted() {
        return wanted;
      }
    };
  }
  function observeWidth(el, fn) {
    let prev = -1;
    function check() {
      const w = Math.round(el.clientWidth);
      if (w > 0 && w !== prev) {
        prev = w;
        fn(w);
      }
    }
    if ("ResizeObserver" in window) new ResizeObserver(check).observe(el);
    else window.addEventListener("resize", check);
    check();
  }
  function createSender(root, opts) {
    const p = opts.prefix;
    const bar = htmlEl("div", { class: p + "send" });
    const btnOne = htmlEl("button", { type: "button", class: p + "btn", text: opts.noun + "を 1 個送る" }, bar);
    const btnBatch = htmlEl(
      "button",
      { type: "button", class: p + "btn", text: fmtInt(opts.batch) + " 個送る" },
      bar
    );
    const btnRun = htmlEl(
      "button",
      { type: "button", class: p + "btn " + p + "btn-run", "aria-pressed": "false", text: "連続で送る" },
      bar
    );
    const speedLabel = htmlEl("label", { class: p + "speed" }, bar);
    htmlEl("span", { text: "速さ" }, speedLabel);
    const speed = htmlEl("select", null, speedLabel);
    opts.rates.forEach(function(r, i) {
      htmlEl("option", { value: i, text: r.label }, speed);
    });
    speed.value = String(opts.defaultRate || 0);
    const btnReset = htmlEl("button", { type: "button", class: p + "btn", text: "リセット" }, bar);
    let running = false;
    let acc = 0;
    let busy = false;
    const loop = createLoop(root, function(dt) {
      if (running) {
        const r = opts.rates[Number(speed.value)] || opts.rates[0];
        acc += dt * r.perSec;
        let n = Math.floor(acc);
        acc -= n;
        if (n > 0) {
          if (r.animate && !reducedMotion()) {
            n = Math.min(n, 4);
            for (let k = 0; k < n; k++) opts.emit(1, true);
          } else {
            opts.emit(n, false);
          }
        }
      }
      busy = opts.frame(dt);
      loop.setWanted(running || busy);
    });
    function setRunning(v) {
      running = v;
      acc = v ? 1 : 0;
      btnRun.setAttribute("aria-pressed", v ? "true" : "false");
      btnRun.textContent = v ? "止める" : "連続で送る";
      loop.setWanted(running || busy);
    }
    btnOne.addEventListener("click", function() {
      opts.emit(1, !reducedMotion());
      busy = true;
      loop.setWanted(true);
    });
    btnBatch.addEventListener("click", function() {
      opts.emit(opts.batch, false);
      loop.setWanted(true);
    });
    btnRun.addEventListener("click", function() {
      setRunning(!running);
    });
    btnReset.addEventListener("click", function() {
      setRunning(false);
      opts.reset();
      loop.setWanted(true);
    });
    return {
      element: bar,
      stop() {
        setRunning(false);
      },
      /** 設定の変更などで、図を 1 回描き直したいときに呼ぶ */
      poke() {
        loop.setWanted(true);
      },
      get running() {
        return running;
      }
    };
  }

  // interactive/mz-interferometer.js
  var P = "qi-mz-interferometer-";
  var SEED = 1986;
  var MODES = [
    { key: "none", label: "何も置かない" },
    { key: "block-upper", label: "上の経路に遮蔽板を置く" },
    { key: "block-lower", label: "下の経路に遮蔽板を置く" },
    { key: "detector", label: "上の経路に経路検出器を置く" }
  ];
  function gcd(a, b) {
    return b ? gcd(b, a % b) : a;
  }
  function piText(deg) {
    if (deg === 0) return "0";
    const g = gcd(deg, 180);
    const num = deg / g;
    const den = 180 / g;
    if (den > 12) return (deg / 180).toFixed(3) + "π";
    return (num === 1 ? "" : num) + "π" + (den === 1 ? "" : "/" + den);
  }
  function theory(mode, phiDeg) {
    if (mode === "none") {
      const c = Math.cos(phiDeg * Math.PI / 360);
      let p0 = c * c;
      if (p0 < 1e-12) p0 = 0;
      if (p0 > 1 - 1e-12) p0 = 1;
      return { d0: p0, d1: 1 - p0, abs: 0 };
    }
    if (mode === "detector") return { d0: 0.5, d1: 0.5, abs: 0 };
    return { d0: 0.25, d1: 0.25, abs: 0.5 };
  }
  function runPhoton(mode, th, rng) {
    if (mode === "none") {
      const u = rng();
      return { out: u < th.d0 ? "d0" : "d1", rec: false };
    }
    const upper = rng() < 0.5;
    const toD0 = rng() < 0.5;
    if (mode === "detector") return { out: toD0 ? "d0" : "d1", rec: upper };
    const blockedUpper = mode === "block-upper";
    if (upper === blockedUpper) return { out: "abs", rec: false };
    return { out: toD0 ? "d0" : "d1", rec: false };
  }
  function mount(container, ctx) {
    if (ctx.staticImg) ctx.staticImg.hidden = true;
    const root = htmlEl("div", { class: "qi-mz-interferometer" }, container);
    let mode = "none";
    let phi = 0;
    let rng = makeRng(SEED);
    let counts;
    let th = theory(mode, phi);
    let pending = [];
    let flashes = [];
    let width = 0;
    let parts = null;
    function zeroCounts() {
      counts = { sent: 0, d0: 0, d1: 0, abs: 0, rec: 0 };
    }
    zeroCounts();
    const stage = htmlEl("div", { class: P + "stage" }, root);
    const svg = svgEl("svg", { class: P + "diagram", role: "img" }, stage);
    htmlEl(
      "p",
      {
        class: P + "caveat",
        text: "図では、光源が光子を送り出したときと、検出器・遮蔽板・経路検出器が反応したときだけを光らせる。干渉計の中で光子がどこにあるかは描いていない。"
      },
      root
    );
    const controls = htmlEl("div", { class: P + "controls" }, root);
    const phiLabel = htmlEl("label", { class: P + "phi" }, controls);
    const phiText = htmlEl("span", { class: P + "phi-text" }, phiLabel);
    const phiInput = htmlEl("input", { type: "range", min: 0, max: 360, step: 5, value: 0 }, phiLabel);
    phiInput.addEventListener("input", function() {
      phi = Number(phiInput.value);
      configChanged(false);
    });
    const fs = htmlEl("fieldset", { class: P + "modes" }, controls);
    htmlEl("legend", { text: "経路に置くもの" }, fs);
    const radioName = P + "mode-" + Math.random().toString(36).slice(2, 8);
    MODES.forEach(function(m) {
      const lab = htmlEl("label", { class: P + "mode" }, fs);
      const inp = htmlEl("input", { type: "radio", name: radioName, value: m.key }, lab);
      if (m.key === mode) inp.checked = true;
      htmlEl("span", { text: m.label }, lab);
      inp.addEventListener("change", function() {
        if (!inp.checked) return;
        mode = m.key;
        configChanged(true);
      });
    });
    const sender = createSender(root, {
      prefix: P,
      noun: "光子",
      batch: 1e3,
      rates: [
        { label: "毎秒 2 個", perSec: 2, animate: true },
        { label: "毎秒 20 個", perSec: 20, animate: true },
        { label: "毎秒 1,000 個", perSec: 1e3, animate: false }
      ],
      defaultRate: 1,
      emit,
      frame,
      reset: resetCounts
    });
    root.appendChild(sender.element);
    const result = htmlEl("div", { class: P + "result" }, root);
    const lead = htmlEl("p", { class: P + "lead" }, result);
    function makeRow(key, label) {
      const row = htmlEl("div", { class: P + "row " + P + "row-" + key }, result);
      const name = htmlEl("span", { class: P + "row-label" }, row);
      htmlEl("span", { class: P + "swatch", "aria-hidden": "true" }, name);
      name.appendChild(document.createTextNode(label));
      const track = htmlEl("span", { class: P + "track", "aria-hidden": "true" }, row);
      const fill = htmlEl("span", { class: P + "fill" }, track);
      const tick = htmlEl("span", { class: P + "tick" }, track);
      const count = htmlEl("span", { class: P + "row-count" }, row);
      const frac = htmlEl("span", { class: P + "row-frac" }, row);
      const theo = htmlEl("span", { class: P + "row-theory" }, row);
      return { row, fill, tick, count, frac, theo };
    }
    const rows = {
      d0: makeRow("d0", "D0"),
      d1: makeRow("d1", "D1"),
      abs: makeRow("abs", "遮蔽板")
    };
    const legend = htmlEl("p", { class: P + "legend" }, result);
    const key1 = htmlEl("span", { class: P + "key" }, legend);
    htmlEl("span", { class: P + "key-fill", "aria-hidden": "true" }, key1);
    key1.appendChild(document.createTextNode("シミュレーションでの割合（色は検出器ごと）"));
    const key2 = htmlEl("span", { class: P + "key" }, legend);
    htmlEl("span", { class: P + "key-tick", "aria-hidden": "true" }, key2);
    key2.appendChild(document.createTextNode("理論確率"));
    const recLine = htmlEl("p", { class: P + "tally" }, result);
    const note = htmlEl("p", { class: P + "note" }, result);
    htmlEl("p", { class: P + "hint", text: "φ や経路に置くものを変えると、計数は 0 に戻る。" }, result);
    function draw() {
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      flashes = [];
      const W = Math.max(280, Math.min(640, width));
      const narrow = W < 430;
      const x1 = Math.max(78, Math.round(W * 0.235));
      const x2 = Math.round(W * 0.7);
      const yT = 92;
      const yB = yT + Math.round(Math.max(110, Math.min(170, W * 0.36)));
      const H = yB + 42;
      const xD0 = W - 28;
      const yD1 = 17;
      svg.setAttribute("viewBox", "0 0 " + W + " " + H);
      svg.style.maxWidth = W + "px";
      function beam(xa, ya, xb, yb, dim, arrowAt) {
        svgEl("line", { x1: xa, y1: ya, x2: xb, y2: yb, class: P + "beam" + (dim ? " " + P + "beam-dim" : "") }, svg);
        if (arrowAt !== void 0 && !dim) {
          const px = xa + (xb - xa) * arrowAt;
          const py = ya + (yb - ya) * arrowAt;
          const ang = Math.atan2(yb - ya, xb - xa) * 180 / Math.PI;
          svgEl(
            "path",
            { d: "M-5,-4.5 L5,0 L-5,4.5 z", class: P + "arrowhead", transform: "translate(" + px + "," + py + ") rotate(" + ang + ")" },
            svg
          );
        }
      }
      function label(x, y, str, cls, anchor) {
        const t = svgEl("text", { x, y, class: P + "t " + (cls || ""), "text-anchor": anchor || "middle" }, svg);
        t.textContent = str;
        return t;
      }
      function plate(cx, cy, cls, len, thick) {
        return svgEl(
          "rect",
          {
            x: cx - len / 2,
            y: cy - thick / 2,
            width: len,
            height: thick,
            class: cls,
            transform: "rotate(-45 " + cx + " " + cy + ")"
          },
          svg
        );
      }
      const xUp = x1 + 0.456 * (x2 - x1);
      const xLow = x1 + (narrow ? 0.3 : 0.2) * (x2 - x1);
      const xPh = x1 + (narrow ? 0.72 : 0.66) * (x2 - x1);
      const blockUp = mode === "block-upper";
      const blockLow = mode === "block-lower";
      beam(46, yB, x1, yB, false, 0.55);
      beam(x1, yB, x1, yT, false, 0.55);
      if (blockUp) {
        beam(x1, yT, xUp, yT, false, 0.5);
        beam(xUp, yT, x2, yT, true);
      } else {
        beam(x1, yT, x2, yT, false, 0.25);
      }
      if (blockLow) {
        beam(x1, yB, xLow, yB, false);
        beam(xLow, yB, x2, yB, true);
        beam(x2, yB, x2, yT, true);
      } else {
        beam(x1, yB, x2, yB, false, 0.42);
        beam(x2, yB, x2, yT, false, 0.55);
      }
      beam(x2, yT, xD0 - 18, yT, false);
      beam(x2, yT, x2, yD1 + 12, false);
      svgEl("rect", { x: 6, y: yB - 13, width: 40, height: 26, rx: 4, class: P + "source" }, svg);
      const srcGlow = svgEl("rect", { x: 6, y: yB - 13, width: 40, height: 26, rx: 4, class: P + "glow-src" }, svg);
      label(26, yB + 4.5, "光源");
      label(4, yB + 32, "光子を 1 個ずつ", P + "t-sub", "start");
      svgEl("rect", { x: xPh - 3.5, y: yB - 12, width: 7, height: 24, class: P + "phase" }, svg);
      const tp = svgEl("text", { x: xPh, y: yB - 19, class: P + "t", "text-anchor": "middle" }, svg);
      tp.appendChild(document.createTextNode("位相板 "));
      const tv = svgEl("tspan", { class: P + "t-var" }, tp);
      tv.textContent = "φ";
      plate(x1, yT, P + "mirror", 30, 5);
      plate(x2, yB, P + "mirror", 30, 5);
      plate(x1, yB, P + "bs", 30, 5);
      plate(x2, yT, P + "bs", 30, 5);
      label(x1 + (narrow ? 8 : 11), yB + 19, "BS1", "", "start");
      label(x1 - 11, yT - 11, "鏡", "", "end");
      label(x2 + 11, yB + 19, "鏡", "", "start");
      if (narrow) label(x2 + 11, yT + 20, "BS2", "", "start");
      else label(x2 - 11, yT - 11, "BS2", "", "end");
      label(x1 - 8, (yT + yB) / 2 + 4, "上の経路", P + "t-sub", "end");
      label(x1 + (narrow ? 0.58 : 0.42) * (x2 - x1), yB + 19, "下の経路", P + "t-sub", "middle");
      let upGlow = null;
      if (blockUp) {
        svgEl("rect", { x: xUp - 3, y: yT - 16, width: 6, height: 32, class: P + "blocker" }, svg);
        upGlow = svgEl("rect", { x: xUp - 8, y: yT - 21, width: 16, height: 42, rx: 4, class: P + "glow-abs" }, svg);
        label(xUp, yT - 25, "遮蔽板");
      } else if (mode === "detector") {
        svgEl("rect", { x: xUp - 9, y: yT - 16, width: 18, height: 32, rx: 3, class: P + "pathdet" }, svg);
        upGlow = svgEl("rect", { x: xUp - 9, y: yT - 16, width: 18, height: 32, rx: 3, class: P + "glow-rec" }, svg);
        svgEl("line", { x1: xUp - 9, y1: yT, x2: xUp + 9, y2: yT, class: P + "beam" }, svg);
        label(xUp, yT - 25, "経路検出器");
      } else {
        svgEl("rect", { x: xUp - 6, y: yT - 16, width: 12, height: 32, class: P + "placeholder" }, svg);
        label(xUp, yT - 39, "遮蔽板または", P + "t-sub");
        label(xUp, yT - 25, "経路検出器を置く位置", P + "t-sub");
      }
      let lowGlow = null;
      if (blockLow) {
        svgEl("rect", { x: xLow - 3, y: yB - 16, width: 6, height: 32, class: P + "blocker" }, svg);
        lowGlow = svgEl("rect", { x: xLow - 8, y: yB - 21, width: 16, height: 42, rx: 4, class: P + "glow-abs" }, svg);
        label(xLow, yB - 25, "遮蔽板");
      }
      svgEl("rect", { x: xD0 - 18, y: yT - 13, width: 36, height: 26, rx: 5, class: P + "det" }, svg);
      const g0 = svgEl("rect", { x: xD0 - 18, y: yT - 13, width: 36, height: 26, rx: 5, class: P + "glow-d0" }, svg);
      label(xD0, yT + 4.5, "D0", P + "t-det");
      svgEl("rect", { x: x2 - 18, y: yD1 - 13, width: 36, height: 26, rx: 5, class: P + "det" }, svg);
      const g1 = svgEl("rect", { x: x2 - 18, y: yD1 - 13, width: 36, height: 26, rx: 5, class: P + "glow-d1" }, svg);
      label(x2, yD1 + 4.5, "D1", P + "t-det");
      const c0 = label(xD0 + 18, narrow ? yT - 20 : yT + 30, "", P + "t-count", "end");
      const c1 = label(x2 + 24, yD1 + 4.5, "", P + "t-count", "start");
      parts = { src: srcGlow, d0: g0, d1: g1, up: upGlow, low: lowGlow, c0, c1 };
      svg.setAttribute(
        "aria-label",
        "マッハ–ツェンダー干渉計。光源から出た光子は BS1 で上の経路（反射）と下の経路（透過）へ向かい、BS2 の先の検出器 D0（右）か D1（上）で検出される。下の経路に位相板（φ = " + phi + "°）。" + MODES.filter(function(m) {
          return m.key === mode;
        })[0].label + "。"
      );
    }
    function renderCounts() {
      const n = counts.sent;
      lead.textContent = "送った光子 " + fmtInt(n) + " 個のうち、各検出器で検出された割合";
      [
        ["d0", counts.d0, th.d0],
        ["d1", counts.d1, th.d1],
        ["abs", counts.abs, th.abs]
      ].forEach(function(it) {
        const r = rows[it[0]];
        const f = n > 0 ? it[1] / n : 0;
        r.fill.style.width = (f * 100).toFixed(2) + "%";
        r.count.textContent = fmtInt(it[1]) + " 個";
        r.frac.textContent = n > 0 ? (f * 100).toFixed(1) + "%" : "—";
        r.tick.style.left = (it[2] * 100).toFixed(2) + "%";
        r.theo.textContent = "理論 " + fmtPct(it[2]);
      });
      if (mode === "detector") {
        recLine.textContent = "経路検出器の記録：記録が残った光子（上の経路）" + fmtInt(counts.rec) + " 個、残らなかった光子（下の経路）" + fmtInt(n - counts.rec) + " 個。";
      }
      if (parts) {
        parts.c0.textContent = fmtInt(counts.d0) + " 個";
        parts.c1.textContent = fmtInt(counts.d1) + " 個";
      }
    }
    function renderAll() {
      th = theory(mode, phi);
      phiText.textContent = "";
      phiText.appendChild(document.createTextNode("位相板の位相 "));
      htmlEl("i", { class: P + "var", text: "φ" }, phiText);
      phiText.appendChild(document.createTextNode(" = " + phi + "°（" + piText(phi) + "）"));
      phiInput.setAttribute("aria-valuetext", phi + "°");
      rows.abs.row.hidden = !(mode === "block-upper" || mode === "block-lower");
      recLine.hidden = mode !== "detector";
      if (mode === "none") {
        note.textContent = "両方の経路が開いていて、どちらを通ったかを区別する手段がない。このとき Pr(D0) = cos²(φ/2) = " + fmtPct(th.d0) + "、Pr(D1) = sin²(φ/2) = " + fmtPct(th.d1) + " である。" + (phi === 0 || phi === 360 ? "φ = " + phi + "° では、100% の光子が D0 で検出され、D1 では 1 個も検出されない。" : "");
      } else if (mode === "detector") {
        note.textContent = "経路検出器は光子を吸収せず、光子が上の経路を通ったかどうかだけを記録する。経路を区別できるようにすると、φ によらず、D0 と D1 に 50% ずつ来る。";
      } else {
        note.textContent = "遮蔽板は光子を吸収する。" + (mode === "block-upper" ? "上" : "下") + "の経路を塞ぐと、50% の光子が遮蔽板に吸収され、D0 と D1 にはそれぞれ 25% ずつ来る。φ を変えても割合は変わらない。両方の経路が開いていて φ = 0° のときには 0% だった D1 に、25% の光子が来るようになる。";
      }
      draw();
      renderCounts();
    }
    function apply(res) {
      counts.sent++;
      counts[res.out]++;
      if (res.rec) counts.rec++;
    }
    function flash(el) {
      if (!el) return;
      for (const f of flashes) {
        if (f.el === el) {
          f.level = 1;
          return;
        }
      }
      flashes.push({ el, level: 1 });
    }
    function flashResult(res) {
      if (!parts) return;
      if (res.rec) flash(parts.up);
      if (res.out === "abs") flash(mode === "block-upper" ? parts.up : parts.low);
      else flash(res.out === "d0" ? parts.d0 : parts.d1);
    }
    function emit(n, animate) {
      if (animate && parts) {
        flash(parts.src);
        pending.push({ t: 0.28, res: runPhoton(mode, th, rng) });
        return;
      }
      for (let k = 0; k < n; k++) apply(runPhoton(mode, th, rng));
      renderCounts();
    }
    function frame(dt) {
      let changed = false;
      if (pending.length) {
        const keep = [];
        for (const p of pending) {
          p.t -= dt;
          if (p.t <= 0) {
            apply(p.res);
            flashResult(p.res);
            changed = true;
          } else keep.push(p);
        }
        pending = keep;
      }
      if (flashes.length) {
        const keepF = [];
        for (const f of flashes) {
          f.level -= dt / 0.45;
          if (f.level <= 0) {
            f.el.style.opacity = "0";
          } else {
            f.el.style.opacity = f.level.toFixed(3);
            keepF.push(f);
          }
        }
        flashes = keepF;
      }
      if (changed) renderCounts();
      return pending.length > 0 || flashes.length > 0;
    }
    function resetCounts() {
      pending = [];
      for (const f of flashes) f.el.style.opacity = "0";
      flashes = [];
      rng = makeRng(SEED);
      zeroCounts();
      renderCounts();
    }
    function configChanged() {
      pending = [];
      rng = makeRng(SEED);
      zeroCounts();
      renderAll();
    }
    observeWidth(stage, function(w) {
      for (const p of pending) apply(p.res);
      pending = [];
      width = w;
      renderAll();
    });
    if (!parts) renderAll();
  }
  return __toCommonJS(mz_interferometer_exports);
})();
(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};if(Q.register)Q.register("mz-interferometer",__qi_module);else Q.modules["mz-interferometer"]=__qi_module;})();
