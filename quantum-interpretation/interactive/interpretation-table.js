// 解釈の比較表（図 fig:17-table）。
//
// 行が立場、列が比較の項目の表。内容はすべて figures/src/fig_17_table_data.json から読む
// （静止図 figures/src/fig_17_table.py、本文の表 tbl:17-table-a〜c と共通のデータ）。
// セルの文面と、行・列の名前は、このファイルには書かない。JSON の中身に依存する規則は、
// すぐ下の「JSON に依存する規則」にまとめてある。JSON を変えたときに直すのは、そこだけである。
//
// 機能：
//   - セルを押すと、説明（detail）と根拠（refs。本書のラベルをリンクにする）を表示する。
//   - 「三つ組で捨てるもの」「局所的友好性で捨てる仮定」で立場を絞り込む（外れた立場は淡く表示する）。
//   - 列の見出しを押すと、その列の内容が同じ立場をまとめて並べる。
//   - 二つの立場を選ぶと、表の語句が異なる項目を示す。
//   - 静止図と同じ二点（予言が異なる立場、(A) を捨てる立場）のセルに、淡い橙と青の地を付ける
//     （キャプションがこの色に触れている）。選択や相違の印には色相を使わず、枠線と記号で示す。
// 幅による表示の切り替え（図の幅で決める）：
//   - 広い（1000px 以上）：全 11 列。
//   - 中間：列の三つのまとまりを切り替える（「すべての列」は横スクロール）。
//   - 狭い（540px 未満）：立場を一つ選んでその行を縦に並べる表示と、項目を一つ選んで全立場を並べる表示。
// 初期状態は、静止図と同じ内容（JSON の順、絞り込みなし、何も選んでいない）。
// スタイルは同名の interpretation-table.css（ビルドが自動で読み込む）。

import data from "../figures/src/fig_17_table_data.json";

const P = "qi-interpretation-table-";
let serial = 0;

/* ======================================================================
   JSON に依存する規則（JSON が変わったら、ここを直す）
   ====================================================================== */

// 列のまとまり。静止図 fig_17_table.py の groups と同じく、列の番号で区切る（to は含まない）。
// 最後のまとまりの to より後ろに列が増えたときは、最後のまとまりに入れる。
const GROUPS = [
  { name: "基本の立場", from: 0, to: 4 },
  { name: "不可能性定理と友人との関係", from: 4, to: 8 },
  { name: "測定の扱いと課題", from: 8, to: 11 },
];

// 絞り込み。column は JSON の列 id。立場がどの選択肢に入るかは、その列のセルの short に
// test の正規表現が合う（かつ unless に合わない）かどうかで決める。合うものすべてに入る
// （但し書きの中に記号が現れる場合も含む）。どれにも合わない立場は「その他」に入る。
// 並べ替えのときのまとまりの順も、この表の順に従う。
const FILTERS = [
  {
    column: "trilemma",
    options: [
      { key: "M1", label: "M1", test: /M1/, unless: /前提/, desc: "M1：状態ベクトルによる記述は完全である。" },
      { key: "M2", label: "M2", test: /M2/, unless: /前提/, desc: "M2：状態ベクトルは常に要請4（線形なユニタリ発展）に従う。" },
      { key: "M3", label: "M3", test: /M3/, unless: /前提/, desc: "M3：測定は、ただ一つの確定した結果をもたらす。" },
      {
        key: "premise", label: "三つ組の前提を受け入れない", test: /前提/,
        desc: "三つ組の前提：状態ベクトルは、観測者から独立した物理的状況の記述である。",
      },
    ],
  },
  {
    column: "lf",
    options: [
      { key: "A", label: "(A)", test: /[(（]A[)）]/, desc: "(A)：観測された事象の絶対性。" },
      { key: "L", label: "(L)", test: /[(（]L[)）]/, desc: "(L)：局所性。" },
      { key: "I", label: "(I)", test: /[(（]I[)）]/, desc: "(I)：測定の独立性。" },
      {
        key: "universal", label: "量子力学の普遍的な適用", test: /普遍的/,
        desc: "量子力学の普遍的な適用：友人ほどの大きさの系にも量子力学が成り立つ。",
      },
    ],
  },
];
const OTHER = { key: "other", label: "その他", desc: "その他：上の選択肢のどれにも分類できない語句の立場。" };

// 地の色による強調。静止図 fig_17_table.py と同じ規則（列 id と、short の書き出し）で決める。
// キャプションの「橙色のセル」「青色のセル」に当たる。label は凡例に書く説明。
const EMPHASIS = [
  { column: "prediction", test: /^異なる/, tone: "orange", toneName: "橙", label: "標準的な量子力学と予言が異なる立場" },
  { column: "lf", test: /^[(（]A[)）]/, tone: "blue", toneName: "青", label: "局所的友好性の定理で (A) を捨てる立場" },
];

