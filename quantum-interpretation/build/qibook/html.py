"""HTML 版（章ごとのページ dist/html/ と、単一ファイル dist/book.html）の生成。

- 数式はビルド時に KaTeX で HTML に変換して埋め込む（閲覧時に JavaScript の数式
  エンジンを必要としない。必要なのは KaTeX の CSS とフォントだけで、これは
  dist/html/assets/katex/ に同梱する）。
- 生成物は外部ネットワークを一切参照しない（file:// で開ける）。
"""
import base64
import datetime
import html as htmllib
import json
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor

from .core import (
    BOX_KINDS, BUILD_DIR, CACHE_DIR, NODE, NODE_MODULES, ROOT, Div, Para, Plain, RawBlock, RawInline, Renderer,
    Span, Str, is_ja_letter, sha1, stringify, strip_private, table_natural_widths, table_rows, write_ast,
)

HTML_OPTS = ["--syntax-highlighting=none", "--email-obfuscation=none"]
ASSETS_DIR = os.path.join(BUILD_DIR, "assets")


def esc(s):
    return htmllib.escape(str(s), quote=True)


def js_embed(s):
    """<script> の中に埋め込んでも安全な形にする。"""
    return s.replace("</", "<\\/").replace("<!--", "<\\!--")


# --------------------------------------------------------------------------
# 数式
# --------------------------------------------------------------------------
class MathStore:
    """本文中の数式を集め、あとでまとめて KaTeX に渡す。"""

    def __init__(self, book):
        self.book = book
        self.items = []  # (tex, display)
        self.index = {}
        self.where = []
        self.rendered = {}  # output mode -> [html]

    def token(self, tex, display, where=None):
        key = (tex, bool(display))
        i = self.index.get(key)
        if i is None:
            i = len(self.items)
            self.index[key] = i
            self.items.append(key)
            self.where.append(where)
        return "@@QIM%06d@@" % i

    def render(self, output="htmlAndMathml"):
        if output in self.rendered:
            return self.rendered[output]
        log = self.book.log
        with open(os.path.join(NODE_MODULES, "katex/package.json"), encoding="utf-8") as f:
            version = json.load(f)["version"]
        macro_sig = sha1(json.dumps(self.book.macros, sort_keys=True))
        os.makedirs(CACHE_DIR, exist_ok=True)
        cache_path = os.path.join(CACHE_DIR, f"katex-{version}-{output}-{macro_sig[:10]}.json")
        cache = {}
        if os.path.exists(cache_path):
            try:
                with open(cache_path, encoding="utf-8") as f:
                    cache = json.load(f)
            except Exception:
                cache = {}
        keys = [sha1(("D" if d else "I") + tex) for tex, d in self.items]
        todo = [i for i, k in enumerate(keys) if k not in cache]
        if todo:
            req = {
                "macros": self.book.macros,
                "output": output,
                "items": [{"tex": self.items[i][0], "display": self.items[i][1]} for i in todo],
            }
            env = dict(os.environ, NODE_PATH=NODE_MODULES)
            p = subprocess.run([NODE, os.path.join(BUILD_DIR, "katex_render.js")],
                               input=json.dumps(req).encode("utf-8"), capture_output=True, env=env)
            if p.returncode != 0:
                raise RuntimeError("KaTeX の実行に失敗しました: " + p.stderr.decode("utf-8", "replace"))
            res = json.loads(p.stdout.decode("utf-8"))
            bad = set()
            for e in res["errors"]:
                i = todo[e["index"]]
                bad.add(i)
                tex = re.sub(r"\s+", " ", self.items[i][0])
                log.warn(f"数式を組めません（KaTeX）: {e['message']} ／ {tex[:120]}", self.where[i])
            for j, i in enumerate(todo):
                if i in bad:
                    cache["!" + keys[i]] = res["results"][j]  # エラーはキャッシュしない（毎回警告する）
                else:
                    cache[keys[i]] = res["results"][j]
            with open(cache_path + ".tmp", "w", encoding="utf-8") as f:
                json.dump({k: v for k, v in cache.items() if not k.startswith("!")}, f, ensure_ascii=False)
            os.replace(cache_path + ".tmp", cache_path)
        out = [cache.get(k) or cache.get("!" + k) for k in keys]
        self.rendered[output] = out
        return out

    def substitute(self, text, output="htmlAndMathml"):
        rendered = self.render(output)
        return re.sub(r"@@QIM(\d{6})@@", lambda m: rendered[int(m.group(1))], text)


