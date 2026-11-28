"""PDF 版（dist/book.pdf）の生成：pandoc で章ごとの LaTeX 断片を作り、LuaLaTeX（jlreq）で組む。

- 番号（章・節・式・図・表・ボックス）は core.py が決めた値を使う。節番号だけは
  LaTeX のカウンタに任せるが、章番号を章ごとに明示的に設定するので必ず一致する。
- 式・図・表は \\qieq{7.3} のように番号を明示してから equation / figure / longtable を
  置く（未執筆の章があっても番号がずれない）。
- プリアンブルは build/latex/preamble.tex、数式マクロは build/macros.tex（HTML 版と共通）。
"""
import datetime
import glob
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor

from .core import (
    _SENT_END, BUILD_DIR, CACHE_DIR, ROOT, TOOLS, Para, Plain, RawBlock, RawInline, Renderer, Space, Str,
    find_tool, iter_nodes, last_char, stringify, strip_private, table_col_fractions, table_natural_widths,
    write_ast,
)

LATEX_DIR = os.path.join(BUILD_DIR, "latex")
LATEX_OPTS = ["--top-level-division=chapter", "--syntax-highlighting=none"]
LUALATEX = find_tool("lualatex", [os.environ.get("QI_LUALATEX")]
                     + sorted(glob.glob(os.path.join(TOOLS, "texlive/bin/*/lualatex"))))

# 表を組むときの版面の幅（\small の em 単位）。preamble.tex の版面設計から決まる値
TABLE_AVAIL_EM = 43.0

_TEX_SPECIAL = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
    "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def tex_escape(s):
    return "".join(_TEX_SPECIAL.get(c, c) for c in str(s))


def L(s):
    return RawInline("latex", s)


def LB(s):
    return RawBlock("latex", s)


