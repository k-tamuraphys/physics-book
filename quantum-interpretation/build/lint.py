#!/usr/bin/env python3
"""原稿が meta/FORMAT.md（と meta/STYLE.md の機械的に調べられる部分）に従っているかを調べる。

    python3 build/lint.py                      全章
    python3 build/lint.py book/ch07.md …       指定した章だけ報告する（ラベルの解決には全章を読む）
    python3 build/lint.py --summary            ファイルごとの件数だけを表示
    python3 build/lint.py --level warning      style を表示しない（error だけなら --level error）
    python3 build/lint.py --config build/sample/book.yaml

出力は「ファイル:行: [重大度] 内容」。重大度は 3 段階。

    error    出力が壊れる、または規約の必須事項に反する（未定義の参照、ラベルの重複、
             閉じていない $$ や :::、図のファイルがない、など）
    warning  規約違反だが、ビルドが読み替えて出力できる（空行の不足、::: question {…}、
             align 環境、ラベルの命名、など）
    style    STYLE.md・FORMAT.md §8 の表記上の約束（禁止表現、斜体、半角括弧、など）

終了コード：error か warning があれば 1（--strict なら style でも 1）、なければ 0。
pandoc は使わない（原稿のテキストを直接調べる）ので、ビルド環境がなくても動く。
"""
import argparse
import glob
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from qibook.core import BOX_KINDS, BOX_LABEL_PREFIX, BUILD_DIR, ROOT, Book  # noqa: E402

import yaml  # noqa: E402  （qibook.core が、共有ツール領域の PyYAML を探せるようにしてくれる）

LEVELS = ("error", "warning", "style")

# ---------------------------------------------------------------------------
# 正規表現
# ---------------------------------------------------------------------------
JA = r"\u3040-\u30ff\u3400-\u9fff"  # かな・漢字
RE_CODE_FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
RE_HEADING = re.compile(r"^(#{1,6})[ \t]+(.*?)[ \t]*$")
RE_HEADING_ATTR = re.compile(r"[ \t]*\{([^{}]*)\}$")
RE_DIV_LINE = re.compile(r"^\s{0,3}(:::+)\s*(.*?)\s*:*\s*$")
RE_ATTR_KV = re.compile(r"""([A-Za-z][\w-]*)\s*=\s*(?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)'|(\S+))""")
RE_FIGURE = re.compile(r"!\[(.*)\]\(\s*([^)\s]+)\s*\)(\{[^{}]*\})?")
RE_TABLE_CAPTION = re.compile(r"^\s{0,3}(?::|[Tt]able:)\s*(.*?)\s*$")
RE_REF = re.compile(r"\\(eqref|ref)\s*\{([^}]*)\}")
RE_CITE = re.compile(r"\\cite\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}")
RE_LABEL = re.compile(r"\\label\s*\{([^}]*)\}")
RE_OTHER_REF = re.compile(r"\\(autoref|cref|Cref|pageref|nameref|citep|citet|citeauthor|citeyear|footcite)\b")
RE_PANDOC_CITE = re.compile(r"\[@[A-Za-z][\w:-]*")
RE_BEGIN = re.compile(r"\\begin\s*\{([A-Za-z*]+)\}")
RE_MACRO_DEF = re.compile(r"\\(newcommand|renewcommand|providecommand|def|gdef|let|DeclareMathOperator|newenvironment)\b")
RE_TEX_CMD = re.compile(r"\\([A-Za-z]+)")
RE_HTML_TAG = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9]*)(\s[^<>]*)?/?>")
RE_HTML_COMMENT = re.compile(r"<!--")
RE_FOOTNOTE_DEF = re.compile(r"^\[\^([^\]\s]+)\]:")
RE_FOOTNOTE_REF = re.compile(r"\[\^([^\]\s]+)\](?!:)")
RE_LABEL_NAME = re.compile(r"^(ch|sec|eq|fig|tbl|def|post|thm|ex):(.+)$")
RE_LABEL_BODY = re.compile(r"^(\d\d|[A-Z])-[a-z0-9]+(?:-[a-z0-9]+)*$")
RE_CITE_KEY = re.compile(r"^[a-z][a-z-]*\d{4}[a-z]?$")

MATH_ENV_OK = {"aligned", "pmatrix", "cases"}
MATH_ENV_TOLERATED = {"matrix", "bmatrix", "vmatrix", "Vmatrix", "Bmatrix", "smallmatrix", "array", "gathered",
                      "alignedat", "split", "dcases", "rcases", "subarray"}
MATH_ENV_BAD = {"align", "align*", "equation", "equation*", "eqnarray", "eqnarray*", "gather", "gather*",
                "multline", "multline*", "alignat", "alignat*", "displaymath", "flalign", "flalign*"}

# 見出しに手で書かれた番号
RE_HEAD_NUM = [
    re.compile(r"^第\s*[0-9０-９一二三四五六七八九十]+\s*[章節部](?:\s|　|[:：.．]|$)"),
    re.compile(r"^[0-9０-９]+(?:[.．][0-9０-９]+)+(?:[.．]|\s|　|$)"),
    re.compile(r"^[0-9０-９]+[.．)）]\s"),
    re.compile(r"^§\s*[0-9０-９]"),
    re.compile(r"^(?:付録|Appendix)\s*[A-ZＡ-Ｚ]\b"),
    re.compile(r"^[A-Z][.．][0-9]+(?:\s|　)"),
]
# 本文に手で書かれた番号（\ref を使うべき箇所）
RE_BODY_NUM = [
    (re.compile(r"第\s*[0-9０-９]+\s*章"), "章番号"),
    (re.compile(r"(?<![0-9.])[0-9]+\.[0-9]+(?:\.[0-9]+)?\s*節"), "節番号"),
    (re.compile(r"(?:図|表|定義|定理|例)\s*[0-9]+\.[0-9]+"), "図・表・定義などの番号"),
    (re.compile(r"式\s*[(（]?[0-9A-Z]+\.[0-9]+[)）]?|式\s*[(（][0-9]+[)）]"), "式番号"),
    (re.compile(r"付録\s*[A-ZＡ-Ｚ](?![A-Za-z])"), "付録の記号"),
]
# STYLE.md §3-1 の禁止表現（煽る表現）
BANNED = [
    (re.compile(r"驚くべき"), "驚くべき"),
    (re.compile(r"驚くことに|驚いたことに|驚異的"), "驚くことに 等"),
    (re.compile(r"なんと(?![なかもいで])"), "なんと"),
    (re.compile(r"(?<![\u4e00-\u9fff])実は"), "実は"),
    (re.compile(r"衝撃(?!波)"), "衝撃"),
    (re.compile(r"魔法(?!状態|陣)"), "魔法"),   # 「魔法状態」（magic state）は術語
    (re.compile(r"信じられない|信じがたい"), "信じられない 等"),
]
RE_POST_NUM = re.compile(r"要請\s*[0-9０-９]+(?![0-9]|\s*[つ個件種点番])")
MANY_FUSHIGI = 4  # 「不思議」は 1 章にこの回数以上で指摘する（STYLE：多用しない）
ROADMAP_HEADS = ["ここまでに学んだこと", "浮上した問題", "この章で行うこと", "結論の先取り"]


