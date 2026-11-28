"""原稿の読み込み・番号付け・相互参照の解決（HTML / LaTeX 共通の部分）。

処理の流れ
1. book.yaml を読み、章の一覧と番号（序章／通し番号／付録 A, B, …）を決める。
2. 各章の Markdown を「前処理」（normalize_source）にかけ、規約からの軽微な逸脱
   （空行の不足など）を吸収したうえで、pandoc で JSON AST に変換する。
3. AST を文書順に走査し、節・式・図・表・ボックスに番号を振り、ラベル表を作る。
4. 出力形式ごとのレンダラ（html.py / latex.py）が AST を書き換え（\\ref, \\cite,
   ボックス, 図, 数式, 脚注）、pandoc の writer で HTML 断片／LaTeX 断片にする。

番号は 3. で一度だけ決めるので、HTML と PDF で必ず一致する。
"""
import copy
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor

TOOLS = os.environ.get("QI_TOOLS", "/workspace/tools")
BUILD_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(BUILD_DIR)
CACHE_DIR = os.path.join(BUILD_DIR, ".cache")

try:
    import yaml
except ImportError:  # PyYAML は共有ツール領域にある
    sys.path.append(os.path.join(TOOLS, "pylib"))
    import yaml


def find_tool(name, candidates):
    for c in candidates:
        if c and os.path.exists(c):
            return c
    from shutil import which

    return which(name)


PANDOC = find_tool("pandoc", [os.environ.get("QI_PANDOC"), os.path.join(TOOLS, "pandoc/bin/pandoc")])
NODE = find_tool("node", [os.environ.get("QI_NODE")])
NODE_MODULES = os.path.join(TOOLS, "node/node_modules")

# pandoc の入力形式。規約（FORMAT.md）にない記法が誤って解釈されないよう、
# 使わない拡張は切っておく。
PANDOC_FROM = (
    "markdown"
    "+east_asian_line_breaks"
    "-latex_macros"  # \newcommand を pandoc に展開させない
    "-smart"  # 引用符やダッシュを勝手に変換しない
    "-auto_identifiers"  # ラベルのない見出しの id はこちらで振る
    "-citations"  # 引用は \cite{} のみ
    "-subscript-superscript"  # 本文中の ~ や ^ を添字と誤解させない
)

BOX_KINDS = {
    # クラス名: (見出し, 番号の種類)   番号の種類: 'chapter' | 'explicit' | None
    "definition": ("定義", "chapter"),
    "postulate": ("要請", "explicit"),
    "theorem": ("定理", "chapter"),
    "proof": ("証明", None),
    "example": ("例", "chapter"),
    "question": ("素朴な疑問", None),
    "key": ("要点", None),
    "note": ("注意", None),
    "column": ("コラム", None),
    "roadmap": ("この章の位置づけ", None),
    "summary": ("この章のまとめ", None),
}
BOX_LABEL_PREFIX = {"definition": "def", "postulate": "post", "theorem": "thm", "example": "ex"}
LABEL_KIND_NAMES = {
    "ch": "章", "sec": "節", "eq": "式", "fig": "図", "tbl": "表",
    "def": "定義", "post": "要請", "thm": "定理", "ex": "例",
}


# --------------------------------------------------------------------------
# ログ
# --------------------------------------------------------------------------
class Log:
    def __init__(self):
        self.warnings = []
        self.pending = {}  # 未執筆の章にあるはずのラベル -> 参照元の集合
        self.quiet = False

    def note_pending(self, label, where):
        self.pending.setdefault(label, set()).add(where or "")

    def warn(self, msg, where=None):
        text = f"{where}: {msg}" if where else msg
        if text in self.warnings:
            return
        self.warnings.append(text)
        if not self.quiet:
            print(f"warning: {text}", file=sys.stderr)

    def info(self, msg):
        if not self.quiet:
            print(msg, file=sys.stderr)


# --------------------------------------------------------------------------
# 文字種の判定
# --------------------------------------------------------------------------
def is_wide(ch):
    """和文の文字（かな・漢字・全角記号）か。"""
    if not ch:
        return False
    o = ord(ch)
    return (
        0x3000 <= o <= 0x30FF
        or 0x3400 <= o <= 0x9FFF
        or 0xF900 <= o <= 0xFAFF
        or 0xFF00 <= o <= 0xFFEF
        or 0x20000 <= o <= 0x2FFFF
    )


_JA_PUNCT = set("、。，．・：；！？（）「」『』【】〔〕［］｛｝〈〉《》“”‘’…‥―—–〜～　")


def is_ja_letter(ch):
    """和文の文字のうち、約物（句読点・括弧）でないもの。"""
    return is_wide(ch) and ch not in _JA_PUNCT


# --------------------------------------------------------------------------
# pandoc AST の小道具
# --------------------------------------------------------------------------
INLINE_TYPES = {
    "Str", "Emph", "Underline", "Strong", "Strikeout", "Superscript", "Subscript",
    "SmallCaps", "Quoted", "Cite", "Code", "Space", "SoftBreak", "LineBreak",
    "Math", "RawInline", "Link", "Image", "Note", "Span",
}
BLOCK_TYPES = {
    "Plain", "Para", "LineBlock", "CodeBlock", "RawBlock", "BlockQuote", "OrderedList",
    "BulletList", "DefinitionList", "Header", "HorizontalRule", "Table", "Figure", "Div",
}


def Str(s):
    return {"t": "Str", "c": s}


def Space():
    return {"t": "Space"}


def RawInline(fmt, s):
    return {"t": "RawInline", "c": [fmt, s]}


def RawBlock(fmt, s):
    return {"t": "RawBlock", "c": [fmt, s]}


def Para(inl):
    return {"t": "Para", "c": inl}


def Plain(inl):
    return {"t": "Plain", "c": inl}


def Span(ident, classes, inl, kv=None):
    return {"t": "Span", "c": [[ident, classes, kv or []], inl]}


def Div(ident, classes, blocks, kv=None):
    return {"t": "Div", "c": [[ident, classes, kv or []], blocks]}


def Strong(inl):
    return {"t": "Strong", "c": inl}


def text_inlines(s):
    """文字列を Str / Space の列にする。"""
    out = []
    for i, part in enumerate(s.split(" ")):
        if i:
            out.append(Space())
        if part:
            out.append(Str(part))
    return out