class LatexRenderer(Renderer):
    target = "latex"

    def __init__(self, book):
        super().__init__(book)
        self.figures_used = []

    # ---- 参照 ----
    def out_ref(self, e, text, label):
        t = tex_escape(text)
        if e is None:
            return [L(r"\qiundefined{%s}" % t)]
        if e.get("missing"):
            return [L(t)]
        if e["kind"] in ("ch", "sec", "eq", "fig", "tbl"):
            return [L(r"\qiref{%s}{%s}" % (e["id"], t))]
        return [L(r"\qilink{%s}{%s}" % (e["id"], t))]

    def math_ref(self, entry, text):
        return r"\text{%s}" % text

    def out_cite(self, keys, opt):
        parts = []
        for k in keys:
            r = self.book.refs.get(k)
            if r is None:
                self.log.warn(f"文献 {k} が book/refs/*.yaml に登録されていません", self.ch.where)
                parts.append(r"\qiundefined{%s?}" % tex_escape(k))
            else:
                parts.append(r"\qilink{ref-%s}{%s}" % (k, tex_escape(r["label"])))
        body = "; ".join(parts)
        if opt:
            body += ", " + tex_escape(opt)
        return [L("{[" + body + "]}")]  # 波括弧：\caption[..] などの省略可能引数の中でも ] が安全なように

    def out_raw_tex(self, x):
        return [x]  # 警告は HTML 側と lint が出す。PDF ではそのまま LaTeX に渡す

    # ---- 数式 ----
    def out_inline_math(self, tex, prev, nxt):
        return [{"t": "Math", "c": [{"t": "InlineMath"}, tex]}]

    def out_display_math(self, tex, qi):
        if qi:
            s = "\n\\qieq{%s}\\begin{equation}\n\\qifitn{%s}\n\\label{%s}\n\\end{equation}\n" % (qi["num"], tex, qi["label"])
        else:
            s = "\n\\[\n\\qifit{%s}\n\\]\n" % tex
        x = L(s)
        x["_qi"] = {"display": True}
        return [x]

    # ---- 脚注（本文中は pandoc に任せる。ボックス内だけ out_box で特別扱い） ----
    def out_note(self, x):
        return [x]

    # ---- インライン全般 ----
    def tx_inlines(self, inl):
        out = []
        for x in super().tx_inlines(inl):
            t = x["t"]
            if t == "Strong":
                out += [L(r"\qistrong{")] + x["c"] + [L("}")]
            elif t == "Str" and ("…" in x["c"] or "—" in x["c"] or "―" in x["c"]):
                # pandoc は … を \ldots に、— を --- にする。和文の約物として組みたいのでそのまま渡す
                for part in re.split(r"([…—―]+)", x["c"]):
                    if not part:
                        continue
                    out.append(L(part) if part[0] in "…—―" else Str(part))
            else:
                out.append(x)
        return out

    # ---- 見出し ----
    def out_header(self, b):
        level, attr, inl = b["c"]
        if "unnumbered" in attr[1]:
            return [LB(r"\phantomsection"), b]
        return [b]

    # ---- ボックス ----
    def out_box(self, b):
        info = b["_qi"]
        kind = info["kind"]
        attr, content = b["c"]
        head = self.box_heading(info)
        target = L(r"\hypertarget{%s}{}" % attr[0]) if attr[0] else L("")
        # 脚注：tcolorbox の中では \footnote が箱の中に組まれてしまうので、印だけ置いて本文は箱の後に出す
        notes = []
        for x in iter_nodes(content):
            if x["t"] == "Note":
                notes.append(x["c"])
                x["t"] = "RawInline"
                x["c"] = ["latex", r"\footnotemark{}"]
            elif x["t"] in ("RawInline", "RawBlock") and x["c"][0] == "latex" and r"\begin{figure}[htbp]" in x["c"][1]:
                # ボックス内の図（規約外）：フロートにできないので、その場に置く
                x["c"][1] = x["c"][1].replace(r"\begin{figure}[htbp]", r"\begin{qiherefigure}").replace(
                    r"\end{figure}", r"\end{qiherefigure}")
        if kind == "proof":
            # 見出し「証明」は最初の段落の行頭に、証明終わりの記号は最後の段落の行末に置く
            begin = [L(r"\begin{qiproof}{"), target] + head + [L("}")]
            content = list(content)
            if content and content[0]["t"] in ("Para", "Plain"):
                content[0] = dict(content[0], c=begin + content[0]["c"])
            else:
                content.insert(0, Plain(begin))
            if content[-1]["t"] in ("Para", "Plain"):
                content[-1] = dict(content[-1], c=content[-1]["c"] + [L(r"\end{qiproof}")])
            else:
                content.append(LB(r"\end{qiproof}"))
            out = content
        else:
            out = [Plain([L(r"\begin{qibox}{%s}{" % kind), target] + head + [L("}")])] + content + [LB(r"\end{qibox}")]
        if notes:
            out.append(LB(r"\addtocounter{footnote}{-%d}" % len(notes)))
            for blocks in notes:
                inl = []
                for blk in blocks:
                    if blk["t"] in ("Para", "Plain"):
                        if inl:
                            inl.append(L(r"\par "))
                        inl.extend(blk["c"])
                    else:
                        inl.append(Str(stringify(blk)))
                out.append(Plain([L(r"\stepcounter{footnote}\footnotetext{")] + inl + [L("}")]))
        return out

    # ---- 図 ----
    def _graphics(self, src, width, default=0.8):
        path = self.find_figure(src, [".pdf", ".png", ".jpg"])
        if path is None:
            self.log.warn(f"図の PDF 版（同名の .pdf / .png）がありません: {src}", self.ch.where)
            return r"\qifigmissing{%s}" % os.path.basename(src)
        self.figures_used.append(path)
        frac = default
        m = re.fullmatch(r"(\d+(?:\.\d+)?)%", str(width or "").strip())
        if m:
            frac = min(1.0, max(0.05, float(m.group(1)) / 100))
        return r"\includegraphics[width=%.3f\linewidth,height=0.62\textheight,keepaspectratio]{\detokenize{%s}}" % (
            frac, path)

    def out_figure(self, b):
        attr, caption, content = b["c"]
        qi = b.get("_qi") or {}
        cap = []
        for blk in caption[1]:
            if blk["t"] in ("Plain", "Para"):
                if cap:
                    cap.append(Space())
                cap.extend(blk["c"])
        for x in iter_nodes(cap):  # キャプション内の脚注は組めないので本文に落とす
            if x["t"] == "Note":
                x["t"] = "Str"
                x["c"] = "（" + stringify(x["c"]) + "）"
        src = qi.get("src")
        body = self._graphics(src, qi.get("width")) if src else ""
        note = r"\ \qiinteractivenote{}" if qi.get("interactive") else ""
        fid = qi.get("id") or attr[0]
        begin = "\\begin{figure}[htbp]\n\\centering\n%s\n\\qifig{%s}\\caption{{" % (body, qi.get("num", ""))
        end = "%s}}\\label{%s}\n\\end{figure}" % (note, fid)
        return [Plain([L(begin)] + cap + [L(end)])]

    def out_inline_image(self, x):
        attr, _alt, (src, _title) = x["c"]
        kv = dict(attr[2])
        return [L(self._graphics(src, kv.get("width"), default=0.3))]

    # ---- 表 ----
    def out_table(self, b):
        attr, caption, colspecs, head, bodies, foot = b["c"]
        qi = b.get("_qi")
        nat = table_natural_widths(b)
        frac = table_col_fractions(nat, TABLE_AVAIL_EM)
        for i, cs in enumerate(colspecs):
            cs[1] = {"t": "ColWidth", "c": round(frac[i], 4)} if frac else {"t": "ColWidthDefault"}
        pre = r"\begingroup\small"
        if qi:
            pre += r"\qitbl{%s}" % qi["num"]
        return [LB(pre), b, LB(r"\endgroup")]

    def out_raw_block(self, b):
        fmt, _s = b["c"]
        if fmt in ("tex", "latex"):
            return [b]
        return []

    # ---- 段落の整形 ----
    def post_blocks(self, blocks):
        """別行立て数式だけの段落を、前後の段落とつなぐ。

        Markdown では数式の前後に空行を置くが、LaTeX で空行（段落の切れ目）のまま出すと
        数式の上が空きすぎ、数式の後に続く文が字下げされてしまう。
        """
        out = []
        cont = False  # 直前の段落が数式で終わり、文がまだ続いている
        for b in blocks:
            if b["t"] != "Para":
                cont = False
                out.append(b)
                continue
            prev = out[-1] if out and out[-1]["t"] == "Para" else None
            if _only_display(b["c"]):
                if prev is not None:
                    if not _is_display(prev["c"][-1]):
                        cont = _continues(prev["c"])
                    prev["c"] = prev["c"] + b["c"]
                else:
                    b["c"] = [L("\\qidisplaystart")] + b["c"]
                    cont = False
                    out.append(b)
                continue
            if cont and prev is not None:
                prev["c"] = prev["c"] + b["c"]
            else:
                if _is_display(b["c"][0]):
                    b["c"] = [L("\\qidisplaystart")] + b["c"]
                out.append(b)
            last = out[-1]["c"]
            cont = False
            if _is_display(last[-1]):  # 段落の中に書かれた数式で終わっている
                i = len(last)
                while i > 0 and _is_display(last[i - 1]):
                    i -= 1
                cont = _continues(last[:i])
        return out


