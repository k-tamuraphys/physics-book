// 動作確認用のインタラクティブ図。interactive/README.md の規約どおりに書いた最小の例。
// 角度 θ をスライダーで動かすと、確率 cos²(θ/2), sin²(θ/2) の棒が変わる。
import "./sample-slider.css";

const NS = "http://www.w3.org/2000/svg";

function el(name, attrs, parent) {
  const e = document.createElementNS(NS, name);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
}

export function mount(container, { staticImg }) {
  if (staticImg) staticImg.hidden = true; // 静止図は消さずに隠す（失敗時にビルド側が戻す）

  const root = document.createElement("div");
  root.className = "qi-sample-slider";
  container.appendChild(root);

  const svg = el("svg", { viewBox: "0 0 360 200", role: "img", "aria-label": "測定結果の確率" }, root);
  el("line", { x1: 40, y1: 170, x2: 330, y2: 170, class: "axis" }, svg);
  const bars = [
    { x: 90, cls: "bar bar-plus", label: "+1" },
    { x: 210, cls: "bar bar-minus", label: "−1" },
  ].map((b) => {
    const rect = el("rect", { x: b.x, width: 70, y: 170, height: 0, class: b.cls }, svg);
    const name = el("text", { x: b.x + 35, y: 190, class: "label" }, svg);
    name.textContent = "結果 " + b.label;
    const value = el("text", { x: b.x + 35, y: 160, class: "value" }, svg);
    return { rect, value };
  });

  const row = document.createElement("label");
  row.className = "qi-sample-slider-row";
  const caption = document.createElement("span");
  const input = document.createElement("input");
  input.type = "range";
  input.min = "0";
  input.max = "360";
  input.step = "1";
  input.value = "60";
  row.appendChild(caption);
  row.appendChild(input);
  root.appendChild(row);

  function update() {
    const deg = Number(input.value);
    const th = (deg * Math.PI) / 180;
    const p = [Math.cos(th / 2) ** 2, Math.sin(th / 2) ** 2];
    caption.textContent = "角度 θ = " + deg + "°";
    bars.forEach((b, i) => {
      const h = 140 * p[i];
      b.rect.setAttribute("y", String(170 - h));
      b.rect.setAttribute("height", String(h));
      b.value.setAttribute("y", String(170 - h - 6));
      b.value.textContent = p[i].toFixed(3);
    });
  }
  input.addEventListener("input", update);
  update();
}