def iter_nodes(node):
    """AST の全ノード（'t' を持つ dict）を文書順（行きがけ順）に列挙する。"""
    stack = [node]
    while stack:
        x = stack.pop()
        if isinstance(x, dict):
            if "t" in x:
                yield x
            c = x.get("c")
            if isinstance(c, (list, dict)):
                stack.append(c)
        elif isinstance(x, list):
            stack.extend(reversed(x))


def _is_list_of(x, types):
    return (
        isinstance(x, list)
        and len(x) > 0
        and all(isinstance(e, dict) and e.get("t") in types for e in x)
    )


def transform(node, inline_fn=None, block_fn=None):
    """AST を葉から根へ書き換える。

    inline_fn(list) -> list : すべてのインライン列に適用
    block_fn(list)  -> list : すべてのブロック列に適用
    """
    if isinstance(node, list):
        for i, child in enumerate(node):
            node[i] = transform(child, inline_fn, block_fn)
        if inline_fn and _is_list_of(node, INLINE_TYPES):
            return inline_fn(node)
        if block_fn and _is_list_of(node, BLOCK_TYPES):
            return block_fn(node)
        return node
    if isinstance(node, dict):
        if "c" in node and isinstance(node["c"], (list, dict)):
            node["c"] = transform(node["c"], inline_fn, block_fn)
        return node
    return node


def strip_private(node):
    """番号付けで付けた注釈（'_qi'）を取り除く（pandoc に渡す直前に呼ぶ）。"""
    for x in iter_nodes(node):
        x.pop("_qi", None)
    return node


def stringify(node, math="tex"):
    """AST をプレーンテキストにする。math='tex' なら $...$ を残し、'drop' なら捨てる。"""
    out = []

    def go(x):
        if isinstance(x, list):
            for e in x:
                go(e)
        elif isinstance(x, dict):
            t = x.get("t")
            if t == "Str":
                out.append(x["c"])
            elif t in ("Space", "SoftBreak", "LineBreak"):
                out.append(" ")
            elif t == "Math":
                if x["c"][0]["t"] == "InlineMath":
                    if math == "tex":
                        out.append("$" + x["c"][1].strip() + "$")
                elif math == "tex":
                    out.append(" ")
            elif t == "Code":
                out.append(x["c"][1])
            elif t == "CodeBlock":
                out.append(x["c"][1] + "\n")
            elif t in ("RawInline", "RawBlock"):
                fmt, s = x["c"]
                m = re.match(r"\\(?:eq)?ref\{([^}]*)\}$", s.strip())
                if fmt in ("tex", "latex") and not m and not s.startswith("\\cite"):
                    out.append(s)
            elif t == "Note":
                pass
            elif t == "Image":
                go(x["c"][1])
            elif t == "Figure":
                go(x["c"][1][1])  # キャプションのみ（画像の alt と重複するため）
                out.append("\n")
            elif t == "Link":
                go(x["c"][1])
            elif "c" in x:
                go(x["c"])
                if t in BLOCK_TYPES:
                    out.append("\n")
        # それ以外（文字列の属性など）は無視

    go(node)
    return re.sub(r"[ \t]+", " ", "".join(out)).strip()


def first_char(inlines):
    for x in inlines:
        t = x["t"]
        if t == "Str":
            return x["c"][:1]
        if t in ("Space", "SoftBreak", "LineBreak"):
            return " "
        if t in ("Math", "Code", "RawInline", "Image", "Note"):
            return "x"  # 欧文扱い
        if t in ("Emph", "Strong", "Underline", "Strikeout", "Superscript", "Subscript", "SmallCaps"):
            r = first_char(x["c"])
            if r:
                return r
        elif t in ("Span", "Link", "Quoted"):
            r = first_char(x["c"][1])
            if r:
                return r
    return ""


def last_char(inlines):
    for x in reversed(inlines):
        t = x["t"]
        if t == "Str":
            return x["c"][-1:]
        if t in ("Space", "SoftBreak", "LineBreak"):
            return " "
        if t in ("Math", "Code", "RawInline", "Image", "Note"):
            return "x"
        if t in ("Emph", "Strong", "Underline", "Strikeout", "Superscript", "Subscript", "SmallCaps"):
            r = last_char(x["c"])
            if r:
                return r
        elif t in ("Span", "Link", "Quoted"):
            r = last_char(x["c"][1])
            if r:
                return r
    return ""


# --------------------------------------------------------------------------
# 幅の見積もり（表の列幅を決めるため）
# --------------------------------------------------------------------------
_MATH_INVISIBLE = re.compile(
    r"\\(?:left|right|bigl|bigr|Bigl|Bigr|biggl|biggr|big|Big|mathrm|mathcal|mathsf|mathbb|mathbf|boldsymbol|"
    r"text|hat|widehat|tilde|bar|vec|dot|vb|tfrac|frac|dfrac|sqrt|quad|qquad|displaystyle|operatorname|"
    r"begin|end|label)\b|\\[,;:! ]")
_MATH_DELIMS = re.compile(r"\\(?:ket|bra|braket|ketbra|expval|abs|norm)\b")


def math_width_em(tex):
    """数式のおおよその幅（em）。厳密である必要はない。"""
    extra = 0.8 * len(_MATH_DELIMS.findall(tex))
    t = _MATH_DELIMS.sub("", tex)
    t = _MATH_INVISIBLE.sub("", t)
    t = re.sub(r"\\[A-Za-z]+", "x", t)
    t = re.sub(r"[{}_^&\\\s]", "", t)
    return 0.55 * len(t) + extra


def width_em(node):
    """インライン列／ブロック列のおおよその幅（全角 1 文字 = 1em）。"""
    w = 0.0
    for x in iter_nodes(node):
        t = x["t"]
        if t == "Str":
            w += sum(1.0 if is_wide(c) else 0.55 for c in x["c"])
        elif t in ("Space", "SoftBreak"):
            w += 0.3
        elif t == "Math":
            w += math_width_em(x["c"][1])
        elif t == "Code":
            w += 0.55 * len(x["c"][1])
        elif t == "RawInline":
            m = re.match(r"\\(?:eq)?ref\{", x["c"][1])
            w += 2.0 if m else 4.0
    return w