def _continues(inl):
    """このインライン列の後に置かれた数式の後ろへ、文が続いていそうか。"""
    lc = last_char([x for x in inl if not _is_display(x)])
    return lc not in ("", " ") and lc not in _SENT_END


def _is_display(x):
    return x.get("t") == "RawInline" and (x.get("_qi") or {}).get("display")


def _only_display(inl):
    return bool(inl) and all(_is_display(x) or x["t"] in ("Space", "SoftBreak") for x in inl) and any(
        _is_display(x) for x in inl)


# --------------------------------------------------------------------------
# 本の組み立て
# --------------------------------------------------------------------------
class LatexBuilder:
    def __init__(self, book):
        self.book = book
        self.log = book.log
        self.r = LatexRenderer(book)
        name = os.path.basename(os.path.dirname(book.config_path)) or "book"
        self.workdir = os.path.join(CACHE_DIR, "latex", "book" if name == "build" else name)

    # ---- 章 ----
    def chapter_blocks(self, ch):
        r = self.r
        body = r.transform_chapter(ch)
        title = r.tx_title(ch.title_inlines)
        strip_private(title)
        pre = []
        post = []
        if ch.kind == "prologue":
            pre.append(LB("\\ModifyHeading{chapter}{label_format={序章}}\n\\setcounter{chapter}{-1}"))
            post.append(LB("\\ModifyHeading{chapter}{label_format={第\\thechapter 章}}"))
        elif ch.kind == "appendix":
            pre.append(LB("\\setcounter{chapter}{%d}" % (ord(ch.num) - ord("A"))))
        else:
            pre.append(LB("\\setcounter{chapter}{%d}" % (int(ch.num) - 1)))
        header = {"t": "Header", "c": [1, [ch.label, [], []], title]}
        return pre + [header] + post + body

    def references_blocks(self):
        book = self.book
        r = self.r
        r.ch = _Pseudo("book/refs")
        refs = book.sorted_refs()
        inl = book.ref_inlines()
        cited = book.cited_in()
        blocks = [LB("\\chapter*{参考文献}\\label{references}\n\\addcontentsline{toc}{chapter}{参考文献}\n"
                     "\\markboth{参考文献}{参考文献}")]
        if not refs:
            blocks.append(Para([Str("（文献はまだ登録されていません。）")]))
            return blocks
        blocks.append(LB("\\begin{qireflist}"))
        for e in refs:
            k = e["key"]

            def fld(name):
                v = inl.get(k, {}).get(name)
                return r.tx_title(v) if v else [Str(e.get(name, ""))]

            parts = [L("\\qirefitem{ref-%s}{%s}" % (k, tex_escape(e["label"])))]
            if e.get("authors"):
                parts += fld("authors")
            if e.get("year"):
                parts += [Space(), Str(f"({e['year']}).")]
            elif e.get("authors"):
                parts += [Str(".")]
            if e.get("title"):
                ja = any(ord(c) > 0x3000 for c in e["title"])
                parts += [Space(), L("「" if ja else "``")] + fld("title") + [L("」" if ja else "''")]
            if e.get("venue"):
                v = e["venue"]
                parts += [Space()] + fld("venue") + ([] if v.endswith(("。", ".")) else [Str(".")])
            if e.get("url"):
                url = e["url"]
                parts += [Space(), {"t": "Link", "c": [["", [], []], [Str(url)], [url, ""]]}]
            if e.get("note"):
                parts += [L("\\qirefnote{")] + fld("note") + [L("}")]
            chs = cited.get(k, [])
            if chs:
                links = "、".join("\\qiref{%s}{%s}" % (c.label, tex_escape(c.display)) for c in chs)
                parts += [L("\\qirefcited{%s}" % links)]
            blocks.append(Plain(parts))
        blocks.append(LB("\\end{qireflist}"))
        strip_private(blocks)
        return blocks

    def to_latex(self, blocks):
        return write_ast(self.book.make_doc(blocks), "latex", LATEX_OPTS)

    # ---- main.tex ----
    def main_tex(self, inputs):
        book = self.book
        n_all, n_have = len(book.chapters), len(book.present)
        info = f"{datetime.date.today().isoformat()} 版"
        if n_have < n_all:
            info += f"（執筆中：全 {n_all} 章のうち {n_have} 章を収録）"
        o = [
            "% このファイルは build/qibook/latex.py が生成した。直接編集しないこと。",
            "\\input{preamble.tex}",
            "\\hypersetup{pdftitle={%s},pdfauthor={%s},pdfsubject={%s}}" % (
                tex_escape(book.title), tex_escape(book.author), tex_escape(book.subtitle)),
            "\\begin{document}",
            "\\frontmatter",
            "\\qititlepage{%s}{%s}{%s}{%s}" % (
                tex_escape(book.title), tex_escape(book.subtitle), tex_escape(book.author), tex_escape(info)),
            "\\tableofcontents",
            "\\mainmatter",
        ]
        part_no = 0
        appendix_started = False
        for part in book.parts:
            present = [c for c in part.chapters if c.exists]
            if part.number and not part.appendix:
                part_no += 1
            if not present:
                continue
            if part.appendix:
                if not appendix_started:
                    o.append("\\appendix")
                    appendix_started = True
                o.append("\\qiappendixpart{%s}" % tex_escape(part.title or "付録"))
            elif part.number:
                o.append("\\setcounter{part}{%d}\\part{%s}" % (part_no - 1, tex_escape(part.title)))
            for ch in present:
                if ch.kind == "appendix" and not appendix_started:
                    o.append("\\appendix")
                    appendix_started = True
                o.append("\\input{%s.tex}" % ch.slug)
        o.append("\\input{references.tex}")
        o.append("\\end{document}")
        return "\n".join(o) + "\n"

    # ---- 実行 ----
    def build_tex(self):
        book = self.book
        os.makedirs(self.workdir, exist_ok=True)
        for fn in os.listdir(self.workdir):
            if fn.endswith(".tex"):
                os.remove(os.path.join(self.workdir, fn))
        docs = [(ch.slug, self.chapter_blocks(ch)) for ch in book.present]
        docs.append(("references", self.references_blocks()))
        with ThreadPoolExecutor(max_workers=4) as ex:
            texts = list(ex.map(lambda d: self.to_latex(d[1]), docs))
        for (slug, _), tex in zip(docs, texts):
            with open(os.path.join(self.workdir, slug + ".tex"), "w", encoding="utf-8") as f:
                f.write(_tidy(tex))
        with open(os.path.join(self.workdir, "main.tex"), "w", encoding="utf-8") as f:
            f.write(self.main_tex([d[0] for d in docs]))
        return os.path.join(self.workdir, "main.tex")

    def build_pdf(self):
        if not LUALATEX:
            raise RuntimeError("lualatex が見つかりません（/workspace/tools/texlive/bin/*/lualatex）")
        self.build_tex()
        env = dict(os.environ)
        env["TEXINPUTS"] = os.pathsep.join([LATEX_DIR, BUILD_DIR, ""])
        env["PATH"] = os.path.dirname(LUALATEX) + os.pathsep + env.get("PATH", "")
        env.setdefault("TEXMFVAR", os.path.join(TOOLS, "texlive/texmf-var"))
        logp = os.path.join(self.workdir, "main.log")
        cmd = [LUALATEX, "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "main.tex"]
        for i in range(4):
            p = subprocess.run(cmd, cwd=self.workdir, env=env, capture_output=True)
            log = ""
            if os.path.exists(logp):
                with open(logp, encoding="utf-8", errors="replace") as f:
                    log = f.read()
            if p.returncode != 0:
                raise RuntimeError("LuaLaTeX がエラーで止まりました（%s）\n%s" % (
                    os.path.relpath(logp, ROOT), _log_errors(log) or p.stdout.decode("utf-8", "replace")[-1500:]))
            if i >= 1 and not re.search(r"Rerun to get|Label\(s\) may have changed|rerunfilecheck Warning", log):
                break
        self.report_log(log)
        out = os.path.join(self.book.output_dir, "book.pdf")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        shutil.copyfile(os.path.join(self.workdir, "main.pdf"), out)
        return out

    def report_log(self, log):
        flat = log.replace("\n", "")
        undef = sorted(set(re.findall(r"Reference `([^']*)' on page", flat)))
        for u in undef:
            self.log.warn(f"PDF: 参照先のないラベル {u}（リンクが張られません）", "dist/book.pdf")
        missing = sorted(set(re.findall(r"Missing character: There is no (\S+) ", log)))
        if missing:
            self.log.warn("PDF: フォントにない文字があります（出力されません）: " + " ".join(missing[:30]), "dist/book.pdf")
        fits = re.findall(r"QIFIT: ([\d.]+)pt -> ([\d.]+)pt \[([^\]]*)\]\[([^\]]*)\]\[([NU])\]", log)
        if fits:
            seen = {}
            for w, a, chap, eq, kind in fits:  # LuaLaTeX を複数回実行するので、同じ式は 1 回だけ数える
                r = float(a) / float(w) if float(w) > 0 else 1.0
                if kind == "N":
                    where = f"式({eq})"
                elif eq.startswith(chap + "."):
                    where = f"式({eq}) の後の番号のない式"
                else:
                    where = f"{'付録' if chap.isalpha() else '第'}{chap}{'' if chap.isalpha() else '章'}の最初の番号つき式より前の式"
                seen[(where, w)] = r
            ratios = list(seen.values())
            small = sorted((r, k[0]) for k, r in seen.items() if r < 0.8)
            self.log.info(f"PDF: 版面より広い別行立て数式 {len(ratios)} 個を縮小して収めました（最小 {min(ratios) * 100:.0f}%）")
            if small:
                self.log.info("  80% 未満に縮小した式（原稿で改行位置を増やすと読みやすくなります）: "
                              + "、".join(f"{w}＝{r * 100:.0f}%" for r, w in small[:20]))
        over = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)]
        big = [x for x in over if x > 5]
        if big:
            self.log.info(f"PDF: 版面から 5pt 以上はみ出した行が {len(big)} 箇所あります（最大 {max(big):.0f}pt。"
                          f"長い数式や表が原因。{os.path.relpath(os.path.join(self.workdir, 'main.log'), ROOT)} を参照）")
        m = re.search(r"Output written on .*?\((\d+) pages", flat)
        if m:
            self.log.info(f"PDF: {m.group(1)} ページ")


class _Pseudo:
    def __init__(self, where):
        self.where = where
        self.path = os.path.join(ROOT, where)
        self.slug = "references"


def _tidy(tex):
    """pandoc の出力の後始末。"""
    # 別行立て数式の前後に pandoc が残した行頭の空白を除く（空行にはしない）
    tex = re.sub(r"\n[ \t]+\n", "\n\n", tex)
    return tex.rstrip("\n") + "\n"


def _log_errors(log):
    """LaTeX のログからエラー箇所を抜き出す。"""
    lines = log.split("\n")
    out = []
    for i, ln in enumerate(lines):
        if ln.startswith("!") or re.match(r"^\S+\.tex:\d+: ", ln):
            out.append("\n".join(lines[i:i + 8]))
            if len(out) >= 3:
                break
    return "\n---\n".join(out)
