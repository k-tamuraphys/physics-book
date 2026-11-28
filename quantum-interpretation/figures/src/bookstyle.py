"""本書の図版に共通のスタイル。

使い方（figures/src/ 内のスクリプトから）::

    import bookstyle as bs
    fig, ax = bs.figure(width=6.0, height=3.6)
    ax.plot(x, y, color=bs.C["blue"], label="量子力学")
    bs.save(fig, "fig-07-chsh")   # figures/fig-07-chsh.{svg,pdf,png} を出力

実行方法（numpy と matplotlib が必要）::

    python3 figures/src/fig_07_chsh.py

日本語の文字には IPAex ゴシック（ipaexg.ttf）を使う。フォントファイルの場所は
環境変数 BOOK_FONT_PATH で指定できる。

規約
- 系列の色は C の順（blue, orange, aqua, yellow, ...）で固定して割り当てる。
- 文字（軸ラベル・凡例・注記）は INK / INK2 / MUTED のいずれかで描き、系列の色を文字に使わない。
- 線は 2pt、マーカーは 6pt 以上、格子は細く薄く。2 軸グラフ（左右で別スケール）は使わない。
- 2 系列以上なら凡例を付ける。可能なら線の近くに直接ラベルも置く。
- 図中の文字は日本語でよい（IPAex ゴシックを埋め込み／パス化する）。
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.normpath(os.path.join(HERE, ".."))
FONT_PATH = os.environ.get("BOOK_FONT_PATH", "/workspace/tools/fonts/ipaexg00401/ipaexg.ttf")

# --- 色（カテゴリ色は固定順。色覚多様性に配慮した検証済みパレット） ---
C = {
    "blue": "#2a78d6",
    "orange": "#eb6834",
    "aqua": "#1baf7a",
    "yellow": "#eda100",
    "magenta": "#e87ba4",
    "green": "#008300",
    "violet": "#6250d6",
    "red": "#e34948",
}
SERIES = [C[k] for k in ("blue", "orange", "aqua", "yellow", "magenta", "green", "violet", "red")]
INK = "#0b0b0b"  # 主要な文字
INK2 = "#52514e"  # 補助的な文字
MUTED = "#8a8985"  # 目盛りなど
GRID = "#e4e3df"  # 格子・軸
SURFACE = "#ffffff"
FILL_BLUE = "#cde2fb"  # 淡い塗り（領域の強調など）
FILL_ORANGE = "#fbdccf"
FILL_GRAY = "#f0efec"

if os.path.exists(FONT_PATH):
    font_manager.fontManager.addfont(FONT_PATH)
    _FONT = font_manager.FontProperties(fname=FONT_PATH).get_name()
else:  # フォントが無い環境でも動くようにする
    _FONT = "DejaVu Sans"
    print("warning: IPAex Gothic not found; Japanese text will not render", file=sys.stderr)

plt.rcParams.update(
    {
        "font.family": [_FONT, "DejaVu Sans"],
        "font.size": 10,
        "mathtext.fontset": "cm",
        "axes.unicode_minus": False,
        "axes.edgecolor": MUTED,
        "axes.linewidth": 0.8,
        "axes.labelcolor": INK,
        "axes.titlesize": 11,
        "axes.titlecolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.prop_cycle": matplotlib.cycler(color=SERIES),
        "grid.color": GRID,
        "grid.linewidth": 0.6,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "lines.linewidth": 2.0,
        "lines.markersize": 6,
        "legend.frameon": False,
        "legend.fontsize": 9,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "svg.fonttype": "path",  # 文字をパス化し、閲覧環境のフォントに依存させない
        "pdf.fonttype": 42,
    }
)


def figure(width=6.0, height=3.6, **kw):
    """標準サイズの (fig, ax) を返す。幅は本文幅 6.0 インチを基準にする。"""
    fig, ax = plt.subplots(figsize=(width, height), **kw)
    return fig, ax


def diagram(width=6.0, height=3.0, xlim=(0, 10), ylim=(0, 5)):
    """模式図用の、軸を消した (fig, ax) を返す。座標は xlim × ylim。"""
    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def save(fig, name, tight=True):
    """figures/<name>.svg, .pdf, .png を出力する。name に拡張子は付けない。"""
    for ext in ("svg", "pdf", "png"):
        path = os.path.join(FIG_DIR, f"{name}.{ext}")
        kw = {"dpi": 200} if ext == "png" else {}
        if tight:
            kw.update(bbox_inches="tight", pad_inches=0.08)
        fig.savefig(path, **kw)
    plt.close(fig)
    print("saved", os.path.join(FIG_DIR, name + ".{svg,pdf,png}"))
