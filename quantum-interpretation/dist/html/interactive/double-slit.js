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

  // interactive/double-slit.js
  var double_slit_exports = {};
  __export(double_slit_exports, {
    mount: () => mount
  });

  // interactive/ch02-common.js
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

  // interactive/double-slit.js
  var P = "qi-double-slit-";
  var S = 1;
  var WENV = 4;
  var XR = 8;
  var XV = 7;
  var BIN = 0.1;
  var NB = Math.round(2 * XV / BIN);
  var MAXN = 1e5;
  var SNAP = [10, 100, 1e3, 1e4];
  var SEED = 1989;
  var MODES = [
    {
      key: "both",
      label: "両方のスリットを開ける",
      note: "両方のスリットが開いていて、電子がどちらを通ったかを区別する手段がない。個々の電子の到着位置を前もって言い当てる方法は知られていないが、到着点が増えると、その分布は干渉縞の強度分布（青い線）に近づいていく。"
    },
    {
      key: "one",
      label: "片方のスリットを閉じる",
      note: "片方のスリットを閉じると、縞は消え、なだらかな分布だけが残る。両方のスリットを開けたときにはほとんど電子が来なかった暗い縞の位置にも、電子が来る。この計算では、どちらのスリットを閉じても分布は同じである。スリットを通り抜ける電子の数は減るが、ここでは到着した電子の数 N をそろえて分布の形を比べている。"
    },
    {
      key: "which",
      label: "両方開けたまま、どちらのスリットを通ったかを検出する",
      note: "両方のスリットを開けたまま、各電子がどちらのスリットを通ったかを区別できるようにすると、縞は消える。分布は、片方ずつ開けたときの分布を足したものになる。"
    }
  ];
  function density(key, x) {
    const env = Math.exp(-(x / WENV) * (x / WENV));
    if (key !== "both") return env;
    const c = Math.cos(Math.PI * x / S);
    return c * c * env;
  }
  function integral(key) {
    const n = 16e3;
    const h = 2 * XR / n;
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
      }
    };
  }
  var TIER_MAX = [30, 300, 3e3, 1e4, 3e4, MAXN];
  var TIER_R = [2.6, 2, 1.3, 0.95, 0.75, 0.6];
  function tierOf(n) {
    let t = 0;
    while (t < TIER_MAX.length - 1 && n > TIER_MAX[t]) t++;
    return t;
  }
  function mount(container, ctx) {
    if (ctx.staticImg) ctx.staticImg.hidden = true;
    const root = htmlEl("div", { class: "qi-double-slit" }, container);
    const samplers = MODES.map(function(m, i) {
      return { sampler: makeSampler(m.key, SEED + i), Z: integral(m.key) };
    });
    const ys = new Float32Array(MAXN);
    let nY = 0;
    const rngY = makeRng(SEED + 100);
    function ensure(m) {
      samplers[modeIdx].sampler.ensure(m);
      while (nY < Math.min(m, MAXN)) ys[nY++] = rngY();
    }
    const TH_MAX = BIN / samplers[0].Z;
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
    function radiusOf(t) {
      const wf = Math.max(0.62, Math.min(1, W / 600));
      return Math.max(0.4, TIER_R[t] * wf);
    }
    function dotAlpha(n, r, w, h) {
      const layers = n * 4 * r * r * (2 * XV / w) / (samplers[0].Z * h);
      if (layers <= 1.3) return 1;
      return Math.max(0.12, 1 - Math.pow(0.08, 1 / layers));
    }
    const fs = htmlEl("fieldset", { class: P + "modes" }, root);
    htmlEl("legend", { text: "スリットの状態" }, fs);
    const radioName = P + "mode-" + Math.random().toString(36).slice(2, 8);
    MODES.forEach(function(m, i) {
      const lab = htmlEl("label", { class: P + "mode" }, fs);
      const inp = htmlEl("input", { type: "radio", name: radioName, value: m.key }, lab);
      if (i === modeIdx) inp.checked = true;
      htmlEl("span", { text: m.label }, lab);
      inp.addEventListener("change", function() {
        if (!inp.checked) return;
        modeIdx = i;
        setN(N);
        drawThumbs();
        renderNote();
      });
    });
    const stage = htmlEl("div", { class: P + "stage" }, root);
    const thumbsBox = htmlEl("div", { class: P + "thumbs" }, stage);
    const thumbs = SNAP.map(function(n) {
      const b = htmlEl(
        "button",
        { type: "button", class: P + "thumb", "aria-label": "N = " + fmtInt(n) + " のときのスクリーンを下に表示する" },
        thumbsBox
      );
      const cap = htmlEl("span", { class: P + "thumb-cap" }, b);
      htmlEl("i", { class: P + "var", text: "N" }, cap);
      cap.appendChild(document.createTextNode(" = " + fmtInt(n)));
      const cv = htmlEl("canvas", { class: P + "thumb-canvas", "aria-hidden": "true" }, b);
      b.addEventListener("click", function() {
        setRunning(false);
        setN(n);
      });
      return { n, cv };
    });
    htmlEl(
      "p",
      {
        class: P + "hint",
        text: "上の 4 コマは、到着した電子の数 N が 10、100、1,000、10,000 のときのスクリーンである。コマを選ぶと、下のスクリーンがその個数になる。"
      },
      stage
    );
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
    const bar = htmlEl("div", { class: P + "send" }, root);
    const btnRun = htmlEl("button", { type: "button", class: P + "btn " + P + "btn-run", "aria-pressed": "false", text: "開始" }, bar);
    const btnOne = htmlEl("button", { type: "button", class: P + "btn", text: "電子を 1 個送る" }, bar);
    const btnBatch = htmlEl("button", { type: "button", class: P + "btn", text: "100 個送る" }, bar);
    const speedLabel = htmlEl("label", { class: P + "speed" }, bar);
    htmlEl("span", { text: "速さ" }, speedLabel);
    const speed = htmlEl("select", null, speedLabel);
    const RATES = [10, 100, 1e3, 1e4];
    RATES.forEach(function(r, i) {
      htmlEl("option", { value: i, text: "毎秒 " + fmtInt(r) + " 個" }, speed);
    });
    speed.value = "1";
    const btnReset = htmlEl("button", { type: "button", class: P + "btn", text: "リセット" }, bar);
    const note = htmlEl("p", { class: P + "note" }, root);
    htmlEl(
      "p",
      {
        class: P + "hint",
        text: "これは計算機によるシミュレーションで、実験の写真ではない。到着位置は乱数で決めている。スリットの状態を切り替えると、その状態で同じ個数の電子が到着したときの様子を表示する。"
      },
      root
    );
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
        axis: v("--border-strong", "#c9c6bd")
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
          c.fillRect((x + XV) / (2 * XV) * w - r, m + ys[i] * (h - 2 * m) - r, d, d);
        }
      } else {
        const each = alpha < 1;
        if (!each) c.beginPath();
        for (let i = from; i < to; i++) {
          const x = xs[i];
          if (x <= -XV || x >= XV) continue;
          const px = (x + XV) / (2 * XV) * w;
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
      const R = [2, 1.4, 0.8, 0.5];
      thumbs.forEach(function(t, k) {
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
      if (N > 0) {
        c.fillStyle = colors.bar;
        for (let b = 0; b < NB; b++) {
          if (!counts[b]) continue;
          const hh = counts[b] / N / ymax * plotH;
          c.fillRect(b * bw, base - hh, bw, hh);
        }
      }
      c.strokeStyle = colors.axis;
      c.lineWidth = 1;
      c.beginPath();
      c.moveTo(0, base + 0.5);
      c.lineTo(W, base + 0.5);
      c.stroke();
      const key = MODES[modeIdx].key;
      const Z = samplers[modeIdx].Z;
      c.strokeStyle = key === "both" ? colors.blue : colors.orange;
      c.lineWidth = 2;
      c.lineJoin = "round";
      c.beginPath();
      const steps = Math.max(200, Math.round(W * 2));
      for (let i = 0; i <= steps; i++) {
        const x = -XV + 2 * XV * i / steps;
        const y = base - density(key, x) * BIN / Z / ymax * plotH;
        const px = i / steps * W;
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
        c.arc((x + XV) / (2 * XV) * W, m + ys[hl.i] * (screenH - 2 * m), 6, 0, 6.2832);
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
    const loop = createLoop(root, function(dt) {
      if (running) {
        const reduced = reducedMotion();
        acc += dt * RATES[Number(speed.value)];
        hold += dt;
        if (!reduced || hold >= 0.5) {
          hold = 0;
          const k = Math.floor(acc);
          acc -= k;
          if (k > 0) advance(k, !reduced && k <= 3);
        }
      }
      if (highlights.length) {
        for (const hl of highlights) hl.age += dt;
        highlights = highlights.filter(function(hl) {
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
    btnRun.addEventListener("click", function() {
      setRunning(!running);
    });
    btnOne.addEventListener("click", function() {
      advance(1, !reducedMotion());
      loop.setWanted(true);
    });
    btnBatch.addEventListener("click", function() {
      advance(100, false);
    });
    btnReset.addEventListener("click", function() {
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
      thumbs.forEach(function(t) {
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
    observeWidth(root, function() {
      const cs = getComputedStyle(root);
      const inner = root.clientWidth - parseFloat(cs.paddingLeft || "0") - parseFloat(cs.paddingRight || "0");
      resize(Math.floor(inner));
    });
    if (!W) resize(320);
    if (ctx.onThemeChange) ctx.onThemeChange(redrawAll);
  }
  return __toCommonJS(double_slit_exports);
})();
(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};if(Q.register)Q.register("double-slit",__qi_module);else Q.modules["double-slit"]=__qi_module;})();
