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

  // interactive/mermin-square.js
  var mermin_square_exports = {};
  __export(mermin_square_exports, {
    mount: () => mount
  });
  var P = "qi-mermin-square-";
  function H(tag, cls, parent, html) {
    const e = document.createElement(tag);
    if (cls) e.className = cls.split(" ").map((c) => P + c).join(" ");
    if (html != null) e.innerHTML = html;
    if (parent) parent.appendChild(e);
    return e;
  }
  var hat = (ch) => `<span class="${P}hat${ch === "I" ? " " + P + "hat-cap" : ""}"><i>${ch}</i></span>`;
  var sig = (k) => `${hat("σ")}<sub><i>${k}</i></sub>`;
  var I = hat("I");
  var OT = `<span class="${P}ot">⊗</span>`;
  var OPS = [
    [{ html: sig("x") + OT + I, name: "σx⊗I" }, { html: I + OT + sig("x"), name: "I⊗σx" }, { html: sig("x") + OT + sig("x"), name: "σx⊗σx" }],
    [{ html: I + OT + sig("y"), name: "I⊗σy" }, { html: sig("y") + OT + I, name: "σy⊗I" }, { html: sig("y") + OT + sig("y"), name: "σy⊗σy" }],
    [{ html: sig("x") + OT + sig("y"), name: "σx⊗σy" }, { html: sig("y") + OT + sig("x"), name: "σy⊗σx" }, { html: sig("z") + OT + sig("z"), name: "σz⊗σz" }]
  ];
  var LINES = [
    { kind: "row", k: 0, cells: [0, 1, 2], want: 1 },
    { kind: "row", k: 1, cells: [3, 4, 5], want: 1 },
    { kind: "row", k: 2, cells: [6, 7, 8], want: 1 },
    { kind: "col", k: 0, cells: [0, 3, 6], want: 1 },
    { kind: "col", k: 1, cells: [1, 4, 7], want: 1 },
    { kind: "col", k: 2, cells: [2, 5, 8], want: -1 }
  ];
  var sgn = (v) => v > 0 ? "+1" : "−1";
  function enumerate() {
    const counts = [0, 0, 0, 0, 0, 0, 0];
    for (let m = 0; m < 512; m++) {
      let ok = 0;
      for (const L of LINES) {
        let prod = 1;
        for (const c of L.cells) prod *= m >> c & 1 ? -1 : 1;
        if (prod === L.want) ok++;
      }
      counts[ok]++;
    }
    return counts;
  }
  function mount(container, ctx) {
    if (ctx.staticImg) ctx.staticImg.hidden = true;
    const root = H("div", "root", container);
    root.classList.add("qi-mermin-square");
    const vals = [0, 0, 0, 0, 0, 0, 0, 0, 0];
    const grid = H("div", "grid", root);
    grid.setAttribute("role", "group");
    grid.setAttribute("aria-label", "マーミン–ペレスの魔方陣。9 つのマスに +1 か −1 を書き込む。");
    const cellBtns = [];
    const valueEls = [];
    const lineEls = [];
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++) {
        const idx = 3 * r + c;
        const b = H("button", "cell " + (c === 2 ? "cell-minus" : "cell-plus"), grid);
        b.type = "button";
        H("span", "op", b, OPS[r][c].html);
        valueEls[idx] = H("span", "value", b);
        b.addEventListener("click", () => {
          vals[idx] = vals[idx] === 1 ? -1 : 1;
          update();
        });
        b.addEventListener("keydown", (ev) => onKey(ev, r, c));
        cellBtns[idx] = b;
      }
      lineEls[r] = lineStatus(grid, LINES[r], "rowstat");
    }
    for (let c = 0; c < 3; c++) lineEls[3 + c] = lineStatus(grid, LINES[3 + c], "colstat");
    H("div", "corner", grid);
    function lineStatus(parent, L, cls) {
      const box = H("div", "stat " + cls, parent);
      H("div", "stat-op", box, `積 = ${L.want > 0 ? "+" : "−"}${I}`);
      const cur = H("div", "stat-cur", box);
      return { box, cur };
    }
    function onKey(ev, r, c) {
      const idx = 3 * r + c;
      const k = ev.key;
      let move = null;
      if (k === "ArrowLeft") move = [r, c - 1];
      else if (k === "ArrowRight") move = [r, c + 1];
      else if (k === "ArrowUp") move = [r - 1, c];
      else if (k === "ArrowDown") move = [r + 1, c];
      if (move) {
        const [rr, cc] = move;
        if (rr >= 0 && rr < 3 && cc >= 0 && cc < 3) cellBtns[3 * rr + cc].focus();
        ev.preventDefault();
        return;
      }
      if (k === "+" || k === "1" || k === "＋") vals[idx] = 1;
      else if (k === "-" || k === "−" || k === "ー" || k === "－") vals[idx] = -1;
      else if (k === "Delete" || k === "Backspace" || k === "0") vals[idx] = 0;
      else return;
      ev.preventDefault();
      update();
    }
    H(
      "div",
      "hint",
      root,
      "マスを押すと +1 が入り、もう一度押すと −1 に変わる。キーボードでは、矢印キーでマスを移り、+ と − で値を書き、Delete で消す。"
    );
    const summary = H("div", "summary", root);
    const countLine = H("div", "count", summary);
    const explain = H("div", "explain", summary);
    const buttons = H("div", "buttons", root);
    const btnPlus = H("button", "btn", buttons, "すべて +1 にする");
    const btnClear = H("button", "btn", buttons, "すべて消す");
    const btnEnum = H("button", "btn", buttons, "512 通りをすべて調べる");
    [btnPlus, btnClear, btnEnum].forEach((b) => {
      b.type = "button";
    });
    btnPlus.addEventListener("click", () => {
      vals.fill(1);
      update();
    });
    btnClear.addEventListener("click", () => {
      vals.fill(0);
      update();
    });
    const enumOut = H("div", "enum", root);
    enumOut.hidden = true;
    btnEnum.addEventListener("click", () => {
      const counts = enumerate();
      let max = 0;
      counts.forEach((n, k) => {
        if (n > 0) max = k;
      });
      const head = counts.map((n, k) => `<th scope="col">${k}</th>`).join("");
      const body = counts.map((n) => `<td>${n}</td>`).join("");
      enumOut.hidden = false;
      enumOut.innerHTML = `<div class="${P}enum-title">9 つのマスへの ±1 の書き込み方 2<sup>9</sup> = 512 通りを、成り立つ条件の数で分けた結果</div><div class="${P}enum-scroll"><table class="${P}table"><thead><tr><th scope="row">成り立つ条件の数</th>${head}</tr></thead><tbody><tr><th scope="row">書き込み方の数</th>${body}</tr></tbody></table></div><div class="${P}enum-note">6 つの条件がすべて成り立つ書き込み方は ${counts[6]} 通りである。成り立つ条件の数は最大で ${max} で、その書き込み方は ${counts[max]} 通りある。</div>`;
    });
    function update() {
      let filled = 0;
      vals.forEach((v, idx) => {
        if (v) filled++;
        const el = valueEls[idx];
        el.textContent = v ? sgn(v) : "?";
        el.classList.toggle(P + "value-empty", !v);
        const r = Math.floor(idx / 3), c = idx % 3;
        cellBtns[idx].setAttribute(
          "aria-label",
          `${r + 1} 行目 ${c + 1} 列目、${OPS[r][c].name}、` + (v ? `値 ${sgn(v)}` : "値はまだ書いていない")
        );
      });
      let ok = 0, ng = 0;
      LINES.forEach((L, k) => {
        const vs = L.cells.map((c) => vals[c]);
        const el = lineEls[k];
        el.box.classList.remove(P + "stat-ok", P + "stat-ng");
        if (vs.some((v) => !v)) {
          el.cur.innerHTML = `値の積<span class="${P}stat-val">未定</span>`;
          return;
        }
        const prod = vs[0] * vs[1] * vs[2];
        const good = prod === L.want;
        if (good) ok++;
        else ng++;
        el.box.classList.add(P + (good ? "stat-ok" : "stat-ng"));
        el.cur.innerHTML = `値の積<span class="${P}stat-val">${sgn(prod)} <span class="${P}mark" aria-hidden="true">${good ? "✓" : "✗"}</span><span class="${P}sr">${good ? "（条件が成り立つ）" : "（条件が成り立たない）"}</span></span>`;
      });
      if (filled < 9) {
        countLine.innerHTML = `値を書いたマス：${filled} / 9　成り立っている条件：${ok} / 6` + (ng ? `（成り立たない条件：${ng}）` : "");
        explain.innerHTML = filled === 0 ? "条件は 6 つある。各行の 3 つの値の積は +1、1 列目と 2 列目の 3 つの値の積は +1、3 列目の 3 つの値の積は −1 でなければならない。" : "残りのマスにも値を書いて、6 つの条件がすべて成り立つようにできるかを試してほしい。";
      } else {
        const all = vals.reduce((p, v) => p * v, 1);
        countLine.innerHTML = `成り立っている条件：${ok} / 6`;
        explain.innerHTML = `いまの 9 つの値の積は ${sgn(all)} である。` + (all > 0 ? "列の 3 つの条件がすべて成り立つには、この積が (+1)(+1)(−1) = −1 でなければならない。したがって、列の条件の少なくとも 1 つは成り立たない。" : "行の 3 つの条件がすべて成り立つには、この積が (+1)(+1)(+1) = +1 でなければならない。したがって、行の条件の少なくとも 1 つは成り立たない。") + (ok === 5 ? "成り立つ条件は 5 つが最大で、6 つすべてが成り立つ書き込み方はない。" : "");
      }
    }
    update();
  }
  return __toCommonJS(mermin_square_exports);
})();
(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};if(Q.register)Q.register("mermin-square",__qi_module);else Q.modules["mermin-square"]=__qi_module;})();