# ---------------------------------------------------------------------------
class Issue:
    __slots__ = ("file", "line", "level", "msg")

    def __init__(self, file, line, level, msg):
        self.file, self.line, self.level, self.msg = file, line, level, msg

    def __str__(self):
        return f"{self.file}:{self.line}: [{self.level}] {self.msg}"


def mask_code_spans(line):
    """行内のコード（`…`）を同じ長さの空白に置き換える。"""
    out = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "\\" and i + 1 < n and line[i + 1] == "`":
            out.append("  ")
            i += 2
            continue
        if line[i] == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            ticks = line[i:j]
            k = line.find(ticks, j)
            while k != -1 and (k + len(ticks) < n and line[k + len(ticks)] == "`"):
                k2 = k + len(ticks)
                while k2 < n and line[k2] == "`":
                    k2 += 1
                k = line.find(ticks, k2)
            if k == -1:
                out.append(line[i:j])
                i = j
                continue
            out.append(" " * (k + len(ticks) - i))
            i = k + len(ticks)
            continue
        out.append(line[i])
        i += 1
    return "".join(out)


def count_dd(line):
    return len(re.findall(r"(?<!\\)\$\$", line))


def strip_text_cmds(tex):
    r"""\text{…} などの中身（入れ子の {} を含む）を除く（数式中の日本語の検査用）。"""
    rx = re.compile(r"\\(?:text|textrm|textbf|textsf|texttt|textit|mathrm|mbox|hbox|operatorname)\s*\{")
    out = []
    pos = 0
    while True:
        m = rx.search(tex, pos)
        if not m:
            out.append(tex[pos:])
            break
        out.append(tex[pos:m.start()])
        depth = 1
        i = m.end()
        while i < len(tex) and depth:
            c = tex[i]
            if c == "\\":
                i += 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            i += 1
        out.append(" ")
        pos = i
    return "".join(out)