// 「本書で扱っていない」を表す short（淡く表示し、並べ替えでは最後に置く）
const EMPTY = /^[—–―-]$/;
// 読者に見せない注（データの書式についての注）
const NOTE_HIDDEN = /\b(short|detail|refs)\b/;
// 行の short に付く印。この印の付いた行の名前（括弧書きを除く）を含む注に、同じ印を付けて示す。
const DAGGER = "†";

// ラベルの種別（build/qibook/core.py の LABEL_KIND_NAMES と同じ）
const KIND_NAMES = {
  ch: "章", sec: "節", eq: "式", fig: "図", tbl: "表",
  def: "定義", post: "要請", thm: "定理", ex: "例",
};

// 表示を切り替える幅（図の幅。px）
const NARROW_PX = 540;
const WIDE_PX = 1000;

/* ======================================================================
   小さな道具
   ====================================================================== */

// JSON の文字列はすべて textContent で入れる（HTML として解釈させない）
function H(tag, cls, parent, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls.split(" ").map((c) => P + c).join(" ");
  if (text != null) e.textContent = text;
  if (parent) parent.appendChild(e);
  return e;
}

function button(cls, parent, text) {
  const b = H("button", cls, parent, text);
  b.type = "button";
  return b;
}

const str = (v) => (typeof v === "string" ? v : v == null ? "" : String(v));
const norm = (s) => str(s).replace(/\s+/g, " ").trim();
// 表示用の整形：ASCII で書かれたケット |+> を |+⟩ にする（interactive/README.md の 8）
const show = (s) => str(s).replace(/\|([^|<>\s]{1,4})>/g, "|$1⟩");
const isEmpty = (s) => !s || EMPTY.test(s);

// 行・列の一覧を取り出す（id のないもの、id が重複するものは除く）
function entries(list) {
  const out = [];
  const seen = new Set();
  (Array.isArray(list) ? list : []).forEach((x) => {
    if (!x || typeof x !== "object" || x.id == null) return;
    const id = str(x.id);
    if (seen.has(id)) return;
    seen.add(id);
    const name = norm(x.name) || norm(x.short) || id;
    out.push({ id, name, short: norm(x.short) || name, chapter: str(x.chapter) });
  });
  return out;
}

/* ---- 根拠のラベル → リンク ---- */

// 「種別:章-名前」（章は 2 桁の番号か、付録の英大文字）。章のラベルは「ch:15」の形。
function parseLabel(label) {
  const m = /^([a-z]+):([0-9]{1,2}|[A-Z])(?:-|$)/.exec(label);
  return m ? { kind: m[1], ch: m[2] } : null;
}

function chapterName(ch) {
  if (/^[A-Z]$/.test(ch)) return "付録" + ch;
  const n = parseInt(ch, 10);
  return n === 0 ? "序章" : `第${n}章`;
}

function chapterFile(ch) {
  return /^[A-Z]$/.test(ch) ? `app${ch}.html` : `ch${("0" + ch).slice(-2)}.html`;
}

// 本文中の参照（a.ref）の番号から、本文と同じ書き方の表示を作る
function numberedText(kind, num) {
  if (kind === "ch") {
    if (/^[0-9]+$/.test(num)) return chapterName(num);
    return /^[A-Z]$/.test(num) ? "付録" + num : num;
  }
  if (kind === "sec") return `第${num}節`;
  if (kind === "eq") return "式" + (/^\(.*\)$/.test(num) ? num : `(${num})`);
  return (KIND_NAMES[kind] || "") + num;
}

// 文書内の a.ref を一度だけ調べ、ラベル → { href, num, title } の表を作る
let refIndexCache = null;
function refIndex() {
  if (refIndexCache) return refIndexCache;
  const map = new Map();
  document.querySelectorAll("a.ref[href]").forEach((a) => {
    const href = a.getAttribute("href") || "";
    const i = href.lastIndexOf("#");
    if (i < 0) return;
    let label = href.slice(i + 1);
    try { label = decodeURIComponent(label); } catch (e) { /* そのまま使う */ }
    const num = norm(a.textContent);
    if (!label || !num || map.has(label)) return;
    map.set(label, { href, num, title: a.getAttribute("title") || "" });
  });
  if (document.readyState !== "loading") refIndexCache = map;
  return map;
}

// ラベルから { href, text, title } を作る。リンク先が分からなければ href は null。
function resolveRef(label) {
  const p = parseLabel(label);
  const hit = refIndex().get(label);
  if (hit) {
    return { href: hit.href, text: p ? numberedText(p.kind, hit.num) : hit.num, title: hit.title };
  }
  const here = !!document.getElementById(label);
  if (!p) return { href: here ? "#" + label : null, text: label, title: "" };
  const where = chapterName(p.ch);
  const kind = KIND_NAMES[p.kind];
  return {
    href: here ? "#" + label : chapterFile(p.ch) + "#" + label,
    text: p.kind === "ch" ? where : `${where}の${kind || "項目"}`,
    title: "",
  };
}