# --------------------------------------------------------------------------
# AST → HTML 用 AST
# --------------------------------------------------------------------------
class HtmlRenderer(Renderer):
    target = "html"

    def __init__(self, book):
        super().__init__(book)
        self.math = MathStore(book)
        self.figures = {}  # 出力ファイル名 -> 元ファイルの絶対パス
        self.notes = []

    # ---- 参照 ----
    def href(self, entry):
        ch = entry["chapter"]
        return f"@@PAGE:{ch.slug}@@#{esc(entry['id'])}"

    def out_ref(self, e, text, label):
        if e is None:
            return [RawInline("html", f'<span class="undefined" title="未定義のラベル: {esc(label)}">{esc(text)}</span>')]
        if e.get("missing"):
            return [RawInline("html", f'<span class="ref pending" title="未執筆：{esc(e.get("title", ""))}">{esc(text)}</span>')]
        title = ""
        if e.get("title"):
            title = f' title="{esc(e["title"])}"'
        return [RawInline("html", f'<a class="ref" href="{self.href(e)}"{title}>{esc(text)}</a>')]

    def out_cite(self, keys, opt):
        parts = []
        for k in keys:
            r = self.book.refs.get(k)
            if r is None:
                self.log.warn(f"文献 {k} が book/refs/*.yaml に登録されていません", self.ch.where)
                parts.append(f'<span class="undefined" title="未登録の文献">{esc(k)}?</span>')
            else:
                tip = esc(_ref_tooltip(r))
                parts.append(f'<a class="cite" href="@@PAGE:references@@#ref-{esc(k)}" title="{tip}">{esc(r["label"])}</a>')
        body = "; ".join(parts)
        if opt:
            body += ", " + esc(opt)
        return [RawInline("html", f'<span class="cite-group">[{body}]</span>')]

    def out_raw_tex(self, x):
        s = x["c"][1]
        self.log.warn(f"本文中に生の TeX 命令があります（HTML 版ではそのまま表示）: {s.strip()[:60]}", self.ch.where)
        return [RawInline("html", f'<code class="raw-tex">{esc(s)}</code>')]

    # ---- 数式 ----
    def out_inline_math(self, tex, prev, nxt):
        cls = "math inline"
        if is_ja_letter(prev):
            cls += " ja-l"
        if is_ja_letter(nxt):
            cls += " ja-r"
        return [RawInline("html", f'<span class="{cls}">{self.math.token(tex, False, self.ch.where)}</span>')]

    def out_display_math(self, tex, qi):
        tok = self.math.token(tex, True, self.ch.where)
        if qi:
            return [RawInline(
                "html",
                f'<span class="math display numbered" id="{esc(qi["label"])}">'
                f'<span class="eq-body">{tok}</span><span class="eq-num">({esc(qi["num"])})</span></span>')]
        return [RawInline("html", f'<span class="math display"><span class="eq-body">{tok}</span></span>')]

    def math_ref(self, entry, text):
        return "\\text{%s}" % text

    # ---- 脚注 ----
    def begin_chapter(self, ch):
        self.notes = []

    def out_note(self, x):
        self.notes.append(x["c"])
        n = len(self.notes)
        slug = self.ch.slug
        return [RawInline(
            "html",
            f'<sup class="fnref"><a href="#fn-{slug}-{n}" id="fnref-{slug}-{n}" aria-label="脚注 {n}">{n}</a></sup>')]

    def end_chapter(self, ch, blocks):
        if self.notes:
            items = [RawBlock("html", '<p class="footnotes-title">脚注</p>')]
            for n, content in enumerate(self.notes, 1):
                items.append(Div(f"fn-{ch.slug}-{n}", ["footnote"], [
                    RawBlock("html", f'<span class="fn-num"><a href="#fnref-{ch.slug}-{n}" aria-label="本文へ戻る">{n}</a></span>'),
                    Div("", ["fn-body"], content),
                ]))
            blocks.append(RawBlock("html", '<section class="footnotes" aria-label="脚注">'))
            blocks.extend(items)
            blocks.append(RawBlock("html", "</section>"))
        return blocks

    # ---- 見出し ----
    def out_header(self, b):
        level, attr, inl = b["c"]
        num = (b.get("_qi") or {}).get("num")
        if num:
            inl = [RawInline("html", f'<span class="secnum">{esc(num)}</span>')] + inl
        b["c"] = [min(level, 5), attr, inl]
        return [b]

    # ---- ボックス ----
    def out_box(self, b):
        info = b["_qi"]
        kind = info["kind"]
        attr, content = b["c"]
        head = self.box_heading(info)
        if kind == "proof" and content and content[0]["t"] == "Para":
            content = [Para([Span("", ["box-title"], head)] + content[0]["c"])] + content[1:]
        else:
            content = [Div("", ["box-title"], [Plain(head)])] + content
        return [Div(attr[0], ["box", f"box-{kind}"], content)]

    # ---- 図 ----
    def figure_src(self, src):
        """図のファイルを登録し、src 属性に入れるトークンを返す（なければ None）。"""
        path = self.find_figure(src, [os.path.splitext(src)[1] or ".svg", ".svg", ".png"])
        if path is None:
            self.log.warn(f"図のファイルがありません: {src}", self.ch.where)
            return None, None
        name = os.path.basename(path)
        other = self.figures.get(name)
        if other and other != path:
            self.log.warn(f"同じ名前の図が複数あります: {name}", self.ch.where)
        self.figures[name] = path
        return f"@@FIG:{name}@@", path

    def out_figure(self, b):
        attr, caption, content = b["c"]
        qi = b.get("_qi") or {}
        cap_inl = []
        for blk in caption[1]:
            if blk["t"] in ("Plain", "Para"):
                if cap_inl:
                    cap_inl.append({"t": "Space"})
                cap_inl.extend(blk["c"])
        src = qi.get("src")
        body = ""
        if src:
            tok, path = self.figure_src(src)
            if tok:
                alt = f'図 {qi.get("num", "")}'
                size = _svg_size(path)
                dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
                body = f'<img src="{tok}" alt="{esc(alt)}"{dims} loading="lazy" decoding="async">'
            else:
                body = f'<div class="figure-missing">図のファイルがありません: {esc(src)}</div>'
        width = _css_width(qi.get("width"))
        style = f' style="--w:{width}"' if width else ""
        cls = "figure"
        data = ""
        badge = []
        name = qi.get("interactive")
        if name:
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
                self.log.warn(f"interactive=\"{name}\" の名前が不正です（英数字とハイフンのみ）", self.ch.where)
            else:
                cls += " interactive"
                data = f' data-interactive="{esc(name)}"'
                badge = [RawInline("html", '<span class="interactive-badge">操作できる図</span>')]
        out = [RawBlock("html", f'<figure class="{cls}" id="{esc(qi.get("id") or attr[0])}"{data}>\n'
                                f'<div class="figure-body"{style}>{body}</div>')]
        if not src:  # 画像以外の内容を持つ図（通常は生じない）
            out.extend(content)
        label = [RawInline("html", f'<span class="caption-label">図 {esc(qi.get("num", ""))}</span>')]
        out.append(RawBlock("html", "<figcaption>"))
        out.append(Plain(label + cap_inl + badge))
        out.append(RawBlock("html", "</figcaption>\n</figure>"))
        return out

    def out_inline_image(self, x):
        attr, alt, (src, _title) = x["c"]
        if re.match(r"[a-z]+://", src):
            self.log.warn(f"外部の画像を参照しています（オフラインでは表示されません）: {src}", self.ch.where)
            return [x]
        tok, _path = self.figure_src(src)
        if not tok:
            return [RawInline("html", f'<span class="figure-missing">{esc(src)}</span>')]
        kv = dict(attr[2])
        style = f' style="width:{_css_width(kv["width"])}"' if _css_width(kv.get("width")) else ""
        return [RawInline("html", f'<img class="inline-image" src="{tok}" alt="{esc(stringify(alt))}"{style}>')]

    # ---- 表 ----
    def out_table(self, b):
        attr, caption, colspecs, head, bodies, foot = b["c"]
        qi = b.get("_qi")
        for cs in colspecs:  # 列幅はブラウザに任せる
            cs[1] = {"t": "ColWidthDefault"}
        # ただし短い列（見出し列など）は折り返さない。長い列に押されて 1 文字ずつ折り返されるのを防ぐ
        nat = table_natural_widths(b)
        if len(nat) > 1 and max(nat) > 12:
            for cells in table_rows(b):
                col = 0
                for cell in cells:
                    if cell[3] == 1 and col < len(nat) and nat[col] <= 9:
                        cell[0][1].append("nw")
                    col += cell[3]
        if qi:
            label = RawInline("html", f'<span class="caption-label">表 {esc(qi["num"])}</span>')
            if caption[1] and caption[1][0]["t"] in ("Plain", "Para"):
                caption[1][0]["c"] = [label] + caption[1][0]["c"]
            else:
                caption[1].insert(0, Plain([label]))
        return [Div("", ["table-wrap"], [b])]

    def out_raw_block(self, b):
        fmt, s = b["c"]
        if fmt in ("html", "html5", "html4"):
            return [b]
        if fmt in ("tex", "latex"):
            self.log.warn(f"生の LaTeX ブロックがあります（HTML 版ではそのまま表示）: {s.strip()[:60]}", self.ch.where)
            return [RawBlock("html", f'<pre class="raw-tex">{esc(s)}</pre>')]
        return []


