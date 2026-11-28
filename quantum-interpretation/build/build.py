#!/usr/bin/env python3
"""『量子力学の解釈問題』のビルド。

    python3 build/build.py html      章ごとの HTML（dist/html/）
    python3 build/build.py single    単一ファイルの HTML（dist/book.html）
    python3 build/build.py pdf       PDF（dist/book.pdf）
    python3 build/build.py all       上の 3 つすべて

    --config build/sample/book.yaml  別の本（動作確認用のサンプル）をビルドする
    --strict                         警告が 1 つでもあれば終了コード 1

通常は build/build.sh から呼ぶ（PATH などを設定してくれる）。
"""
import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from qibook import core  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("targets", nargs="+", choices=["html", "single", "pdf", "all"])
    ap.add_argument("--config", default=os.path.join(core.BUILD_DIR, "book.yaml"))
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--keep-tex", action="store_true", help="（pdf）中間ファイルを消さない（既定で残す）")
    args = ap.parse_args(argv)
    targets = set(args.targets)
    if "all" in targets:
        targets = {"html", "single", "pdf"}

    log = core.Log()
    t0 = time.time()
    book = core.Book(args.config, log).load()
    log.info(f"原稿: {len(book.present)} / {len(book.chapters)} 章を読み込みました（{time.time() - t0:.1f} 秒）")
    for rel, notes in book.source_notes.items():
        for line, msg in notes:
            log.warn(msg, f"{rel}:{line}")

    failed = []
    if targets & {"html", "single"}:
        from qibook.html import HtmlBuilder

        hb = HtmlBuilder(book)
        if "html" in targets:
            t = time.time()
            out = hb.build_site()
            log.info(f"HTML: {os.path.relpath(out, core.ROOT)}/index.html（{time.time() - t:.1f} 秒）")
        if "single" in targets:
            t = time.time()
            out = hb.build_single()
            log.info(f"単一ファイル HTML: {os.path.relpath(out, core.ROOT)}"
                     f"（{os.path.getsize(out) / 1e6:.1f} MB, {time.time() - t:.1f} 秒）")
    if "pdf" in targets:
        from qibook.latex import LatexBuilder

        t = time.time()
        try:
            out = LatexBuilder(book).build_pdf()
            log.info(f"PDF: {os.path.relpath(out, core.ROOT)}（{time.time() - t:.1f} 秒）")
        except Exception as e:  # PDF が失敗しても HTML の結果は残す
            failed.append("pdf")
            print(f"error: PDF の生成に失敗しました: {e}", file=sys.stderr)

    if log.pending:
        log.info(f"未執筆の章にあるはずのラベルへの参照が {len(log.pending)} 種類あります（出力は「??」。章が書かれれば解決します）:")
        for label in sorted(log.pending):
            srcs = ", ".join(sorted(os.path.basename(w) for w in log.pending[label]))
            log.info(f"  {label}  ← {srcs}")
    n = len(log.warnings)
    log.info(f"完了（警告 {n} 件、{time.time() - t0:.1f} 秒）")
    if failed or (args.strict and n):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
