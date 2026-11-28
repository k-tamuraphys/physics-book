// 数式を KaTeX で HTML に変換する（ビルド時に一括で実行）。
// 入力（stdin, JSON）: { macros: {"\\ket": "..."}, output: "htmlAndMathml"|"html", items: [{tex, display}] }
// 出力（stdout, JSON）: { version, results: [html, ...], errors: [{index, message}] }
'use strict';
const katex = require('katex');

let input = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (d) => { input += d; });
process.stdin.on('end', () => {
  const req = JSON.parse(input);
  const results = [];
  const errors = [];
  req.items.forEach((item, index) => {
    const opts = {
      displayMode: !!item.display,
      output: req.output || 'htmlAndMathml',
      macros: Object.assign({}, req.macros),  // KaTeX が書き換えることがあるので毎回コピーする
      strict: 'ignore',                        // \text{日本語} などで警告を出さない
      trust: false,
      throwOnError: true,
    };
    try {
      results.push(katex.renderToString(item.tex, opts));
    } catch (e) {
      errors.push({ index, message: String(e && e.message ? e.message : e) });
      opts.throwOnError = false;
      try {
        results.push(katex.renderToString(item.tex, opts));
      } catch (e2) {
        const esc = item.tex.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
        results.push('<span class="katex-error">' + esc + '</span>');
      }
    }
  });
  process.stdout.write(JSON.stringify({ version: katex.version, results, errors }));
});