def _ref_tooltip(r):
    parts = [r.get("authors", ""), f'({r["year"]})' if r.get("year") else "", r.get("title", "")]
    return " ".join(p for p in parts if p)


def _css_width(w):
    if not w:
        return None
    w = str(w).strip()
    if re.fullmatch(r"\d+(\.\d+)?%", w):
        return w
    if re.fullmatch(r"\d+(\.\d+)?", w):
        return w + "px"
    if re.fullmatch(r"\d+(\.\d+)?(px|em|rem|cm|mm|in|pt)", w):
        return w
    return None


def _svg_size(path):
    """SVG の width/height（縦横比のヒントとして img に付ける）。"""
    if not path.endswith(".svg"):
        return None
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            head = f.read(4000)
    except OSError:
        return None
    m = re.search(r"<svg\b[^>]*>", head, re.S)
    if not m:
        return None
    tag = m.group(0)
    w = re.search(r'\bwidth="([\d.]+)(pt|px)?"', tag)
    h = re.search(r'\bheight="([\d.]+)(pt|px)?"', tag)
    if w and h:
        return (round(float(w.group(1))), round(float(h.group(1))))
    vb = re.search(r'\bviewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', tag)
    if vb:
        return (round(float(vb.group(1))), round(float(vb.group(2))))
    return None


# --------------------------------------------------------------------------
# ページの組み立て
# --------------------------------------------------------------------------
ICON_MENU = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>'
ICON_SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
ICON_SUN = ('<svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/>'
            '<path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>')
ICON_MOON = '<svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>'

# 描画前にテーマなどを決める（ちらつき防止）。localStorage が使えない環境でも動く。
EARLY_SCRIPT = (
    "(function(){var r=document.documentElement,g=function(k){try{return localStorage.getItem('qi-'+k)}catch(e){return null}};"
    "var t=g('theme');if(!t){t=(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light'}"
    "r.setAttribute('data-theme',t);var f=g('font');if(f)r.setAttribute('data-font',f);"
    "var s=g('sidebar');if(s)r.setAttribute('data-sidebar',s);r.setAttribute('data-drawer','closed');})();"
)