class FileScan:
    """1 つの原稿ファイルを走査した結果。"""

    def __init__(self, path, rel, chapter=None, book=None):
        self.path = path
        self.rel = rel
        self.ch = chapter
        self.book = book
        self.issues = []
        self.defs = []  # (label, line, 種別の説明)
        self.refs = []  # (cmd, label, line, 行の文字列, 開始位置, 終了位置)
        self.cites = []  # (key, line)
        self.figures = []  # (src, line)
        self.interactives = []
        self.postulates = []  # (number, line)
        self.boxes = []  # (kind, line)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        self.ends_with_newline = text.endswith("\n") or text == ""
        self.lines = text.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff").split("\n")
        if self.lines and self.lines[-1] == "":
            self.lines.pop()
        # 章番号（ラベルの NN 部分）
        self.nn = None
        if chapter is not None:
            m = re.match(r"^ch:(.+)$", chapter.label)
            self.nn = m.group(1) if m else None
        self.scan()

    # ---- 報告 ----
    def add(self, line, level, msg):
        self.issues.append(Issue(self.rel, line, level, msg))

    def E(self, line, msg):
        self.add(line, "error", msg)

    def W(self, line, msg):
        self.add(line, "warning", msg)

    def S(self, line, msg):
        self.add(line, "style", msg)

    # ---- ラベル ----
    def define(self, label, line, what, expect=None):
        label = label.strip()
        self.defs.append((label, line, what))
        m = RE_LABEL_NAME.match(label)
        if not m:
            self.E(line, f"ラベル {label} の種別が規約にない（ch, sec, eq, fig, tbl, def, post, thm, ex のいずれか）")
            return
        kind, body = m.group(1), m.group(2)
        if expect and kind != expect:
            self.E(line, f"{what}のラベルは {expect}: で始める（{label}）")
        if kind == "ch":
            return
        if kind == "post":
            if not re.fullmatch(r"\d+(?:-[a-z0-9]+)*", body):
                self.W(line, f"要請のラベルは post:番号 の形にする（{label}）")
            return
        mb = RE_LABEL_BODY.match(body)
        if not mb:
            if RE_LABEL_BODY.match(body.lower()):
                self.S(line, f"ラベル {label} に大文字がある（命名規則は 英小文字とハイフン）")
            else:
                self.W(line, f"ラベル {label} が命名規則（{kind}:章番号2桁-英小文字とハイフンの短い名前）に合わない")
        elif self.nn and mb.group(1) != self.nn:
            self.W(line, f"ラベル {label} の章番号が、この章（{self.nn}）と異なる")

    # ---- 数式 ----
    def check_math(self, tex, line, display, in_table=False):
        where = "別行立て数式" if display else "文中数式"
        t = re.sub(r"\\\\", "  ", tex)  # 改行 \\ を除く（\\| などの誤検出を防ぐ）
        if re.search(r"(?<!\\)\|", t):
            self.E(line, f"{where}に裸の縦棒 | がある（\\ket, \\bra, \\abs, \\norm, \\mid などを使う）"
                   + ("。表の中では列の区切りと衝突する" if in_table else ""))
        if re.search(r"\\tag\b", tex):
            self.W(line, "\\tag は使わない（番号は \\label で自動的に付く。ビルドは \\tag を無視する）")
        for m in RE_BEGIN.finditer(tex):
            env = m.group(1)
            if env in MATH_ENV_OK:
                continue
            if env in MATH_ENV_BAD:
                self.W(line, f"数式環境 {env} は使わない（複数行の式は aligned。ビルドは読み替える）")
            elif env not in MATH_ENV_TOLERATED:
                self.W(line, f"規約にない数式環境 {env}（使えるのは aligned, pmatrix, cases）")
        if RE_MACRO_DEF.search(tex):
            self.E(line, "数式の中でマクロを定義している（\\newcommand, \\def などは書かない）")
        if re.search(f"[{JA}]", strip_text_cmds(tex)):
            self.W(line, f"{where}の中の日本語が \\text{{…}} に入っていない")
        if not display and RE_LABEL.search(tex):
            self.E(line, "文中数式に \\label がある（番号を付けられるのは $$ … $$ の式だけ）")

    def split_inline(self, line, lineno, state, in_table=False):
        """行から文中数式を取り出して検査し、数式を空白で置き換えた文字列を返す。

        state: {"open": 開いている数式の先頭行 or None, "buf": [...]}（段落内で行をまたぐ数式用）
        """
        out = []
        i = 0
        n = len(line)
        buf = state["buf"]
        while i < n:
            c = line[i]
            if c == "\\" and i + 1 < n:
                (buf if state["open"] else out).append(line[i:i + 2] if state["open"] else line[i:i + 2])
                i += 2
                continue
            if c == "$":
                if line.startswith("$$", i):  # 行の途中に書かれた $$ … $$
                    j = line.find("$$", i + 2)
                    if j != -1 and not state["open"]:
                        self.W(lineno, "$$ は独立した行に書く（1 行に「$$ 式 $$」と書かれている）")
                        self.check_display(line[i + 2:j], lineno, lineno)
                        out.append(" " * (j + 2 - i))
                        i = j + 2
                        continue
                if state["open"]:
                    prev = line[i - 1] if i > 0 else " "
                    if prev not in " \t":
                        self.check_math("".join(buf), state["open"], False, in_table)
                        state["open"] = None
                        buf.clear()
                        out.append(" ")
                        i += 1
                        continue
                    buf.append(c)
                    i += 1
                    continue
                nxt = line[i + 1] if i + 1 < n else " "
                if nxt not in " \t":
                    state["open"] = lineno
                    buf.clear()
                    out.append(" ")
                    i += 1
                    continue
                out.append(c)  # 金額などの $（数式ではない）
                i += 1
                continue
            if state["open"]:
                buf.append(c)
                out.append(" ")
            else:
                out.append(c)
            i += 1
        if state["open"]:
            buf.append(" ")
        return "".join(out)

    def check_display(self, tex, first, last):
        self.check_math(tex, first, True)
        labels = RE_LABEL.findall(tex)
        if len(labels) > 1:
            self.E(first, f"1 つの $$ ブロックに \\label が {len(labels)} 個ある（1 個まで）")
        for lb in labels:
            self.define(lb, first, "式", "eq")
        if labels:
            tail = RE_LABEL.sub("", tex[tex.rfind("\\label"):]).strip()
            if tail:
                self.W(first, "\\label は $$ ブロックの末尾に置く")

    # ---- 本文の行 ----
    def check_text(self, text, raw, lineno, style=True):
        """数式とコードを除いた文字列 text に対する検査。raw は元の行。"""
        raw = mask_code_spans(raw)
        for m in RE_REF.finditer(raw):
            self.refs.append((m.group(1), m.group(2).strip(), lineno, raw, m.start(), m.end()))
        for m in RE_CITE.finditer(raw):
            for k in m.group(1).split(","):
                k = k.strip()
                if k:
                    self.cites.append((k, lineno))
                else:
                    self.W(lineno, "\\cite{} の中に空の key がある")
        m = RE_OTHER_REF.search(text)
        if m:
            self.E(lineno, f"\\{m.group(1)} は使えない（参照は \\ref / \\eqref、引用は \\cite だけ）")
        if RE_PANDOC_CITE.search(text):
            self.E(lineno, "[@key] 形式の引用は使えない（\\cite{key} と書く）")
        if RE_LABEL.search(text):
            self.E(lineno, "\\label が $$ … $$ の外にある")
        for m in RE_BEGIN.finditer(text):
            self.E(lineno, f"生の LaTeX 環境 \\begin{{{m.group(1)}}} が $$ の外にある（規約にない書き方）")
        if RE_MACRO_DEF.search(text):
            self.E(lineno, "マクロの定義（\\newcommand, \\def など）は書かない")
        cmds = {c for c in RE_TEX_CMD.findall(text)} - {"ref", "eqref", "cite", "label", "begin", "end"}
        cmds = {c for c in cmds if not RE_OTHER_REF.match("\\" + c) and not RE_MACRO_DEF.match("\\" + c)}
        if cmds:
            self.W(lineno, "数式の外に LaTeX の命令がある（" + ", ".join("\\" + c for c in sorted(cmds))
                   + "）。数式なら $…$ で囲み、それ以外は Markdown で書く")
        for m in RE_HTML_TAG.finditer(text):
            inner = m.group(0)[1:-1]
            if re.match(r"^[a-z][a-z0-9+.-]*:", inner) or "@" in inner:  # <https://…> などの自動リンク
                continue
            self.E(lineno, f"生の HTML タグ {m.group(0)} がある（規約にない書き方）")
            break
        if RE_HTML_COMMENT.search(text):
            self.W(lineno, "HTML コメント（<!-- -->）がある（生の HTML は書かない）")
        if not style:
            return
        for rx, what in RE_BODY_NUM:
            m = None if self.in_reading else rx.search(text)  # 文献案内では他書の章・節番号を書いてよい
            if m and re.search(r"\\cite(\[[^\]]*\])?\{[^}]*\}[^。]{0,12}$|同書[^。]{0,8}$", text[:m.start()]):
                m = None                                      # 「文献\cite{key}の第 12 章」は他書の章
            if m:
                self.W(lineno, f"{what}を手で書いている可能性（「{m.group(0)}」）。番号は \\ref / \\eqref で参照する")
        if RE_POST_NUM.search(text):
            self.post_mentions.append(lineno)
        for rx, what in BANNED:
            if rx.search(text):
                self.S(lineno, f"STYLE の禁止表現「{what}」")
        self.fushigi += [lineno] * len(re.findall("不思議", text))
        t = re.sub(r"https?://\S+", " ", text)
        t = re.sub(r"\*\*.+?\*\*", " ", t)
        t = re.sub(r"^\s*(?:[*+-]|\d+[.)])\s+", "", t)
        if (re.search(r"(?<![*\\])\*(?=[^\s*])[^*]*?[^\s*\\]\*(?!\*)", t)
                or re.search(r"(?<![A-Za-z0-9_\\])_(?=[^\s_])[^_]*[^\s_]_(?![A-Za-z0-9_])", t)):
            self.S(lineno, "斜体（*…* / _…_）は使わない（強調は **太字**）")
        if re.search(r"[０-９Ａ-Ｚａ-ｚ]", text):
            self.S(lineno, "全角の英数字がある（数字と欧文は半角）")
        if re.search(rf"\((?=[{JA}])|(?<=[{JA}。、])\)", text):
            self.S(lineno, "和文中の括弧が半角（全角の（）を使う）")

    # ---- 走査 ----
    def scan(self):
        L = self.lines
        n = len(L)
        self.fushigi = []
        self.post_mentions = []
        self.in_reading = False
        self.heading_titles = {}
        in_code = None
        code_start = 0
        in_math = False
        math_start = 0
        math_buf = []
        div = None  # 開いているボックス {kind, line, …}
        inline = {"open": None, "buf": []}
        fn_defs = {}
        fn_refs = {}
        headings = []  # (level, line)
        last_closed = None  # 直前に閉じたボックスの種類（その後に本文が来たら None）
        table_start = None  # 表の最初の行
        table_cols = None
        table_end = None  # 表の最後の行（キャプション待ち）
        seen_level1 = False

        def close_inline(at):
            if inline["open"]:
                self.E(inline["open"], "文中数式の $ が閉じていない")
                inline["open"] = None
                inline["buf"].clear()

        def blank(i):
            return i < 0 or i >= n or L[i].strip() == ""

        for idx, line in enumerate(L):
            no = idx + 1
            # ---- コードブロック ----
            if in_code:
                m = RE_CODE_FENCE.match(line)
                if m and m.group(1)[0] == in_code[0] and len(m.group(1)) >= len(in_code) and line.strip() == m.group(1):
                    in_code = None
                continue
            # ---- 別行立て数式の内部 ----
            if in_math:
                if count_dd(line) % 2 == 1:
                    in_math = False
                    rest = line.replace("$$", "").strip()
                    if rest:
                        self.W(no, "$$ は独立した行に書く")
                        math_buf.append(line[:line.find("$$")])
                    self.check_display("\n".join(math_buf), math_start, no)
                    if not blank(idx + 1) and not RE_DIV_LINE.match(L[idx + 1]):
                        self.W(no, "別行立て数式の後に空行がない")
                    last_closed = None
                    continue
                if line.strip() == "":
                    self.W(no, "$$ … $$ の内部に空行がある（ビルドは取り除く）")
                elif RE_HEADING.match(line) or (RE_DIV_LINE.match(line) and line.strip().startswith(":::")):
                    self.E(math_start, "$$ が閉じていない（見出しまたは ::: に達した）")
                    in_math = False
                    # この行は通常の行として処理を続ける
                else:
                    math_buf.append(line)
                    continue
                if in_math:
                    continue
            m = RE_CODE_FENCE.match(line)
            if m:
                close_inline(no)
                in_code = m.group(1)
                code_start = no
                continue
            if line.strip() == "":
                close_inline(no)
                continue
            if count_dd(line) % 2 == 1 and not inline["open"]:
                in_math = True
                math_start = no
                math_buf = []
                rest = line.replace("$$", "", 1)
                if rest.strip():
                    self.W(no, "$$ は独立した行に書く")
                    if line.strip().startswith("$$"):
                        math_buf.append(rest)
                if not blank(idx - 1) and not RE_DIV_LINE.match(L[idx - 1]):
                    self.W(no, "別行立て数式の前に空行がない")
                continue

            masked = mask_code_spans(line)

            # ---- 見出し ----
            m = RE_HEADING.match(masked)
            if m:
                close_inline(no)
                level = len(m.group(1))
                rest = line[len(m.group(1)):].strip()
                attr = None
                ma = RE_HEADING_ATTR.search(rest)
                if ma:
                    attr = ma.group(1)
                    rest = rest[:ma.start()].strip()
                headings.append((level, no))
                self.heading_titles[no] = rest
                if level <= 2:
                    self.in_reading = bool(re.search(r"文献案内|参考文献|読書案内", rest))
                last_closed = None
                if div:
                    self.E(no, "ボックスの中に見出しがある")
                if level >= 4:
                    self.E(no, "#### 以下の見出しは使わない（節は ##、小節は ###）")
                label = None
                classes = []
                if attr is not None:
                    for tok in attr.split():
                        if tok.startswith("#"):
                            label = tok[1:]
                        elif tok.startswith(".") or tok == "-":
                            classes.append(tok)
                if level == 1:
                    if no != 1 or seen_level1:
                        self.E(no, "章見出し（#）が 2 つ以上ある、または先頭行にない（1 ファイル 1 章）")
                    seen_level1 = True
                    if self.ch is not None:
                        if label is None:
                            self.W(no, f"章見出しにラベル {{#{self.ch.label}}} がない")
                        elif label != self.ch.label:
                            self.E(no, f"章のラベルが {label} になっている（規約では {self.ch.label}）")
                    if label:
                        self.define(label, no, "章", "ch")
                elif level in (2, 3):
                    if label is None:
                        # 規約の「節には必ずラベルを付ける」は ## を指すものとして扱う（### は任意）
                        if level == 2 and ".unnumbered" not in classes and "-" not in classes:
                            self.E(no, "節（##）の見出しにラベル {#sec:NN-name} がない")
                    else:
                        self.define(label, no, "節", "sec")
                title_text = self.split_inline(rest, no, {"open": None, "buf": []})
                for rx in RE_HEAD_NUM:
                    mm = rx.search(title_text.strip())
                    if mm:
                        self.E(no, f"見出しに番号が手で書かれている（「{mm.group(0).strip()}」）。番号は自動で振られる")
                        break
                if not blank(idx - 1):
                    self.W(no, "見出しの前に空行がない")
                if not blank(idx + 1):
                    self.W(no, "見出しの後に空行がない")
                self.check_text(title_text, rest, no)
                continue

            # ---- ボックスの開始・終了 ----
            m = RE_DIV_LINE.match(masked)
            if m and line.lstrip().startswith(":::"):
                close_inline(no)
                spec = m.group(2)
                if spec == "":
                    if div is None:
                        self.E(no, "対応する開始行のない ::: がある")
                    else:
                        self.close_box(div, no)
                        last_closed = div["kind"]
                        div = None
                        if not blank(idx + 1):
                            self.W(no, "ボックスの終了行（:::）の後に空行がない")
                    continue
                kind, label, attrs, form = self.parse_div(spec, no)
                if div is not None:
                    self.E(no, f"ボックスが入れ子になっている（{div['line']} 行の {div['kind']} が閉じていない）")
                    self.close_box(div, no)
                if not blank(idx - 1):
                    self.W(no, "ボックスの開始行の前に空行がない")
                if kind == "proof" and last_closed != "theorem":
                    self.W(no, "証明（proof）が定理の直後にない")
                div = {"kind": kind, "line": no, "label": label, "heads": [], "content": 0}
                self.boxes.append((kind, no))
                title = attrs.get("title")
                if title:
                    ttext = self.split_inline(title, no, {"open": None, "buf": []})
                    if inline["open"]:
                        pass
                    self.check_text(ttext, title, no)
                continue

            if div is not None:
                div["content"] += 1
                for h in ROADMAP_HEADS:
                    if "**" + h + "**" in line:
                        div["heads"].append(h)
            last_closed = None

            # ---- 脚注の定義 ----
            m = RE_FOOTNOTE_DEF.match(masked)
            if m:
                close_inline(no)
                if m.group(1) in fn_defs:
                    self.E(no, f"脚注 [^{m.group(1)}] の定義が重複している（{fn_defs[m.group(1)]} 行）")
                fn_defs[m.group(1)] = no
            for m in RE_FOOTNOTE_REF.finditer(masked):
                fn_refs.setdefault(m.group(1), no)

            # ---- 表 ----
            stripped = masked.strip()
            is_row = stripped.startswith("|")
            if is_row:
                close_inline(no)
                st = {"open": None, "buf": []}
                text = self.split_inline(masked, no, st, in_table=True)
                if st["open"]:
                    self.E(no, "表のセルの中で文中数式の $ が閉じていない（数式中の | が原因の可能性）")
                cols = len(re.findall(r"(?<!\\)\|", text.strip().strip("|"))) + 1
                if table_start is None:
                    table_start = no
                    table_cols = cols
                    if div is not None:
                        self.E(no, "ボックスの中に表がある（規約：ボックス内に図や表を置かない）")
                    if not blank(idx - 1) and not RE_TABLE_CAPTION.match(L[idx - 1]):
                        self.W(no, "表の前に空行がない")
                elif cols != table_cols:
                    self.E(no, f"表の列数が合わない（この行は {cols} 列、先頭行は {table_cols} 列）。"
                           "セル内の | が原因の可能性")
                if not stripped.endswith("|"):
                    self.W(no, "表の行が | で終わっていない")
                if not re.fullmatch(r"[|:\-\s]+", stripped):
                    self.check_text(text, line, no)
                table_end = no
                continue
            m = RE_TABLE_CAPTION.match(masked)
            if m and (table_end == no - 1 or (table_end is not None and table_end == no - 2 and blank(idx - 1))):
                cap = m.group(1)
                ma = RE_HEADING_ATTR.search(cap)
                label = None
                if ma:
                    for tok in ma.group(1).split():
                        if tok.startswith("#"):
                            label = tok[1:]
                    cap = cap[:ma.start()]
                if label is None:
                    self.E(no, "表のキャプションにラベル {#tbl:NN-name} がない")
                else:
                    self.define(label, no, "表", "tbl")
                if table_end == no - 2:
                    self.W(no, "表とキャプションの間に空行がある（表の直後の行に書く）")
                if not cap.strip():
                    self.W(no, "表のキャプションが空")
                st = {"open": None, "buf": []}
                self.check_text(self.split_inline(mask_code_spans(cap), no, st), cap, no)
                table_start = table_end = None
                continue
            if table_end is not None and table_end == no - 1:
                self.W(table_start, "表にキャプション（「: 説明 {#tbl:NN-name}」）がない、または表の直後の行にない")
                table_start = table_end = None
            elif table_end is not None:
                self.W(table_start, "表にキャプション（「: 説明 {#tbl:NN-name}」）がない")
                table_start = table_end = None

            # ---- 図 ----
            mf = RE_FIGURE.search(line)
            if mf and "![" in masked:
                self.check_figure(mf, line, no, idx, div, blank)

            # ---- 通常の行 ----
            text = self.split_inline(masked, no, inline)
            self.check_text(text, line, no)

        # ---- ファイルの終わり ----
        if in_code:
            self.E(code_start, "コードブロック（```）が閉じていない")
        if in_math:
            self.E(math_start, "$$ が閉じていない")
        close_inline(n)
        if div is not None:
            self.E(div["line"], f"ボックス（{div['kind']}）が閉じていない（終了行 ::: がない）")
        if table_end is not None:
            self.W(table_start, "表にキャプション（「: 説明 {#tbl:NN-name}」）がない")
        for k, ln in fn_refs.items():
            if k not in fn_defs:
                self.E(ln, f"脚注 [^{k}] の定義がない")
        for k, ln in fn_defs.items():
            if k not in fn_refs:
                self.W(ln, f"脚注 [^{k}] が本文から参照されていない")
        if not self.ends_with_newline:
            self.S(n, "ファイルの末尾に改行がない")
        self.check_structure(headings)

    # ---- ボックス ----
    def parse_div(self, spec, no):
        """開始行の「:::」より後ろを解釈する。戻り値: (種類, ラベル, 属性 dict, 書き方)"""
        kind = None
        label = None
        attrs = {}
        form = "attr"
        m = re.match(r"^([A-Za-z][\w-]*)\s*(\{.*\})?$", spec)
        if m:  # ::: roadmap ／ ::: question {title="…"}
            kind = m.group(1)
            body = (m.group(2) or "")[1:-1]
            form = "mixed" if m.group(2) else "bare"
            if form == "mixed":
                self.W(no, f"ボックスの開始行が「::: {kind} {{…}}」になっている（規約は「::: {{.{kind} …}}」。"
                       "ビルドは読み替える）")
        elif spec.startswith("{") and spec.endswith("}"):
            body = spec[1:-1]
        else:
            self.E(no, f"ボックスの開始行を解釈できない（「::: {{.種類 #ラベル title=\"題\"}}」と書く）: {spec}")
            return "?", None, {}, "bad"
        rest = body
        for ma in RE_ATTR_KV.finditer(body):
            v = ma.group(2) if ma.group(2) is not None else ma.group(3) if ma.group(3) is not None else ma.group(4)
            attrs[ma.group(1)] = v
        rest = RE_ATTR_KV.sub(" ", body)
        classes = []
        for tok in rest.split():
            if tok.startswith("."):
                classes.append(tok[1:])
            elif tok.startswith("#"):
                if label is not None:
                    self.E(no, "ボックスにラベルが 2 つある")
                label = tok[1:]
            else:
                self.E(no, f"ボックスの属性を解釈できない: {tok}")
        if kind is None:
            if not classes:
                self.E(no, "ボックスの種類（.definition など）がない")
                kind = "?"
            else:
                kind = classes[0]
                if len(classes) > 1:
                    self.W(no, f"ボックスにクラスが複数ある（{', '.join(classes)}）。最初のものを種類として扱う")
        if kind != "?" and kind not in BOX_KINDS:
            self.E(no, f"規約にないボックスの種類 {kind}（使えるのは {', '.join(BOX_KINDS)}）")
        for k in attrs:
            if k not in ("title", "number"):
                self.W(no, f"ボックスの属性 {k} は規約にない（使えるのは title と、postulate の number）")
        prefix = BOX_LABEL_PREFIX.get(kind)
        if prefix:
            if label is None:
                self.E(no, f"番号つきのボックス（{kind}）にラベル #{prefix}:… がない")
            else:
                self.define(label, no, BOX_KINDS[kind][0], prefix)
        elif label is not None:
            self.define(label, no, "ボックス")
            if kind in BOX_KINDS:
                self.W(no, f"番号のないボックス（{kind}）にラベルが付いている（参照しても番号は出ない）")
        if kind == "postulate":
            num = attrs.get("number")
            if not num:
                self.E(no, "要請（postulate）に number=\"N\" がない")
            else:
                self.postulates.append((num, no))
                if label and label != f"post:{num}" and not label.startswith(f"post:{num}-"):
                    self.W(no, f"要請のラベル {label} と number=\"{num}\" が対応していない")
        elif "number" in attrs:
            self.W(no, f"number 属性が使えるのは postulate だけ（{kind} では無視される）")
        if kind == "question" and not attrs.get("title"):
            self.W(no, "素朴な疑問（question）に title（疑問文）がない")
        return kind, label, attrs, form

    def close_box(self, div, no):
        if div["content"] == 0:
            self.W(div["line"], f"ボックス（{div['kind']}）の中身が空")
        if div["kind"] == "roadmap":
            if div["heads"] != ROADMAP_HEADS:
                missing = [h for h in ROADMAP_HEADS if h not in div["heads"]]
                if missing:
                    self.W(div["line"], "roadmap に太字の小見出しが足りない（" + "／".join(missing) + "）")
                else:
                    self.W(div["line"], "roadmap の小見出しの順序が規約と異なる（" + "／".join(ROADMAP_HEADS) + "）")

    # ---- 図 ----
    def check_figure(self, mf, line, no, idx, div, blank):
        caption, src, attr = mf.group(1), mf.group(2), mf.group(3)
        self.figures.append((src, no))
        if div is not None:
            self.E(no, "ボックスの中に図がある（規約：ボックス内に図や表を置かない）")
        if mf.start() != len(line) - len(line.lstrip()) or line[mf.end():].strip() or not blank(idx - 1) or not blank(idx + 1):
            self.W(no, "図は独立した段落として書く（前後に空行を置き、同じ行に他の文を書かない）")
        label = None
        kv = {}
        if attr:
            body = attr[1:-1]
            for ma in RE_ATTR_KV.finditer(body):
                kv[ma.group(1)] = ma.group(2) if ma.group(2) is not None else ma.group(3) if ma.group(3) is not None else ma.group(4)
            for tok in RE_ATTR_KV.sub(" ", body).split():
                if tok.startswith("#"):
                    label = tok[1:]
                elif not tok.startswith("."):
                    self.W(no, f"図の属性を解釈できない: {tok}")
        if label is None:
            self.E(no, "図にラベル {#fig:NN-name} がない")
        else:
            self.define(label, no, "図", "fig")
        w = kv.get("width")
        if w is None:
            self.W(no, "図に width=NN% がない")
        elif not re.fullmatch(r"\d+(?:\.\d+)?%", w):
            self.W(no, f"図の幅は width=NN% の形で書く（{w}）")
        for k in kv:
            if k not in ("width", "interactive"):
                self.W(no, f"図の属性 {k} は規約にない（使えるのは width と interactive）")
        name = kv.get("interactive")
        if name is not None:
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name):
                self.E(no, f"interactive=\"{name}\" の名前が不正（英数字とハイフン。interactive/名前.js に対応する）")
            else:
                self.interactives.append((name, no))
        if not caption.strip():
            self.W(no, "図のキャプションが空（何の図か、何を読み取るべきかを書く）")
        # ファイル
        base = os.path.basename(src)
        stem, ext = os.path.splitext(base)
        if not re.match(r"^\.\./figures/[^/]+$", src):
            self.W(no, f"図のパスは ../figures/fig-NN-slug.svg の形で書く（{src}）")
        if ext.lower() != ".svg":
            self.W(no, f"図は .svg を指定する（PDF 版では同名の .pdf が使われる）: {base}")
        if not re.fullmatch(r"fig-(\d\d|[A-Z])-[a-z0-9]+(?:-[a-z0-9]+)*", stem):
            self.W(no, f"図のファイル名が命名規則（fig-NN-slug）に合わない: {base}")
        figdir = self.book.figures_dir if self.book else os.path.join(ROOT, "figures")
        if not os.path.exists(os.path.join(figdir, stem + ".svg")):
            self.E(no, f"図のファイルがない: figures/{stem}.svg")
        if not os.path.exists(os.path.join(figdir, stem + ".pdf")):
            if os.path.exists(os.path.join(figdir, stem + ".png")):
                self.W(no, f"図の PDF 版がない: figures/{stem}.pdf（PDF 版では .png で代用される）")
            else:
                self.E(no, f"図の PDF 版がない: figures/{stem}.pdf（PDF 版に図が入らない）")
        elif not os.path.exists(os.path.join(figdir, stem + ".png")):
            self.S(no, f"図の PNG 版がない: figures/{stem}.png（bs.save は 3 形式を出力する）")
        script = os.path.join(figdir, "src", stem.replace("-", "_") + ".py")
        alt = os.path.join(os.path.dirname(self.book.config_path), stem.replace("-", "_") + ".py") if self.book else ""
        if alt and os.path.exists(alt):
            script = alt
        if os.path.isdir(os.path.join(figdir, "src")) and not os.path.exists(script) and os.path.exists(
                os.path.join(figdir, stem + ".svg")):
            if not glob.glob(os.path.join(figdir, "src", "*.py")) or not _script_mentions(figdir, stem):
                self.S(no, f"図の生成スクリプトが見つからない: figures/src/{stem.replace('-', '_')}.py")

    # ---- 章の構成 ----
    def check_structure(self, headings):
        if not self.lines:
            self.E(1, "ファイルが空")
            return
        if not RE_HEADING.match(self.lines[0]) or not self.lines[0].startswith("# "):
            self.E(1, "ファイルの先頭行が章見出し（# 題 {#ch:NN}）ではない")
        kinds = defaultdict(list)
        for k, ln in self.boxes:
            kinds[k].append(ln)
        sections = [ln for lv, ln in headings if lv == 2]
        # roadmap
        rm = kinds.get("roadmap", [])
        if not rm:
            self.E(1, "roadmap（この章の位置づけ）がない（章冒頭に必ず 1 個）")
        else:
            if len(rm) > 1:
                self.E(rm[1], "roadmap が 2 個以上ある（章冒頭に 1 個）")
            if sections and rm[0] > sections[0]:
                self.W(rm[0], "roadmap が章の冒頭（最初の節より前）にない")
        # summary
        sm = kinds.get("summary", [])
        if not sm:
            self.E(len(self.lines), "summary（この章のまとめ）がない（章末に必ず 1 個）")
        else:
            if len(sm) > 1:
                self.E(sm[1], "summary が 2 個以上ある（章末に 1 個）")
            # STYLE §2：summary の後に置いてよいのは「次章への接続」と「文献案内」だけ
            later = [ln for k, ln in self.boxes if ln > sm[-1] and k not in ("note", "column")]
            later += [ln for lv, ln in headings if ln > sm[-1]
                      and not re.search(r"次章|接続|文献案内|参考文献|この先へ", self.heading_titles.get(ln, ""))]
            if later:
                self.W(sm[-1], f"summary が章末にない（後ろの {min(later)} 行に見出しまたはボックスがある。"
                       "後ろに置けるのは「次章への接続」と「文献案内」だけ）")
        # key
        nk = len(kinds.get("key", []))
        if nk == 0:
            if self.ch is None or self.ch.kind == "chapter":
                self.W(1, "key（要点）のボックスがない（1 章に 1〜3 個）")
        elif nk > 3:
            self.W(kinds["key"][3], f"key（要点）のボックスが {nk} 個ある（1 章に 1〜3 個）")
        if self.post_mentions:
            pm = self.post_mentions
            self.S(pm[0], f"「要請N」と番号を手で書いている行が {len(pm)} 行ある（リンクにするなら 要請\\ref{{post:N}}。行 "
                   + ", ".join(str(x) for x in pm[:12]) + (" …" if len(pm) > 12 else "") + "）")
        if len(self.fushigi) >= MANY_FUSHIGI:
            self.S(self.fushigi[0], f"「不思議」が {len(self.fushigi)} 回使われている（STYLE：多用しない。行 "
                   + ", ".join(str(x) for x in self.fushigi[:12]) + "）")