def table_rows(table):
    """Table ノードの全行（ヘッダ・本体・フッタ）を、セルのリストのリストで返す。"""
    _attr, _cap, _specs, head, bodies, foot = table["c"]
    rows = list(head[1])
    for body in bodies:
        rows += list(body[2]) + list(body[3])
    rows += list(foot[1])
    return [r[1] for r in rows]


def table_natural_widths(table):
    """各列を折り返さずに組んだときのおおよその幅（em）。"""
    n = len(table["c"][2])
    nat = [1.0] * n
    for cells in table_rows(table):
        col = 0
        for cell in cells:
            span = cell[3]
            if span == 1 and col < n:
                nat[col] = max(nat[col], width_em(cell[4]))
            col += span
    return nat


def table_col_fractions(nat, avail_em, pad_em=1.3, min_em=5.0):
    """列幅の配分を決める。折り返しが不要なら None、必要なら各列の割合（合計 1）。"""
    n = len(nat)
    if sum(nat) + pad_em * n <= avail_em:
        return None
    fair = avail_em / n - pad_em
    fixed = [i for i in range(n) if nat[i] <= max(fair, min_em)]
    flex = [i for i in range(n) if i not in fixed]
    w = list(nat)
    rest = avail_em - pad_em * n - sum(nat[i] for i in fixed)
    if flex and rest >= min_em * len(flex):
        weights = [nat[i] ** 0.6 for i in flex]
        tot = sum(weights)
        for i, wt in zip(flex, weights):
            w[i] = max(min_em, rest * wt / tot)
    else:  # 狭い列だけでも収まらない：全体を縮める
        weights = [max(x, 2.0) ** 0.6 for x in nat]
        tot = sum(weights)
        w = [(avail_em - pad_em * n) * wt / tot for wt in weights]
    total = sum(x + pad_em for x in w)
    return [(x + pad_em) / total for x in w]


# --------------------------------------------------------------------------
# pandoc の呼び出し
# --------------------------------------------------------------------------
def run_pandoc(args, input_text):
    if not PANDOC:
        raise RuntimeError("pandoc が見つかりません（/workspace/tools/pandoc/bin/pandoc）")
    p = subprocess.run([PANDOC] + args, input=input_text.encode("utf-8"), capture_output=True)
    if p.returncode != 0:
        raise RuntimeError("pandoc failed: " + p.stderr.decode("utf-8", "replace"))
    return p.stdout.decode("utf-8")


def parse_markdown(text):
    return json.loads(run_pandoc(["-f", PANDOC_FROM, "-t", "json"], text))


def write_ast(doc, to, extra=()):
    return run_pandoc(["-f", "json", "-t", to, "--wrap=none"] + list(extra), json.dumps(doc))


# --------------------------------------------------------------------------
# 原稿の前処理
# --------------------------------------------------------------------------
_CODE_FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
_DIV_OPEN = re.compile(r"^\s{0,3}:::+\s*(\{.*\}|[A-Za-z][\w-]*)\s*:*\s*$")
_DIV_OPEN_MIXED = re.compile(r"^\s{0,3}(:::+)\s*([A-Za-z][\w-]*)\s*\{(.*)\}\s*:*\s*$")  # ::: question {title="…"}
_DIV_CLOSE = re.compile(r"^\s{0,3}:::+\s*$")
_TITLE_ATTR = re.compile(r"""title\s*=\s*(?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)')""")
_HEADING = re.compile(r"^#{1,6}\s+\S")
_LIST_ITEM = re.compile(r"^\s{0,3}(?:[-*+]|\d{1,3}[.)])\s+\S")
TITLE_TOKEN = "QITITLE%06d"
_title_counter = [0]


def _dd_toggle(line):
    """その行が別行立て数式の開始／終了（$$ が奇数個、行頭か行末にある）か。"""
    s = line.strip()
    if not (s.startswith("$$") or s.endswith("$$")):
        return False
    n = len(re.findall(r"(?<!\\)\$\$", s))
    return n % 2 == 1