function refLink(label, parent) {
  const r = resolveRef(label);
  const wrap = H("span", "ref-item", parent);
  if (r.href) {
    const a = H("a", "ref", wrap, r.text);
    a.setAttribute("href", r.href);
    if (r.title) a.title = r.title;
  } else {
    H("span", "ref", wrap, r.text);
  }
  if (r.title) H("span", "ref-title", wrap, `（${r.title}）`);
  return wrap;
}

/* ======================================================================
   mount
   ====================================================================== */

export function mount(container, ctx) {
  const cols = entries(data && data.columns);
  const rows = entries(data && data.rows);
  // 行か列がなければ表を作れない。例外を投げると、ビルド側のスクリプトが静止図に戻す。
  if (!cols.length || !rows.length) throw new Error("interpretation-table: データに行または列がない");

  const colById = new Map(cols.map((c) => [c.id, c]));
  const rowById = new Map(rows.map((r) => [r.id, r]));
  const colIndex = new Map(cols.map((c, j) => [c.id, j]));
  const rowIndex = new Map(rows.map((r, i) => [r.id, i]));

  // セル。欠けている項目は空の値で補う。
  const src = data && data.cells && typeof data.cells === "object" ? data.cells : {};
  const cells = new Map();
  const cellKey = (rid, cid) => rid + "\u0000" + cid;
  rows.forEach((r) => {
    const line = src[r.id] && typeof src[r.id] === "object" ? src[r.id] : {};
    cols.forEach((c) => {
      const x = line[c.id] && typeof line[c.id] === "object" ? line[c.id] : {};
      cells.set(cellKey(r.id, c.id), {
        short: norm(x.short),
        detail: norm(x.detail),
        refs: Array.isArray(x.refs) ? x.refs.filter((s) => typeof s === "string" && s) : [],
      });
    });
  });
  const cell = (rid, cid) => cells.get(cellKey(rid, cid));
  const shortText = (x) => (x.short ? show(x.short) : "（記載なし）");

  // 列のまとまり
  const groupOfCol = cols.map((c, j) => {
    const g = GROUPS.findIndex((G) => j >= G.from && j < G.to);
    return g >= 0 ? g : GROUPS.length - 1;
  });
  const groups = GROUPS.map((G, g) => ({ g, name: G.name })).filter((G) => groupOfCol.indexOf(G.g) >= 0);
  const isGroupStart = (j) => j > 0 && groupOfCol[j] !== groupOfCol[j - 1];

  // 絞り込みの分類。JSON にその列がなければ、その絞り込みは出さない。
  const filters = [];
  FILTERS.forEach((F) => {
    const col = colById.get(F.column);
    if (!col) return;
    const options = F.options.concat([OTHER]).map((o) => ({ ...o, count: 0 }));
    const cats = new Map();
    rows.forEach((r) => {
      const s = cell(r.id, col.id).short;
      let keys = F.options.filter((o) => o.test.test(s) && !(o.unless && o.unless.test(s))).map((o) => o.key);
      if (!keys.length) keys = [OTHER.key];
      cats.set(r.id, keys);
      options.forEach((o) => { if (keys.indexOf(o.key) >= 0) o.count++; });
    });
    filters.push({ col, options: options.filter((o) => o.count > 0), cats, chosen: new Set() });
  });
  const filterOfCol = (cid) => filters.find((F) => F.col.id === cid) || null;

  if (ctx && ctx.staticImg) ctx.staticImg.hidden = true;
  const uid = P + (++serial);
  const root = H("div", "root", container);
  root.classList.add("qi-interpretation-table");

  const st = {
    narrow: false,
    view: groups[0].g,     // 表示する列のまとまり（番号）または "all"
    viewAuto: true,        // 読者がまだ選んでいない（幅に応じて決める）
    axis: "row",           // 狭い表示：row ＝ 立場ごと、col ＝ 項目ごと
    row: rows[0].id,       // 狭い表示で選んでいる立場
    col: cols[0].id,       // 狭い表示で選んでいる項目
    sel: null,             // 選んだセル { r, c }
    sortCol: null,         // 並べ替えに使う列の id
    cmp: [],               // 比べる立場の id（2 つまで）
  };
  let rover = { r: rows[0].id, c: cols[0].id }; // Tab で入るセル（矢印キーで動く）

  /* ------------------------------------------------------------ 絞り込み */
  const filterBox = H("div", "filters", root);
  filters.forEach((F) => {
    const line = H("div", "filter", filterBox);
    line.setAttribute("role", "group");
    line.setAttribute("aria-label", `${F.col.name}で絞り込む`);
    H("span", "filter-name", line, F.col.name);
    const chips = H("span", "chips", line);
    F.allBtn = button("chip", chips, "すべて");
    F.allBtn.addEventListener("click", () => { F.chosen.clear(); update(); });
    F.options.forEach((o) => {
      o.btn = button("chip", chips);
      H("span", "chip-label", o.btn, o.label);
      H("span", "chip-count", o.btn, String(o.count));
      o.btn.title = o.desc;
      o.btn.addEventListener("click", () => {
        if (F.chosen.has(o.key)) F.chosen.delete(o.key); else F.chosen.add(o.key);
        update();
      });
    });
  });
  const status = H("div", "status", filterBox);
  status.setAttribute("role", "status");
  const statusCount = H("div", "status-count", status);
  const statusLegend = H("div", "status-legend", status);
  if (!filters.length) filterBox.hidden = true;

  const matches = (rid) => filters.every((F) =>
    !F.chosen.size || F.cats.get(rid).some((k) => F.chosen.has(k)));
  const filtering = () => filters.some((F) => F.chosen.size > 0);

  /* ------------------------------------------------------------ 表示の切り替え */
  // 広い表示：列のまとまり
  const viewBar = H("div", "bar viewbar", root);
  viewBar.setAttribute("role", "group");
  viewBar.setAttribute("aria-label", "表示する列");
  H("span", "bar-name", viewBar, "表示する列");
  const viewBtns = groups.map((G) => {
    const b = button("tab", viewBar, G.name);
    b.addEventListener("click", () => { st.view = G.g; st.viewAuto = false; update(); });
    return { view: G.g, b };
  });
  if (groups.length > 1) {
    const b = button("tab", viewBar, "すべての列");
    b.addEventListener("click", () => { st.view = "all"; st.viewAuto = false; update(); });
    viewBtns.push({ view: "all", b });
  } else {
    viewBar.hidden = true;
    st.view = "all";
  }

  // 狭い表示：立場ごと／項目ごと
  const narrowBar = H("div", "bar narrowbar", root);
  const axisGroup = H("div", "axis", narrowBar);
  axisGroup.setAttribute("role", "group");
  axisGroup.setAttribute("aria-label", "表の見方");
  const axisBtns = [
    { axis: "row", b: button("tab", axisGroup, "立場を選んで見る") },
    { axis: "col", b: button("tab", axisGroup, "項目を選んで見る") },
  ];
  axisBtns.forEach((a) => a.b.addEventListener("click", () => { st.axis = a.axis; update(); }));
  const pick = H("div", "pick", narrowBar);
  const pickLabel = H("label", "pick-name", pick);
  pickLabel.htmlFor = uid + "-pick";
  const prevBtn = button("step", pick, "◀");
  const select = H("select", "select", pick);
  select.id = uid + "-pick";
  const nextBtn = button("step", pick, "▶");
  const pickFull = H("div", "pick-full", narrowBar);
  select.addEventListener("change", () => choose(select.value));
  prevBtn.addEventListener("click", () => step(-1));
  nextBtn.addEventListener("click", () => step(+1));

  // 狭い表示で、立場（または項目）を選ぶ。セルを選んでいれば、同じ項目（立場）のセルに移す。
  function choose(id) {
    if (st.axis === "row" && rowById.has(id)) {
      st.row = id;
      if (st.sel) st.sel = { r: id, c: st.sel.c };
    } else if (st.axis === "col" && colById.has(id)) {
      st.col = id;
      if (st.sel) st.sel = { r: st.sel.r, c: id };
    }
    update();
  }
  function step(d) {
    const ids = st.axis === "row" ? rowOrder().map((r) => r.id) : cols.map((c) => c.id);
    const i = ids.indexOf(st.axis === "row" ? st.row : st.col);
    choose(ids[(i + d + ids.length) % ids.length]);
  }

  /* ------------------------------------------------------------ 並び順 */
  const sortLine = H("div", "sortline", root);
  const sortText = H("span", "sort-text", sortLine);
  const sortReset = button("btn", sortLine, "本書の順に戻す");
  sortReset.addEventListener("click", () => { st.sortCol = null; update(); });

  // 並べ替えのまとまり。絞り込みに使う列は分類ごと、ほかの列は語句ごとにまとめる。
  function sortKey(rid, cid) {
    const s = cell(rid, cid).short;
    if (isEmpty(s)) return "\u0000empty";
    const F = filterOfCol(cid);
    return F ? "\u0000cat:" + F.cats.get(rid)[0] : s;
  }
  function rowOrder() {
    const cid = st.sortCol;
    if (!cid || !colById.has(cid)) return rows.slice();
    const F = filterOfCol(cid);
    const first = new Map(); // まとまり → 最初に現れる行の番号
    rows.forEach((r, i) => { const k = sortKey(r.id, cid); if (!first.has(k)) first.set(k, i); });
    const rank = (r) => {
      const s = cell(r.id, cid).short;
      const empty = isEmpty(s) ? 1 : 0;
      const cat = F ? F.options.findIndex((o) => o.key === F.cats.get(r.id)[0]) : 0;
      return [empty, cat, first.get(sortKey(r.id, cid)), rowIndex.get(r.id)];
    };
    return rows.slice().sort((a, b) => {
      const x = rank(a), y = rank(b);
      for (let k = 0; k < x.length; k++) if (x[k] !== y[k]) return x[k] - y[k];
      return 0;
    });
  }

  /* ------------------------------------------------------------ 表 */
  const scroll = H("div", "scroll", root);
  const table = H("table", "table", scroll);
  const thead = H("thead", "", table);
  const headRow = H("tr", "", thead);
  const corner = H("th", "corner", headRow, "立場");
  corner.scope = "col";
  const headEls = cols.map((c, j) => {
    const th = H("th", "colhead" + (isGroupStart(j) ? " gstart" : ""), headRow);
    th.scope = "col";
    const b = button("colbtn", th);
    H("span", "colbtn-label", b, show(c.short));
    const mark = H("span", "colbtn-mark", b);
    b.title = `${c.name}（押すと、この列の内容が同じ立場をまとめて並べる）`;
    b.addEventListener("click", () => { st.sortCol = st.sortCol === c.id ? null : c.id; update(); });
    return { th, b, mark };
  });

  const tbody = H("tbody", "", table);
  const usedTones = new Set(); // 実際に地の色を付けた強調（凡例に書く）
  const toneOf = (cid, short) => EMPHASIS.find((e) => e.column === cid && e.test.test(norm(short))) || null;
  const rowEls = new Map();
  const cellEls = new Map();
  rows.forEach((r) => {
    const tr = H("tr", "row", tbody);
    const th = H("th", "rowhead", tr);
    th.scope = "row";
    const name = H("span", "rowname", th, show(r.short));
    name.title = r.name;
    const mark = H("span", "rowmark", th);
    const cmpLabel = H("label", "cmp", th);
    const cmp = H("input", "", cmpLabel);
    cmp.type = "checkbox";
    cmp.setAttribute("aria-label", `${r.name}を、比べる立場に選ぶ`);
    H("span", "", cmpLabel, "比べる");
    cmp.addEventListener("change", () => {
      st.cmp = st.cmp.filter((id) => id !== r.id);
      if (cmp.checked) st.cmp.push(r.id);
      if (st.cmp.length > 2) st.cmp.shift(); // 3 つ目を選んだら、最初に選んだものを外す
      update();
    });
    rowEls.set(r.id, { tr, th, mark, cmp });

    cols.forEach((c, j) => {
      const x = cell(r.id, c.id);
      const td = H("td", "cellbox" + (isGroupStart(j) ? " gstart" : ""), tr);
      const tone = toneOf(c.id, x.short);
      const b = button("cell" + (isEmpty(x.short) ? " cell-empty" : "") + (tone ? " tone-" + tone.tone : ""), td);
      if (tone) usedTones.add(tone);
      b.tabIndex = -1;
      H("span", "cell-k", b, show(c.short));
      H("span", "cell-v", b, shortText(x));
      const diff = H("span", "cell-diff", b);
      H("span", "", diff, "≠").setAttribute("aria-hidden", "true");
      H("span", "sr", diff, "（比べている立場と語句が異なる）");
      diff.hidden = true;
      b.addEventListener("click", () => selectCell(r.id, c.id, true));
      b.addEventListener("focus", () => setRover(r.id, c.id));
      b.addEventListener("keydown", (ev) => onCellKey(ev, r.id, c.id));
      cellEls.set(cellKey(r.id, c.id), { td, b, diff });
    });
  });

  function setRover(rid, cid) {
    const old = cellEls.get(cellKey(rover.r, rover.c));
    if (old) old.b.tabIndex = -1;
    rover = { r: rid, c: cid };
    cellEls.get(cellKey(rid, cid)).b.tabIndex = 0;
  }

  // いま表示している列と行
  const isCard = () => st.narrow && st.axis === "row";
  function visibleCols() {
    if (isCard()) return cols;
    if (st.narrow) return cols.filter((c) => c.id === st.col);
    return st.view === "all" ? cols : cols.filter((c, j) => groupOfCol[j] === st.view);
  }
  function visibleRows() {
    const order = rowOrder();
    return isCard() ? order.filter((r) => r.id === st.row) : order;
  }

  // 矢印キーでセルを移る。立場ごとの表示（縦に並ぶ）では、上下で項目を移る。
  function onCellKey(ev, rid, cid) {
    const k = ev.key;
    let dr = 0, dc = 0;
    if (k === "ArrowLeft") dc = -1;
    else if (k === "ArrowRight") dc = 1;
    else if (k === "ArrowUp") dr = -1;
    else if (k === "ArrowDown") dr = 1;
    else return;
    if (isCard()) { dc = dr; dr = 0; }
    const vc = visibleCols(), vr = visibleRows();
    const j = vc.findIndex((c) => c.id === cid) + dc;
    const i = vr.findIndex((r) => r.id === rid) + dr;
    ev.preventDefault();
    if (i < 0 || i >= vr.length || j < 0 || j >= vc.length || (!dr && !dc)) return;
    cellEls.get(cellKey(vr[i].id, vc[j].id)).b.focus();
  }

  // セルを選ぶ。もう一度押すと選択を外す。選んだセルが見える表示に合わせる。
  function selectCell(rid, cid, toggle) {
    if (toggle && st.sel && st.sel.r === rid && st.sel.c === cid) {
      st.sel = null;
    } else {
      st.sel = { r: rid, c: cid };
      st.row = rid;
      st.col = cid;
      const g = groupOfCol[colIndex.get(cid)];
      if (!st.narrow && st.view !== "all" && st.view !== g) { st.view = g; st.viewAuto = false; }
    }
    update();
  }

  /* ------------------------------------------------------------ 説明 */
  // 地の色の凡例（色の名前を文字でも書く。色の付いたセルは、語句そのものが同じことを述べている）
  if (usedTones.size) {
    const legend = H("div", "legend", root);
    EMPHASIS.forEach((e) => {
      if (!usedTones.has(e)) return;
      const item = H("span", "legend-item", legend);
      H("span", "swatch swatch-" + e.tone, item).setAttribute("aria-hidden", "true");
      const col = colById.get(e.column);
      H("span", "", item, `${e.toneName}の地（「${show(col.short)}」の列）：${e.label}`);
    });
  }

  const hint = H("div", "hint", root);
  const HINT_TABLE = "セルを押すと、その説明と根拠を表示する。列の見出しを押すと、その列の内容が同じ立場をまとめて並べる。" +
    "キーボードでは、矢印キーでセルを移り、Enter で選ぶ。";
  const HINT_CARD = "項目を押すと、そのすぐ下に説明と根拠を表示する。もう一度押すと閉じる。";

  const panelHome = H("div", "panel-home", root);
  const panel = H("div", "panel", panelHome);
  panel.setAttribute("role", "region");
  panel.setAttribute("aria-live", "polite");
  panel.setAttribute("aria-label", "選んだセルの説明");
  let panelKey = null;

  function renderPanel() {
    const key = st.sel ? cellKey(st.sel.r, st.sel.c) : "";
    if (key === panelKey) return;
    panelKey = key;
    panel.textContent = "";
    panel.classList.toggle(P + "panel-empty", !st.sel);
    if (!st.sel) {
      H("p", "panel-hint", panel, "セルを選ぶと、ここに説明と根拠が出る。");
      return;
    }
    const r = rowById.get(st.sel.r), c = colById.get(st.sel.c), x = cell(r.id, c.id);
    const head = H("div", "panel-head", panel);
    const title = H("div", "panel-title", head);
    H("span", "panel-row", title, show(r.name));
    H("span", "panel-sep", title, "／");
    H("span", "panel-col", title, show(c.name));
    const close = button("close", head, "閉じる");
    close.addEventListener("click", () => {
      const at = cellEls.get(key);
      st.sel = null;
      update();
      if (at && at.b.offsetParent !== null) at.b.focus();
    });
    H("div", "panel-short", panel, shortText(x));
    H("p", "panel-detail", panel, x.detail ? show(x.detail) : "この項目の説明は、データに書かれていない。");
    if (x.refs.length) {
      const line = H("div", "panel-refs", panel);
      H("span", "panel-key", line, "根拠");
      x.refs.forEach((label) => refLink(label, line));
    }
    if (r.chapter) {
      const line = H("div", "panel-refs", panel);
      H("span", "panel-key", line, "この立場を扱う章");
      refLink(r.chapter, line);
    }
  }

  /* ------------------------------------------------------------ 立場の比較 */
  const compare = H("div", "compare", root);
  let compareKey = null;

  function differs(cid) {
    if (st.cmp.length < 2) return false;
    return cell(st.cmp[0], cid).short !== cell(st.cmp[1], cid).short;
  }

  function renderCompare() {
    const key = st.cmp.join("\u0000");
    if (key === compareKey) return;
    compareKey = key;
    compare.textContent = "";
    compare.hidden = !st.cmp.length;
    if (!st.cmp.length) return;
    const head = H("div", "compare-head", compare);
    const title = H("div", "compare-title", head);
    const stop = button("btn", head, "比べるのをやめる");
    stop.addEventListener("click", () => { st.cmp = []; update(); });
    const a = rowById.get(st.cmp[0]);
    if (st.cmp.length < 2) {
      title.textContent = `${show(a.name)}と比べる立場を、もう一つ選ぶ。`;
      return;
    }
    const b = rowById.get(st.cmp[1]);
    const diff = cols.filter((c) => differs(c.id));
    const same = cols.filter((c) => !differs(c.id));
    title.textContent = `${show(a.name)}と${show(b.name)}：${cols.length} 項目のうち ${diff.length} 項目で、表の語句が異なる。`;
    if (diff.length) {
      const wrap = H("div", "compare-scroll", compare);
      const t = H("table", "ctable", wrap);
      const hr = H("tr", "", H("thead", "", t));
      H("th", "", hr, "項目").scope = "col";
      H("th", "", hr, show(a.short)).scope = "col";
      H("th", "", hr, show(b.short)).scope = "col";
      const tb = H("tbody", "", t);
      diff.forEach((c) => {
        const tr = H("tr", "", tb);
        const th = H("th", "", tr, show(c.short));
        th.scope = "row";
        th.title = c.name;
        [a, b].forEach((r) => {
          const x = cell(r.id, c.id);
          const v = button("cvalue" + (isEmpty(x.short) ? " cell-empty" : ""), H("td", "", tr), shortText(x));
          v.title = "押すと、このセルの説明を表示する";
          v.addEventListener("click", () => selectCell(r.id, c.id, false));
        });
      });
    }
    if (same.length) {
      H("div", "compare-same", compare, "語句が同じ項目：" + same.map((c) => show(c.short)).join("、"));
    }
    H("div", "compare-note", compare,
      "比べているのは表の短い語句である。語句が同じでも、説明の内容は立場によって異なることがある。");
  }

  /* ------------------------------------------------------------ 注 */
  const notes = (Array.isArray(data && data.notes) ? data.notes : [])
    .map(norm).filter((s) => s && !NOTE_HIDDEN.test(s));
  const daggerNames = rows.filter((r) => r.short.indexOf(DAGGER) >= 0)
    .map((r) => r.name.replace(/[（(].*$/, "").trim()).filter(Boolean);
  if (notes.length || daggerNames.length) {
    const ul = H("ul", "notes", root);
    let explained = false;
    notes.forEach((s) => {
      const li = H("li", "", ul);
      if (daggerNames.some((n) => s.indexOf(n) >= 0)) {
        H("span", "note-mark", li, DAGGER);
        explained = true;
      }
      H("span", "", li, show(s));
    });
    // † を説明する注が JSON にないときは、行の正式な名前を示す
    if (!explained) {
      rows.filter((r) => r.short.indexOf(DAGGER) >= 0).forEach((r) => {
        const li = H("li", "", ul);
        H("span", "note-mark", li, DAGGER);
        H("span", "", li, show(r.name));
      });
    }
  }

  /* ------------------------------------------------------------ 更新 */
  let orderKey = null;
  let selectKey = null;

  function update() {
    const card = isCard();
    const single = st.narrow && !card;
    const active = filtering();
    root.classList.toggle(P + "narrow", st.narrow);
    root.classList.toggle(P + "card", card);
    root.classList.toggle(P + "single", single);
    root.classList.toggle(P + "all", !st.narrow && st.view === "all");
    root.classList.toggle(P + "filtering", active);

    // 絞り込み
    let nMatch = 0;
    rows.forEach((r) => { if (matches(r.id)) nMatch++; });
    filters.forEach((F) => {
      F.allBtn.setAttribute("aria-pressed", String(!F.chosen.size));
      F.options.forEach((o) => o.btn.setAttribute("aria-pressed", String(F.chosen.has(o.key))));
    });
    const conds = filters.filter((F) => F.chosen.size).map((F) =>
      `${F.col.name}＝${F.options.filter((o) => F.chosen.has(o.key)).map((o) => o.label).join(" または ")}`);
    statusCount.textContent = `該当する立場：${nMatch} / ${rows.length}` +
      (active ? `（条件：${conds.join("、かつ、")}）` : "（絞り込みなし）");
    statusLegend.textContent = "";
    if (active) {
      filters.forEach((F) => F.options.forEach((o) => {
        if (F.chosen.has(o.key) && o.desc) H("div", "", statusLegend, o.desc);
      }));
      H("div", "", statusLegend,
        (nMatch ? "該当しない立場は、淡く表示している。" : "条件に合う立場はない。") +
        "該当するかどうかは、その列の表の語句に記号が現れるかどうかで決めている（但し書きの中の記号も含む）。");
    }

    // 表示の切り替え
    viewBar.hidden = st.narrow || groups.length < 2;
    narrowBar.hidden = !st.narrow;
    viewBtns.forEach((v) => v.b.setAttribute("aria-pressed", String(v.view === st.view)));
    axisBtns.forEach((a) => a.b.setAttribute("aria-pressed", String(a.axis === st.axis)));

    // 並び順
    const order = rowOrder();
    const newOrderKey = order.map((r) => r.id).join("\u0000");
    if (newOrderKey !== orderKey) {
      orderKey = newOrderKey;
      order.forEach((r) => tbody.appendChild(rowEls.get(r.id).tr));
    }
    const sortCol = st.sortCol ? colById.get(st.sortCol) : null;
    sortText.textContent = !sortCol
      ? "並び順：本書で扱った順"
      : filterOfCol(sortCol.id)
        ? `並び順：「${show(sortCol.name)}」を、上の絞り込みと同じ分け方でまとめた順（太い線がまとまりの区切り）`
        : `並び順：「${show(sortCol.name)}」の内容が同じ立場をまとめた順（太い線がまとまりの区切り）`;
    hint.textContent = card ? HINT_CARD : HINT_TABLE;
    sortReset.hidden = !sortCol;
    sortLine.hidden = card && !sortCol;

    // 狭い表示の選択肢
    if (st.narrow) {
      const list = st.axis === "row" ? order : cols;
      const cur = st.axis === "row" ? st.row : st.col;
      const what = st.axis === "row" ? "立場" : "項目";
      pickLabel.textContent = what;
      prevBtn.setAttribute("aria-label", `前の${what}`);
      nextBtn.setAttribute("aria-label", `次の${what}`);
      const key = st.axis + "\u0001" + newOrderKey + "\u0001" +
        (st.axis === "row" && active ? rows.map((r) => (matches(r.id) ? 1 : 0)).join("") : "");
      if (key !== selectKey) {
        selectKey = key;
        select.textContent = "";
        const add = (parent, x) => {
          const o = H("option", "", parent,
            (st.axis === "row" && active && matches(x.id) ? "✓ " : "") + show(x.short));
          o.value = x.id;
        };
        if (st.axis === "col" && groups.length > 1) {
          groups.forEach((G) => {
            const og = H("optgroup", "", select);
            og.label = G.name;
            cols.forEach((c, j) => { if (groupOfCol[j] === G.g) add(og, c); });
          });
        } else {
          list.forEach((x) => add(select, x));
        }
      }
      select.value = cur;
      const curItem = st.axis === "row" ? rowById.get(cur) : colById.get(cur);
      pickFull.textContent = show(curItem.name);
    }

    // 行
    const vis = new Set(visibleCols().map((c) => c.id));
    let prevKey = null;
    order.forEach((r) => {
      const el = rowEls.get(r.id);
      const m = matches(r.id);
      const k = sortCol ? sortKey(r.id, sortCol.id) : null;
      el.tr.hidden = card && r.id !== st.row;
      el.tr.classList.toggle(P + "match", active && m);
      el.tr.classList.toggle(P + "nomatch", active && !m);
      el.tr.classList.toggle(P + "gsep", !!sortCol && prevKey !== null && k !== prevKey);
      el.tr.classList.toggle(P + "compared", st.cmp.indexOf(r.id) >= 0);
      prevKey = k;
      el.mark.textContent = !active ? "" : m ? "✓ 該当" : "対象外";
      el.cmp.checked = st.cmp.indexOf(r.id) >= 0;
    });

    // 列の見出し
    cols.forEach((c, j) => {
      const el = headEls[j];
      const on = st.sortCol === c.id;
      el.th.hidden = !vis.has(c.id);
      el.th.classList.toggle(P + "sorted", on);
      el.th.classList.toggle(P + "diffcol", differs(c.id));
      el.b.setAttribute("aria-pressed", String(on));
      el.mark.textContent = on ? "まとめ中" : "⇅";
    });

    // セル
    rows.forEach((r) => {
      const compared = st.cmp.length === 2 && st.cmp.indexOf(r.id) >= 0;
      cols.forEach((c) => {
        const el = cellEls.get(cellKey(r.id, c.id));
        const on = !!st.sel && st.sel.r === r.id && st.sel.c === c.id;
        const d = compared && differs(c.id);
        el.td.hidden = !vis.has(c.id);
        el.b.classList.toggle(P + "selected", on);
        el.b.setAttribute("aria-pressed", String(on));
        el.b.classList.toggle(P + "diff", d);
        el.diff.hidden = !d;
      });
    });

    // Tab で入るセルは、見えているセルにする
    const vr = visibleRows();
    if (!vis.has(rover.c) || !vr.some((r) => r.id === rover.r)) {
      const s = st.sel && vis.has(st.sel.c) && vr.some((r) => r.id === st.sel.r) ? st.sel : null;
      setRover(s ? s.r : vr[0].id, s ? s.c : visibleCols()[0].id);
    } else {
      setRover(rover.r, rover.c);
    }

    // 説明の場所：立場ごとの表示では選んだセルのすぐ下、それ以外では表の下
    renderPanel();
    const want = card && st.sel ? cellEls.get(cellKey(st.sel.r, st.sel.c)).td : panelHome;
    if (panel.parentNode !== want) want.appendChild(panel);
    panel.hidden = card && !st.sel; // 立場ごとの表示では、説明は選んだ項目の下にだけ出す

    renderCompare();
  }

  /* ------------------------------------------------------------ 幅に合わせる */
  function measure() {
    const w = root.clientWidth;
    if (!w) return;
    const narrow = w < NARROW_PX;
    let changed = narrow !== st.narrow;
    st.narrow = narrow;
    if (st.viewAuto && groups.length > 1) {
      const v = w >= WIDE_PX ? "all" : groups[0].g;
      if (v !== st.view) { st.view = v; changed = true; }
    }
    if (changed) update();
  }

  measure();
  update();
  // 幅の変化には次の描画の直前に応じる（ResizeObserver の通知の中で配置を変えると、
  // 通知が同じ描画のうちに終わらず、ブラウザがエラーを出すため）。
  let pending = 0;
  const onResize = () => {
    if (pending) return;
    pending = requestAnimationFrame(() => { pending = 0; measure(); });
  };
  if (typeof ResizeObserver === "function") {
    new ResizeObserver(onResize).observe(root);
  } else {
    window.addEventListener("resize", onResize);
  }
}
