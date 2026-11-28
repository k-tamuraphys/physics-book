// 第2章のインタラクティブ図（sg-sequence, mz-interferometer, double-slit）が共有する小さな道具。
// 依存ライブラリなし。esbuild が各モジュールに取り込む。

export const SVG_NS = "http://www.w3.org/2000/svg";

/** SVG 要素を作る。attrs の値は文字列化して setAttribute する。 */
export function svgEl(name, attrs, parent) {
  const e = document.createElementNS(SVG_NS, name);
  if (attrs) for (const k in attrs) e.setAttribute(k, String(attrs[k]));
  if (parent) parent.appendChild(e);
  return e;
}

/** HTML 要素を作る。props のうち class/text 以外は属性として設定する。 */
export function htmlEl(tag, props, parent) {
  const e = document.createElement(tag);
  if (props) {
    for (const k in props) {
      const v = props[k];
      if (v === undefined || v === null) continue;
      if (k === "class") e.className = v;
      else if (k === "text") e.textContent = v;
      else e.setAttribute(k, String(v));
    }
  }
  if (parent) parent.appendChild(e);
  return e;
}

/** シード付きの擬似乱数（mulberry32）。同じシードなら同じ列になる。戻り値は [0, 1) の一様乱数を返す関数。 */
export function makeRng(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** 整数を 3 桁区切りで書く（1,234）。 */
export function fmtInt(n) {
  return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/** 確率 p（0〜1）を百分率で書く。整数になるときは小数点を付けない（50%、85.4%）。 */
export function fmtPct(p, digits) {
  const d = digits === undefined ? 1 : digits;
  const v = p * 100;
  const r = Math.round(v);
  if (Math.abs(v - r) < 1e-9) return r + "%";
  return v.toFixed(d) + "%";
}

/** 動きを減らす設定（prefers-reduced-motion）かどうか。 */
export function reducedMotion() {
  return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
}

/**
 * アニメーションのループ。setWanted(true) の間、target が画面内にあり、タブが表示されているときだけ
 * onFrame(dt) を呼ぶ（dt は秒。最大 0.1）。画面外では止まり、戻ると再開する。
 */
export function createLoop(target, onFrame) {
  let wanted = false;
  let visible = true;
  let raf = 0;
  let last = 0;

  function frame(t) {
    raf = 0;
    const dt = Math.max(0, Math.min(0.1, (t - last) / 1000));
    last = t;
    onFrame(dt);
    schedule();
  }
  function schedule() {
    if (raf || !wanted || !visible || document.hidden) return;
    raf = requestAnimationFrame(function (t) {
      if (!last || t - last > 250) last = t; // 止まっていた間の時間は進めない
      frame(t);
    });
  }
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(function (entries) {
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
    },
  };
}

/** 要素の幅が変わったら fn(幅) を呼ぶ。最初にも 1 回呼ぶ。 */
export function observeWidth(el, fn) {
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

/**
 * 粒子を送る操作部品（1 個送る／まとめて送る／連続で送る／リセット／速さ）と、その進行管理。
 *
 * opts:
 *   prefix    CSS クラスの接頭辞（"qi-sg-sequence-" など）
 *   noun      「原子」「光子」
 *   batch     まとめて送る個数
 *   rates     [{ label, perSec, animate }]
 *   emit(n, animate)  n 個を送る。animate が真なら 1 個ずつ動きを付けてよい（n は 1）
 *   frame(dt)         アニメーションを dt 秒進める。まだ動いているものがあれば true を返す
 *   reset()           計数を 0 に戻す
 */
export function createSender(root, opts) {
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
  opts.rates.forEach(function (r, i) {
    htmlEl("option", { value: i, text: r.label }, speed);
  });
  speed.value = String(opts.defaultRate || 0);
  const btnReset = htmlEl("button", { type: "button", class: p + "btn", text: "リセット" }, bar);

  let running = false;
  let acc = 0;
  let busy = false;

  const loop = createLoop(root, function (dt) {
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
    acc = v ? 1 : 0; // 押した直後に最初の 1 個が出る
    btnRun.setAttribute("aria-pressed", v ? "true" : "false");
    btnRun.textContent = v ? "止める" : "連続で送る";
    loop.setWanted(running || busy);
  }
  btnOne.addEventListener("click", function () {
    opts.emit(1, !reducedMotion());
    busy = true;
    loop.setWanted(true);
  });
  btnBatch.addEventListener("click", function () {
    opts.emit(opts.batch, false);
    loop.setWanted(true);
  });
  btnRun.addEventListener("click", function () {
    setRunning(!running);
  });
  btnReset.addEventListener("click", function () {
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
    },
  };
}