def normalize_source(text, titles, notes=None):
    """規約どおりの原稿を pandoc が確実に解釈できる形に整える。

    - `:::` の行、見出し行の前後に空行がなければ補う。
    - 段落の直後に空行なしで箇条書きが始まっていれば空行を補う。
    - `$$ … $$` の内部の空行を取り除く（空行があると pandoc が数式と認識しない）。
    - ボックスの title="…" を一時的なトークンに置き換える（属性値の中では
      `\\{` などのバックスラッシュが pandoc に食われるため。題は後で別途
      Markdown として解釈する）。

    titles: トークン → 題の原文 を書き込む dict。
    notes: 吸収した逸脱を (行番号, メッセージ) で追記するリスト（省略可）。
    """
    text = text.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff")
    lines = text.split("\n")
    out = []
    in_code = None
    in_math = False
    list_ctx = False

    def note(i, msg):
        if notes is not None:
            notes.append((i + 1, msg))

    def need_blank_before(i, what):
        if out and out[-1].strip() != "":
            out.append("")
            note(i, f"{what}の前に空行がない（ビルド時に補った）")

    n = len(lines)
    pending_blank_after = False
    for i, line in enumerate(lines):
        if pending_blank_after:
            pending_blank_after = False
            if line.strip() != "":
                out.append("")
        if in_code:
            out.append(line)
            m = _CODE_FENCE.match(line)
            if m and m.group(1)[0] == in_code[0] and len(m.group(1)) >= len(in_code) and line.strip() == m.group(1):
                in_code = None
            continue
        if in_math:
            if line.strip() == "":
                note(i, "$$ … $$ の内部に空行がある（ビルド時に取り除いた）")
                continue
            out.append(line)
            if _dd_toggle(line):
                in_math = False
            continue
        m = _CODE_FENCE.match(line)
        if m:
            in_code = m.group(1)
            out.append(line)
            list_ctx = False
            continue
        if _dd_toggle(line):
            # 閉じる $$ が妥当な範囲にあるときだけ数式として扱う
            ok = False
            for j in range(i + 1, min(n, i + 200)):
                lj = lines[j]
                if _dd_toggle(lj):
                    ok = True
                    break
                if _HEADING.match(lj) or _DIV_OPEN.match(lj) or _DIV_CLOSE.match(lj):
                    break
            if ok:
                in_math = True
            out.append(line)
            continue
        if _DIV_CLOSE.match(line):
            if out and out[-1].strip() != "":  # 規約の例もこう書いているので、逸脱としては記録しない
                out.append("")
            out.append(line.strip())
            pending_blank_after = True
            list_ctx = False
            continue
        mm = _DIV_OPEN_MIXED.match(line)
        if mm:
            # pandoc は「::: 種類 {属性}」という書き方を解釈しない。規約の形「::: {.種類 属性}」に直す
            line = f"{mm.group(1)} {{.{mm.group(2)} {mm.group(3).strip()}}}"
            note(i, f"ボックスの開始行が「::: {mm.group(2)} {{…}}」になっている（規約は「::: {{.{mm.group(2)} …}}」。ビルド時に読み替えた）")
        if _DIV_OPEN.match(line):
            need_blank_before(i, "「::: {…}」")

            def repl(m):
                raw = m.group(1) if m.group(1) is not None else m.group(2)
                raw = raw.replace('\\"', '"').replace("\\'", "'")
                _title_counter[0] += 1
                tok = TITLE_TOKEN % _title_counter[0]
                titles[tok] = raw
                return f'title="{tok}"'

            out.append(_TITLE_ATTR.sub(repl, line.strip()))
            pending_blank_after = True
            list_ctx = False
            continue
        if _HEADING.match(line):
            need_blank_before(i, "見出し")
            out.append(line)
            pending_blank_after = True
            list_ctx = False
            continue
        if _LIST_ITEM.match(line):
            prev = out[-1] if out else ""
            if (
                not list_ctx
                and prev.strip() != ""
                and not prev.startswith((" ", "\t", ">", "|"))
                and not line.lstrip().startswith("|")
            ):
                out.append("")
                note(i, "箇条書きの前に空行がない（ビルド時に補った）")
            list_ctx = True
            out.append(line)
            continue
        if line.strip() == "":
            out.append(line)
            continue
        # 通常の行
        if out and out[-1].strip() == "" and not line.startswith((" ", "\t")):
            list_ctx = False
        out.append(line)
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------
# マクロ
# --------------------------------------------------------------------------
def load_macros(path=None):
    """macros.tex を読み、KaTeX の macros オプション用の dict にする。"""
    path = path or os.path.join(BUILD_DIR, "macros.tex")
    macros = {}
    with open(path, encoding="utf-8") as f:
        for ln, line in enumerate(f, 1):
            s = line.split("%")[0].strip() if not line.lstrip().startswith("%") else ""
            if not s:
                continue
            m = re.match(r"\\(?:re)?newcommand\{(\\[A-Za-z]+)\}(?:\[(\d)\])?\{(.*)\}$", s)
            if m:
                macros[m.group(1)] = m.group(3)
                continue
            m = re.match(r"\\DeclareMathOperator\*?\{(\\[A-Za-z]+)\}\{(.*)\}$", s)
            if m:
                macros[m.group(1)] = "\\operatorname{%s}" % m.group(2)
                continue
            raise ValueError(f"{path}:{ln}: 解釈できないマクロ定義: {s}")
    return macros


# --------------------------------------------------------------------------
# 本のモデル
# --------------------------------------------------------------------------
_RAW_MATH_ENV = re.compile(
    r"\\begin\{(equation|align|aligned|gather|gathered|multline|eqnarray|alignat|split|displaymath)\*?\}")


class Part:
    def __init__(self, number, title, appendix=False):
        self.number = number  # 'I', 'II', … / None
        self.title = title
        self.appendix = appendix
        self.chapters = []

    @property
    def display(self):
        if self.appendix:
            return self.title or "付録"
        if self.number:
            return f"第{self.number}部"
        return ""

    @property
    def full_title(self):
        if self.appendix:
            return self.title or "付録"
        if self.number:
            return f"第{self.number}部　{self.title}"
        return self.title or ""


class Chapter:
    def __init__(self, book, part, spec):
        self.book = book
        self.part = part
        self.file = spec["file"]
        self.slug = os.path.splitext(os.path.basename(self.file))[0]
        self.path = os.path.join(book.source_dir, self.file)
        self.relpath = os.path.relpath(self.path, ROOT)
        self.label = spec.get("label") or ""
        self.kind = spec.get("kind", "chapter")
        self.expected_title = spec.get("title", "")
        self.num = ""  # '0', '7', 'A'
        self.exists = os.path.exists(self.path)
        self.title_inlines = text_inlines(self.expected_title)
        self.blocks = []
        self.sections = []  # [{id, num, level, inlines, children}]
        self.boxes = []  # 索引用
        self.cites = []
        self.interactives = []
        self.label_alias = None

    @property
    def display(self):
        """「序章」「第7章」「付録A」"""
        if self.kind == "prologue":
            return "序章"
        if self.kind == "appendix":
            return f"付録{self.num}"
        return f"第{self.num}章"

    @property
    def short(self):
        """目次用の短い番号表示。"""
        if self.kind == "prologue":
            return "序章"
        return self.num

    @property
    def title_text(self):
        return stringify(self.title_inlines)

    @property
    def where(self):
        return self.relpath