class HtmlBuilder:
    def __init__(self, book):
        self.book = book
        self.log = book.log
        self.r = HtmlRenderer(book)
        self.bodies = {}  # slug -> HTML 断片（トークン入り）
        self.frag = {}  # 題などの小さな断片
        self.prepared = False

    # ---- 準備：全章を HTML 断片にする ----
    def prepare(self):
        if self.prepared:
            return
        book = self.book
        r = self.r
        chapters = book.present
        docs = {}
        for ch in chapters:
            docs[ch.slug] = r.transform_chapter(ch)
        # 題（章題・節題・ボックスの題・文献の欄）
        small = {}
        for ch in book.chapters:
            r.ch = ch
            small[("ch", ch.slug)] = r.tx_title(ch.title_inlines)
            for sec in ch.sections:
                small[("sec", sec["id"])] = r.tx_title(sec["inlines"])
                for sub in sec["children"]:
                    small[("sec", sub["id"])] = r.tx_title(sub["inlines"])
            for bx in ch.boxes:
                if bx["title"]:
                    small[("box", bx["id"])] = r.tx_title(bx["title"])
        r.ch = _Pseudo("book/refs")
        for key, fields in book.ref_inlines().items():
            for f, inl in fields.items():
                small[("ref", key, f)] = r.tx_title(inl)
        r.ch = None

        def render(slug):
            return write_ast(book.make_doc(docs[slug]), "html5", HTML_OPTS)

        with ThreadPoolExecutor(max_workers=4) as ex:
            for ch, out in zip(chapters, ex.map(render, [c.slug for c in chapters])):
                self.bodies[ch.slug] = out
        keys = list(small)
        if keys:
            blocks = [Div(f"qifrag-{i}", [], [Plain(strip_private(small[k]))]) for i, k in enumerate(keys)]
            out = write_ast(book.make_doc(blocks), "html5", HTML_OPTS)
            parts = re.split(r'<div id="qifrag-(\d+)">', out)
            for j in range(1, len(parts), 2):
                body = parts[j + 1].strip()
                if body.endswith("</div>"):
                    body = body[: -len("</div>")].strip()
                self.frag[keys[int(parts[j])]] = body
        self.prepared = True

    def title_html(self, ch):
        return self.frag.get(("ch", ch.slug)) or esc(ch.title_text)

    # ---- リンクとトークン ----
    def resolve(self, text, page, single, math_output):
        """トークン（ページ・図・数式）を実際の値に置き換える。"""
        def page_sub(m):
            slug = m.group(1)
            if single:
                return ""
            return "" if slug == page else slug + ".html"

        text = re.sub(r"@@PAGE:([A-Za-z0-9_-]+)@@", page_sub, text)
        # 同じページへの「#」なしリンク（章そのものへのリンク）は href="" になるので補う
        text = text.replace('href=""', 'href="#top"')
        if single:
            text = re.sub(r"@@FIG:([^@]+)@@", lambda m: self.figure_data_uri(m.group(1)), text)
        else:
            text = re.sub(r"@@FIG:([^@]+)@@", lambda m: "figures/" + m.group(1), text)
        return self.r.math.substitute(text, math_output)

    def figure_data_uri(self, name):
        if not hasattr(self, "_uri_cache"):
            self._uri_cache = {}
        if name in self._uri_cache:
            return self._uri_cache[name]
        path = self.r.figures[name]
        # 大きな SVG（点を大量に含む図など）は、同名の PNG があればそちらを埋め込む
        if path.endswith(".svg") and os.path.getsize(path) > 400_000:
            png = os.path.splitext(path)[0] + ".png"
            if os.path.exists(png) and os.path.getsize(png) < os.path.getsize(path):
                path = png
        mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                ".gif": "image/gif", ".webp": "image/webp"}.get(os.path.splitext(path)[1].lower(), "application/octet-stream")
        with open(path, "rb") as f:
            data = base64.b64encode(f.read()).decode("ascii")
        uri = f"data:{mime};base64,{data}"
        self._uri_cache[name] = uri
        return uri

    # ---- 目次 ----
    def chapter_href(self, ch, single):
        return f"#{ch.label}" if single else f"{ch.slug}.html"

    def sec_href(self, ch, sec, single, current=None):
        if single or current == ch.slug:
            return f"#{esc(sec['id'])}"
        return f"{ch.slug}.html#{esc(sec['id'])}"

    def sidebar_toc(self, current, single):
        book = self.book
        o = ['<ul class="toc">']
        top_cls = "toc-top current" if current == "index" else "toc-top"
        o.append(f'<li class="{top_cls}"><a href="{"#top" if single else "index.html"}">表紙・目次</a></li>')
        for part in book.parts:
            if not part.chapters:
                continue
            o.append('<li class="toc-part">')
            if part.full_title:
                o.append(f'<span class="toc-part-title">{esc(part.full_title)}</span>')
            o.append("<ul>")
            for ch in part.chapters:
                title = self.title_html(ch)
                num = esc(ch.short)
                if not ch.exists:
                    o.append('<li class="toc-chapter"><div class="toc-row"><button class="toc-toggle empty" tabindex="-1" aria-hidden="true"></button>'
                             f'<span class="toc-missing"><span class="toc-num">{num}</span><span>{title} <span class="toc-note">（未執筆）</span></span></span></div></li>')
                    continue
                is_cur = current == ch.slug
                cls = "toc-chapter" + (" current open" if is_cur else "")
                has_secs = bool(ch.sections)
                toggle = (f'<button class="toc-toggle" aria-label="節の一覧を開閉" aria-expanded="{"true" if is_cur else "false"}"></button>'
                          if has_secs else '<button class="toc-toggle empty" tabindex="-1" aria-hidden="true"></button>')
                o.append(f'<li class="{cls}"><div class="toc-row">{toggle}'
                         f'<a href="{self.chapter_href(ch, single)}"><span class="toc-num">{num}</span><span>{title}</span></a></div>')
                if has_secs:
                    o.append('<ul class="toc-sections">')
                    for sec in ch.sections:
                        if sec["level"] != 2:
                            continue
                        st = self.frag.get(("sec", sec["id"]), "")
                        o.append(f'<li><a href="{self.sec_href(ch, sec, single, current)}">'
                                 f'<span class="toc-num">{esc(sec["num"])}</span><span>{st}</span></a></li>')
                    o.append("</ul>")
                o.append("</li>")
            o.append("</ul></li>")
        o.append('<li class="toc-extra-group"><ul>')
        for slug, name in (("references", "参考文献"), ("terms", "定義・定理の索引")):
            cls = "toc-extra current" if current == slug else "toc-extra"
            o.append(f'<li class="{cls}"><a href="{"#" + slug if single else slug + ".html"}">{name}</a></li>')
        o.append("</ul></li></ul>")
        return "\n".join(o)

    def page_toc(self, ch):
        if not ch.sections:
            return ""
        o = ['<aside class="pagetoc" aria-label="この章の目次"><p class="pagetoc-title">この章の内容</p><ul>']
        for sec in ch.sections:
            st = self.frag.get(("sec", sec["id"]), "")
            o.append(f'<li><a href="#{esc(sec["id"])}"><span class="toc-num">{esc(sec["num"])}</span>{st}</a>')
            if sec["children"]:
                o.append("<ul>")
                for sub in sec["children"]:
                    sst = self.frag.get(("sec", sub["id"]), "")
                    o.append(f'<li><a href="#{esc(sub["id"])}"><span class="toc-num">{esc(sub["num"])}</span>{sst}</a></li>')
                o.append("</ul>")
            o.append("</li>")
        o.append("</ul></aside>")
        return "\n".join(o)

    def full_toc(self, single=False):
        o = ['<ul class="fulltoc">']
        for part in self.book.parts:
            if not part.chapters:
                continue
            if part.full_title:
                o.append(f'<li class="ft-part">{esc(part.full_title)}</li>')
            for ch in part.chapters:
                title = self.title_html(ch)
                num = esc(ch.display)
                if not ch.exists:
                    o.append(f'<li class="ft-chapter"><span class="toc-missing"><span class="toc-num">{num}</span>'
                             f'<span>{title} <span class="toc-note">（未執筆）</span></span></span></li>')
                    continue
                o.append(f'<li class="ft-chapter"><a href="{self.chapter_href(ch, single)}"><span class="toc-num">{num}</span><span>{title}</span></a>')
                secs = [s for s in ch.sections if s["level"] == 2]
                if secs:
                    o.append('<ul class="ft-sections">')
                    for sec in secs:
                        st = self.frag.get(("sec", sec["id"]), "")
                        o.append(f'<li><a href="{self.sec_href(ch, sec, single)}"><span class="toc-num">{esc(sec["num"])}</span><span>{st}</span></a></li>')
                    o.append("</ul>")
                o.append("</li>")
        o.append('<li class="ft-part">巻末</li>')
        for slug, name in (("references", "参考文献"), ("terms", "定義・定理の索引")):
            o.append(f'<li class="ft-chapter"><a href="{"#" + slug if single else slug + ".html"}"><span class="toc-num"></span><span>{name}</span></a></li>')
        o.append("</ul>")
        return "\n".join(o)

    # ---- 各ページの本文 ----
    def chapter_article(self, ch):
        part = ch.part
        o = [f'<article class="chapter" id="{esc(ch.label)}">', '<header class="chapter-head">']
        if part.full_title:
            o.append(f'<p class="chapter-part">{esc(part.full_title)}</p>')
        o.append(f'<p class="chapter-num">{esc(ch.display)}</p>')
        o.append(f"<h1>{self.title_html(ch)}</h1>")
        o.append("</header>")
        o.append(self.bodies[ch.slug])
        o.append("</article>")
        return "\n".join(o)

    def cover_html(self):
        book = self.book
        n_all = len(book.chapters)
        n_have = len(book.present)
        o = ['<header class="cover">', f"<h1>{esc(book.title)}</h1>"]
        if book.subtitle:
            o.append(f'<p class="subtitle">{esc(book.subtitle)}</p>')
        if book.author:
            o.append(f'<p class="author">{esc(book.author)}</p>')
        info = f"{datetime.date.today().isoformat()} 版"
        if n_have < n_all:
            info += f"（執筆中：全 {n_all} 章のうち {n_have} 章を収録）"
        o.append(f'<p class="build-info">{info}</p>')
        o.append("</header>")
        return "\n".join(o)

    def references_html(self):
        book = self.book
        cited = book.cited_in()
        o = ['<article class="chapter" id="references">', '<header class="chapter-head"><h1>参考文献</h1></header>']
        refs = book.sorted_refs()
        if not refs:
            o.append("<p>（文献はまだ登録されていません。）</p>")
        o.append('<ul class="reflist">')
        for e in refs:
            k = e["key"]

            def fld(name):
                return self.frag.get(("ref", k, name)) or esc(e.get(name, ""))

            parts = [f'<span class="ref-label">[{esc(e["label"])}]</span>']
            if e.get("authors"):
                parts.append(fld("authors"))
            if e.get("year"):
                parts.append(f'({esc(e["year"])}).')
            elif e.get("authors"):
                parts[-1] += "."
            if e.get("title"):
                parts.append(f'<span class="ref-title">「{fld("title")}」</span>' if _has_ja(e["title"])
                             else f'<span class="ref-title">“{fld("title")}”</span>')
            if e.get("venue"):
                v = fld("venue")
                parts.append(v if v.endswith(("。", ".")) else v + ".")
            if e.get("url"):
                parts.append(f'<a class="ref-url" href="{esc(e["url"])}">{esc(e["url"])}</a>')
            if e.get("note"):
                parts.append(f'<span class="ref-note">{fld("note")}</span>')
            chs = cited.get(k, [])
            if chs:
                links = "、".join(f'<a href="@@PAGE:{c.slug}@@#{esc(c.label)}">{esc(c.display)}</a>' for c in chs)
                parts.append(f'<span class="ref-cited">引用している章：{links}</span>')
            o.append(f'<li id="ref-{esc(k)}">' + " ".join(parts) + "</li>")
        o.append("</ul></article>")
        return "\n".join(o)

    def terms_html(self):
        o = ['<article class="chapter" id="terms">', '<header class="chapter-head"><h1>定義・定理の索引</h1></header>',
             '<p>本書に現れる要請・定義・定理・例の一覧である。番号をたどって本文の該当箇所へ移動できる。</p>',
             '<input class="termfilter" type="search" placeholder="絞り込み（例：密度、3.2）" aria-label="索引の絞り込み">']
        for kind in ("postulate", "definition", "theorem", "example"):
            items = [(ch, b) for ch in self.book.present for b in ch.boxes if b["kind"] == kind]
            if not items:
                continue
            heading = BOX_KINDS[kind][0]
            o.append(f"<h2>{heading}</h2>")
            o.append('<ul class="termlist">')
            for ch, b in items:
                title = self.frag.get(("box", b["id"])) or "（無題）"
                o.append(f'<li><span class="term-num">{heading} {esc(b["num"])}</span>'
                         f'<a href="@@PAGE:{ch.slug}@@#{esc(b["id"])}">{title}</a>'
                         f'<span class="term-where">{esc(ch.display)}</span></li>')
            o.append("</ul>")
        o.append("</article>")
        return "\n".join(o)

    # ---- 検索用の索引 ----
    def search_index(self):
        entries = []
        for ch in self.book.present:
            cname = f"{ch.display}　{ch.title_text}"
            cur = {"p": ch.slug + ".html", "a": ch.label, "t": ch.title_text, "c": ch.display, "x": []}
            entries.append(cur)
            for b in ch.blocks:
                if b["t"] == "Header" and b["c"][0] in (2, 3):
                    num = (b.get("_qi") or {}).get("num", "")
                    title = stringify(b["c"][2])
                    cur = {"p": ch.slug + ".html", "a": b["c"][1][0], "t": (num + " " + title).strip(), "c": cname, "x": []}
                    entries.append(cur)
                else:
                    cur["x"].append(_search_text(b))
        out = []
        for e in entries:
            text = re.sub(r"\s+", " ", " ".join(e["x"])).strip()
            text = re.sub(r"(?<=[^\x00-\x7f]) (?=[^\x00-\x7f])", "", text)
            if not text and e["a"].startswith("ch:"):
                continue
            e["x"] = text
            out.append(e)
        for r in self.book.sorted_refs():
            out.append({"p": "references.html", "a": "ref-" + r["key"], "t": f'[{r["label"]}]', "c": "参考文献",
                        "x": " ".join(str(r.get(k, "")) for k in ("authors", "year", "title", "venue", "note"))})
        return out

    # ---- ページの枠 ----
    def page(self, *, title, here, main, current, single=False, pagetoc="", head_extra="", scripts="", prevnext=""):
        book = self.book
        cfg = {"single": single, "searchIndex": "assets/search-index.js"}
        home = "#top" if single else "index.html"
        here_html = f'<span class="here">{esc(here)}</span>' if here else ""
        wrap_cls = "main-wrap has-pagetoc" if pagetoc else "main-wrap"
        body_cls = ' class="single"' if single else ""
        return f"""<!DOCTYPE html>
<html lang="{esc(book.lang)}" data-theme="light" data-drawer="closed">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="qibook (pandoc + KaTeX)">
<title>{esc(title)}</title>
<script>{EARLY_SCRIPT}</script>
{head_extra}
</head>
<body{body_cls} id="top">
<header class="topbar">
<button class="icon-btn" id="btn-menu" type="button" aria-label="目次を開閉" title="目次">{ICON_MENU}</button>
<a class="book-title" href="{home}">{esc(book.title)}{here_html}</a>
<button class="icon-btn" id="btn-search" type="button" aria-label="検索" title="検索（/）">{ICON_SEARCH}</button>
<button class="icon-btn" id="btn-font" type="button" aria-label="本文の書体を切り替える" title="明朝／ゴシック">あ</button>
<button class="icon-btn" id="btn-theme" type="button" aria-label="明暗を切り替える" title="ライト／ダーク">{ICON_SUN}{ICON_MOON}</button>
</header>
<div class="layout">
<nav class="sidebar" aria-label="目次">
<div class="search" role="search"><input id="search-input" type="search" placeholder="本文を検索（/）" aria-label="本文を検索" autocomplete="off"><button class="search-clear" type="button" aria-label="検索語を消す">×</button></div>
<p class="search-status" aria-live="polite"></p>
<ul class="search-results"></ul>
{self.sidebar_toc(current, single)}
</nav>
<div class="sidebar-backdrop"></div>
<div class="{wrap_cls}">
<main class="content">
{main}
{prevnext}
</main>
{pagetoc}
</div>
</div>
<script>window.QI_CONFIG={json.dumps(cfg)};</script>
{scripts}
</body>
</html>
"""

    def prevnext(self, slug):
        seq = [("index", "表紙・目次")] + [(c.slug, f"{c.display}　{c.title_text}") for c in self.book.present]
        seq += [("references", "参考文献"), ("terms", "定義・定理の索引")]
        idx = [s for s, _ in seq].index(slug)
        o = ['<nav class="prevnext" aria-label="前後のページ">']
        if idx > 0:
            s, t = seq[idx - 1]
            o.append(f'<a class="prev" href="{s}.html"><span class="dir">← 前へ</span>{esc(t)}</a>')
        if idx + 1 < len(seq):
            s, t = seq[idx + 1]
            o.append(f'<a class="next" href="{s}.html"><span class="dir">次へ →</span>{esc(t)}</a>')
        o.append("</nav>")
        return "\n".join(o)

    # ---- KaTeX の CSS とフォント ----
    def katex_css(self, inline_fonts):
        dist = os.path.join(NODE_MODULES, "katex/dist")
        with open(os.path.join(dist, "katex.min.css"), encoding="utf-8") as f:
            css = f.read()
        # woff2 だけを使う（現行のブラウザはすべて対応）
        css = re.sub(r',url\(fonts/[^)]+\.woff\) format\("woff"\)', "", css)
        css = re.sub(r',url\(fonts/[^)]+\.ttf\) format\("truetype"\)', "", css)
        if inline_fonts:
            def repl(m):
                with open(os.path.join(dist, "fonts", m.group(1)), "rb") as f:
                    return "url(data:font/woff2;base64," + base64.b64encode(f.read()).decode("ascii") + ")"

            css = re.sub(r"url\(fonts/([^)]+\.woff2)\)", repl, css)
        return css

    # ---- インタラクティブ図 ----
    def interactive_bundles(self, outdir=None):
        """interactive/NAME.js を、file:// でも読める通常のスクリプトに変換する。

        戻り値: {name: {"js": コード, "css": コードまたは None}}（存在するものだけ）
        """
        if hasattr(self, "_bundles"):
            return self._bundles
        book = self.book
        names = []
        for ch in book.present:
            for n in ch.interactives:
                if n not in names and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", n):
                    names.append(n)
        res = {}
        esbuild = os.path.join(NODE_MODULES, ".bin/esbuild")
        tmp = os.path.join(CACHE_DIR, "interactive")
        for n in names:
            src = os.path.join(book.interactive_dir, n + ".js")
            if not os.path.isfile(src):
                continue
            os.makedirs(tmp, exist_ok=True)
            out = os.path.join(tmp, n + ".js")
            for stale in (out, os.path.join(tmp, n + ".css")):
                if os.path.exists(stale):
                    os.remove(stale)
            footer = ("(function(){var Q=window.QIInteractive=window.QIInteractive||{modules:{}};"
                      f"if(Q.register)Q.register({json.dumps(n)},__qi_module);else Q.modules[{json.dumps(n)}]=__qi_module;}})();")
            cmd = [esbuild, src, "--bundle", "--format=iife", "--global-name=__qi_module", "--target=es2019",
                   "--charset=utf8", "--loader:.svg=dataurl", "--loader:.png=dataurl", "--log-level=warning",
                   f"--footer:js={footer}", f"--outfile={out}"]
            p = subprocess.run(cmd, capture_output=True)
            if p.returncode != 0 or not os.path.exists(out):
                self.log.warn(f"インタラクティブ図 {n} を変換できません（静止図のまま出力します）: "
                              + p.stderr.decode("utf-8", "replace").strip()[:400],
                              os.path.relpath(src, ROOT))
                continue
            with open(out, encoding="utf-8") as f:
                js = f.read()
            if "mount" not in js:
                self.log.warn(f"インタラクティブ図 {n} が mount を export していないようです", os.path.relpath(src, ROOT))
            css = ""
            for cpath in (os.path.join(tmp, n + ".css"), os.path.join(book.interactive_dir, n + ".css")):
                if os.path.exists(cpath):
                    with open(cpath, encoding="utf-8") as f:
                        css += f.read() + "\n"
            res[n] = {"js": js, "css": css or None}
        missing = [n for n in names if n not in res]
        if missing:
            self.log.info("  インタラクティブ図（未実装のため静止図で出力）: " + ", ".join(missing))
        self._bundles = res
        return res

    # ---- 章ごとのページ（dist/html） ----
    def build_site(self):
        self.prepare()
        book = self.book
        out = os.path.join(book.output_dir, "html")
        _clean_dir(out, book.output_dir)
        os.makedirs(os.path.join(out, "assets", "katex", "fonts"))
        os.makedirs(os.path.join(out, "figures"))

        # 静的ファイル
        shutil.copy(os.path.join(ASSETS_DIR, "book.css"), os.path.join(out, "assets", "book.css"))
        shutil.copy(os.path.join(ASSETS_DIR, "book.js"), os.path.join(out, "assets", "book.js"))
        with open(os.path.join(out, "assets", "katex", "katex.min.css"), "w", encoding="utf-8") as f:
            f.write(self.katex_css(False))
        fdir = os.path.join(NODE_MODULES, "katex/dist/fonts")
        for fn in os.listdir(fdir):
            if fn.endswith(".woff2"):
                shutil.copy(os.path.join(fdir, fn), os.path.join(out, "assets", "katex", "fonts", fn))
        for name, path in self.r.figures.items():
            shutil.copy(path, os.path.join(out, "figures", name))
        bundles = self.interactive_bundles()
        if bundles:
            os.makedirs(os.path.join(out, "interactive"))
            for n, b in bundles.items():
                with open(os.path.join(out, "interactive", n + ".js"), "w", encoding="utf-8") as f:
                    f.write(b["js"])
                if b["css"]:
                    with open(os.path.join(out, "interactive", n + ".css"), "w", encoding="utf-8") as f:
                        f.write(b["css"])
        with open(os.path.join(out, "assets", "search-index.js"), "w", encoding="utf-8") as f:
            f.write("window.QI_SEARCH_INDEX=" + json.dumps(self.search_index(), ensure_ascii=False, separators=(",", ":")) + ";\n")

        head = ('<link rel="stylesheet" href="assets/katex/katex.min.css">\n'
                '<link rel="stylesheet" href="assets/book.css">')
        base_scripts = '<script src="assets/book.js" defer></script>'

        def write(slug, **kw):
            html = self.page(current=slug, prevnext=self.prevnext(slug), **kw)
            html = self.resolve(html, slug, False, "htmlAndMathml")
            _check_tokens(html, slug, self.log)
            with open(os.path.join(out, slug + ".html"), "w", encoding="utf-8") as f:
                f.write(html)

        write("index", title=book.title, here="", main=self.cover_html() + "\n<article>\n<h2>目次</h2>\n" + self.full_toc() + "\n</article>",
              head_extra=head, scripts=base_scripts)
        for ch in book.present:
            extra_head = head
            scripts = base_scripts
            for n in ch.interactives:
                if n in bundles:
                    scripts += f'\n<script src="interactive/{n}.js" defer></script>'
                    if bundles[n]["css"]:
                        extra_head += f'\n<link rel="stylesheet" href="interactive/{n}.css">'
            write(ch.slug, title=f"{ch.display}　{ch.title_text} — {book.title}", here=f"{ch.display}　{ch.title_text}",
                  main=self.chapter_article(ch), pagetoc=self.page_toc(ch), head_extra=extra_head, scripts=scripts)
        write("references", title=f"参考文献 — {book.title}", here="参考文献", main=self.references_html(),
              head_extra=head, scripts=base_scripts)
        write("terms", title=f"定義・定理の索引 — {book.title}", here="定義・定理の索引", main=self.terms_html(),
              head_extra=head, scripts=base_scripts)
        return out

    # ---- 単一ファイル（dist/book.html） ----
    def build_single(self, math_output="html"):
        self.prepare()
        book = self.book
        os.makedirs(book.output_dir, exist_ok=True)
        out = os.path.join(book.output_dir, "book.html")
        with open(os.path.join(ASSETS_DIR, "book.css"), encoding="utf-8") as f:
            css = f.read()
        with open(os.path.join(ASSETS_DIR, "book.js"), encoding="utf-8") as f:
            js = f.read()
        bundles = self.interactive_bundles()
        head = "<style>\n" + self.katex_css(True) + "\n</style>\n<style>\n" + css + "\n</style>"
        for n, b in bundles.items():
            if b["css"]:
                head += "\n<style>\n" + b["css"] + "\n</style>"
        index = self.search_index()
        scripts = ("<script>window.QI_SEARCH_INDEX=" + js_embed(json.dumps(index, ensure_ascii=False, separators=(",", ":")))
                   + ";</script>\n<script>\n" + js_embed(js) + "\n</script>")
        for n, b in bundles.items():
            scripts += "\n<script>\n" + js_embed(b["js"]) + "\n</script>"

        main = [self.cover_html(), '<article id="contents">\n<h2>目次</h2>', self.full_toc(single=True), "</article>"]
        for part in book.parts:
            chs = [c for c in part.chapters if c.exists]
            if not chs:
                continue
            if part.full_title:
                main.append(f'<div class="part-divider">{esc(part.full_title)}</div>')
            for ch in chs:
                main.append(self.chapter_article(ch))
        main.append('<div class="part-divider">巻末</div>')
        main.append(self.references_html())
        main.append(self.terms_html())
        html = self.page(title=book.title, here="", main="\n".join(main), current="index", single=True,
                         head_extra=head, scripts=scripts)
        html = self.resolve(html, None, True, math_output)
        _check_tokens(html, "book", self.log)
        with open(out, "w", encoding="utf-8") as f:
            f.write(html)
        return out


class _Pseudo:
    """警告の出所を示すためだけの章もどき。"""

    def __init__(self, where):
        self.where = where
        self.slug = "refs"
        self.path = os.path.join(ROOT, where, "x")


def _has_ja(s):
    return any(ord(c) > 0x3000 for c in s)


def _search_text(block):
    return stringify(block, math="drop")


def _clean_dir(path, must_be_under):
    path = os.path.abspath(path)
    base = os.path.abspath(must_be_under)
    if not path.startswith(base + os.sep):
        raise RuntimeError(f"出力先が不正です: {path}")
    if os.path.isdir(path):
        shutil.rmtree(path)


def _check_tokens(html, slug, log):
    m = re.search(r"@@(QIM|PAGE|FIG)[^@]{0,40}@@", html)
    if m:
        log.warn(f"内部トークンが残っています（ビルドの不具合）: {m.group(0)}", slug + ".html")
    for m in re.finditer(r'(?:src|href)="(https?:)?//[^"]*"', html):
        if "<link" in html[max(0, m.start() - 80): m.start()] or "<script" in html[max(0, m.start() - 80): m.start()]:
            log.warn(f"外部リソースへの参照があります: {m.group(0)}", slug + ".html")