_SCRIPT_CACHE = {}


def _script_mentions(figdir, stem):
    """figures/src/*.py のどれかが、この図の名前を出力しているか。"""
    if figdir not in _SCRIPT_CACHE:
        texts = []
        for p in glob.glob(os.path.join(figdir, "src", "*.py")):
            try:
                with open(p, encoding="utf-8") as f:
                    texts.append(f.read())
            except OSError:
                pass
        _SCRIPT_CACHE[figdir] = "\n".join(texts)
    return stem in _SCRIPT_CACHE[figdir]


# ---------------------------------------------------------------------------
# 文献データ
# ---------------------------------------------------------------------------
def scan_refs(book, issues):
    """book/refs/*.yaml を調べる。戻り値: (key -> 最初に登録したファイル, ファイル名 -> key の集合)"""
    first = {}
    entries = {}
    per_file = {}
    if not os.path.isdir(book.refs_dir):
        return first, per_file
    for fn in sorted(os.listdir(book.refs_dir)):
        if not fn.endswith((".yaml", ".yml")):
            continue
        path = os.path.join(book.refs_dir, fn)
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        key_line = {}
        for i, ln in enumerate(text.split("\n")):
            m = re.match(r"^\s*-?\s*key\s*:\s*[\"']?([^\"'\s#]+)", ln)
            if m and m.group(1) not in key_line:
                key_line[m.group(1)] = i + 1
        try:
            data = yaml.safe_load(text)
        except Exception as e:
            mark = getattr(e, "problem_mark", None)
            issues.append(Issue(rel, (mark.line + 1) if mark else 1, "error",
                                "YAML として読めない（このファイルの文献はすべて無視される）: " + str(e).splitlines()[0]))
            continue
        if data is None:
            per_file[fn] = set()
            continue
        if isinstance(data, dict):
            data = data.get("references") or data.get("refs") or []
        if not isinstance(data, list):
            issues.append(Issue(rel, 1, "error", "文献データがリスト形式（- key: … の並び）ではない"))
            continue
        keys = set()
        for e in data:
            if not isinstance(e, dict) or not e.get("key"):
                issues.append(Issue(rel, 1, "error", "key のない文献項目がある"))
                continue
            key = str(e["key"]).strip()
            ln = key_line.get(key, 1)
            if key in keys:
                issues.append(Issue(rel, ln, "warning", f"文献 {key} が同じファイルに 2 回登録されている"))
            keys.add(key)
            for fld in ("label", "authors", "year", "title"):
                if e.get(fld) in (None, ""):
                    issues.append(Issue(rel, ln, "error" if fld == "label" else "warning",
                                        f"文献 {key} に {fld} がない"))
            if not e.get("venue") and not e.get("url"):
                issues.append(Issue(rel, ln, "style", f"文献 {key} に venue も url もない"))
            if not RE_CITE_KEY.match(key):
                issues.append(Issue(rel, ln, "style", f"文献の key {key} が命名規則（筆頭著者の姓＋発表年）に合わない"))
            unknown = set(e) - {"key", "label", "authors", "year", "title", "venue", "url", "note"}
            if unknown:
                issues.append(Issue(rel, ln, "style", f"文献 {key} に規約にない項目がある（{', '.join(sorted(unknown))}）"))
            norm = {k: _norm(e.get(k)) for k in ("label", "authors", "year", "title", "venue", "url")}
            if key in first:
                diff = [k for k in norm if norm[k] != entries[key][k]]
                if diff:
                    issues.append(Issue(rel, ln, "warning",
                                        f"文献 {key} の内容が {first[key]} と食い違っている（{', '.join(diff)}）。"
                                        f"ビルドは {first[key]} の内容を使う"))
            else:
                first[key] = rel
                entries[key] = norm
        per_file[fn] = keys
    return first, per_file