class Book:
    def __init__(self, config_path, log=None):
        self.log = log or Log()
        self.config_path = os.path.abspath(config_path)
        base = os.path.dirname(self.config_path)
        with open(self.config_path, encoding="utf-8") as f:
            cfg = yaml.safe_load(f)
        self.cfg = cfg
        self.title = cfg.get("title", "")
        self.subtitle = cfg.get("subtitle", "")
        self.author = cfg.get("author", "") or ""
        self.lang = cfg.get("lang", "ja")

        def P(key, default):
            return os.path.normpath(os.path.join(base, cfg.get(key, default)))

        self.source_dir = P("source_dir", "../book")
        self.refs_dir = P("refs_dir", "../book/refs")
        self.figures_dir = P("figures_dir", "../figures")
        self.interactive_dir = P("interactive_dir", "../interactive")
        self.output_dir = P("output_dir", "../dist")

        self.parts = []
        self.chapters = []
        n_chap = 0
        n_app = 0
        for pspec in cfg.get("parts", []):
            part = Part(
                str(pspec["number"]) if pspec.get("number") is not None else None,
                pspec.get("title", ""),
                bool(pspec.get("appendix")),
            )
            for cspec in pspec.get("chapters", []):
                ch = Chapter(self, part, cspec)
                if part.appendix and "kind" not in cspec:
                    ch.kind = "appendix"
                if ch.kind == "prologue":
                    ch.num = "0"
                elif ch.kind == "appendix":
                    ch.num = chr(ord("A") + n_app)
                    n_app += 1
                else:
                    n_chap += 1
                    ch.num = str(n_chap)
                if not ch.label:
                    ch.label = "ch:" + (ch.num if ch.kind == "appendix" else "%02d" % int(ch.num))
                part.chapters.append(ch)
                self.chapters.append(ch)
            self.parts.append(part)

        self.labels = {}  # label -> {kind, num, chapter, id}
        self.titles_raw = {}  # トークン -> 題の原文
        self.titles = {}  # トークン -> inlines
        self.refs = {}  # key -> entry
        self.source_notes = {}  # relpath -> [(line, msg)]
        self.macros = load_macros()

    # ---- 読み込み ---------------------------------------------------------
    @property
    def present(self):
        return [c for c in self.chapters if c.exists]

    def load(self):
        for ch in self.chapters:
            if not ch.exists:
                self.log.warn(f"章ファイルがありません。スキップします（{ch.display}「{ch.expected_title}」）", ch.relpath)
                # 章番号は book.yaml で決まるので、未執筆の章への参照も番号だけは出せる
                self.labels[ch.label] = {"kind": "ch", "num": ch.num, "chapter": ch, "id": ch.label,
                                         "title": ch.expected_title, "missing": True}
        known = {os.path.basename(c.path) for c in self.chapters}
        if os.path.isdir(self.source_dir):
            for fn in sorted(os.listdir(self.source_dir)):
                if fn.endswith(".md") and fn not in known:
                    self.log.warn("book.yaml に登録されていない原稿ファイルです（ビルドに含まれません）",
                                  os.path.relpath(os.path.join(self.source_dir, fn), ROOT))

        def parse(ch):
            with open(ch.path, encoding="utf-8") as f:
                src = f.read()
            notes = []
            norm = normalize_source(src, self.titles_raw, notes)
            self.source_notes[ch.relpath] = notes
            return parse_markdown(norm)

        present = self.present
        with ThreadPoolExecutor(max_workers=4) as ex:
            docs = list(ex.map(parse, present))
        for ch, doc in zip(present, docs):
            ch.blocks = doc["blocks"]
            self.api_version = doc["pandoc-api-version"]
        if not present:
            self.api_version = json.loads(run_pandoc(["-f", "markdown", "-t", "json"], ""))["pandoc-api-version"]
        self._parse_titles()
        for ch in present:
            self._number_chapter(ch)
        self.load_refs()
        return self

    def _parse_titles(self):
        """ボックスの題（属性値）を Markdown のインラインとして解釈する。"""
        if not self.titles_raw:
            return
        src = "\n\n".join(f"[]{{#{tok}}}{raw}" for tok, raw in self.titles_raw.items())
        doc = parse_markdown(src + "\n")
        for b in doc["blocks"]:
            if b["t"] in ("Para", "Plain") and b["c"] and b["c"][0]["t"] == "Span":
                tok = b["c"][0]["c"][0][0]
                self.titles[tok] = b["c"][1:]
        for tok, raw in self.titles_raw.items():
            if tok not in self.titles:
                self.titles[tok] = text_inlines(raw)

    def chapter_of_label(self, label):
        """ラベルの名前（sec:07-chsh の「07」）から、それが属するはずの章を求める。"""
        m = re.match(r"[a-z]+:(\d{2}|[A-Z])(?:-|$)", label or "")
        if not m:
            return None
        code = m.group(1)
        for ch in self.chapters:
            if ch.label == "ch:" + code:
                return ch
        return None

    def make_doc(self, blocks):
        return {"pandoc-api-version": self.api_version, "meta": {}, "blocks": blocks}

    # ---- 番号付け ---------------------------------------------------------
    def register(self, label, kind, num, ch, anchor=None, title=""):
        if not label:
            return
        if label in self.labels:
            other = self.labels[label]
            self.log.warn(
                f"ラベル {label} が重複しています（最初の定義: {other['chapter'].relpath}）。最初のものを使います", ch.where)
            return
        self.labels[label] = {"kind": kind, "num": num, "chapter": ch, "id": anchor or label, "title": title}

    def _number_chapter(self, ch):
        log = self.log
        blocks = ch.blocks
        # --- 章見出し ---
        if blocks and blocks[0]["t"] == "Header" and blocks[0]["c"][0] == 1:
            h = blocks.pop(0)
            ch.title_inlines = h["c"][2]
            hid = h["c"][1][0]
            if hid and hid != ch.label:
                log.warn(f"章のラベルが {hid} になっています（規約では {ch.label}）。両方を有効にします", ch.where)
                ch.label_alias = hid
            elif not hid:
                log.warn(f"章見出しにラベル {{#{ch.label}}} がありません（ビルド時に補った）", ch.where)
        else:
            log.warn("ファイルの先頭が章見出し（# 題 {#ch:NN}）ではありません。book.yaml の題を使います", ch.where)
        if ch.expected_title and ch.title_text != ch.expected_title:
            a = unicodedata.normalize("NFKC", ch.title_text).replace(" ", "")
            b = unicodedata.normalize("NFKC", ch.expected_title).replace(" ", "")
            if a != b:
                log.warn(f"章題が OUTLINE（book.yaml）と異なります：「{ch.title_text}」≠「{ch.expected_title}」", ch.where)
        self.register(ch.label, "ch", ch.num, ch, anchor=ch.label, title=ch.title_text)
        if ch.label_alias:
            self.register(ch.label_alias, "ch", ch.num, ch, anchor=ch.label, title=ch.title_text)

        # --- 生の LaTeX 数式環境（規約外）を別行立て数式として扱う ---
        def fix_raw(bl):
            out = []
            for b in bl:
                if (b["t"] == "RawBlock" and b["c"][0] in ("tex", "latex")
                        and _RAW_MATH_ENV.match(b["c"][1].strip())):
                    log.warn("$$ で囲まれていない LaTeX の数式環境があります（別行立て数式として処理した）", ch.where)
                    out.append(Para([{"t": "Math", "c": [{"t": "DisplayMath"}, b["c"][1].strip()]}]))
                else:
                    out.append(b)
            return out

        ch.blocks = blocks = transform(blocks, None, fix_raw)

        counters = {"sec": 0, "sub": 0, "eq": 0, "fig": 0, "tbl": 0, "definition": 0, "theorem": 0, "example": 0,
                    "auto": 0, "note": 0}
        cur_sec = None
        cur_sec_id = None  # 直近の見出しの id（検索・索引用）

        for x in iter_nodes(blocks):
            t = x["t"]
            if t == "Header":
                level, attr, inl = x["c"]
                if level == 1:
                    log.warn("章見出し（#）が 2 つ以上あります。2 つ目以降は節として扱います", ch.where)
                    level = x["c"][0] = 2
                unnumbered = "unnumbered" in attr[1]
                if level == 2:
                    if not unnumbered:
                        counters["sec"] += 1
                        counters["sub"] = 0
                        num = f"{ch.num}.{counters['sec']}"
                    else:
                        num = ""
                elif level == 3:
                    if not unnumbered:
                        counters["sub"] += 1
                        num = f"{ch.num}.{counters['sec']}.{counters['sub']}"
                    else:
                        num = ""
                else:
                    num = ""
                if not attr[0]:
                    counters["auto"] += 1
                    attr[0] = f"sec:{ch.slug}-auto-{counters['auto']}"
                    title = stringify(inl)
                    if level == 2:
                        log.warn(f"節「{title}」にラベルがありません", ch.where)
                else:
                    self.register(attr[0], "sec", num or "??", ch, title=stringify(inl))
                    if attr[0] in self.labels and not num and level <= 3:
                        pass
                entry = {"id": attr[0], "num": num, "level": level, "inlines": inl, "children": []}
                x["_qi"] = {"num": num}
                if level == 2:
                    ch.sections.append(entry)
                    cur_sec = entry
                elif level == 3 and cur_sec is not None:
                    cur_sec["children"].append(entry)
                elif level == 3:
                    ch.sections.append(entry)
                cur_sec_id = attr[0]
            elif t == "Math" and x["c"][0]["t"] == "DisplayMath":
                tex = x["c"][1]
                labels = re.findall(r"\\label\s*\{([^}]*)\}", tex)
                if labels:
                    counters["eq"] += 1
                    num = f"{ch.num}.{counters['eq']}"
                    if len(labels) > 1:
                        log.warn(f"1 つの $$ ブロックに \\label が複数あります（{', '.join(labels)}）。同じ番号 ({num}) を割り当てます", ch.where)
                    if re.search(r"\\tag\s*\{", tex):
                        log.warn(f"式 {labels[0]} に \\tag が書かれています（無視して自動番号 ({num}) を使います）", ch.where)
                    for lb in labels:
                        self.register(lb.strip(), "eq", num, ch, anchor=labels[0].strip())
                    x["_qi"] = {"num": num, "label": labels[0].strip()}
            elif t == "Figure":
                attr = x["c"][0]
                counters["fig"] += 1
                num = f"{ch.num}.{counters['fig']}"
                img = next((y for y in iter_nodes(x["c"][2]) if y["t"] == "Image"), None)
                if not attr[0] and img is not None and img["c"][0][0]:
                    attr[0] = img["c"][0][0]
                if not attr[0]:
                    counters["auto"] += 1
                    attr[0] = f"fig:{ch.slug}-auto-{counters['auto']}"
                    log.warn(f"図 {num} にラベルがありません", ch.where)
                else:
                    self.register(attr[0], "fig", num, ch)
                info = {"num": num, "id": attr[0], "section": cur_sec_id}
                if img is not None:
                    kv = dict(img["c"][0][2])
                    kv.update(dict(attr[2]))
                    info.update(src=img["c"][2][0], width=kv.get("width"), interactive=kv.get("interactive"))
                    if kv.get("interactive") and kv["interactive"] not in ch.interactives:
                        ch.interactives.append(kv["interactive"])
                x["_qi"] = info
            elif t == "Table":
                attr = x["c"][0]
                if not attr[0] and not x["c"][1][1]:
                    continue  # キャプションもラベルもない表には番号を付けない
                counters["tbl"] += 1
                num = f"{ch.num}.{counters['tbl']}"
                if attr[0]:
                    self.register(attr[0], "tbl", num, ch)
                x["_qi"] = {"num": num}
            elif t == "Div":
                attr = x["c"][0]
                kinds = [c for c in attr[1] if c in BOX_KINDS]
                if not kinds:
                    if attr[1] or attr[0]:
                        log.warn(f"未知のボックス種類 {{{' '.join('.' + c for c in attr[1])}}} です（そのまま本文として出力します）", ch.where)
                    continue
                kind = kinds[0]
                heading, numbering = BOX_KINDS[kind]
                kv = dict(attr[2])
                title_tok = kv.get("title")
                title_inl = self.titles.get(title_tok) if title_tok else None
                if title_tok and title_inl is None:
                    title_inl = text_inlines(title_tok)
                num = ""
                if numbering == "chapter":
                    counters[kind] += 1
                    num = f"{ch.num}.{counters[kind]}"
                elif numbering == "explicit":
                    num = str(kv.get("number", "")).strip()
                    if not num:
                        m = re.match(r"post:(\d+)$", attr[0] or "")
                        num = m.group(1) if m else "?"
                        log.warn(f"要請ボックス {attr[0] or ''} に number=\"…\" がありません（{num} とします）", ch.where)
                if attr[0]:
                    if numbering:
                        self.register(attr[0], BOX_LABEL_PREFIX[kind], num, ch,
                                      title=stringify(title_inl) if title_inl else "")
                    else:
                        self.register(attr[0], kind, "", ch)
                elif numbering:
                    counters["auto"] += 1
                    attr[0] = f"{BOX_LABEL_PREFIX[kind]}:{ch.slug}-auto-{counters['auto']}"
                    log.warn(f"{heading} {num} にラベルがありません", ch.where)
                x["_qi"] = {"kind": kind, "num": num, "title": title_inl, "id": attr[0]}
                if numbering:
                    ch.boxes.append({"kind": kind, "num": num, "id": attr[0], "title": title_inl,
                                     "heading": heading})
            elif t == "RawInline" and x["c"][0] in ("tex", "latex"):
                m = re.match(r"\\cite\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", x["c"][1])
                if m:
                    for k in m.group(1).split(","):
                        k = k.strip()
                        if k and k not in ch.cites:
                            ch.cites.append(k)

    # ---- 文献 -------------------------------------------------------------
    def load_refs(self):
        self.refs = {}
        self.ref_sources = {}
        if not os.path.isdir(self.refs_dir):
            return
        fields = ("label", "authors", "year", "title", "venue", "url")
        for fn in sorted(os.listdir(self.refs_dir)):
            if not fn.endswith((".yaml", ".yml")):
                continue
            path = os.path.join(self.refs_dir, fn)
            rel = os.path.relpath(path, ROOT)
            try:
                with open(path, encoding="utf-8") as f:
                    data = yaml.safe_load(f)
            except Exception as e:  # YAML の構文エラーでビルド全体を止めない
                self.log.warn(f"YAML として読めません（この文献ファイルを無視します）: {str(e).splitlines()[0]}", rel)
                continue
            if data is None:
                continue
            if isinstance(data, dict):
                data = data.get("references") or data.get("refs") or []
            if not isinstance(data, list):
                self.log.warn("文献データがリスト形式ではありません（無視します）", rel)
                continue
            for e in data:
                if not isinstance(e, dict) or not e.get("key"):
                    self.log.warn("key のない文献項目があります（無視します）", rel)
                    continue
                key = str(e["key"]).strip()
                e = {k: ("" if v is None else str(v).strip()) for k, v in e.items()}
                if not e.get("label"):
                    self.log.warn(f"文献 {key} に label がありません（key を表示に使います）", rel)
                    e["label"] = key
                if key in self.refs:
                    first = self.refs[key]
                    diff = [k for k in fields if _norm(first.get(k, "")) != _norm(e.get(k, ""))]
                    if diff:
                        self.log.warn(
                            f"文献 {key} の内容が {self.ref_sources[key]} と食い違っています（{', '.join(diff)}）。"
                            f"{self.ref_sources[key]} の内容を使います", rel)
                    if not first.get("note") and e.get("note"):
                        first["note"] = e["note"]
                    continue
                self.refs[key] = e
                self.ref_sources[key] = rel

    def parse_inline_strings(self, strings):
        """文字列のリストを、それぞれ Markdown のインライン列として解釈する（1 回の pandoc 呼び出し）。"""
        strings = list(strings)
        if not strings:
            return []
        src = "\n\n".join(f"[]{{#QISTR{i:06d}}}{s}" for i, s in enumerate(strings))
        doc = parse_markdown(src.replace("\r", "") + "\n")
        res = {}
        for b in doc["blocks"]:
            if b["t"] in ("Para", "Plain") and b["c"] and b["c"][0]["t"] == "Span":
                m = re.match(r"QISTR(\d{6})$", b["c"][0]["c"][0][0])
                if m:
                    res[int(m.group(1))] = b["c"][1:]
        return [res.get(i, text_inlines(s)) for i, s in enumerate(strings)]

    def ref_inlines(self):
        """文献の title / venue / note / authors をインライン列にしたもの。key -> {field: inlines}"""
        if getattr(self, "_ref_inl", None) is None:
            fields = ("authors", "title", "venue", "note")
            items = [(k, f) for k in self.refs for f in fields if self.refs[k].get(f)]
            # 1 行に収める（改行があると段落が分かれてしまう）
            parsed = self.parse_inline_strings(re.sub(r"\s*\n\s*", " ", self.refs[k][f]) for k, f in items)
            self._ref_inl = {}
            for (k, f), inl in zip(items, parsed):
                self._ref_inl.setdefault(k, {})[f] = inl
        return self._ref_inl

    def sorted_refs(self):
        def key(e):
            lab = unicodedata.normalize("NFKD", e.get("label", ""))
            lab = "".join(c for c in lab if not unicodedata.combining(c))
            return (lab.casefold(), e.get("year", ""), e["key"])

        return sorted(self.refs.values(), key=key)

    def cited_in(self):
        """key -> その文献を引用している章のリスト"""
        m = {}
        for ch in self.present:
            for k in ch.cites:
                m.setdefault(k, []).append(ch)
        return m


