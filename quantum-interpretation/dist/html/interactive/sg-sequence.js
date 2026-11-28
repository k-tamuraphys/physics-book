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

  // interactive/sg-sequence.js
  var sg_sequence_exports = {};
  __export(sg_sequence_exports, {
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

  // interactive/sg-sequence.js
  var P = "qi-sg-sequence-";
  var SEED = 1922;
  var uid = 0;
  var PRESETS = [
    {
      key: "1",
      label: "実験 1",
      n: 2,
      devices: [
        { dir: "z", out: "plus" },
        { dir: "z", out: "plus" }
      ],
      note: "同じ測定を直後に繰り返すと、同じ結果が得られる（再現性）。"
    },
    {
      key: "2",
      label: "実験 2",
      n: 2,
      devices: [
        { dir: "z", out: "plus" },
        { dir: "x", out: "plus" }
      ],
      note: "個々の原子がどちらの出口から出るかを、前もって言い当てる方法は知られていない。割合だけが 50% ずつに定まる。"
    },
    {
      key: "3",
      label: "実験 3",
      n: 3,
      devices: [
        { dir: "z", out: "plus" },
        { dir: "x", out: "plus" },
        { dir: "z", out: "plus" }
      ],
      note: "最初の SGz で取り除いたはずの − が再び現れる。"
    },
    {
      key: "4",
      label: "実験 4",
      n: 3,
      devices: [
        { dir: "z", out: "plus" },
        { dir: "x", out: "both" },
        { dir: "z", out: "plus" }
      ],
      note: "SGx で分けた 2 本のビームを、SGx と逆向きの磁石の組で区別せずに再合流させると、実験 1 と同じ結果に戻る。これは理想的に再合流させた場合の値である。"
    }
  ];
  function dirAngle(d) {
    return d.dir === "z" ? 0 : d.dir === "x" ? 90 : d.angle;
  }
  function cos2half(deg) {
    const c = Math.cos(deg * Math.PI / 360);
    return c * c;
  }
  function between(a, b) {
    let t = ((b - a) % 360 + 360) % 360;
    if (t > 180) t = 360 - t;
    return t;
  }
  function theory(cfg) {
    let state = null;
    let reach = 1;
    let lastSel = -1;
    for (let k = 0; k < cfg.n - 1; k++) {
      const d = cfg.devices[k];
      if (d.out === "both") continue;
      const th = dirAngle(d);
      const pPlus2 = state === null ? 0.5 : cos2half(th - state);
      if (d.out === "plus") {
        reach *= pPlus2;
        state = th;
      } else {
        reach *= 1 - pPlus2;
        state = th + 180;
      }
      lastSel = k;
    }
    const thF = dirAngle(cfg.devices[cfg.n - 1]);
    const pPlus = state === null ? 0.5 : cos2half(thF - state);
    if (reach < 1e-12) reach = 0;
    return {
      reach,
      pPlus,
      pMinus: 1 - pPlus,
      lastSel,
      Theta: state === null ? null : between(state, thF)
    };
  }
  function runAtom(cfg, rng) {
    const ev = [];
    let state = null;
    for (let k = 0; k < cfg.n; k++) {
      const d = cfg.devices[k];
      const last = k === cfg.n - 1;
      if (!last && d.out === "both") {
        ev.push({ type: "both" });
        continue;
      }
      const th = dirAngle(d);
      const pPlus = state === null ? 0.5 : cos2half(th - state);
      const plus = pPlus > 1 - 1e-12 ? true : pPlus < 1e-12 ? false : rng() < pPlus;
      if (last) {
        ev.push({ type: plus ? "plus" : "minus", final: true });
        break;
      }
      const passes = d.out === "plus" === plus;
      ev.push({ type: plus ? "plus" : "minus", absorbed: !passes });
      if (!passes) break;
      state = plus ? th : th + 180;
    }
    return ev;
  }
  function cloneDevices(devs) {
    return devs.map(function(d) {
      return { dir: d.dir, out: d.out, angle: d.angle === void 0 ? 60 : d.angle };
    });
  }
  function appendName(parent, d) {
    parent.appendChild(document.createTextNode("SG"));
    if (d.dir === "a") {
      parent.appendChild(document.createTextNode("（θ = " + d.angle + "°）"));
    } else {
      htmlEl("i", { class: P + "var", text: d.dir }, parent);
    }
  }
  function nameText(d) {
    return d.dir === "a" ? "SG（θ = " + d.angle + "°）" : "SG" + d.dir;
  }
  function sepAfter(d) {
    return d.dir === "a" ? "" : " ";
  }
  var ORD = ["1 台目", "2 台目", "3 台目"];
  function mount(container, ctx) {
    const staticImg = ctx.staticImg;
    if (staticImg) staticImg.hidden = true;
    const root = htmlEl("div", { class: "qi-sg-sequence" }, container);
    const markerId = "qi-sg-sequence-arrow-" + ++uid;
    const cfg = { n: 2, devices: cloneDevices(PRESETS[0].devices).concat(cloneDevices([{ dir: "z", out: "plus" }])) };
    let rng = makeRng(SEED);
    let counts;
    let atoms = [];
    let geo = null;
    let width = 0;
    function zeroCounts() {
      counts = { emitted: 0, absorbed: [0, 0, 0], reached: 0, plus: 0, minus: 0 };
    }
    zeroCounts();
    const presetBar = htmlEl("div", { class: P + "presets", role: "group", "aria-label": "実験の選択" }, root);
    const presetBtns = PRESETS.map(function(ps) {
      const b = htmlEl("button", { type: "button", class: P + "btn", "aria-pressed": "false", text: ps.label }, presetBar);
      b.addEventListener("click", function() {
        cfg.n = ps.n;
        const devs = cloneDevices(ps.devices);
        for (let k = 0; k < 3; k++) if (devs[k]) cfg.devices[k] = devs[k];
        configChanged();
      });
      return b;
    });
    const desc = htmlEl("p", { class: P + "desc" }, root);
    const stage = htmlEl("div", { class: P + "stage" }, root);
    const svg = svgEl("svg", { class: P + "diagram", role: "img" }, stage);
    const sender = createSender(root, {
      prefix: P,
      noun: "原子",
      batch: 1e3,
      rates: [
        { label: "毎秒 2 個", perSec: 2, animate: true, dur: 1.3 },
        { label: "毎秒 20 個", perSec: 20, animate: true, dur: 0.7 },
        { label: "毎秒 1,000 個", perSec: 1e3, animate: false, dur: 0.7 }
      ],
      defaultRate: 1,
      emit,
      frame,
      reset: function() {
        resetCounts();
      }
    });
    root.appendChild(sender.element);
    const speedSelect = sender.element.querySelector("select");
    const result = htmlEl("div", { class: P + "result" }, root);
    const resLead = htmlEl("p", { class: P + "lead" }, result);
    const rows = ["plus", "minus"].map(function(key) {
      const row = htmlEl("div", { class: P + "row" }, result);
      htmlEl("span", { class: P + "row-label", text: (key === "plus" ? "+" : "−") + " 出口" }, row);
      const track = htmlEl("span", { class: P + "track", "aria-hidden": "true" }, row);
      const fill = htmlEl("span", { class: P + "fill" }, track);
      const tick = htmlEl("span", { class: P + "tick" }, track);
      const count = htmlEl("span", { class: P + "row-count" }, row);
      const frac = htmlEl("span", { class: P + "row-frac" }, row);
      const th2 = htmlEl("span", { class: P + "row-theory" }, row);
      return { fill, tick, count, frac, th: th2 };
    });
    const legend = htmlEl("p", { class: P + "legend" }, result);
    const key1 = htmlEl("span", { class: P + "key" }, legend);
    htmlEl("span", { class: P + "key-fill", "aria-hidden": "true" }, key1);
    key1.appendChild(document.createTextNode("シミュレーションでの割合"));
    const key2 = htmlEl("span", { class: P + "key" }, legend);
    htmlEl("span", { class: P + "key-tick", "aria-hidden": "true" }, key2);
    key2.appendChild(document.createTextNode("理論値（図の右端の数字）"));
    const tally = htmlEl("p", { class: P + "tally" }, result);
    const note = htmlEl("p", { class: P + "note" }, result);
    const fs = htmlEl("fieldset", { class: P + "config" }, root);
    htmlEl("legend", { text: "装置の設定（変更できる）" }, fs);
    const nLabel = htmlEl("label", { class: P + "field" }, fs);
    htmlEl("span", { text: "装置の数" }, nLabel);
    const nSel = htmlEl("select", null, nLabel);
    [1, 2, 3].forEach(function(v) {
      htmlEl("option", { value: v, text: v + " 台" }, nSel);
    });
    nSel.addEventListener("change", function() {
      cfg.n = Number(nSel.value);
      configChanged();
    });
    const devRows = [0, 1, 2].map(function(k) {
      const row = htmlEl("div", { class: P + "dev" }, fs);
      htmlEl("span", { class: P + "dev-name", text: ORD[k] }, row);
      const dirLabel = htmlEl("label", { class: P + "field" }, row);
      htmlEl("span", { text: "向き" }, dirLabel);
      const dirSel = htmlEl("select", { "aria-label": ORD[k] + "の向き" }, dirLabel);
      htmlEl("option", { value: "z", text: "z（SGz）" }, dirSel);
      htmlEl("option", { value: "x", text: "x（SGx）" }, dirSel);
      htmlEl("option", { value: "a", text: "角度 θ を指定" }, dirSel);
      const outLabel = htmlEl("label", { class: P + "field" }, row);
      htmlEl("span", { text: "出口" }, outLabel);
      const outSel = htmlEl("select", { "aria-label": ORD[k] + "の出口" }, outLabel);
      htmlEl("option", { value: "plus", text: "− を塞ぐ（+ を次へ）" }, outSel);
      htmlEl("option", { value: "minus", text: "+ を塞ぐ（− を次へ）" }, outSel);
      htmlEl("option", { value: "both", text: "塞がず、区別せずに再合流" }, outSel);
      const outFinal = htmlEl("span", { class: P + "dev-final", text: "両方の出口で数える" }, row);
      const angLabel = htmlEl("label", { class: P + "field " + P + "angle" }, row);
      const angText = htmlEl("span", null, angLabel);
      const ang = htmlEl("input", { type: "range", min: 0, max: 180, step: 5 }, angLabel);
      dirSel.addEventListener("change", function() {
        cfg.devices[k].dir = dirSel.value;
        configChanged();
      });
      outSel.addEventListener("change", function() {
        cfg.devices[k].out = outSel.value;
        configChanged();
      });
      ang.addEventListener("input", function() {
        cfg.devices[k].angle = Number(ang.value);
        configChanged();
      });
      return { row, dirSel, outLabel, outSel, outFinal, angLabel, angText, ang };
    });
    htmlEl(
      "p",
      {
        class: P + "hint",
        text: "角度 θ は、箱をビームの進行方向のまわりに回した角度で、θ = 0° が SGz、θ = 90° が SGx にあたる。設定を変えると計数は 0 に戻る。"
      },
      fs
    );
    let staticBtn = null;
    if (staticImg) {
      staticBtn = htmlEl(
        "button",
        { type: "button", class: P + "btn " + P + "static-toggle", "aria-expanded": "false" },
        root
      );
      const setStatic = function(show) {
        staticImg.hidden = !show;
        staticBtn.setAttribute("aria-expanded", show ? "true" : "false");
        staticBtn.textContent = show ? "実験 1〜4 を並べた静止図を隠す" : "実験 1〜4 を並べた静止図を表示する";
      };
      setStatic(false);
      staticBtn.addEventListener("click", function() {
        setStatic(staticImg.hidden);
      });
    }
    const H = 84;
    const CY = 42;
    const BH = 52;
    const DY = 13;
    function layout() {
      const W = Math.max(280, width);
      const n = cfg.n;
      const left = 48;
      const right = 60;
      const avail = W - left - right;
      let bw = Math.max(46, Math.min(84, avail * 0.2));
      let g = n > 1 ? (avail - n * bw) / (n - 1) : 0;
      if (n > 1 && g < 36) {
        g = 36;
        bw = (avail - (n - 1) * g) / n;
      }
      g = Math.min(g, 76);
      const used = left + n * bw + (n - 1) * g + right;
      const x0 = Math.max(0, (W - used) / 2);
      const boxes = [];
      for (let k = 0; k < n; k++) {
        const d = cfg.devices[k];
        const x = x0 + left + k * (bw + g);
        const merged = k < n - 1 && d.out === "both";
        boxes.push({ x, w: merged ? bw + g - 18 : bw, merged });
      }
      return { W, x0, bw, g, boxes, srcX: x0 + 28, used };
    }
    function boxClass(d) {
      return P + "box " + P + "box-" + (d.dir === "a" ? "a" : d.dir);
    }
    function line(x1, y1, x2, y2, cls, arrow) {
      const l = svgEl("line", { x1, y1, x2, y2, class: cls }, svg);
      if (arrow) l.setAttribute("marker-end", "url(#" + markerId + ")");
      return l;
    }
    function text(x, y, str, cls, anchor) {
      const t = svgEl("text", { x, y, class: cls, "text-anchor": anchor || "start" }, svg);
      t.textContent = str;
      return t;
    }
    function boxLabel(cx, cy, d, narrow) {
      if (d.dir === "a") {
        const t1 = svgEl("text", { x: cx, y: cy - 3, class: P + "t-box", "text-anchor": "middle" }, svg);
        t1.textContent = "SG";
        const t2 = svgEl("text", { x: cx, y: cy + 13, class: P + "t-box-sub", "text-anchor": "middle" }, svg);
        t2.textContent = (narrow ? "" : "θ = ") + d.angle + "°";
      } else {
        const t = svgEl("text", { x: cx, y: cy + 4.5, class: P + "t-box", "text-anchor": "middle" }, svg);
        t.appendChild(document.createTextNode("SG"));
        const v = svgEl("tspan", { class: P + "t-var" }, t);
        v.textContent = d.dir;
      }
    }
    let dotLayer = null;
    let theoryTexts = [];
    function draw() {
      flushAtoms();
      while (svg.firstChild) svg.removeChild(svg.firstChild);
      geo = layout();
      let hasMerged = false;
      for (const b of geo.boxes) if (b.merged) hasMerged = true;
      svg.setAttribute("viewBox", "0 0 " + geo.W + " " + (hasMerged ? H + 14 : H));
      svg.setAttribute("aria-label", "装置の配置：" + descText());
      const defs = svgEl("defs", null, svg);
      const mk = svgEl(
        "marker",
        { id: markerId, viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 5.5, markerHeight: 5.5, orient: "auto" },
        defs
      );
      svgEl("path", { d: "M0,0.8 L10,5 L0,9.2 z", class: P + "arrowhead" }, mk);
      const n = cfg.n;
      const narrow = geo.bw < 60;
      text(geo.x0, CY + 4, "原子", P + "t-src");
      line(geo.srcX, CY, geo.boxes[0].x - 1, CY, P + "beam", true);
      for (let k = 0; k < n; k++) {
        const d = cfg.devices[k];
        const b = geo.boxes[k];
        const last = k === n - 1;
        svgEl("rect", { x: b.x, y: CY - BH / 2, width: b.w, height: BH, rx: 5, class: boxClass(d) }, svg);
        const xe = b.x + b.w;
        if (b.merged) {
          for (const sgn of [1, -1]) {
            let path = "";
            const xa = b.x + 6;
            const xb = xe - 6;
            for (let j = 0; j <= 28; j++) {
              const t = j / 28;
              const px = xa + (xb - xa) * t;
              const py = CY - sgn * 17 * Math.sin(Math.PI * t);
              path += (j ? "L" : "M") + px.toFixed(1) + "," + py.toFixed(1);
            }
            svgEl("path", { d: path, class: P + "beam " + P + "beam-inner" }, svg);
          }
          text(b.x + b.w / 2, CY + 4, "+ / −", P + "t-box-sub", "middle");
          const tl = svgEl("text", { x: b.x + b.w / 2, y: CY + BH / 2 + 15, class: P + "t-under", "text-anchor": "middle" }, svg);
          tl.appendChild(document.createTextNode("SG"));
          if (d.dir === "a") tl.appendChild(document.createTextNode("（θ = " + d.angle + "°）"));
          else svgEl("tspan", { class: P + "t-var" }, tl).textContent = d.dir;
          tl.appendChild(document.createTextNode((d.dir === "a" ? "" : " ") + "と逆向きの磁石の組"));
          line(xe, CY, geo.boxes[k + 1].x - 1, CY, P + "beam", true);
          continue;
        }
        boxLabel(b.x + b.w / 2, CY, d, narrow);
        text(xe + 3, CY - DY + 4, "+", P + "t-sign");
        text(xe + 3, CY + DY + 4, "−", P + "t-sign");
        if (last) {
          const tp = text(xe + 17, CY - DY + 4.5, "", P + "t-theory");
          const tm = text(xe + 17, CY + DY + 4.5, "", P + "t-theory");
          theoryTexts = [tp, tm];
        } else {
          const passY = d.out === "plus" ? CY - DY : CY + DY;
          const blockY = d.out === "plus" ? CY + DY : CY - DY;
          line(xe + 13, blockY, xe + 24, blockY, P + "beam");
          line(xe + 25.5, blockY - 8, xe + 25.5, blockY + 8, P + "absorber");
          line(xe + 13, passY, geo.boxes[k + 1].x - 1, CY, P + "beam", true);
        }
      }
      dotLayer = svgEl("g", { "aria-hidden": "true" }, svg);
    }
    function descText() {
      const parts = [];
      for (let k = 0; k < cfg.n; k++) {
        const d = cfg.devices[k];
        const nm = nameText(d);
        if (k === cfg.n - 1) parts.push(nm);
        else if (d.out === "both") parts.push(nm + sepAfter(d) + "で分けた 2 本を、区別せずに再合流");
        else parts.push(nm + sepAfter(d) + "の " + (d.out === "plus" ? "+" : "−") + " 出口");
      }
      return parts.join(" → ");
    }
    function fillDesc() {
      desc.textContent = "";
      for (let k = 0; k < cfg.n; k++) {
        const d = cfg.devices[k];
        if (k > 0) desc.appendChild(document.createTextNode(" → "));
        appendName(desc, d);
        if (k === cfg.n - 1) break;
        desc.appendChild(
          document.createTextNode(
            sepAfter(d) + (d.out === "both" ? "で分けた 2 本を、区別せずに再合流" : "の " + (d.out === "plus" ? "+" : "−") + " 出口")
          )
        );
      }
    }
    function matchPreset() {
      for (const ps of PRESETS) {
        if (ps.n !== cfg.n) continue;
        let ok = true;
        for (let k = 0; k < ps.n; k++) {
          const a = ps.devices[k];
          const b = cfg.devices[k];
          if (dirAngle(a) % 360 !== dirAngle(b) % 360) ok = false;
          if (k < ps.n - 1 && a.out !== b.out) ok = false;
        }
        if (ok) return ps;
      }
      return null;
    }
    function fillNote(th2, ps) {
      note.textContent = "";
      if (ps) {
        note.textContent = ps.label + "：" + ps.note;
        return;
      }
      if (th2.reach === 0) {
        note.textContent = "この設定では、最後の装置に原子が届かない。";
        return;
      }
      if (th2.Theta === null) {
        note.textContent = "炉から出た原子は、どの向きの装置に入れても、+ と − の出口から半分ずつ出る。";
        return;
      }
      const d = cfg.devices[th2.lastSel];
      const minus = d.out === "minus";
      note.appendChild(document.createTextNode("最後の装置に入るのは、" + ORD[th2.lastSel] + "の "));
      appendName(note, d);
      note.appendChild(
        document.createTextNode(
          sepAfter(d) + "の " + (minus ? "−" : "+") + " 出口から出た原子である。" + (minus ? "これは、向きを逆にした装置の + 出口から出た原子と同じに扱える。" : "") + "その向きと最後の装置の向きのなす角は Θ = " + th2.Theta + "° なので、+ の割合は cos²(Θ/2) = " + fmtPct(th2.pPlus) + "、− の割合は sin²(Θ/2) = " + fmtPct(th2.pMinus) + " になる（この式は第3章で導く）。"
        )
      );
    }
    let th = theory(cfg);
    function renderCounts() {
      const m = counts.reached;
      const vals = [counts.plus, counts.minus];
      const ps = [th.pPlus, th.pMinus];
      rows.forEach(function(r, i) {
        const f = m > 0 ? vals[i] / m : 0;
        r.fill.style.width = (f * 100).toFixed(2) + "%";
        r.count.textContent = fmtInt(vals[i]) + " 個";
        r.frac.textContent = m > 0 ? (f * 100).toFixed(1) + "%" : "—";
        if (th.reach === 0) {
          r.tick.style.display = "none";
          r.th.textContent = "理論 —";
        } else {
          r.tick.style.display = "";
          r.tick.style.left = (ps[i] * 100).toFixed(2) + "%";
          r.th.textContent = "理論 " + fmtPct(ps[i]);
        }
      });
      let s = "炉から出た原子 " + fmtInt(counts.emitted) + " 個。";
      const stopped = [];
      for (let k = 0; k < cfg.n - 1; k++) {
        if (cfg.devices[k].out !== "both") stopped.push(ORD[k] + "の吸収板で止まった原子 " + fmtInt(counts.absorbed[k]) + " 個");
      }
      if (stopped.length) s += stopped.join("、") + "。";
      if (cfg.n > 1) {
        s += "最後の装置に入った原子 " + fmtInt(m) + " 個（炉から出た原子の " + (counts.emitted > 0 ? (m / counts.emitted * 100).toFixed(1) + "%" : "—") + "、理論 " + fmtPct(th.reach) + "）。";
      }
      tally.textContent = s;
    }
    function renderAll() {
      th = theory(cfg);
      const ps = matchPreset();
      presetBtns.forEach(function(b, i) {
        b.setAttribute("aria-pressed", ps === PRESETS[i] ? "true" : "false");
      });
      fillDesc();
      nSel.value = String(cfg.n);
      devRows.forEach(function(r, k) {
        const d = cfg.devices[k];
        const used = k < cfg.n;
        const last = k === cfg.n - 1;
        r.row.hidden = !used;
        r.dirSel.value = d.dir;
        r.outSel.value = d.out;
        r.outLabel.hidden = last;
        r.outFinal.hidden = !last;
        r.angLabel.hidden = d.dir !== "a";
        r.ang.value = String(d.angle);
        r.angText.textContent = "θ = " + d.angle + "°";
      });
      draw();
      if (th.reach === 0) {
        theoryTexts[0].textContent = "—";
        theoryTexts[1].textContent = "—";
      } else {
        theoryTexts[0].textContent = fmtPct(th.pPlus);
        theoryTexts[1].textContent = fmtPct(th.pMinus);
      }
      resLead.textContent = "";
      resLead.appendChild(document.createTextNode("最後の装置 "));
      appendName(resLead, cfg.devices[cfg.n - 1]);
      resLead.appendChild(document.createTextNode(sepAfter(cfg.devices[cfg.n - 1]) + "に入った原子のうち、各出口から出た割合"));
      fillNote(th, ps);
      renderCounts();
    }
    function applyEvents(ev) {
      counts.emitted++;
      for (let k = 0; k < ev.length; k++) {
        const e = ev[k];
        if (e.final) {
          counts.reached++;
          if (e.type === "plus") counts.plus++;
          else counts.minus++;
        } else if (e.absorbed) {
          counts.absorbed[k]++;
        }
      }
    }
    function buildPath(ev) {
      const pts = [{ x: geo.srcX, y: CY, hide: false }];
      for (let k = 0; k < ev.length; k++) {
        const e = ev[k];
        const b = geo.boxes[k];
        const xe = b.x + b.w;
        pts.push({ x: b.x, y: CY, hide: false });
        if (e.type === "both") {
          pts.push({ x: xe, y: CY, hide: true });
          continue;
        }
        const y = e.type === "plus" ? CY - DY : CY + DY;
        pts.push({ x: xe, y, hide: true });
        if (e.final) pts.push({ x: xe + 13, y, hide: false });
        else if (e.absorbed) pts.push({ x: xe + 24, y, hide: false });
        else pts.push({ x: xe + 13, y, hide: false });
      }
      let total = 0;
      for (let i = 1; i < pts.length; i++) {
        total += Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y);
        pts[i].s = total;
      }
      pts[0].s = 0;
      return { pts, total };
    }
    function emit(n, animate) {
      if (animate && geo && dotLayer) {
        const ev = runAtom(cfg, rng);
        const path = buildPath(ev);
        const rate = sender ? Number(speedSelect.value) : 0;
        const dur = sender && sender.running ? [1.3, 0.7, 0.7][rate] || 1 : 1.2;
        const el = svgEl("circle", { r: 4, class: P + "atom", cx: geo.srcX, cy: CY }, dotLayer);
        atoms.push({ el, ev, pts: path.pts, total: path.total, dist: 0, speed: geo.used / dur });
        return;
      }
      for (let k = 0; k < n; k++) applyEvents(runAtom(cfg, rng));
      renderCounts();
    }
    function frame(dt) {
      if (!atoms.length) return false;
      let changed = false;
      const keep = [];
      for (const a of atoms) {
        a.dist += a.speed * dt;
        if (a.dist >= a.total) {
          applyEvents(a.ev);
          a.el.remove();
          changed = true;
          continue;
        }
        let i = 1;
        while (i < a.pts.length - 1 && a.pts[i].s < a.dist) i++;
        const p0 = a.pts[i - 1];
        const p1 = a.pts[i];
        const t = (a.dist - p0.s) / Math.max(1e-6, p1.s - p0.s);
        a.el.setAttribute("cx", (p0.x + (p1.x - p0.x) * t).toFixed(1));
        a.el.setAttribute("cy", (p0.y + (p1.y - p0.y) * t).toFixed(1));
        a.el.style.visibility = p1.hide ? "hidden" : "visible";
        keep.push(a);
      }
      atoms = keep;
      if (changed) renderCounts();
      return atoms.length > 0;
    }
    function flushAtoms() {
      if (!atoms.length) return;
      for (const a of atoms) {
        applyEvents(a.ev);
        a.el.remove();
      }
      atoms = [];
      renderCounts();
    }
    function dropAtoms() {
      for (const a of atoms) a.el.remove();
      atoms = [];
    }
    function resetCounts() {
      dropAtoms();
      rng = makeRng(SEED);
      zeroCounts();
      renderCounts();
    }
    function configChanged() {
      dropAtoms();
      rng = makeRng(SEED);
      zeroCounts();
      renderAll();
    }
    observeWidth(stage, function(w) {
      width = w;
      renderAll();
    });
    if (!geo) renderAll();
  }
  return __toCommonJS(sg_sequence_exports);
})();
(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};if(Q.register)Q.register("sg-sequence",__qi_module);else Q.modules["sg-sequence"]=__qi_module;})();
