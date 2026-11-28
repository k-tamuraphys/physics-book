#!/usr/bin/env bash
# 『量子力学の解釈問題』のビルド
#
#   build/build.sh html      章ごとの HTML 版      → dist/html/index.html
#   build/build.sh single    単一ファイルの HTML 版 → dist/book.html
#   build/build.sh pdf       PDF 版（LuaLaTeX）    → dist/book.pdf
#   build/build.sh all       上の 3 つすべて
#   build/build.sh lint [book/chNN.md …]   原稿の規約チェック（引数なしなら全章）
#   build/build.sh sample    動作確認用のサンプル（build/sample/）→ dist/sample/
#   build/build.sh clean     キャッシュ（build/.cache）を消す
#
# どのディレクトリから実行してもよい。必要なツールの場所はこのスクリプトが設定する。
# ツールが別の場所にある環境では QI_TOOLS=/path/to/tools を指定する。
set -euo pipefail

BUILD_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$BUILD_DIR")"
export QI_TOOLS="${QI_TOOLS:-/workspace/tools}"

# ---- ツールへのパス --------------------------------------------------------
for d in "$QI_TOOLS/pandoc/bin" "$QI_TOOLS"/texlive/bin/*/ "$QI_TOOLS/node/bin"; do
  [ -d "$d" ] && PATH="${d%/}:$PATH"
done
export PATH
export PYTHONPATH="$QI_TOOLS/pylib${PYTHONPATH:+:$PYTHONPATH}"
export NODE_PATH="$QI_TOOLS/node/node_modules${NODE_PATH:+:$NODE_PATH}"
PYTHON="${PYTHON:-python3}"

need() {
  command -v "$1" >/dev/null 2>&1 || { echo "error: $1 が見つかりません（$2）" >&2; exit 1; }
}

usage() {
  sed -n '2,13p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
}

[ $# -ge 1 ] || { usage; exit 1; }
cmd="$1"
shift

case "$cmd" in
  html|single)
    need pandoc "$QI_TOOLS/pandoc/bin"; need node "Node.js"
    exec "$PYTHON" "$BUILD_DIR/build.py" "$cmd" "$@"
    ;;
  pdf)
    need pandoc "$QI_TOOLS/pandoc/bin"; need lualatex "$QI_TOOLS/texlive/bin/*"
    exec "$PYTHON" "$BUILD_DIR/build.py" pdf "$@"
    ;;
  all)
    need pandoc "$QI_TOOLS/pandoc/bin"; need node "Node.js"
    "$PYTHON" "$BUILD_DIR/lint.py" --summary || true
    exec "$PYTHON" "$BUILD_DIR/build.py" html single pdf "$@"
    ;;
  lint)
    exec "$PYTHON" "$BUILD_DIR/lint.py" "$@"
    ;;
  sample)
    need pandoc "$QI_TOOLS/pandoc/bin"; need node "Node.js"
    # サンプル用の図（fig-99-sample）がなければ作る
    if [ ! -f "$ROOT/figures/fig-99-sample.svg" ]; then
      "$PYTHON" "$BUILD_DIR/sample/fig_99_sample.py"
    fi
    "$PYTHON" "$BUILD_DIR/lint.py" --config "$BUILD_DIR/sample/book.yaml" || true
    targets=("$@")
    [ ${#targets[@]} -gt 0 ] || targets=(html single pdf)
    exec "$PYTHON" "$BUILD_DIR/build.py" "${targets[@]}" --config "$BUILD_DIR/sample/book.yaml"
    ;;
  clean)
    rm -rf "$BUILD_DIR/.cache"
    echo "build/.cache を削除しました"
    ;;
  -h|--help|help)
    usage
    ;;
  *)
    echo "error: 不明なターゲット: $cmd" >&2
    usage >&2
    exit 1
    ;;
esac