def _norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(s))).strip().rstrip(".。")


# --------------------------------------------------------------------------
# レンダラ（HTML / LaTeX 共通部分）
# --------------------------------------------------------------------------
_REF_RE = re.compile(r"\\(eqref|ref)\s*\{([^}]*)\}")
_CITE_RE = re.compile(r"\\cite\s*(?:\[([^\]]*)\])?\s*\{([^}]*)\}")
_LABEL_RE = re.compile(r"\s*\\label\s*\{[^}]*\}[ \t]*")
_ENV_FIX = [
    (re.compile(r"\\begin\{(align|eqnarray|alignat)\*?\}"), r"\\begin{aligned}"),
    (re.compile(r"\\end\{(align|eqnarray|alignat)\*?\}"), r"\\end{aligned}"),
    (re.compile(r"\\begin\{(gather|multline)\*?\}"), r"\\begin{gathered}"),
    (re.compile(r"\\end\{(gather|multline)\*?\}"), r"\\end{gathered}"),
    (re.compile(r"\\(begin|end)\{(equation|displaymath)\*?\}"), ""),
]
_SENT_END = "。．.！？!?）)」』"


class Renderer:
    """出力形式に依存しない AST 書き換えの骨格。サブクラスが out_* を実装する。"""

    target = None

    def __init__(self, book):
        self.book = book
        self.log = book.log
        self.ch = None

    # ---- 参照の解決 ----
    def lookup(self, label):
        e = self.book.labels.get(label)
        if e is None:
            target = self.book.chapter_of_label(label)
            if target is not None and not target.exists:
                # 未執筆の章にあるはずのラベル。原稿の誤りではないので、まとめて報告する
                self.log.note_pending(label, self.ch.where if self.ch else None)
                return None
            self.log.warn(f"未定義のラベル {label} を参照しています（出力は「??」）", self.ch.where if self.ch else None)
        return e

    def clean_math(self, tex, display):
        """数式中の \\label を除き、規約外の環境を吸収する。"""
        tex = _LABEL_RE.sub("\n" if display else " ", tex)
        if display:
            for rx, rep in _ENV_FIX:
                new = rx.sub(rep, tex)
                if new != tex:
                    self.log.warn("別行立て数式で align/equation などの環境が使われています（aligned 等に読み替えた）",
                                  self.ch.where)
                    tex = new
            tex = re.sub(r"\\tag\s*\{[^}]*\}", "", tex)
            tex = re.sub(r"\\(nonumber|notag)\b", "", tex)
        tex = re.sub(r"\n\s*\n", "\n", tex)

        def ref_in_math(m):
            e = self.lookup(m.group(2).strip())
            num = e["num"] if e else "??"
            return self.math_ref(e, f"({num})" if m.group(1) == "eqref" else num)

        tex = _REF_RE.sub(ref_in_math, tex)
        return tex.strip()

    def math_ref(self, entry, text):
        return "\\text{%s}" % text

    # ---- 章の変換 ----
    def transform_chapter(self, ch):
        self.ch = ch
        blocks = copy.deepcopy(ch.blocks)
        self.begin_chapter(ch)
        blocks = transform(blocks, self.tx_inlines, self.tx_blocks)
        blocks = self.end_chapter(ch, blocks)
        strip_private(blocks)
        return blocks

    def begin_chapter(self, ch):
        pass

    def end_chapter(self, ch, blocks):
        return blocks

    def tx_title(self, inlines):
        """見出しやボックスの題（本文の外にあるインライン列）を変換する。"""
        return transform(copy.deepcopy(inlines), self.tx_inlines, self.tx_blocks)

    # ---- インライン ----
    def tx_inlines(self, inl):
        out = []
        n = len(inl)
        i = 0
        while i < n:
            x = inl[i]
            t = x["t"]
            if t == "SoftBreak":
                prev = last_char(out)
                nxt = first_char(inl[i + 1:])
                if not (is_wide(prev) or is_wide(nxt) or prev in ("", " ") or nxt in ("", " ")):
                    out.append(Space())
            elif t == "RawInline" and x["c"][0] in ("tex", "latex"):
                s = x["c"][1].strip()
                m = _REF_RE.fullmatch(s)
                mc = _CITE_RE.fullmatch(s)
                if m:
                    label = m.group(2).strip()
                    e = self.lookup(label)
                    paren = m.group(1) == "eqref"
                    text = None
                    if e and e["kind"] == "ch" and not paren and e["chapter"].kind in ("prologue", "appendix"):
                        # 「第\ref{ch:00}章」→「序章」、「第\ref{ch:A}章」→「付録A」
                        nxt = inl[i + 1] if i + 1 < n else None
                        if (out and out[-1]["t"] == "Str" and out[-1]["c"].endswith("第")
                                and nxt is not None and nxt["t"] == "Str" and nxt["c"].startswith("章")):
                            out[-1] = Str(out[-1]["c"][:-1])
                            if not out[-1]["c"]:
                                out.pop()
                            inl[i + 1] = Str(nxt["c"][1:])
                            text = e["chapter"].display
                        elif e["chapter"].kind == "prologue":
                            if out and out[-1]["t"] == "Str" and out[-1]["c"].endswith("序章"):
                                pass
                            self.log.warn("序章への参照は「第\\ref{ch:00}章」と書くと「序章」になります（単独の \\ref{ch:00} は「0」）",
                                          self.ch.where)
                    if text is None:
                        num = e["num"] if e else "??"
                        text = f"({num})" if paren else num
                    out.extend(self.out_ref(e, text, label))
                elif mc:
                    keys = [k.strip() for k in mc.group(2).split(",") if k.strip()]
                    out.extend(self.out_cite(keys, mc.group(1)))
                else:
                    out.extend(self.out_raw_tex(x))
            elif t == "Math":
                display = x["c"][0]["t"] == "DisplayMath"
                tex = self.clean_math(x["c"][1], display)
                if display:
                    out.extend(self.out_display_math(tex, x.get("_qi")))
                else:
                    prev = last_char(out)
                    nxt = first_char(inl[i + 1:])
                    out.extend(self.out_inline_math(tex, prev, nxt))
            elif t == "Note":
                out.extend(self.out_note(x))
            elif t == "Image":
                out.extend(self.out_inline_image(x))
            else:
                out.append(x)
            i += 1
        # 空になった Str を除く
        return [x for x in out if not (x["t"] == "Str" and x["c"] == "")]

    # ---- ブロック ----
    def tx_blocks(self, blocks):
        out = []
        for b in blocks:
            t = b["t"]
            if t == "Header":
                out.extend(self.out_header(b))
            elif t == "Div" and "_qi" in b:
                out.extend(self.out_box(b))
            elif t == "Figure":
                out.extend(self.out_figure(b))
            elif t == "Table":
                out.extend(self.out_table(b))
            elif t == "RawBlock":
                out.extend(self.out_raw_block(b))
            else:
                out.append(b)
        return self.post_blocks(out)

    def post_blocks(self, blocks):
        return blocks

    # ---- 図のファイル ----
    def find_figure(self, src, exts):
        """原稿に書かれたパス（../figures/x.svg）から、実在するファイルを探す。"""
        base = os.path.splitext(os.path.basename(src))[0]
        cands = []
        for ext in exts:
            cands.append(os.path.join(self.book.figures_dir, base + ext))
            cands.append(os.path.normpath(os.path.join(os.path.dirname(self.ch.path), os.path.splitext(src)[0] + ext)))
        for c in cands:
            if os.path.isfile(c):
                return c
        return None

    def box_heading(self, info):
        """ボックスの見出し（インライン列）を作る。"""
        kind = info["kind"]
        heading, numbering = BOX_KINDS[kind]
        title = self.tx_title(info["title"]) if info.get("title") else None
        head = [Str(heading)]
        if numbering:
            head += [Space(), Str(info["num"])]
            if title:
                head += [Str("（")] + title + [Str("）")]
        elif title:
            if kind == "proof":
                head += [Str("（")] + title + [Str("）")]
            else:
                head += [Str("：")] + title
        return head


def sha1(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()