def _norm(v):
    import unicodedata

    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", "" if v is None else str(v))).strip().rstrip(".。")


# ---------------------------------------------------------------------------
# OUTLINE で指定された節ラベル
# ---------------------------------------------------------------------------
def outline_labels(book):
    """meta/OUTLINE*.md の「- `sec:NN-name` **題**」から、指定された節ラベルを集める。"""
    meta = os.path.join(os.path.dirname(book.source_dir), "meta")
    out = {}
    for p in sorted(glob.glob(os.path.join(meta, "OUTLINE*.md"))):
        with open(p, encoding="utf-8") as f:
            for i, ln in enumerate(f):
                m = re.match(r"^\s*[-*]\s+`(sec:[\w-]+)`", ln)
                if m:
                    out.setdefault(m.group(1), f"{os.path.relpath(p, ROOT)}:{i + 1}")
    return out


# ---------------------------------------------------------------------------
def run(config, files, level="style"):
    book = Book(config)
    issues = []
    info = []
    scans = {}
    ch_by_path = {os.path.abspath(c.path): c for c in book.chapters}
    for ch in book.chapters:
        if ch.exists:
            scans[os.path.abspath(ch.path)] = FileScan(ch.path, ch.relpath, ch, book)
    targets = None
    if files:
        targets = []
        for f in files:
            p = os.path.abspath(f)
            if not os.path.exists(p):
                alt = os.path.join(ROOT, f)
                if os.path.exists(alt):
                    p = os.path.abspath(alt)
                else:
                    issues.append(Issue(f, 0, "error", "ファイルがない"))
                    continue
            if p.endswith((".yaml", ".yml")):
                targets.append(p)
                continue
            if p not in scans:
                scans[p] = FileScan(p, os.path.relpath(p, ROOT), ch_by_path.get(p), book)
                if p not in ch_by_path:
                    info.append(f"{os.path.relpath(p, ROOT)} は book.yaml に登録されていない（単独のファイルとして調べた）")
            targets.append(p)
    else:
        known = {os.path.basename(c.path) for c in book.chapters}
        if os.path.isdir(book.source_dir):
            for fn in sorted(os.listdir(book.source_dir)):
                if fn.endswith(".md") and fn not in known:
                    issues.append(Issue(os.path.relpath(os.path.join(book.source_dir, fn), ROOT), 1, "warning",
                                        "book.yaml に登録されていない原稿ファイル（ビルドに含まれない）"))
    missing_ch = [c for c in book.chapters if not c.exists]
    if missing_ch:
        info.append("未執筆の章（ファイルなし）: " + ", ".join(os.path.basename(c.path) for c in missing_ch))

    # ---- ラベルの一意性 ----
    where = defaultdict(list)
    for sc in scans.values():
        for label, ln, what in sc.defs:
            where[label].append((sc, ln, what))
    for label, locs in where.items():
        if len(locs) > 1:
            for sc, ln, _ in locs[1:]:
                f0, l0 = locs[0][0].rel, locs[0][1]
                sc.E(ln, f"ラベル {label} が重複している（最初の定義は {f0}:{l0}）")
    # ---- 参照 ----
    label_ch = {c.label: c for c in book.chapters}
    nn_ch = {}
    for c in book.chapters:
        m = re.match(r"^ch:(.+)$", c.label)
        if m:
            nn_ch[m.group(1)] = c
    pending = defaultdict(list)
    for sc in scans.values():
        for cmd, label, ln, raw, a, b in sc.refs:
            if not label:
                sc.E(ln, f"\\{cmd}{{}} のラベルが空")
                continue
            m = RE_LABEL_NAME.match(label)
            kind = m.group(1) if m else None
            if label in where or (label in label_ch and label_ch[label].exists):
                pass
            elif label in label_ch:
                pass  # 未執筆の章そのものへの参照：番号は出る
            else:
                target = None
                mb = re.match(r"^[a-z]+:(\d\d|[A-Z])-", label)
                if mb:
                    target = nn_ch.get(mb.group(1))
                if target is not None and not target.exists:
                    pending[label].append(f"{sc.rel}:{ln}")
                elif kind == "post" and missing_ch:
                    pending[label].append(f"{sc.rel}:{ln}")
                else:
                    sc.E(ln, f"未定義のラベル {label} を参照している（出力は「??」）")
                    continue
            if kind == "eq" and cmd == "ref":
                sc.W(ln, f"式の参照は \\eqref を使う（\\ref{{{label}}} では括弧が付かない）")
            elif kind and kind != "eq" and cmd == "eqref":
                sc.W(ln, f"\\eqref は式の参照に使う（{label} は \\ref で参照する）")
            if kind == "ch":
                before = raw[:a].rstrip()
                after = raw[b:].lstrip()
                target = label_ch.get(label)
                if target is not None and target.kind == "appendix":
                    if not before.endswith("付録"):
                        sc.W(ln, f"付録への参照は「付録\\ref{{{label}}}」と書く")
                elif target is not None and target.kind == "prologue":
                    pass  # 「序章」と表示される。前後の語は問わない
                elif "第" not in before[-30:] or "章" not in after[:30]:
                    # 「第\ref{ch:14}〜\ref{ch:16}章」のような範囲・列挙は認める
                    sc.W(ln, f"章への参照は「第\\ref{{{label}}}章」と書く")

    # ---- 文献 ----
    ref_first, ref_files = scan_refs(book, issues)
    for sc in scans.values():
        own = None
        if sc.ch is not None:
            own = os.path.splitext(os.path.basename(sc.path))[0] + ".yaml"
        cited = defaultdict(list)
        for key, ln in sc.cites:
            cited[key].append(ln)
        for key, lns in cited.items():
            times = f"（{len(lns)} 箇所：行 " + ", ".join(str(x) for x in lns[:10]) + (" …" if len(lns) > 10 else "") + "）"
            if not RE_CITE_KEY.match(key):
                sc.S(lns[0], f"文献の key {key} が命名規則（筆頭著者の姓＋発表年）に合わない")
            if key not in ref_first:
                sc.E(lns[0], f"文献 {key} が book/refs/*.yaml に登録されていない{times}")
            elif own and key not in ref_files.get(own, set()):
                sc.W(lns[0], f"文献 {key} がこの章の文献ファイル（refs/{own}）に登録されていない"
                     f"（{os.path.basename(ref_first[key])} にはあるので出力はされる）{times}")
        if own and own in ref_files:
            unused = sorted(ref_files[own] - set(cited))
            if unused:
                issues.append(Issue(os.path.relpath(os.path.join(book.refs_dir, own), ROOT), 1, "style",
                                    f"登録されているが {os.path.basename(sc.path)} で引用されていない文献: "
                                    + ", ".join(unused)))

    # ---- OUTLINE で指定された節ラベル ----
    ol = outline_labels(book)
    for label, src in ol.items():
        m = re.match(r"^sec:(\d\d|[A-Z])-", label)
        c = nn_ch.get(m.group(1)) if m else None
        if c is None or not c.exists:
            continue
        if label not in where:
            scans[os.path.abspath(c.path)].W(1, f"OUTLINE で指定された節ラベル {label} がない（{src}。他章から参照される）")

    for sc in scans.values():
        issues.extend(sc.issues)

    # ---- 絞り込み ----
    if targets is not None:
        rels = set()
        for p in targets:
            rels.add(os.path.relpath(p, ROOT))
            if p in scans and scans[p].ch is not None:  # 章を指定したら、その章の文献ファイルも対象
                rels.add(os.path.relpath(
                    os.path.join(book.refs_dir, os.path.splitext(os.path.basename(p))[0] + ".yaml"), ROOT))
        issues = [x for x in issues if x.file in rels]
        pending = {k: [w for w in v if w.split(":")[0] in rels] for k, v in pending.items()}
        pending = {k: v for k, v in pending.items() if v}
    maxlv = LEVELS.index(level)
    issues = [x for x in issues if LEVELS.index(x.level) <= maxlv]
    # 同じ行・同じ内容の重複を除く
    seen = set()
    uniq = []
    for x in sorted(issues, key=lambda x: (x.file, x.line, LEVELS.index(x.level), x.msg)):
        k = (x.file, x.line, x.msg)
        if k not in seen:
            seen.add(k)
            uniq.append(x)
    checked = sorted(os.path.relpath(p, ROOT) for p in (targets if targets is not None else scans))
    return uniq, pending, info, checked


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="調べる原稿（省略時は book.yaml の全章）")
    ap.add_argument("--config", default=os.path.join(BUILD_DIR, "book.yaml"))
    ap.add_argument("--summary", action="store_true", help="ファイルごとの件数だけを表示する")
    ap.add_argument("--level", choices=LEVELS, default="style", help="表示する最低の重大度（既定: style = すべて）")
    ap.add_argument("--strict", action="store_true", help="style だけでも終了コード 1 にする")
    args = ap.parse_args(argv)

    issues, pending, info, checked = run(args.config, args.files, args.level)
    count = defaultdict(lambda: defaultdict(int))
    for x in issues:
        count[x.file][x.level] += 1
    if not args.summary:
        for x in issues:
            print(x)
        if issues:
            print()
    total = defaultdict(int)
    files = sorted(set(checked) | set(count))
    width = max([len(f) for f in files] + [10])
    print(f"{'lint':<{width}}  error  warning  style")
    for f in files:
        c = count.get(f, {})
        for lv in LEVELS:
            total[lv] += c.get(lv, 0)
        print(f"{f:<{width}}  {c.get('error', 0):5d}  {c.get('warning', 0):7d}  {c.get('style', 0):5d}")
    print(f"{'合計':<{width - 2}}  {total['error']:5d}  {total['warning']:7d}  {total['style']:5d}")
    if pending:
        print(f"\n未執筆の章にあるはずのラベルへの参照: {len(pending)} 種類（章が書かれれば解決する。誤りには数えない）")
        if not args.summary:
            for label in sorted(pending):
                print(f"  {label}  ← {', '.join(pending[label][:4])}" + (" …" if len(pending[label]) > 4 else ""))
    for m in info:
        print("info: " + m)
    if args.summary and (total["error"] or total["warning"] or total["style"]):
        print("（詳細は build/build.sh lint）")
    if total["error"] or total["warning"] or (args.strict and total["style"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
